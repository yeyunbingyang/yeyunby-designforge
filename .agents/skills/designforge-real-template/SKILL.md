---
name: designforge-real-template
description: 将任意真实 WebUI 项目抽取为 1:1 高还原、100% 脱敏、离线可运行的单文件 HTML 真实项目模板，内置全页虚拟数据 Mock、悬浮多剧本课件级自动演示引擎、DesignForge 风格迁移插槽与热更新预览。当用户提到真实项目模板、去敏感 HTML 抽取、离线单文件模板、模拟鼠标/课件自动演示、多剧本功能轮播、风格迁移前置模板或热更新预览页面时务必使用本 Skill。
---

# 真实项目 1:1 脱敏 HTML 模板与课件演示规范

本 Skill 用于将真实业务 WebUI（多页工作台、后台系统、媒体/文档管理端等）完整抽取为可归档到 DesignForge `content/page-patterns/real-projects/` 的**单文件离线 HTML 模板**，同时作为后续 **DesignForge 风格迁移**与**交互流程演示**的标准底座。

> 核心原则：**真实源码 1:1 编译内联，严禁手写简化版骨架冒充真实项目。**

## 交付物六项硬指标

1. **1:1 真实前端还原**：直接提取源项目真实 DOM 结构、全部 CSS 层（保持原有加载顺序）与真实前端 JS 模块，保留所有真实页面、侧边栏、表单控件、表格、抽屉、弹窗与主题切换。
2. **100% 脱敏与离线自包含**：
   - 0 敏感词、0 真实内部站点/账号/人名、0 局域网 UNC 路径与本机私有路径、0 外部 CDN 链接。
   - 所有封面/缩略图/媒体占位使用离线内联 `data:image/svg+xml` 或本地 Canvas 生成，确保断网双击即可完整运行且无文字重叠。
3. **全页真实感虚拟数据（Mock `fetch` / SSE）**：
   - 在真实前端脚本加载前注入 `window.fetch`（及必要的 `EventSource`）拦截器，覆盖项目全部 `/api/*` 接口。
   - 每个页面首屏与交互态都有逼真的领域化演示数据，杜绝空白表格或空态死页；所有异步扫描/校验/队列接口均有可控状态流转。
4. **悬浮多剧本课件自动演示引擎（方案 1 标准）**：
   - 复用 [assets/courseware-engine.js](assets/courseware-engine.js)，在右下角提供不侵占原界面布局的悬浮状态胶囊与向上展开的多剧本抽屉。
   - 每页配置 2–3 套核心功能剧本，支持 **本页连播 / 单剧本循环 / 跨页巡演** 三种模式，配备平滑移动的虚拟鼠标指针、步骤解说气泡与点击涟漪。
   - 自动检测真实用户操作（`e.isTrusted`）：人工点击或按键立即让位暂停，静置 7 秒后自动恢复。
5. **DesignForge 风格迁移标准插槽**：
   - 在基础样式 `<style id="real-project-base-styles">` 之后紧跟 `<style id="designforge-style-transfer-slot">`，使后续应用任意 DesignForge 设计系统时只需向该插槽注入变量覆盖或主题样式，不破坏原业务 DOM 与 JS。
6. **热更新本地预览与自动化验收**：
   - 使用 [scripts/live_preview_server.py](scripts/live_preview_server.py) 拉起无侵入热更新预览服务（文件保存后 700ms 内浏览器自动刷新），并用 [scripts/sanitize_audit.py](scripts/sanitize_audit.py) 通过零泄露与离线自包含审计。

## 标准工作流

### 阶段 1：前端资产盘点与映射设计
先梳理源项目技术栈（原生 HTML/CSS/JS、React/Vite 打包产物、Flask/Jinja 等），按 [references/extraction-playbook.md](references/extraction-playbook.md) 确定抽取策略：
- 列出全部页面/子标签清单、CSS 加载顺序、JS 模块顺序和所有 `/api/*` 契约。
- 设计一套**领域化、中性且专业**的脱敏替换词表（品牌名、项目编号、创作者/实体名、示例路径），将抽取脚本保存在临时工作区（**禁止**把引用私有源码路径的构建脚本提交到公开仓库）。

### 阶段 2：编译内联与样式插槽注入
- 编译源 HTML（若源后端有运行时壳层替换逻辑，先执行等价替换），剥离外部 `/static/` 或 CDN 标签。
- 按运行顺序合并全部真实 CSS 到 `<style id="real-project-base-styles">`，紧跟 `<style id="designforge-style-transfer-slot">`。
- 按运行顺序合并「Mock 拦截器 + 真实前端 JS + 课件演示引擎挂载代码」到 `</body>` 前。

### 阶段 3：全页 Mock 数据与占位视觉补齐
- 核对真实 JS 读取的每个响应字段名（如 `data.items`、`data.groups`、相对路径与 `data:` 协议放行），避免字段名偏差导致渲染空白。
- 为卡片/列表/详情页生成高对比、构图干净的内联 SVG 海报或缩略图网格，避开真实 UI 叠加在卡片四角或底部的文字徽章区域。

### 阶段 4：接入悬浮多剧本课件引擎
引入 [assets/courseware-engine.js](assets/courseware-engine.js) 并调用 `window.DesignForgeCourseware.mount({ ... })`：
- 传入 `getActivePageKey()`、`pageLabels`、`pageNavOrder`、`scenarios`（每页 2–3 套，涵盖扫描、筛选、批量勾选、预览、切换主题等真实高频流程）以及可选的 `onInit()` 首屏自动预热钩子。
- 需要先扫描才有数据的流程页面（如下载归类、重命名预览、查重、缩略图生成），在剧本步骤中模拟「清空并展示扫描中过渡态 → 触发真实扫描按钮 → 勾选结果行」的闭环效果。

### 阶段 5：热更新预览、脱敏审计与实测验收
1. 启动热更新预览服务：
   ```powershell
   python .agents/skills/designforge-real-template/scripts/live_preview_server.py --root content/page-patterns/real-projects --port 28799
   ```
2. 运行零泄露与离线自包含审计：
   ```powershell
   python .agents/skills/designforge-real-template/scripts/sanitize_audit.py content/page-patterns/real-projects/<template>.html --blocklist-file <local-blocklist.txt>
   ```
3. 按 [references/sanitization-and-qa.md](references/sanitization-and-qa.md) 逐页在浏览器完成 0 报错、样式完整、自动演示流畅与人工接管验收，并登记到 `content/catalog/page-patterns.json` 与目录页 `content/page-patterns/real-projects/index.html`。

## 资源索引

- 技术栈抽取手册与插槽规范：[references/extraction-playbook.md](references/extraction-playbook.md)
- 脱敏规则与逐页验收清单：[references/sanitization-and-qa.md](references/sanitization-and-qa.md)
- 可复用悬浮多剧本课件引擎：[assets/courseware-engine.js](assets/courseware-engine.js)
- 无侵入热更新预览服务：[scripts/live_preview_server.py](scripts/live_preview_server.py)
- 自动化脱敏与离线审计脚本：[scripts/sanitize_audit.py](scripts/sanitize_audit.py)
