# VoltAgent · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　黑色终端以翠绿色勾勒任务节点，等宽输出区保留每一步的执行反馈。

Voltagent 是一个为开发者打造的 AI Agent 工程平台，品牌以此受众为荣：近黑色 `{colors.canvas}` (`#101010`) 的全屏背景，边缘到边缘，无浅色模式对应版本，单一的电绿色强调色 (`{colors.primary}` `#00d992`) 仅用于 CTA、状态胶囊和品牌闪电图标，以及一套字体系统，将句子式 Inter 与 SF Mono 配合用于内联代码和命令片段。整个页面读起来像是一份打磨精良的文档，决定顺便也来卖点东西。

装饰十分克制。页面没有网格渐变、氛围背景或成套插画。品牌通过细节建立辨识度，如绿色代码标签（`npx voltagent ...`）、近黑底色上带 3 px 描边的功能卡片，以及分区间的绿色细线。每张卡片都有细边框，每段代码都有复制按钮，每项指标都用等宽数字，整页呈现出工程产品的严谨感。

字体保持沉稳。首屏展示采用 60 px 正常字重，字距为 `-0.65 px` —— 不是广告牌式标题，更像文档中的 H1。板块标题依次减小至 36 px / 24 px，字重相似。正文采用 16 px Inter 字体，行高为 1.65，符合长篇开发者所期待的可读性。大写眉线常见——`EVERYTHING YOU NEED` 风格的全大写单字母标签置于板块标题之上——并使用 Inter 字重 600，正向字距较宽（`2.52 px`，14 px）。

**关键特性：**
- 一个单一的电绿色强调色 `{colors.primary}` (`#00d992`) 贯穿所有 CTA、所有状态胶囊以及品牌的闪电标志。不使用第二种强调色。
- 深色画布（`{colors.canvas}` `#101010`）是唯一的页面底色——没有浅色模式的节奏；整个站点呈现为一个连续的深色表面，仅被功能卡片边界所分割。
- 边框为极细线的特征卡片（`{colors.hairline}` `#3d3a39`，1 px solid）是品牌的主色系——无阴影，无填充，仅精确的极细矩形边框。
- 一种标志性虚线边框强调色（`1px dashed rgba(79, 93, 117, 0.4)`）出现在各部分之间，作为安静的节奏提示——品牌唯一的装饰线条。
- Inter + SF Mono 字体组合承担所有排版角色。SF Mono 仅用于代码块、内联命令片段和指标计数。
- 按钮为紧凑的 6 px 圆角矩形（非胶囊形）；仅内联状态标签使用 9999 px 全胶囊形。

## 配色

> **中文导读**　先看主色 `#00d992`，再对照以下色值在背景、文字和操作中的分工。`primary`（#00d992）、`primary-soft`（#2fd6a1）、`primary-deep`（#10b981）、`on-primary`（#101010）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#00d992` | `主要操作` |
| `primary-soft` | `#2fd6a1` | `主要操作` |
| `primary-deep` | `#10b981` | `主要操作` |
| `on-primary` | `#101010` | `对应背景上的前景色` |
| `ink` | `#f2f2f2` | `文字与图形` |
| `ink-strong` | `#ffffff` | `文字与图形` |
| `body` | `#bdbdbd` | `正文` |
| `mute` | `#8b949e` | `专用色，参照下文` |
| `hairline` | `#3d3a39` | `细边线` |
| `hairline-soft` | `#b8b3b0` | `细边线` |
| `canvas` | `#101010` | `画布` |
| `canvas-soft` | `#1a1a1a` | `画布` |
| `canvas-text-soft` | `#f5f6f7` | `画布` |

### 品牌与强调色
- **电绿色**（`{colors.primary}` — `#00d992`）：品牌的唯一强调色。每一个主操作按钮、每一个状态胶囊、每一个“实时”指示器，品牌自身的闪电图标本身均使用此色。专有。
- **主色浅灰**（`{colors.primary-soft}` — `#2fd6a1`）：一种稍暗的绿色，用于按钮悬停变体及提示框/聚焦指示器内部。
- **主色深灰**（`{colors.primary-deep}` — `#10b981`）：较深的绿色，用于正文中的内联链接颜色。

### 界面底色
- **画布** (`{colors.canvas}` — `#101010`): 首页默认的近黑色页面背景。品牌营销系统中唯一的底色模式。
- **画布柔和** (`{colors.canvas-soft}` — `#1a1a1a`): 在代码块和表单输入中使用稍浅的深色填充，以视觉上将其与画布区分开。
- **细线** (`{colors.hairline}` — `#3d3a39`): 1 px 实线边框 — 用于功能卡片、按钮、行之间的分隔线。品牌的通用“边缘”颜色。
- **细线柔和** (`{colors.hairline-soft}` — `#b8b3b0`): 在极少数浅色背景的次要场景中使用的更浅分隔色。

### 文字
- **墨色** (`{colors.ink}` — `#f2f2f2`): 在深色画布上的默认文字颜色 — 略带偏白，以降低对比度带来的视觉疲劳。
- **墨色强** (`{colors.ink-strong}` — `#ffffff`): 纯白色文字，用于首屏标题和高强调内容。
- **正文** (`{colors.body}` — `#bdbdbd`): 次要文字 — 用于辅助说明、长段落中的正文段落。
- **弱色** (`{colors.mute}` — `#8b949e`): 在深色背景下优先级最低的文字 — 用于标题说明、细小印刷、页脚次要行。
- **画布文字柔和** (`{colors.canvas-text-soft}` — `#f5f6f7`): 用于代码示例中，使代码颜色略比周围正文文字更冷。

### 语义色
品牌在其公开营销页面中未单独定义错误/警告色板——设计系统中存在底层 Docusaurus 默认语义色板，但仅用于产品内或文档场景。营销界面中的验证提示使用主绿色表示成功，缺失状态则采用淡化正文灰色。

## 字体排版

> **中文导读**　标题样张使用 `Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif`，字号 `60px`，字重 `400`，行高 `60px`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif` | `60px` | `400` | `60px` | `-0.65px` |
| `display-lg` | `Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif` | `36px` | `400` | `40px` | `-0.9px` |
| `display-md` | `Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif` | `24px` | `700` | `32px` | `-0.6px` |
| `display-sm` | `Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif` | `20px` | `600` | `28px` | `未指定` |
| `eyebrow-mono` | `Inter, system-ui, -apple-system, sans-serif` | `14px` | `600` | `20px` | `2.52px` |
| `eyebrow-uppercase` | `Inter, system-ui, -apple-system, sans-serif` | `18px` | `600` | `28px` | `0.45px` |
| `body-lg` | `Inter, system-ui, -apple-system, sans-serif` | `18px` | `400` | `28px` | `未指定` |
| `body-md` | `Inter, system-ui, -apple-system, sans-serif` | `16px` | `400` | `26px` | `未指定` |
| `body-md-strong` | `Inter, system-ui, -apple-system, sans-serif` | `16px` | `600` | `24px` | `未指定` |
| `body-sm` | `Inter, system-ui, -apple-system, sans-serif` | `14px` | `400` | `20px` | `未指定` |
| `body-sm-strong` | `Inter, system-ui, -apple-system, sans-serif` | `14px` | `600` | `23px` | `未指定` |
| `caption` | `Inter, system-ui, -apple-system, sans-serif` | `12px` | `400` | `16px` | `未指定` |
| `caption-strong` | `Inter, system-ui, -apple-system, sans-serif` | `12px` | `500` | `16px` | `未指定` |
| `code` | `SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, monospace` | `13px` | `400` | `18px` | `未指定` |
| `code-strong` | `SFMono-Regular, Menlo, Monaco, Consolas, monospace` | `13px` | `550` | `16px` | `未指定` |
| `button-md` | `Inter, system-ui, -apple-system, sans-serif` | `16px` | `600` | `24px` | `未指定` |

### 字体族
系统由两个版本承载：
1. **Inter** 用于所有显示、正文、按钮和链接角色。字重 400 / 500 / 600 / 700 为常用配置。页面整体启用 OpenType 特性 `"calt"` 和 `"rlig"`，以确保几何型 Inter 连字和上下文替代字形正确渲染。
2. **SF Mono**（`SFMono-Regular`，兼容 Menlo / Monaco / Consolas / Liberation Mono 的降级方案）用于内联代码、命令片段、终端模拟和品牌数字计数器。字重 400 / 549 / 550 / 700 均存在——特殊字重 549 / 550 使等宽字体在强调时呈现出“略重于常规”的语感。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 60px | 400 | 60px | -0.65px | 首屏标题（“AI Agent Engineering Platform”）。|
| `{typography.display-lg}` | 36px | 400 | 40px | -0.9px | 小节标题。|
| `{typography.display-md}` | 24px | 700 | 32px | -0.6px | 子小节/卡片标题展示。|
| `{typography.display-sm}` | 20px | 600 | 28px | 0 | 密集网格中的卡片标题。|
| `{typography.eyebrow-mono}` | 14px | 600 | 20px | 2.52px | 大写眉标签（"你需要的一切"）。|
| `{typography.eyebrow-uppercase}` | 18px | 600 | 28px | 0.45px | 主视觉子部分上方更大的大写眉标签。|
| `{typography.body-lg}` | 18px | 400 | 28px | 0 | 引导段落。|
| `{typography.body-md}` | 16px | 400 | 26px | 0 | 默认正文段落。|
| `{typography.body-md-strong}` | 16px | 600 | 24px | 0 | 加粗的行内正文。|
| `{typography.body-sm}` | 14px | 400 | 20px | 0 | 次要正文。|
| `{typography.body-sm-strong}` | 14px | 600 | 23px | 0 | 加粗的副标题/胶囊标签文字。|
| `{typography.caption}` | 12px | 400 | 16px | 0 | 细体说明文字。|
| `{typography.caption-strong}` | 12px | 500 | 16px | 0 | 加粗的副标题。|
| `{typography.code}` | 13px | 400 | 18px | 0 | 代码块、行内命令片段。|
| `{typography.code-strong}` | 13px | 550 | 16px | 0 | 加粗的行内代码（SF Mono 的“几乎加粗”字重）。|
| `{typography.button-md}` | 16px | 600 | 24px | 0 | 按钮标签。|

### 排版原则
- **Inter 正常字重 60 px 显示** 是品牌对 AI 营销倾向于喧嚣的一种平和回应。轻字距和适度的字重读起来像文档记录。
- **双面对比承载技术语调。** 叙事部分使用 Inter 字体；终端可输入内容则使用 SF Mono 字体。
- **大写眉线搭配字距是品牌的标志性标签样式。** `2.52 px` 在 14 px 处为已记录的规范值。

### 关于字体替代方案
- **无衬线** — *Inter* 是品牌实际使用的字体；当无法自托管时，使用品牌自身字体作为替代。
- **等宽** — *SF Mono* 是苹果系统自带字体；*JetBrains Mono* 或 *Geist Mono* 是最佳的免费替代方案。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（2px）、`xs`（4px）、`sm`（8px）、`md`（12px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `2px` |
| `xs` | `4px` |
| `sm` | `8px` |
| `md` | `12px` |
| `lg` | `16px` |
| `xl` | `20px` |
| `2xl` | `24px` |
| `3xl` | `32px` |
| `4xl` | `40px` |
| `5xl` | `48px` |
| `6xl` | `64px` |

### 间距系统
- **基础单位**：4 px；小尺寸 5 / 6.4 px 值出现在代码模拟行高补偿中。
- **变量值**：`{spacing.xxs}` 2 px · `{spacing.xs}` 4 px · `{spacing.sm}` 8 px · `{spacing.md}` 12 px · `{spacing.lg}` 16 px · `{spacing.xl}` 20 px · `{spacing.2xl}` 24 px · `{spacing.3xl}` 32 px · `{spacing.4xl}` 40 px · `{spacing.5xl}` 48 px · `{spacing.6xl}` 64 px。
- **节区内边距**：首屏 + 内容区块使用 `{spacing.5xl}` 48 px 的上/下边距。
- **卡片内部边距**：功能卡片位于 `{spacing.2xl}` 24 px 处。

### 网格与容器
- 市场化容器居中于大约 1200 – 1400 px；内容在桌面端保持边缘对齐，水平栏间距为 `{spacing.3xl}`。
- 功能卡片网格：在桌面端为 2 列到 3 列，移动端为 1 列。

### 响应式策略

#### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 768px | 首屏 60→32 px；卡片 1 列；导航汉堡菜单。 |
| 平板 | 768–1023px | 卡片 2 列；导航保持横向。 |
| 桌面端 | ≥ 1024px | 完整的 3 列卡片网格。 |

#### 触摸目标
按钮高度为 ~44 px（12 px 垂直内边距 + 24 px 行高）。在所有断点上满足 WCAG AAA 标准。

#### 压缩策略
在移动端导航折叠为汉堡菜单；菜单覆盖层始终保持底部绿色 CTA 不变。特性卡片网格在 1 及以上断点下显示；首屏文字排版流畅缩放。

#### 图片行为
代码编辑器 Mockup 以类似图片的卡片形式呈现，并具备复制到剪贴板的交互提示。品牌营销界面中不使用摄影素材。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 级别 0 — 平面 | 无阴影，无边框。| 全屏带状区域。|
| 级别 1 — 轻边框 | 1 px 实线 `{colors.hairline}` 边框在 `{colors.canvas}` 上。| 用于每个特性卡片和按钮的默认样式。|
| 级别 2 — 内嵌发光 | `0 0 15px rgba(92, 88, 85, 0.2)` 轻微外发光。| 悬停状态或突出显示的卡片。|
| 级别 3 — 模态堆叠 | `0 20px 60px rgba(0,0,0,0.7), 0 0 0 1px rgba(148,163,184,0.1) inset` 明显下压 + 内嵌环形边框。| 产品内的模态或对话框界面。|

### 装饰性深度
- 深色背景上的轻边框卡片 — 品牌唯一的真正层级模式。
- 一个 2 px 实线 `{colors.primary}` 绿色边框偶尔用于标记卡片的“突出显示”或“激活”状态。
- 一条 1 px 虚线 `rgba(79, 93, 117, 0.4)` 分隔线置于各板块之间，作为静谧的节奏提示。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（4px）、`sm`（6px）、`md`（8px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `4px` |
| `sm` | `6px` |
| `md` | `8px` |
| `pill` | `9999px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 全屏带状区域。|
| `{rounded.xs}` | 4px | 最小的内联胶囊按钮，代码内联标签。|
| `{rounded.sm}` | 6px | 按钮和输入框的默认圆角。|
| `{rounded.md}` | 8px | 卡片边框，代码块边框。|
| `{rounded.pill}` | 9999px | 行内状态标签（"Live"，"Beta"）。|
| `{rounded.full}` | 9999px | 圆形图标容器。|

## 组件与状态

> **中文导读**　以 `nav-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“编排助手任务链”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `nav-bar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 内边距 {spacing.md} {spacing.3xl}` |
| `nav-link` | `文字色 {colors.body} · 排版 {typography.body-sm}` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.sm} · 内边距 {spacing.md} {spacing.lg}` |
| `button-outline-on-dark` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.button-md} · 圆角 {rounded.sm} · 内边距 {spacing.md} {spacing.lg}` |
| `button-ghost-green` | `背景色 {colors.canvas} · 文字色 {colors.primary-soft} · 排版 {typography.button-md} · 圆角 {rounded.sm} · 内边距 {spacing.md} {spacing.lg}` |
| `button-pill-tag` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-sm} · 圆角 {rounded.pill} · 内边距 {spacing.xs} {spacing.md}` |
| `text-input` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-sm} · 圆角 {rounded.sm} · 内边距 {spacing.md} {spacing.lg}` |
| `card-feature` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.2xl}` |
| `card-feature-emphasized` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.xl}` |
| `code-mockup` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.code} · 圆角 {rounded.md} · 内边距 {spacing.xl}` |
| `code-inline-chip` | `背景色 {colors.canvas-soft} · 文字色 {colors.canvas-text-soft} · 排版 {typography.code} · 圆角 {rounded.sm} · 内边距 {spacing.xxs} {spacing.sm}` |
| `hero-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-xl} · 内边距 {spacing.5xl} {spacing.3xl}` |
| `content-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-lg} · 内边距 {spacing.5xl} {spacing.3xl}` |
| `green-divider-band` | `背景色 {colors.canvas} · 边框色 {colors.primary}` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-sm} · 内边距 {spacing.4xl} {spacing.3xl}` |
| `ex-pricing-tier` | `description Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface. · 背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.md} · 内边距 {spacing.2xl}` |
| `ex-pricing-tier-featured` | `description Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode). · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.md} · 内边距 {spacing.2xl}` |
| `ex-product-selector` | `description What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery). · 背景色 {colors.canvas-soft} · 圆角 {rounded.md} · 内边距 {spacing.2xl}` |
| `ex-cart-drawer` | `description Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart). · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.2xl} · item-divider {colors.hairline}` |
| `ex-app-shell-row` | `description Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.sm} · 内边距 {spacing.md} {spacing.lg}` |
| `ex-data-table-cell` | `description Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm. · headerBackground {colors.canvas-soft} · 表头排版 {typography.caption} · 正文排版 {typography.body-sm} · cellPadding {spacing.md} {spacing.lg} · rowBorder {colors.hairline}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside. · 背景色 {colors.canvas-soft} · 圆角 {rounded.md} · 内边距 {spacing.2xl}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as feature-card with elevated shadow. · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.2xl}` |
| `ex-empty-state-card` | `description Empty-state illustration frame. · 背景色 {colors.canvas-soft} · 圆角 {rounded.md} · 内边距 {spacing.3xl} · 图注排版 {typography.body-md}` |
| `ex-toast` | `description Toast notification surface — feature-card shape + medium shadow. · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.md} {spacing.lg} · 排版 {typography.body-sm}` |

### 按钮

**`button-primary`** — 主视觉区的电绿色行动按钮。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`（近黑色），标签 `{typography.button-md}`，内边距 `{spacing.md} {spacing.lg}`，形状 `{rounded.sm}` 6 px。

**`button-outline-on-dark`** — 深色背景上的细线式次级按钮。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线 `{colors.hairline}` 边框，相同字体、内边距和形状。

**`button-ghost-green`** — 仅文字，带绿色标签，用于三级操作。
- 背景 `{colors.canvas}`，文字 `{colors.primary-soft}`，无边框。

**`button-pill-tag`** — 用于分类标签/状态标签的内联胶囊形。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，细线边框，正文使用 `{typography.body-sm}`，内边距 `{spacing.xs} {spacing.md}`，形状 `{rounded.pill}` 9999 px。

### 卡片与容器

**`card-feature`** — 首屏主视觉卡片。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线 `{colors.hairline}` 边框，内边距 `{spacing.2xl}`，形状 `{rounded.md}` 8 px。品牌最常重复的卡片样式。

**`card-feature-emphasized`** — 同样的卡片，添加 3 px 的细线边框以作强调。
- 与 `card-feature` 相同的样式，3 px 实线 `{colors.hairline}`。

**`code-mockup`** — 深色代码编辑器卡片，带有复制到剪贴板的操作提示。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线 `{colors.hairline}`，正文使用 `{typography.code}`（SF Mono 13 px），内边距 `{spacing.xl}`，形状 `{rounded.md}`。

**`code-inline-chip`** — 行内命令片段胶囊按钮。
- 背景 `{colors.canvas-soft}`，文字 `{colors.canvas-text-soft}`，正文使用 `{typography.code}`，内边距 `{spacing.xxs} {spacing.sm}`，形状 `{rounded.sm}`。

### 输入与表单

**`text-input`** — 深色背景下的标准文本输入框。
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，1 px 实线 `{colors.hairline}`，正文使用 `{typography.body-sm}`，内边距 `{spacing.md} {spacing.lg}`，形状 `{rounded.sm}` 6 px。

### 导航

**`nav-bar`** — 深色背景下的固定顶部导航栏。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.md} {spacing.3xl}`。

**`nav-link`** — 导航栏中的链接项。
- 文字 `{colors.body}`，使用 `{typography.body-sm}` 字体。

**`footer`** — 黑色底部栏。
- 背景 `{colors.canvas}`，文字 `{colors.body}`，内边距 `{spacing.4xl} {spacing.3xl}`。正文使用 `{typography.body-sm}`。

### 标志性组件

**`hero-band`** — 深色首屏主视觉带，使用 60-px Inter 标题字体。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`（标题颜色为 `{colors.ink-strong}` 白色），内边距 `{spacing.5xl} {spacing.3xl}`。标题使用 `{typography.display-xl}`（60 px / 字重 400 / `-0.65 px` 字距）。标题上方的副标题使用 `{typography.eyebrow-mono}`（大写，字距拉伸）。

**`content-band`** — 标准内容区块，用于承载功能网格。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.5xl} {spacing.3xl}`。栏目标题使用 `{typography.display-lg}`。

**`green-divider-band`** — 一条细绿光带，偶尔用于分隔主要内容区块。
- 背景 `{colors.canvas}`，2 px 实线 `{colors.primary}` 顶部/底部边框。品牌唯一的彩色分隔线。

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

> **中文导读**　应用到智能体工具时，保持“黑底翠绿终端风”的视觉层次。用于生活摄影前，先复核信息密度与主操作的可见性。

### 做
- 为每个主操作按钮、闪电图标和实时状态指示器保留 `{colors.primary}` (`#00d992`)。绿色是品牌的中心色。
- 使用深色 `{colors.canvas}` (`#101010`) 作为唯一页面背景。不存在浅色模式的节奏。
- 为卡片设计 1 px `{colors.hairline}` 边框，而非阴影。深色背景上的细线是品牌的层级系统。
- 将 Inter（句子格式）与 SF Mono（内联代码、命令片段）搭配使用。每个大写时刻均使用 Inter 字重 600 且字距 `2.52 px` —— 不使用独立的等宽字体。
- 按钮使用 `{rounded.sm}` 6 px，卡片使用 `{rounded.md}` 8 px，仅内联状态标签使用 `{rounded.pill}` 9999 px。

### 不做
- 不引入浅色模式的对应版本。品牌仅使用深色画布。
- 不将主绿色用于正文填充。它仅用于 CTA。
- 不在卡片上添加柔和的投影阴影。品牌使用细线和偶尔的发光效果，从不使用材质阴影。
- 不将首屏标题使用粗体字重 (700+)。品牌的显示效果刻意保持平静，字重为 400。
- 不用其他字体族替代 Inter 或 SF Mono —— 两者都是品牌语调与搭配的重要组成部分。

## 设计词元原值

```yaml
---
version: alpha
name: Voltagent-Inspired-design-analysis
description: An inspired interpretation of Voltagent's design language — a developer-focused AI agent engineering platform whose surface is an unrelenting near-black canvas broken only by a single electric-green brand accent, code-editor mockups inside the hero, and a precise grid of dark feature cards that read like a documentation site dressed as marketing.

colors:
  primary: "#00d992"
  primary-soft: "#2fd6a1"
  primary-deep: "#10b981"
  on-primary: "#101010"
  ink: "#f2f2f2"
  ink-strong: "#ffffff"
  body: "#bdbdbd"
  mute: "#8b949e"
  hairline: "#3d3a39"
  hairline-soft: "#b8b3b0"
  canvas: "#101010"
  canvas-soft: "#1a1a1a"
  canvas-text-soft: "#f5f6f7"

typography:
  display-xl:
    fontFamily: Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif
    fontSize: 60px
    fontWeight: 400
    lineHeight: 60px
    letterSpacing: -0.65px
  display-lg:
    fontFamily: Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif
    fontSize: 36px
    fontWeight: 400
    lineHeight: 40px
    letterSpacing: -0.9px
  display-md:
    fontFamily: Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif
    fontSize: 24px
    fontWeight: 700
    lineHeight: 32px
    letterSpacing: -0.6px
  display-sm:
    fontFamily: Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif
    fontSize: 20px
    fontWeight: 600
    lineHeight: 28px
  eyebrow-mono:
    fontFamily: Inter, system-ui, -apple-system, sans-serif
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 2.52px
  eyebrow-uppercase:
    fontFamily: Inter, system-ui, -apple-system, sans-serif
    fontSize: 18px
    fontWeight: 600
    lineHeight: 28px
    letterSpacing: 0.45px
  body-lg:
    fontFamily: Inter, system-ui, -apple-system, sans-serif
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28px
  body-md:
    fontFamily: Inter, system-ui, -apple-system, sans-serif
    fontSize: 16px
    fontWeight: 400
    lineHeight: 26px
  body-md-strong:
    fontFamily: Inter, system-ui, -apple-system, sans-serif
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  body-sm:
    fontFamily: Inter, system-ui, -apple-system, sans-serif
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  body-sm-strong:
    fontFamily: Inter, system-ui, -apple-system, sans-serif
    fontSize: 14px
    fontWeight: 600
    lineHeight: 23px
  caption:
    fontFamily: Inter, system-ui, -apple-system, sans-serif
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
  caption-strong:
    fontFamily: Inter, system-ui, -apple-system, sans-serif
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
  code:
    fontFamily: SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, monospace
    fontSize: 13px
    fontWeight: 400
    lineHeight: 18px
  code-strong:
    fontFamily: SFMono-Regular, Menlo, Monaco, Consolas, monospace
    fontSize: 13px
    fontWeight: 550
    lineHeight: 16px
  button-md:
    fontFamily: Inter, system-ui, -apple-system, sans-serif
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px

rounded:
  none: 0px
  xs: 4px
  sm: 6px
  md: 8px
  pill: 9999px
  full: 9999px

spacing:
  xxs: 2px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 20px
  2xl: 24px
  3xl: 32px
  4xl: 40px
  5xl: 48px
  6xl: 64px

components:
  nav-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    padding: "{spacing.md} {spacing.3xl}"
  nav-link:
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md} {spacing.lg}"
  button-outline-on-dark:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.button-md}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md} {spacing.lg}"
  button-ghost-green:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary-soft}"
    typography: "{typography.button-md}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md} {spacing.lg}"
  button-pill-tag:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.pill}"
    padding: "{spacing.xs} {spacing.md}"
  text-input:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md} {spacing.lg}"
  card-feature:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.2xl}"
  card-feature-emphasized:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
  code-mockup:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.code}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
  code-inline-chip:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.canvas-text-soft}"
    typography: "{typography.code}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xxs} {spacing.sm}"
  hero-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-xl}"
    padding: "{spacing.5xl} {spacing.3xl}"
  content-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-lg}"
    padding: "{spacing.5xl} {spacing.3xl}"
  green-divider-band:
    backgroundColor: "{colors.canvas}"
    borderColor: "{colors.primary}"
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
    padding: "{spacing.4xl} {spacing.3xl}"

  # ─── Examples (illustrative) — auto-derived; resolve any TO_FILL markers below ───
  ex-pricing-tier:
    description: "Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface."
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.md}"
    padding: "{spacing.2xl}"
  ex-pricing-tier-featured:
    description: "Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode)."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
    padding: "{spacing.2xl}"
  ex-product-selector:
    description: "What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery)."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.md}"
    padding: "{spacing.2xl}"
  ex-cart-drawer:
    description: "Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart)."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.2xl}"
    item-divider: "{colors.hairline}"
  ex-app-shell-row:
    description: "Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator."
    backgroundColor: "{colors.canvas}"
    activeIndicator: "{colors.primary}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md} {spacing.lg}"
  ex-data-table-cell:
    description: "Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm."
    headerBackground: "{colors.canvas-soft}"
    headerTypography: "{typography.caption}"
    bodyTypography: "{typography.body-sm}"
    cellPadding: "{spacing.md} {spacing.lg}"
    rowBorder: "{colors.hairline}"
  ex-auth-form-card:
    description: "Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.md}"
    padding: "{spacing.2xl}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as feature-card with elevated shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.2xl}"
  ex-empty-state-card:
    description: "Empty-state illustration frame."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.md}"
    padding: "{spacing.3xl}"
    captionTypography: "{typography.body-md}"
  ex-toast:
    description: "Toast notification surface — feature-card shape + medium shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.md} {spacing.lg}"
    typography: "{typography.body-sm}"

---
```
