# Yeyunby DesignForge

面向人和 AI 的 UI 设计研究、设计知识管理、资源展示与设计辅助平台。

**🌐 在线预览：[https://yeyunbingyang.github.io/yeyunby-designforge/](https://yeyunbingyang.github.io/yeyunby-designforge/)**

## PRD v3.0 五文件预览

85 套系统均可直接用浏览器打开各自目录下的 `index.html` 体验四入口，无需启动后端。可从 [三套基准](docs/validation/v3-pilot/README.md) 或 [其余 82 套的逐套记录](docs/validation/v3-rollout/README.md) 进入。平台收藏和下载依赖统一服务。已有开发环境升级时先备份 SQLite，按下方本地开发流程加载新版前后端并重新索引。所有副本均处于复核中，旧入口保留。详见[文件归属](docs/architecture/DIRECTORY-STRUCTURE.md)。

## 为什么构建 DesignForge

我构建 DesignForge，是想梳理一个产品从整体平台到具体页面是怎么设计的，再把查到的规范、案例和组件整理成一套可持续积累的设计资料库，供我和 AI 在做新项目时查阅、比较和复用。

- **平台设计**负责梳理产品的 UI 风格、统一设计规范、整体布局和导航方式。
- **页面设计**按页面类型、页面布局和交互模式整理案例，方便按具体场景查找。
- **设计资料库**收录设计规范、页面方案、组件和动效。设计规范配有 HTML 样张，便于对照规范和实际效果。

我的原始构想和功能拆分记录在 [DesignForge 系统分析](DesignForge系统分析.md)。

## 技术架构

| 层级 | 技术 |
| --- | --- |
| 前端 | React + TypeScript + Vite |
| 后端 | Python + FastAPI |
| 数据库 | SQLite |
| ORM / Migration | SQLAlchemy 2.x / Alembic |
| API | REST / JSON，统一前缀 /api/v1 |
| 资源 | Markdown、JSON、HTML、CSS、图片和源码 |

这是一个单仓库统一平台。app 包含 app/frontend 与 app/backend；Style Explorer、Design Systems、Page Library、Component Library、Interaction Library、Motion Library、Source Center、Research Center、AI Workspace 和 Settings 均属于同一个平台内部的业务模块。

## 目录

- app/frontend：统一 React 网站。
- app/backend：统一 FastAPI 服务和 SQLite 数据访问。
- content：已整理或明确标出审核状态的设计资源。
- docs/sources：外部来源、原始归档和研究证据。
- tools：采集、迁移、转换和校验工具。
- .agents/skills：Agent Skills。
- docs：产品、架构、数据模型和迁移文档。

WebUI 标签页图标使用 `app/frontend/public/favicon.svg`，构建后通过 `/favicon.svg` 提供，独立浏览器和 ToolOrbit 内嵌页面共用此入口。

## 本地开发

### 前端

需要 Node.js 20+。

    cd app/frontend
    npm install
    npm run dev

默认地址：http://127.0.0.1:5173

### 后端

需要 Python 3.11+。

    cd app/backend
    python -m venv .venv
    # Windows PowerShell: .venv\Scripts\Activate.ps1
    # macOS / Linux: source .venv/bin/activate
    pip install -e ".[dev]"
    python -m alembic upgrade head
    python -m app.modules.resources.service
    uvicorn app.main:app --reload --host 127.0.0.1 --port 28717

首次启动先迁移再索引，升级前备份 SQLite。服务运行时用 `POST /api/v1/catalog/reindex` 重扫，停服后才能使用上述命令行导入。只运行一个服务进程。通过 `GET /api/v1/catalog/counts` 查看统计。

健康检查：http://127.0.0.1:28717/health
API 文档：http://127.0.0.1:28717/docs

## 原型与需求文档

- [现行产品需求（PRD）](docs/product/PRD.md) 记录产品目标、功能范围和验收要求。
- [历史需求（PRD）](docs/product/PRD-legacy.md) 记录旧版设计系统总览、样张和归档的需求。
- [设计系统总览原型](docs/prototypes/preview.html) 展示品牌目录、设计规范和样张预览。ToolOrbit 当前打开此页面。
- [品牌交互样张原型](docs/prototypes/local-preview.html) 展示品牌的设计词元、组件状态和交互示例。

## 其他项目文档

- [界面规范](docs/design/DESIGN.md)
- [组件规范](docs/design/COMPONENTS.md)
- [来源归档](docs/sources/README.md)
- [系统总体架构](docs/architecture/platform-v2.md)
- [目录结构](docs/architecture/DIRECTORY-STRUCTURE.md)
- [SQLite 数据模型](docs/architecture/resource-model-v2.md)
- [第三阶段验收](docs/architecture/phase3-verification.md)
- [迁移计划](docs/architecture/MIGRATION-PLAN.md)
- [Agent 研发约定](AGENTS.md)

## 分支策略

dev 是日常开发与集成分支；main 保留稳定版本。功能改动基于 dev 开发并回归验证后合入 dev。

## 许可与来源

项目保留各资源原始来源、作者和许可证信息。外部素材和代码必须遵守原始许可证，不因归档而自动成为本项目原创内容。

## 设计资产工作流

在本项目中直接提出“根据这个 HTML 同步规范”“继续完善某套设计系统”或“只检查资源完整性”。项目 Agent 按 [生产与续做流程](docs/design/asset-workflow.md)选择方向。命令行可用 `python -B tools/designforge_check.py airbnb` 检查单项，或用 `--all` 代替目录名。依赖 PyYAML 与 Beautiful Soup，浏览器回归另需 Playwright 和非 C 盘 Chromium。见[验收合同](docs/design/asset-validation.md)。

### 风格检索和交互演示

`python -B tools/designforge_style.py "复古 90s"` 检索本地风格。直接打开[交互演示工坊](docs/prototypes/interaction-workshop.html)可离线操作。`python -B tools/designforge_demo.py docs/prototypes/my-demo.html` 打包一份新示例；指定 `--source` 可使用携带引擎插槽的自编页面。详见[交互演示技能](.agents/skills/interactive-demo/SKILL.md)和[回归步骤](docs/design/asset-validation.md)。

## 体验第四阶段统一平台

按上文分别启动后端和前端。已安装过旧前端依赖时在 app/frontend 执行 `npm ci` 更新依赖。已有库可在停服时按上文导入，或启动后点击侧栏底部的重新扫描按钮。

- [工作台](http://127.0.0.1:5173/) · [风格探索](http://127.0.0.1:5173/styles) · [设计系统](http://127.0.0.1:5173/design-systems)
- [第四阶段验收和已知问题](docs/architecture/phase4-verification.md)

旧 ToolOrbit 入口保持原样。


### 离线浏览风格与动效

在项目中直接打开[风格与动效图鉴](docs/validation/v3-edition2/gallery.html)，或打开 `content/design-systems/<slug>/index.html`。无需启动后端。使用键盘或鼠标选择实例，参数页可调动效，复制被浏览器拦截时可手动选取。完整的平台收藏和下载功能使用原平台服务。

维护时以非系统盘 Chromium 路径设置 `$chrome`，运行 `python -B tools/refine_v3.py 1 --out .runtime/review-new --chrome $chrome` 生成第一批副本。参数 1 至 7 对应迁移批次。输出目录内不得存在同名资产。按[验收报告](docs/validation/v3-edition2/README.md)复测。


## GitHub Pages 在线展示

[在线工作台](https://yeyunbingyang.github.io/yeyunby-designforge/) · [设计系统](https://yeyunbingyang.github.io/yeyunby-designforge/#/design-systems) · [自动发布记录](https://github.com/yeyunbingyang/yeyunby-designforge/actions/workflows/pages.yml)

保留原有启动方式即可在本地管理资源。线上网站不使用 API，收藏与最近浏览只存当前浏览器。网页刷新按钮仅加载已发布的目录。推送 main 后由 `.github/workflows/pages.yml` 构建并检查，再由 GitHub Pages 发布。仓库的 Pages 来源应保持 GitHub Actions。可在 Actions 中手动重跑 main 的发布工作流。

新增公开展示项目时，核对使用许可和脱敏结果，将资源键加入 `tools/pages-public.json`。同名风格随系统发布。已登记的五文件包保留元数据和来源，修改后推送即可更新。不要在五文件内写入私密信息。删除已收录目录时同步移除清单项。

本地复测先安装项目现有依赖，使用带 Playwright 的 Python 和非系统盘的 Chromium。将下列命令中的环境变量 `DESIGNFORGE_CHROME` 设为可执行文件路径。构建位置为可重新生成的专用目录。

```powershell
Push-Location app/frontend
npm ci
npm run lint
npm run build:pages -- --outDir ../../.runtime/pages/site --emptyOutDir
Pop-Location
app/backend/.venv/Scripts/python.exe -B tools/export_pages.py .runtime/pages/site
python -B tools/check_pages.py .runtime/pages/site --chrome $env:DESIGNFORGE_CHROME
```

检查脚本会临时启动只读文件服务并在结束时关闭。发布后可追加 `--url` 和站点根网址（末尾保留斜杠），复测公开页面。
