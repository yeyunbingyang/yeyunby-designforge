# 目录结构与文件归属规范

## PRD v3.0 设计系统

`content/design-systems/{slug}/` 中的 85 套资产从根目录读取 `metadata.yaml`、`index.html`、`DESIGN.md`、`DESIGN.zh.md` 和 `cover.webp`。英文是规范主稿，对照视图由 HTML 提供。元数据负责风格、来源、同步摘要、工作进度及验收状态。改动规范后须同步 HTML 内嵌数据、核对翻译并重新确认封面和摘要。

保留[三套原件](../sources/designforge-v3-originals/sha256.json)及[七批归档与迁移前全库摘要](../sources/designforge-v3-originals/rollout/originals.json)。过渡期保留原路径下的历史文件供旧入口使用。平台沿用现有资源 ID 和 SQLite 表，重建索引时优先读取新版元数据。风格和系统共享同一首页封面。通过 `GET /api/v1/resources/{id}/package` 下载当前版本五文件，缺件或索引与磁盘不符时拒绝打包。

迁移工具 `tools/migrate_v3.py` 根据 [批次](../sources/designforge-v3-originals/rollout/batches.json)、`tools/templates/v3-system.html`、场景表及 `tools/designforge_poster.py` 生成核对用副本。仅接受工作区 .runtime 下的新暂存目录，禁止覆盖正式资产。首次运行前需设置非系统盘临时目录。示例命令为 `python -B tools/migrate_v3.py 2 --only figma --out .runtime/v3-recheck --chrome $chrome`。归档反映本轮迁移前的版本，日常修订应从当前五文件开始。

以下树形图包含规划中的业务模块，交付情况见[第三阶段验收](phase3-verification.md)。

## 1. 根目录

    yeyunby-designforge/
    ├── app/
    │   ├── frontend/
    │   └── backend/
    ├── content/
    │   ├── catalog/
    │   ├── design-systems/
    │   ├── visual-styles/
    │   ├── page-patterns/
    │   ├── component-patterns/
    │   ├── interactions/
    │   ├── instances/
    │   └── motion/
    ├── docs/
    │   ├── README.md
    │   ├── architecture/
    │   ├── design/
    │   ├── product/
    │   ├── prototypes/
    │   └── sources/
    ├── localized/
    ├── script/
    ├── tools/
    ├── .agents/skills/
    ├── design-yeyunby-designforge.bat
    ├── AGENTS.md
    └── manifest.json

app 包含统一平台的 frontend 和 backend，不创建 showcase、studio、api 等并列业务应用。

## 2. 前端

    app/frontend/
    ├── public/
    ├── src/
    │   ├── app/                 # 路由、Providers、布局和应用配置
    │   ├── pages/               # 路由级页面组合
    │   ├── features/            # 业务功能模块
    │   │   ├── dashboard/
    │   │   ├── style-explorer/
    │   │   ├── design-systems/
    │   │   ├── page-library/
    │   │   ├── component-library/
    │   │   ├── interaction-library/
    │   │   ├── motion-library/
    │   │   ├── source-center/
    │   │   ├── research-center/
    │   │   ├── ai-workspace/
    │   │   └── settings/
    │   ├── components/          # 跨业务复用 UI、导航、预览和反馈组件
    │   ├── services/            # API Client
    │   ├── stores/
    │   ├── hooks/
    │   ├── types/
    │   ├── utils/
    │   ├── styles/
    │   └── assets/
    ├── tests/
    └── package.json

pages 只负责路由组合；features 承载业务界面和状态；components 放跨业务复用组件；services 放 API 请求。

## 3. 后端

    app/backend/
    ├── app/
    │   ├── main.py
    │   ├── core/
    │   ├── api/v1/
    │   ├── modules/
    │   │   ├── resources/           # 统一索引、交互与实例关系
    │   │   ├── dashboard/
    │   │   ├── styles/
    │   │   ├── design_systems/
    │   │   ├── pages/
    │   │   ├── components/
    │   │   ├── motions/
    │   │   ├── sources/
    │   │   ├── research/
    │   │   ├── ai/
    │   │   └── settings/
    │   ├── database/
    │   │   ├── models/
    │   │   ├── repositories/
    │   │   └── migrations/
    │   ├── services/
    │   ├── integrations/
    │   └── schemas/
    ├── data/                    # SQLite 运行时文件，不提交 Git
    ├── storage/                 # 上传、截图、导出等运行时文件
    ├── tests/
    └── pyproject.toml

每个业务模块按复杂度增加 router、schemas、models、repository 和 service，不为形式强行创建空文件。

## 4. 内容资源

    content/
    ├── catalog/
    ├── design-systems/<slug>/
    │   ├── specification/
    │   ├── localized/
    │   ├── previews/
    │   ├── assets/
    │   ├── style.yaml             # 可选风格归纳
    │   └── workflow.yaml          # 可选生产进度
    ├── visual-styles/<slug>/
    ├── page-patterns/<category>/<slug>/
    ├── component-patterns/<category>/<slug>/
    ├── interactions/<slug>/
    ├── instances/<slug>/
    └── motion/<category>/<slug>/

新独立资产使用 [asset.yaml 清单](resource-model-v2.md)，示例见[搜索恢复](../../content/interactions/search-recovery/asset.yaml)。旧模板继续从 catalog/workbench-instances.json 登记为演示实例。未知来源字段留空，待核验后再补。

## 5. 来源目录

    docs/sources/
    ├── websites/<source-slug>/
    ├── github/<owner-repo>/
    └── research/<research-project>/

保存来源信息、原始材料、采集快照、许可证和研究证据。正式资源通过稳定 source_id 关联来源。

## 6. Skills 与工具

- Agent Skills 以 .agents/skills/<skill-name>/SKILL.md 为规范入口。
- Skill 模板、示例和静态资源放在其自身 assets/ 或 references/。
- tools/ 放通用采集、迁移、转换、校验和维护脚本。
- 本地化与样张维护脚本位于 .agents/skills/designforge-authoring/scripts/。script/ 存放 ToolOrbit 兼容入口。

## 7. 文件归属

| 内容 | 归属 |
| --- | --- |
| React 页面与组件 | app/frontend |
| FastAPI 路由与业务逻辑 | app/backend |
| SQLite 数据库 | app/backend/data，运行时生成 |
| 上传与生成文件 | app/backend/storage，运行时生成 |
| 正式设计资产 | content |
| 外部原始资料与研究证据 | docs/sources |
| Agent Skill | .agents/skills |
| 通用脚本 | tools |
| PRD、架构和开发文档 | docs |
| 测试 | 对应工程 tests 或根 tests |

## 8. 迁移约束

先复制并校验，再切换读取路径，最后才考虑删除旧路径。英文原件不得被译文覆盖。迁移记录 old_path、new_path 和 blob SHA 或内容哈希。验收文件数量、哈希、HTML 相对链接、脚本引用和 ToolOrbit Manifest。docs/prototypes/ 下的旧版原型和插件入口在替代功能验收前继续保留。

## 设计资产生产与验收

项目内 .agents/skills/designforge-workflow 负责任务路由和续做，designforge-authoring 负责制作，designforge-validation 负责验收。tools/designforge_progress.py 只在显式初始化时创建单项 workflow.yaml，存放在 content/design-systems/<slug>/。同级 style.yaml 保存风格归纳。tools/designforge_check.py、tools/designforge_browser.py 和 tools/test_designforge.py 负责只读检查、实验原型回归与临时样本测试。见[验收合同](../design/asset-validation.md)。不引入新服务或修改数据库。

项目 .agents/skills/designforge-style-analysis 管理风格归纳方法，tools/designforge_style.py 查验和检索。interactive-demo 提供教学页源文件，复用 designforge-real-template/assets/courseware-engine.js 作为唯一引擎源码，保留旧挂载名。tools/designforge_demo.py 内联打包，tools/test_designforge_phase2.py 用临时副本回归。docs/prototypes/interaction-workshop.html 是交付快照。


### 风格教学版

`tools/refine_v3.py` 从 `docs/sources/designforge-v3-originals/edition2` 的已归档五文件和摄影来源构建七批副本。场景保存在 `tools/templates/v3-signatures.*`，实例保存在 `tools/templates/v3-experiences.*`。每套只嵌入对应场景，摄影随 HTML 离线交付。暂存目录位于项目 `.runtime`，按哈希核对后写入 `content/design-systems/<slug>`。逐套验收与离线图鉴见 `docs/validation/v3-edition2`。


### Pages 发布目录

`app/frontend/src/services/pages.ts` 通过构建模式接入静态目录和站点范围的浏览器收藏。默认构建继续访问原 API。导出脚本 `tools/export_pages.py` 在构建期复用目录读取器，按 `tools/pages-public.json` 筛选，生成 `catalog.json`、带摘要的只读文件和五文件压缩包。预览 HTML 在站点按 txt 存放，在宿主内通过原有沙箱加载。发布任务只上传 `.runtime/pages/site`，不连接本地数据库。站点使用相对资源 URL 与哈希路由，支持仓库子路径。
