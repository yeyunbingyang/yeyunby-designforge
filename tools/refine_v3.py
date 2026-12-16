"""按七个迁移批次制作风格专属教学实例，在暂存区比对上一版，防止误改基准或手工修订。"""

import argparse
import base64
from collections import Counter
from datetime import datetime, timezone, timedelta
import hashlib
import io
import json
from pathlib import Path
import re
from zipfile import ZipFile

from PIL import Image
from playwright.sync_api import sync_playwright

from designforge_check import FRONT, ROOT, read_yaml, flatten
from migrate_v3 import (
    BATCHES,
    FILES,
    TEMPLATES,
    TEMPLATE,
    dump,
    render,
    sha,
    palette,
    check_originals,
)

BASE = ROOT / "docs/sources/designforge-v3-originals/edition2"
PREVIOUS = json.loads((BASE / "before.json").read_text("utf8"))
PHOTOS = json.loads((BASE / "photos.json").read_text("utf8"))
LABS = {}
for row in (TEMPLATES / "v3-experiences.txt").read_text("utf8").splitlines():
    slug, style, kind, title, pick, values, control, run, guide = row.split("|")
    LABS[slug] = dict(
        style=style,
        kind=kind,
        title=title,
        pick=pick,
        options=values.split(),
        control=control,
        run=run,
        guide=guide,
    )
if set(LABS) != set(sum(BATCHES, [])) or any(
    x in LABS for x in ("airbnb", "linear.app", "dell-1996")
):
    raise ValueError("批次清单与可处理资产不符")
# 英文和中文分别解析为语义键，拒绝因顺序相同而误配章节。
NAMES = {
    "overview": (
        "概览",
        "Overview",
        "1. Visual Theme & Atmosphere",
        "1。视觉主题和大气",
    ),
    "colors": ("配色", "Colors", "颜色", "2. Color Palette & Roles"),
    "type": ("字体排版", "Typography", "字体", "3. Typography Rules", "3. 字法规则"),
    "layout": ("布局与间距", "Layout", "布局", "5. Layout Principles", "5. 版式原则"),
    "depth": (
        "层次与阴影",
        "Elevation & Depth",
        "层次与深度",
        "6. Depth & Elevation",
        "6。深度和高度",
    ),
    "shape": ("形状与圆角", "Shapes", "形状"),
    "components": (
        "组件与状态",
        "Components",
        "组件",
        "4. Component Stylings",
        "4. 组件型号",
    ),
    "rules": (
        "设计建议与禁忌",
        "Do's and Don'ts",
        "设计约束",
        "使用约束",
        "7. Do's and Don'ts",
        "7。 。 。 。 。 。",
    ),
    "responsive": (
        "响应式布局",
        "Responsive Behavior",
        "响应式规则",
        "8. Responsive Behavior",
    ),
    "iteration": ("迭代指南", "Iteration Guide"),
    "gaps": ("已知缺口", "Known Gaps"),
    "prompts": ("提示词指南", "9. Agent Prompt Guide"),
}
KEYS = {v: k for k, group in NAMES.items() for v in group}
TECH = re.compile(
    r"`[^`\n]+`|\{[a-zA-Z][\w.-]+\}|#[a-fA-F0-9]{3,8}\b|(?:rgba?|hsla?|clamp|var|calc|cubic-bezier)\([^)]*\)|(?<![\w.])[+−-]?\d+(?:\.\d+)?(?:%|px|rem|em|vh|vw|fr|ms|deg|pt|s)?",
    re.I,
)
BAD = re.compile(
    r"全血|举重|白色类型|黑色类型|英雄|印刷术|字法|上升的|衬衫|药片|悬浮物|箱形影|字型家族|大气层|颜色托盘|QQ|不吃药|升迁|字法|字型家族|字母间距为负数时|\. \. \.|。 。 。|�|调色板和角色|半径为零的药丸|头条新闻|画布上使用画布"
)
TERMS = {
    "调色板和作用": "配色与用途",
    "正文字体家庭": "正文字体族",
    "药丸形": "胶囊形",
    "药丸": "胶囊",
    "海洛": "光晕",
    "海洛因": "光晕",
    "字形重量": "字重",
    "字体重量": "字重",
    "线高": "行高",
    "按钮半径": "按钮圆角",
    "英雄标题": "首屏标题",
    "英雄区": "首屏区域",
    "英雄图": "首屏主图",
    "英雄形象": "首屏主图",
    "全出血": "通栏",
    "悬停状态下": "悬停时",
    "排版规则规则": "排版规则",
}


def parse(text):
    chapters = {}
    for chunk in re.split(r"^## ", text.split("## 设计词元原值")[0], flags=re.M)[1:]:
        title, body = chunk.split("\n", 1)
        key = KEYS[title.strip()]
        if key in chapters:
            raise ValueError("重复章节 " + title)
        chapters[key] = (title.strip(), body.strip())
    return chapters


def protected(line):
    return Counter(TECH.findall(line))


def align(en, zh):
    original = en.splitlines()
    a = [x for x in original if x.strip()]
    b = [x for x in zh.splitlines() if x.strip()]
    log = dict(
        lines=len(a), keptEnglish=0, draftChinese=0, recovered=[], unchangedTechnical=0
    )
    translated = []
    fenced = False
    for j, x in enumerate(a):
        y = b[j] if len(a) == len(b) else x
        if x.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
            y = x
        if fenced or x.startswith("|") or x.startswith("    "):
            y = x
        if protected(x) != protected(y) or BAD.search(y) or not re.search("[一-鿿]", y):
            if y != x:
                log["recovered"].append(j + 1)
            y = x
        elif y != x:
            for old, new in sorted(TERMS.items(), key=lambda pair: -len(pair[0])):
                y = y.replace(old, new)
            if protected(x) != protected(y):
                y = x
                log["recovered"].append(j + 1)
        if x.startswith("#") and not y.startswith("#"):
            y = x
        if re.search(r"\{[a-zA-Z][\w.-]+\}", x) and protected(x) != protected(y):
            y = x
        log["unchangedTechnical"] += sum(protected(x).values())
        log["keptEnglish" if x == y else "draftChinese"] += 1
        translated.append(y)
    queue = iter(translated)
    body = "\n".join(next(queue) if line.strip() else "" for line in original)
    if protected(en) != protected(body):
        raise ValueError("中英技术值出现变化")
    if len(a) != len(b):
        log["unalignedSourceRows"] = len(b)
    return body, log


def chinese_table(key, data):
    groups = {
        "colors": "colors",
        "type": "typography",
        "layout": "spacing",
        "shape": "rounded",
        "components": "components",
    }
    if key not in groups:
        return ""
    group = groups[key]
    titles = {
        "colors": "参数 | 色值 | 按键名归类",
        "typography": "参数 | 字体 | 字号 | 字重 | 行高 | 字距",
        "spacing": "间距键 | 原值",
        "rounded": "圆角键 | 原值",
        "components": "组件 | 参数及引用",
    }
    label = titles[group]
    rows = ["| " + label + " |", "|" + "---|" * (label.count("|") + 1)]
    colors = dict(
        surface="界面表面",
        on="对应背景上的前景色",
        primary="主要操作",
        ink="文字与图形",
        hairline="细边线",
        canvas="画布",
        palette="原文色板",
        accent="强调",
        body="正文",
        brand="品牌色",
        muted="次要信息",
        link="链接",
        semantic="语义状态",
        warning="警告",
        success="成功",
        error="错误",
        gradient="渐变",
        inverse="反色",
        card="卡片",
    )
    fields = dict(
        backgroundColor="背景色",
        textColor="文字色",
        typography="排版",
        rounded="圆角",
        padding="内边距",
        height="高度",
        width="宽度",
        border="边框",
        borderColor="边框色",
        shadow="阴影",
        bodyTypography="正文排版",
        headerTypography="表头排版",
        captionTypography="图注排版",
    )
    for name, val in data[group].items():
        if group == "typography":
            line = [
                val.get(t, "未指定")
                for t in [
                    "fontFamily",
                    "fontSize",
                    "fontWeight",
                    "lineHeight",
                    "letterSpacing",
                ]
            ]
        elif group == "colors":
            line = [val, colors.get(name.split("-")[0], "专用色，参照下文")]
        elif group == "components":
            line = [" · ".join(fields.get(k, k) + " " + str(v) for k, v in val.items())]
        else:
            line = [val]
        rows.append(
            "| "
            + " | ".join(
                "`" + str(v).replace("|", r"\|").replace("`", "") + "`"
                for v in [name, *line]
            )
            + " |"
        )
    return "\n".join(rows)


def revise(spec, zh, d):
    front = FRONT.match(spec)
    definitions = read_yaml(front[1])
    values = dict(flatten(definitions))
    embedded = dict(flatten({k: d[k] for k in definitions}))
    if embedded != values or d["text"] != spec:
        raise ValueError("版本一内嵌参数或英文正文已有差异")
    c = d["colors"]
    typ = next(iter(d["typography"].values()))
    comp = next(iter(d["components"]))
    lab = d["lab"]

    def samples(group):
        return "、".join(f"`{k}`（{v}）" for k, v in list(d[group].items())[:4])

    tips = dict(
        overview=lab["guide"],
        colors="先看主色 `"
        + c["primary"]
        + "`，再对照以下色值在背景、文字和操作中的分工。"
        + samples("colors")
        + "。",
        type=f"标题样张使用 `{typ['fontFamily']}`，字号 `{typ['fontSize']}`，字重 `{typ['fontWeight']}`，行高 `{typ['lineHeight']}`。未安装字体时按本机字体回退。",
        layout="对照页面容器、内容列和留白。间距表中的部分原值为 "
        + samples("spacing")
        + "。请留意不同方向的内边距。",
        depth="观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。",
        shape="对照同尺寸矩形的转角。圆角表节选为 " + samples("rounded") + "。",
        components="以 `"
        + comp
        + "` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“"
        + lab["title"]
        + "”使用本地教学数据。",
        rules="应用到"
        + d["good"]
        + "时，保持“"
        + d["profile"]["styleName"]
        + "”的视觉层次。用于"
        + d["bad"]
        + "前，先复核信息密度与主操作的可见性。",
        responsive="对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。",
        iteration="迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。",
        gaps="本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。",
        prompts="本章保留设计提示示例。复用前请核对组件与正文实际规定的参数。",
    )
    en = parse(spec[front.end() :])
    cn = parse(zh)
    if set(cn) != set(en):
        raise ValueError("中英章节语义不匹配")
    audit = {}
    parts = [
        "# " + d["label"] + " · 设计规范",
        "**中文导读与初译**　按主题对应英文主稿。技术字面量、表格和难以确认的段落保留英文。译文待人工校订。",
    ]
    for k, (name, body) in en.items():
        title, old = cn[k]
        lines, record = align(body, old)
        audit[k] = dict(
            english=name, previousChinese=title, chinese=NAMES[k][0], **record
        )
        state = "中文初译与保留英文" if record["draftChinese"] else "保留英文原文"
        parts.extend(
            [
                "## " + NAMES[k][0],
                "> **中文导读**　" + tips[k],
                chinese_table(k, definitions),
                "**" + state + " · 待复核**",
                lines,
            ]
        )
    d["zh"] = render("\n\n".join(parts))
    d["chapterKeys"] = {
        name: k
        for k, entry in audit.items()
        for name in (entry["english"], entry["chinese"])
    }
    d["chapterMap"] = [
        list(en).index(k)
        for k in (
            "overview",
            "colors",
            "type",
            "layout",
            "layout",
            "shape" if "shape" in en else "components",
            "depth",
            "components",
        )
    ]
    d["html"] = render(spec[front.end() :])
    for i, idx in enumerate(d["chapterMap"]):
        k = list(en)[idx]
        d["rules"][i][1] = tips[k].replace("`", "")
    d["rules"][5][1] = tips["shape"].replace("`", "")
    extra = "## 设计词元原值\n\n```yaml\n" + front[0].rstrip() + "\n```"
    final = "\n\n".join(parts + [extra]) + "\n"
    if list(parse(final)) != list(en):
        raise ValueError("未生成完整的章节集")
    return final, audit


SCENES = {
    slug: fields
    for slug, *fields in (
        line.split("|") for line in (TEMPLATES / "v3-signatures.txt").read_text("utf8").splitlines()
    )
}
assert set(SCENES) == set(sum(BATCHES, []))
assert len({fields[1] for fields in SCENES.values()}) == len(SCENES)


def assemble(k):
    layout, name, bg, scene = SCENES[k]
    engine = (
        ROOT / ".agents/skills/designforge-real-template/assets/courseware-engine.js"
    ).read_text("utf8")
    script = (TEMPLATES / "v3-experiences.js").read_text("utf8")
    css = (TEMPLATES / "v3-experiences.css").read_text("utf8")
    script += "\n" + (TEMPLATES / "v3-signatures.js").read_text("utf8")
    script = (script.replace("@@LAYOUT@@", layout).replace("@@NAME@@", name)
              .replace("@@BG@@", bg).replace("@@SCENE@@", scene))
    css += "\n" + (TEMPLATES / "v3-signatures.css").read_text("utf8")
    html = TEMPLATE.replace("</style>", css + "\n</style>", 1)
    html = html.replace(
        "<script>",
        "<!-- DESIGNFORGE_DEMO_ENGINE -->\n<script>" + engine + "\n</script>\n<script>",
        1,
    )
    html = html.replace("function go(n,i){", "function go(n,i){releaseHero?.();cleanupLab();")
    html = html.replace(
        "if(n===1&&d.text)initParams();",
        "if(n===0)startHero();if(n===3)startLab();if(n===1&&d.text)initParams();",
    )
    a = html.index("function home()")
    b = html.index('<div class="between" style="margin-bottom:18px"><h2', a)
    html = html[:a] + "function quickLook(){return `" + html[b:]
    html = (
        html[: html.index("function examples(){")]
        + "\n"
        + script
        + "\ndocument.body.dataset.system=d.slug\n"
        + html[html.index("if(parent!==window)window.addEventListener") :]
    )
    html = html.replace(
        "let en=chapterBlocks(d.html),zh=chapterBlocks(d.zh)",
        """let en=chapterBlocks(d.html),zh=chapterBlocks(d.zh)
 const byKey=new Map(zh.map(ch=>[d.chapterKeys[ch.title],ch]))""",
    )
    html = html.replace(
        "let title=zh[i].title,",
        'const pair=byKey.get(d.chapterKeys[x.title])||{title:"待翻译",body:"本章节尚无中文对照。"};let title=pair.title,',
    ).replace("${zh[i].body}", "${pair.body}")
    html = html.replace(
        'data-chapter="${esc(x.title)}"',
        'data-chapter="${esc(x.title)}" data-key="${d.chapterKeys[x.title]}"',
    )
    html = html.replace(
        "本地初译可能保留英文或存在误译。",
        "中文导读与初译已按章节语义匹配，保留英文处以主稿为准。",
    )
    html = html.replace(
        ".join('');track()}",
        """.join('');
 if(page===2){
 const input=document.createElement('input')
 input.type='search';input.placeholder='搜索中英章节';input.setAttribute('aria-label','搜索中英章节')
 input.oninput=()=>all('.side button').forEach((b,j)=>{b.style.display=(b.textContent+heads[j].innerText).toLowerCase().includes(input.value.trim().toLowerCase())?'':'none'})
 $('.side').prepend(input)
 }
 track()}""",
    )
    html = html.replace("${art()}", "${face()}")
    a = html.index('<div id="motion"')
    b = html.index('<div class="row">', a)
    html = html[:a] + '<p>${sceneName}</p><div id="motion">${face()}</div>' + html[b:]
    a = html.index("let duration=+$('#duration').value,total=")
    b = html.index("$('#motionState').textContent='自动循环中'", a)
    return html[:a] + "anim=animateScene($('#motion'),+$('#duration').value,$('#ease').value);" + html[b:]


def produce(k, folder, browser, batch, source):
    original = {name: source.read(k + "/" + name) for name in FILES}
    for f, v in original.items():
        if hashlib.sha256(v).hexdigest() != PREVIOUS[k + "/" + f]:
            raise ValueError("上一版归档摘要不符")
    en = original["DESIGN.md"].decode().replace("\r\n", "\n")
    zh = original["DESIGN.zh.md"].decode().replace("\r\n", "\n")
    meta = read_yaml(original["metadata.yaml"].decode())
    data = json.loads(
        original["index.html"]
        .decode()
        .split('id="df-source">')[1]
        .split("</script>")[0]
    )
    lab = dict(LABS[k])
    if k in PHOTOS:
        p = BASE / (k + ".jpg")
        if sha(p) != PHOTOS[k]["sha256"]:
            raise ValueError("图片摘要与来源记录不符")
        lab["credit"] = PHOTOS[k]
        lab["photo"] = (
            "data:image/jpeg;base64," + base64.b64encode(p.read_bytes()).decode()
        )
        meta["source"]["photograph"] = PHOTOS[k]
    data["lab"] = lab
    translated, log = revise(en, zh, data)
    (folder / "DESIGN.md").write_bytes(original["DESIGN.md"])
    (folder / "DESIGN.zh.md").write_bytes(translated.encode())
    css, _ = palette(k, data)
    first = next(iter(data["typography"].values()))
    display = re.sub(r"[^\w \-]", "", first["fontFamily"].split(",")[0])
    if k in ("resend", "oura", "claude"):
        display = "Georgia"
    r = data["rounded"]
    btn = next(
        (
            v.get("rounded")
            for name, v in data["components"].items()
            if "button" in name and v.get("rounded")
        ),
        None,
    )
    radius = r.get(str(btn).strip("{}").split(".")[-1], r.get("md", "8px"))
    css += f";--display:'{display}';--reading:'Segoe UI';--btn:{radius}"
    output = (
        assemble(k)
        .replace("@@THEME@@", css)
        .replace(
            "@@SOURCE@@", json.dumps(data, ensure_ascii=False).replace("<", r"\u003c")
        )
    )
    (folder / "index.html").write_bytes(output.encode())
    ctx = browser.new_context(
        offline=True, viewport={"width": 1440, "height": 900}, device_scale_factor=1
    )
    try:
        page = ctx.new_page()
        errors = []
        page.set_default_timeout(3200)
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda msg: errors.append(msg.text[:120]) if msg.type == "error" else None)
        page.goto((folder / "index.html").resolve().as_uri())
        page.evaluate("document.fonts.ready")
        page.evaluate("Promise.all([...document.images].map(i=>i.decode()))")
        assert not errors, (k, errors)
        assert page.locator(".hero h1").inner_text() == data["profile"]["styleName"]
        Image.open(io.BytesIO(page.screenshot(animations="disabled"))).save(
            folder / "cover.webp", lossless=True, method=3
        )
        page.locator(".intro .cta").click()
        assert not errors, (k, errors)
        page.locator("#choices button").nth(1).click()
        page.locator("#runLab").click()
        assert page.locator("#answer").get_attribute("data-state") == "done", (
            k,
            page.locator("#answer").inner_text(),
        )
        page.locator("#labReset").click()
        page.locator("nav button").nth(2).click()
        assert page.locator("[data-chapter]").count() == len(log)
        assert page.locator(".demo-dock-wrap").count() == 0
        assert not errors, (k, errors)
    finally:
        ctx.close()
    stamp = datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds")
    meta["version"].update(asset=3, template=3, revision="3.2")
    meta["style"]["evidence"][-1]["observation"] = lab["guide"]
    meta["experience"] = dict(
        id=k + "-lab",
        title=lab["title"],
        type="local-teaching",
        parameter=lab["control"],
        action=lab["run"],
        engine="DesignForgeDemo",
        motion=SCENES[k][1],
    )
    meta["sync"].update(
        htmlHash=sha(folder / "index.html"),
        translationHash=sha(folder / "DESIGN.zh.md"),
        coverSourceHash=sha(folder / "index.html"),
    )
    meta["cover"].update(
        hash=sha(folder / "cover.webp"), generatedAt=stamp, browser=browser.version
    )
    meta["workflow"].update(
        completedSteps=[
            "archive",
            "style",
            "preview",
            "cover",
            "bilingualAlignment",
            "interactiveDemo",
        ],
        issues=["中文逐句语义、视觉细节及规范来源许可待人工复核"]
        + (["节选参数的完整性需核验"] if batch == 7 else []),
    )
    meta["validation"].update(reportId="v3-edition2/" + k)
    (folder / "metadata.yaml").write_bytes(dump(meta).encode())
    return log


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch", type=int, choices=range(1, 8))
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--only", nargs="+")
    parser.add_argument("--chrome", type=Path, required=True)
    args = parser.parse_args()
    stage = args.out.resolve()
    if (
        not stage.is_relative_to(ROOT / ".runtime")
        or args.chrome.resolve().drive.upper() == "C:"
    ):
        parser.error("使用项目暂存目录及非系统盘浏览器")
    batch = BATCHES[args.batch - 1]
    if args.only and not set(args.only) <= set(batch):
        parser.error("请指定当前批次内的名称")
    check_originals()
    with ZipFile(BASE / "v1.zip") as source, sync_playwright() as engine:
        b = engine.chromium.launch(executable_path=str(args.chrome))
        try:
            for k in args.only or batch:
                directory = stage / k
                directory.mkdir(parents=True)
                audit = produce(k, directory, b, args.batch, source)
                (stage / (k + ".audit")).write_text(
                    json.dumps(audit, ensure_ascii=False, indent=2), "utf8"
                )
                print(args.batch, k, flush=True)
        finally:
            b.close()


if __name__ == "__main__":
    main()
