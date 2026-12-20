"""所有写入使用隔离的临时数据库和样本目录。"""

from io import BytesIO
from pathlib import Path
from uuid import uuid4
from zipfile import ZipFile

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event, select, text
from sqlalchemy.orm import sessionmaker

from app.api.v1.resources import session
from app.database.models.resources import Resource, ResourceFile
from app.database.session import Base, configure_sqlite
from app.main import app
from app.modules.resources import service
from app.modules.resources.catalog import PACKAGE, inventory

API = "/api/v1"


@pytest.fixture()
def env(tmp_path, monkeypatch):
    engine = create_engine("sqlite:///" + (tmp_path / "test.db").as_posix())
    event.listen(engine, "connect", configure_sqlite)
    Base.metadata.create_all(engine)
    sessions = sessionmaker(engine)
    with sessions() as db:
        assert db.scalar(text("PRAGMA foreign_keys")) == 1
    project = tmp_path / "repo"
    (project / "content/design-systems/test/localized").mkdir(parents=True)
    sample = project / "content/design-systems/test/localized/preview.html"
    sample.write_text("<script>alert(1)</script>", encoding="utf8")

    def get_db():
        with sessions() as db:
            yield db

    original_run, original_read = service.run, service.read_file
    monkeypatch.setattr(
        service, "run", lambda uid: original_run(uid, project, sessions)
    )
    monkeypatch.setattr(
        service, "read_file", lambda db, uid: original_read(db, uid, project)
    )
    app.dependency_overrides[session] = get_db
    try:
        yield TestClient(app), project, sample, sessions
    finally:
        app.dependency_overrides.clear()
        engine.dispose()


def scan(client):
    response = client.post(API + "/catalog/reindex")
    assert response.status_code == 202
    return client.get(API + "/jobs/" + response.json()["id"]).json()


def test_missing_original(env):
    _, project, _, _ = env
    assert (
        "缺少英文 DESIGN.md"
        in inventory(project)["design_system:test"]["values"]["gaps"]
    )


def test_real_inventory():
    records = inventory()
    assert "design_system:discord" in records
    assert "design_style:linear.app" in records
    assert (
        records["interaction:search-recovery"]["links"][0]["target"]
        == "instance:interaction-workshop"
    )
    assert any(
        f["role"] == "bilingual" for f in records["design_system:airbnb"]["files"]
    )
    for slug in ("airbnb", "linear.app", "dell-1996"):
        files = records[f"design_system:{slug}"]["files"]
        for name, (role, _) in PACKAGE.items():
            assert [f["path"] for f in files if f["role"] == role] == [
                f"design-systems/{slug}/{name}"
            ]


def test_portable_design_package(env):
    client, root, _, _ = env
    source = Path(__file__).resolve().parents[3] / "content/design-systems/airbnb"
    target = root / "content/design-systems/airbnb"
    target.mkdir()
    for name in PACKAGE:
        (target / name).write_bytes((source / name).read_bytes())
    assert scan(client)["status"] == "completed"
    result = client.get(API + "/resources?kind=design_system&q=airbnb").json()
    item = result["items"][0]
    assert item["cover_id"]
    assert client.get(API + "/resources?kind=design_style&q=rounded").json()["total"] == 1
    endpoint = API + "/resources/" + item["id"] + "/package"
    with ZipFile(BytesIO(client.get(endpoint).content)) as package:
        assert len(package.namelist()) == 5
        for name in PACKAGE:
            assert package.read("airbnb/" + name) == (target / name).read_bytes()
    (target / "index.html").write_text("已变更", encoding="utf8")
    assert client.get(endpoint).status_code == 409
    (target / "index.html").unlink()
    assert scan(client)["status"] == "completed"
    assert client.get(endpoint).status_code == 409


def test_query_and_links(env):
    client, root, _, _ = env
    folder = root / "content/design-systems/test"
    (folder / "style.yaml").write_text(
        "brand: Test\nstyleName: 细线风\nsummary: 暗色背景\ntags: [面板]\n"
        "aliases: [SaaS]\noverview: Dark panels",
        encoding="utf8",
    )
    assert scan(client)["counts"]["created"] == 2
    resp = client.get(
        API + "/resources", params={"q": "暗色 saas", "tag": "面板", "limit": 1}
    )
    assert resp.json()["total"] == 2 and len(resp.json()["items"]) == 1
    item = client.get(API + "/resources?kind=design_style").json()["items"][0]
    detail = client.get(API + "/resources/" + item["id"]).json()
    assert detail["related"][0]["kind"] == "design_system"
    assert client.get(API + "/resources?q=%25").json()["total"] == 0
    assert client.get(API + "/resources?page=0").status_code == 422
    assert client.get(API + "/resources/" + str(uuid4())).status_code == 404
    assert client.get(API + "/catalog/counts").json() == {
        "design_style": 1,
        "design_system": 1,
    }


def test_local_changes_and_refresh(env):
    client, _, sample, _ = env
    scan(client)
    uid = client.get(API + "/resources").json()["items"][0]["id"]
    url = API + "/resources/" + uid
    assert client.patch(url, json={"status": "published"}).status_code == 422
    assert client.patch(url, json={"title": "不允许"}).status_code == 422
    assert client.patch(url, json={"status": "rejected"}).status_code == 409
    assert (
        client.patch(
            url, json={"notes": "保留", "favorite": True, "status": "review"}
        ).status_code
        == 200
    )
    assert scan(client)["counts"]["unchanged"] == 1
    sample.write_text("新版本", encoding="utf8")
    assert scan(client)["counts"]["changed"] == 1
    result = client.get(url).json()
    assert result["favorite"] and result["notes"] == "保留"
    assert result["version"] == 2 and result["status"] == "draft"
    assert client.patch(url, json={"status": "archived"}).status_code == 200
    assert client.patch(url, json={"status": "draft"}).status_code == 200
    assert len(client.get(url + "/changes").json()) == 5


def test_file_integrity_and_rollback(env):
    client, root, sample, sessions = env
    scan(client)
    with sessions() as db:
        file_id = db.scalar(select(ResourceFile.id))
    url = API + "/files/" + file_id
    response = client.get(url)
    assert response.content == sample.read_bytes()
    assert response.headers["content-type"].startswith("text/plain")
    assert "sandbox" in response.headers["content-security-policy"]
    assert (
        "attachment"
        in client.get(url + "?download=true").headers["content-disposition"]
    )
    sample.write_text("changed", encoding="utf8")
    assert client.get(url).status_code == 409
    folder = root / "content/instances/new"
    folder.mkdir(parents=True)
    (folder / "asset.yaml").write_text(
        "title: 示例\ncategory: 教学\nfiles: [{path: ../../secret.md, role: guide}]",
        encoding="utf8",
    )
    assert scan(client)["status"] == "failed"
    assert client.get(url).status_code == 409
    assert client.get(API + "/resources").json()["total"] == 1
    with sessions() as db:
        db.get(ResourceFile, file_id).path = "../outside.md"
        db.commit()
    assert client.get(url).status_code == 404


def test_duplicate_job(env):
    client, _, _, sessions = env
    with sessions() as db:
        service.reserve(db)
    assert client.post(API + "/catalog/reindex").status_code == 409


def test_missing_reappears(env):
    client, project, _, sessions = env
    directory = project / "content/instances/new"
    directory.mkdir(parents=True)
    (directory / "index.html").write_text("演示", encoding="utf8")
    manifest = directory / "asset.yaml"
    content = "title: 示例\ncategory: 教学\nfiles: [{path: index.html, role: preview}]"
    manifest.write_text(content, encoding="utf8")
    assert scan(client)["counts"]["created"] == 2
    with sessions() as db:
        uid = db.scalar(select(Resource.id).where(Resource.kind == "instance"))
    manifest.unlink()
    assert scan(client)["counts"]["missing"] == 1
    assert (
        client.get(API + "/resources?available=false").json()["items"][0]["id"] == uid
    )
    manifest.write_text(content, encoding="utf8")
    assert scan(client)["counts"]["changed"] == 1
    assert client.get(API + "/resources/" + uid).json()["available"]


def test_cors(env):
    client, *_ = env
    for origin, expected in [
        ("http://127.0.0.1:5173", 200),
        ("https://outside.invalid", 400),
    ]:
        response = client.options(
            API + "/resources",
            headers={"origin": origin, "access-control-request-method": "GET"},
        )
        assert response.status_code == expected


def test_untrusted_origin_cannot_start_scan(env):
    client, *_ = env
    response = client.post(
        API + "/catalog/reindex", headers={"Origin": "https://outside.invalid"}
    )
    assert response.status_code == 403


def test_failed_sync_preserves_previous_snapshot(env):
    client, _, sample, sessions = env
    scan(client)
    with sessions() as db:
        item = db.scalar(select(Resource))
        uid = item.id
        item.status = "published"
        db.commit()
    sample.write_text("未经审核的新稿", encoding="utf8")
    assert scan(client)["status"] == "failed"
    data = client.get(API + "/resources/" + uid).json()
    assert data["status"] == "published" and data["version"] == 1
    assert client.get(API + "/files/" + data["files"][0]["id"]).status_code == 409


def test_thumbnail_is_opt_in_and_checks_version(env):
    client, _, sample, _ = env
    cover = sample.with_name("directory-hero.webp")
    cover.write_bytes(b"RIFF\x04\x00\x00\x00WEBP")
    assert scan(client)["status"] == "completed"
    row = client.get(API + "/resources").json()["items"][0]
    url = API + "/files/" + row["cover_id"]
    assert "attachment" in client.get(url).headers["content-disposition"]
    assert client.get(url + "?thumbnail=true").headers["content-type"] == "image/webp"
    cover.write_bytes(b"<script>hello</script>")
    assert client.get(url + "?thumbnail=true").status_code == 409
    assert scan(client)["status"] == "completed"
    row = client.get(API + "/resources").json()["items"][0]
    result = client.get(API + "/files/" + row["cover_id"] + "?thumbnail=true")
    assert "attachment" in result.headers["content-disposition"]


def test_workbenches_are_instances_with_stable_links():
    import json
    from app.database.models.resources import stable_id

    root = Path(__file__).resolve().parents[3]
    records = inventory(root)
    public = json.loads((root / "tools/pages-public.json").read_text("utf8"))
    pages = json.loads((root / "content/catalog/page-patterns.json").read_text("utf8"))
    single_pages = {item["slug"] for item in pages["items"]}
    demos = json.loads((root / "content/catalog/workbench-instances.json").read_text("utf8"))
    assert len(demos["items"]) == 4
    for item in demos["items"]:
        key = "instance:" + item["slug"]
        assert item["slug"] not in single_pages
        assert "page_pattern:" + item["slug"] not in records
        assert key in public and records[key]["values"]["kind"] == "instance"
        assert stable_id(key) == stable_id("page_pattern:" + item["slug"])
        assert records[key]["files"][0]["role"] == "preview"
        assert any(f["role"] == "cover" and "content/" + f["path"] == item["coverPath"] for f in records[key]["files"])
