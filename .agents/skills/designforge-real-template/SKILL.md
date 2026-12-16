---
name: designforge-real-template
description: 从已有真实 WebUI 源码或授权构建产物提取离线脱敏 HTML 项目模板，保留页面、业务状态与风格迁移插槽，处理 Mock 和热更新预览。需要剧本时组合 interactive-demo，单独的动效、术语或演示请求不触发项目抽取。
---

# 真实项目脱敏模板与交互演示

本 Skill 用于将真实业务 WebUI（多页工作台、后台系统、媒体/文档管理端等）完整抽取为可归档到 DesignForge `content/page-patterns/real-projects/` 的**单文件离线 HTML 模板**，同时作为后续 **DesignForge 风格迁移**与**交互流程演示**的标准底座。

> 核心原则：**真实源码 1:1 编译内联，严禁手写简化版骨架冒充真实项目。**

## 先明确可验证范围

先确认授权范围和输入类型。仅有截图、录屏或页面描述时，交给[风格分析](../designforge-style-analysis/SKILL.md)或[独立交互演示](../interactive-demo/SKILL.md)，不宣称复原了原始项目。已有脱敏 HTML 只需加演示时复用它，不重新抽取。只读检查不启动构建、热更新或目录登记。

为每个页面记录“原始路由 → 离线入口 → 数据替身 → 空、加载、成功、失败与恢复 → 自动剧本 → 验收证据”。先验证人工操作，再接入剧本。公开资料中只保留脱敏映射，不放真实内部路径和替换表。没有明确收录要求时交付项目内独立草稿。保留原项目和旧模板。

## 完整模板的六项要求

1. **1:1 真实前端还原**：直接提取源项目真实 DOM 结构、全部 CSS 层（保持原有加载顺序）与真实前端 JS 模块，保留所有真实页面、侧边栏、表单控件、表格、抽屉、弹窗与主题切换。
2. **脱敏与离线自包含**：
   - 0 敏感词、0 真实内部站点/账号/人名、0 局域网 UNC 路径与本机私有路径、0 外部 CDN 链接。
   - 所有封面/缩略图/媒体占位使用离线内联 `data:image/svg+xml` 或本地 Canvas 生成，确保断网双击即可完整运行且无文字重叠。
3. **全页真实感虚拟数据（Mock `fetch` / SSE）**：
   - 原始服务、表单提交、WebSocket、上传、下载和持久化均需核查。未映射接口明确返回模拟错误，不回退到真实服务。
   - 在真实前端脚本加载前注入 `window.fetch`（及必要的 `EventSource`）拦截器，覆盖项目全部 `/api/*` 接口。
   - 每个页面首屏与交互态都有逼真的领域化演示数据，杜绝空白表格或空态死页；所有异步扫描/校验/队列接口均有可控状态流转。
4. **悬浮多剧本交互演示引擎**：
   - 复用 [assets/courseware-engine.js](assets/courseware-engine.js)，在右下角提供不侵占原界面布局的悬浮状态胶囊与向上展开的多剧本抽屉。
   - 每页配置 2–3 套核心功能剧本，支持 **本页连播 / 单剧本循环 / 跨页巡演** 三种模式，配备平滑移动的虚拟鼠标指针、步骤解说气泡与点击涟漪。
   - 自动检测真实用户操作（`e.isTrusted`）：人工点击或按键立即让位暂停，静置 7 秒后自动恢复。
5. **DesignForge 风格迁移标准插槽**：
   - 在基础样式 `<style id="real-project-base-styles">` 之后紧跟 `<style id="designforge-style-transfer-slot">`，使后续应用任意 DesignForge 设计系统时只需向该插槽注入变量覆盖或主题样式，不破坏原业务 DOM 与 JS。
6. **热更新本地预览与自动化验收**：
   - 需要热更新时使用 [scripts/live_preview_server.py](scripts/live_preview_server.py) 拉起无侵入热更新预览服务（仅绑定回环地址、只服务脱敏副本目录），并用 [scripts/sanitize_audit.py](scripts/sanitize_audit.py) 进行静态审计。还需在隔离的离线浏览器中复核网络、操作和敏感信息。

## 标准工作流

### 阶段 1：前端资产盘点与映射设计
先梳理源项目技术栈（原生 HTML/CSS/JS、React/Vite 打包产物、Flask/Jinja 等），按 [references/extraction-playbook.md](references/extraction-playbook.md) 确定抽取策略：
- 列出全部页面/子标签清单、CSS 加载顺序、JS 模块顺序和所有 `/api/*` 契约。
- 设计一套**领域化、中性且专业**的脱敏替换词表（品牌名、项目编号、创作者/实体名、示例路径），将抽取脚本保存在临时工作区（**禁止**把引用私有源码路径的构建脚本提交到公开仓库）。

### 阶段 2：编译内联与样式插槽注入
- 编译源 HTML（若源后端有运行时壳层替换逻辑，先执行等价替换），剥离外部 `/static/` 或 CDN 标签。
- 按运行顺序合并全部真实 CSS 到 `<style id="real-project-base-styles">`，紧跟 `<style id="designforge-style-transfer-slot">`。
- 先注入 Mock 拦截器，再按真实依赖顺序加载前端脚本。只预留 `<!-- DESIGNFORGE_DEMO_ENGINE -->` 插槽，暂不挂载引擎。

### 阶段 3：全页 Mock 数据与占位视觉补齐
- 核对真实 JS 读取的每个响应字段名（如 `data.items`、`data.groups`、相对路径与 `data:` 协议放行），避免字段名偏差导致渲染空白。
- 为卡片/列表/详情页生成高对比、构图干净的内联 SVG 海报或缩略图网格，避开真实 UI 叠加在卡片四角或底部的文字徽章区域。

- 运行 `python -B .agents/skills/designforge-real-template/scripts/sanitize_audit.py --skip-hooks <中间稿>`。完成中间稿的脱敏核对后，在离线浏览器用鼠标和键盘逐页操作，记录缺失数据和未覆盖状态。先修复人工路径，再进入阶段 4。

### 阶段 4：接入交互演示技能
完整模板默认按[交互演示技能](../interactive-demo/SKILL.md)配置，用户明确只要静态提取时跳过并标注未覆盖。新模板用 `window.DesignForgeDemo.mount({ ... })`，兼容旧 `DesignForgeCourseware`。同页仅挂载一次。保留 [assets/courseware-engine.js](assets/courseware-engine.js) 作为唯一引擎源码。
- 传入 `getActivePageKey()`、`pageLabels`、`pageNavOrder`、`scenarios`（每页 2–3 套，涵盖扫描、筛选、批量勾选、预览、切换主题等真实高频流程）以及可选的 `onInit()` 首屏自动预热钩子。
- 需要先扫描才有数据的流程页面（如下载归类、重命名预览、查重、缩略图生成），在剧本步骤中模拟「清空并展示扫描中过渡态 → 触发真实扫描按钮 → 勾选结果行」的闭环效果。

### 阶段 5：热更新预览、脱敏审计与实测验收
1. 对成品执行完整静态审计。另查动态请求、私有词表与内嵌资源。词表不可随产物提交：
   ```powershell
   python -B .agents/skills/designforge-real-template/scripts/sanitize_audit.py <成品路径> --blocklist-file <本地词表>
   ```
2. 仅在要求热更新时启动预览服务，检查后停止：
   ```powershell
   python .agents/skills/designforge-real-template/scripts/live_preview_server.py --root content/page-patterns/real-projects --port 28799
   ```
3. 按 [references/sanitization-and-qa.md](references/sanitization-and-qa.md) 逐页在浏览器完成 0 报错、样式完整、自动演示流畅与人工接管验收。经授权收录后再登记到 `content/catalog/page-patterns.json` 与目录页 `content/page-patterns/real-projects/index.html`。

## 资源索引

- 技术栈抽取手册与插槽规范：[references/extraction-playbook.md](references/extraction-playbook.md)
- 脱敏规则与逐页验收清单：[references/sanitization-and-qa.md](references/sanitization-and-qa.md)
- 可复用悬浮多剧本交互演示引擎：[assets/courseware-engine.js](assets/courseware-engine.js)
- 无侵入热更新预览服务：[scripts/live_preview_server.py](scripts/live_preview_server.py)
- 自动化脱敏与离线审计脚本：[scripts/sanitize_audit.py](scripts/sanitize_audit.py)
