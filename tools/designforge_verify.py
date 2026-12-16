"""只读验证 DesignForge v3 交付包。默认只解析文件，不运行 HTML。"""
import argparse
import hashlib
import json
import re
import sqlite3
from collections import Counter, defaultdict
from contextlib import closing
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml
from bs4 import BeautifulSoup
from PIL import Image

from designforge_check import FRONT, LIB, ROOT, check_asset, flatten, read_yaml, safe

FILES = dict(specification="DESIGN.md", translation="DESIGN.zh.md", html="index.html",
             cover="cover.webp", metadata="metadata.yaml")
LEGACY = ("style.yaml", "workflow.yaml")
TABS = ["首页", "HTML参数化说明", "HTML化MD", "相关实例"]
TOPICS = "设计理念 配色 字体 布局 间距 圆角 阴影 组件 动效 3D特效".split()
CATALOG = ROOT / "content/catalog/design-systems.json"
DATABASE = ROOT / "app/backend/data/designforge.db"


def compact(value):
    return "".join(value.split())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inside(folder, path):
    # 禁止通过目录联接或文件链接借用其他系统的交付物。
    if safe(path) != path or not path.is_relative_to(folder):
        raise ValueError(f"引用越界或使用链接 {path.name}")
    return path


def mapping(value):
    return value if isinstance(value, dict) else {}


def check_metadata(meta, row):
    errors, review = row["errors"], row["review"]
    hashes = row["sha256"]
    if meta.get("schemaVersion") != 3 or meta.get("type") != "design-system":
        review.append("metadata.yaml 版本或类型与第 7.5 节建议结构不同")
    for key in ("brand", "id", "status"):
        if not isinstance(meta.get(key), str) or not meta[key].strip():
            errors.append(f"metadata.yaml 缺少 {key}")
    row["id"] = str(meta.get("id", ""))
    style = mapping(meta.get("style"))
    for key in ("name", "nameEn", "summary"):
        if not isinstance(style.get(key), str) or not style[key].strip():
            errors.append(f"风格字段 style.{key} 缺失")
    name = str(style.get("name", "")).strip()
    if name and name.casefold() in {row["slug"].casefold(), str(meta.get("brand")).strip().casefold()}:
        errors.append("风格名称仅包含品牌或目录名")
    for key in ("tags", "aliases", "suitableFor", "unsuitableFor"):
        words = style.get(key)
        if not isinstance(words, list) or not words or not all(isinstance(x, str) and x.strip() for x in words):
            errors.append(f"style.{key} 需要非空词列表")
    source = mapping(meta.get("source"))
    if not (style.get("evidence") or meta.get("evidence") or source.get("url")):
        review.append("缺少可追溯的风格分析依据")
    if source.get("license") in (None, "", "unknown") or not source.get("verifiedAt"):
        review.append("来源许可或核验时间待确认")
    for key in ("workflow", "version", "relations", "validation"):
        if not mapping(meta.get(key)):
            review.append(f"metadata.yaml 待核对 {key}")
    for role, expected in FILES.items():
        if role == "metadata":
            continue
        actual = mapping(meta.get("files")).get(role)
        if actual is None:
            review.append(f"未声明 files.{role}")
        elif actual != expected:
            errors.append(f"files.{role} 指向 {actual}，应为 {expected}")
    sync = mapping(meta.get("sync"))
    changed = []
    for key, role in (("htmlHash", "html"), ("specificationHash", "specification"),
                      ("translationHash", "translation"), ("coverSourceHash", "html")):
        expected = str(sync.get(key) or "").lower().removeprefix("sha256:")
        actual = hashes.get(FILES[role])
        if not expected:
            review.append(f"缺少基线 sync.{key}")
        elif actual and expected != actual:
            if key == "coverSourceHash":
                errors.append("cover_outdated 封面来源与当前 index.html 摘要不符")
            else:
                changed.append(role)
    if changed:
        state = "conflict" if {"html", "specification"} <= set(changed) else "待同步"
        errors.append(f"{state} 基线已变化 {', '.join(changed)}")
    if sync.get("status") in ("conflict", "failed", "cover_outdated"):
        errors.append(f"未解决的同步状态 {sync['status']}")
    elif sync.get("status") != "synced":
        review.append(f"同步状态待确认 {sync.get('status')}")
    cover = mapping(meta.get("cover"))
    deps = mapping(cover.get("dependencies"))
    if not all(cover.get(k) for k in ("generatedAt", "viewport", "templateVersion", "status")):
        review.append("封面生成时间、视口、模板版本或截图状态需查记录")
    if cover.get("templateVersion") and cover["templateVersion"] != mapping(meta.get("version")).get("template"):
        errors.append("封面模板版本与当前版本不一致")
    if cover.get("source", "index.html") != "index.html":
        errors.append("封面来源必须为当前 index.html")
    if cover.get("hash") and cover["hash"] != hashes.get("cover.webp"):
        errors.append("封面文件摘要不符")
    for key, value in deps.items():
        if row["dependencies"].get(key) != value:
            errors.append(f"封面依赖摘要不符或依赖缺失 {key}")
    if row["dependencies"].keys() - deps.keys():
        review.append("assets 中存在未记录封面依赖摘要的资源")


def check_html(folder, html, meta, row):
    errors, review = row["errors"], row["review"]
    soup = BeautifulSoup(html, "html.parser")
    nav = soup.select_one('header nav, nav[aria-label="页面"], nav[data-main], nav.tabs') or soup.find("nav")
    labels = [compact(n.get_text()) for n in nav.select('a,button,[role="tab"]')] if nav else []
    if labels and labels != TABS:
        errors.append(f"主导航内容或顺序不符 {labels}")
    elif not labels:
        (review if soup.script else errors).append("静态页面未识别四入口")
    if nav and nav.select_one('#copy,[data-copy-design]'):
        errors.append("复制 DESIGN.md 应独立于导航")
    if not soup.select_one("#copy,[data-copy-design]") and "复制DESIGN.md" not in compact(soup.get_text()):
        (review if soup.script else errors).append("静态页面未识别复制 DESIGN.md")
    title = soup.select_one('.hero h1,[data-page="home"] h1,main h1')
    name = mapping(meta.get("style")).get("name")
    if not title:
        review.append("首页主标题待浏览器验证")
    elif name and compact(str(name)) not in compact(title.get_text()):
        review.append(f"首页主标题与风格名不一致 {title.get_text(strip=True)[:80]}")
    if soup.find("base", href=True):
        review.append("需在独立副本核对 base 路径")
    refs = [n.get("src") or n.get("href") or n.get("poster") for n in
            soup.select("[src],link[href],video[poster]")]
    refs.extend(re.findall(r'url\(\s*[\'"]?([^\'")]+)', "\n".join(
        [x.get_text() for x in soup.select("style")] + [n["style"] for n in soup.select("[style]")]), re.I))
    for ref in filter(None, refs):
        url = urlsplit(ref.strip())
        if url.scheme in ("data", "blob") or ref.startswith("#"):
            continue
        if url.scheme in ("http", "https") or url.netloc:
            review.append("存在网络引用，需核对离线降级")
            continue
        parts = unquote(url.path).replace("\\", "/").removeprefix("./").split("/")
        if url.scheme or parts[0] != "assets" or ".." in parts:
            errors.append(f"资源未使用包内 assets 相对路径 {url.path[:100]}")
        elif not inside(folder, folder.joinpath(*parts)).is_file():
            errors.append(f"缺少依赖 {url.path[:100]}")
    for key in ("design-source", "raw"):
        raw = soup.find(id=key)
        if raw and raw.get_text() and (folder / "DESIGN.md").is_file():
            if raw.get_text() != (folder / "DESIGN.md").read_text("utf8"):
                errors.append(f"#{key} 内嵌英文稿与 DESIGN.md 不同")
    rules = defaultdict(set)
    for item in soup.select("[data-rule]"):
        rules[item["data-rule"]].add(compact(item.get_text()))
    for key, texts in rules.items():
        if len(texts) > 1:
            errors.append(f"共享描述 {key} 在两处不一致")
    if not rules or any(len(soup.find_all(attrs={"data-rule": key})) < 2 for key in rules):
        row["unverified"].append("参数与正文的共享描述未静态标记")
    spec = folder / "DESIGN.md"
    front = FRONT.match(spec.read_text("utf-8-sig")) if spec.is_file() else None
    if front:
        definitions = read_yaml(front[1])
        values = dict(flatten(definitions))
        snapshot = soup.select_one('script#df-source[type="application/json"]')
        if snapshot:
            data = json.loads(snapshot.string or "")
            if not isinstance(data, dict) or data.get("slug") != folder.name:
                errors.append("HTML 内嵌的系统标识与目录不符")
                return
            if data.get("text") != spec.read_text("utf8"):
                errors.append("HTML 英文快照与 DESIGN.md 不符")
            groups = {"colors", "spacing", "typography", "rounded", "components"} | definitions.keys()
            embedded = dict(flatten({k: data[k] for k in groups if k in data}))
            different = sorted(k for k in values.keys() | embedded.keys() if values.get(k) != embedded.get(k))
            for k in different:
                errors.append(f"{k} 规范 {values.get(k)}，内嵌 {embedded.get(k)}")
            row["evidence"].append(f"已核对内嵌规范字段 {len(values)} 项，差异 {len(different)} 项")
        for el in soup.select("[data-token]"):
            for field in ("description", "state", "usage", "unit"):
                key = el["data-token"].removesuffix(".value") + "." + field
                if key in values and el.has_attr("data-" + field) and el["data-" + field] != values[key]:
                    errors.append(f"{key} 规范 {values[key]}，样张 {el['data-' + field]}")


def audit(folder):
    row = dict(slug=folder.name, layout="未知", sha256={}, dependencies={}, errors=[], review=[],
               unverified=["平台同版打开、收藏、下载和关联实例", "视觉辨识、翻译语义、授权与人工审核"],
               evidence=[])
    errors, review = row["errors"], row["review"]
    try:
        if not re.fullmatch(r"[\w-]+(?:\.[\w-]+)*", folder.name):
            errors.append("目录名无效")
        if safe(folder) != folder or not folder.is_dir():
            raise ValueError("目录不存在或使用了链接")
        for name in FILES.values():
            path = inside(folder, folder / name)
            if path.is_file():
                row["sha256"][name] = digest(path)
                if not path.stat().st_size:
                    errors.append(f"{name} 为空")
        old = [p for p in LEGACY if inside(folder, folder / p).is_file()]
        for name in ("specification", "localized"):
            base = inside(folder, folder / name)
            if base.is_dir():
                old.extend(f"{name}/{p.name}" for p in sorted(base.iterdir()) if inside(folder, p).is_file())
        row["legacy"] = old
        row["legacySha256"] = {p: digest(folder / p) for p in old}
        missing = [name for name in FILES.values() if name not in row["sha256"]]
        row["missing"] = missing
        legacy = not row["sha256"] and bool(old)
        row["layout"] = "旧格式" if legacy else "部分交付" if missing else "五文件"
        if legacy:
            review.append("旧格式待迁移，不能通过 v3 正式交付")
        elif missing:
            errors.append("缺少 " + "、".join(missing))
        if not legacy:
            assets = inside(folder, folder / "assets")
            if assets.is_dir():
                for path in sorted(assets.rglob("*")):
                    if inside(folder, path).is_file():
                        row["dependencies"][path.relative_to(folder).as_posix()] = digest(path)
            meta = {}
            if "metadata.yaml" in row["sha256"]:
                meta = read_yaml((folder / "metadata.yaml").read_text("utf-8-sig"))
                check_metadata(meta, row)
            if "cover.webp" in row["sha256"]:
                try:
                    with Image.open(folder / "cover.webp", formats=["WEBP"]) as image:
                        image.load()
                        row["evidence"].append(f"WebP {image.width}×{image.height}")
                except (OSError, ValueError, Image.DecompressionBombError):
                    errors.append("cover.webp 无法解码为有效 WebP")
            if "index.html" in row["sha256"]:
                check_html(folder, (folder / "index.html").read_text("utf-8-sig"), meta, row)
        err, pending, evidence = check_asset(folder, flat=not legacy)
        errors.extend(err)
        review.extend(pending)
        row["evidence"].extend(evidence)
    except (OSError, ValueError, yaml.YAMLError, RecursionError, TypeError) as exc:
        errors.append(f"输入检查失败 {str(exc)[:240]}")
    row["review"] = list(dict.fromkeys(review))
    return row

def reconcile(rows, index):
    counts = Counter(row.get("id") for row in rows if row.get("id"))
    for row in rows:
        if counts[row.get("id")] > 1:
            row["errors"].append(f"重复资产 ID {row['id']}")
    if index is None:
        return []
    items = index["items"]
    slugs = Counter(it["slug"] for it in items)
    ids = Counter(it["id"] for it in items)
    notes = [f"历史索引重复 {k}" for group in (slugs, ids) for k, n in group.items() if n > 1]
    if index.get("count") != len(items):
        notes.append("历史索引声明数量与列表不符")
    for row in rows:
        if row["slug"] not in slugs:
            row["review"].append("历史归档索引未列出此目录")
    notes.extend(f"历史索引有记录但缺目录 {k}" for k in sorted(slugs.keys() - {r["slug"] for r in rows}))
    return notes


def check_database(rows, database, *, full=False):
    """只读查询当前目录快照，不导入后端、执行迁移或更新索引。"""
    path = safe(database)
    if not path.is_file():
        raise ValueError("未找到项目内 SQLite 文件")
    systems = defaultdict(set)
    indexed = defaultdict(dict)
    with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as db:
        db.execute("PRAGMA query_only=ON")
        for slug, kind, rel, sha in db.execute("""
                SELECT r.slug, r.kind, f.path, f.sha256
                FROM resources r LEFT JOIN resource_files f ON f.resource_id = r.id
                WHERE r.available = 1 AND r.kind IN ('design_system','design_style')"""):
            systems[slug].add(kind)
            if rel:
                indexed[slug][rel] = sha
    for row in rows:
        slug = row["slug"]
        matches = 0
        missing, stale = [], []
        if "design_system" not in systems.get(slug, set()):
            row["errors"].append("SQLite 缺少可用设计系统记录")
        else:
            # 新旧共存时以五文件为准。数据库返回的路径仅作字符串比较。
            expected = (row["legacySha256"] if row["layout"] == "旧格式"
                        else {**row["sha256"], **row["dependencies"]})
            for name, sha in expected.items():
                rel = f"design-systems/{slug}/{name}"
                if rel not in indexed[slug]:
                    missing.append(name)
                elif sha != indexed[slug][rel]:
                    stale.append(name)
                else:
                    matches += 1
            if missing:
                row["errors"].append("SQLite 未索引 " + "、".join(missing))
            if stale:
                row["errors"].append("SQLite 摘要已过期 " + "、".join(stale))
        row["database"] = dict(available="design_system" in systems.get(slug, set()),
                               matched=matches, missing=missing, stale=stale)
        row["evidence"].append(f"SQLite {path.relative_to(ROOT)} 同版文件 {matches} 项")
    if not full:
        return []
    absent = {s for s, kinds in systems.items() if "design_system" in kinds} - {r["slug"] for r in rows}
    return [f"SQLite 中可用但目录缺失 {slug}" for slug in sorted(absent)]


def report(rows, notes):
    for row in rows:
        row["result"] = ("校验失败" if row["errors"] else "待复核" if row["review"] else "自动检查通过")
    result = dict(total=len(rows), layouts=dict(Counter(r["layout"] for r in rows)),
                  results=dict(Counter(r["result"] for r in rows)), indexReview=notes, items=rows)
    checked = [r["database"] for r in rows if "database" in r]
    if checked:
        result["database"] = dict(available=sum(d["available"] for d in checked),
                                  matchedFiles=sum(d["matched"] for d in checked),
                                  missingFiles=sum(len(d["missing"]) for d in checked),
                                  staleFiles=sum(len(d["stale"]) for d in checked))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("slug", nargs="?")
    group.add_argument("--all", action="store_true")
    parser.add_argument("--json", action="store_true", help="输出结构化报告到标准输出")
    parser.add_argument("--database", type=Path, nargs="?", const=DATABASE,
                        help="只读核对 SQLite，可指定仓库内数据库路径，默认 app/backend/data/designforge.db")
    parser.add_argument("--chrome", type=Path, help="只对已审查的本地单套 HTML 做离线浏览器验证")
    args = parser.parse_args()
    if args.chrome and (args.all or not args.chrome.is_file() or args.chrome.resolve().drive.upper() == "C:"):
        parser.error("浏览器实测仅限单套可信资产，请指定非系统盘的 Chromium")
    if not args.all and (not re.fullmatch(r"[\w-]+(?:\.[\w-]+)*", args.slug) or not (LIB / args.slug).is_dir()):
        parser.error("请选择已有的资产目录名")
    folders = sorted(p for p in LIB.iterdir() if p.is_dir()) if args.all else [LIB / args.slug]
    if not folders:
        parser.error("未找到资产目录")
    rows = [audit(folder) for folder in folders]
    try:
        index = json.loads(safe(CATALOG).read_text("utf-8-sig")) if args.all else None
        notes = reconcile(rows, index)
    except (KeyError, OSError, ValueError, TypeError) as exc:
        notes = [f"历史索引无法核对 {str(exc)[:160]}"]
    database_checked = False
    if args.database:
        try:
            notes.extend(check_database(rows, args.database, full=args.all))
            database_checked = True
        except (sqlite3.Error, ValueError, OSError) as exc:
            notes.append(f"SQLite 未能核对 {str(exc)[:160]}")
    for folder, row in zip(folders, rows):
        if not database_checked:
            row["unverified"].append("SQLite 当前资源与文件索引")
        missing_spec = row.get("missing") == ["DESIGN.md"]
        if args.chrome and "index.html" in row["sha256"] and (not row["errors"] or missing_spec):
            from designforge_verify_browser import verify
            verify(folder, row, args.chrome)
        else:
            row["unverified"].append("浏览器四入口、复制、计算样式、真实首屏比对")
            if args.chrome:
                row["review"].append("缺少主 HTML 或存在静态错误，跳过浏览器执行")
    result = report(rows, notes)
    if args.json:
        print(json.dumps(result, ensure_ascii=False))
    else:
        for row in rows:
            print(f"[{row['result']}] {row['slug']} · {row['layout']}")
            if row.get("missing"):
                print("  未交付", "、".join(row["missing"]))
            for key, label in (("errors", "失败"), ("review", "复核"), ("unverified", "未测"), ("evidence", "证据")):
                for value in row[key]:
                    print(f"  {label} {value}")
        print("索引待复核", notes)
        if "database" in result:
            db = result["database"]
            print(f"SQLite 可用 {db['available']} 套，同版 {db['matchedFiles']} 个文件，"
                  f"未索引 {db['missingFiles']} 个，摘要不一致 {db['staleFiles']} 个")
        print(f"共 {len(rows)} 套", result["layouts"], result["results"])
    return 1 if any(r["errors"] for r in rows) else 3 if notes or any(r["review"] for r in rows) else 0


if __name__ == "__main__":
    raise SystemExit(main())
