# xAI · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　大尺度黑白标题配合纤细轨道线，将研究主题与简洁的检索入口分开。

xAI 是埃隆·马斯克的前沿人工智能实验室，网站以工程化的克制态度呈现：近黑色画布 `{colors.canvas}` (`#0a0a0a`) 从边缘到边缘，白色轮廓的胶囊形作为每个交互元素，单个专有几何无衬线字体 `Universal Sans` 携带所有展示标题，字重为 400。没有渐变首屏，没有氛围背景，没有产品截图。品牌呈现出自信的简洁感——一个研究实验室宣告其成果，而非SaaS营销网站。

字体是第二重要的视觉表达。`Universal Sans` 在 400（常规）字重下承载所有显示文本，采用激进的负字距（`-2.4 px` 在 96 px，沿显示层级递减）。对于技术标签、眉线和计量计数器，品牌搭配 `Geist Mono`（大写，1.4 px 正字距）—— 每个部分的眉线读起来更像代码注释，而非营销标签。

所有交互元素统一使用胶囊形（`{rounded.pill}` 9999 px），带有 1 px 的半透明白色边框 `rgba(255, 255, 255, 0.25)`。按钮形状不变，“试用 Grok”“阅读公告”“自定义语音”“立即注册”和每个“阅读”链接均采用同一款半透明白色胶囊。整个系统只使用这一种控件形状。

**关键特性：**
- 一个近乎黑色的画布（`{colors.canvas}` `#0a0a0a`），白色轮廓胶囊构成全部交互词汇。
- 显示文本使用通用无衬线体 400，标签使用 Geist Mono 大写加字距——两面对比即为品牌语调。
- 每个按钮均为 `{rounded.pill}` 轮廓，带有半透明白色边框。品牌除一种变体（注册按钮上的白色实心胶囊）外，从不使用实心 CTA。
- 卡片为紧凑的 `{rounded.sm}` 8 px 矩形，填充为略浅的 `{colors.canvas-card}`（`#191919`），带有极细边框。无阴影。
- 一种低调的强调色调，包含夕阳橙/暮色紫/夜色紫/微风蓝，存在于设计令牌中，但在主营销界面中出现频率很低——仅用于产品插图/图标。
- 显示标题采用巨大的负字距（`-2.4 px` 为 96 px），使字体呈现出精确、紧凑的视觉效果。

## 配色

> **中文导读**　先看主色 `#ffffff`，再对照以下色值在背景、文字和操作中的分工。`primary`（#ffffff）、`on-primary`（#0a0a0a）、`ink`（#ffffff）、`ink-hover`（#fafaf7）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#ffffff` | `主要操作` |
| `on-primary` | `#0a0a0a` | `对应背景上的前景色` |
| `ink` | `#ffffff` | `文字与图形` |
| `ink-hover` | `#fafaf7` | `文字与图形` |
| `body` | `#dadbdf` | `正文` |
| `body-mid` | `#7d8187` | `正文` |
| `mute` | `#7d8187` | `专用色，参照下文` |
| `hairline` | `#212327` | `细边线` |
| `canvas` | `#0a0a0a` | `画布` |
| `canvas-soft` | `#1a1c20` | `画布` |
| `canvas-card` | `#191919` | `画布` |
| `canvas-mid` | `#363a3f` | `画布` |
| `accent-sunset` | `#ff7a17` | `强调` |
| `accent-sunset-soft` | `#ffc285` | `强调` |
| `accent-dusk` | `#7c3aed` | `强调` |
| `accent-twilight` | `#c4b5fd` | `强调` |
| `accent-breeze` | `#a0c3ec` | `强调` |
| `accent-midnight` | `#0d1726` | `强调` |

### 品牌与强调色
- **白色**（`{colors.primary}` — `#ffffff`）：品牌的主“颜色”——用于按钮轮廓、按钮主填充色以及所有展示文本。品牌的标志性配色是白底搭配近黑色背景。
- **夕阳橙**（`{colors.accent-sunset}` — `#ff7a17`）：一种温暖的橙色，用于产品插图和强调场景中。
- **夕阳柔和**（`{colors.accent-sunset-soft}` — `#ffc285`）：夕阳强调色的浅变体。
- **暮色紫**（`{colors.accent-dusk}` — `#7c3aed`）：深紫色，用于产品插图内部。
- **夜色**（`{colors.accent-twilight}` — `#c4b5fd`）：柔和的紫罗兰色——作为示意图的强调色。
- **微风蓝**（`{colors.accent-breeze}` — `#a0c3ec`）：柔和的蓝色——作为示意图的强调色。
- **午夜色**（`{colors.accent-midnight}` — `#0d1726`）：深蓝黑色，用于示意图背景。

### 界面底色
- **画布色**（`{colors.canvas}` — `#0a0a0a`）：默认的近黑色页面背景。品牌唯一的真正界面底色。
- **画布柔和**（`{colors.canvas-soft}` — `#1a1c20`）：一种稍浅的深色填充，用于悬停导航项和提示框。
- **画布卡片** (`{colors.canvas-card}` — `#191919`): 产品功能卡片内部使用的炭黑色填充。
- **画布中等** (`{colors.canvas-mid}` — `#363a3f`): 用于嵌套表面和代码草图背景的中深色。
- **细线** (`{colors.hairline}` — `#212327`): 在深色表面上的 1 px 实线分隔线。

### 文字
- **墨色** (`{colors.ink}` — `#ffffff`): 画布上的默认文字——纯白色。
- **墨色悬停** (`{colors.ink-hover}` — `#fafaf7`): 用于悬停状态的略偏白色（根据组件规范中的无悬停策略过滤）。
- **正文** (`{colors.body}` — `#dadbdf`): 次级正文文字——较轻字重的辅助文案。
- **正文中等 / 淡化** (`{colors.body-mid}` — `#7d8187`): 中等强调的正文和淡化文字——标题、小字说明。

### 语义色
品牌在营销网站上未单独定义语义色系，验证提示使用白底画布层级。

## 字体排版

> **中文导读**　标题样张使用 `universalSans, Inter, system-ui, -apple-system, sans-serif`，字号 `96px`，字重 `400`，行高 `96px`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `universalSans, Inter, system-ui, -apple-system, sans-serif` | `96px` | `400` | `96px` | `-2.4px` |
| `display-lg` | `universalSans, Inter, system-ui, sans-serif` | `72px` | `400` | `72px` | `-1.8px` |
| `display-md` | `universalSans, Inter, system-ui, sans-serif` | `48px` | `400` | `48px` | `-1.2px` |
| `display-sm` | `universalSans, Inter, system-ui, sans-serif` | `32px` | `400` | `36px` | `-0.6px` |
| `display-xs` | `universalSans, Inter, system-ui, sans-serif` | `20px` | `400` | `28px` | `未指定` |
| `body-lg` | `universalSans, Inter, system-ui, sans-serif` | `18px` | `400` | `28px` | `未指定` |
| `body-md` | `universalSans, Inter, system-ui, sans-serif` | `16px` | `400` | `24px` | `未指定` |
| `body-sm` | `universalSans, Inter, system-ui, sans-serif` | `14px` | `400` | `20px` | `未指定` |
| `caption-mono` | `GeistMono, ui-monospace, SFMono-Regular, Menlo, Monaco, monospace` | `14px` | `400` | `20px` | `1.4px` |
| `caption-mono-sm` | `GeistMono, ui-monospace, SFMono-Regular, Menlo, monospace` | `12px` | `400` | `16px` | `1.2px` |
| `button-md` | `universalSans, Inter, system-ui, sans-serif` | `14px` | `400` | `20px` | `未指定` |

### 字体族
两种字体构成系统层级：
1. **universalSans** — 用于所有显示、正文、按钮和链接角色的专有几何无衬线字体。在营销界面中仅使用 400 字重（品牌克制是其风格的一部分）。在显示尺寸下负字距是视觉特征。
2. **GeistMono** — 用于大写部分标题、标签说明和指标计数。在 12 – 14 px 范围内正字距（1.2 – 1.4 px）。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 96px | 400 | 96px | -2.4px | 首屏主视觉的最大缩放比例。|
| `{typography.display-lg}` | 72px | 400 | 72px | -1.8px | 次级主视觉展示。|
| `{typography.display-md}` | 48px | 400 | 48px | -1.2px | 段落标题。|
| `{typography.display-sm}` | 32px | 400 | 36px | -0.6px | 卡片组标题。|
| `{typography.display-xs}` | 20px | 400 | 28px | 0 | 行内展示。|
| `{typography.body-lg}` | 18px | 400 | 28px | 0 | 引导段落。|
| `{typography.body-md}` | 16px | 400 | 24px | 0 | 默认正文。|
| `{typography.body-sm}` | 14px | 400 | 20px | 0 | 次要正文。|
| `{typography.caption-mono}` | 14px | 400 | 20px | 1.4px | 段落眉线（GeistMono 大写）。|
| `{typography.caption-mono-sm}` | 12px | 400 | 16px | 1.2px | 小型等宽标签。|
| `{typography.button-md}` | 14px | 400 | 20px | 0 | 按钮标签。|

### 排版原则
- **所有内容使用 400 字重。** 品牌从不加粗，负字距与尺寸层级承担强调作用。
- **在展示尺寸上采用紧密的负字距。** 恢复中性字距会失去精确感。
- **使用 GeistMono 全大写处理标题。** 正向字距设置为 (1.4) px，使无衬线字体看起来像代码注释。

### 关于字体替代方案
universalSans 是专有字体。开源替代方案：
- **显示 + 正文** — *Inter* 字重 400，字间距设置为 `-0.04em` 到 `-0.02em` 之间，在显示尺寸下最接近。*Geist* 是第二佳选择。
- **等宽字体** — *Geist Mono* 是官方指定的配套字体；*JetBrains Mono* 或 *IBM Plex Mono* 为替代方案。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（2px）、`xs`（4px）、`sm`（8px）、`md`（12px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `2px` |
| `xs` | `4px` |
| `sm` | `8px` |
| `md` | `12px` |
| `lg` | `16px` |
| `xl` | `24px` |
| `2xl` | `32px` |
| `3xl` | `48px` |
| `4xl` | `64px` |

### 间距系统
- **基础单位**：4 px。
- **设计 token**：`{spacing.xxs}` 2 px · `{spacing.xs}` 4 px · `{spacing.sm}` 8 px · `{spacing.md}` 12 px · `{spacing.lg}` 16 px · `{spacing.xl}` 24 px · `{spacing.2xl}` 32 px · `{spacing.3xl}` 48 px · `{spacing.4xl}` 64 px。
- **首屏间距**：hero / content bands 在桌面端为 `{spacing.4xl}` 64 px。
- **卡片内边距**：`{spacing.xl}` 24 px。

### 网格与容器
- 市场内容居中于 ~1200 px。
- 产品/公告卡片网格：桌面端 2 列以上，移动端 1 列以上。

### 响应式策略

#### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 768px | 首屏缩放 96 → 48 px；网格 1 列以上；汉堡菜单导航。|
| 桌面端 | ≥ 768px | 全屏首屏 + 2 列以上网格。|

#### 触摸目标
按钮高度约为 ~32 – 40 px（8 垂直内边距 + 20 行高）。移动端触控区域扩大以满足 WCAG 44 × 44 px。

#### 图片行为
品牌使用稀疏的 SVG 图形表现产品关键时刻（Grok、Voice、API）。营销界面不使用摄影。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 级别 0 — 平面 | 无阴影，无边框。| 默认状态。|
| 级别 1 — 裂缝线 | 1 px 实线 `{colors.hairline}` 边框。| 卡片边框、按钮轮廓（带半透明白色）。|

品牌不使用阴影。裂缝线边框承载全部层级提示。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`sm`（8px）、`pill`（9999px）、`full`（9999px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `sm` | `8px` |
| `pill` | `9999px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 全屏带状区域。|
| `{rounded.sm}` | 8px | 卡片边框（品牌的核心 `--radius` 颜色）。|
| `{rounded.pill}` | 9999px | 每个按钮——品牌通用的交互形态。|
| `{rounded.full}` | 9999px | 圆形图标容器。|

## 组件与状态

> **中文导读**　以 `nav-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“查找研究条目”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `nav-bar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 内边距 {spacing.md} {spacing.xl}` |
| `nav-link` | `文字色 {colors.ink} · 排版 {typography.body-sm}` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 边框色 {colors.primary} · 排版 {typography.button-md} · 圆角 {rounded.pill} · 内边距 {spacing.xs} {spacing.md}` |
| `button-outline-on-dark` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.button-md} · 圆角 {rounded.pill} · 内边距 {spacing.sm} {spacing.lg}` |
| `button-outline-sm` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.button-md} · 圆角 {rounded.pill} · 内边距 {spacing.xs} {spacing.md}` |
| `text-input` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 {spacing.md} {spacing.lg}` |
| `card-content` | `背景色 {colors.canvas-card} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 {spacing.xl}` |
| `card-feature-product` | `背景色 {colors.canvas-card} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 {spacing.xl}` |
| `hero-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-xl} · 内边距 {spacing.4xl} {spacing.xl}` |
| `content-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-md} · 内边距 {spacing.4xl} {spacing.xl}` |
| `eyebrow-mono` | `文字色 {colors.ink} · 排版 {typography.caption-mono}` |
| `divider-hairline` | `边框色 {colors.hairline}` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-sm} · 内边距 {spacing.3xl} {spacing.xl}` |
| `ex-pricing-tier` | `description Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface. · 背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.sm} · 内边距 {spacing.xl}` |
| `ex-pricing-tier-featured` | `description Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode). · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.sm} · 内边距 {spacing.xl}` |
| `ex-product-selector` | `description What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery). · 背景色 {colors.canvas-soft} · 圆角 {rounded.sm} · 内边距 {spacing.xl}` |
| `ex-cart-drawer` | `description Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart). · 背景色 {colors.canvas} · 圆角 {rounded.sm} · 内边距 {spacing.xl} · item-divider {colors.hairline}` |
| `ex-app-shell-row` | `description Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.sm} · 内边距 {spacing.md} {spacing.lg}` |
| `ex-data-table-cell` | `description Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm. · headerBackground {colors.canvas-soft} · 表头排版 {typography.caption-mono} · 正文排版 {typography.body-sm} · cellPadding {spacing.md} {spacing.lg} · rowBorder {colors.hairline}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside. · 背景色 {colors.canvas-soft} · 圆角 {rounded.sm} · 内边距 {spacing.xl}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as feature-card with elevated shadow. · 背景色 {colors.canvas} · 圆角 {rounded.sm} · 内边距 {spacing.xl}` |
| `ex-empty-state-card` | `description Empty-state illustration frame. · 背景色 {colors.canvas-soft} · 圆角 {rounded.sm} · 内边距 {spacing.3xl} · 图注排版 {typography.body-md}` |
| `ex-toast` | `description Toast notification surface — feature-card shape + medium shadow. · 背景色 {colors.canvas} · 圆角 {rounded.sm} · 内边距 {spacing.md} {spacing.lg} · 排版 {typography.body-sm}` |

### 按钮

**`button-primary`** — 极稀有的白色填充胶囊形按钮（仅用于单个注册 CTA）。
- 背景 `{colors.primary}` 白色，文字 `{colors.on-primary}` 接近黑色，1 px 实心白色边框，标签 `{typography.button-md}`，内边距 `{spacing.xs} {spacing.md}`，形状 `{rounded.pill}` 9999 px。

**`button-outline-on-dark`** — 标准的白色边框胶囊按钮，用于所有非主操作按钮。
- 背景 `{colors.canvas}`（实际为透明 — `rgba(0,0,0,0)`），文字 `{colors.ink}` 白色，1 px 实线 `{colors.hairline}` 边框（运行时为半透明白色），相同字体、内边距比例和形状。

**`button-outline-sm`** — 用于卡片群组操作按钮的较小边框胶囊按钮。
- 与 `button-outline-on-dark` 相同，但内边距更紧凑 `{spacing.xs} {spacing.md}`。

### 卡片与容器

**`card-content`** — 默认内容卡片。
- 背景 `{colors.canvas-card}`（`#191919`），文字 `{colors.ink}`，1 px 实线 `{colors.hairline}` 边框，内边距 `{spacing.xl}`，形状 `{rounded.sm}` 8 px。

**`card-feature-product`** — 产品功能卡片（Grok / Voice / API）。
- 与 `card-content` 相同的外观。包含 SVG 图示 + 标题 + 正文 + 边框胶囊操作按钮。

### 输入与表单

**`text-input`** — 深色背景下的标准文本输入框。
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，1 px 实线 `{colors.hairline}`，正文使用 `{typography.body-md}`，内边距 `{spacing.md} {spacing.lg}`，形状 `{rounded.sm}` 8 px。

### 导航

**`nav-bar`** — 固定在顶部的导航栏。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.md} {spacing.xl}`

**`nav-link`** — 导航栏内的链接项。
- 文字 `{colors.ink}`，使用字体 `{typography.body-sm}`。

**`footer`** — 页脚区域
- 背景 `{colors.canvas}`，文字 `{colors.body}`，内边距 `{spacing.3xl} {spacing.xl}`。正文使用 `{typography.body-sm}`

### 标志性组件

**`hero-band`** — 深色首屏，带有大幅展示标题。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.4xl} {spacing.xl}`。标题使用 `{typography.display-xl}`（96 px 字重 400，字距 `-2.4 px`）。

**`content-band`** — 标准内容区块。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.4xl} {spacing.xl}`。区块标题使用 `{typography.display-md}`，前面带有 `{typography.caption-mono}` 大写 GeistMono 轮廓文字。

**`eyebrow-mono`** — 每个章节标题上方的全大写字距调整 GeistMono 标签。
- 文字 `{colors.ink}`，使用 `{typography.caption-mono}` 字体。品牌标志性标签风格。

**`divider-hairline`** — 各章节板块之间的 1 px 分隔线。
- 1 px 实线 `{colors.hairline}`。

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

> **中文导读**　应用到研究发布时，保持“黑白大尺度科技风”的视觉层次。用于复杂后台前，先复核信息密度与主操作的可见性。

### 做
- 仅保留 `{colors.canvas}` (`#0a0a0a`) 作为页面背景色。品牌仅使用深色画布。
- 将首屏标题使用 `{typography.display-xl}` Universal Sans 字重 400，字距 `-2.4 px`。精准性即品牌声音。
- 所有交互元素均使用 `{rounded.pill}` 9999 px 的描边。胶囊形是品牌特征。
- 将 Universal Sans（句子小写）与 GeistMono 全大写（眉线、标签、指标计数）搭配使用。
- 使用白色半透明边框用于轮廓按钮——品牌从不为轮廓胶囊使用实心白色边框。

### 不做
- 不引入浅色模式对应版本。xAI 仅使用深色画布。
- 不对展示标题加粗。字重 400 是整个层级体系。
- 不广泛使用填充按钮。品牌几乎只使用轮廓胶囊；唯一例外是单个“注册”白色填充胶囊。
- 不在卡片上添加阴影。细线边框承载层级感。
- 不用通用几何无衬线字体替代 Universal Sans，且不调整字间距。负字距是品牌的一部分。

## 设计词元原值

```yaml
---
version: alpha
name: xAI-Inspired-design-analysis
description: An inspired interpretation of xAI's design language — Elon Musk's frontier-AI company whose web surface is a strict near-black canvas broken only by white pill outlines, occasional warm sunset / dusk gradient accents, a custom geometric sans (Universal Sans) for display, and an uppercase tracked monospace caption face; the whole system reads as engineered-cosmic, unmarketed.

colors:
  primary: "#ffffff"
  on-primary: "#0a0a0a"
  ink: "#ffffff"
  ink-hover: "#fafaf7"
  body: "#dadbdf"
  body-mid: "#7d8187"
  mute: "#7d8187"
  hairline: "#212327"
  canvas: "#0a0a0a"
  canvas-soft: "#1a1c20"
  canvas-card: "#191919"
  canvas-mid: "#363a3f"
  accent-sunset: "#ff7a17"
  accent-sunset-soft: "#ffc285"
  accent-dusk: "#7c3aed"
  accent-twilight: "#c4b5fd"
  accent-breeze: "#a0c3ec"
  accent-midnight: "#0d1726"

typography:
  display-xl:
    fontFamily: universalSans, Inter, system-ui, -apple-system, sans-serif
    fontSize: 96px
    fontWeight: 400
    lineHeight: 96px
    letterSpacing: -2.4px
  display-lg:
    fontFamily: universalSans, Inter, system-ui, sans-serif
    fontSize: 72px
    fontWeight: 400
    lineHeight: 72px
    letterSpacing: -1.8px
  display-md:
    fontFamily: universalSans, Inter, system-ui, sans-serif
    fontSize: 48px
    fontWeight: 400
    lineHeight: 48px
    letterSpacing: -1.2px
  display-sm:
    fontFamily: universalSans, Inter, system-ui, sans-serif
    fontSize: 32px
    fontWeight: 400
    lineHeight: 36px
    letterSpacing: -0.6px
  display-xs:
    fontFamily: universalSans, Inter, system-ui, sans-serif
    fontSize: 20px
    fontWeight: 400
    lineHeight: 28px
  body-lg:
    fontFamily: universalSans, Inter, system-ui, sans-serif
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28px
  body-md:
    fontFamily: universalSans, Inter, system-ui, sans-serif
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  body-sm:
    fontFamily: universalSans, Inter, system-ui, sans-serif
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  caption-mono:
    fontFamily: GeistMono, ui-monospace, SFMono-Regular, Menlo, Monaco, monospace
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 1.4px
  caption-mono-sm:
    fontFamily: GeistMono, ui-monospace, SFMono-Regular, Menlo, monospace
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
    letterSpacing: 1.2px
  button-md:
    fontFamily: universalSans, Inter, system-ui, sans-serif
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px

rounded:
  none: 0px
  sm: 8px
  pill: 9999px
  full: 9999px

spacing:
  xxs: 2px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  2xl: 32px
  3xl: 48px
  4xl: 64px

components:
  nav-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    padding: "{spacing.md} {spacing.xl}"
  nav-link:
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    borderColor: "{colors.primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.pill}"
    padding: "{spacing.xs} {spacing.md}"
  button-outline-on-dark:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.button-md}"
    rounded: "{rounded.pill}"
    padding: "{spacing.sm} {spacing.lg}"
  button-outline-sm:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.button-md}"
    rounded: "{rounded.pill}"
    padding: "{spacing.xs} {spacing.md}"
  text-input:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md} {spacing.lg}"
  card-content:
    backgroundColor: "{colors.canvas-card}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xl}"
  card-feature-product:
    backgroundColor: "{colors.canvas-card}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xl}"
  hero-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-xl}"
    padding: "{spacing.4xl} {spacing.xl}"
  content-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-md}"
    padding: "{spacing.4xl} {spacing.xl}"
  eyebrow-mono:
    textColor: "{colors.ink}"
    typography: "{typography.caption-mono}"
  divider-hairline:
    borderColor: "{colors.hairline}"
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
    rounded: "{rounded.sm}"
    padding: "{spacing.xl}"
  ex-pricing-tier-featured:
    description: "Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode)."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xl}"
  ex-product-selector:
    description: "What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery)."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xl}"
  ex-cart-drawer:
    description: "Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart)."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xl}"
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
    headerTypography: "{typography.caption-mono}"
    bodyTypography: "{typography.body-sm}"
    cellPadding: "{spacing.md} {spacing.lg}"
    rowBorder: "{colors.hairline}"
  ex-auth-form-card:
    description: "Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xl}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as feature-card with elevated shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xl}"
  ex-empty-state-card:
    description: "Empty-state illustration frame."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.sm}"
    padding: "{spacing.3xl}"
    captionTypography: "{typography.body-md}"
  ex-toast:
    description: "Toast notification surface — feature-card shape + medium shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md} {spacing.lg}"
    typography: "{typography.body-sm}"

---
```
