# Warp · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　深棕底板用低对比细线隔开命令块。每次输入与对应结果紧邻显示。

Warp 是一个“代理开发环境”——一个封装了 AI 代理的终端应用——其营销页面也呼应了产品的风格：页面全程仅有一条深色条带，比纯黑色更温暖（`{colors.canvas}` `#2b2622` 带有品牌基于 oklch 定义的暖色调中的一丝棕褐），正文几乎全部使用 Inter 字体。页面看起来更像开发者阅读模式下的编辑器，而非传统营销界面。

装饰极为克制。首屏区域以两张终端截图开启（分别展示产品两大模式——代理 + 终端）。下方是一条合作伙伴标志条（Anthropic / OpenAI / Google / Stanford），置于略温暖的背景面板上。一张包含肖像照片的用户评价卡片。一份媒体报道列表。页面最后以 Mac / Linux / Windows 的下载按钮收尾。没有渐变，没有氛围背景，也没有任何插画系统。

字体是第二重要的设计语言。首屏主视觉采用 64 px Inter 字重 400，字距 `-1.6px` —— 保持克制，刻意沉静。品牌在代码块中使用 DM Mono 作为等宽字体，编辑性内容偶尔会使用 Instrument Serif 斜体。正文采用 16 px Inter，行高 1.5，阅读性极佳。

**关键特性：**
- 一种单一的“主色”——实际上是一种偏白的 `{colors.primary}` (`#f7f5f0`) —— 同时作为画布上的文字颜色和主操作按钮的填充色。品牌无任何色彩类强调色。
- 温暖的深色画布 (`{colors.canvas}` `#2b2622`) 是唯一的页面底色。品牌的核心调性是暖棕色，而非纯黑色。
- 按钮圆角极为紧致 —— 3 / 4 px（1 / 2 倍于品牌 `{rounded.md}` 4 px 的基础值）—— 品牌从未使用宽大的胶囊形按钮作为 CTA。仅图标容器使用 `{rounded.full}`。
- Inter 无衬线 + DM Mono 等宽是标准搭配。Instrument Serif 作为第三种编辑性字体，偶尔用于斜体。
- 终端模拟图是品牌唯一的持续性装饰系统——无渐变，无氛围层。
- 一种微妙的暖色调贯穿所有中性色；即使正文和分隔线也带有暖意，而非中性灰。

## 配色

> **中文导读**　先看主色 `#f7f5f0`，再对照以下色值在背景、文字和操作中的分工。`primary`（#f7f5f0）、`on-primary`（#2b2622）、`ink`（#f7f5f0）、`body`（#c9c0ad）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#f7f5f0` | `主要操作` |
| `on-primary` | `#2b2622` | `对应背景上的前景色` |
| `ink` | `#f7f5f0` | `文字与图形` |
| `body` | `#c9c0ad` | `正文` |
| `body-strong` | `#dad2c1` | `正文` |
| `mute` | `#aea69c` | `专用色，参照下文` |
| `canvas` | `#2b2622` | `画布` |
| `canvas-soft` | `#383330` | `画布` |
| `hairline` | `#3f3a36` | `细边线` |

### 品牌与强调色
- **Off White Primary** (`{colors.primary}` — `#f7f5f0`): 品牌的“主色”是一种温暖的米白。用于按钮主色填充、画布上的默认文字颜色以及标志文字颜色。品牌没有色彩上的强调色——米白本身就是品牌区别的基调。

### 界面底色
- **Canvas** (`{colors.canvas}` — `#2b2622`): 温暖的深色页面背景。源自 `oklch(22.0% 0.004 84.6)`。比纯黑色略偏棕色，比中性灰色略暖——这种温暖感就是品牌的身份。
- **Canvas Soft** (`{colors.canvas-soft}` — `#383330`): 一种更浅的温暖深色填充，用于卡片、mockup 镜面效果以及合作伙伴Logo瓷砖。
- **Hairline** (`{colors.hairline}` — `#3f3a36`): 在深色背景上使用 1 px 的实线分隔线。

### 文字
- **Ink** (`{colors.ink}` — `#f7f5f0`): 画布上的默认文字——与主色相同的米白，刻意统一。
- **Body Strong** (`{colors.body-strong}` — `#dad2c1`): 中等强调的正文文字。
- **Body** (`{colors.body}` — `#c9c0ad`): 次级正文文字——标题、辅助说明、媒体报道行。
- **Mute** (`{colors.mute}` — `#aea69c`): 最低优先级的文字——时间戳、细小印刷、页脚次级行。源自 `oklch(71.5% 0.008 84.6)`。

### 语义色
品牌在营销页面中未单独定义错误/警告/成功色系。校验提示来自统一的米白色系统；产品内的语义颜色存在于终端应用本身中。

## 字体排版

> **中文导读**　标题样张使用 `Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif`，字号 `64px`，字重 `400`，行高 `70.4px`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif` | `64px` | `400` | `70.4px` | `-1.6px` |
| `display-lg` | `Inter, system-ui, -apple-system, sans-serif` | `48px` | `400` | `52.8px` | `-1.2px` |
| `display-md` | `Inter, system-ui, -apple-system, sans-serif` | `32px` | `500` | `40px` | `-0.8px` |
| `display-sm` | `Inter, system-ui, -apple-system, sans-serif` | `24px` | `500` | `32px` | `-0.4px` |
| `display-serif` | `Instrument Serif, Georgia, "Times New Roman", serif` | `48px` | `400` | `52px` | `-0.5px` |
| `body-lg` | `Inter, system-ui, -apple-system, sans-serif` | `18px` | `400` | `28px` | `未指定` |
| `body-md` | `Inter, system-ui, -apple-system, sans-serif` | `16px` | `400` | `24px` | `未指定` |
| `body-md-strong` | `Inter, system-ui, -apple-system, sans-serif` | `16px` | `500` | `24px` | `未指定` |
| `body-sm` | `Inter, system-ui, -apple-system, sans-serif` | `14px` | `400` | `20px` | `未指定` |
| `body-sm-strong` | `Inter, system-ui, -apple-system, sans-serif` | `14px` | `500` | `20px` | `未指定` |
| `caption` | `Inter, system-ui, -apple-system, sans-serif` | `12px` | `400` | `16px` | `未指定` |
| `code` | `DM Mono, ui-monospace, SFMono-Regular, Menlo, monospace` | `13px` | `400` | `18px` | `未指定` |
| `code-md` | `DM Mono, ui-monospace, SFMono-Regular, Menlo, monospace` | `14px` | `400` | `20px` | `未指定` |
| `button-md` | `Inter, system-ui, -apple-system, sans-serif` | `14px` | `500` | `20px` | `未指定` |

### 字体族
系统由三个字体层级构成：
1. **Inter** 用于所有显示、正文、按钮、链接和标签角色。字重 400 / 500 为常用组合。与品牌“Inter Fallback”自定义字体作为度量兼容的系统备用字体一同使用。
2. **DM Mono** 用于终端模拟、命令片段和代码块。仅使用字重 400。以 `--font-dm-mono` 的形式加载。
3. **Instrument Serif** 用于偶尔的编辑体强调时刻——在营销界面中极为罕见，但被记录为第三个字体用于强调标语式短语。**Abel** 也作为第四个备用字体加载，用于标题强调。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 64px | 400 | 70.4px | -1.6px | 首屏主标题（“Warp 是一个自主开发环境”）。 |
| `{typography.display-lg}` | 48px | 400 | 52.8px | -1.2px | 小节标题。 |
| `{typography.display-md}` | 32px | 500 | 40px | -0.8px | 子小节展示内容。 |
| `{typography.display-sm}` | 24px | 500 | 32px | -0.4px | 卡片标题及首段强调。 |
| `{typography.display-serif}` | 48px | 400 | 52px | -0.5px | Instrument Serif 的斜体编辑性强调时刻。 |
| `{typography.body-lg}` | 18px | 400 | 28px | 0 | 引导段落。|
| `{typography.body-md}` | 16px | 400 | 24px | 0 | 默认正文。|
| `{typography.body-md-strong}` | 16px | 500 | 24px | 0 | 加粗行内正文。|
| `{typography.body-sm}` | 14px | 400 | 20px | 0 | 次要正文。|
| `{typography.body-sm-strong}` | 14px | 500 | 20px | 0 | 导航链接/按钮标签。|
| `{typography.caption}` | 12px | 400 | 16px | 0 | 标题、细小印刷。|
| `{typography.code}` | 13px | 400 | 18px | 0 | 终端模拟体正文。|
| `{typography.code-md}` | 14px | 400 | 20px | 0 | 行内命令片段。|
| `{typography.button-md}` | 14px | 500 | 20px | 0 | 按钮标签。|

### 排版原则
- **首屏主视觉采用 400 字重** — 品牌呈现出沉稳自信，而非广告牌式张扬。
- **负字距是品牌语调的一部分。** `-1.6 px` 在 64 px 首屏，通过显示层级逐步缩小。
- **Inter 用于叙事，DM Mono 用于技术内容。** 角色分工严格分离。

### 关于字体替代方案
三种字型均为开放或可自由加载：
- **Inter** — 直接从 Google Fonts 或 Vercel 托管的 CDN 加载。
- **DM Mono** — 在 Google Fonts 上开源。
- **Instrument Serif** — 在 Google Fonts 上开源。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（2px）、`xs`（4px）、`sm`（8px）、`md`（10px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `2px` |
| `xs` | `4px` |
| `sm` | `8px` |
| `md` | `10px` |
| `lg` | `16px` |
| `xl` | `24px` |
| `2xl` | `32px` |
| `3xl` | `48px` |
| `4xl` | `64px` |
| `5xl` | `96px` |

### 间距系统
- **基础单位**：4 px（按钮内边距偶尔使用 10 px 和 6 px 的值）。
- **设计变量**：`{spacing.xxs}` 2 px · `{spacing.xs}` 4 px · `{spacing.sm}` 8 px · `{spacing.md}` 10 px · `{spacing.lg}` 16 px · `{spacing.xl}` 24 px · `{spacing.2xl}` 32 px · `{spacing.3xl}` 48 px · `{spacing.4xl}` 64 px · `{spacing.5xl}` 96 px。
- **首屏间距**：首屏/内容区块在桌面端使用 `{spacing.5xl}` 96 px。
- **卡片内部间距**：卡片间距为 `{spacing.xl}` 24 px。

### 网格与容器
- 市场内容宽度约为 1200 px。
- 首屏：桌面端为 2 列（分为两个终端截图），移动端堆叠。
- 合作伙伴Logo：5 及以上屏幕宽度时采用 flex 行布局。
- 下载卡片：桌面端为 3 列（Mac / Linux / Windows），移动端为 1 列。

### 响应式策略

#### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 768px | 首屏堆叠；1 列网格；导航汉堡菜单。 |
| 平板 | 768–1023px | 2 列网格。 |
| 桌面端 | ≥ 1024px | 首屏完全分割；3 列下载卡片。 |

#### 触摸目标
按钮高度约为 ~36 px（8 px 垂直内边距 + 20 px 行高）。移动端通过额外内边距扩大触控区域以满足 WCAG 44 × 44 px 最低要求。

#### 压缩策略
- 导航：桌面端为完整链接行 + “登录”/“下载”右侧集群。移动端为汉堡菜单。
- 终端模拟图分割：移动端垂直堆叠。
- 新闻/职位行：全宽单列；在所有宽度下保持可读性。

#### 图片行为
- **终端模拟图**：渲染为深色卡片，内部包含真实终端界面（暖色画布 + 色彩语法高亮）。宽高比 ~3:2。
- **合作伙伴Logo**：深色卡片上的单色 SVG 图标。
- **testimonial portraits**：1:1 方形裁剪置于 `{rounded.md}` 卡片铬色内。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| Level 0 — Flat | 无阴影，无边框。| 首屏带的默认样式。|
| Level 1 — Hairline | 1 px 实线 `{colors.hairline}` 边框在 `{colors.canvas-soft}` 上。| 默认卡片铬色。|
| Level 2 — Inset Card | 画布柔和填充于画布背景上，带有 1 px 的细边框。| 模拟卡片、下载图块、评价卡片。|

品牌使用表面对比与细边框实现层级效果；营销界面中不出现软阴影。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xxs`（1px）、`xs`（2px）、`sm`（3px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xxs` | `1px` |
| `xs` | `2px` |
| `sm` | `3px` |
| `md` | `4px` |
| `lg` | `6px` |
| `pill` | `9999px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 全屏带状区域。|
| `{rounded.xxs}` | 1px | 文本中最紧的指示器。|
| `{rounded.xs}` | 2px | 行内极小的标签芯片。|
| `{rounded.sm}` | 3px | 按钮默认圆角 —— 极为紧致。|
| `{rounded.md}` | 4px | 卡片铬色（品牌的 `--radius` 基础色）。|
| `{rounded.lg}` | 6px | 稍大的卡片。|
| `{rounded.pill}` | 9999px | 图标容器、状态胶囊。|

### 摄影几何
- 终端模拟图：~3:2 置于 `{rounded.md}` 卡片铬色内。
- 合作伙伴Logo：在图块卡片内使用一致的 24 px 高度的单色SVG。
- 评价人物图：1:1 方形置于 `{rounded.md}` 内。

## 组件与状态

> **中文导读**　以 `nav-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“整理终端指令块”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `nav-bar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm-strong} · 内边距 {spacing.md} {spacing.xl}` |
| `nav-link` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm-strong} · 圆角 {rounded.sm} · 内边距 {spacing.xs} {spacing.md}` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.sm} · 内边距 {spacing.sm} {spacing.lg}` |
| `button-secondary-ghost` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.sm} · 内边距 {spacing.sm} {spacing.lg}` |
| `button-icon-circular` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.full} · 内边距 {spacing.xs}` |
| `text-input` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-sm} · 圆角 {rounded.sm} · 内边距 {spacing.sm} {spacing.md}` |
| `card-content` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.xl}` |
| `card-mockup` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.code} · 圆角 {rounded.md} · 内边距 {spacing.lg}` |
| `download-tile` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-md-strong} · 圆角 {rounded.md} · 内边距 {spacing.xl}` |
| `press-row` | `背景色 {colors.canvas} · 文字色 {colors.body} · 边框色 {colors.hairline} · 排版 {typography.body-md} · 内边距 {spacing.lg} 0` |
| `job-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-md-strong} · 内边距 {spacing.lg} 0` |
| `hero-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-xl} · 内边距 {spacing.5xl} {spacing.xl}` |
| `content-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-md} · 内边距 {spacing.5xl} {spacing.xl}` |
| `partner-logo-tile` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.body-md-strong} · 圆角 {rounded.md} · 内边距 {spacing.lg}` |
| `testimonial-card` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.xl}` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-sm} · 内边距 {spacing.3xl} {spacing.xl}` |
| `ex-pricing-tier` | `description Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface. · 背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-pricing-tier-featured` | `description Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode). · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-product-selector` | `description What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery). · 背景色 {colors.canvas-soft} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-cart-drawer` | `description Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart). · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · item-divider {colors.hairline}` |
| `ex-app-shell-row` | `description Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.sm} · 内边距 {spacing.sm} {spacing.md}` |
| `ex-data-table-cell` | `description Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm. · headerBackground {colors.canvas-soft} · 表头排版 {typography.caption} · 正文排版 {typography.body-sm} · cellPadding {spacing.sm} {spacing.md} · rowBorder {colors.hairline}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside. · 背景色 {colors.canvas-soft} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as feature-card with elevated shadow. · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-empty-state-card` | `description Empty-state illustration frame. · 背景色 {colors.canvas-soft} · 圆角 {rounded.lg} · 内边距 {spacing.2xl} · 图注排版 {typography.body-md}` |
| `ex-toast` | `description Toast notification surface — feature-card shape + medium shadow. · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md} · 排版 {typography.body-sm}` |

### 按钮

**`button-primary`** — 深色画布上的米白色CTA。
- 背景 `{colors.primary}`（米白色），文本 `{colors.on-primary}`（暖色深灰），标签 `{typography.button-md}`，内边距 `{spacing.sm} {spacing.lg}`，形状 `{rounded.sm}` 3 px。紧致。

**`button-secondary-ghost`** — 用于导航和三级操作的鬼影式次级样式。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，无边框，相同字体和形状。

**`button-icon-circular`** — 圆形图标容器。
- 背景 `{colors.canvas}`，墨色图标，形状 `{rounded.full}`。用于导航控件（搜索、主题）。

### 卡片与容器

**`card-content`** — canvas-soft 上的默认内容卡片。
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，1 px 实线 `{colors.hairline}`，内边距 `{spacing.xl}`，形状 `{rounded.md}`。

**`card-mockup`** — 终端截图模拟卡片。
- 与 `card-content` 相同的边框，但文字出现在内部时使用 `{typography.code}`（DM Mono）。

**`download-tile`** — Mac / Linux / Windows 下载卡片。
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，细线边框，内边距 `{spacing.xl}`，形状 `{rounded.md}`。包含平台图标 + 标签 + 下载主操作按钮。

**`partner-logo-tile`** — 包含合作伙伴标志的 canvas-soft 卡片。
- 背景 `{colors.canvas-soft}`，内部为单色 logo SVG，内边距 `{spacing.lg}`，形状 `{rounded.md}`。

**`testimonial-card`** — 带肖像的引号式卡片。
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，内边距 `{spacing.xl}`，形状 `{rounded.md}`。肖像 1:1 + 正文使用 `{typography.body-md}`。

**`press-row`** — 媒体报道列表项。
- 背景 `{colors.canvas}`（无填充 — 坐落在画布带之上），1 px 实线底部边框 `{colors.hairline}`，正文使用 `{typography.body-md}`，内边距 `{spacing.lg}` 0。

**`job-row`** — “加入我们的团队”列表项（每个开放职位单独一行）
- 背景 `{colors.canvas}`，1 px 实线底部边框，正文使用 `{typography.body-md-strong}`，内边距 `{spacing.lg}` 0

### 输入与表单

**`text-input`** — 深色画布文本输入框
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，1 px 实线 `{colors.hairline}`，正文使用 `{typography.body-sm}`，内边距 `{spacing.sm} {spacing.md}`，形状 `{rounded.sm}`

### 导航

**`nav-bar`** — 固定在顶部的导航栏。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.md} {spacing.xl}`

**`nav-link`** — 导航栏中的链接项。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，正文使用 `{typography.body-sm-strong}`，内边距 `{spacing.xs} {spacing.md}`，形状 `{rounded.sm}`

**`footer`** — 页脚区域
- 背景 `{colors.canvas}`，文字 `{colors.body}`，内边距 `{spacing.3xl} {spacing.xl}`。正文使用 `{typography.body-sm}`

### 标志性组件

**`hero-band`** — 主视觉区域，包含 64 px 的 Inter 标题
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.5xl} {spacing.xl}`。标题 `{typography.display-xl}`（64 px / 400 / `-1.6 px`）。下方：一个 2 列的终端模拟图

**`content-band`** — 标准内容区域
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.5xl} {spacing.xl}`。小节标题 `{typography.display-md}`

### 示例（示意性）

> 自动推导的套件镜像演示界面 (`scripts/derive-examples-block.mjs`)。每个 `ex-*` 条目引用品牌原生组件，以便下游消费者 (`/preview-design`, `/generate-kit`) 一致地重新包装相同的 10 界面。`TO_FILL` 标记表示缺失的组件 —— 在 LLM 判断阶段解决。

**`ex-pricing-tier`** — 默认定价层级卡片。复用功能卡片的边框样式，搭配品牌 canvas-soft 界面底色。
- 属性：`backgroundColor`, `textColor`, `borderColor`, `rounded`, `padding`

**`ex-pricing-tier-featured`** — 精选/突出层级 —— 极性反转的界面（浅色模式下为深色填充+浅色文字，深色模式下为浅色填充+深色文字）。
- 属性：`backgroundColor`, `textColor`, `rounded`, `padding`

**`ex-product-selector`** — 包含内容摘要卡片 —— 针对 SaaS / B2B 领域重新使用（并非实际的产品图集）。
- 属性：`backgroundColor`, `rounded`, `padding`

**`ex-cart-drawer`** — 订阅摘要 —— 针对 SaaS / B2B 领域重新使用（按附加项列出行项，非实际购物车）。
- 属性：`backgroundColor`, `rounded`, `padding`, `item-divider`

**`ex-app-shell-row`** — 应用外壳示例中的侧边栏导航行。激活状态使用品牌主色作为指示。
- 属性：`backgroundColor`, `activeIndicator`, `rounded`, `padding`

**`ex-data-table-cell`** — 默认数据表格的表头与表体边框样式。表头使用等宽大写标题字体；正文使用 body-sm 字体。
- 属性：`headerBackground`, `headerTypography`, `bodyTypography`, `cellPadding`, `rowBorder`

**`ex-auth-form-card`** — 登录/注册卡片。复用功能卡片的边框样式，内部嵌入文本输入组件。
- 属性：`backgroundColor`, `rounded`, `padding`

**`ex-modal-card`** — 模态对话框界面 — 与功能卡片相同的边框样式，带有提升的阴影。
- 属性：`backgroundColor`, `rounded`, `padding`

**`ex-empty-state-card`** — 空状态插图框架。
- 属性：`backgroundColor`, `rounded`, `padding`, `captionTypography`

**`ex-toast`** — 提示通知界面 — 功能卡片形状 + 中等阴影。
- 属性：`backgroundColor`, `rounded`, `padding`, `typography`

## 设计建议与禁忌

> **中文导读**　应用到终端工具时，保持“深棕细线终端风”的视觉层次。用于童趣插画前，先复核信息密度与主操作的可见性。

### 做
- 保留 `{colors.primary}` 浅米白用于主操作按钮胶囊和默认文字。无色彩强调
- 使用紧凑的 `{rounded.sm}` 3 px 或 `{rounded.md}` 4 px 按钮圆角。品牌从不使用宽松的胶囊按钮作为操作入口
- 主视觉标题使用 Inter 字重 400，字距 `-1.6 px`。品牌呈现出沉稳自信的气质
- 配对 Inter（句子格式）与 DM Mono（代码块、终端模拟图）
- 保持温暖深色画布色调——纯黑色会破坏品牌的识别度。

### 不做
- 不引入色相品牌强调色。浅米白配温暖深色正是品牌的语气。
- 不使用粗体字渲染首屏标题（700+）。品牌的显示刻意轻盈。
- 不使用宽大的胶囊型按钮。该品牌的按钮圆角为 3-4 px，几乎为矩形。
- 不将温暖深色画布替换为中性灰或纯黑色。温暖感就是品牌本身。
- 不在卡片上添加柔和的阴影效果。细线+表面对比度承载层级感。

## 设计词元原值

```yaml
---
version: alpha
name: Warp-Inspired-design-analysis
description: An inspired interpretation of Warp's design language — an agentic terminal-and-development-environment brand whose surface is a warm near-charcoal canvas (a tint warmer than pure black), broken only by clean Inter typography, the occasional Instrument Serif italic moment, and dense terminal-mockup imagery; CTAs are unusually understated, with shape geometry running tighter than most marketing sites.

colors:
  primary: "#f7f5f0"
  on-primary: "#2b2622"
  ink: "#f7f5f0"
  body: "#c9c0ad"
  body-strong: "#dad2c1"
  mute: "#aea69c"
  canvas: "#2b2622"
  canvas-soft: "#383330"
  hairline: "#3f3a36"

typography:
  display-xl:
    fontFamily: Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif
    fontSize: 64px
    fontWeight: 400
    lineHeight: 70.4px
    letterSpacing: -1.6px
  display-lg:
    fontFamily: Inter, system-ui, -apple-system, sans-serif
    fontSize: 48px
    fontWeight: 400
    lineHeight: 52.8px
    letterSpacing: -1.2px
  display-md:
    fontFamily: Inter, system-ui, -apple-system, sans-serif
    fontSize: 32px
    fontWeight: 500
    lineHeight: 40px
    letterSpacing: -0.8px
  display-sm:
    fontFamily: Inter, system-ui, -apple-system, sans-serif
    fontSize: 24px
    fontWeight: 500
    lineHeight: 32px
    letterSpacing: -0.4px
  display-serif:
    fontFamily: Instrument Serif, Georgia, "Times New Roman", serif
    fontSize: 48px
    fontWeight: 400
    lineHeight: 52px
    letterSpacing: -0.5px
  body-lg:
    fontFamily: Inter, system-ui, -apple-system, sans-serif
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28px
  body-md:
    fontFamily: Inter, system-ui, -apple-system, sans-serif
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  body-md-strong:
    fontFamily: Inter, system-ui, -apple-system, sans-serif
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  body-sm:
    fontFamily: Inter, system-ui, -apple-system, sans-serif
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  body-sm-strong:
    fontFamily: Inter, system-ui, -apple-system, sans-serif
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  caption:
    fontFamily: Inter, system-ui, -apple-system, sans-serif
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
  code:
    fontFamily: DM Mono, ui-monospace, SFMono-Regular, Menlo, monospace
    fontSize: 13px
    fontWeight: 400
    lineHeight: 18px
  code-md:
    fontFamily: DM Mono, ui-monospace, SFMono-Regular, Menlo, monospace
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  button-md:
    fontFamily: Inter, system-ui, -apple-system, sans-serif
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px

rounded:
  none: 0px
  xxs: 1px
  xs: 2px
  sm: 3px
  md: 4px
  lg: 6px
  pill: 9999px
  full: 9999px

spacing:
  xxs: 2px
  xs: 4px
  sm: 8px
  md: 10px
  lg: 16px
  xl: 24px
  2xl: 32px
  3xl: 48px
  4xl: 64px
  5xl: 96px

components:
  nav-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm-strong}"
    padding: "{spacing.md} {spacing.xl}"
  nav-link:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm-strong}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xs} {spacing.md}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.sm}"
    padding: "{spacing.sm} {spacing.lg}"
  button-secondary-ghost:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.sm}"
    padding: "{spacing.sm} {spacing.lg}"
  button-icon-circular:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    padding: "{spacing.xs}"
  text-input:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.sm}"
    padding: "{spacing.sm} {spacing.md}"
  card-content:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
  card-mockup:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.code}"
    rounded: "{rounded.md}"
    padding: "{spacing.lg}"
  download-tile:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-md-strong}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
  press-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-md}"
    padding: "{spacing.lg} 0"
  job-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-md-strong}"
    padding: "{spacing.lg} 0"
  hero-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-xl}"
    padding: "{spacing.5xl} {spacing.xl}"
  content-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-md}"
    padding: "{spacing.5xl} {spacing.xl}"
  partner-logo-tile:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md-strong}"
    rounded: "{rounded.md}"
    padding: "{spacing.lg}"
  testimonial-card:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
    padding: "{spacing.3xl} {spacing.xl}"

  # ─── Examples (illustrative) — auto-derived; resolve any TO_FILL markers below ───
  ex-pricing-tier:
    description: "Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface."
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-pricing-tier-featured:
    description: "Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode)."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-product-selector:
    description: "What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery)."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-cart-drawer:
    description: "Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart)."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
    item-divider: "{colors.hairline}"
  ex-app-shell-row:
    description: "Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator."
    backgroundColor: "{colors.canvas}"
    activeIndicator: "{colors.primary}"
    rounded: "{rounded.sm}"
    padding: "{spacing.sm} {spacing.md}"
  ex-data-table-cell:
    description: "Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm."
    headerBackground: "{colors.canvas-soft}"
    headerTypography: "{typography.caption}"
    bodyTypography: "{typography.body-sm}"
    cellPadding: "{spacing.sm} {spacing.md}"
    rowBorder: "{colors.hairline}"
  ex-auth-form-card:
    description: "Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as feature-card with elevated shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-empty-state-card:
    description: "Empty-state illustration frame."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.lg}"
    padding: "{spacing.2xl}"
    captionTypography: "{typography.body-md}"
  ex-toast:
    description: "Toast notification surface — feature-card shape + medium shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm} {spacing.md}"
    typography: "{typography.body-sm}"

---
```
