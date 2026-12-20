"""用本地管理模式的目录读取器生成公开静态索引，不读取用户数据库。"""

import argparse
import json
import os
import re
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "app/backend"))
os.environ["DESIGNFORGE_DATA_DIR"] = str(ROOT / ".runtime/pages-build")
os.environ["DATABASE_URL"] = "sqlite:///:memory:"
os.environ["PYTHON_DOTENV_DISABLED"] = "1"

from app.modules.resources.catalog import PACKAGE, inventory, stable_id  # noqa: E402

# 仅导出平台当前使用的公开展示类型。演示页以纯文本保存，交由预览沙箱读取。
ROLES = {
    "design_system": set(role for role, _ in PACKAGE.values()),
    "design_style": set(),
    "page_pattern": {"preview"},
    "instance": {"preview", "cover"},
    "interaction": {"guide"},
}
ATTRS = {"brand", "styleName", "aliases", "overview", "schemaVersion", "version"}
PRIVATE = re.compile(
    rb"(?i)(?:[a-z]:[\\/]+(?:users|toolorbit|codexdata)[\\/]|/home/[^/\s]+/|"
    rb"-----BEGIN [^\n]*PRIVATE KEY-----|gh[pousr]_[\w]{36}|github_pat_[\w]{50,})"
)


def export(site):
    if not (site / "index.html").is_file() or not site.is_relative_to(ROOT / ".runtime"):
        raise ValueError("请先在项目 .runtime 下生成独立的 Pages 构建")
    files = site / "files"
    packages = site / "packages"
    files.mkdir()
    packages.mkdir()
    records = inventory(ROOT)
    public = set(json.loads((ROOT / "tools/pages-public.json").read_text("utf8")))
    # 同名风格仅随已选择的系统发布，未登记的新草稿保留在本机。
    public.update("design_style:" + key.split(":", 1)[1] for key in list(public)
                  if key.startswith("design_system:"))
    if public - records.keys():
        raise ValueError("公开清单包含缺失资源，请同步资源清单")
    rows = {}
    for key, record in records.items():
        info = record["values"]
        kind = info["kind"]
        if key not in public or kind not in ROLES:
            continue
        slug = info["slug"]
        attrs = info["attributes"]
        attributes = {k: v for k, v in attrs.items() if k in ATTRS}
        if "sync" in attrs:
            attributes["sync"] = {"status": attrs["sync"].get("status")}
        row = {
            **info, "id": stable_id(key), "attributes": attributes,
            "updated_at": record["fingerprint"],
            "status": record["status"], "tags": record["tags"],
            "sources": [{k: src[k] for k in ("origin", "owner", "license")}
                        for src in record["sources"] if src["origin"].startswith("https://")],
            "files": [], "related": [], "favorite": False,
        }
        rows[key] = row
        bundle = {}
        for f in record["files"]:
            if f["role"] not in ROLES[kind]:
                continue
            path = ROOT / "content" / f["path"]
            raw = path.read_bytes()
            if path.suffix != ".webp" and PRIVATE.search(raw):
                raise ValueError(f"文件含本机路径或敏感标记，请先核对 {f['id']}")
            if kind == "design_system":
                if path.parent != ROOT / "content/design-systems" / slug or path.name not in PACKAGE:
                    raise ValueError(f"资源不属于正式五文件 {slug}")
                bundle[path.name] = raw
            if f["role"] in {"metadata", "translation"}:
                continue
            ext = ".webp" if f["role"] == "cover" else ".txt"
            url = "files/" + f["id"] + "-" + f["sha256"][:16] + ext
            (site / url).write_bytes(raw)
            row["files"].append({**f, "url": url})
            if f["role"] == "cover":
                row["cover_id"] = f["id"]
        if kind == "design_system":
            if attrs.get("schemaVersion") != 3 or set(bundle) != set(PACKAGE):
                raise ValueError(f"缺少 v3 五文件 {slug}")
            with ZipFile(packages / (slug + ".zip"), "w", compression=ZIP_DEFLATED) as z:
                for name, content in bundle.items():
                    z.writestr(slug + "/" + name, content)
    for key, row in rows.items():
        for edge in records[key]["links"]:
            peer = rows.get(edge["target"])
            if peer is not None:
                for source, target in ((row, peer), (peer, row)):
                    source["related"].append({k: target[k] for k in ("id", "kind", "title")})
    items = sorted(rows.values(), key=lambda item: (item["title"], item["id"]))
    payload = json.dumps(items, ensure_ascii=False, separators=(",", ":")).encode()
    if PRIVATE.search(payload):
        raise ValueError("目录含本机路径或敏感标记")
    (site / "catalog.json").write_bytes(payload)
    print(f"已生成 {len(items)} 条静态索引、{len(list(packages.glob('*.zip')))} 个资源包")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    export(parser.parse_args().site.resolve())
