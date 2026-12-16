"""核对第三阶段资产路径、目录快照、Git 索引与运行库。只读执行。"""

# ruff: noqa: E402
import hashlib
import re
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json
import sqlite3
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "app/backend"))

from app.modules.resources.catalog import PROJECT, inventory
from app.database.models.resources import stable_id
from app.database.session import engine


def read(path):
    return json.loads((ROOT / path).read_text("utf-8-sig"))


class Dependencies(HTMLParser):
    """检查静态页面的本地资源和模块导入，不执行脚本。"""

    def __init__(self, file):
        super().__init__()
        self.file = file
        self.count = 0
        self.code = False

    def check(self, reference):
        parsed = urlsplit(reference)
        if parsed.scheme or parsed.netloc or not parsed.path or reference.startswith('/'):
            return
        target = (self.file.parent / unquote(parsed.path)).resolve()
        if not target.is_relative_to(ROOT) or not target.is_file():
            raise ValueError(f"{self.file.name} 的相对资源不存在：{reference[:100]}")
        self.count += 1

    def handle_starttag(self, tag, attrs):
        self.code = tag in ('style', 'script')
        for key, value in attrs:
            if value and (key == 'src' or (tag == 'link' and key == 'href')):
                self.check(value)

    def handle_endtag(self, tag):
        if tag in ('style', 'script'):
            self.code = False

    def handle_data(self, data):
        if self.code:
            for path in re.findall(r"""(?:@import\s+|from\s+|import\s*\(?\s*|url\(\s*)["'](\.{1,2}/[^"']+)["']""", data):
                self.check(path)


def legacy_dependencies():
    for link in ('script/start-webui.bat','script/check-env.bat','script/install-env.bat'):
        if not (ROOT/link).with_suffix('.ps1').is_file():
            raise ValueError('批处理配套入口缺失：'+link)
    for script in (ROOT/'script').glob('*.ps1'):
        for name in re.findall(r"""Join-Path\s+\$PSScriptRoot\s+['"]([\w.-]+\.ps1)['"]""",script.read_text('utf-8-sig'),re.I):
            if not (script.parent/name).is_file():
                raise ValueError('脚本引用缺失：'+name)
    pages = [ROOT/'docs/prototypes'/name for name in ('preview.html','local-preview.html')]
    pages.extend((ROOT/'content').rglob('*.html'))
    for path in pages:
        parser=Dependencies(path)
        parser.feed(path.read_text('utf-8-sig'))
        parser.close()
    print(f"已检查 {len(pages)} 个页面的静态相对资源和脚本导入，另核对批处理与 PowerShell 引用。")


def verify():
    if PROJECT != ROOT:
        raise ValueError("归档比对必须在仓库默认资源根运行")
    records = inventory(ROOT)
    legacy_dependencies()
    expected = {f["path"]: f["sha256"] for r in records.values() for f in r["files"]}
    if engine.dialect.name != "sqlite":
        raise ValueError("该工具只核对 SQLite")
    database = Path(engine.url.database).resolve()
    with sqlite3.connect(database.as_uri() + "?mode=ro", uri=True) as db:
        if (
            db.execute("PRAGMA integrity_check").fetchall() != [("ok",)]
            or db.execute("PRAGMA foreign_key_check").fetchall()
        ):
            raise ValueError("SQLite 完整性或外键检查失败")
        indexed = dict(
            db.execute(
                "SELECT path,sha256 FROM resource_files JOIN resources ON resources.id=resource_files.resource_id WHERE available=1"
            )
        )
        actual = dict(
            db.execute("SELECT id,fingerprint FROM resources WHERE available=1")
        )
        if indexed != expected or actual != {
            stable_id(k): r["fingerprint"] for k, r in records.items()
        }:
            raise ValueError("运行库与磁盘快照不一致，请检查后重新扫描")
    old = read("content/catalog/design-systems.json")["items"]
    paths = [
        x
        for row in old
        for key in ("specificationFiles", "localizedFiles")
        for x in row[key]
    ]
    entries = (
        subprocess.check_output(
            ["git", "ls-files", "-s", "-z", "--", "content/design-systems"], cwd=ROOT
        )
        .decode()
        .split("\0")
    )
    blobs = {line.split("\t", 1)[1]: line.split()[1] for line in entries if line}
    for item in paths:
        if (
            blobs.get(item["path"]) != item["blobSha"]
            or item["path"].removeprefix("content/") not in indexed
        ):
            raise ValueError("旧目录映射与 Git 索引不一致：" + item["path"])
    for entry in read("manifest.json")["actions"].values():
        if "path" in entry and not (ROOT / entry["path"]).is_file():
            raise ValueError("Manifest 中的启动文件不存在")
    for path in (
        "script/start-webui.ps1",
        "app/preview_server.py",
        "docs/prototypes/preview.html",
        "docs/prototypes/local-preview.html",
    ):
        if not (ROOT / path).is_file():
            raise ValueError("旧入口缺失：" + path)
    source = ROOT / "docs/prototypes/interaction-workshop.html"
    if (
        hashlib.sha256(source.read_bytes()).hexdigest()
        != indexed["instances/interaction-workshop/index.html"]
    ):
        raise ValueError("教学实例与已登记的原型来源不一致")
    drafts = yaml.safe_load(
        (ROOT / "docs/product/design-system-style-drafts.yaml").read_text("utf8")
    )
    for slug, example in drafts.items():
        current = yaml.safe_load(
            (ROOT / "content/design-systems" / slug / "style.yaml").read_text("utf8")
        )
        if any(current.get(k) != v for k, v in example.items()):
            print(f"提示：{slug} 的风格资料已与历史草稿不同，请确认版本")
    print(
        f"核对完成：{len(records)} 项，{len(indexed)} 份文件，{len(paths)} 条旧 Git 映射；外键和完整性正常。"
    )


if __name__ == "__main__":
    verify()
