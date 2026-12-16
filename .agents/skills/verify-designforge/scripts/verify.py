"""启动隔离的真实 DesignForge，实测用户路径，保留证据后回收本次实例。"""
import argparse
import hashlib
import json
import os
import re
import shutil
import socket
import sqlite3
import subprocess
import tempfile
import time
import traceback
import urllib.request
from contextlib import closing
from pathlib import Path
from uuid import uuid4
from zipfile import ZipFile

import psutil
from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[4]
FRONT = ROOT / "app/frontend"
BACK = ROOT / "app/backend"
PY = BACK / ".venv/Scripts/python.exe"
PROOFS = ROOT / ".runtime/verify-designforge"
HTTP = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def fetch(url):
    with HTTP.open(url, timeout=3) as response:
        return response.read()


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf8")


def port():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def sql(path, query, args=()):
    with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as db:
        return db.execute(query, args).fetchall()


def owned(proc, number):
    # Windows 虚拟环境可能经启动器派生实际 Python 进程。
    if proc.poll() is not None:
        raise RuntimeError(f"服务提前退出 {proc.pid}，请查 launch.log")
    parent = psutil.Process(proc.pid)
    for child in [parent, *parent.children(recursive=True)]:
        try:
            if any(s.status == "LISTEN" and s.laddr == ("127.0.0.1", number)
                   for s in child.net_connections(kind="tcp")):
                return child.pid
        except psutil.NoSuchProcess:
            continue
    return None


def stop(proc):
    if proc.poll() is None:
        parent = psutil.Process(proc.pid)
        tree = [*reversed(parent.children(recursive=True)), parent]
        for child in tree:
            try:
                child.terminate()
            except psutil.NoSuchProcess:
                pass
        _, alive = psutil.wait_procs(tree, timeout=4)
        for child in alive:
            child.kill()
    proc.wait(timeout=6)


def doctor(state):
    """只查询本次进程、编译产物、代理、API 与迁移后的数据。"""
    db = state["db"]
    base = state["base"]
    owners = {key: owned(proc, number) for key, (proc, number) in state["servers"].items()}
    require(all(owners.values()), "监听端口不属于本轮启动的进程")
    require(fetch(base + "/") == (state["dist"] / "index.html").read_bytes(), "网页构建版本不符")
    for origin in (base, state["api"]):
        require(json.loads(fetch(origin + "/health")) == {"database": "ok", "status": "ok"}, "数据库未就绪")
    counts = dict(sql(db, "SELECT kind,count(*) FROM resources WHERE available=1 GROUP BY kind"))
    require(counts and json.loads(fetch(base + "/api/v1/catalog/counts")) == counts, "代理统计与隔离库不符")
    require(sql(db, "SELECT status FROM index_jobs") == [("completed",)], "空库导入未完成")
    items = json.loads(fetch(base + "/api/v1/resources?kind=design_system&q=airbnb"))["items"]
    target = next((it for it in items if it["slug"] == "airbnb"), None)
    require(target and sql(db, "SELECT id FROM resources WHERE id=? AND favorite=0", (target["id"],)),
            "缺少 Airbnb 或首次收藏状态异常")
    detail = json.loads(fetch(base + "/api/v1/resources/" + target["id"]))
    spec = next(f for f in detail["files"] if f["role"] == "specification")
    actual = hashlib.sha256(fetch(base + "/api/v1/files/" + spec["id"])).hexdigest()
    require(actual == spec["sha256"], "英文规范响应与索引不一致")
    return dict(owners=owners, site=base, api=state["api"], database=str(db), counts=counts,
                htmlSha256=hashlib.sha256(fetch(base + "/")).hexdigest(), englishSha256=actual,
                migration=sql(db, "SELECT version_num FROM alembic_version")[0][0], target=target["id"])


def launch(tmp, proof, servers, log):
    api_port, site_port = port(), port()
    while api_port == site_port:
        site_port = port()
    api, base = [f"http://127.0.0.1:{p}" for p in (api_port, site_port)]
    db, dist = tmp / "designforge.db", tmp / "dist"
    env = dict(os.environ, DESIGNFORGE_ROOT=str(ROOT), DESIGNFORGE_DATA_DIR=str(tmp),
               DATABASE_URL="sqlite:///" + db.as_posix(), CORS_ORIGINS=base,
               DESIGNFORGE_API_URL=api, VITE_API_BASE_URL="/api/v1", PYTHONUTF8="1",
               PYTHONDONTWRITEBYTECODE="1", NODE_COMPILE_CACHE=str(tmp / "node-cache"))
    node = shutil.which("node")
    require(node and PY.is_file(), "缺少 Node 或 app/backend/.venv，请检查 README 本地开发步骤")
    vite = [node, "node_modules/vite/bin/vite.js"]
    out = ["--configLoader", "runner", "--outDir", str(dist)]
    py = [str(PY), "-B", "-m"]
    opts = dict(env=env, stdout=log, stderr=subprocess.STDOUT, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    for cwd, cmd in [(FRONT, [node, "node_modules/typescript/bin/tsc", "--noEmit"]),
                     (FRONT, [*vite, "build", *out]), (BACK, [*py, "alembic", "upgrade", "head"]),
                     (BACK, [*py, "app.modules.resources.service"])]:
        print(subprocess.list2cmdline(cmd), file=log, flush=True)
        subprocess.run(cmd, cwd=cwd, check=True, timeout=120, **opts)
    require(db.is_file() and sql(db, "SELECT status FROM index_jobs") == [("completed",)], "迁移或导入失败")
    for key, cwd, number, cmd in [
            ("api", BACK, api_port, [*py, "uvicorn", "app.main:app"]),
            ("site", FRONT, site_port, [*vite, "preview", *out, "--strictPort"])]:
        process = subprocess.Popen([*cmd, "--host", "127.0.0.1", "--port", str(number)], cwd=cwd, **opts)
        servers[key] = (process, number)
        print(key, process.pid, number, file=log, flush=True)
    deadline = time.monotonic() + 35
    while not all(owned(proc, p) for proc, p in servers.values()):
        require(time.monotonic() < deadline, "等待监听超时")
        time.sleep(.2)
    state = dict(api=api, base=base, db=db, dist=dist, servers=servers)
    state["ready"] = doctor(state)
    write(proof / "doctor.json", state["ready"])
    return state


def sidebar(page, section):
    page.locator(f'aside nav a[href="/{section}"]').click()


def open_styles(page):
    sidebar(page, "design-systems")
    page.get_by_role("button", name="风格视图", exact=True).click()
    expect(page.get_by_role("button", name="风格视图", exact=True)).to_have_attribute("aria-pressed", "true")


def catalog(page, state, record):
    page.locator('.metrics a[href="/design-systems"]').click()
    expect(page.locator(".card")).to_have_count(16)
    first = page.locator(".card a").first.get_attribute("href")
    record("从工作台进入设计系统第一页", first=first)
    page.get_by_label("下一页", exact=True).click()
    expect(page).to_have_url(re.compile(r"page=2"))
    expect(page.locator(".card a").first).not_to_have_attribute("href", first)
    page.get_by_label("列表", exact=True).click()
    expect(page.locator(".rows .card")).to_have_count(16)
    record("翻页并切换列表", view="list")
    field = page.get_by_label("筛选资源")
    field.fill("df-unmatched-" + uuid4().hex)
    expect(page.get_by_text("没有符合条件的资源", exact=False)).to_be_visible()
    record("筛选无结果")
    page.get_by_role("button", name="清除筛选").click()
    expect(page.locator(".grid .card")).to_have_count(16)
    open_styles(page)
    field.fill("暖纸 陶橙")
    card = page.locator(".card").filter(has_text="暖纸陶橙编辑风")
    expect(card).to_have_count(1)
    expect(page.locator('aside nav a[href="/styles"]')).to_have_count(0)
    expect(page.locator('aside nav a[href="/design-systems"]')).to_have_count(1)
    expect(card.locator(".info p")).to_be_visible()
    page.get_by_role("button", name="资源视图", exact=True).click()
    expect(field).to_have_value("暖纸 陶橙")
    expect(card.locator(".info p")).to_have_count(0)
    page.get_by_role("button", name="风格视图", exact=True).click()
    record("统一设计系统切换视图保留组合搜索")
    card.locator("a").click()
    expect(page.frame_locator(".packageViewer iframe").locator(".hero h1")).to_have_text("暖纸陶橙编辑风")
    record("打开暖纸陶橙编辑风详情")
    page.get_by_label("返回设计系统列表").click()
    expect(card.locator(".info p")).to_be_visible()
    expect(field).to_have_value("暖纸 陶橙")
    page.goto(state["base"] + "/styles?q=Airbnb&view=list")
    expect(page).to_have_url(re.compile(r"/design-systems\?.*mode=style"))
    expect(page.locator(".rows .card .info p").first).to_be_visible()
    expect(field).to_have_value("Airbnb")
    record("旧风格入口保留查询与列表排列")
    page.keyboard.press("Control+k")
    search = page.get_by_label("全局搜索")
    expect(search).to_be_focused()
    search.fill("Airbnb")
    search.press("Enter")
    target = state["ready"]["target"]
    links = page.locator(f'.card a[href="/design-systems/{target}"]')
    expect(links).to_have_count(1)
    record("全局搜索将同一系统的风格与资源合为一张卡", target=target)


def favorite(page, state, record):
    target = state["ready"]["target"]
    sidebar(page, "design-systems")
    card = page.locator(".card").filter(has=page.locator(f'a[href="/design-systems/{target}"]'))
    save = card.locator("button.save")
    expect(save).to_have_attribute("aria-pressed", "false")
    record("从系统列表定位未收藏的 Airbnb", target=target)
    path = "/api/v1/resources/" + target

    def change(button, wanted):
        with page.expect_response(lambda r: r.request.method == "PATCH" and r.url == state["base"] + path) as response:
            button.click()
        res = response.value
        require(res.ok and res.json()["favorite"] is wanted, "收藏响应与预期不符")
        saved = sql(state["db"], "SELECT favorite FROM resources WHERE id=?", (target,))
        edits = sql(state["db"], "SELECT details FROM resource_changes WHERE resource_id=? AND action='edit' ORDER BY id",
                    (target,))
        require(saved == [(int(wanted),)] and edits and json.loads(edits[-1][0])["favorite"] is wanted,
                "收藏或变更记录未持久化")
        return dict(http=res.status, favorite=bool(saved[0][0]), edits=len(edits))

    page.get_by_role("button", name="风格视图", exact=True).click()
    result = change(save, True)
    page.get_by_role("button", name="资源视图", exact=True).click()
    page.get_by_role("button", name="仅收藏", exact=True).click()
    expect(page.locator(".card")).to_have_count(1)
    expect(save).to_have_attribute("aria-pressed", "true")
    page.reload()
    expect(save).to_have_attribute("aria-pressed", "true")
    page.locator('header a[href="/favorites"]').click()
    expect(card).to_have_count(1)
    record("列表收藏并刷新，从顶栏进入我的收藏", **result)
    card.locator("a").click()
    detail = page.locator(".packageViewer button.save")
    expect(detail).to_have_attribute("aria-pressed", "true")
    result = change(detail, False)
    expect(detail).to_have_attribute("aria-pressed", "false")
    sidebar(page, "favorites")
    expect(page.get_by_text("点击卡片上的书签即可收藏")).to_be_visible()
    record("详情取消收藏，从侧栏确认空态", **result)
    sidebar(page, "")
    expect(page.locator('.metrics a[href="/favorites"] b')).to_have_text("0")
    page.locator('.metrics a[href="/favorites"]').click()
    expect(page.get_by_text("点击卡片上的书签即可收藏")).to_be_visible()
    record("工作台收藏计数归零，统计入口与空态一致")


def detail(page, state, record):
    target = state["ready"]["target"]
    page.locator(f'.block .card a[href="/design-systems/{target}"]').first.click()
    frame = page.frame_locator(".packageViewer iframe")
    expect(frame.locator(".hero h1")).to_have_text("明亮留白的圆润卡片风")
    tabs = frame.locator("nav button")
    expect(tabs).to_have_text(["首页", "HTML 参数化说明", "HTML 化 MD", "相关实例"])
    record("从精选风格打开首页")
    tabs.nth(1).click()
    expect(frame.locator("article section")).to_have_count(10)
    expect(frame.locator(".color i").first).to_be_visible()
    record("参数页展示十类内容和色块")
    frame.locator("article section").nth(1).locator(".binding button").first.click()
    expect(frame.locator(".md .original").first).to_be_visible()
    expect(frame.get_by_role("button", name="英文", exact=True)).to_have_attribute("aria-pressed", "true")
    frame.get_by_role("button", name="中英对照").click()
    pairs = frame.locator(".md .parallel")
    expect(pairs.first.locator(".original,.cn")).to_have_count(2)
    record("从配色定位英文规范并显示双语章节", pairs=pairs.count())
    frame.locator("#md1 .binding button").first.click()
    expect(frame.locator("article section").nth(1)).to_be_focused()
    tabs.nth(2).click()
    expect(frame.locator(".md .original").first).to_be_visible()
    tabs.nth(3).click()
    expect(page.locator(".viewer iframe")).to_have_attribute("sandbox", "allow-scripts")
    expect(page.locator(".relations a").filter(has_text="搜索无结果")).to_be_visible()
    record("返回参数后逐个进入文档和实例，确认沙箱")
    tabs.nth(0).click()
    expect(frame.locator(".intro")).to_be_visible()
    sidebar(page, "recent")
    page.reload()
    expect(page.locator(f'.card a[href="/design-systems/{target}"]')).to_be_visible()
    recent = page.evaluate("JSON.parse(localStorage.getItem('df.recent'))")
    require(recent == [target], "最近浏览未按资源去重或刷新后丢失")
    record("最近浏览刷新后保留一项", recent=recent)


def demo(page, state, record):
    target = state["ready"]["target"]
    sidebar(page, "design-systems")
    page.locator(f'.card a[href="/design-systems/{target}"]').click()
    page.frame_locator(".packageViewer iframe").get_by_role("button", name="相关实例", exact=True).click()
    page.locator(".relations a").filter(has_text="搜索无结果").click()
    expect(page.get_by_role("heading", name="搜索无结果时保留条件", exact=True)).to_be_visible()
    case = page.url
    page.locator(".relations a").filter(has_text="交互演示工坊").click()
    expect(page.get_by_role("heading", name="交互演示工坊", exact=True)).to_be_visible()
    workshop = page.url
    record("从 Airbnb 经交互案例进入工坊", case=case)
    sidebar(page, "interactions")
    page.locator(".card a").filter(has_text="搜索无结果时保留条件").click()
    expect(page).to_have_url(case)
    sidebar(page, "instances")
    page.locator(".card a").filter(has_text="交互演示工坊").click()
    expect(page).to_have_url(workshop)
    expect(page.locator(".viewer iframe")).to_have_attribute("sandbox", "allow-scripts")
    page.get_by_label("全屏预览", exact=True).click()
    frame = page.frame_locator(".viewer.full iframe")
    frame.locator("#tabSearch").click()
    frame.locator("#six").click()
    frame.locator("#find").click()
    expect(frame.locator("#result")).to_have_text("没有适合 6 人的房源")
    record("从案例和实例列表复核入口，全屏搜索六人无结果")
    frame.locator("#recover").click()
    expect(frame.locator("#result")).to_have_text("找到 1 间小屋 · 湖畔 · 本周末 · 4 人")
    record("改为四人，保留目的地与日期")
    page.get_by_label("退出全屏", exact=True).click()
    expect(page.locator(".viewer.full")).to_have_count(0)
    record("退出全屏回到工坊")


def packages(page, state, record):
    core = ("index.html", "DESIGN.md", "DESIGN.zh.md", "metadata.yaml", "cover.webp")
    for slug in ("airbnb", "linear.app", "dell-1996"):
        folder = ROOT / "content/design-systems" / slug
        uid, title = sql(state["db"], "SELECT id,title FROM resources WHERE kind='design_system' AND slug=?", (slug,))[0]
        home = title.split(" · ")[0]
        open_styles(page)
        link = page.locator(f'.card a[href="/design-systems/{uid}"]')
        image = link.locator("img")
        expect(image).to_be_visible()
        cover = image.get_attribute("src")
        require(fetch(state["base"] + cover) == (folder / "cover.webp").read_bytes(), "风格卡片封面版本不符")
        sidebar(page, "design-systems")
        expect(image).to_have_attribute("src", cover)
        link.click()
        frame = page.frame_locator(".packageViewer iframe")
        expect(frame.locator(".hero h1")).to_have_text(home)
        html = (folder / "index.html").read_text("utf8")
        require(page.locator(".packageViewer iframe").get_attribute("srcdoc").endswith(html), "平台未载入同版文件")
        record(slug + " 两类列表封面和实际首页来自同一包")
        page.get_by_label("手机宽度").click()
        expect(frame.locator(".hero h1")).to_be_visible()
        require(page.locator(".packageViewer iframe").evaluate("el=>el.clientWidth") == 390, "手机预览宽度错误")
        page.get_by_label("手机宽度").click()
        page.get_by_label("全屏预览", exact=True).click()
        frame.locator("nav button").nth(3).click()
        if slug == "airbnb":
            frame.locator("#where").select_option("湖畔")
            frame.locator("#who").select_option("6")
            frame.locator(".orb").click()
            frame.locator("#result button").click()
            expect(frame.locator("#status")).to_contain_text("4 人")
        elif slug == "linear.app":
            frame.get_by_text("仅未完成", exact=True).click()
            frame.locator("#tasks input").first.check()
            expect(frame.locator("#progress")).to_have_text("2 / 3 已完成")
            expect(frame.locator("#tasks label:visible")).to_have_count(1)
        else:
            frame.locator("#memory").select_option("120")
            frame.locator("#screen").check()
            expect(frame.locator("#price")).to_have_text("$1969")
        record(slug + " 全屏交互实例完成")
        page.get_by_label("退出全屏", exact=True).click()
        page.locator(".packageMenu summary").click()
        with page.expect_download() as download:
            page.get_by_text("完整资源包 ZIP", exact=True).click()
        with ZipFile(download.value.path()) as z:
            require(sorted(z.namelist()) == sorted(slug + "/" + file for file in core), "导出清单差异")
            for file in core:
                require(z.read(slug + "/" + file) == (folder / file).read_bytes(), "导出版本不一致 " + file)
        record(slug + " 下载包五文件逐字节相符")


def rollout(page, state, record):
    """逐套检索风格、核对文件并操作双语章节与实例。"""
    batches = json.loads((ROOT / "docs/sources/designforge-v3-originals/rollout/batches.json").read_text("utf8"))
    for number, batch in enumerate(batches, 1):
        if state["batch"] and number != state["batch"]:
            continue
        for slug in batch:
            if state["only"] and slug not in state["only"]:
                continue
            print("核对", number, slug, flush=True)
            folder = ROOT / "content/design-systems" / slug
            uid, title = sql(state["db"], "SELECT id,title FROM resources WHERE kind='design_system' AND slug=?", (slug,))[0]
            style = title.split(" · ")[0]
            href = "/design-systems/" + uid
            cover = None
            for section in ("styles", "design-systems"):
                if section == "styles":
                    open_styles(page)
                else:
                    page.get_by_role("button", name="资源视图", exact=True).click()
                page.get_by_label("筛选资源").fill(style)
                link = page.locator(f'.card a[href="{href}"]')
                expect(link).to_have_count(1)
                expect(link).to_contain_text(style)
                image = link.locator("img")
                expect(image).to_be_visible()
                current = image.get_attribute("src")
                if cover:
                    require(current == cover, "两个列表的封面不同")
                else:
                    cover = current
                    require(fetch(state["base"] + cover) == (folder / "cover.webp").read_bytes(), "封面字节不一致")
                image.evaluate("e=>e.decode()")
                require(image.evaluate("e=>e.naturalWidth===1440 && e.naturalHeight===900"), "封面分辨率错误")
            link.click()
            viewer = page.locator(".packageViewer iframe")
            expect(viewer).to_have_attribute("sandbox", "allow-scripts")
            frame = page.frame_locator(".packageViewer iframe")
            expect(frame.locator(".hero h1")).to_have_text(style)
            html = (folder / "index.html").read_text("utf8")
            require(viewer.get_attribute("srcdoc").endswith(html), "平台未载入同版文件")
            tabs = frame.locator("nav button")
            expect(tabs).to_have_text(["首页", "HTML 参数化说明", "HTML 化 MD", "相关实例"])
            expect(frame.locator("#copy")).to_be_enabled()
            record(slug + " 两类列表检索与同版首页", batch=number, slug=slug, stage="home")
            page.get_by_label("手机宽度").click()
            require(viewer.evaluate("el=>el.clientWidth") == 390, "手机预览宽度错误")
            page.get_by_label("手机宽度").click()
            tabs.nth(1).click()
            sections = frame.locator("article section")
            expect(sections).to_have_count(10)
            expect(frame.locator(".color i").first).to_be_visible()
            rules = frame.locator("[data-rule]").all_inner_texts()
            require(len(rules) == 8, "参数描述不全")
            sections.nth(1).locator(".binding button").first.click()
            expect(frame.get_by_role("button", name="英文", exact=True)).to_have_attribute("aria-pressed", "true")
            for i, rule in enumerate(rules):
                expect(frame.locator(f'[data-rule="{i}"]')).to_have_text(rule)
            frame.get_by_role("button", name="中英对照", exact=True).click()
            expect(frame.locator(".parallel").first.locator(".original,.cn")).to_have_count(2)
            frame.locator("#md1 .binding button").first.click()
            expect(sections.nth(1)).to_be_focused()
            tabs.nth(2).click()
            expect(frame.locator(".md .original").first).to_be_attached()
            page.get_by_label("全屏预览", exact=True).click()
            tabs.nth(3).click()
            options = frame.locator("#choices button")
            # 按已登记的实例标题和参数驱动页面，保留旧版迁移包的独立复测分支。
            if frame.locator("#workBench").count():
                item = json.loads(html.split('id="df-source">', 1)[1].split('</script>', 1)[0])
                lab = item["lab"]
                require(item["slug"] == slug, "场景归属不正确")
                expect(frame.locator(".experience h1")).to_have_text(lab["title"])
                expect(options).to_have_text(lab["options"])
                expect(frame.locator("#runLab")).to_have_text(lab["run"])
                expect(frame.locator("#dfDemoStep")).to_be_visible()
                options.nth(1).click()
                expect(options.nth(1)).to_have_attribute("aria-pressed", "true")
                level = frame.locator("#level")
                before = level.input_value()
                level.press("Home")
                answer = frame.locator("#answer")
                expect(answer).to_have_attribute("data-state", "invalid")
                expect(frame.locator("#runLab")).to_be_disabled()
                frame.locator("#recover").click()
                expect(level).to_have_value(before)
                expect(options.nth(1)).to_have_attribute("aria-pressed", "true")
                level.press("ArrowRight")
                require(level.input_value() != before, "参数未响应键盘调节")
                expect(answer).to_have_attribute("data-state", "ready")
                frame.locator("#runLab").click()
                expect(answer).to_have_attribute("data-state", "done")
                expect(frame.locator("#activity .logItem")).to_have_count(1)
                record(slug + " " + lab["title"] + "，实际参数、异常恢复与提交", batch=number, slug=slug,
                       stage="example", control=lab["control"], result=answer.inner_text())
                frame.locator("#undoLab").click()
                expect(frame.locator("#activity .logItem")).to_have_count(0)
                frame.locator("#labReset").click()
                expect(options.first).to_have_attribute("aria-pressed", "true")
                expect(level).to_have_value(before)
                frame.locator("#dfDemoStep").click()
                expect(options.nth(1)).to_have_attribute("aria-pressed", "true")
                frame.locator("#labReset").click()
                tabs.first.click()
                expect(frame.locator(".demo-dock-wrap")).to_have_count(0)
                expect(frame.locator(".hero h1")).to_have_text(style)
            else:
                options.nth(1).click()
                selected = options.nth(1).inner_text()
                frame.locator("#onlySaved").check()
                expect(frame.locator("#result")).to_have_text(selected + " · 0 项")
                frame.locator("#recover").click()
                expect(frame.locator("#result")).to_have_text(selected + " · 3 项")
                frame.locator("#records button").first.click()
                frame.locator("#onlySaved").check()
                expect(frame.locator("#result")).to_have_text(selected + " · 1 项")
                record(slug + " 文档定位、对照、实例空态恢复与收藏筛选", batch=number, slug=slug, stage="example")
                frame.get_by_role("button", name="重置", exact=True).click()
                expect(options.first).to_have_attribute("aria-pressed", "true")
                expect(frame.locator("#onlySaved")).not_to_be_checked()
            page.get_by_label("退出全屏", exact=True).click()
            page.locator(".packageMenu summary").click()
            with page.expect_download() as download:
                page.get_by_text("完整资源包 ZIP", exact=True).click()
            core = ("index.html", "DESIGN.md", "DESIGN.zh.md", "metadata.yaml", "cover.webp")
            with ZipFile(download.value.path()) as z:
                require(sorted(z.namelist()) == sorted(slug + "/" + f for f in core), "五文件清单差异")
                for f in core:
                    require(z.read(slug + "/" + f) == (folder / f).read_bytes(), "导出版本不一致 " + f)
            record(slug + " 下载包逐字节一致", batch=number, slug=slug, stage="package", uid=uid,
                   htmlHash=hashlib.sha256((folder / "index.html").read_bytes()).hexdigest())


def library(page, state, record):
    """对每份新副本补测搜索索引、收藏往返、历史和独立窗口。"""
    from urllib.parse import urlencode

    batches = json.loads((ROOT / "docs/sources/designforge-v3-originals/rollout/batches.json").read_text("utf8"))
    for number, batch in enumerate(batches, 1):
        if state["batch"] and number != state["batch"]:
            continue
        for slug in batch:
            if state["only"] and slug not in state["only"]:
                continue
            print("复测", number, slug, flush=True)
            uid = sql(state["db"], "SELECT id FROM resources WHERE kind='design_system' AND slug=?", (slug,))[0][0]
            endpoint = state["base"] + "/api/v1/resources"
            info = json.loads(fetch(endpoint + "/" + uid))
            attributes = info["attributes"]
            require(attributes.get("schemaVersion") == 3 and info["sources"] and attributes["version"]["asset"],
                    "来源或版本缺失")
            words = [attributes["brand"], *attributes["aliases"], *info["tags"]]
            for word in dict.fromkeys(words):
                query = urlencode({"kind":"design_system", "limit":100, "q":word})
                hits = json.loads(fetch(endpoint + "?" + query))["items"]
                require(any(row["id"] == uid for row in hits), "检索未命中 " + slug + " " + word)
            page.goto(state["base"] + "/design-systems/" + uid)
            button = page.locator(".packageViewer button.save")
            expect(button).to_have_attribute("aria-pressed", "false")
            for wanted in (True, False):
                with page.expect_response(lambda r: r.request.method == "PATCH" and r.url == endpoint + "/" + uid) as req:
                    button.click()
                require(req.value.ok and req.value.json()["favorite"] is wanted, "收藏请求异常")
                state["expectedWrites"].append(("PATCH", endpoint + "/" + uid))
                expect(button).to_have_attribute("aria-pressed", str(wanted).lower())
                require(sql(state["db"], "SELECT favorite FROM resources WHERE id=?", (uid,)) == [(int(wanted),)],
                        "收藏状态与隔离库不符")
            require(page.evaluate("JSON.parse(localStorage.getItem('df.recent'))[0]") == uid, "历史未更新")
            with page.expect_popup() as window:
                page.get_by_label("独立窗口打开").click()
            popup = window.value
            try:
                expect(popup).to_have_url(state["base"] + "/design-systems/" + uid + "?standalone=1")
                frame = popup.frame_locator(".packageViewer.standalone iframe")
                expect(frame.locator(".hero h1")).to_have_text(attributes["styleName"])
            finally:
                popup.close()
            record(slug + " 关键词命中、收藏往返、最近浏览及独立打开", slug=slug, batch=number,
                   keywords=words, stage="library")


JOURNEYS = {"library": library, "rollout": rollout, "catalog": catalog, "favorite": favorite, "detail": detail, "demo": demo, "packages": packages}


def drive(state, proof, chrome, feature):
    with sync_playwright() as engine:
        browser = engine.chromium.launch(executable_path=str(chrome.resolve()),
                    args=["--disable-background-networking", "--disable-breakpad", "--disable-crash-reporter"])
        try:
            for name, fn in JOURNEYS.items():
                if feature not in ("all", name):
                    continue
                # 不向沙箱 iframe 注入访问 navigator.serviceWorker 的拦截脚本。
                ctx = browser.new_context(viewport={"width": 1440, "height": 900})
                ctx.tracing.start(screenshots=True, snapshots=True)
                page = ctx.new_page()
                page.set_default_timeout(6500)
                errors, requests, blocked = [], [], []
                page.on("pageerror", lambda e: errors.append(str(e)[:200]))
                page.on("response", lambda r: requests.append([r.request.method, r.status, r.url.split("?")[0]])
                        if r.url.startswith(state["base"] + "/api/") else None)

                def gate(route):
                    url = route.request.url
                    if url.startswith(state["base"] + "/"):
                        route.continue_()
                    else:
                        blocked.append(url.split(":")[0])
                        route.abort()

                ctx.route("**/*", gate)
                counter = 0

                def record(action, **fields):
                    nonlocal counter
                    counter += 1
                    image = f"{name}-{counter:02}.png"
                    page.screenshot(path=proof / image)
                    with (proof / "events.jsonl").open("a", encoding="utf8") as stream:
                        print(json.dumps(dict(feature=name, action=action, url=page.url, image=image,
                                              **fields), ensure_ascii=False), file=stream)
                try:
                    page.goto(state["base"])
                    expect(page.locator('.metrics a[href="/all"] b')).to_have_text(str(sum(state["ready"]["counts"].values())))
                    record("工作台显示实际资源总数", browser=browser.version)
                    state["expectedWrites"] = []
                    fn(page, state, record)
                    require(not errors, "前端脚本错误 " + str(errors[:3]))
                    require(requests and all(code < 400 for _, code, _ in requests), "缺少 API 响应或请求失败")
                    writes = [(method, url) for method, _, url in requests if method not in ("GET", "HEAD")]
                    permitted = [("PATCH", state["base"] + "/api/v1/resources/" + state["ready"]["target"])] * 2
                    require(writes == (permitted if name == "favorite" else state["expectedWrites"]), "检测到意外写入或缺失收藏请求")
                    print("通过", name, flush=True)
                except Exception:
                    record("失败时的页面状态")
                    raise
                finally:
                    write(proof / f"{name}-network.json", dict(requests=requests, blocked=blocked, errors=errors))
                    ctx.tracing.stop(path=proof / f"{name}-trace.zip")
                    ctx.close()
        finally:
            browser.close()

def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("feature", choices=["doctor", "all", *JOURNEYS])
    parser.add_argument("--chrome", type=Path)
    parser.add_argument("--batch", type=int, choices=range(1,8))
    parser.add_argument("--only", nargs="+")
    args = parser.parse_args()
    if (args.batch or args.only) and args.feature not in ("rollout", "library"):
        parser.error("指定批次仅适用于 rollout 或 library")
    if args.only:
        batches = json.loads((ROOT / "docs/sources/designforge-v3-originals/rollout/batches.json").read_text("utf8"))
        allowed = batches[args.batch-1] if args.batch else sum(batches, [])
        if not set(args.only) <= set(allowed):
            parser.error("请选择该批次内的系统")
    if args.feature != "doctor":
        chrome = args.chrome or next(Path("X:/ToolOrbit/.runtime/cft/chrome").glob("*/chrome-win64/chrome.exe"), None)
        if not chrome or not chrome.is_file() or chrome.resolve().drive.upper() == "C:":
            parser.error("请指定非系统盘 Chromium 可执行文件")
    proof = PROOFS / uuid4().hex[:12]
    proof.mkdir(parents=True)
    print(proof, flush=True)
    servers = {}
    result = dict(feature=args.feature, passed=False, cleanup=False)
    work = None
    with (proof / "launch.log").open("w", encoding="utf8") as log:
        try:
            with tempfile.TemporaryDirectory(dir=PROOFS, prefix="scratch-") as work:
                os.environ.update(TMP=work, TEMP=work, TMPDIR=work)
                tempfile.tempdir = work
                try:
                    state = launch(Path(work), proof, servers, log)
                    if args.feature != "doctor":
                        state.update(batch=args.batch, only=args.only)
                        drive(state, proof, chrome, args.feature)
                    result["passed"] = True
                finally:
                    for proc, _ in reversed(list(servers.values())):
                        stop(proc)
        except Exception:
            (proof / "error.txt").write_text(traceback.format_exc(), encoding="utf8")
            raise
        finally:
            result["processes"] = {k: dict(pid=p.pid, port=n, stopped=p.poll() is not None)
                                   for k, (p, n) in servers.items()}
            result["cleanup"] = ((work is None or not Path(work).exists()) and
                                 all(p.poll() is not None for p, _ in servers.values()))
            write(proof / "result.json", result)
    require(result["cleanup"] and (proof / "doctor.json").is_file(), "清理或证据检查失败")
    if args.feature != "doctor":
        events = [json.loads(line) for line in (proof / "events.jsonl").read_text("utf8").splitlines()]
        names = set(JOURNEYS) if args.feature == "all" else {args.feature}
        require({e["feature"] for e in events} == names, "操作记录缺少功能")
        files = [e["image"] for e in events] + [n + ext for n in names for ext in ("-network.json", "-trace.zip")]
        require(all((proof / f).stat().st_size for f in files), "缺少截图、网络记录或轨迹")
    print("通过，已回收隔离实例并复核证据")


if __name__ == "__main__":
    run()
