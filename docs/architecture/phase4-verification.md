# 第四阶段验收记录

2026-12-14 · [需求](../product/PRD.md) · [运行步骤](../../README.md) · [平台架构](platform-v2.md)

## 可以体验的路径

从[工作台](http://127.0.0.1:5173/)打开风格探索，搜索“暖纸 陶橙”进入 Claude，或搜索“暗色 SaaS”进入 Linear。选择参数化说明，在配色区复制色值，点“核对原文”查看对应章节。切换中英对照，点击原文中的可链接词元返回参数页。Airbnb 的相关实例可进入搜索无结果恢复案例，继续进入演示工坊。

## 资产与索引

- 85 条设计系统、85 条风格、4 个页面模板、1 个交互案例和 1 个演示，共 176 条。此次在 content/design-systems 下新增 82 份 style.yaml 和 82 份 workflow.yaml。AI 归纳是基于本地样张与规范的草稿，风格阶段标为 review，未发布。
- 三份原稿 style.yaml 的 SHA-256 与写入前一致。三份独立预览与原型只有默认品牌索引不同。统一界面读取项目原件和本地化样张，保留独立原型。
- Airbnb `832c9184bf4ad4f746f5c9b88bab10eb9442289f588e2ba72558e44d515da08f`
- Linear `0746c30ed0389ab08132054e50a50a44c10d19d0ed061fb4eae46056c075bc34`
- Dell 1996 `7aa6fdfe2e016da2603847b565a4b82c0b7602ff8c436e8275875fac683c4934`

## 实测

| 项目 | 结果 |
|---|---|
| `python -B tools/designforge_style.py` | 85 份风格，0 无效。中文组合词、英文大小写和空结果检索符合预期。85 份进度文件输入指纹检查通过 |
| 后端虚拟环境运行 `python -B tools/verify_inventory.py` | 176 条记录和 689 份文件与当前库一致，核对 506 条旧 Git 映射、179 个 HTML 的静态资源、外键和完整性 |
| app/backend 下运行 pytest 和 Ruff | 13 项测试通过，含缩略图、文件变更、权限和回滚。Starlette 有一条测试客户端弃用提示 |
| app/frontend 下运行 npm run typecheck 与 npm run build | 通过 |
| 服务运行时从根目录执行 `python -B tools/check_platform.py --chrome <非系统盘的浏览器可执行文件>` | 退出 0。85 套逐项打开四入口和隔离预览，84 套有复制按钮可用、色块和对照阅读，71 套有结构化字体样张。检查入口可达和渲染，未逐项校对译文含义 |
| 额外浏览器走查 | 三份原稿和 Kraken 的剪贴板内容按统一换行后与项目原文一致。390px 宽度检查工作台、两类列表、Linear 参数和文档无页面横向溢出。副本库验证收藏、刷新、搜索、关联案例、演示全屏、历史记录、列表、翻页、空结果恢复、动效暂停播放、参数与原文双向跳转 |

## 内容限制

`python -B tools/designforge_check.py --all` 退出 1。9 套失败、76 套待复核、0 套全量静态通过。Discord 缺英文原件，依据本地样张归纳。ElevenLabs、Raycast、Supabase 的英文前置字段解析异常。Notion、Sentry、SpaceX、Vercel 的译稿字段异常或不一致。Together AI 有样张色值差异。[原始审计](../design/asset-audit.md)保留具体记录。本轮未覆盖原始英文、译稿或旧 HTML。

中英对照按章节顺序配对，数量不符时仅配对同名章节，存在初译和英文保留段。缺结构化参数的系统可查看英文正文和独立样张。教学动效、网格、阴影及立方体用于解释参数，不可作为品牌规范值。外部字体、图片与依赖网络的交互可能受预览沙箱限制。未进行全量逐像素审查、正式发布或 ToolOrbit 入口切换。
