"""离线检查每套首页、封面、参数动效与减少动态效果。只写验收记录。"""

import argparse
import hashlib
import io
import json
from itertools import combinations
from pathlib import Path

from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

from designforge_check import LIB, ROOT
from refine_v3 import BATCHES, SCENES, check_originals, sha


def digest(data):
    return hashlib.sha256(data).hexdigest()


def pixels(data):
    return Image.open(io.BytesIO(data)).convert("RGB")


def inspect(page, slug):
    folder = LIB / slug
    errors = []
    page.on("console", lambda msg: errors.append(msg.text[:120]) if msg.type == "error" else None)
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.set_default_timeout(13000)
    page.goto((folder / "index.html").resolve().as_uri())
    page.evaluate("document.fonts.ready")
    page.evaluate("Promise.all([...document.images].map(i=>i.decode()))")
    home = page.locator(".exhibit")
    button = page.locator("#sceneSwitch")
    active = "(s)=>{const a=document.querySelector(s)?.getAnimations({subtree:true});return a?.length && a.every(t=>t.playState==='running')}"
    stopped = active.replace("running", "paused")
    page.wait_for_function(active, arg=".exhibit")
    cover = Image.open(folder / "cover.webp").convert("RGB")
    screen = pixels(page.screenshot(animations="disabled"))
    assert screen.size == cover.size
    # 动画图层的边缘在合成时可能有亚像素抗锯齿差异，记录误差并限制数量。
    histogram = ImageChops.difference(screen, cover).convert("L").histogram()
    mae = sum(i * count for i, count in enumerate(histogram)) / sum(histogram)
    large = sum(histogram[60:])
    assert mae < 0.15 and large < sum(histogram)*0.0005, (mae, large)
    button.click()
    page.wait_for_function(stopped, arg=".exhibit")
    artwork = home.locator(".signature")
    pose = artwork.evaluate("e=>[...e.querySelectorAll('[data-pose]')].map(g=>[g.dataset.pose,g.dataset.phase,g.style.transformOrigin])")
    assert pose and artwork.evaluate("e=>[...e.querySelectorAll('[data-pose]')].every(g=>CSS.supports('transform',g.dataset.pose))")
    frames = []
    for t in (650, 2950):
        home.evaluate("(e,t)=>e.getAnimations({subtree:true}).forEach(a=>a.currentTime=t)", t)
        frames.append(pixels(artwork.screenshot()))
    delta = ImageChops.difference(*frames).convert("L")
    changed = sum(delta.histogram()[6:])
    assert changed > 100, "主视觉无明显像素变化"
    button.click()
    page.wait_for_function(active, arg=".exhibit")
    page.locator("nav button").nth(1).click()
    page.locator("#motion").evaluate("e=>e.scrollIntoView({block:'center',behavior:'instant'})")
    page.wait_for_function(active, arg="#motion")
    assert pose == page.locator("#motion").evaluate("e=>[...e.querySelectorAll('[data-pose]')].map(g=>[g.dataset.pose,g.dataset.phase,g.style.transformOrigin])")
    page.locator("#pause").click()
    page.wait_for_function(stopped, arg="#motion")
    page.locator("#pause").click()
    page.wait_for_function(active, arg="#motion")
    page.emulate_media(reduced_motion="reduce")
    page.wait_for_function("()=>document.querySelector('#pause').disabled")
    page.locator("nav button").first.click()
    page.set_viewport_size({"width": 390, "height": 844})
    assert button.is_hidden() and not home.evaluate("e=>e.getAnimations({subtree:true}).length")
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    assert not errors, errors[:2]
    return {
        "scene": SCENES[slug][1],
        "layout": SCENES[slug][0],
        "htmlHash": sha(folder / "index.html"),
        "coverMAE": round(mae,6),
        "diffAbove59": large,
        "coverPixels": digest(cover.tobytes()),
        "artPixels": digest(frames[0].tobytes()),
        "midPixels": digest(frames[1].tobytes()),
        "transform": digest(json.dumps(pose).encode()),
        "changedPixels": changed,
        "delta": digest(delta.resize((64, 40)).tobytes()),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chrome", type=Path, required=True)
    parser.add_argument("--batch", type=int, choices=range(1, 8))
    parser.add_argument("--merge", action="store_true")
    args = parser.parse_args()
    check_originals()
    out = ROOT / ".runtime/edition2"
    out.mkdir(exist_ok=True, parents=True)
    failed = []
    if not args.merge:
        with sync_playwright() as engine:
            browser = engine.chromium.launch(executable_path=str(args.chrome))
            for slug in BATCHES[args.batch - 1] if args.batch else sum(BATCHES, []):
                page = browser.new_page(viewport={"width": 1440, "height": 900}, offline=True)
                try:
                    row = inspect(page, slug)
                    (out / (slug + ".motion")).write_text(json.dumps(row), "utf8")
                    print(slug, row["changedPixels"], flush=True)
                except Exception as exc:
                    print(slug, "失败", str(exc)[:200], flush=True)
                    failed.append(slug)
                finally:
                    page.close()
            browser.close()
    assert not failed, failed
    if args.merge or not args.batch:
        data = {s: json.loads((out / (s + ".motion")).read_text("utf8")) for s in SCENES}
        for s, row in data.items():
            assert row["htmlHash"] == sha(LIB / s / "index.html"), s
        for a, b in combinations(data, 2):
            for key in ("scene", "coverPixels", "artPixels", "midPixels", "transform", "delta"):
                assert data[a][key] != data[b][key], (key, a, b)
        target = ROOT / "docs/validation/v3-edition2/motion.json"
        target.write_bytes((json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode())
        print(len(data), "套通过")


if __name__ == "__main__":
    main()
