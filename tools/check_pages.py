"""验收纯静态发布物，以无 API 的 HTTP 文件服务模拟 GitHub Pages。"""

import argparse
import json
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from zipfile import ZipFile

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
FILES = {"cover.webp", "index.html", "DESIGN.md", "DESIGN.zh.md", "metadata.yaml"}


class StaticHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def check_files(site):
    catalog = json.loads((site / "catalog.json").read_text("utf8"))
    systems = [r for r in catalog if r["kind"] == "design_system"]
    public = set(json.loads((ROOT / "tools/pages-public.json").read_text("utf8")))
    assert {r["kind"] + ":" + r["slug"] for r in catalog if r["kind"] != "design_style"} == public
    assert {r["slug"] for r in catalog if r["kind"] == "design_style"} == {r["slug"] for r in systems}
    assert systems
    assert len({r["id"] for r in catalog}) == len(catalog)
    allowed = {"index.html", "catalog.json", "favicon.svg"}
    for row in catalog:
        assert not row.get("favorite")
        for f in row["files"]:
            name = f["url"]
            allowed.add(name)
            assert (site / name).read_bytes() == (ROOT / "content" / f["path"]).read_bytes()
    for r in systems:
        slug = r["slug"]
        filename = "packages/" + slug + ".zip"
        allowed.add(filename)
        with ZipFile(site / filename) as z:
            assert set(z.namelist()) == {slug + "/" + n for n in FILES}
            for n in FILES:
                assert z.read(slug + "/" + n) == (ROOT / "content/design-systems" / slug / n).read_bytes()
    for p in site.rglob("*"):
        if p.is_file():
            rel = p.relative_to(site).as_posix()
            assert rel in allowed or (p.parent == site / "assets" and p.suffix in {".js", ".css"}), rel
    print(f"静态目录通过，共 {len(catalog)} 项，{len(systems)} 套五文件包", flush=True)
    return systems


def drive(url, chrome, system, site):
    with sync_playwright() as engine:
        browser = engine.chromium.launch(executable_path=str(chrome))
        try:
            page = browser.new_page(viewport={"width": 1366, "height": 850})
            page.set_default_timeout(14000)
            issues = []
            page.on("pageerror", lambda exc: issues.append(str(exc)[:120]))
            page.on("request", lambda req: issues.append(req.method) if
                    (req.url.startswith("http") and (not req.url.startswith(url) or "/api/" in req.url or req.method != "GET")) else None)
            page.on("response", lambda res: issues.append(res.status) if res.status >= 400 else None)
            page.goto(url)
            catalog = json.loads((site / "catalog.json").read_text("utf8"))
            demos = [item for item in catalog if item["kind"] == "instance"]
            pages = [item for item in catalog if item["kind"] == "page_pattern"]
            if not pages:
                page.goto(url.split("#")[0] + "#/pages")
                expect(page.get_by_text("暂未收录独立页面模板")).to_be_visible()
                page.get_by_role("link", name="查看完整系统演示").click()
                expect(page.locator("main .card")).to_have_count(len(demos))
                page.goto(url.split("#")[0] + "#/")
            # 必须从列表进入并检查实际内容，避免只有浮动演示条也被判为正常。
            markers = {
                "series-archive-console": "系列资料库",
                "media-vault-workbench": "欢迎使用 CineVault Studio",
                "folio-download-console": "已扫描",
                "game-catalog-desk": "25,418",
                "interaction-workshop": "搜索恢复",
            }
            for demo in demos:
                if demo["slug"] not in markers:
                    continue
                page.goto(url.split("#")[0] + "#/instances")
                card = page.locator('main .card a[href="#/asset/' + demo["id"] + '"]')
                cover = next(f for f in demo["files"] if f["role"] == "cover")
                assert demo["cover_id"] == cover["id"]
                image = card.locator("img")
                expect(image).to_be_visible()
                image.evaluate("img => img.decode()")
                assert image.evaluate("(img, path) => img.naturalWidth > 0 && new URL(img.src).pathname.endsWith(path)", cover["url"])
                card.click()
                frame = page.frame_locator("main iframe")
                expect(frame.locator("body")).to_contain_text(markers[demo["slug"]])
                if demo["slug"] == "series-archive-console":
                    frame.get_by_text("采集中心", exact=True).first.click()
                    expect(frame.locator("body")).not_to_contain_text("系列资料库")
                    page.get_by_label("重置预览").click()
                    expect(frame.locator("body")).to_contain_text("系列资料库")
            page.goto(url.split("#")[0] + "#/")
            page.locator('.metrics a[href="#/design-systems"]').click()
            page.get_by_role("button", name="风格视图").click()
            page.get_by_label("筛选资源").fill(system["slug"])
            link = page.locator('.card a[href="#/design-systems/' + system["id"] + '"]')
            expect(link).to_be_visible()
            expect(link.locator("img")).to_be_visible()
            page.wait_for_function("document.querySelector('.card img')?.naturalWidth > 0")
            save = link.locator("..").locator(".save")
            save.click()
            expect(save).to_have_attribute("aria-pressed", "true")
            page.reload()
            expect(save).to_have_attribute("aria-pressed", "true")
            page.get_by_role("button", name="资源视图").click()
            link.click()
            page.reload()
            iframe = page.locator("iframe")
            expect(iframe).to_have_attribute("sandbox", "allow-scripts")
            frame = page.frame_locator("iframe")
            expect(frame.locator(".hero h1")).to_have_text(system["attributes"]["styleName"])
            buttons = frame.locator("nav button")
            expect(buttons).to_have_count(4)
            for i in (1, 2, 3, 0):
                buttons.nth(i).click()
                expect(buttons.nth(i)).to_have_attribute("aria-current", "page")
            page.locator("details.packageMenu summary").click()
            for label, name in [("独立 HTML", "index.html"), ("英文 DESIGN.md", "DESIGN.md"), ("完整资源包 ZIP", None)]:
                with page.expect_download() as pending:
                    page.get_by_text(label, exact=True).click()
                artifact = pending.value
                if name:
                    data = ROOT / "content/design-systems" / system["slug"] / name
                    assert artifact.path().read_bytes() == data.read_bytes()
                    assert artifact.suggested_filename.endswith(Path(name).suffix)
                else:
                    with ZipFile(artifact.path()) as z:
                        assert len(z.namelist()) == 5
            with page.expect_popup() as popup:
                page.get_by_label("独立窗口打开").click()
            expect(popup.value.frame_locator("iframe").locator(".hero h1")).to_be_visible()
            popup.value.close()
            # 模拟下一版沿用文件 ID、更新文件内容，验证当前详情可以直接刷新。
            if url.startswith("http://127.0.0.1:"):
                new_name = "新版示例"
                catalog = json.loads((site / "catalog.json").read_text("utf8"))
                changed = next(row for row in catalog if row["id"] == system["id"])
                preview = next(f for f in changed["files"] if f["role"] == "preview")
                changed["updated_at"] = "revision-2"
                preview.update(sha256="fixture-2", url="files/revision-2.txt")
                page.route(url + "catalog.json", lambda route: route.fulfill(json=catalog))
                page.route(url + preview["url"], lambda route: route.fulfill(
                    body=f'<div class="hero"><h1>{new_name}</h1></div>', content_type="text/plain"))
                page.get_by_label("刷新在线资源").click()
                expect(frame.locator(".hero h1")).to_have_text(new_name, timeout=4000)
                print("同路径更新已加载新版本", flush=True)
            page.locator('a[aria-label="返回设计系统列表"],a[aria-label="返回设计风格列表"]').click()
            expect(save).to_have_attribute("aria-pressed", "true")
            save.click()
            expect(save).to_have_attribute("aria-pressed", "false")
            page.locator('aside a[href="#/recent"]').click()
            expect(link).to_be_visible()
            page.get_by_label("刷新在线资源").click()
            expect(page.get_by_role("status")).to_contain_text("已同步")
            assert not issues, issues
            print("静态站通过，搜索、收藏、刷新、沙箱四入口、下载、历史与索引刷新均正常，无 API 请求", flush=True)
        finally:
            browser.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    parser.add_argument("--chrome", required=True, type=Path)
    parser.add_argument("--url")
    args = parser.parse_args()
    site = args.site.resolve()
    systems = check_files(site)
    if args.url:
        drive(args.url, args.chrome, systems[0], site)
    else:
        handler = partial(StaticHandler, directory=str(site.parent))
        with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
            threading.Thread(target=server.serve_forever, daemon=True).start()
            try:
                drive(f"http://127.0.0.1:{server.server_port}/{site.name}/", args.chrome, systems[0], site)
            finally:
                server.shutdown()
