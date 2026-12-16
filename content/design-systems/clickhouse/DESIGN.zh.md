# ClickHouse · 设计规范

**中文导读与初译**　按主题对应英文主稿。技术字面量、表格和难以确认的段落保留英文。译文待人工校订。

## 概览

> **中文导读**　在黑色终端中用酸黄色标出查询动作。语句和结果采用等宽列，方便对照。



**中文初译与保留英文 · 待复核**

ClickHouse's marketing surface is the highest-contrast interface in the database / data-platform category. The base atmosphere is **near-pure black canvas** (`{colors.canvas}` — #0a0a0a) with **electric yellow** (`{colors.primary}` — #faff69) as the singular brand voltage. The yellow handles every primary CTA, every stat-callout number, every "GET STARTED" badge — used scarcely on individual elements but generously on full-bleed yellow CTA cards. White typography in confident weight-700 sans-serif anchors the editorial body.

The yellow + black pairing is what makes ClickHouse instantly recognizable. Where Snowflake uses cool blue gradients and Databricks uses red + slate, ClickHouse leans hard into one electric yellow that does all the brand work. Code blocks, terminal output, and product UI fragments embed directly in dark `{colors.surface-card}` (#1a1a1a) cards across every page.

Type voice runs **Inter** at confident weights — 700 for display headlines (with negative letter-spacing -1 to -2.5px), 600 for sub-titles and buttons, 400 for body. The system has no display-serif counter-voice; everything is one geometric humanist sans, scaled and weighted for hierarchy.

**关键特征 :**
- Near-pure black canvas (`{colors.canvas}` — #0a0a0a) with white type. The system has no light-mode marketing surface.
- Electric yellow primary (`{colors.primary}` — #faff69). Used on primary CTAs, large stat-callout numbers ("2.8k+", "74k+"), and full-bleed yellow CTA bands.
- Inter at weight 700 for display, weight 600 for sub-titles + buttons, weight 400 for body. No serif counterpoint.
- Dark surface cards (`{colors.surface-card}` — #1a1a1a) for feature cards, code windows, and product mockups. Cards barely lighter than canvas — color-block contrast is subtle.
- 代码块渲染到 JetBrains Mono 内 `{colors.surface-card}`. SQL语法高亮于哑音蓝 / 黄色/ 灰色.
- Stat numbers in yellow + sans-700 + huge size carry the credibility moment ("779+", "2.8k+", "47k+" community / contributor / star counts).
- Border radius is hierarchical: `{rounded.md}` (8px) for buttons, `{rounded.lg}` (12px) for content cards. No pill except in tag badges.
- 节奏 `{spacing.section}` (96px),主要编辑乐队之间.

## 配色

> **中文导读**　先看主色 `#faff69`，再对照以下色值在背景、文字和操作中的分工。`primary`（#faff69）、`primary-active`（#e6eb52）、`primary-disabled`（#3a3a1f）、`ink`（#ffffff）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#faff69` | `主要操作` |
| `primary-active` | `#e6eb52` | `主要操作` |
| `primary-disabled` | `#3a3a1f` | `主要操作` |
| `ink` | `#ffffff` | `文字与图形` |
| `body` | `#cccccc` | `正文` |
| `body-strong` | `#e6e6e6` | `正文` |
| `muted` | `#888888` | `次要信息` |
| `muted-soft` | `#5a5a5a` | `次要信息` |
| `hairline` | `#2a2a2a` | `细边线` |
| `hairline-strong` | `#3a3a3a` | `细边线` |
| `canvas` | `#0a0a0a` | `画布` |
| `surface-soft` | `#121212` | `界面表面` |
| `surface-card` | `#1a1a1a` | `界面表面` |
| `surface-elevated` | `#242424` | `界面表面` |
| `surface-yellow-band` | `#faff69` | `界面表面` |
| `on-primary` | `#0a0a0a` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-yellow` | `#0a0a0a` | `对应背景上的前景色` |
| `accent-emerald` | `#22c55e` | `强调` |
| `accent-rose` | `#ef4444` | `强调` |
| `accent-blue` | `#3b82f6` | `强调` |
| `success` | `#22c55e` | `成功` |
| `warning` | `#f59e0b` | `警告` |
| `error` | `#ef4444` | `错误` |

**中文初译与保留英文 · 待复核**

### 品牌色与强调色
- **Primary (Electric Yellow)** (`{colors.primary}` — #faff69): The signature brand color. All primary CTA backgrounds, large stat-callout numbers, full-bleed yellow CTA cards. The yellow is the brand.
- **初等活动** (`{colors.primary-active}` — #e6eb52:按/悬浮-darker变种.
- **初级残疾人** (`{colors.primary-disabled}` — #3a3a1f: 暗页面底色上不饱和的暗黄.

### 界面表面
- **页面底色** (`{colors.canvas}` — #0a0a0a:默认的页层,近纯黑色.
- **表面软** (`{colors.surface-soft}` — #121212: 区划器,极软的带状锡.
- **表面卡片** (`{colors.surface-card}` — #1a1a1a:特色卡,代码窗口,产品模型,定价等级卡.
- **地面升华** (`{colors.surface-elevated}` — #242424: 更大的暗卡内嵌牌.
- **表面黄色带** (`{colors.surface-yellow-band}` — #faff69:黄色的CTA卡/乐队填充——与主打相同六分.
- **细边线** (`{colors.hairline}` — #2a2a2a): 1px 边框在卡片上。
- **发条坚固** (`{colors.hairline-strong}` — #3a3a3a: 输入的重力分解器强调和强调.

### 文字颜色
- **墨水/ 暗色时** (`{colors.on-dark}` — #ffffff:所有头条和主文本.
- **体质** (`{colors.body}` — #cccccc: 默认的运行文本颜色.
- **Body Strong** (`{colors.body-strong}` — #e6e6e6): Emphasized paragraphs.
- **静音** (`{colors.muted}` — #888888:页脚链接,标题,面包屑.
- **静音软体** (`{colors.muted-soft}` — #5a5a5a:第三版文本——精细印刷.
- **小学/黄色** (`{colors.on-primary}` / `{colors.on-yellow}` — #0a0a0a:黄色CTAs和黄色CTA乐队上的黑色文字,高孔纹黄色+黑色组合是品牌动作信号.

### 语义 / 调值
- **香美翡翠** (`{colors.accent-emerald}` — #22c55e:成功状态 产品UI中的"主动"状态指标.
- **玫瑰红** (`{colors.accent-rose}` — #ef4444:错误表示,"下"指标.
- **蓝天** (`{colors.accent-blue}` — #3b82f6: Info状态,代码语法突出显示.

## 字体排版

> **中文导读**　标题样张使用 `Inter, sans-serif`，字号 `72px`，字重 `700`，行高 `1.05`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `Inter, sans-serif` | `72px` | `700` | `1.05` | `-2.5px` |
| `display-lg` | `Inter, sans-serif` | `56px` | `700` | `1.1` | `-2px` |
| `display-md` | `Inter, sans-serif` | `40px` | `700` | `1.15` | `-1.5px` |
| `display-sm` | `Inter, sans-serif` | `32px` | `700` | `1.2` | `-1px` |
| `title-lg` | `Inter, sans-serif` | `24px` | `700` | `1.3` | `-0.3px` |
| `title-md` | `Inter, sans-serif` | `18px` | `600` | `1.4` | `0` |
| `title-sm` | `Inter, sans-serif` | `16px` | `600` | `1.4` | `0` |
| `stat-display` | `Inter, sans-serif` | `56px` | `700` | `1.0` | `-1.5px` |
| `body-md` | `Inter, sans-serif` | `16px` | `400` | `1.55` | `0` |
| `body-sm` | `Inter, sans-serif` | `14px` | `400` | `1.55` | `0` |
| `caption` | `Inter, sans-serif` | `13px` | `500` | `1.4` | `0` |
| `caption-uppercase` | `Inter, sans-serif` | `12px` | `600` | `1.4` | `1.5px` |
| `code` | `JetBrains Mono, ui-monospace, monospace` | `14px` | `400` | `1.55` | `0` |
| `button` | `Inter, sans-serif` | `14px` | `600` | `1` | `0` |
| `nav-link` | `Inter, sans-serif` | `14px` | `500` | `1.4` | `0` |

**中文初译与保留英文 · 待复核**

### 字体族
系统运行 **Inter** 显示、身体、导航、按钮、标题。 **JetBrains Mono** 操作代码块。倒数堆栈走 `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif`.

单一家庭办法是经过深思熟虑的: Inter 字重 700 + 600 + 400 涵盖整个等级,不需要 serif 或显示反声音。 Inter 以自信的胆量 ClickHouse 精确的,工程化的感觉 匹配数据库的性能第一定位。

### 字号层级

| Token | Size | Weight | Line Height | Letter Spacing | Use |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 72px | 700 | 1.05 | -2.5px | Homepage h1 ("The leading database for AI") |
| `{typography.display-lg}` | 56px | 700 | 1.1 | -2px | Section heads |
| `{typography.display-md}` | 40px | 700 | 1.15 | -1.5px | Sub-section heads, CTA-band heads |
| `{typography.display-sm}` | 32px | 700 | 1.2 | -1px | Card titles, pricing tier prices |
| `{typography.title-lg}` | 24px | 700 | 1.3 | -0.3px | Pricing plan names, larger feature titles |
| `{typography.title-md}` | 18px | 600 | 1.4 | 0 | Card titles, intro paragraphs |
| `{typography.title-sm}` | 16px | 600 | 1.4 | 0 | Small card titles, list labels |
| `{typography.stat-display}` | 56px | 700 | 1.0 | -1.5px | Stat callouts ("779+", "47k+") — ALWAYS yellow |
| `{typography.body-md}` | 16px | 400 | 1.55 | 0 | Default running-text |
| `{typography.body-sm}` | 14px | 400 | 1.55 | 0 | Footer body, fine-print |
| `{typography.caption}` | 13px | 500 | 1.4 | 0 | Badge labels, captions |
| `{typography.caption-uppercase}` | 12px | 600 | 1.4 | 1.5px | Section labels, "NEW" badges |
| `{typography.code}` | 14px | 400 | 1.55 | 0 | Code blocks — JetBrains Mono |
| `{typography.button}` | 14px | 600 | 1.0 | 0 | Standard button labels |
| `{typography.nav-link}` | 14px | 500 | 1.4 | 0 | Top-nav menu items |

### 原则
Display weights stay at 700 across all sizes. Negative letter-spacing (-1 to -2.5px) is essential — Inter at weight 700 without negative tracking reads as too wide / Apple-marketing. The tightened tracking gives ClickHouse the precise, engineered feel.

身体和标签保持字重 400 / 500 / 600. 等级制建立在大小+字重的基础上,而不是建立在家庭对比上。

### 替代字体
Inter 的开源和文件选择。 **索恩语** 是一种商业上的近似选择,如果获得许可的话。 **Geist** 也是现代的另一种选择。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（4px）、`xs`（8px）、`sm`（12px）、`md`（16px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `4px` |
| `xs` | `8px` |
| `sm` | `12px` |
| `md` | `16px` |
| `lg` | `24px` |
| `xl` | `32px` |
| `xxl` | `48px` |
| `section` | `96px` |

**中文初译与保留英文 · 待复核**

### 间距系统
- **基部单位:** 4px.
- **脚本 :** `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 24px · `{spacing.xl}` 32px · `{spacing.xxl}` 48px · `{spacing.section}` 96px.
- **科 科 padding:** `{spacing.section}` (96px)在主要乐队之间.
- **Card internal padding:** `{spacing.xl}` (32px) for feature cards, pricing tiers; `{spacing.lg}` (24px) for code-window cards and event cards.

### 网格与容器
- **最大内容 width:** ~1280px centered.
- **Editorial body:** Single 12-column grid; hero often uses 7/5 split (h1 left, code mockup right).
- **Feature card grids:** 3-up at desktop, 2-up at tablet, 1-up at mobile.
- **定价 grid:** 3-4 up at desktop, 1-up at mobile.

### 留白规则
ClickHouse 使用密集,略压缩的白空间,适合开发者工具品牌——宽宏大量,可以读取编辑,紧凑,可以感受到"工程级"而不是"营销-软". Section hythm at 96px 标准;卡片内部粘贴保留在 32px 用于特性卡。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。



**中文初译与保留英文 · 待复核**

| Level | Treatment | Use |
|---|---|---|
| Flat | No shadow, no border | Body sections, top nav, hero |
| Soft hairline | 1px `{colors.hairline}` border | Code-window cards, content cards |
| Surface card | `{colors.surface-card}` background — no shadow | Feature cards, pricing tiers, event cards |
| Yellow band | `{colors.primary}` background — no shadow | Full-bleed yellow CTA cards / bands |

系统使用不放影. 深度来自黑页面底色和黑页面底色之间的对比. `{colors.surface-card}` (一种几乎不轻的比坎瓦斯语调)——对比度是微妙的,比起"外形卡",更像是"工程级的暗面板".

### 装饰性深度
- Code-window cards carry their own internal product chrome — line numbers, syntax highlighting, status bars at the bottom — adding visual density without external shadows.
- 黄黑相对应对CTA的提升工作大都有效.

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（4px）、`sm`（6px）、`md`（8px）、`lg`（12px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `4px` |
| `sm` | `6px` |
| `md` | `8px` |
| `lg` | `12px` |
| `pill` | `9999px` |
| `full` | `9999px` |

**中文初译与保留英文 · 待复核**

### 圆角层级

| Token | Value | Use |
|---|---|---|
| `{rounded.xs}` | 4px | Reserved for badge accents |
| `{rounded.sm}` | 6px | Small inline buttons |
| `{rounded.md}` | 8px | Standard CTA buttons, text inputs |
| `{rounded.lg}` | 12px | Content cards, code-window cards, pricing tiers |
| `{rounded.pill}` | 9999px | Badge pills |
| `{rounded.full}` | 9999px / 50% | Avatars, icon buttons |

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“聚合访问日志”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 12px 20px · 高度 40px` |
| `button-primary-active` | `背景色 {colors.primary-active} · 文字色 {colors.on-primary} · 圆角 {rounded.md}` |
| `button-primary-disabled` | `背景色 {colors.primary-disabled} · 文字色 {colors.muted} · 圆角 {rounded.md}` |
| `button-secondary` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 12px 20px · 高度 40px` |
| `button-text-link` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.button}` |
| `button-icon-circular` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 圆角 {rounded.full} · size 36px` |
| `text-link` | `背景色 transparent · 文字色 {colors.primary} · 排版 {typography.body-md}` |
| `top-nav` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.nav-link} · 高度 64px` |
| `hero-band` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.display-xl} · 内边距 96px` |
| `hero-stat-card` | `背景色 {colors.canvas} · 文字色 {colors.primary} · 排版 {typography.stat-display}` |
| `feature-card-yellow` | `背景色 {colors.surface-yellow-band} · 文字色 {colors.on-yellow} · 排版 {typography.title-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `feature-card-dark` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.title-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `code-window-card` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.code} · 圆角 {rounded.lg} · 内边距 24px` |
| `product-mockup-card` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.title-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `pricing-tier-card` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.title-lg} · 圆角 {rounded.lg} · 内边距 32px` |
| `pricing-tier-card-featured` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.title-lg} · 圆角 {rounded.lg} · 内边距 32px` |
| `stat-callout` | `背景色 transparent · 文字色 {colors.primary} · 排版 {typography.stat-display}` |
| `cta-band-yellow` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.display-md} · 圆角 {rounded.lg} · 内边距 64px` |
| `text-input` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 10px 14px · 高度 40px` |
| `text-input-focused` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 圆角 {rounded.md}` |
| `category-tab` | `背景色 transparent · 文字色 {colors.muted} · 排版 {typography.nav-link} · 圆角 {rounded.md} · 内边距 8px 14px` |
| `category-tab-active` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.nav-link} · 圆角 {rounded.md}` |
| `badge-pill` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.caption} · 圆角 {rounded.pill} · 内边距 4px 12px` |
| `badge-yellow` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.caption-uppercase} · 圆角 {rounded.pill} · 内边距 4px 12px` |
| `events-card` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.title-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `customer-logo-strip` | `背景色 {colors.canvas} · 文字色 {colors.muted} · 排版 {typography.body-md} · 内边距 32px` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.muted} · 排版 {typography.body-sm} · 内边距 64px` |

**中文初译与保留英文 · 待复核**

### 顶端导航

**`top-nav`** — Black nav bar pinned to top. 64px tall, `{colors.canvas}` background. Carries the ClickHouse logo + wordmark at left, primary horizontal menu (Product, Use Cases, Pricing, Resources, Customers) center-left, right-side cluster with "Sign in" + "Get Started" `{component.button-primary}` (yellow). Menu items in `{typography.nav-link}` (Inter 14px / 500).

### 按钮

**`button-primary`** — The signature yellow CTA. Background `{colors.primary}` (#faff69), text `{colors.on-primary}` (black), type `{typography.button}` (Inter 14px / 600), padding 12px × 20px, height 40px, rounded `{rounded.md}` (8px). The yellow + black combination is iconic.

**`button-secondary`** — Dark surface card button. Background `{colors.surface-card}`, text `{colors.on-dark}`, same shape as primary.

**`button-text-link`** ——内置文本按钮,无背景. 用于"签名"和内置链接 CTAs.

**`text-link`** ——内置体链接于 `{colors.primary}` (黄昏) 下划线

**`button-icon-circular`** — 36 × 36 circular 图标按钮。

### 卡片与容器

**`hero-band`** - 黑角首屏与我们一起 7-5 grid: h1 + sub-headline + button row on the left, code-window or product mockup on the right. Vertical padding `{spacing.section}` (96px).

**`hero-stat-card`** ——黄 stat-display 数字(")779+", "47k+"),在页面底色上内置。没有卡片表面——只用黄色文字在 `{typography.stat-display}` (56px / 700).

**`feature-card-yellow`** — Full-bleed yellow card ("Built for every modern data challenge"). Background `{colors.primary}`, text `{colors.on-yellow}` (black), rounded `{rounded.lg}` (12px), padding `{spacing.xl}` (32px). The yellow card IS the visual emphasis.

**`feature-card-dark`** — Standard dark feature card. Background `{colors.surface-card}`, text `{colors.on-dark}`, rounded `{rounded.lg}`, padding `{spacing.xl}` (32px).

**`code-window-card`** — Dark card showing a SQL code block. Background `{colors.surface-card}`, code in JetBrains Mono with syntax highlighting, rounded `{rounded.lg}`, padding `{spacing.lg}` (24px). Often the hero's right-side artifact on developer-focused pages.

**`product-mockup-card`** — Card showing actual ClickHouse product UI (query editor, dashboard, monitoring panel). Same shape as `{component.feature-card-dark}` but with embedded product chrome inside.

**`pricing-tier-card`** ——标准等级卡。背景 `{colors.surface-card}`,四舍五入 `{rounded.lg}`, 编译 `{spacing.xl}` (32px).

**`pricing-tier-card-featured`** - 显示的级翻转到 `{colors.primary}` 黄色的表面是特别的信号

**`stat-callout`** — Inline yellow stat numbers ("779+", "2.8k+", "47k+"). Transparent background, text `{colors.primary}`, type `{typography.stat-display}`. Used as a flat layout block, not a card with surface.

**`events-card`** 使用在/公司/活动上。带有事件标题的暗卡,日期在 `{typography.caption-uppercase}`位置,以及一个CTA,四舍五入 `{rounded.lg}`, 编译 `{spacing.lg}`.

**`customer-logo-strip`** — Horizontal monochrome customer-logo strip. Background `{colors.canvas}`, logos in `{colors.muted}`, vertical padding `{spacing.xl}` (32px).

### 输入框与表单

**`text-input`** — Dark text input. Background `{colors.surface-card}`, text `{colors.on-dark}`, rounded `{rounded.md}` (8px), padding 10px × 14px, height 40px.

**`text-input-focused`** ——边界变厚至 `{colors.primary}` (黄)为强调.

### 标记/ 徽章

**`badge-pill`** — Small dark pill label. Background `{colors.surface-card}`, text `{colors.on-dark}`, type `{typography.caption}`, rounded `{rounded.pill}`.

**`badge-yellow`** ——黄丸用于"NEW","GET Started"强调. `{colors.primary}`文本中,请输入 `{colors.on-primary}`类型 `{typography.caption-uppercase}`,四舍五入 `{rounded.pill}`.

### 标签/过滤器

**`category-tab`** + **`category-tab-active`** — Dark tab navigation. Inactive: transparent + muted text. Active: surface-card background + on-dark text. Padding 8px × 14px, rounded `{rounded.md}`.

### 中导/页脚

**`cta-band-yellow`** — A pre-footer "Deploy your way" CTA band. Full yellow fill, black type, rounded `{rounded.lg}`, padding 64px. Carries an h2 in `{typography.display-md}` and a CTA — usually a black-button on the yellow surface.

**`footer`** – 关闭每页的黑色页脚。背景 `{colors.canvas}`文本中,请输入 `{colors.muted}`. 4- 覆盖产品/ 使用案例/ 资源/ 公司的桌面链接列表。 垂直粘贴 64px。该词 ClickHouse 单词标记坐落在顶端 `{colors.on-dark}`.

## 设计建议与禁忌

> **中文导读**　应用到数据库产品时，保持“黑底酸黄技术排版”的视觉层次。用于生活方式杂志前，先复核信息密度与主操作的可见性。



**中文初译与保留英文 · 待复核**

### 建议做法
- 黑页面底色上每页都锁定,黄+黑对接是品牌辨识度.
- Reserve `{colors.primary}` (yellow) for primary CTAs, stat-callout numbers, and full-bleed yellow CTA bands. The yellow's scarcity at the element level + abundance at the band level is what makes it powerful.
- 使用 Inter 字重 700 用于每个显示标题, 以及 -1 改为: -2.5px letter-spacing.
- Show actual SQL code blocks inside `{component.code-window-card}` — ClickHouse is a database; show the query, don't paint marketing illustrations of queries.
- 使用 `{component.stat-callout}` 数字以建立可信度(社区大小、贡献者、性能基准)。黄色统计数字是签名。
- 锁定每个带 `{spacing.section}` (96px) 垂直节奏.

### 应避免的做法
- Don't introduce a second brand color. ClickHouse is monochromatic + yellow.
- 胆子不要超重 700 或使用字重 500 等级取决于大小,而不是字重等级。
- 不得使用黄色作为体文字或者在故意黄牌之外用大表面填充.
- 少用小徽章外的圆形按钮/丸,标准按钮圆角是: 8px (md) (中文(简体) ).
- 连续两段别重复相同的表面模式. 黑帆 – 暗色特征卡 → 黄色CTA卡 → 黑色页面底色 → 黑色 code-window 纸牌。
- Don't replace SQL code mockups with abstract illustrations. The code IS the marketing voltage.
- Don't add hover state styling beyond what the system already encodes.

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。



**中文初译与保留英文 · 待复核**

### 断点

| Name | Width | Key Changes |
|---|---|---|
| Mobile | < 768px | Hamburger nav; hero h1 72→36px; code-window-card stacks below; feature grids 1-up; pricing 1-up |
| Tablet | 768–1024px | Top nav tightens; feature cards 2-up; pricing 2-up |
| Desktop | 1024–1440px | Full top-nav; 3-up feature cards; 3-4 up pricing tiers |
| Wide | > 1440px | Same as desktop with more breathing room; max content 1280px |

### 触控区域
- `{component.button-primary}` at minimum 40 × 40px.
- `{component.button-icon-circular}` at exactly 36 × 36 — slightly under WCAG 44, visually centered.
- `{component.text-input}` 高度为 40px.

### 窄屏布局调整
- 顶级导航崩溃到汉堡 < 768px.
- 首屏们 7-5 网格 → 移动上的单列.
- 特色卡网格减少列而非缩放.
- Code-window 保留牌 font-size; 移动卡片内横向滚动.
- 定价等级卡崩溃 4 → 2 → 1; 突出的黄色保持鲜明。

### 图片适配
- 暗模拟器内的代码块 fixed font-size; 水平滚动在移动上而不是包扎.
- 单色条中的客户标识保留了本地宽度;移动时的行包.

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。



**中文初译与保留英文 · 待复核**

1. 一次关注一个组件。请参考其 YAML 密钥( Q)`{component.code-window-card}`, `{component.pricing-tier-card-featured}`).
2. 现有组成部分的备选案文(第2款)`-active`, `-disabled`, `-focused`)作为单独的条目进行直播.
3. 使用 `{token.refs}` 到处都是,从不内含六分法。
4. 文档永远不要徘徊。 默认和主动状态/ 已显示状态 。
5. 显示标题保留 Inter 700 负数 letter-spacing。身体停留状态 Inter 400.
6. 黄+黑配对是品牌合同,不要用次声调软化.
7. When in doubt about emphasis: bigger Inter 700 before adding color.

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。



**中文初译与保留英文 · 待复核**

- The exact yellow hex (#faff69) was sampled from the screenshot; ClickHouse may publish an official brand color slightly differently.
- Inter weight axis values beyond 400 / 500 / 600 / 700 are not formalized — only the static weights observed are documented.
- 动画和过渡时间(代码打字机效果,STAT计数动画)不在范围.
- 表格验证状态超出 `{component.text-input-focused}` 不被提取。
- 实际 ClickHouse 云产品表面(query capter,监控仪表板,表格浏览器)与营销网站共享一些符号,但添加了许多超出范围的产品专用组件.
- 顾客标志条的准确不透明 / 处理方式不同——哑灰色是大致的.

## 设计词元原值

```yaml
---
version: alpha
name: ClickHouse-design-analysis
description: A high-performance database interface anchored on near-pure black canvas with electric yellow as the brand voltage. White typography in confident sans, yellow CTAs, and yellow-text stat numbers carry the brand voice across every page. Code blocks and product UI fragments embed directly in dark cards. The yellow + black pairing (and yellow used scarcely as accent) is the system's signature — brand identity without atmospheric decoration.

colors:
  primary: "#faff69"
  primary-active: "#e6eb52"
  primary-disabled: "#3a3a1f"
  ink: "#ffffff"
  body: "#cccccc"
  body-strong: "#e6e6e6"
  muted: "#888888"
  muted-soft: "#5a5a5a"
  hairline: "#2a2a2a"
  hairline-strong: "#3a3a3a"
  canvas: "#0a0a0a"
  surface-soft: "#121212"
  surface-card: "#1a1a1a"
  surface-elevated: "#242424"
  surface-yellow-band: "#faff69"
  on-primary: "#0a0a0a"
  on-dark: "#ffffff"
  on-yellow: "#0a0a0a"
  accent-emerald: "#22c55e"
  accent-rose: "#ef4444"
  accent-blue: "#3b82f6"
  success: "#22c55e"
  warning: "#f59e0b"
  error: "#ef4444"

typography:
  display-xl:
    fontFamily: "Inter, sans-serif"
    fontSize: 72px
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: -2.5px
  display-lg:
    fontFamily: "Inter, sans-serif"
    fontSize: 56px
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: -2px
  display-md:
    fontFamily: "Inter, sans-serif"
    fontSize: 40px
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: -1.5px
  display-sm:
    fontFamily: "Inter, sans-serif"
    fontSize: 32px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: -1px
  title-lg:
    fontFamily: "Inter, sans-serif"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: -0.3px
  title-md:
    fontFamily: "Inter, sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  title-sm:
    fontFamily: "Inter, sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  stat-display:
    fontFamily: "Inter, sans-serif"
    fontSize: 56px
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: -1.5px
  body-md:
    fontFamily: "Inter, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: 0
  body-sm:
    fontFamily: "Inter, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: 0
  caption:
    fontFamily: "Inter, sans-serif"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  caption-uppercase:
    fontFamily: "Inter, sans-serif"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 1.5px
  code:
    fontFamily: "JetBrains Mono, ui-monospace, monospace"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: 0
  button:
    fontFamily: "Inter, sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1
    letterSpacing: 0
  nav-link:
    fontFamily: "Inter, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0

rounded:
  xs: 4px
  sm: 6px
  md: 8px
  lg: 12px
  pill: 9999px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  xxl: 48px
  section: 96px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 12px 20px
    height: 40px
  button-primary-active:
    backgroundColor: "{colors.primary-active}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
  button-primary-disabled:
    backgroundColor: "{colors.primary-disabled}"
    textColor: "{colors.muted}"
    rounded: "{rounded.md}"
  button-secondary:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 12px 20px
    height: 40px
  button-text-link:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
  button-icon-circular:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.full}"
    size: 36px
  text-link:
    backgroundColor: transparent
    textColor: "{colors.primary}"
    typography: "{typography.body-md}"
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.nav-link}"
    height: 64px
  hero-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-xl}"
    padding: 96px
  hero-stat-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.stat-display}"
  feature-card-yellow:
    backgroundColor: "{colors.surface-yellow-band}"
    textColor: "{colors.on-yellow}"
    typography: "{typography.title-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  feature-card-dark:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  code-window-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.code}"
    rounded: "{rounded.lg}"
    padding: 24px
  product-mockup-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  pricing-tier-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-lg}"
    rounded: "{rounded.lg}"
    padding: 32px
  pricing-tier-card-featured:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.title-lg}"
    rounded: "{rounded.lg}"
    padding: 32px
  stat-callout:
    backgroundColor: transparent
    textColor: "{colors.primary}"
    typography: "{typography.stat-display}"
  cta-band-yellow:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.display-md}"
    rounded: "{rounded.lg}"
    padding: 64px
  text-input:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 10px 14px
    height: 40px
  text-input-focused:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.md}"
  category-tab:
    backgroundColor: transparent
    textColor: "{colors.muted}"
    typography: "{typography.nav-link}"
    rounded: "{rounded.md}"
    padding: 8px 14px
  category-tab-active:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.nav-link}"
    rounded: "{rounded.md}"
  badge-pill:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.caption}"
    rounded: "{rounded.pill}"
    padding: 4px 12px
  badge-yellow:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption-uppercase}"
    rounded: "{rounded.pill}"
    padding: 4px 12px
  events-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  customer-logo-strip:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.muted}"
    typography: "{typography.body-md}"
    padding: 32px
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.muted}"
    typography: "{typography.body-sm}"
    padding: 64px
---
```
