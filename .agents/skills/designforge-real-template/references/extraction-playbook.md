# 真实项目 1:1 抽取手册

## 1. 按前端技术栈选择抽取策略

### A. 原生 HTML + CSS + JS（FastAPI / Flask 静态页）
- 若后端包含模板渲染或运行时壳层（如 Jinja2 变量、`runtime_shell.py` 字符串注入），先执行同等编译得到最终 HTML 骨架。
- 按页面实际 `<link>` 与 `<script>` 声明顺序，读取全部本地 CSS 与 JS 文件内容，脱敏后内联到单文件 HTML。
- 剥离原 HTML 中指向 `/static/*`、`favicon` 或外部字体的 `<link>` / `<script>` 标签。
- **Mock 顺序铁律**：Mock `window.fetch` / `EventSource` 脚本必须排在所有真实业务 JS **之前**执行，确保页面初始化请求全部命中本地 Mock。

### B. React / Vue + Vite SPA
- 优先使用 `npm run build` 产出的 `dist/index.html` 与 `dist/assets/*.css`、`dist/assets/*.js` 进行内联打包（或使用 `vite-plugin-singlefile` 等价内联）。
- 将 `<script type="module">` 中的打包入口内联前，在 `<head>` 顶部通过经典 `<script>` 率先挂载 `window.fetch` 拦截器与全局配置，确保 ES Module 顶层请求也能被拦截。
- 若应用使用 `BrowserRouter`（依赖 `location.pathname`），离线双击 `file://` 打开时需在启动前将路由模式回退为 `HashRouter` 或补齐 `history.pushState` 兼容垫片，防止 `SecurityError`。

### C. 服务端流式接口（SSE / WebSocket / 轮询任务）
- 对日志流或任务进度接口，在离线模板中提供轻量 `EventSource` / 轮询 Mock，按步骤推送带时间戳的结构化日志与百分比进度，使任务面板呈现真实动态感。

## 2. 内联样式结构与 DesignForge 风格迁移插槽

每个真实项目模板的 `<head>` 末尾必须保持以下双 `<style>` 结构：

```html
<style id="real-project-base-styles">
  /* 源项目全部真实 CSS 层（已按运行顺序合并并脱敏） */
</style>
<style id="designforge-style-transfer-slot">
  /* === DESIGNFORGE STYLE TRANSFER SLOT === */
  /* 在此处覆盖 :root / [data-theme] 变量或注入目标 DesignForge 设计系统样式 */
</style>
```

风格迁移时：
- **不改业务 DOM 结构与交互 JS**，仅向 `#designforge-style-transfer-slot` 注入目标设计系统的色彩词元、字体栈、圆角、边框、表面层级与组件微调样式。
- 若源项目支持深/浅双主题（如 `[data-theme="light"]`），风格迁移样式应同步声明对应主题选择器，避免切换主题后样式错乱。

## 3. 离线视觉占位与图文防重叠规范

- **零外部图片**：禁止引用任何 `http://` / `https://` 图片地址或本地磁盘绝对路径；全部封面、海报、头像、缩略图网格均通过 `data:image/svg+xml` 编码函数按条目 ID 确定性生成。
- **放行 `data:` 协议**：若源项目前端 JS 会将图片地址包装为 `/api/proxy/image?url=...`，抽取时需补充判断：当 `url.startsWith('data:')` 时直接使用原值，避免离线预览触发无效代理请求。
- **避让文字叠加区**：真实业务卡片往往在底部或四角叠加编号、标题、角标（如 `.card-code`、`badge`）。SVG 占位图内部**不要**在底部或四角绘制大字号文字，将装饰几何图形集中在中部与上半区，防止与 DOM 文字重叠重影。
- **紧凑标签防换行**：对徽章、状态胶囊（如 `置顶`、`已完成`）显式声明 `white-space: nowrap; flex-shrink: 0;`，防止窄列表下文字竖排折行。

## 4. 交互演示剧本编写规范

遵循[交互演示技能](../../interactive-demo/SKILL.md)，使用[共享引擎](../assets/courseware-engine.js) 为每个页面配置 2–3 套有业务价值的剧本：
- **单步时长**：默认 `stepIntervalMs: 3100`，鼠标滑行 680ms + 点击涟漪 520ms + 停留观察 ~1900ms，节奏从容不眩晕。
- **步骤解说气泡**：控制在 10–22 个汉字，直接说明当前操作意图（例如 `筛选「已完成」条目`、`点击「扫描预览」识别待处理文件`）。
- **流程型页面**：对于需要点击扫描/分析才出数据的页面，在步骤的 `act(el)` 回调中先展示短暂的「正在扫描…」加载过渡态，再触发真实按钮点击，完整还原「发起扫描 → 进度推进 → 列表出结果 → 勾选处理」的视觉闭环。
- **首屏预热**：通过 `onInit()` 在页面首次打开后自动点选首项卡片/列表或触发首轮预览，保证用户刚打开页面时每个区域都处于饱满状态。
