# SQLite 资源模型与 API v2

迁移版本 `0001`。数据库位于 app/backend/data/designforge.db，默认不提交 Git。`DESIGNFORGE_ROOT` 指向包含 content 和 docs 的项目根，`DESIGNFORGE_DATA_DIR` 选择数据库目录，`DATABASE_URL` 优先。使用 PyYAML 安全加载 YAML，Pydantic 2 校验清单，SQLAlchemy 2 读写。扫描读取本地可信目录，不接收网络路径或上传内容。

## 数据如何组织

| 表 | 唯一性与职责 |
|---|---|
| resources | kind + slug 唯一，UUIDv5 由二者生成。标题、摘要、分类、检索文本、缺口、风格及流程摘要、可用性、状态、收藏、备注、指纹、版本和更新时间 |
| resource_files | 根目录相对路径唯一，路径生成文件 UUID。记录所属资源、角色、语言、字节数和 SHA-256 |
| resource_tags | 资源与标签联合主键。精确标签与全文关键词分开 |
| resource_sources | 资源与来源联合主键。组织、许可、采集与核验时间可缺，未知明确表现为缺口 |
| resource_links | 起点、终点和关系联合主键。正向与反向查询，关系由文件声明 |
| resource_changes | 本地管理操作、索引版本、内容指纹和缺失事件。备注正文不重复写入历史 |
| index_jobs | 任务 UUID、开始和完成时间、状态、日志、统计。SQLite 部分唯一索引限制同一时刻只有一个 running 任务 |

文件正文仍在磁盘。版本是索引快照序号，历史记录不能还原原文；原文版本通过 Git 保留。修改 slug 会改变身份，重命名前须另行迁移。分类、单人收藏与本地备注当前存于主表；研究任务、独立分类树、多用户授权与系统设置未建表。外键启用，等待写锁上限 5 秒。

## 目录输入

- content/design-systems 以实际目录为准，specification/DESIGN.md 是英文主稿，localized 保存翻译与旧版预览，previews 与 assets 可选。缺稿保留其他文件。docs/sources/research/getdesign-home/index.json 提供来源页和批次起始时间，不能当作最后核验时间。
- 可选 style.yaml 同时生成 design_style 条目及描述关系。通过 brand、styleName、aliases、tags、summary、overview 检索。workflow.yaml 暴露工作步骤摘要，完整文件可按 ID 获取。导入不自动批准发布。
- content/catalog/page-patterns.json 保留单页入口。workbench-instances.json 将四项工作台登记为 instance，复用原始路径与历史资源 ID。其余 visual-styles、page-patterns、component-patterns、interactions、motion、instances 递归读取 asset.yaml。目录名是对应类型下唯一 slug。示例见[功能案例](../../content/interactions/search-recovery/asset.yaml)与[独立实例](../../content/instances/interaction-workshop/asset.yaml)。
- 清单必填 title、category、files。每个文件使用当前目录内相对 path 和 role，可指定 language。可选 summary、tags、初始 status、source 和 relations。关系使用 `类型:slug`。来源 origin 可用不含账户、查询串和片段的 HTTP(S) URL 或项目内 docs/、content/ 相对路径。owner、license、collected_at、verified_at 未知时保留空值。
- 具体类型是 design_system、design_style、page_pattern、component、interaction、motion、instance。新目录只需放入符合约定的文件并重扫。严禁在资源目录内放入密钥、未脱敏脚本、私人笔记或可访问外部的文件链接。

## 接口清单

以下路径前缀为 `/api/v1`，本地 OpenAPI 见 `/docs`。

| 方法与路径 | 用法 |
|---|---|
| GET /resources | q 按空格取交集，统一大小写及全半角；kind、category、tag、status、favorite 精确筛选。available 默认 true。page 从 1 开始，limit 默认 24、最大 100。sort 可选 title 或 updated，ID 作稳定次序 |
| GET /resources/{id} | 文件、标签、缺口、来源、属性、备注、关联方向与目标 |
| PATCH /resources/{id} | 仅 favorite、notes、status。未提供的字段保留。清空备注传空串。只允许进入 draft、review、archived、rejected 中的合法下一状态 |
| GET /resources/{id}/changes | 最近 100 次本地变更 |
| GET /files/{file_id} | 读取已登记且校验值一致的文件，活动内容以纯文本和 sandbox 策略返回。download=true 获取附件，二进制图片默认附件 |
| GET /catalog/counts | 按类型统计当前文件仍可用的资源，包含本地已归档项 |
| POST /catalog/reindex | 无路径参数，返回 202 和任务 ID。运行中再提交返回 409 |
| GET /jobs/{id} | 读取 running、completed 或 failed 及本次统计和日志 |

示例：`GET /api/v1/resources?kind=design_style&q=暗色%20SaaS`。返回项的 id 查详情，再沿 related 找设计系统，选择 role 为 specification 的文件读取。写入示例为 `{"favorite":true,"notes":"复核圆角"}`。未授权浏览器来源写入返回 403，未知 ID 返回 404，已缺失条目文件返回 410，文件变化或状态冲突返回 409，字段不合法返回 422。

## 同步与运维边界

扫描在写事务之前完成。清单异常、未知目标、越界、重复路径或已发布内容变动会导致整批失败。变更后 review 回到 draft，收藏、备注和归档保留。文件消失的资源标记 available=false，重新出现时复用 ID。扫描不物理删除源文件。未产生文件快照的空目录会跳过。原始输入与上次内容完全相同时不增加版本。

本批按单机、单服务进程运行。服务启动将遗留 running 标记为失败，随后可重试。服务运行时用 API 重扫，离线初始化时用命令行，避免并行启动。数据库迁移前先停止服务并用 SQLite 备份；重建目录只能找回文件派生内容，无法恢复本地收藏和备注。不得把本地 API 直接暴露到公网。
