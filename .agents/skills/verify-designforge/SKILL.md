---
name: verify-designforge
description: 启动隔离的 DesignForge React、Vite、FastAPI 和 SQLite 实例，用 Playwright 验证真实工作台搜索、收藏持久化、四入口详情和演示工坊。用于验证平台改动、复现用户路径、收集截图与操作证据。单套 v3 文件交付使用 designforge-verification。
---

# DesignForge 平台实测

先看[功能地图](features/README.md)。主操作面是统一 React 网站。API 与 SQLite 提供结果证据。独立资产交付交给 [designforge-verification](../designforge-verification/SKILL.md)，旧静态入口和单独的实验原型另按 [designforge-validation](../designforge-validation/SKILL.md) 走查。

## Launch

从仓库根目录用 PowerShell 执行。需要本机已有 Node、前端 node_modules、后端 `app/backend/.venv/Scripts/python.exe`，以及能导入 psutil 和 playwright 的 Python 3.11+。项目依赖见[本地开发](../../../README.md)。无需账号或线上密钥。每条命令都从空库启动并自行清理。

```powershell
$env:TEMP = $env:TMP = (Resolve-Path .runtime).Path
$env:PYTHONUTF8 = '1'
$verify = '.agents/skills/verify-designforge/scripts/verify.py'
python -B $verify all
```

[脚本](scripts/verify.py) 运行项目的 tsc --noEmit 和 Vite build，将构建写入独立临时目录。绑定 DESIGNFORGE_ROOT 到当前仓库，在隔离目录设置 DATABASE_URL 与 DESIGNFORGE_DATA_DIR。依次运行后端虚拟环境的 `python -m alembic upgrade head` 与 `python -m app.modules.resources.service`，从现有 content 导入真实数据。只在索引任务 completed 后启动 Uvicorn 与 Vite preview。两端各占一个动态回环端口，DESIGNFORGE_API_URL 和 CORS_ORIGINS 指向本轮实例。开发服务可并行运行，切勿拿现有 5173、28717 或真实用户数据库进行写入测试。

## Doctor

遇到异常先运行 `python -B $verify doctor`。它创建一次隔离环境，执行与正式驱动前相同的只读诊断并自动退出。诊断本身不会播种或修改数据。首次启动打印本次证据目录。先读 launch.log，再看 doctor.json。缺少该文件表示就绪检查尚未通过。

要求监听 PID 归属本轮服务树、页面与本次构建入口字节一致、后端与前端代理健康、迁移和导入完成、统计与隔离库相同、可读取 Airbnb 英文稿且摘要相符。驱动时再等工作台总数与索引相同。任一前置不满足，记录原因，禁止用另一个运行中的实例替代。

## Drive

按功能地图选择验证路径。`packages` 检查三套基准。`rollout` 与 `library` 按[迁移清单](../../../docs/sources/designforge-v3-originals/rollout/batches.json)逐套核对其余系统。跨功能修改可运行 `all`，会包含全量 82 套的两类操作。为控制轨迹文件大小，也可逐项运行 `catalog`、`favorite`、`detail`、`demo`、`packages`，再依次执行下方各批。单套复测用 `--only figma`，不传批次也可定位。

```powershell
foreach ($batch in 1..7) {
    python -B $verify rollout --batch $batch
    python -B $verify library --batch $batch
}
```

脚本使用独立 Chromium 上下文和真实 UI 操作。默认查找 X 盘 ToolOrbit 的 Chrome for Testing，显式传入已有浏览器可用下列命令。

```powershell
$chrome = Get-ChildItem 'X:/ToolOrbit/.runtime/cft/chrome/*/chrome-win64/chrome.exe' | Select-Object -First 1
python -B $verify demo --chrome $chrome.FullName
```

仅访问本次前端，外部请求由 Playwright 阻止。保留 iframe 沙箱。禁止伪造应用响应、直接改 localStorage、设置 React 状态或以 SQL 写入代替用户操作。脚本只跑仓库内已知样本。新增不可信页面先做静态审查。

## Evidence

证据位于 `.runtime/verify-designforge/<本次运行编号>/`。用 events.jsonl 对照动作、URL、PNG 与结果。各功能的 trace.zip 记录步骤、页面快照和浏览器请求，network.json 记录 API 方法、状态、地址、被拦截协议和脚本异常。favorite 核对 PATCH 响应、SQLite 状态及编辑记录。library 逐套在隔离库中收藏后取消并核对响应和数据库。其余路径若出现写请求即失败。不要将轨迹或本地路径自动上传。

成功需命令退出 0、result.json 中 passed 和 cleanup 均为真、清理后证据仍可读。失败看 error.txt、最后截图与对应轨迹。逐项列出实测、未覆盖及异常。此处只证明地图所列路径，不推断全部品牌、真实外部服务、移动设备或发布验收通过。

## Cleanup

脚本在成功和异常时均回收自己的浏览器与服务子进程，移除本次 scratch 临时构建、SQLite、缓存和浏览器资料。检查 result.json 中的 PID、端口与 stopped，并核对 doctor.json 指向的临时目录已消失。若进程被外部强制中止，先用 launch.log 核实 PID、启动时间、工作目录和命令行归属，禁止按进程名或仅凭端口终止。保留证据目录。

## Helpers

唯一入口为 [verify.py](scripts/verify.py)。`python -B $verify --help` 查看子命令。功能地图变化时一起更新对应函数与验收断言，并重新从空库实测。


## 设计系统统一入口

修改导航或浏览列表时，执行 catalog 和 favorite，验证旧路径、视图切换、筛选保留、搜索去重和跨视图收藏。packages、rollout 均从同一设计系统入口切换两种视图。


## 在线展示的附加验收

改动 Pages 时按项目 README 构建静态站，运行 `tools/check_pages.py`，核对仓库子路径、沙箱、同路径版本刷新、浏览器收藏和下载。上线后加 `--url` 实测。静态站不得调用本地 API。原有 catalog、favorite、packages 继续在隔离后端回归。
