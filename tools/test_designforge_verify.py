"""使用项目临时目录中的虚拟设计系统验证正反例，不写入正式资源。"""
import json
import os
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

import yaml
from PIL import Image

from designforge_verify import FILES, ROOT, TABS, TOPICS, audit, check_database, digest, reconcile, report

PARAMS = """colors: {primary: '#ffffff'}
typography: {size: 20px}
spacing: {md: 12px}
rounded: {md: 14px}
components: {card: {radius: '{rounded.md}'}}
"""
SPEC = "---\n" + PARAMS + "---\n## Overview\nWhite card.\n"


class Package(unittest.TestCase):
    def setUp(self):
        cache = ROOT / ".runtime"
        cache.mkdir(exist_ok=True)
        tmp = tempfile.TemporaryDirectory(dir=cache)
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name) / "demo"
        self.folder.mkdir()
        self.write("DESIGN.md", SPEC)
        self.write("DESIGN.zh.md", "## 概览\n白色卡片。\n```yaml\n---\n" + PARAMS + "---\n```\n")
        Image.new("RGB", (1440, 900), "white").save(self.folder / "cover.webp", lossless=True)
        self.html = """<!doctype html><meta charset="utf-8"><style>
        :root{--primary:#fff;--typography-size:20px;--spacing-md:12px;--rounded-md:14px}
        body{margin:0} @keyframes shift{to{opacity:.5}} #motion{animation:shift 2s infinite}
        </style><header><nav>""" + "".join(f'<button onclick="show({n})">{t}</button>' for n, t in enumerate(TABS)) + """
        </nav><button id="copy">复制 DESIGN.md</button></header><main>
        <div data-page="home"><h1>白底卡片风</h1>留白配圆角</div>
        <div hidden><aside>目录</aside><span class="term">解释</span>
        <i data-token="components.card.radius" data-value="{rounded.md}"></i>
        <b data-token="rounded.md" data-value="14px" data-css-property="border-radius" style="border-radius:14px">卡片</b>
        <p data-rule="card">White card.</p>""" + "".join(f"<section><h2>{t}</h2></section>" for t in TOPICS) + """
        <div id="motion">循环</div><button id="pause" onclick="let a=motion.getAnimations()[0];a.playState==='running'?a.pause():a.play()">暂停</button>
        <input type="range" id="rx"></div>
        <div hidden><span class="term">解释</span>
        <button onclick="pair.className='';en.hidden=false;cn.hidden=true">英文</button>
        <button onclick="pair.className='';en.hidden=true;cn.hidden=false">中文</button>
        <button onclick="pair.className='pair';en.hidden=false;cn.hidden=false">中英对照</button>
        <div id="pair">
        <section id="en" lang="en"><h2>Overview</h2><p data-rule="card">White card.</p></section>
        <section id="cn" hidden><h2>概览</h2>白色卡片</section></div></div>
        <div hidden>相关实例及样张</div></main><textarea hidden></textarea><script>
        const spec = """ + json.dumps(SPEC) + """
        function show(n){[...document.querySelector('main').children].forEach((el,i)=>el.hidden=i!==n)}
        document.querySelector('#copy').onclick=async()=>{try{await navigator.clipboard.writeText(spec)}
        catch{let field=document.querySelector('textarea');field.hidden=false;field.value=spec}}
        </script>"""
        self.write("index.html", self.html)
        h = digest(self.folder / "index.html")
        self.meta = dict(schemaVersion=3, id="demo", type="design-system", brand="Demo", status="draft",
                         style=dict(name="白底卡片风", nameEn="White cards", summary="留白配圆角", tags=["圆角"],
                                    aliases=["亮色"], suitableFor=["展示"], unsuitableFor=["密集表格"]),
                         source=dict(url="https://example.invalid", license="测试", verifiedAt="2026-12-14"),
                         version=dict(template=3), relations=dict(pages=[]), workflow=dict(mode="compare"),
                         validation=dict(status="pending"),
                         files={k: v for k, v in FILES.items() if k != "metadata"},
                         cover=dict(generatedAt="2026-12-14", viewport=dict(width=1440, height=900),
                                    templateVersion=3, status="ready"),
                         sync=dict(htmlHash=h, coverSourceHash=h, status="synced",
                                   specificationHash=digest(self.folder / "DESIGN.md"),
                                   translationHash=digest(self.folder / "DESIGN.zh.md")))
        self.save()

    def save(self):
        self.write("metadata.yaml", yaml.safe_dump(self.meta, allow_unicode=True))

    def write(self, name, text):
        (self.folder / name).write_bytes(text.encode())

    def test_static_and_read_only(self):
        before = {p: digest(p) for p in self.folder.iterdir()}
        row = audit(self.folder)
        self.assertEqual((row["errors"], row["review"]), ([], []))
        self.assertTrue(row["unverified"])
        self.assertEqual(before, {p: digest(p) for p in self.folder.iterdir()})

    def test_conflict_and_cover(self):
        self.write("index.html", self.html.replace("14px", "18px"))
        self.write("DESIGN.md", SPEC.replace("14px", "16px"))
        errors = " ".join(audit(self.folder)["errors"])
        for term in ("conflict", "cover_outdated", "rounded.md", "16px", "18px"):
            self.assertIn(term, errors)

    def test_old_package(self):
        for name in FILES.values():
            (self.folder / name).unlink()
        (self.folder / "localized").mkdir()
        (self.folder / "specification").mkdir()
        self.write("localized/preview.html", self.html)
        self.write("specification/DESIGN.md", SPEC)
        self.write("style.yaml", "styleName: 测试")
        row = audit(self.folder)
        self.assertEqual(row["layout"], "旧格式")
        self.assertEqual(len(row["missing"]), 5)
        self.assertEqual(report([row], [])["items"][0]["result"], "待复核")

    def test_missing_translation(self):
        (self.folder / "DESIGN.zh.md").rename(self.folder / "DESIGN.zh-en.md")
        row = audit(self.folder)
        self.assertIn("DESIGN.zh.md", row["missing"])
        self.assertTrue(row["errors"])

    def test_mismatched_rules_and_navigation(self):
        self.write("index.html", self.html.replace("White card.", "Red card.", 1).replace("相关实例", "第五页")
                   + '<img src="../other/cover.webp"><img src="assets/lost.png">')
        errors = " ".join(audit(self.folder)["errors"])
        for item in ("共享描述", "主导航", "相对路径", "缺少依赖"):
            self.assertIn(item, errors)

    def test_metadata_and_assets(self):
        self.meta["brand"] = "白底卡片风"
        self.meta["cover"]["dependencies"] = {"assets/bad.png": "old"}
        self.meta["files"]["specification"] = "DESIGN.zh-en.md"
        self.save()
        self.write("cover.webp", "错误图片")
        errors = " ".join(audit(self.folder)["errors"])
        for item in ("品牌", "封面依赖", "files.specification", "WebP"):
            self.assertIn(item, errors)

    def test_duplicate_and_missing_index(self):
        rows = [audit(self.folder), audit(self.folder)]
        notes = reconcile(rows, {"count": 1, "items": [{"slug": "gone", "id": "other"}]})
        self.assertIn("gone", notes[0])
        self.assertTrue(all(r["errors"] for r in rows))

    def test_invalid_yaml(self):
        self.write("metadata.yaml", "id: one\nid: two\n")
        self.assertIn("重复键", str(audit(self.folder)["errors"]))

    def test_sqlite_readonly_and_gaps(self):
        row = audit(self.folder)
        db = self.folder.parent / "test.db"
        with closing(sqlite3.connect(db)) as connection:
            connection.executescript("""
            CREATE TABLE resources(id, kind, slug, available);
            CREATE TABLE resource_files(resource_id, path, sha256);
            INSERT INTO resources VALUES(1, 'design_system', 'demo', 1),
                                        (2, 'design_system', 'gone', 1),
                                        (3, 'design_system', 'archived', 0);
            """)
            for name, sha in row["sha256"].items():
                if name != "DESIGN.md":
                    connection.execute("INSERT INTO resource_files VALUES(1,?,?)",
                                       ("design-systems/demo/" + name, "old" if name == "index.html" else sha))
            connection.commit()
        before = digest(db)
        self.assertEqual(check_database([row], db), [])
        self.assertEqual(row["database"], dict(available=True, matched=3, missing=["DESIGN.md"], stale=["index.html"]))
        self.assertEqual(report([row], [])["database"], dict(available=1, matchedFiles=3, missingFiles=1, staleFiles=1))
        notes = check_database([audit(self.folder)], db, full=True)
        self.assertEqual(len(notes), 1)
        self.assertIn("gone", notes[0])
        self.assertEqual(digest(db), before)

    def test_missing_database_does_not_create_it(self):
        db = self.folder.parent / "absent.db"
        with self.assertRaises(ValueError):
            check_database([audit(self.folder)], db)
        self.assertFalse(db.exists())

    def test_translation_value_and_semantics(self):
        params = PARAMS + "shape: {value: 14px, state: active, description: Card}\n"
        self.write("DESIGN.md", SPEC.replace(PARAMS, params))
        self.write("DESIGN.zh.md", "---\n" + params.replace("12px", "20px") + "---\n## 概览")
        self.write("index.html", self.html + '<i data-token="shape.value" data-value="14px" '
                   'data-state="disabled" data-description="Button"></i>')
        errors = " ".join(audit(self.folder)["errors"])
        for term in ("spacing.md", "shape.state", "shape.description", "disabled", "Button"):
            self.assertIn(term, errors)

    def test_cover_comparison(self):
        import io
        from designforge_verify_browser import compare_cover
        image = io.BytesIO()
        Image.new("RGB", (1440, 900), "white").save(image, format="PNG")
        self.assertEqual(compare_cover(self.folder / "cover.webp", image.getvalue()), 0)
        Image.new("RGB", (640, 400), "white").save(self.folder / "cover.webp", lossless=True)
        self.assertIsNone(compare_cover(self.folder / "cover.webp", image.getvalue()))

    @unittest.skipUnless(os.getenv("DF_CHROME"), "设置非系统盘 DF_CHROME 后运行离线浏览器回归")
    def test_missing_english_cannot_copy(self):
        from designforge_verify_browser import verify
        chrome = Path(os.environ["DF_CHROME"])
        self.assertNotEqual(chrome.resolve().drive.upper(), "C:")
        (self.folder / "DESIGN.md").unlink()
        row = audit(self.folder)
        verify(self.folder, row, chrome)
        self.assertIn("缺稿时复制仍可用", str(row["errors"]))

    @unittest.skipUnless(os.getenv("DF_CHROME"), "设置非系统盘 DF_CHROME 后运行离线浏览器回归")
    def test_offline(self):
        from designforge_verify_browser import verify
        chrome = Path(os.environ["DF_CHROME"])
        self.assertNotEqual(chrome.resolve().drive.upper(), "C:")
        for changed in (False, True):
            if changed:
                self.write("index.html", self.html.replace("writeText(spec)", "writeText(spec.trim())")
                           .replace("border-radius:14px", "border-radius:19px")
                           .replace("<h2>Overview</h2>", "<h2>Other</h2>")
                           .replace("<h2>概览</h2>", "<h2>排版</h2>")
                           .replace("function show(n){", "function show(n){if(innerWidth<400 && n===1)return;"))
                self.meta["sync"]["htmlHash"] = self.meta["sync"]["coverSourceHash"] = digest(self.folder / "index.html")
                self.save()
            row = audit(self.folder)
            verify(self.folder, row, chrome)
            self.assertIn("已走查", str(row["evidence"]), row)
            self.assertIn("像素差异", str(row["review"]))
            if changed:
                self.assertIn("末尾换行", str(row["errors"]))
                self.assertIn("计算样式", str(row["errors"]))
                self.assertIn("英文 h2", str(row["review"]))
                self.assertIn("配对异常", str(row["review"]))
                self.assertIn("375px HTML参数化说明", str(row["errors"]))
            else:
                self.assertFalse(row["errors"], row)
                self.assertFalse(any("配对" in v or "错序" in v for v in row["review"]), row)
                self.assertIn("默认英文正文", str(row["evidence"]))


if __name__ == "__main__":
    unittest.main()
