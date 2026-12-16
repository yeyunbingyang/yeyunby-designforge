# 统一平台架构 v2.0

[产品边界](../product/PRD.md) · [目录](DIRECTORY-STRUCTURE.md) · [数据与接口](resource-model-v2.md) · [本批验证](phase3-verification.md)

## 一条读写路径

浏览者从工作台进入风格、页面、组件、交互或动效。React 的 pages 只组合路由，features 管理查询与业务状态，components 承担公共查看器，services 统一调用 /api/v1。FastAPI 路由校验输入，服务执行规则，Repository 管理 SQLAlchemy 会话和查询。前端不得直接扫描仓库。API 在本地使用；跨用户部署前需另做身份认证和写权限控制。

平台内风格探索与设计系统同属风格设计。交互模式与动效分开，实例按关系复用。来源、任务、工作流、文件访问、检索和收藏由各模块共享。来源中心、研究中心与 AI 工作区复用同一资产 ID。不为业务另起应用或数据库。

## 事实来源和变更

| 数据 | 谁维护 | 重扫行为 |
|---|---|---|
| 证据、英文规范、译稿、样张、模板 | Git 文件，原件与衍生版本分开 | 读取文件和摘要，不写回文件 |
| 风格词、分类、关联、可选进度 | style.yaml、asset.yaml、workflow.yaml 与旧目录映射 | 更新文件派生字段，记录缺口 |
| 本地收藏、备注、审核状态 | SQLite | 保留本地决定；归档可恢复，不做物理删除 |
| 运行信息 | SQLite 任务和变更记录 | 每次导入保留结果和失败原因，不存网页全文 |

导入先在库外收集路径与校验值，随后短事务合并。有异常整批回滚。文件未找到与业务归档分开；资源重新出现沿用同一 ID。读取只按已登记的文件 ID，验证根目录、类型与哈希。禁用对档案 HTML 的同源脚本执行，交互能力由后续隔离查看器承载。数据库迁移和目录扫描分开，启动健康检查不隐式导入。

## 兼容和后续

旧 ToolOrbit 继续走 manifest → script/start-webui.bat → 既有预览服务，保留 localized、docs/prototypes、script 和 docs/sources。Vite 代理独立验证。切换入口前先对比旧链接、下载、搜索、响应式和脚本能力。v1 架构与数据规划留作历史依据。前端业务页面、远程服务、完整版本审批与备份工具不属于本批。

## 第四阶段实现更新

统一前端使用 BrowserRouter。app/App.tsx 管理应用外壳、路由和共享目录状态，features/Browse.tsx 负责工作台与列表，features/Detail.tsx 与 Parameters.tsx 负责详情及参数交互。services/api.ts 统一通过 /api/v1 访问目录、收藏、文件和重扫任务。首次按每页 100 条加载目录，搜索调用服务端多词检索。详情按需加载，使用 yaml 解析原文前置字段，react-markdown 与 remark-gfm 呈现正文，禁用原始 HTML。阅读器不执行文档脚本。独立 HTML 通过不带同源权限的 iframe 和限制内容类型的 CSP 预览，外部加载及跨窗口操作受限。可视化控件只影响当前视图。

列表摘要新增可空 cover_id。GET /api/v1/files/{id}?thumbnail=true 在路径、哈希、扩展名与 WebP 文件头检查后以内联图片返回。download=true 优先，原有附件与纯文本读取行为保留。详见[第四阶段验收](phase4-verification.md)。
