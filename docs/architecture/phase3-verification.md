# 第三阶段验收记录

2026-12-14 · [需求范围](../product/PRD.md) · [统一平台](platform-v2.md) · [数据模型和接口](resource-model-v2.md)

## 本轮实际交付

本地 SQLite 索引已建立。94 项可用记录由 85 套设计系统、3 份风格归纳、4 个页面模板、1 个交互案例和 1 个独立实例组成。风格与品牌按关系查询，不能把两者相加当作品牌数。三份风格仍是草稿。旧目录只列了 84 套，按磁盘扫描补入 Discord 的已有资料，英文原件仍缺失。

新交互案例[搜索无结果恢复](../../content/interactions/search-recovery/case.md)连接[演示工坊](../../content/instances/interaction-workshop/index.html)。旧演示文件和模板入口继续可用。三套设计系统新增风格和工作进度文件。原始设计文档、译稿和来源归档留在原处。

## 已执行验证

| 检查 | 结果 |
|---|---|
| 迁移 | 当前库 upgrade head 和 alembic check 通过，临时库完成升级、回退至 base、再升级 |
| 重复索引 | 首轮创建 94 项，第二轮 94 项未变。SQLite 完整性、外键、资源指纹和 525 份文件 SHA-256 一致 |
| 旧文件 | 本地基线覆盖 1,229 份文件，1,228 份字节未变，仅 content/README.md 更新。旧目录 506 条路径与 Git 索引 blob 对应。179 个 HTML 的静态相对资源、脚本导入和兼容入口检查通过 |
| 后端 | Ruff 通过，pytest 12 项通过。包含缺稿、收藏、备注、状态、重复任务、缺失与恢复、非法来源、文件变更拒读和已发布变更回滚。Starlette 测试客户端有一条 httpx 弃用提示 |
| 前端和联调 | npm run typecheck 与 npm run build 通过。临时端口检查后端健康、Vite 代理统计、搜索“暗色 SaaS”、打开 Linear 关联记录并逐字节比对英文原件 |
| 旧入口 | 环境检查通过。按 Manifest 调用启动批处理，健康返回 204，首页与 local-preview.html 返回 200，响应与原文件一致。已停止测试服务 |

## 如何复查

按[启动步骤](../../README.md)在 app/backend 安装依赖、升级并建立索引。停服后重复运行 `python -m app.modules.resources.service`，无文件变化时检查 unchanged。随后运行 `python -m alembic check` 和 `python -m pytest -q`。从仓库根目录用后端虚拟环境运行 `python -B tools/verify_inventory.py`，该命令比对当前文件、Git 索引与本地库。迁移前的本机基线只用于本次差异统计。前端在 app/frontend 执行类型检查和构建。

若索引失败，先查任务日志，核对清单路径、目标关系及已发布记录，再发起重扫。文件校验冲突时先确认原件版本。维护个人数据前备份 SQLite，不能依赖重新索引恢复备注。

## 未覆盖范围

[原有资产质量问题](../design/asset-audit.md)仍需逐项复核，许可与核验日期未知的条目不可据此发布。其余 82 套尚未归纳风格。当前验证覆盖接口和旧版 HTTP 入口，未验证 ToolOrbit 宿主界面全操作。统一 React 资源管理页面、隔离交互查看器、可视化双向编辑与发布审批待开发。
