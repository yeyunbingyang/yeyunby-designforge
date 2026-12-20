"""从只读归档分批生成 v3 副本。仅在指定新目录生成，禁止覆盖已交付文件。"""

import argparse
import hashlib
import io
import json
import re
import shutil
from datetime import datetime, timezone, timedelta
from pathlib import Path

import yaml
from bs4 import BeautifulSoup
from markdown_it import MarkdownIt
from PIL import Image
from playwright.sync_api import sync_playwright

from designforge_check import FRONT, ROOT, LIB, read_yaml
from designforge_poster import poster

BASE = ROOT / "docs/sources/designforge-v3-originals/rollout"
BATCHES = json.loads((BASE / "batches.json").read_text("utf8"))
ORIGINALS = json.loads((BASE / "originals.json").read_text("utf8"))
TEMPLATES = ROOT / "tools/templates"
SCENES = {
    k: rest
    for k, *rest in (
        line.split()
        for line in (TEMPLATES / "v3-scenes.txt").read_text("utf8").splitlines()
        if line.strip()
    )
}
TEMPLATE = (TEMPLATES / "v3-system.html").read_text("utf8").replace(
    "@@COMPONENTS@@", (TEMPLATES / "v3-component.js").read_text("utf8")
)
SOURCES = json.loads(
    (ROOT / "docs/sources/research/getdesign-home/index.json").read_text("utf8")
)
FILES = ("DESIGN.md", "DESIGN.zh.md", "index.html", "cover.webp", "metadata.yaml")
# 仅为无 YAML 的十套添加可从英文原文逐项核对的字段。颜色为主色、画布、文字。
EXTRACT = {
    "kraken": ("7132f5 ffffff 101114", "Kraken-Brand", 48, 700, 1.17, "-1px", [10, 12]),
    "lamborghini": (
        "FFC000 000000 FFFFFF",
        "LamboType",
        120,
        400,
        0.92,
        "normal",
        [0, 2, 20],
    ),
    "lovable": (
        "1c1c1c f7f4ed 1c1c1c",
        "Camera Plain Variable",
        48,
        600,
        1.0,
        "-1.2px",
        [6, 9999],
    ),
    "mastercard": (
        "CF4500 F3F0EE 141413",
        "MarkForMC",
        64,
        500,
        "64px",
        "-1.28px",
        [20, 24, 40],
    ),
    "runwayml": ("ffffff 000000 ffffff", "abcNormal", 48, 400, 1.0, "-1.2px", [4, 8]),
    "sanity": (
        "f36458 0b0b0b ffffff",
        "waldenburgNormal",
        112,
        400,
        1.0,
        "-4.48px",
        [5, 6, 99999],
    ),
    "spotify": (
        "1ed760 121212 ffffff",
        "SpotifyMixUITitle",
        24,
        700,
        "normal",
        "normal",
        [500, 9999],
    ),
    "starbucks": (
        "006241 f2f0eb 1E3932",
        "SoDoSans",
        24,
        600,
        "36px",
        "-0.16px",
        [7, 50],
    ),
    "tesla": (
        "3E6AE1 FFFFFF 171A20",
        "Universal Sans Display",
        40,
        500,
        "48px",
        "normal",
        [4, 12],
    ),
    "theverge": (
        "3cffd0 131313 ffffff",
        "Manuka",
        107,
        900,
        0.8,
        "1.07px",
        [24, 30, 40],
    ),
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(data):
    return yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=120)


BUTTONS = {
    "kraken": ("7132f5", "ffffff", 12, "13px 16px"),
    "lamborghini": ("FFC000", "000000", 0, "24px"),
    "lovable": ("1c1c1c", "fcfbf8", 6, "8px 16px"),
    "mastercard": ("141413", "F3F0EE", 20, "6px 24px"),
    "runwayml": (None, None, 4, None),
    "sanity": ("f36458", "ffffff", 99999, "8px 16px"),
    "spotify": ("1f1f1f", "ffffff", 9999, "8px 16px"),
    "starbucks": ("00754A", "ffffff", 50, "7px 16px"),
    "tesla": ("3E6AE1", "FFFFFF", 4, "4px"),
    "theverge": ("3cffd0", "000000", 24, "10px 24px"),
}


def extract(slug, text):
    colors, font, size, weight, height, tracking, radii = EXTRACT[slug]
    parts = re.split(r"^## ", text, flags=re.M)
    values = dict(zip(("primary", "canvas", "ink"), ["#" + c for c in colors.split()]))
    for c in re.findall(r"#[a-fA-F0-9]{6}\b", parts[2]):
        if c.lower() not in [v.lower() for v in values.values()]:
            values[f"palette-{len(values) + 1}"] = c
    spacing = sorted(
        {
            int(x)
            for x in re.findall(r"\b(\d+)px", parts[5])
            if int(x) in {4, 8, 12, 16, 20, 24, 32, 40, 48, 64}
        }
    )
    for value in [
        *values.values(),
        font,
        f"{size}px",
        str(weight),
        *(f"{n}px" for n in radii),
    ]:
        if value not in text:
            raise ValueError(f"{slug} 缺少原文依据 {value}")
    bg, fg, radius, padding = BUTTONS[slug]
    button = {"rounded": "{rounded.radius-" + str(radius) + "}"}
    if bg:
        button.update(backgroundColor="#" + bg, textColor="#" + fg, padding=padding)
        if not all(val in parts[4] for val in ("#" + bg, "#" + fg, padding)):
            raise ValueError("按钮原值缺少依据 " + slug)
    return dict(
        name=parts[0].strip().lstrip("# "),
        version="review",
        description="Working extraction from sections 2–5. One button is sampled. See prose for details.",
        colors=values,
        typography={
            "heading": dict(
                fontFamily=font,
                fontSize=f"{size}px",
                fontWeight=weight,
                lineHeight=height,
                letterSpacing=tracking,
            )
        },
        spacing={f"space-{n}": f"{n}px" for n in spacing},
        rounded={f"radius-{n}": f"{n}px" for n in radii},
        components={"button-sample": button},
    )


def render(text):
    tree = BeautifulSoup(
        MarkdownIt("commonmark", {"html": False}).enable("table").render(text),
        "html.parser",
    )
    for link in tree.select("a"):
        link.unwrap()
    for image in tree.select("img"):
        image.replace_with(image.get("alt", ""))
    for table in tree.find_all("table"):
        table.wrap(
            tree.new_tag("div", attrs={"class": "table-scroll", "tabindex": "0"})
        )
    return str(tree)


def palette(slug, data):
    c = data["colors"]
    colors = list(
        dict.fromkeys(v for v in c.values() if re.fullmatch(r"#[\da-fA-F]{6}", v))
    )

    def rgb(v):
        return [int(v[i : i + 2], 16) for i in [1, 3, 5]]

    def lum(v):
        return (
            sum(
                w * (u / 3294.6 if u < 11 else ((u / 255 + 0.055) / 1.055) ** 2.4)
                for w, u in zip([0.2126, 0.7152, 0.0722], rgb(v))
            )
            + 0.05
        )

    def contrast(x, y):
        return max(lum(x) / lum(y), lum(y) / lum(x))

    def opposite(v):
        return max(["#101010", "#ffffff"], key=lambda x: contrast(x, v))

    dark = {
        "binance": "#181a20",
        "mongodb": "#001e2b",
        "nvidia": "#000000",
        "revolut": "#191c1f",
        "sentry": "#150f23",
        "shopify": "#000000",
        "spacex": "#000000",
        "superhuman": "#1b1938",
        "together.ai": "#010120",
    }
    bg = dark.get(slug, c.get("canvas", "#ffffff"))
    ink = c.get("ink", "#111111")
    if contrast(bg, ink) < 4.5:
        ink = opposite(bg)
    a = c["primary"]
    if contrast(bg, a) < 1.65:
        a = next((v for v in colors if contrast(bg, v) > 3 and v != ink), ink)

    def blend(t):
        return "#" + "".join(
            f"{round(x * (1 - t) + y * t):02x}" for x, y in zip(rgb(bg), rgb(ink))
        )

    detail = max(
        colors, key=lambda v: (max(rgb(v)) - min(rgb(v))) * int(v != a) + contrast(a, v)
    )
    if detail == a:
        detail = ink
    r = data["rounded"].get("md", next(iter(data["rounded"].values()), "0px"))
    theme = dict(
        bg=bg,
        ink=ink,
        a=a,
        on=opposite(a),
        hot=a if contrast(bg, a) > 4.5 else ink,
        soft=blend(0.065),
        line=blend(0.2),
        mut=blend(0.77),
        r=f"{min(22, float(r[:-2])):g}px",
    )
    return ";".join("--" + k + ":" + v for k, v in theme.items()), (bg, ink, a, detail)


def build(slug, folder, browser, batch):
    origin = BASE / slug
    profile = read_yaml((origin / "style.yaml").read_text("utf8"))
    brand = profile["brand"]
    good, bad = profile["summary"].split("适合", 1)[1].split("，不适合")
    bad = bad.rstrip("。")
    for name, sub in [("DESIGN.md", "specification"), ("DESIGN.zh.md", "localized")]:
        shutil.copyfile(origin / sub / name, folder / name)
    spec = (folder / "DESIGN.md").read_text("utf8")
    zh = (folder / "DESIGN.zh.md").read_text("utf8")
    plain = slug in EXTRACT
    if plain:
        header = "---\n" + dump(extract(slug, spec)) + "---\n"
        spec = header + spec
        zh = (
            zh.rstrip()
            + "\n\n## 设计词元原值\n\n以下节选自英文稿第 2 至 5 节，字段名为整理稿，组件以正文为准。\n\n```yaml\n"
            + header
            + "```\n"
        )
        (folder / "DESIGN.md").write_bytes(spec.encode())
        (folder / "DESIGN.zh.md").write_bytes(zh.encode())
    front = FRONT.match(spec)
    data = read_yaml(front[1])
    body = spec[front.end() :]
    zh_body = zh.split("## 设计词元原值")[0]
    chapters = re.split(r"^## ", body, flags=re.M)[1:]
    names = [x.splitlines()[0] for x in chapters]
    links = [0, 1, 2, 4, 4, 3, 5, 3] if plain else [0, 1, 2, 3, 3, 5, 4, 6]
    rules = []
    for idx in links:
        rows = [
            line.strip()
            for line in chapters[idx].splitlines()[1:]
            if line.strip() and not line.startswith(("#", "|", "---"))
        ]
        rules.append(
            [
                next((line for line in rows if len(line) < 350), names[idx]),
                "原文章节 · " + names[idx],
            ]
        )
    rules[0][1] = profile["summary"]
    for k, key in [
        (1, "colors"),
        (2, "typography"),
        (4, "spacing"),
        (5, "rounded"),
        (7, "components"),
    ]:
        if data[key]:
            sample = ", ".join(
                f"{n} = {v}"
                for n, v in list(data[key].items())[: 1 if k in (2, 7) else 4]
            )
            rules[k][1] = key + " · " + sample
    data.update(
        slug=slug,
        label=brand,
        profile=profile,
        good=good,
        bad=bad,
        issue=f"{list(SCENES).index(slug) + 4:02d}",
        hash=sha(folder / "DESIGN.md"),
        text=spec,
        html=render(body),
        zh=render(zh_body),
        scene=SCENES[slug],
        chapterMap=links,
        rules=rules,
    )
    assert data["html"].count("<h2>") == data["zh"].count("<h2>") == len(chapters), slug
    data["usage"] = {
        key: next(
            (
                line.strip(" -*|")[:150]
                for line in chapters[1].splitlines()
                if v.lower() in line.lower()
            ),
            "",
        )
        for key, v in data["colors"].items()
    }
    css, theme = palette(slug, data)
    data["poster"] = poster(slug, data, theme)
    data["swatches"] = list(
        dict.fromkeys([theme[2], theme[3], *data["colors"].values()])
    )[:6]
    html = TEMPLATE.replace("@@THEME@@", css).replace(
        "@@SOURCE@@", json.dumps(data, ensure_ascii=False).replace("<", r"\u003c")
    )
    (folder / "index.html").write_bytes(html.encode())
    h = sha(folder / "index.html")
    ctx = browser.new_context(
        offline=True, viewport={"width": 1440, "height": 900}, device_scale_factor=1
    )
    try:
        page = ctx.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto((folder / "index.html").resolve().as_uri())
        page.evaluate("document.fonts.ready")
        assert not errors, errors
        assert page.locator(".hero h1").inner_text(timeout=2500) == profile["styleName"]
        assert page.locator(".swatch i").evaluate_all(
            "els=>els.length>=3 && els.every(e=>e.style.background)"
        )
        Image.open(io.BytesIO(page.screenshot(animations="disabled"))).save(
            folder / "cover.webp", lossless=True, method=4
        )
        for i in [1, 2, 3]:
            page.locator("nav button").nth(i).click(timeout=2500)
            assert not errors, errors
            assert (
                "undefined"
                not in page.locator("main").inner_text().split("原始组件参数")[0][:350]
            ), slug
    finally:
        ctx.close()
    now = datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds")
    src = next(e for e in SOURCES["entries"] if e["slug"] == slug)
    old = read_yaml((origin / "workflow.yaml").read_text("utf8"))
    report = "v3-rollout/" + slug
    meta = dict(
        schemaVersion=3,
        id=slug,
        type="design-system",
        brand=brand,
        status="review",
        style=dict(
            name=profile["styleName"],
            nameEn=profile["aliases"][-1],
            summary=profile["summary"],
            overview=profile["overview"],
            aliases=profile["aliases"],
            tags=profile["tags"],
            suitableFor=[good],
            unsuitableFor=[bad],
            evidence=[
                dict(source="DESIGN.md", sections=names[:3]),
                dict(
                    source="index.html",
                    observation="首页配色与" + SCENES[slug][1] + "示意图",
                ),
            ],
        ),
        source=dict(
            url=src["detail"],
            organization="GetDesign",
            license="unknown",
            collectedAt=SOURCES["startedAt"],
            verifiedAt=None,
            localArchive=origin.relative_to(ROOT).as_posix(),
            originalHash=sha(origin / "specification/DESIGN.md"),
        ),
        files=dict(
            html="index.html",
            specification="DESIGN.md",
            translation="DESIGN.zh.md",
            cover="cover.webp",
        ),
        version=dict(asset=1, template=3),
        relations=dict(
            pages=[], components=[], interactions=[], motions=[], instances=[]
        ),
        sync=dict(
            status="review",
            htmlHash=h,
            specificationHash=sha(folder / "DESIGN.md"),
            translationHash=sha(folder / "DESIGN.zh.md"),
            coverSourceHash=h,
        ),
        cover=dict(
            source="index.html",
            hash=sha(folder / "cover.webp"),
            dependencies={},
            generatedAt=now,
            status="ready",
            viewport=dict(width=1440, height=900),
            templateVersion=3,
            browser=browser.version,
        ),
        workflow=dict(
            mode="spec-first",
            currentStep="review",
            completedSteps=["archive", "style", "preview", "cover"],
            issues=["复核中文初译、视觉还原、参数语义和来源许可"]
            + (["核对从正文提取的词元及角色"] if plain else []),
            nextAction="查阅逐套验收报告，人工复核后决定是否发布",
            originalRecord=old,
        ),
        validation=dict(status="review", reportId=report, batch=batch),
    )
    (folder / "metadata.yaml").write_bytes(dump(meta).encode())


def check_originals():
    for name, expected in ORIGINALS.items():
        slug, relative = name.split("/", 1)
        if slug in {"airbnb", "linear.app", "dell-1996"} and relative in FILES:
            # 基准原稿独立归档，英文主稿与封面仍须同时核对在用副本。
            if sha(BASE.parent / "pilot-v3" / name) != expected:
                raise ValueError("基准原稿已变化 " + name)
            if relative in {"DESIGN.zh.md", "index.html", "metadata.yaml"}:
                continue
        if sha(LIB / name) != expected or (
            name.split("/")[0] in SCENES and sha(BASE / name) != expected
        ):
            raise ValueError("基线已变化 " + name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch", type=int, choices=range(1, 8))
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--chrome", type=Path, required=True)
    parser.add_argument("--only", nargs="+")
    args = parser.parse_args()
    work = args.out.resolve()
    if (
        not work.is_relative_to(ROOT / ".runtime")
        or args.chrome.resolve().drive.upper() == "C:"
    ):
        parser.error("使用工作区 .runtime 暂存目录及非系统盘浏览器")
    check_originals()
    with sync_playwright() as engine:
        browser = engine.chromium.launch(executable_path=str(args.chrome))
        try:
            for slug in BATCHES[args.batch - 1]:
                if args.only and slug not in args.only:
                    continue
                folder = work / slug
                folder.mkdir(parents=True)
                build(slug, folder, browser, args.batch)
                print(args.batch, slug, flush=True)
        finally:
            browser.close()


if __name__ == "__main__":
    main()
