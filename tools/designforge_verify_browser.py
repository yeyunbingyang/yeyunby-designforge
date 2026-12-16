"""在隔离临时副本中实测已审查的独立 HTML，不修改原件和系统剪贴板。"""
import io
import os
import shutil
import tempfile
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageChops, ImageStat
from bs4 import BeautifulSoup
from markdown_it import MarkdownIt
from playwright.sync_api import Error, TimeoutError as BrowserTimeout, sync_playwright

from designforge_check import FRONT, ROOT, flatten, normalize, read_yaml
from designforge_verify import TABS, TOPICS, compact, digest, inside, mapping


def compare_cover(image, snapshot):
    with Image.open(io.BytesIO(snapshot)) as screen:
        actual = screen.convert("RGB")
    with Image.open(image) as cover:
        expected = cover.convert("RGB")
    if actual.size != expected.size:
        return None
    return sum(ImageStat.Stat(ImageChops.difference(actual, expected)).mean) / 3


def copied(page, button, spec, label, errors):
    if not button.count():
        errors.append(f"{label} 缺少复制按钮")
        return
    if not spec:
        if button.is_enabled():
            errors.append("缺稿时复制仍可用")
        return
    if not button.is_enabled():
        errors.append(f"{label} 英文原件存在但无法复制")
        return
    page.evaluate("window.copiedText = null")
    button.click()
    try:
        page.wait_for_function("typeof window.copiedText === 'string'")
    except BrowserTimeout:
        errors.append(f"{label} 未收到复制结果")
        return
    if page.evaluate("window.copiedText").replace("\r\n", "\n") != spec:
        errors.append(f"{label} 复制与英文原件不同，含末尾换行检查")


def parameters(page, values, row):
    errors, review = row["errors"], row["review"]
    headings = page.locator("main section h2:visible,main [data-topic]:visible")
    names = [compact(t) for t in headings.all_inner_texts()]
    missing = [t for t in TOPICS if not any(t in name for name in names)]
    if missing:
        review.append("未识别参数分类 " + "、".join(missing))
    if not page.locator(".toc:visible,.side:visible,aside:visible,[data-toc]:visible").count():
        review.append("未识别宽屏内部目录")
    samples = page.locator("main [data-token][data-value]:visible").evaluate_all("""els => els.map(el => {
        const {token,value,cssProperty}=el.dataset
        return [token,value,cssProperty,cssProperty ? getComputedStyle(el).getPropertyValue(cssProperty).trim() : '',
            cssProperty && CSS.supports(cssProperty,value) && !value.includes('var(')]
    })""")
    measured = 0
    for key, value, prop, actual, literal in samples:
        if key not in values:
            errors.append(f"实际样张额外参数 {key}")
            continue
        if normalize(values[key]) != normalize(value):
            errors.append(f"{key} 规范 {values[key]}，渲染标注 {value}")
        if literal:
            expected = page.evaluate("""([prop,value]) => {
                const el=document.createElement('div')
                el.style.setProperty(prop,value,'important')
                document.body.append(el)
                const result=getComputedStyle(el).getPropertyValue(prop).trim()
                el.remove()
                return result
            }""", [prop, value])
            if expected != actual:
                errors.append(f"{key} 计算样式 {actual}，标注 {expected}")
            measured += 1
    row["evidence"].append(f"实际计算样式核对 {measured} 项")
    if not measured:
        row["unverified"].append("未识别 data-css-property，需逐项核对计算样式")
    motion = page.locator("#motion:visible,[data-motion]:visible").first
    if motion.count():
        motion.scroll_into_view_if_needed()
        page.wait_for_function("el => el.getAnimations({subtree:true}).some(a => a.playState === 'running')",
                               arg=motion.element_handle())
        pause = page.locator("#pause:visible,[data-pause]:visible").first
        if pause.count():
            pause.click()
            page.wait_for_function("el => el.getAnimations({subtree:true}).every(a => a.playState !== 'running')",
                                   arg=motion.element_handle())
            pause.click()
        else:
            review.append("未识别暂停按钮")
    else:
        review.append("未识别可实测的动效样张")
    angle = page.locator("#rx:visible,[data-rotate]:visible").first
    if angle.count():
        old = angle.input_value()
        angle.press("ArrowRight")
        if old == angle.input_value():
            review.append("键盘调节 3D 未观察到数值变化")
    else:
        review.append("未识别 3D 键盘控件")


def compare_english(page, body, row):
    """比较英文渲染结果，排版符号或插件差异留给人工复核。"""
    # 标记为英文的审阅建议与原文分开核对。
    english = page.locator('.md .original:visible,.md.original:visible,[data-en]:visible')
    if not english.count():
        english = page.locator('main [lang="en"]:visible')
    if not english.count():
        row["review"].append("需确认默认英文主体与章节完整性")
        return
    expected = BeautifulSoup(MarkdownIt().enable("table").render(body), "html.parser")
    rendered = BeautifulSoup("".join(english.evaluate_all("nodes => nodes.map(n=>n.innerHTML)")), "html.parser")
    for tag in ("h2", "table", "pre"):
        wanted = [compact(n.get_text()) for n in expected.find_all(tag)]
        actual = [compact(n.get_text()) for n in rendered.find_all(tag)]
        if wanted != actual:
            row["review"].append(f"英文 {tag} 顺序或内容差异，原稿 {len(wanted)} 项，页面 {len(actual)} 项")
    if compact(expected.get_text()) != compact(rendered.get_text()):
        row["review"].append("英文正文与 Markdown 渲染文本不同，需逐章核对")
    else:
        row["evidence"].append("默认英文正文合并空白后与规范一致")


def compare_languages(page, body, translation, row):
    """每种语言模式均应展示对应内容，不能只靠切换按钮或空的配对容器判定。"""
    controls = {m: page.get_by_role("button", name=m, exact=True).first
                for m in ("中英对照", "中文", "英文")}
    if not body or not translation:
        row["unverified"].append("缺少原稿或译稿，未比较双语章节")
        return
    parser = MarkdownIt().enable("table")
    en = BeautifulSoup(parser.render(body), "html.parser")
    zh = BeautifulSoup(parser.render(translation), "html.parser")
    expected = [compact(h.get_text()) for h in en.find_all("h2")]
    translated = [compact(h.get_text()) for h in zh.find_all("h2")
                  if compact(h.get_text()) != "设计词元原值"]
    if not expected or len(expected) != len(translated):
        row["review"].append(f"需核对章节配对，英文 {len(expected)} 章，中文 {len(translated)} 章")
    return controls, expected, translated


def check_language(page, mode, expected, translated, row):
    reading = page.locator("main:visible").first
    if not reading.count():
        row["review"].append(f"{mode} 未识别阅读区")
        return
    visible = compact(reading.inner_text())
    if mode == "中英对照":
        pairs = reading.locator(".pair:visible,.parallel:visible,[data-pair]:visible")
        if not pairs.count():
            row["review"].append("未识别配对章节")
        elif expected and len(expected) == len(translated) == pairs.count():
            for i, text in enumerate(pairs.all_inner_texts()):
                if expected[i] not in compact(text) or translated[i] not in compact(text):
                    row["review"].append(f"第 {i + 1} 章配对异常 {expected[i]} / {translated[i]}")
    for headings in ([expected, translated] if mode == "中英对照" else [translated if mode == "中文" else expected]):
        start = 0
        for heading in headings:
            pos = visible.find(heading, start)
            if pos < 0:
                row["review"].append(f"{mode} 缺少或错序的章节 {heading[:80]}")
                break
            start = pos + len(heading)
    return visible


def run(page, folder, meta, row):
    errors, review = row["errors"], row["review"]
    source = (folder / "DESIGN.md").read_text("utf8") if (folder / "DESIGN.md").exists() else ""
    front = FRONT.match(source.lstrip("\ufeff"))
    translation = (folder / "DESIGN.zh.md").read_text("utf-8-sig") if (folder / "DESIGN.zh.md").exists() else ""
    translation = FRONT.sub("", translation, count=1)
    values = dict(flatten(read_yaml(front[1]))) if front else {}
    page.set_default_timeout(3000)
    page.on("pageerror", lambda e: errors.append("脚本错误 " + str(e)[:120]))
    page.add_init_script("""Object.defineProperty(navigator,'clipboard',{value:{
        writeText:async text=>{if(window.rejectCopy) throw new Error('拒绝写入');window.copiedText=text}
    }})""")
    page.goto((folder / "index.html").as_uri(), timeout=10000)
    page.evaluate("document.fonts.ready")
    page.evaluate("window.scrollTo(0,0)")
    if page.evaluate("Array.from(document.images).some(i=>i.complete && i.currentSrc && !i.naturalWidth)"):
        errors.append("首页存在加载失败的图片")
    nav = page.locator('header nav:visible, nav[aria-label="页面"]:visible, nav[data-main]:visible, nav.tabs:visible').first
    if not nav.count():
        nav = page.locator("nav:visible").first
    tabs = nav.locator('a:visible,button:visible,[role="tab"]:visible')
    if [compact(t) for t in tabs.all_inner_texts()] != TABS:
        errors.append("渲染后主导航与四入口不符")
        return
    title = page.locator("h1:visible").first
    if not title.count() or compact(mapping(meta.get("style")).get("name", "")) not in compact(title.inner_text()):
        errors.append("默认首页缺少对应风格主标题")
    if (folder / "cover.webp").exists():
        delta = compare_cover(folder / "cover.webp", page.screenshot(animations="disabled"))
        if delta is None:
            review.append("封面尺寸不同，需要核对裁切、缩放与截图记录")
        else:
            row["evidence"].append(f"首屏 RGB 平均绝对差 {delta:.3f}/255")
            if delta > 0:
                review.append("封面与实测首页存在像素差异，需复核压缩及画面内容")
    button = page.locator('#copy:visible,[data-copy-design]:visible,button:visible[title="复制 DESIGN.md"]').first
    if not button.count():
        button = page.get_by_role("button", name="复制 DESIGN.md", exact=True).first
    if not button.count() or nav.get_by_role("button", name="复制 DESIGN.md").count():
        errors.append("缺少导航外的复制 DESIGN.md")
        return
    for width in (1440, 768, 375):
        contents = set()
        page.set_viewport_size(dict(width=width, height=900))
        for idx, label in enumerate(TABS):
            tabs.nth(idx).click()
            if page.evaluate("document.documentElement.scrollWidth>innerWidth+1"):
                errors.append(f"{width}px {label} 横向溢出")
            content = page.locator("main:visible").first
            text = content.inner_text() if content.count() else page.locator("body").inner_text()
            if not text.strip() or text in contents:
                errors.append(f"{width}px {label} 无有效内容或切换未生效")
            contents.add(text)
            if width != 1440:
                continue
            copied(page, button, source, label, errors)
            if idx in (1, 2) and not page.locator(".gloss:visible,.term:visible,[data-term]:visible").count():
                review.append(f"{label} 未识别术语解释")
            if idx == 1:
                parameters(page, values, row)
            if idx == 2:
                if source:
                    compare_english(page, front.string[front.end():] if front else source, row)
                raw = page.locator("#raw")
                if raw.count() and raw.first.text_content().replace("\r\n", "\n") != source:
                    errors.append("HTML 化 MD 原文快照与文件不一致")
                languages = compare_languages(page, front.string[front.end():] if front else source, translation, row)
                if not languages:
                    continue
                controls, expected, translated = languages
                modes = set()
                for mode, control in controls.items():
                    if not control.count() or not control.is_enabled():
                        review.append(f"未能操作 {mode}")
                        continue
                    control.click()
                    visible = check_language(page, mode, expected, translated, row)
                    if visible and visible in modes:
                        review.append(f"{mode} 切换后阅读内容未变化")
                    modes.add(visible)
                    copied(page, button, source, mode, errors)
    if source and button.count() and button.is_enabled():
        page.evaluate("window.rejectCopy=true")
        button.click()
        manual = page.locator("textarea:visible").first
        try:
            manual.wait_for()
        except BrowserTimeout:
            review.append("拒绝剪贴板后未识别手动复制文本框")
        else:
            if manual.input_value().replace("\r\n", "\n") != source:
                errors.append("拒绝剪贴板时手动复制框与原件不符")
    row["evidence"].append("已走查 1440、768、375px 四入口和剪贴板替身")


def verify(folder, row, chrome):
    cache = ROOT / ".runtime"
    cache.mkdir(exist_ok=True)
    row["unverified"].append("章节语义与响应式细节、离屏暂停、减少动态效果、实例完整路径及平台同版性")
    try:
        meta = read_yaml(inside(folder, folder / "metadata.yaml").read_text("utf-8-sig"))
        viewport = mapping(mapping(meta.get("cover")).get("viewport")) or dict(width=1440, height=900)
        viewport = {key: int(viewport[key]) for key in ("width", "height")}
        if not all(1 <= size <= 4096 for size in viewport.values()):
            raise ValueError("截图尺寸需人工核对")
        with tempfile.TemporaryDirectory(dir=cache) as name, patch.dict(os.environ, dict(TMP=name, TEMP=name, TMPDIR=name)):
            dest = Path(name) / "package"
            dest.mkdir()
            for rel, sha in {**row["sha256"], **row["dependencies"]}.items():
                path = inside(folder, folder / rel)
                target = dest / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, target)
                if digest(target) != sha:
                    raise ValueError(f"检查期间文件变化 {rel}")
            with sync_playwright() as engine:
                browser = engine.chromium.launch(executable_path=str(chrome.resolve()),
                    args=["--disable-breakpad", "--disable-crash-reporter", "--disable-background-networking"])
                try:
                    context = browser.new_context(offline=True, viewport=viewport, accept_downloads=False,
                                                  service_workers="block", reduced_motion="no-preference")
                    row["evidence"].append(f"Chromium {browser.version} 首页 {viewport}")
                    run(context.new_page(), dest, meta, row)
                finally:
                    browser.close()
    except (Error, OSError, ValueError, KeyError, TypeError, yaml.YAMLError) as exc:
        row["review"].append("浏览器检查中止 " + str(exc)[:220])
        row["unverified"].append("中止后的浏览器步骤未测")
