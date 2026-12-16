"""从项目根目录运行，浏览本机统一平台的每套设计系统，不修改库。"""

import argparse
from collections import Counter
from pathlib import Path

from playwright.sync_api import sync_playwright

parser = argparse.ArgumentParser()
parser.add_argument("--chrome", required=True)
parser.add_argument("--port", type=int, default=5173)
args = parser.parse_args()
site = f"http://127.0.0.1:{args.port}"
stats = Counter()
errors = []
with sync_playwright() as playwright:
    browser = playwright.chromium.launch(executable_path=args.chrome)
    page = browser.new_page()
    page.set_default_timeout(6000)
    page.on("pageerror", lambda error: errors.append(str(error)[:160]))
    page.goto(site)
    page.wait_for_selector(".metrics")
    for kind in ["design_style", "design_system"]:
        result = page.request.get(
            f"{site}/api/v1/resources?kind={kind}&limit=100"
        ).json()
        stats[kind] = result["total"]
    rows = result["items"]
    for n in range(2, (result["total"] + 99) // 100 + 1):
        rows.extend(
            page.request.get(
                f"{site}/api/v1/resources?kind=design_system&limit=100&page={n}"
            ).json()["items"]
        )
    assert rows
    for row in rows:
        slug = row["slug"]
        try:
            page.goto(site + "/design-systems/" + row["id"])
            if Path("content/design-systems", slug, "metadata.yaml").is_file():
                viewer = page.locator(".packageViewer iframe")
                viewer.wait_for()
                assert viewer.get_attribute("sandbox") == "allow-scripts"
                frame = page.frame_locator(".packageViewer iframe")
                frame.locator(".hero h1").wait_for()
                assert frame.locator(".hero h1").inner_text() in row["title"]
                tabs = frame.locator("nav button")
                assert tabs.count() == 4
                assert frame.locator("#copy").is_enabled()
                stats["可复制"] += 1
                tabs.nth(1).click()
                assert frame.locator("article section").count() == 10
                stats["有色块"] += int(frame.locator(".color i").count() > 0)
                stats["结构化字体"] += int(frame.locator("#typeSample").count() > 0)
                tabs.nth(2).click()
                frame.get_by_text("中英对照", exact=True).click()
                frame.locator(".parallel").first.wait_for()
                stats["可对照"] += 1
                tabs.nth(3).click()
                frame.locator(".case").wait_for()
                stats["四入口"] += 1
                continue
            page.wait_for_selector(".intro")
            assert page.locator(".intro h2").inner_text() in row["title"]
            spec = Path("content/design-systems", slug, "specification/DESIGN.md")
            assert page.locator(".primary").is_enabled() == spec.is_file()
            stats["可复制"] += int(spec.is_file())
            tabs = page.locator(".tabs a")
            assert tabs.count() == 4
            tabs.nth(1).click()
            page.wait_for_selector(".topic")
            assert page.locator(".topic").count() == 10
            stats["有色块"] += int(page.locator(".swatches i").count() > 0)
            stats["结构化字体"] += int(page.locator("#p2 .type").count() > 0)
            tabs.nth(2).click()
            page.wait_for_selector(".paper .md")
            if page.get_by_text("中英对照", exact=True).is_enabled():
                page.get_by_text("中英对照", exact=True).click()
                page.wait_for_selector(".pair")
                stats["可对照"] += 1
            tabs.nth(3).click()
            frame = page.locator(".viewer iframe")
            frame.wait_for()
            assert frame.get_attribute("sandbox") == "allow-scripts"
            stats["四入口"] += 1
        except Exception as exc:
            errors.append(f"{slug} {str(exc)[:120]}")
        if errors:
            print(errors[-1], flush=True)
        if stats["四入口"] % 10 == 0:
            print(stats, flush=True)
    browser.close()
print(stats, errors)
if errors:
    raise SystemExit(1)
