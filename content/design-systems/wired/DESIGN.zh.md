# WIRED · 设计规范

**中文导读与初译**　按主题对应英文主稿。技术字面量、表格和难以确认的段落保留英文。译文待人工校订。

## 概览

> **中文导读**　报刊式分栏与墨蓝链接组织长篇报道，用衬线正文和黑色报头明确阅读层级。



**中文初译与保留英文 · 待复核**

Wired 页面是编辑产品:白帆画,品牌专有的严格黑字印 `WiredDisplay` (高,窄,高的紧凑) serif 使用时间 64 px),以及堆叠的故事卡片,读作印刷杂志网格,移植到屏幕上. )没有大气梯度,没有装饰性界面框架,没有色调的强调色——该品牌除了黑白二重奏之外的唯一颜色是小的. `{colors.link}` (`#057dbc`)用于长式文章中的内含体链接.

Type carries the entire identity. Three families ladder the system: `WiredDisplay` (the proprietary high-contrast serif) for hero / section headlines; `BreveText` (a humanist serif) for long-form body and bylines; and `Apercu` (a humanist sans) for metadata, captions, eyebrow tags, and buttons. The pairing is editorial-grade: serifs for narrative, sans for navigation and structural labels.

按钮是方形的,品牌使用 `{rounded.none}` 0 px 整个UI的角——通讯签名,登录表格,"多读"的CTA都渲染成尖锐的矩形. circular 形状是 `button-icon-circular` 社会分担的支付费用没有软的滴影;该品牌在必要时使用细边线边界进行提升。

**关键特征 :**
- 严格的黑白二重奏,除了内线连结蓝色外,没有色调 `{colors.link}`品牌读作印刷杂志.
- Three-face typographic system — `WiredDisplay` serif for display, `BreveText` serif for body, `Apercu` sans for metadata and buttons.
- 平方按钮( S)`{rounded.none}`)——品牌在互动元素上从未软化角.
- 杂志式的故事 grid: large feature card at top, two-up secondary, then a vertical stack of bylined story rows separated by `{colors.hairline}` 1 px 分数。
- 品牌唯一标志性的装饰动作是 **桅头乐队** ——一个带有以字签为中心的细黑色条,没有其他装饰.
- A near-black `{colors.ink}` (`#000000`) footer band, no graphics, just text columns and the wordmark repeating.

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

**中文初译与保留英文 · 待复核**

### 品牌色与强调色
- **墨黑笔** (`{colors.primary}` — `#000000`:品牌仅"accent",用于文字标记,头条,CTA,页脚填充,纯黑色,从未软化.

### 界面表面
- **页面底色** (`{colors.canvas}` — `#ffffff`: 默认的页面背景.
- **软画帘** (`{colors.canvas-soft}` — `#f5f5f5`: 用于评论区段背景和搜索结果行悬浮状态的稀有锡(不是主页节奏).
- **细边线** (`{colors.hairline}` — `#e0e0e0`): 1 px 故事行之间的分词,品牌只有"线".

### 文字颜色
- **Ink** (`{colors.ink}` — `#000000`): Every headline, every body paragraph in BreveText.
- **墨水软** (`{colors.ink-soft}` — `#1a1a1a`:一种近黑变体,用于 caption-strong /页脚链接强调.
- **体质** (`{colors.body}` — `#757575`:二级元数据——旁线,时间戳,辅助体线.

### 语义色
The brand operates with one inline link colour and no separate error / success / warning palette in its marketing surface. Validation cues on form pages use the ink black + body grey hierarchy.

- **链接** (`{colors.link}` — `#057dbc`:内置体链接蓝色. 仅使用在长形文章体副本内,从未在UI按钮或导航上使用.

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

**中文初译与保留英文 · 待复核**

### 字体族
三个家庭在系统上排队:
1. **WiredDisplay** ——专有高矮高低的高低相间 serif 专用于显示头条( Q)64 px 中,缩放为 26 px 子Display),该品牌最能识别的打字签名.
2. **BreveText** ——专有的人文主义者. serif 用于长形体、副线和编辑标题。 16 – 19 px line-height 1.45 – 1.50 以适应阅读密度。
3. **Apercu** 用于导航、按钮标签、眉毛、元数据、和标题的人文主义的圣言。 400 / 700.

Inter 被装入为嵌入式工具表面(注释部分,账户页)的第四个倒置面,但不出现在主营销/文章表面。

### 字号层级

| Token | Size | Weight | Line Height | Letter Spacing | Use |
|---|---|---|---|---|---|
| `{typography.display-hero}` | 64px | 400 | 59.5px | -0.5px | Cover-story headline. |
| `{typography.display-lg}` | 48px | 400 | 50.4px | -0.4px | Major section / feature headlines. |
| `{typography.display-md}` | 32px | 400 | 35.2px | -0.3px | Story-card large variant. |
| `{typography.display-sm}` | 26px | 400 | 28px | 0 | Sub-display headings inside long-form articles. |
| `{typography.display-xs}` | 20px | 700 | 24px | -0.28px | Sans (Apercu) display micro-headings for category callouts. |
| `{typography.body-serif-lg}` | 19px | 400 | 27.93px | 0.108px | Lead paragraph of an article (BreveText). |
| `{typography.body-serif-md}` | 16px | 400 | 24px | 0.09px | Default article body (BreveText). |
| `{typography.body-md}` | 17px | 400 | 20px | 0 | Sans body (Apercu) for nav / metadata. |
| `{typography.body-md-strong}` | 17px | 700 | 22px | -0.144px | Bold sans body. |
| `{typography.body-sm}` | 14px | 400 | 18px | 0.4px | Secondary sans body. |
| `{typography.body-sm-strong}` | 14px | 700 | 18px | 0.4px | Bold caption / nav-link. |
| `{typography.byline}` | 12.73px | 700 | 28px | 0.108px | Article byline (BreveText). |
| `{typography.caption}` | 12px | 400 | 16px | 0 | Fine print, image captions. |
| `{typography.button-md}` | 16px | 700 | 20px | 0.3px | Button label. |

### 原则
- **Serif 用于叙事, 用于结构。** 电话 serif 面部从未带有按钮标签或导航文本;面部从未带有文章体。
- **Display weight 400** — the proprietary WiredDisplay reads as elegant by virtue of its thin-tall-narrow design at default weight, not via weight 700+.
- **Bylines use BreveText weight 700 with relaxed line-height 2.2.** The vertical breathing is part of the editorial signature.

### 替代字体
三个专有面孔没有确切的替代品。 最佳开源近似 :
- **WiredDisplay** — *播放集显示* 字重 400 大型显示器大小能捕捉到高孔径的甜酮感,虽然比品牌的高窄比例要大.
- **BreveText** — *洛拉,你好吗?* 或 *来源 Serif 专业版* 时 间 16 – 19 px.
- **Apercu** — *Inter* 或 *曼罗普* 重量 400 / 700.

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

**中文初译与保留英文 · 待复核**

### 间距系统
- **基地单位**: 4 px.
- **脚本**: `{spacing.xxs}` 2 px · `{spacing.xs}` 4 px · `{spacing.sm}` 8 px · `{spacing.md}` 12 px · `{spacing.lg}` 16 px · `{spacing.xl}` 20 px · `{spacing.2xl}` 24 px · `{spacing.3xl}` 32 px · `{spacing.4xl}` 48 px.
- **分区编栏**: 首屏/ 故事网格使用 `{spacing.4xl}` 48 px 桌面上上下下层。
- **故事行编栏**: `{spacing.lg}` 16 px 垂直于旁线故事行之间。

### 网格与容器
- 销售内容使用宽容器(~1400 px 最大(最大)数。
- 封面故事 grid: 1 large hero + 2-up secondary stories + vertical stack.
- Story-row 堆栈:带有细边线分隔器的全宽单列。

### 响应式布局

#### 断点

| Name | Width | Key Changes |
|---|---|---|
| Mobile | < 768px | Cover hero 64→40 px; all grids 1-up; hamburger nav. |
| Tablet | 768–1023px | 2-up secondary story grid. |
| Desktop | ≥ 1024px | Full magazine grid. |

#### 触控区域
Button-primary 使 ~44 px 高( 高)12 垂直粘贴+ 20 。) 。 WCAG AAA , 在所有宽度。

#### 窄屏布局调整
- 导航: 完全链接行 + 订阅 CDA 桌面 。 汉堡 移动 。
- 杂志 grid: hero stays full-width; 2- 上二级滴水到 1- 移动。
- 故事列:在所有的景点停留单列.

#### 图片适配
- Cover images: full-bleed 16:9 hero / 4:3 secondary.
- 文章体影像:文章栏内全线网.
- Author avatars: small inline circular crops next to bylines.

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。



**保留英文原文 · 待复核**

| Level | Treatment | Use |
|---|---|---|
| Level 0 — Flat | No shadow, no border. | Default — almost every surface lives at this level. |
| Level 1 — Hairline | 1 px solid `{colors.hairline}` border. | Story-row dividers, input borders. |
| Level 2 — Heavy Black Border | 2 px solid `{colors.ink}` border. | Subscribe CTA on certain campaign moments. |

The brand uses no drop-shadows. Surface contrast and hairline borders carry all visual hierarchy.

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`full`（9999px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `full` | `9999px` |

**中文初译与保留英文 · 待复核**

### 圆角层级

| Token | Value | Use |
|---|---|---|
| `{rounded.none}` | 0px | Every interactive shape — buttons, inputs, cards. The brand's signature square geometry. |
| `{rounded.full}` | 9999px | Circular icon containers only (social-share, account avatar). |

### 图片形状
- 封面故事: 16:9 首屏,边缘对角。
- 次要故事卡: 4:3 缩略语.
- 文章体象:原生方面,全列宽.
- 字节/ 变形符 : circular `{rounded.full}` 28 px 作物。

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

**中文初译与保留英文 · 待复核**

### 按钮

**`button-primary`** - 方形黑色的CTA(英语:CTA).
- Background `{colors.primary}`, text `{colors.on-primary}`, label `{typography.button-md}` (Apercu 16 px / 700 / 0.3 px tracking), padding `{spacing.md} {spacing.xl}`, shape `{rounded.none}` 0 px.

**`button-outline`** ——白色轮廓CTA.
- Background `{colors.canvas}`, text `{colors.ink}`, 1 px solid `{colors.ink}` border, same typography / padding / shape.

**`button-icon-circular`** - 电话 circular 共享相机按钮。
- Background `{colors.canvas}`, ink icon, shape `{rounded.full}`.

### 卡片与容器

**`story-card-large`** - 封面故事卡与 `{typography.display-md}` 头条.
- Background `{colors.canvas}`, text `{colors.ink}`, padding `{spacing.lg}`. No border — the card lives on the canvas with the photo doing the work.

**`story-card`** ——副故事卡.
- Background `{colors.canvas}`, text `{colors.ink}`, padding `{spacing.md}`. Photo at top, sans display heading + body lead below.

**`story-row`** ——旁线故事列表排行.
- Background `{colors.canvas}`, text `{colors.ink}`, 1 px solid `{colors.hairline}` bottom border, body in `{typography.body-md-strong}`, padding `{spacing.lg}` 0.

### 输入框与表单

**`text-input`** ——标准文本输入.
- Background `{colors.canvas}`, text `{colors.ink}`, 1 px solid `{colors.ink}` border, body in `{typography.body-md}`, padding `{spacing.md} {spacing.lg}`, shape `{rounded.none}`.

### 导航

**`nav-bar`** ——顶部导航,默认为光线.
- Background `{colors.canvas}`, text `{colors.ink}`, padding `{spacing.md} {spacing.xl}`. Layout: hamburger left, masthead centre, Subscribe right.

**`nav-link`** ——在导航内链接项目.
- 文字颜色 `{colors.ink}`,设置在 `{typography.body-sm-strong}` (Apercu 14 / 700).

**`footer`** - 黑色脚步乐队。
- Background `{colors.primary}`, text `{colors.on-primary}`, padding `{spacing.4xl} {spacing.xl}`. Body in `{typography.body-sm}` (Apercu 14 / 400). Footer column eyebrows in `{typography.body-sm-strong}`.

### 标志性组件

**`hero-band`** ——主持封面故事的白首屏乐队.
- Background `{colors.canvas}`, text `{colors.ink}`, padding `{spacing.4xl} {spacing.xl}`. Cover headline in `{typography.display-hero}` (WiredDisplay 64 px).

**`masthead-band`** ——带词标的瘦顶带.
- Background `{colors.canvas}`, text `{colors.ink}`, padding `{spacing.md} {spacing.xl}`. The wordmark sits centred; flanked by section nav.

**`category-eyebrow`** ——故事头条上方的小大写类标签.
- Text `{colors.ink}`, set in `{typography.body-sm-strong}` (Apercu 14 / 700 — though some campaigns use ALL CAPS via CSS).

**`byline-row`** - 文章的旁线条。
- Background `{colors.canvas}`, text `{colors.body}`, body in `{typography.byline}` (BreveText 12.73 / 700 / line-height 2.2). Includes an author avatar + name + date.

**`hairline-divider`** - 电话 1 px 将线线条连接在故事行之间。
- 1 px 固态 `{colors.hairline}`.

### 组合示例

> 以下组合场景由 `scripts/derive-examples-block.mjs` 生成。各 `ex-*` 条目复用品牌基础样式，供 `/preview-design` 和 `/generate-kit` 以统一风格呈现同一套 10 个示例。`TO_FILL` 提示有待核对的基础样式。

**`ex-pricing-tier`**：默认套餐卡，沿用功能卡结构和品牌 canvas-soft 底色。
- 属性 : `backgroundColor`, `textColor`, `borderColor`, `rounded`, `padding`

**`ex-pricing-tier-featured`**：推荐套餐卡。浅色模式中用深底浅字，深色模式中用浅底深字。
- 属性 : `backgroundColor`, `textColor`, `rounded`, `padding`

**`ex-product-selector`**：面向 SaaS / B2B 场景的套餐权益摘要卡。
- 属性 : `backgroundColor`, `rounded`, `padding`

**`ex-cart-drawer`**：SaaS / B2B 订阅摘要，每个附加项单独列出。
- 属性 : `backgroundColor`, `rounded`, `padding`, `item-divider`

**`ex-app-shell-row`**：应用框架示例里的侧栏导航行，以品牌主色标识选中状态。
- 属性 : `backgroundColor`, `activeIndicator`, `rounded`, `padding`

**`ex-data-table-cell`**：数据表格中 th 与 td 的默认样式。表头采用大写等宽字，正文采用 body-sm。
- 属性 : `headerBackground`, `headerTypography`, `bodyTypography`, `cellPadding`, `rowBorder`

**`ex-auth-form-card`**：登录与注册卡，复用功能卡和 text-input。
- 属性 : `backgroundColor`, `rounded`, `padding`

**`ex-modal-card`**：对话框表面，沿用功能卡样式并加浮层投影。
- 属性 : `backgroundColor`, `rounded`, `padding`

**`ex-empty-state-card`**：空状态插图容器。
- 属性 : `backgroundColor`, `rounded`, `padding`, `captionTypography`

**`ex-toast`**：轻提示，沿用功能卡圆角并使用中等投影。
- 属性 : `backgroundColor`, `rounded`, `padding`, `typography`

## 设计建议与禁忌

> **中文导读**　应用到深度报道时，保持“报刊分栏墨蓝链接”的视觉层次。用于单品展示前，先复核信息密度与主操作的可见性。



**中文初译与保留英文 · 待复核**

### 建议做法
- 准备金 `{colors.primary}` 黑色表示字签,每张CTA,和页脚填充,品牌是严格的黑白二重唱.
- Set hero headlines in `{typography.display-hero}` (WiredDisplay 64 px weight 400). The proprietary serif IS the brand's typographic signature.
- 使用 `{rounded.none}` 0 px 。每个按钮和窗体输入。品牌读作印刷杂志——方角是不可谈判的。
- 平对 WiredDisplay (serif 显示)与 BreveText (serif 和(b) 组织事项 Apercu (三指标)三面相,三面相角色.
- 编剧故事行 `{colors.hairline}` 1 px 分牌者——品牌唯一的高调提示.

### 应避免的做法
- Don't introduce a chromatic brand accent. The link blue is reserved for inline body links inside articles only.
- Don't round button corners. The brand never softens its rectangular geometry.
- Don't drop a soft drop-shadow on cards. Surface contrast and hairlines carry elevation.
- Don't substitute the proprietary serif faces with a generic sans for display. The serif voice is the brand.
- 不要再推崇字重 400,品牌的优雅表现在打字机设计中,而非粗字重量.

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
