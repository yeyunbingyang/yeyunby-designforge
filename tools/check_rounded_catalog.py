"""在已加载资源的 Pages 预览上检查融合卡片与原有列表。"""
import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright


def verify(page, url, output):
    page.goto(url.rstrip("/") + "/#/design-systems?mode=style")
    page.locator(".grid .card .cover").first.wait_for()
    for width, columns in [(1440, 3), (1080, 2)]:
        page.set_viewport_size({"width": width, "height": 920})
        grid = page.locator(".grid")
        assert grid.evaluate("el => getComputedStyle(el).gridTemplateColumns.split(' ').length") == columns
        assert page.evaluate("getComputedStyle(document.documentElement).backgroundColor") == "rgb(255, 255, 255)", "平台应使用白色画布"
        assert grid.locator(".info p").first.evaluate("el => getComputedStyle(el).webkitLineClamp") == "2"
        assert grid.locator(".cover").first.evaluate("el => parseFloat(getComputedStyle(el).borderRadius) >= 16")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        page.evaluate("Promise.all([...document.querySelectorAll('.cover')].filter(i=>i.complete).map(i=>i.decode()))")
        page.screenshot(path=output / f"catalog-{width}.png")
        print(width, columns, "OK")
    save = page.locator(".grid .save").first
    save.focus()
    assert save.evaluate("el => el.matches(':focus-visible')")
    save.press("Enter")
    page.locator('.save[aria-pressed="true"]').first.wait_for()
    save.press("Enter")
    page.locator('.save[aria-pressed="true"]').first.wait_for(state="detached")
    page.get_by_role("button", name="列表", exact=True).click()
    page.locator(".rows .card").first.wait_for()
    page.get_by_role("button", name="网格", exact=True).click()
    page.get_by_label("筛选资源").fill("Airbnb")
    page.locator(".grid .card").first.wait_for()
    assert page.locator(".grid .card").count() == 1
    page.locator(".grid .card a").first.click()
    page.locator("iframe[sandbox]").first.wait_for(state="attached")
    page.get_by_label("返回设计系统列表").click()
    assert page.get_by_label("筛选资源").input_value() == "Airbnb"
    page.get_by_label("筛选资源").fill("ITEM-1001-EMPTY")
    page.locator(".empty").first.wait_for()
    page.goto(url.rstrip("/") + "/#/")
    page.locator(".metrics").wait_for()
    page.set_viewport_size({"width": 1440, "height": 920})
    page.screenshot(path=output / "dashboard-light.png")
    print("OK")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as driver:
        browser = driver.chromium.launch(channel="chrome")
        tab = browser.new_page(reduced_motion="reduce")
        tab.set_default_timeout(6000)
        verify(tab, args.url, args.output)
        browser.close()
