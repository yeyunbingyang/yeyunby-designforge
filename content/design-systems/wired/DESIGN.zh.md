# WIRED · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　报刊式分栏与墨蓝链接组织长篇报道，用衬线正文和黑色报头明确阅读层级。

Wired 是康泰纳旗下旗舰科技类杂志品牌——而网页界面坚决不装扮成 SaaS 营销平台。页面清晰体现其编辑产品属性：白色画布，品牌专属的严格黑色字标，采用品牌私有的 `WiredDisplay`（一种高对比度、细长、笔画紧凑的衬线字体，字号为 64 px），以及堆叠的图文卡片，呈现出印刷杂志网格在屏幕上的自然延伸。页面中无氛围渐变，无装饰性铬色，无色相强调色——品牌除黑白二色之外，唯一使用颜色是长篇文章中内联正文链接所采用的微小 `{colors.link}`（`#057dbc`）。

字体承载整个品牌身份。系统包含三个字体族：`WiredDisplay`（专有高对比度衬线字体）用于首屏主视觉和板块标题；`BreveText`（人文主义衬线字体）用于长文本正文和作者署名；`Apercu`（人文主义无衬线字体）用于元数据、图注、标题标签和按钮。字体搭配达到编辑级水准：衬线字体用于叙事内容，无衬线字体用于导航和结构标签。

按钮为方形。品牌在整个 UI 中统一使用 `{rounded.none}` 0 px 圆角——订阅邮件、登录表单、“阅读更多”主操作按钮均呈现为锐利的矩形。唯一圆形的形状是用于社交分享功能的 `button-icon-circular`。界面中没有软阴影效果；品牌在需要层级表现时使用极细边框。

**关键特性：**
- 严格的黑白二元搭配，除内联链接蓝色 `{colors.link}` 外，不使用任何彩色强调色。品牌视觉呈现如同印刷杂志。
- 三面字体系统——`WiredDisplay` 衬线字体用于展示，`BreveText` 衬线字体用于正文，`Apercu` 无衬线字体用于元数据和按钮。
- 方形按钮（`{rounded.none}`）——品牌从未在交互元素上做圆角软化处理。
- 杂志风格的故事网格：顶部为大型特稿卡片，随后是两栏并列的次要内容，再以下方带作者署名的故事行垂直堆叠，行间以 `{colors.hairline}` 1 px 分隔线分隔。
- 品牌独有的标志性装饰元素是 **标题栏带** —— 一条细黑条，中央对齐品牌标志，无其他装饰。
- 接近黑色的 `{colors.ink}` (`#000000`) 底部栏，无图形，仅包含文本列和品牌标志重复出现。

## 配色

> **中文导读**　先看主色 `#000000`，再对照以下色值在背景、文字和操作中的分工。`primary`（#000000）、`on-primary`（#ffffff）、`ink`（#000000）、`ink-soft`（#1a1a1a）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#000000` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `ink` | `#000000` | `文字与图形` |
| `ink-soft` | `#1a1a1a` | `文字与图形` |
| `body` | `#757575` | `正文` |
| `hairline` | `#e0e0e0` | `细边线` |
| `canvas` | `#ffffff` | `画布` |
| `canvas-soft` | `#f5f5f5` | `画布` |
| `link` | `#057dbc` | `链接` |

### 品牌与强调色
- **墨黑** (`{colors.primary}` — `#000000`)：品牌唯一的“强调色”。用于品牌标志、标题、CTA按钮及底部区域填充。纯黑，永不软化。

### 界面底色
- **画布** (`{colors.canvas}` — `#ffffff`)：页面的默认背景色。
- **画布浅灰** (`{colors.canvas-soft}` — `#f5f5f5`)：罕见的色调，用于评论区背景及搜索结果行悬停状态（不用于主页面节奏）。
- **细线** (`{colors.hairline}` — `#e0e0e0`)：故事行之间的 1 px 分隔线。品牌唯一的“线条”。

### 文字
- **墨色** (`{colors.ink}` — `#000000`)：BreveText 中的每一个标题、每一段正文。
- **墨色浅灰** (`{colors.ink-soft}` — `#1a1a1a`)：接近黑色的变体，用于图注强调或底部链接突出。
- **正文** (`{colors.body}` — `#757575`)：次要元数据 —— 作者署名、时间戳、辅助正文行。

### 语义色
品牌在营销界面中仅使用一种内联链接颜色，不设独立的错误/成功/警告色系。表单页面中的验证提示采用墨黑+正文灰层级。

- **链接** (`{colors.link}` — `#057dbc`): 内联正文链接蓝。仅用于长文正文内容中，绝不用于UI按钮或导航。

## 字体排版

> **中文导读**　标题样张使用 `WiredDisplay, "Times New Roman", Georgia, serif`，字号 `64px`，字重 `400`，行高 `59.52px`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-hero` | `WiredDisplay, "Times New Roman", Georgia, serif` | `64px` | `400` | `59.52px` | `-0.5px` |
| `display-lg` | `WiredDisplay, "Times New Roman", Georgia, serif` | `48px` | `400` | `50.4px` | `-0.4px` |
| `display-md` | `WiredDisplay, "Times New Roman", Georgia, serif` | `32px` | `400` | `35.2px` | `-0.3px` |
| `display-sm` | `WiredDisplay, "Times New Roman", Georgia, serif` | `26px` | `400` | `28.08px` | `未指定` |
| `display-xs` | `Apercu, "Helvetica Neue", Helvetica, Arial, sans-serif` | `20px` | `700` | `24px` | `-0.28px` |
| `body-serif-lg` | `BreveText, Georgia, "Times New Roman", serif` | `19px` | `400` | `27.93px` | `0.108px` |
| `body-serif-md` | `BreveText, Georgia, "Times New Roman", serif` | `16px` | `400` | `24px` | `0.09px` |
| `body-md` | `Apercu, "Helvetica Neue", Helvetica, Arial, sans-serif` | `17px` | `400` | `20px` | `未指定` |
| `body-md-strong` | `Apercu, "Helvetica Neue", Helvetica, Arial, sans-serif` | `17px` | `700` | `22px` | `-0.144px` |
| `body-sm` | `Apercu, "Helvetica Neue", Helvetica, Arial, sans-serif` | `14px` | `400` | `18px` | `0.4px` |
| `body-sm-strong` | `Apercu, "Helvetica Neue", Helvetica, Arial, sans-serif` | `14px` | `700` | `18px` | `0.4px` |
| `byline` | `BreveText, Georgia, "Times New Roman", serif` | `12.73px` | `700` | `28px` | `0.108px` |
| `caption` | `Apercu, "Helvetica Neue", Helvetica, Arial, sans-serif` | `12px` | `400` | `16px` | `未指定` |
| `button-md` | `Apercu, "Helvetica Neue", Helvetica, Arial, sans-serif` | `16px` | `700` | `20px` | `0.3px` |

### 字体族
系统分为三个系列：
1. **WiredDisplay** — 专有的一种高对比度长条窄体衬线字体，专用于显示标题（64 px 首屏主视觉，向下缩放至 26 px 次级显示）。品牌最具辨识度的排版特征。
2. **BreveText** — 专有的人文主义衬线字体，用于长文正文、作者署名及编辑说明。行高为 16 – 19 px，字间距为 1.45 – 1.50，以确保阅读密度舒适。
3. **Apercu** — 一种人文主义无衬线字体，用于导航、按钮标签、分类标题、元数据及说明文字。字重为 400 / 700。

Inter 作为嵌入式工具界面（评论区、账户页面）的第四种备用字体加载，但不会出现在主营销或文章页面中。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-hero}` | 64px | 400 | 59.5px | -0.5px | 封面故事标题。 |
| `{typography.display-lg}` | 48px | 400 | 50.4px | -0.4px | 首屏主视觉标题。|
| `{typography.display-md}` | 32px | 400 | 35.2px | -0.3px | 故事卡片大尺寸变体。|
| `{typography.display-sm}` | 26px | 400 | 28px | 0 | 长文章内部的副标题。|
| `{typography.display-xs}` | 20px | 700 | 24px | -0.28px | 无衬线（Apercu）字体用于分类提示的微标题。|
| `{typography.body-serif-lg}` | 19px | 400 | 27.93px | 0.108px | 文章导语（BreveText）。|
| `{typography.body-serif-md}` | 16px | 400 | 24px | 0.09px | 文章正文（BreveText）。|
| `{typography.body-md}` | 17px | 400 | 20px | 0 | 导航/元数据使用的无衬线正文（Apercu）。|
| `{typography.body-md-strong}` | 17px | 700 | 22px | -0.144px | 加粗无衬线正文。|
| `{typography.body-sm}` | 14px | 400 | 18px | 0.4px | 次级无衬线正文。|
| `{typography.body-sm-strong}` | 14px | 700 | 18px | 0.4px | 加粗副标题/导航链接。|
| `{typography.byline}` | 12.73px | 700 | 28px | 0.108px | 文章作者署名（BreveText）。|
| `{typography.caption}` | 12px | 400 | 16px | 0 | 小字说明、图片说明。|
| `{typography.button-md}` | 16px | 700 | 20px | 0.3px | 按钮标签。|

### 排版原则
- **衬线字体用于叙事，无衬线字体用于结构。** 衬线字体绝不用于按钮标签或导航文本；无衬线字体绝不用于文章正文。
- **显示字重 400** — 专有字体 WiredDisplay 因其默认字重下的细高窄设计而显得优雅，而非通过字重 700+ 实现。
- **作者姓名使用 BreveText 字重 700，行高放松 2.2。** 垂直留白是编辑风格的一部分。

### 关于字体替代方案
三个专有字体没有完全相同的替代品。最佳开源近似方案：
- **WiredDisplay** — *Playfair Display* 字重 400 在大尺寸显示中呈现高对比度的 Didone 风格，但宽度大于品牌自身的高窄比例。
- **BreveText** — *Lora* 或 *Source Serif Pro* 在 16 – 19 px。
- **Apercu** — *Inter* 或 *Manrope* 字重 400 / 700。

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
| `4xl` | `48px` |

### 间距系统
- **基础单位**：4 px。
- **设计令牌**：`{spacing.xxs}` 2 px · `{spacing.xs}` 4 px · `{spacing.sm}` 8 px · `{spacing.md}` 12 px · `{spacing.lg}` 16 px · `{spacing.xl}` 20 px · `{spacing.2xl}` 24 px · `{spacing.3xl}` 32 px · `{spacing.4xl}` 48 px。
- **栏目内边距**：首屏主视觉 / 故事网格在桌面端使用 `{spacing.4xl}` 48 px 上下边距。
- **故事行内边距**：由作者姓名分隔的故事行之间垂直间距为 `{spacing.lg}` 16 px。

### 网格与容器
- 市场内容使用宽容器（最大约 1400 px）。
- 封面故事网格：1 个大主视觉 + 2 列次级故事 + 垂直堆叠。
- 故事行堆叠：全宽单列，带有细线分隔条。

### 响应式策略

#### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 768px | 封面主视觉 64→40 px；所有网格 1 列以上；汉堡菜单导航。 |
| 平板 | 768–1023px | 2 列以上次级故事网格。 |
| 台式机 | ≥ 1024px | 全杂志网格布局。|

#### 触摸目标
主按钮-primary 高度约为 ~44 px（垂直内边距 12 + 行高 20）。在所有宽度下符合 WCAG AAA 标准。

#### 压缩策略
- 导航栏：台式机端为完整链接行 + 订阅 CTA；移动端显示汉堡菜单。
- 杂志网格：首屏主视觉保持全宽；2 及以下设备的次级内容在移动端降级至 1 及以上。
- 文章行：在所有视口尺寸下保持单列布局。

#### 图片行为
- 封面图片：全屏覆盖 16:9 主视觉 / 4:3 次级内容。
- 文章正文中的图片：在文章列内保持全宽。
- 作者头像：位于署名旁的小型圆形裁剪头像。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 级别 0 — 平面 | 无阴影，无边框。 | 默认状态——几乎所有界面底色均处于此层级。|
| 级别 1 — 轻边框 | 1 px 实线 `{colors.hairline}` 边框。 | 文章行分隔线、输入框边框。|
| 级别 2 — 重黑边框 | 2 px 实线 `{colors.ink}` 边框。 | 某些推广活动时刻的订阅 CTA 使用。|

品牌不使用阴影效果，界面对比度与轻边框边框承载全部视觉层级。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`full`（9999px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 所有交互元素——按钮、输入框、卡片——品牌标志性正方形几何结构。|
| `{rounded.full}` | 9999px | 仅圆形图标容器（社交分享、账户头像）。|

### 摄影几何
- 封面故事：16:9 主视觉，边缘到边缘。
- 次级故事卡片：4:3 的缩略图。
- 文章正文图片：原生比例，全列宽度。
- 作者名/头像：圆形 `{rounded.full}` 28 px 截取。

## 组件与状态

> **中文导读**　以 `nav-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“设置深度报道阅读版”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `nav-bar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm-strong} · 内边距 {spacing.md} {spacing.xl}` |
| `nav-link` | `文字色 {colors.ink} · 排版 {typography.body-sm-strong}` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.none} · 内边距 {spacing.md} {spacing.xl}` |
| `button-outline` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.none} · 内边距 {spacing.md} {spacing.xl}` |
| `button-icon-circular` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.full} · 内边距 {spacing.sm}` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.none} · 内边距 {spacing.md} {spacing.lg}` |
| `story-card-large` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-md} · 内边距 {spacing.lg}` |
| `story-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-xs} · 内边距 {spacing.md}` |
| `story-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-md-strong} · 内边距 {spacing.lg} 0` |
| `category-eyebrow` | `文字色 {colors.ink} · 排版 {typography.body-sm-strong}` |
| `byline-row` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.byline}` |
| `hero-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-hero} · 内边距 {spacing.4xl} {spacing.xl}` |
| `masthead-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md-strong} · 内边距 {spacing.md} {spacing.xl}` |
| `hairline-divider` | `边框色 {colors.hairline}` |
| `footer` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.body-sm} · 内边距 {spacing.4xl} {spacing.xl}` |
| `ex-pricing-tier` | `description Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface. · 背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.none} · 内边距 {spacing.lg}` |
| `ex-pricing-tier-featured` | `description Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode). · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.none} · 内边距 {spacing.lg}` |
| `ex-product-selector` | `description What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery). · 背景色 {colors.canvas-soft} · 圆角 {rounded.none} · 内边距 {spacing.lg}` |
| `ex-cart-drawer` | `description Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart). · 背景色 {colors.canvas} · 圆角 {rounded.none} · 内边距 {spacing.lg} · item-divider {colors.hairline}` |
| `ex-app-shell-row` | `description Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.none} · 内边距 {spacing.md} {spacing.lg}` |
| `ex-data-table-cell` | `description Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm. · headerBackground {colors.canvas-soft} · 表头排版 {typography.caption} · 正文排版 {typography.body-sm} · cellPadding {spacing.md} {spacing.lg} · rowBorder {colors.hairline}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside. · 背景色 {colors.canvas-soft} · 圆角 {rounded.none} · 内边距 {spacing.lg}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as feature-card with elevated shadow. · 背景色 {colors.canvas} · 圆角 {rounded.none} · 内边距 {spacing.lg}` |
| `ex-empty-state-card` | `description Empty-state illustration frame. · 背景色 {colors.canvas-soft} · 圆角 {rounded.none} · 内边距 {spacing.3xl} · 图注排版 {typography.body-md}` |
| `ex-toast` | `description Toast notification surface — feature-card shape + medium shadow. · 背景色 {colors.canvas} · 圆角 {rounded.none} · 内边距 {spacing.md} {spacing.lg} · 排版 {typography.body-sm}` |

### 按钮

**`button-primary`** — 方形黑色 CTA。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，标签 `{typography.button-md}`（Apercu 16 px / 700 / 0.3 px 字距），内边距 `{spacing.md} {spacing.xl}`，形状 `{rounded.none}` 0 px。

**`button-outline`** — 白色轮廓 CTA。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线 `{colors.ink}` 边框，相同字体/内边距/形状。

**`button-icon-circular`** — 圆形分享图标按钮。
- 背景 `{colors.canvas}`，墨色图标，形状 `{rounded.full}`。

### 卡片与容器

**`story-card-large`** — 封面故事卡片，带有 `{typography.display-md}` 标题。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.lg}`。无边框——卡片直接位于画布上，图片本身承担内容展示。

**`story-card`** — 次级故事卡片。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.md}`。顶部为图片，下方为无衬线标题 + 正文导语。

**`story-row`** — 带作者名的故事列表行。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线 `{colors.hairline}` 底边框，正文在 `{typography.body-md-strong}`，内边距 `{spacing.lg}` 0。

### 输入与表单

**`text-input`** — 标准文本输入框。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线 `{colors.ink}` 边框，正文在 `{typography.body-md}`，内边距 `{spacing.md} {spacing.lg}`，形状 `{rounded.none}`。

### 导航

**`nav-bar`** — 首屏导航栏，默认为浅色。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.md} {spacing.xl}`。布局：左侧汉堡菜单，中部主标题，右侧订阅链接。

**`nav-link`** — 导航栏内的链接项。
- 文字 `{colors.ink}`，使用 `{typography.body-sm-strong}` 字体（Apercu 14 / 700）。

**`footer`** — 黑色页脚条带。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，内边距 `{spacing.4xl} {spacing.xl}`。正文使用 `{typography.body-sm}`（Apercu 14 / 400）。页脚列标题使用 `{typography.body-sm-strong}`。

### 标志性组件

**`hero-band`** — 白色首屏条带，用于展示封面故事。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.4xl} {spacing.xl}`。封面标题使用 `{typography.display-hero}`（WiredDisplay 64 px）。

**`masthead-band`** — 上方细条带，包含品牌标志。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.md} {spacing.xl}`。品牌标志居中显示，两侧为栏目导航。

**`category-eyebrow`** — 故事标题上方的小型大写分类标签。
- 文字 `{colors.ink}`，使用 `{typography.body-sm-strong}` 字体（Apercu 14 / 700 — 尽管部分活动通过 CSS 使用全大写）。

**`byline-row`** — 文章作者信息条。
- 背景 `{colors.canvas}`，文字 `{colors.body}`，正文使用 `{typography.byline}`（BreveText 12.73 / 700 / 行高 2.2）。包含作者头像、姓名和日期。

**`hairline-divider`** — 故事行之间的 1 px 线。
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

> **中文导读**　应用到深度报道时，保持“报刊分栏墨蓝链接”的视觉层次。用于单品展示前，先复核信息密度与主操作的可见性。

### 做
- 首屏主视觉、所有 CTA 及页脚填充使用 `{colors.primary}` 黑色。品牌就是严格的黑底白字二元组合。
- 首屏标题使用 `{typography.display-hero}`（WiredDisplay 64 px 字重 400）。专有衬线字体是品牌的字体标识。
- 所有按钮和表单输入使用 `{rounded.none}` 0 px 字重。品牌呈现为印刷杂志——方形边角不可更改。
- 配合使用 WiredDisplay（衬线显示字体）、BreveText（衬线正文）和 Apercu（无衬线标签）。三款字体，三类角色。
- 故事行使用 `{colors.hairline}` 1 px 分隔线——品牌唯一的层级提示。

### 不做
- 不引入彩色品牌强调色。链接蓝色仅用于文章内行内正文链接。
- 不圆角按钮边角。品牌从不软化其矩形几何形态。
- 不在卡片上添加柔和的阴影。表面对比度和细线承载层级感。
- 不用通用无衬线字体替代专有衬线字体用于显示。衬线字体是品牌的声音。
- 不将显示字重提升至 400 以上。品牌的优雅体现在字体设计本身，而非粗体字重。

## 设计词元原值

```yaml
---
version: alpha
name: Wired-Inspired-design-analysis
description: An inspired interpretation of Wired's design language — a flagship technology-magazine brand whose surface is a strict editorial duet of stark black wordmark on white canvas, anchored by a tall narrow custom display serif for hero headlines, a humanist serif body face for long-form reading, and a clean sans face for metadata; layout reads like a printed magazine ported to the web with very little marketing chrome.

colors:
  primary: "#000000"
  on-primary: "#ffffff"
  ink: "#000000"
  ink-soft: "#1a1a1a"
  body: "#757575"
  hairline: "#e0e0e0"
  canvas: "#ffffff"
  canvas-soft: "#f5f5f5"
  link: "#057dbc"

typography:
  display-hero:
    fontFamily: WiredDisplay, "Times New Roman", Georgia, serif
    fontSize: 64px
    fontWeight: 400
    lineHeight: 59.52px
    letterSpacing: -0.5px
  display-lg:
    fontFamily: WiredDisplay, "Times New Roman", Georgia, serif
    fontSize: 48px
    fontWeight: 400
    lineHeight: 50.4px
    letterSpacing: -0.4px
  display-md:
    fontFamily: WiredDisplay, "Times New Roman", Georgia, serif
    fontSize: 32px
    fontWeight: 400
    lineHeight: 35.2px
    letterSpacing: -0.3px
  display-sm:
    fontFamily: WiredDisplay, "Times New Roman", Georgia, serif
    fontSize: 26px
    fontWeight: 400
    lineHeight: 28.08px
  display-xs:
    fontFamily: Apercu, "Helvetica Neue", Helvetica, Arial, sans-serif
    fontSize: 20px
    fontWeight: 700
    lineHeight: 24px
    letterSpacing: -0.28px
  body-serif-lg:
    fontFamily: BreveText, Georgia, "Times New Roman", serif
    fontSize: 19px
    fontWeight: 400
    lineHeight: 27.93px
    letterSpacing: 0.108px
  body-serif-md:
    fontFamily: BreveText, Georgia, "Times New Roman", serif
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0.09px
  body-md:
    fontFamily: Apercu, "Helvetica Neue", Helvetica, Arial, sans-serif
    fontSize: 17px
    fontWeight: 400
    lineHeight: 20px
  body-md-strong:
    fontFamily: Apercu, "Helvetica Neue", Helvetica, Arial, sans-serif
    fontSize: 17px
    fontWeight: 700
    lineHeight: 22px
    letterSpacing: -0.144px
  body-sm:
    fontFamily: Apercu, "Helvetica Neue", Helvetica, Arial, sans-serif
    fontSize: 14px
    fontWeight: 400
    lineHeight: 18px
    letterSpacing: 0.4px
  body-sm-strong:
    fontFamily: Apercu, "Helvetica Neue", Helvetica, Arial, sans-serif
    fontSize: 14px
    fontWeight: 700
    lineHeight: 18px
    letterSpacing: 0.4px
  byline:
    fontFamily: BreveText, Georgia, "Times New Roman", serif
    fontSize: 12.73px
    fontWeight: 700
    lineHeight: 28px
    letterSpacing: 0.108px
  caption:
    fontFamily: Apercu, "Helvetica Neue", Helvetica, Arial, sans-serif
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
  button-md:
    fontFamily: Apercu, "Helvetica Neue", Helvetica, Arial, sans-serif
    fontSize: 16px
    fontWeight: 700
    lineHeight: 20px
    letterSpacing: 0.3px

rounded:
  none: 0px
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
  4xl: 48px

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
    rounded: "{rounded.none}"
    padding: "{spacing.md} {spacing.xl}"
  button-outline:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.none}"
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
    rounded: "{rounded.none}"
    padding: "{spacing.md} {spacing.lg}"
  story-card-large:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-md}"
    padding: "{spacing.lg}"
  story-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-xs}"
    padding: "{spacing.md}"
  story-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-md-strong}"
    padding: "{spacing.lg} 0"
  category-eyebrow:
    textColor: "{colors.ink}"
    typography: "{typography.body-sm-strong}"
  byline-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.byline}"
  hero-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-hero}"
    padding: "{spacing.4xl} {spacing.xl}"
  masthead-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md-strong}"
    padding: "{spacing.md} {spacing.xl}"
  hairline-divider:
    borderColor: "{colors.hairline}"
  footer:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-sm}"
    padding: "{spacing.4xl} {spacing.xl}"

  # ─── Examples (illustrative) — auto-derived; resolve any TO_FILL markers below ───
  ex-pricing-tier:
    description: "Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface."
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.none}"
    padding: "{spacing.lg}"
  ex-pricing-tier-featured:
    description: "Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode)."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.none}"
    padding: "{spacing.lg}"
  ex-product-selector:
    description: "What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery)."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.none}"
    padding: "{spacing.lg}"
  ex-cart-drawer:
    description: "Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart)."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.none}"
    padding: "{spacing.lg}"
    item-divider: "{colors.hairline}"
  ex-app-shell-row:
    description: "Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator."
    backgroundColor: "{colors.canvas}"
    activeIndicator: "{colors.primary}"
    rounded: "{rounded.none}"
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
    rounded: "{rounded.none}"
    padding: "{spacing.lg}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as feature-card with elevated shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.none}"
    padding: "{spacing.lg}"
  ex-empty-state-card:
    description: "Empty-state illustration frame."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.none}"
    padding: "{spacing.3xl}"
    captionTypography: "{typography.body-md}"
  ex-toast:
    description: "Toast notification surface — feature-card shape + medium shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.none}"
    padding: "{spacing.md} {spacing.lg}"
    typography: "{typography.body-sm}"

---
```
