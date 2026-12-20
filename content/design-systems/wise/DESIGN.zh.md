# Wise · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　鼠尾草绿提供柔和背景，亮绿色标出换算操作。费用与到账数值拆行显示。

Wise——全球汇款品牌——以单一标志性配色展现其品牌身份：鲜明的青绿色 `{colors.primary}` (`#9fe870`) 作为主操作按钮和品牌强调色，置于一片浅鼠尾草色调背景 `{colors.canvas-soft}` (`#e8ebe6`) 上，该背景贯穿首屏主视觉区域，搭配近黑色墨色 `{colors.ink}` (`#0e0f0c`) ，并融入品牌底层橄榄色带来的温暖感。该品牌看起来更像一本沉静的北欧杂志，而非银行——留白充足，卡片设计圆润，且在首屏标题中采用异常厚重的无衬线字体，字重 900，承载所有主标题内容。

显示字体是第二重要的视觉表达。专有 `Wise Sans` 字体族在首屏标题中以字重 900 呈现，字号从 64 px 延伸至最大首屏标题的 126 px。品牌将 Wise Sans 900 与 Inter 字体以字重 600 配合用于次级标题展示——粗重专有字体与 Inter 的中性风格形成鲜明对比，建立起独特层级：Wise Sans 用于品牌关键时刻，Inter 用于其余内容。

卡片均采用胶囊圆角设计 — `{rounded.xl}` 24 px 是品牌的标志性卡片圆角。按钮也采用相同的 24 px 胶囊矩形形状。品牌从未在UI元素上使用锐角；视觉的柔和感是品牌亲和型金融科技语气的一部分。

**关键特性：**
- 一个单色青绿色CTA强调色 `{colors.primary}` (`#9fe870`) — 品牌的通用主要操作色。不使用第二强调色。
- 双面显示字体 — Wise Sans（自有字体，字重 900，首屏尺寸）+ Inter（字重 600，次级显示尺寸）。对比度构成了品牌字体叙事。
- `{rounded.xl}` 24 px 是卡片和按钮的标准圆角。宽裕、亲和。
- 桑绿色调画布 `{colors.canvas-soft}` (`#e8ebe6`) 是品牌的首屏底色；白色 `{colors.canvas}` 仅用于桑绿色带内的卡片。
- 完整的语义色系：正向绿色系列、警告黄色系列、负向红色系列 — 每个系列均配有产品内使用的内容/悬停/激活变体并已文档化。
- 首屏上的货币转换卡片 — 品牌的标志性交互组件，包含从/到金额输入框。

## 配色

> **中文导读**　先看主色 `#9fe870`，再对照以下色值在背景、文字和操作中的分工。`primary`（#9fe870）、`on-primary`（#0e0f0c）、`primary-active`（#cdffad）、`primary-neutral`（#c5edab）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#9fe870` | `主要操作` |
| `on-primary` | `#0e0f0c` | `对应背景上的前景色` |
| `primary-active` | `#cdffad` | `主要操作` |
| `primary-neutral` | `#c5edab` | `主要操作` |
| `primary-pale` | `#e2f6d5` | `主要操作` |
| `ink` | `#0e0f0c` | `文字与图形` |
| `ink-deep` | `#163300` | `文字与图形` |
| `body` | `#454745` | `正文` |
| `mute` | `#868685` | `专用色，参照下文` |
| `canvas` | `#ffffff` | `画布` |
| `canvas-soft` | `#e8ebe6` | `画布` |
| `positive` | `#2ead4b` | `专用色，参照下文` |
| `positive-deep` | `#054d28` | `专用色，参照下文` |
| `warning` | `#ffd11a` | `警告` |
| `warning-deep` | `#b86700` | `警告` |
| `warning-content` | `#4a3b1c` | `警告` |
| `negative` | `#d03238` | `专用色，参照下文` |
| `negative-deep` | `#a72027` | `专用色，参照下文` |
| `negative-darkest` | `#a7000d` | `专用色，参照下文` |
| `negative-bg` | `#320707` | `专用色，参照下文` |
| `accent-orange` | `#ffc091` | `强调` |
| `accent-cyan` | `#38c8ff` | `强调` |

### 品牌与强调色
- **Wise Green** (`{colors.primary}` — `#9fe870`)：品牌的通用CTA颜色。每一个主操作按钮、每一个“转账”胶囊按钮、品牌的logo强调色。
- **Wise Green Hover** (`{colors.primary-active}` — `#cdffad`): 活跃状态的浅绿色。
- **Wise Green Neutral** (`{colors.primary-neutral}` — `#c5edab`): 中饱和度的绿色，用作中性活跃填充。
- **Wise Green Pale** (`{colors.primary-pale}` — `#e2f6d5`): 最浅的绿色，用于柔和的表面渐变/徽章背景。

### 界面底色
- **Canvas** (`{colors.canvas}` — `#ffffff`): 卡片内部的纯白色。
- **Canvas Soft** (`{colors.canvas-soft}` — `#e8ebe6`): 萨格色调的页面背景，定义品牌情绪。

### 文字
- **Ink** (`{colors.ink}` — `#0e0f0c`): 接近黑色，带有橄榄色暖调——品牌默认的文本和标题颜色。
- **Ink Deep** (`{colors.ink-deep}` — `#163300`): 深森林绿墨，用于正向状态表面。
- **Body** (`{colors.body}` — `#454745`): 次级正文文本。
- **Mute** (`{colors.mute}` — `#868685`): 最低优先级的文本——副标题、占位符、细小印刷。

### 语义色
- **Positive** (`{colors.positive}` — `#2ead4b`): 成功提示。
- **Positive Deep** (`{colors.positive-deep}` — `#054d28`): 按下后的正向状态。
- **Warning** (`{colors.warning}` — `#ffd11a`): 警告提示。
- **Warning Deep** (`{colors.warning-deep}` — `#b86700`): 按下后的警告状态。
- **Warning Content** (`{colors.warning-content}` — `#4a3b1c`): 警告表面的文本。
- **Negative** (`{colors.negative}` — `#d03238`): 破坏性/错误红色。
- **Negative Deep** (`{colors.negative-deep}` — `#a72027`): 按下的破坏性状态。
- **负最深** (`{colors.negative-darkest}` — `#a7000d`): 最高强调的破坏性文本。
- **负背景** (`{colors.negative-bg}` — `#320707`): 深酒红，用于破坏性提示背景。

### 品牌强调色 — 三级
- **强调橙色** (`{colors.accent-orange}` — `#ffc091`): 明亮的桃色，用于示意图内容/定价卡片内部。
- **强调青色** (`{colors.accent-cyan}` — `#38c8ff`): 明亮的天蓝色，用作三级示意图强调色。

## 字体排版

> **中文导读**　标题样张使用 `Wise Sans, Inter, system-ui, -apple-system, sans-serif`，字号 `126px`，字重 `900`，行高 `107.1px`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-mega` | `Wise Sans, Inter, system-ui, -apple-system, sans-serif` | `126px` | `900` | `107.1px` | `未指定` |
| `display-xxl` | `Wise Sans, Inter, system-ui, sans-serif` | `96px` | `900` | `81.6px` | `未指定` |
| `display-xl` | `Wise Sans, Inter, system-ui, sans-serif` | `64px` | `900` | `54.4px` | `未指定` |
| `display-lg` | `Wise Sans, Inter, system-ui, sans-serif` | `47px` | `400` | `70.5px` | `-0.108px` |
| `display-md` | `Wise Sans, Inter, system-ui, sans-serif` | `40px` | `900` | `34px` | `未指定` |
| `display-sm` | `Inter, system-ui, sans-serif` | `32px` | `600` | `38.4px` | `-0.96px` |
| `display-xs` | `Inter, system-ui, sans-serif` | `24px` | `600` | `31.2px` | `-0.48px` |
| `body-lg` | `Inter, system-ui, sans-serif` | `20px` | `400` | `30px` | `未指定` |
| `body-md` | `Inter, system-ui, sans-serif` | `16px` | `400` | `24px` | `未指定` |
| `body-md-strong` | `Inter, system-ui, sans-serif` | `16px` | `600` | `24px` | `未指定` |
| `body-sm` | `Inter, system-ui, sans-serif` | `14px` | `400` | `20px` | `未指定` |
| `body-sm-strong` | `Inter, system-ui, sans-serif` | `14px` | `600` | `20px` | `未指定` |
| `caption` | `Inter, system-ui, sans-serif` | `12px` | `400` | `16px` | `未指定` |
| `button-md` | `Inter, system-ui, sans-serif` | `16px` | `600` | `24px` | `未指定` |

### 字体族
两种字体构成系统层级：
1. **Wise Sans** — 自研几何无衬线字体，采用异常厚重的字重 900，用于所有首屏主视觉。该字体是品牌的排版标志。始终为字重 900，在营销界面中绝不更轻。
2. **Inter** — 用于次级展示（字重 600）、正文内容和表单标签。内置 `font-feature-settings: "calt"` 以支持上下文变体。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-mega}` | 126px | 900 | 107.1px | 0 | 首屏主视觉在最大尺度下。 |
| `{typography.display-xxl}` | 96px | 900 | 81.6px | 0 | 次首屏尺度。 |
| `{typography.display-xl}` | 64px | 900 | 54.4px | 0 | 标准首屏标题。 |
| `{typography.display-lg}` | 47px | 400 | 70.5px | -0.108px | 较轻的次级展示。 |
| `{typography.display-md}` | 40px | 900 | 34px | 0 | 小节/卡片标题。 |
| `{typography.display-sm}` | 32px | 600 | 38.4px | -0.96px | 由 Inter 渲染的小节标题。 |
| `{typography.display-xs}` | 24px | 600 | 31.2px | -0.48px | 次级小节展示。 |
| `{typography.body-lg}` | 20px | 400 | 30px | 0 | 首屏主视觉段落。|
| `{typography.body-md}` | 16px | 400 | 24px | 0 | 默认正文。|
| `{typography.body-md-strong}` | 16px | 600 | 24px | 0 | 加粗的行内正文。|
| `{typography.body-sm}` | 14px | 400 | 20px | 0 | 次要正文。|
| `{typography.body-sm-strong}` | 14px | 600 | 20px | 0 | 加粗的副标题/导航链接。|
| `{typography.caption}` | 12px | 400 | 16px | 0 | 细体说明文字。|
| `{typography.button-md}` | 16px | 600 | 24px | 0 | 按钮标签。|

### 排版原则
- **首屏区使用字重 900，其余部分使用字重 600。** 品牌的显示上限为全黑字重；所有低于该字重的均为粗体。
- **Wise Sans 用于品牌语调，Inter 用于实用性。** 严格的角色分离。

### 关于字体替代方案
Wise Sans 为专有字体。开源替代方案：
- **显示** — *Inter* 字重 900 或 *Manrope* 字重 800 / 900 营造出几何上的厚重感。*Geist* 字重 800 是可接受的备选方案。
- **副显示 + 正文** — *Inter* 是品牌的实际第二字体。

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

### 间距系统
- **基础单位**：4 px。
- **图标**：`{spacing.xxs}` 2 px · `{spacing.xs}` 4 px · `{spacing.sm}` 8 px · `{spacing.md}` 12 px · `{spacing.lg}` 16 px · `{spacing.xl}` 24 px · `{spacing.2xl}` 32 px · `{spacing.3xl}` 48 px。
- **区块内边距**：桌面端区块顶部和底部使用 `{spacing.3xl}` 48 px。
- **卡片内部**：卡片内边距为 `{spacing.xl}` 24 px。

### 网格与容器
- 广告容器间距设置为约 1200 px。
- 首屏：桌面端采用分栏布局（标题在左，货币转换卡片在右）；移动端采用堆叠布局。
- 功能网格：桌面端 2 列及以上 / 3 列及以上。

### 响应式策略

#### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 768px | 首屏主视觉堆叠；转换卡片位于标题下方且全宽；网格布局 1 列。|
| 平板 | 768–1023px | 网格布局 2 列。|
| 台式机 | ≥ 1024px | 首屏主视觉分栏；全宽网格布局。|

#### 触摸目标
按钮高度为 ~48 px（垂直内边距 12 + 行高 24）。所有宽度下均符合 WCAG AAA 标准。

#### 图片行为
摄影元素较少；品牌更偏好在卡片中使用示意性 SVG 图形和产品效果图。国家旗帜缩略图出现在货币行内。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 级别 0 — 平面 | 无阴影，无边框。| 默认状态。|
| 级别 1 — 暗色细线 | 1 px 实线 `{colors.ink}` 边框。| 三级轮廓按钮、表单输入框。|
| 级别 2 — 软卡片 | 隐式级别 0 的白色卡片置于 sage 背景上——表面对比度即为层级感。| sage 首屏主视觉带上的卡片。|

品牌通过底色对比（`{colors.canvas-soft}` 背景与 `{colors.canvas}` 卡片）作为主要的层级提示。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`sm`（8px）、`md`（12px）、`lg`（16px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `sm` | `8px` |
| `md` | `12px` |
| `lg` | `16px` |
| `xl` | `24px` |
| `pill` | `9999px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 全屏带状区域。|
| `{rounded.sm}` | 8px | 行内胶囊按钮、小徽章。|
| `{rounded.md}` | 12px | 表单输入框、更小的 chrome。|
| `{rounded.lg}` | 16px | 中等尺寸卡片。|
| `{rounded.xl}` | 24px | 品牌标准按钮与卡片的圆角。|
| `{rounded.pill}` | 9999px | 状态胶囊按钮和全圆角强调色。|
| `{rounded.full}` | 9999px | 圆形图标容器。|

## 组件与状态

> **中文导读**　以 `nav-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“比较两种换算方向”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `nav-bar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm-strong} · 内边距 {spacing.md} {spacing.xl}` |
| `nav-link` | `文字色 {colors.ink} · 排版 {typography.body-sm-strong}` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.xl} · 内边距 {spacing.md} {spacing.xl}` |
| `button-secondary` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.xl} · 内边距 {spacing.md} {spacing.xl}` |
| `button-tertiary` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.xl} · 内边距 {spacing.md} {spacing.xl}` |
| `button-icon-circular` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.full} · 内边距 {spacing.sm}` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.md} {spacing.lg}` |
| `card-content` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 {spacing.xl}` |
| `card-feature-sage` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 {spacing.xl}` |
| `card-feature-green` | `背景色 {colors.primary-pale} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 {spacing.xl}` |
| `card-feature-dark` | `背景色 {colors.ink} · 文字色 {colors.primary} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 {spacing.xl}` |
| `hero-band` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.display-mega} · 内边距 {spacing.3xl} {spacing.xl}` |
| `hero-band-dark` | `背景色 {colors.ink} · 文字色 {colors.primary} · 排版 {typography.display-mega} · 内边距 {spacing.3xl} {spacing.xl}` |
| `content-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-md} · 内边距 {spacing.3xl} {spacing.xl}` |
| `currency-converter-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 {spacing.xl}` |
| `badge-positive` | `背景色 {colors.primary-pale} · 文字色 {colors.positive-deep} · 排版 {typography.body-sm-strong} · 圆角 {rounded.pill} · 内边距 {spacing.xs} {spacing.md}` |
| `badge-negative` | `背景色 {colors.negative-bg} · 文字色 {colors.on-primary} · 排版 {typography.body-sm-strong} · 圆角 {rounded.pill} · 内边距 {spacing.xs} {spacing.md}` |
| `footer` | `背景色 {colors.ink} · 文字色 {colors.canvas-soft} · 排版 {typography.body-sm} · 内边距 {spacing.3xl} {spacing.xl}` |
| `ex-pricing-tier` | `description Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface. · 背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 边框色 {colors.mute} · 圆角 {rounded.xl} · 内边距 {spacing.xl}` |
| `ex-pricing-tier-featured` | `description Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode). · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.xl} · 内边距 {spacing.xl}` |
| `ex-product-selector` | `description What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery). · 背景色 {colors.canvas-soft} · 圆角 {rounded.xl} · 内边距 {spacing.xl}` |
| `ex-cart-drawer` | `description Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart). · 背景色 {colors.canvas} · 圆角 {rounded.xl} · 内边距 {spacing.xl} · item-divider {colors.canvas-soft}` |
| `ex-app-shell-row` | `description Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.sm} · 内边距 {spacing.md} {spacing.lg}` |
| `ex-data-table-cell` | `description Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm. · headerBackground {colors.canvas-soft} · 表头排版 {typography.caption} · 正文排版 {typography.body-sm} · cellPadding {spacing.md} {spacing.lg} · rowBorder {colors.canvas-soft}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside. · 背景色 {colors.canvas-soft} · 圆角 {rounded.xl} · 内边距 {spacing.xl}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as feature-card with elevated shadow. · 背景色 {colors.canvas} · 圆角 {rounded.xl} · 内边距 {spacing.xl}` |
| `ex-empty-state-card` | `description Empty-state illustration frame. · 背景色 {colors.canvas-soft} · 圆角 {rounded.xl} · 内边距 {spacing.3xl} · 图注排版 {typography.body-md}` |
| `ex-toast` | `description Toast notification surface — feature-card shape + medium shadow. · 背景色 {colors.canvas} · 圆角 {rounded.xl} · 内边距 {spacing.md} {spacing.lg} · 排版 {typography.body-sm}` |

### 按钮

**`button-primary`** — 绿色的主操作胶囊按钮。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，标签 `{typography.button-md}`，内边距 `{spacing.md} {spacing.xl}`，形状 `{rounded.xl}` 24 px。

**`button-secondary`** — 淡 sage 色的次级样式。
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，相同字体 / 内边距 / 形状。

**`button-tertiary`** — 白色轮廓的三级样式。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线 `{colors.ink}` 边框，相同字体/内边距/形状。

**`button-icon-circular`** — 圆形图标按钮。
- 背景 `{colors.canvas}`，墨色图标，形状 `{rounded.full}`。

### 卡片与容器

**`card-content`** — 默认白色卡片。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.xl}`，形状 `{rounded.xl}`。无边框，置于 sage 背景上。

**`card-feature-sage`** — 淡 sage 色的特性卡片。
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，内边距 `{spacing.xl}`，形状 `{rounded.xl}`。

**`card-feature-green`** — 柔绿色调的特性卡片。
- 背景 `{colors.primary-pale}`，文字 `{colors.ink}`，内边距 `{spacing.xl}`，形状 `{rounded.xl}`。

**`card-feature-dark`** — 绿色文字的深色卡片（极性反转）。
- 背景 `{colors.ink}`，文字 `{colors.primary}`（智慧绿色！），内边距 `{spacing.xl}`，形状 `{rounded.xl}`。用于促销场景。

**`currency-converter-card`** — 品牌标志性交互组件。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线 `{colors.ink}` 边框，内边距 `{spacing.xl}`，形状 `{rounded.xl}`。包含从/到金额输入框 + 货币选择器。

### 输入与表单

**`text-input`** — 标准文本输入框。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线 `{colors.ink}` 边框，正文使用 `{typography.body-md}`，内边距 `{spacing.md} {spacing.lg}`，形状 `{rounded.md}`。

### 导航

**`nav-bar`** — 固定在顶部的导航栏。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.md} {spacing.xl}`

**`nav-link`** — 导航栏内的链接项。
- 文字 `{colors.ink}`，使用 `{typography.body-sm-strong}` 字体。

**`footer`** — 黑色底部栏。
- 背景 `{colors.ink}`，文字 `{colors.canvas-soft}`，内边距 `{spacing.3xl} {spacing.xl}`。正文使用 `{typography.body-sm}`。

### 标志性组件

**`hero-band`** — 首屏主视觉带。
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，内边距 `{spacing.3xl} {spacing.xl}`。标题使用 `{typography.display-mega}`（Wise Sans 字重 900）。

**`hero-band-dark`** — 反向极性暗色主视觉。
- 背景 `{colors.ink}`，文字 `{colors.primary}`（近黑色背景上的智慧绿色标题！），相同内边距 / 缩放。

**`content-band`** — 随后出现的白色内容带。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.3xl} {spacing.xl}`。小节标题使用 `{typography.display-md}`。

**`badge-positive`** — 正向状态胶囊。
- 背景 `{colors.primary-pale}`，文字 `{colors.positive-deep}`，正文使用 `{typography.body-sm-strong}`，内边距 `{spacing.xs} {spacing.md}`，形状 `{rounded.pill}`。

**`badge-negative`** — 负向状态胶囊。
- 背景 `{colors.negative-bg}`，文字为白色，正文使用 `{typography.body-sm-strong}`，内边距 `{spacing.xs} {spacing.md}`，形状 `{rounded.pill}`。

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

> **中文导读**　应用到跨境支付时，保持“鼠尾草底亮绿操作”的视觉层次。用于深夜影音前，先复核信息密度与主操作的可见性。

### 做
- 每个主操作按钮保留 `{colors.primary}` 智慧绿色。青绿色胶囊是品牌的转化标志。
- 首屏标题使用 `{typography.display-mega}` / `{typography.display-xl}` Wise Sans 字重 900。绝不更轻。
- 按钮和卡片使用 `{rounded.xl}` 24 px。 generous 圆角是品牌亲和力的标志。
- 页面底色循环使用 `{colors.canvas-soft}` 智慧画布 → `{colors.canvas}` 白色卡片。底色对比体现层级。
- 使用完整的语义色系（正向 / 警告 / 负向）用于产品内状态展示——绝不将智慧绿色作为成功指示，因为它本身就是品牌 CTA。

### 不做
- 不引入第二个品牌强调色。Wise Green 是唯一的身份色。
- 不将首屏文字使用 700 或更轻的字重。品牌的显示字重是 900。
- 不将CTA设计为尖角矩形。24 px 的胶囊形状是不可更改的。
- 不将绿色CTA搭配绿色背景。品牌始终将Wise Green置于中性背景上（sage / white / ink）。
- 不用通用几何无衬线字体替代Wise Sans进行首屏文字排版——专有字体本身就是品牌的声调。

## 设计词元原值

```yaml
---
version: alpha
name: Wise-Inspired-design-analysis
description: An inspired interpretation of Wise's design language — a global money-transfer brand whose surface combines an unusually heavy near-black display sans (weight 900 at 64–126 px) with a vivid lime-green brand accent, sage-tinted surface neutrals, and rounded white cards on a pale green-tinted canvas; the whole system reads more like a Scandinavian fintech magazine than a bank.

colors:
  primary: "#9fe870"
  on-primary: "#0e0f0c"
  primary-active: "#cdffad"
  primary-neutral: "#c5edab"
  primary-pale: "#e2f6d5"
  ink: "#0e0f0c"
  ink-deep: "#163300"
  body: "#454745"
  mute: "#868685"
  canvas: "#ffffff"
  canvas-soft: "#e8ebe6"
  positive: "#2ead4b"
  positive-deep: "#054d28"
  warning: "#ffd11a"
  warning-deep: "#b86700"
  warning-content: "#4a3b1c"
  negative: "#d03238"
  negative-deep: "#a72027"
  negative-darkest: "#a7000d"
  negative-bg: "#320707"
  accent-orange: "#ffc091"
  accent-cyan: "#38c8ff"

typography:
  display-mega:
    fontFamily: Wise Sans, Inter, system-ui, -apple-system, sans-serif
    fontSize: 126px
    fontWeight: 900
    lineHeight: 107.1px
  display-xxl:
    fontFamily: Wise Sans, Inter, system-ui, sans-serif
    fontSize: 96px
    fontWeight: 900
    lineHeight: 81.6px
  display-xl:
    fontFamily: Wise Sans, Inter, system-ui, sans-serif
    fontSize: 64px
    fontWeight: 900
    lineHeight: 54.4px
  display-lg:
    fontFamily: Wise Sans, Inter, system-ui, sans-serif
    fontSize: 47px
    fontWeight: 400
    lineHeight: 70.5px
    letterSpacing: -0.108px
  display-md:
    fontFamily: Wise Sans, Inter, system-ui, sans-serif
    fontSize: 40px
    fontWeight: 900
    lineHeight: 34px
  display-sm:
    fontFamily: Inter, system-ui, sans-serif
    fontSize: 32px
    fontWeight: 600
    lineHeight: 38.4px
    letterSpacing: -0.96px
  display-xs:
    fontFamily: Inter, system-ui, sans-serif
    fontSize: 24px
    fontWeight: 600
    lineHeight: 31.2px
    letterSpacing: -0.48px
  body-lg:
    fontFamily: Inter, system-ui, sans-serif
    fontSize: 20px
    fontWeight: 400
    lineHeight: 30px
  body-md:
    fontFamily: Inter, system-ui, sans-serif
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  body-md-strong:
    fontFamily: Inter, system-ui, sans-serif
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  body-sm:
    fontFamily: Inter, system-ui, sans-serif
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  body-sm-strong:
    fontFamily: Inter, system-ui, sans-serif
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
  caption:
    fontFamily: Inter, system-ui, sans-serif
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
  button-md:
    fontFamily: Inter, system-ui, sans-serif
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px

rounded:
  none: 0px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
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

components:
  nav-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm-strong}"
    padding: "{spacing.md} {spacing.xl}"
  nav-link:
    textColor: "{colors.ink}"
    typography: "{typography.body-sm-strong}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.xl}"
    padding: "{spacing.md} {spacing.xl}"
  button-secondary:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.xl}"
    padding: "{spacing.md} {spacing.xl}"
  button-tertiary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.xl}"
    padding: "{spacing.md} {spacing.xl}"
  button-icon-circular:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    padding: "{spacing.sm}"
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.md} {spacing.lg}"
  card-content:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xl}"
  card-feature-sage:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xl}"
  card-feature-green:
    backgroundColor: "{colors.primary-pale}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xl}"
  card-feature-dark:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xl}"
  hero-band:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.display-mega}"
    padding: "{spacing.3xl} {spacing.xl}"
  hero-band-dark:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.primary}"
    typography: "{typography.display-mega}"
    padding: "{spacing.3xl} {spacing.xl}"
  content-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-md}"
    padding: "{spacing.3xl} {spacing.xl}"
  currency-converter-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xl}"
  badge-positive:
    backgroundColor: "{colors.primary-pale}"
    textColor: "{colors.positive-deep}"
    typography: "{typography.body-sm-strong}"
    rounded: "{rounded.pill}"
    padding: "{spacing.xs} {spacing.md}"
  badge-negative:
    backgroundColor: "{colors.negative-bg}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-sm-strong}"
    rounded: "{rounded.pill}"
    padding: "{spacing.xs} {spacing.md}"
  footer:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.canvas-soft}"
    typography: "{typography.body-sm}"
    padding: "{spacing.3xl} {spacing.xl}"

  # ─── Examples (illustrative) — auto-derived; resolve any TO_FILL markers below ───
  ex-pricing-tier:
    description: "Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface."
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    borderColor: "{colors.mute}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xl}"
  ex-pricing-tier-featured:
    description: "Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode)."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xl}"
  ex-product-selector:
    description: "What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery)."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xl}"
  ex-cart-drawer:
    description: "Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart)."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xl}"
    item-divider: "{colors.canvas-soft}"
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
    rowBorder: "{colors.canvas-soft}"
  ex-auth-form-card:
    description: "Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xl}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as feature-card with elevated shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xl}"
  ex-empty-state-card:
    description: "Empty-state illustration frame."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.xl}"
    padding: "{spacing.3xl}"
    captionTypography: "{typography.body-md}"
  ex-toast:
    description: "Toast notification surface — feature-card shape + medium shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xl}"
    padding: "{spacing.md} {spacing.lg}"
    typography: "{typography.body-sm}"

---
```
