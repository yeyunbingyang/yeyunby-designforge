# Binance · 设计规范

**中文导读与初译**　按主题对应英文主稿。技术字面量、表格和难以确认的段落保留英文。译文待人工校订。

## 概览

> **中文导读**　在深灰行情表上用金色突出主要操作。涨跌配色同时配上正负号，便于快速扫读。



**中文初译与保留英文 · 待复核**

Binance reads like a financial trading platform that wants to feel both authoritative and energetic. The base atmosphere is **deep near-black canvas** (`{colors.canvas-dark}` — #0b0e11) holding white type and a single, ubiquitous accent: **Binance Yellow** (`{colors.primary}` — #FCD535). That yellow does almost all of the brand's heavy lifting — it carries every primary CTA, every value-claim headline ("FUNDS ARE SAFU"), every "Sign Up" pill, every featured tier indicator, and the wordmark itself. There is no secondary brand color. The system trusts the yellow voltage to do the brand work, and it carries it.

类型运行 Binance习惯 **BinanceNova** (播放+正文)和 **BinancePlex** (数字/财务显示)堆栈. BinanceNova 上面有头条、标题和副本。 BinancePlex 显示在价格计数器、大统计数字(交易量、用户数、奖池)上, 任何数字想要感觉“表型和可靠”的地方。 两种数字都运行在微小的字重上 。 显示大小使用字重 。 600-700 (比典型的营销更激烈,因为交易平台需要数字来浏览) 400.

The product is **multi-theme**: marketing surfaces (homepage, smart-money, futures arena) default to dark, while transactional surfaces (buy crypto, deposit, withdraw) flip to a light theme. The same yellow CTAs and gray-blue hairlines (`{colors.hairline-on-light}` — #eaecef) thread through both — only canvas, surface, and text tones flip. Trading **green** (`{colors.trading-up}` — #0ecb81) and **red** (`{colors.trading-down}` — #f6465d) signal price direction in tables, charts, and price tickers across both modes.

**关键特征 :**
- 单声调 color: `{colors.primary}` (#FCD535) 做所有品牌的电压——主要CTA,首屏头条,品牌标记,徽章. 几乎不为强调而暗色,无处不在交易对话.
- Custom type stack: `BinanceNova` (display + body) and `BinancePlex` (numbers, prices, financial data). Big stat numbers always render in BinancePlex for tabular consistency.
- Multi-theme: marketing pages default dark (`{colors.canvas-dark}`); transactional pages flip light (`{colors.canvas-light}`). Yellow CTAs and trading green/red are shared across both.
- 暗体上的轻脚脚:主页使用 `{colors.surface-soft-light}` (#fafafa),对于脚步者,即使上面的身体是黑暗的——一种故意的反演,视线关闭了页面.
- 交易语义:绿色上下/红色下(`{colors.trading-up}` / `{colors.trading-down}`)价格变化,作为文字颜色而不是徽章背景应用.
- Card surfaces: `{colors.surface-card-dark}` (#1e2329) for elevated cards on dark; `{colors.canvas-light}` for cards on light. No gradient surfaces, no atmospheric backdrops — flat color blocks throughout.
- Border radius is small to medium: `{rounded.md}` (6px) for primary buttons, `{rounded.lg}` (8px) for inputs and content cards, `{rounded.xl}` (12px) for elevated card containers, `{rounded.pill}` for prominent feature CTAs.
- 间距跟随 a 4- 多重比例;主要编辑乐队坐落在 `{spacing.section}` (80px)——由于产品页需要密度更大的布局,因此比典型的仅营销网站略紧.

## 配色

> **中文导读**　先看主色 `#fcd535`，再对照以下色值在背景、文字和操作中的分工。`primary`（#fcd535）、`primary-active`（#f0b90b）、`primary-disabled`（#3a3a1f）、`ink`（#181a20）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#fcd535` | `主要操作` |
| `primary-active` | `#f0b90b` | `主要操作` |
| `primary-disabled` | `#3a3a1f` | `主要操作` |
| `ink` | `#181a20` | `文字与图形` |
| `body` | `#eaecef` | `正文` |
| `body-on-light` | `#181a20` | `正文` |
| `muted` | `#707a8a` | `次要信息` |
| `muted-strong` | `#929aa5` | `次要信息` |
| `hairline-on-light` | `#eaecef` | `细边线` |
| `hairline-on-dark` | `#2b3139` | `细边线` |
| `border-strong` | `#cdd1d6` | `专用色，参照下文` |
| `canvas-light` | `#ffffff` | `画布` |
| `canvas-dark` | `#0b0e11` | `画布` |
| `surface-card-dark` | `#1e2329` | `界面表面` |
| `surface-elevated-dark` | `#2b3139` | `界面表面` |
| `surface-soft-light` | `#fafafa` | `界面表面` |
| `surface-strong-light` | `#f5f5f5` | `界面表面` |
| `on-primary` | `#181a20` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `trading-up` | `#0ecb81` | `专用色，参照下文` |
| `trading-down` | `#f6465d` | `专用色，参照下文` |
| `accent-turquoise` | `#2dbdb6` | `强调` |
| `info` | `#3b82f6` | `专用色，参照下文` |
| `info-ring` | `#3b82f6` | `专用色，参照下文` |

**中文初译与保留英文 · 待复核**

### 品牌色与强调色
- **Binance 黄色** (`{colors.primary}` — #FCD535:单色品牌 用于主CTA背景,词标,品牌诉求头条("FUNDS ARE SAFU"),信任徽章("No.1 交易量),大号统计数字 `{component.stat-callout-card}`,并内置链接。
- **Binance 黄色活动** (`{colors.primary-active}` — #f0b90b:按压/悬浮-达克变种,略多饱和黄色.
- **Binance 黄色已禁用** (`{colors.primary-disabled}` — #3a3a1f: 一种在暗布上对残疾的CTA使用不饱和的暗黄色。
- **Accent Turquoise** (`{colors.accent-turquoise}` — #2dbdb6): A small secondary accent used very sparingly on Smart Money's "Check Now" CTA over dark surfaces. Treat as a single-product accent, not a system color.

### 界面表面

该系统有两个绘制图,用于绘制产品上下文:

**暗模式( 市场化默认值) :**
- **暗色画** (`{colors.canvas-dark}` — #0b0e11:主页楼层. 近黑有微温的色调——永远不纯黑色.
- **表面卡暗** (`{colors.surface-card-dark}` — #1e2329:卡片,导航下垂,暗布之上的二级按钮,市场表.
- **表面升华的黑暗** (`{colors.surface-elevated-dark}` — #2b3139:一个步骤打火机,用于嵌套卡,悬浮导航项目,以及图案背景面板.

**光线模式( 交接方式 ):**
- **光线** (`{colors.canvas-light}` — #ffffff: 交易页面的页面层(购买加密、存款表、账户对话框).
- **表面软光** (`{colors.surface-soft-light}` — #fafafa:页脚表面和残废状态.
- **表面强光** (`{colors.surface-strong-light}` — #f5f5f5: 变形语境中形成输入背景.

### Hairlines & Borders
- **Hairline on Light** (`{colors.hairline-on-light}` — #eaecef): The 1px border tone on light surfaces. Dembrandt's frequency analysis confirms this as the highest-count token (1022 occurrences) — Binance uses hairlines liberally.
- **Hairline on Dark** (`{colors.hairline-on-dark}` — #2b3139): The 1px border tone on dark surfaces. Same hex as `{colors.surface-elevated-dark}` — borders feel like surface steps, not ink lines.
- **边界强势** (`{colors.border-strong}` — #cdd1d6:在残缺的二级按钮上使用较重的边音.

### 文字颜色
- **Ink** (`{colors.ink}` — #181a20): The strongest text on light surfaces. Display headlines on transactional pages.
- **黑暗中的身体** (`{colors.body}` — #eaecef:暗布上的默认运行文本——故意不纯白,略凉.
- **光线正体** (`{colors.body-on-light}` — #181a20:与墨水相同——轻模体文字再利用墨水符.
- **静音** (`{colors.muted}` — #707a8a:页脚链接,面包屑,标题,表列标题。在浅色和暗色页面底色上都工作。
- **静音强力** (`{colors.muted-strong}` — #929aa5: 二级哑音,用于强调标签.
- **小学** (`{colors.on-primary}` — #181a20:黄色主CTAs上的黑文本.
- **黑暗时** (`{colors.on-dark}` — #ffffff:纯白为黑页面底色上高调的片头曲.

### 贸易语义
- **上市交易** (`{colors.trading-up}` — #0ecb81:价格上绿色,在表格、图表和内置勾选箭头中用作文本颜色。绝不作为按钮背景。
- **向下换** (`{colors.trading-down}` — #f6465d: 价格下调红色。 使用规则与 trading-up.

### 信息/ 焦点
- **信息** (`{colors.info}` — #3b82f6: 信息徽章和内含 focus-ring 基座。尾风 `--tw-ring-color` 由Dembrandt浮出水面的符号——用于输入焦点.

## 字体排版

> **中文导读**　标题样张使用 `BinanceNova, -apple-system, BlinkMacSystemFont, sans-serif`，字号 `64px`，字重 `700`，行高 `1.1`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `hero-display` | `BinanceNova, -apple-system, BlinkMacSystemFont, sans-serif` | `64px` | `700` | `1.1` | `-1px` |
| `display-lg` | `BinanceNova, sans-serif` | `48px` | `700` | `1.1` | `-0.5px` |
| `display-md` | `BinanceNova, sans-serif` | `40px` | `600` | `1.15` | `-0.3px` |
| `display-sm` | `BinanceNova, sans-serif` | `32px` | `600` | `1.2` | `0` |
| `title-lg` | `BinanceNova, sans-serif` | `24px` | `600` | `1.3` | `0` |
| `title-md` | `BinanceNova, sans-serif` | `20px` | `600` | `1.35` | `0` |
| `title-sm` | `BinanceNova, sans-serif` | `16px` | `600` | `1.4` | `0` |
| `number-display` | `BinancePlex, BinanceNova, sans-serif` | `40px` | `700` | `1.1` | `-0.3px` |
| `number-md` | `BinancePlex, BinanceNova, sans-serif` | `16px` | `500` | `1.4` | `0` |
| `number-sm` | `BinancePlex, BinanceNova, sans-serif` | `14px` | `500` | `1.4` | `0` |
| `body-md` | `BinanceNova, sans-serif` | `14px` | `400` | `1.5` | `0` |
| `body-sm` | `BinanceNova, sans-serif` | `13px` | `400` | `1.5` | `0` |
| `caption` | `BinanceNova, sans-serif` | `12px` | `500` | `1.4` | `0` |
| `button` | `BinanceNova, sans-serif` | `14px` | `600` | `1` | `0` |
| `nav-link` | `BinanceNova, sans-serif` | `14px` | `500` | `1.4` | `0` |

**中文初译与保留英文 · 待复核**

### 字体族
The system runs **BinanceNova** for display and body, and **BinancePlex** for numerical / financial data. Both are licensed Binance custom typefaces. The fallback stack walks `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif`.

拆分是功能性的,不是装饰性的:
- BinanceNova 编辑类型(标题、段落、按钮标签、导航)
- BinancePlex 表格数字类型(价格、数量、百分比、统计台、奖金池)

混合不是可选的。 BinanceNova 价格计时器将失去交易平台的特性; BinancePlex 一段会觉得冷酷无比

### 字号层级

| Token | Size | Weight | Line Height | Letter Spacing | Use |
|---|---|---|---|---|---|
| `{typography.hero-display}` | 64px | 700 | 1.1 | -1px | Homepage h1 ("316,258,026 USERS TRUST US") |
| `{typography.display-lg}` | 48px | 700 | 1.1 | -0.5px | Brand-claim headlines ("FUNDS ARE SAFU"), prize-pool hero ("Futures Masters Arena") |
| `{typography.display-md}` | 40px | 600 | 1.15 | -0.3px | Section heads on long-scroll pages |
| `{typography.display-sm}` | 32px | 600 | 1.2 | 0 | CTA band headlines ("Secure, Low-Fee Trading on Binance") |
| `{typography.title-lg}` | 24px | 600 | 1.3 | 0 | Sub-section titles |
| `{typography.title-md}` | 20px | 600 | 1.35 | 0 | QR-promo cards, feature card titles |
| `{typography.title-sm}` | 16px | 600 | 1.4 | 0 | Trust badges, FAQ rows, step labels |
| `{typography.number-display}` | 40px | 700 | 1.1 | -0.3px | Big stat numbers (15,000 BTC, $429,423,449) — BinancePlex |
| `{typography.number-md}` | 16px | 500 | 1.4 | 0 | Markets table prices, table cells — BinancePlex |
| `{typography.number-sm}` | 14px | 500 | 1.4 | 0 | Inline prices, %  changes — BinancePlex |
| `{typography.body-md}` | 14px | 400 | 1.5 | 0 | Default running-text — BinanceNova |
| `{typography.body-sm}` | 13px | 400 | 1.5 | 0 | Cookie consent text, footer body |
| `{typography.caption}` | 12px | 500 | 1.4 | 0 | Small meta labels |
| `{typography.button}` | 14px | 600 | 1 | 0 | Standard CTA button labels |
| `{typography.nav-link}` | 14px | 500 | 1.4 | 0 | Top nav menu items |

### 原则
显示大小使用字重 700 ——比大多数营销系统更重。这对交易平台来说是有意义的:数字需要一目了然地阅读,头条需要与图表可视化和密集的数据表竞争。系统不会对图表显示字重有所软化。 400 路边 Airtable 或 Stripe 已经

`{typography.number-display}` and the smaller number variants always use **BinancePlex**, even when surrounding body type uses BinanceNova. Prices, volumes, and stat counters render in BinancePlex regardless of context — it is the system's "trustworthy number" voice.

### 替代字体
If BinanceNova and BinancePlex are unavailable, **Inter** is the closest open-source substitute for BinanceNova and **JetBrains Mono** or **IBM Plex Sans** is the closest substitute for BinancePlex (depending on whether tabular monospace fidelity matters more than humanist proportions). Adjust display headlines down by ~3% in line-height to match BinanceNova's tighter cap height.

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
| `section` | `80px` |

**中文初译与保留英文 · 待复核**

### 间距系统
- **基部单位:** 4px.
- **脚本 :** `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 24px · `{spacing.xl}` 32px · `{spacing.xxl}` 48px · `{spacing.section}` 80px.
- **Section padding (vertical):** `{spacing.section}` (80px) — slightly tighter than airy marketing sites (96px) because Binance pages mix marketing bands with dense product surfaces (markets tables, FAQ accordions).
- **Card internal padding:** `{spacing.lg}` (24px) for content cards and markets tables; `{spacing.xl}` (32px) for QR-promo cards and CTA bands; `{spacing.md}` (16px) for trust badges and table rows.
- **Gutters:** `{spacing.lg}` (24px) between cards in 3-up grids; `{spacing.md}` (16px) inside footer column gutters and dense FAQ lists.

### 网格与容器
- **最大内容 width:** ~1280px centered on marketing pages; ~1440px 以产品表面(市场、智能货币表)为主,其水平密度很重要。
- **编辑式正文：**采用 12-column（十二列）网格。产品页通常按 8/4 划分主面板和侧栏。
- **市场表:** 5-列头(对称/最后价格) 24h 变化/ 24h Volume / Action),首列携带硬币图标+符号对.
- **Footer:** 6-column link list at desktop, wrapping to 2-up at tablet and 1-up on mobile.

### 留白规则
Binance is denser than typical marketing sites — long-scroll pages mix hero bands with markets tables, FAQ accordions, and feature grids without much breathing room between them. The system trusts contrast (yellow vs. dark canvas, green vs. red price cells) to do the visual separation work, not whitespace. Where whitespace appears, it's always uniform — `{spacing.section}` between every major band.

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。



**中文初译与保留英文 · 待复核**

| Level | Treatment | Use |
|---|---|---|
| Flat | No shadow, no border | Body sections, top nav, hero bands, footer |
| Soft hairline | 1px `{colors.hairline-on-dark}` or `{colors.hairline-on-light}` | Inputs, table dividers, FAQ row separators, secondary buttons |
| Card surface | `{colors.surface-card-dark}` background on dark canvas, `{colors.canvas-light}` on light context — no shadow | All elevated cards (markets-table-card, QR-promo-card, feature-photo-card, trust-badges) |
| Subtle drop shadow | Faint shadow visible only when a card sits over imagery | Used sparingly on the buy-crypto-amount-card on transactional pages |
| Focus ring | `0 0 0 2px {colors.info-ring}` at 50% alpha | Input + button keyboard focus state |

高地哲学是 **平面,有颜色块分隔**. Binance 深度来自与“低”的对比。 `{colors.canvas-dark}` 和 `{colors.surface-card-dark}` (a 12- 步态光度跳跃,读作清晰的海拔界限).

### 装饰性深度
- **黄色 → 黑色垂直梯度背景** 未来竞技场首屏: `{colors.primary}` 逐渐消失 `{colors.canvas-dark}`。这是用于产品发射/事件首屏表面的单页处理,而不是全系统的签名。
- **Coin-stack illustrations** flanking large stat blocks (3D rendered crypto coins, trophy icons). These are illustrations, not tokens — treat as content rather than design system surface.

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（2px）、`sm`（4px）、`md`（6px）、`lg`（8px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `2px` |
| `sm` | `4px` |
| `md` | `6px` |
| `lg` | `8px` |
| `xl` | `12px` |
| `pill` | `9999px` |
| `full` | `9999px` |

**中文初译与保留英文 · 待复核**

### 圆角层级

| Token | Value | Use |
|---|---|---|
| `{rounded.xs}` | 2px | Almost no use — reserved for very small badges |
| `{rounded.sm}` | 4px | Small inline buttons (subscribe, trading-up / trading-down inline) |
| `{rounded.md}` | 6px | Standard CTA buttons, primary buttons, primary input fields |
| `{rounded.lg}` | 8px | Search input, content cards, trust badges, sub-cards |
| `{rounded.xl}` | 12px | Elevated card containers (markets-table-card, QR-promo-card, CTA bands) |
| `{rounded.pill}` | 9999px | Prominent feature CTAs ("Sign Up" pill on dark, futures-arena "Join Now") |
| `{rounded.full}` | 9999px / 50% | Coin icons, avatars |

Binance半径等级比典型的营销系统更严格——大多数表面坐落于 6-12px. 胶囊形半径是故意的例外,用来表示"这是一页前动作".

### 摄影和图标
- 硬币图标渲染为 24×24 或 32×32 圆形格言( 通常) 50% 半径在 circular 大纲+硬币内部的品牌颜色).
- 3D制造了硬币堆栈,奖杯插图是带有略微地板阴影的全彩插图——而不是平面图标.
- 照片内容(人用应用部分) `{rounded.xl}` (12px)角,在移动上充血.

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“价格区间提醒”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 12px 24px · 高度 40px` |
| `button-primary-active` | `背景色 {colors.primary-active} · 文字色 {colors.on-primary} · 圆角 {rounded.md}` |
| `button-primary-disabled` | `背景色 {colors.primary-disabled} · 文字色 {colors.muted} · 圆角 {rounded.md}` |
| `button-primary-pill` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 14px 32px` |
| `button-secondary-on-dark` | `背景色 {colors.surface-card-dark} · 文字色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 12px 24px` |
| `button-secondary-on-light` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 12px 24px` |
| `button-tertiary-text` | `背景色 transparent · 文字色 {colors.body} · 排版 {typography.button}` |
| `button-trading-up` | `背景色 {colors.trading-up} · 文字色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.sm} · 内边距 8px 20px` |
| `button-trading-down` | `背景色 {colors.trading-down} · 文字色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.sm} · 内边距 8px 20px` |
| `button-subscribe` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.sm} · 内边距 6px 16px · 高度 28px` |
| `text-link` | `背景色 transparent · 文字色 {colors.primary} · 排版 {typography.body-md}` |
| `top-nav-dark` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 排版 {typography.nav-link} · 高度 64px` |
| `top-nav-light` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.nav-link} · 高度 64px` |
| `hero-band-dark` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 排版 {typography.hero-display} · 内边距 80px` |
| `stat-callout-card` | `背景色 transparent · 文字色 {colors.primary} · 排版 {typography.number-display}` |
| `trust-badge` | `背景色 {colors.surface-card-dark} · 文字色 {colors.on-dark} · 排版 {typography.title-sm} · 圆角 {rounded.lg} · 内边距 16px 20px` |
| `markets-table-card` | `背景色 {colors.surface-card-dark} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 24px` |
| `markets-row` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.number-md} · 内边距 12px 0` |
| `price-up-cell` | `背景色 transparent · 文字色 {colors.trading-up} · 排版 {typography.number-md}` |
| `price-down-cell` | `背景色 transparent · 文字色 {colors.trading-down} · 排版 {typography.number-md}` |
| `search-input-on-dark` | `背景色 {colors.surface-card-dark} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 10px 16px · 高度 40px` |
| `text-input-on-light` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 10px 16px · 高度 40px` |
| `funds-safu-band` | `背景色 {colors.canvas-dark} · 文字色 {colors.primary} · 排版 {typography.display-lg} · 内边距 80px` |
| `feature-photo-card` | `背景色 {colors.surface-card-dark} · 文字色 {colors.on-dark} · 圆角 {rounded.xl}` |
| `qr-promo-card` | `背景色 {colors.surface-card-dark} · 文字色 {colors.on-dark} · 排版 {typography.title-md} · 圆角 {rounded.xl} · 内边距 32px` |
| `faq-row` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.title-sm} · 圆角 {rounded.md} · 内边距 20px 0` |
| `cta-band-dark` | `背景色 {colors.surface-card-dark} · 文字色 {colors.on-dark} · 排版 {typography.display-sm} · 圆角 {rounded.xl} · 内边距 48px` |
| `arena-hero-gradient` | `背景色 {colors.canvas-dark} · 文字色 {colors.primary} · 排版 {typography.display-lg} · 内边距 80px` |
| `cookie-consent-card` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.lg} · 内边距 16px` |
| `buy-crypto-amount-card` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.number-display} · 圆角 {rounded.lg} · 内边距 24px` |
| `steps-card` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.title-sm} · 圆角 {rounded.lg} · 内边距 24px` |
| `price-chart-card` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `conversion-cell` | `背景色 transparent · 文字色 {colors.body-on-light} · 排版 {typography.body-md}` |
| `trader-row` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 内边距 12px 0` |
| `footer-light` | `背景色 {colors.surface-soft-light} · 文字色 {colors.body-on-light} · 排版 {typography.body-md} · 内边距 64px` |

**中文初译与保留英文 · 待复核**

### 顶端导航

**`top-nav-dark`** 黑页面底色上的营销顶级导航 64px 高个子 `{colors.canvas-dark}` 背景。带黄色 Binance 左侧为单词标记,主水平菜单(Buy Crypto,市场,贸易,未来,Earne,Square,智能钱,Campaigns),右侧集群为语言选择器,轻/暗切,"Log In"文本链接为"签名". `{component.button-primary}`。该词标记使用 `{colors.primary}` 用于 "BINANCE" 类型。

**`top-nav-light`** 光帆上的交易顶端导航( 购买加密, 存款页) 。 同样的布局 。 `{colors.canvas-light}` 和背景 `{colors.ink}` 菜单项目。

### 按钮

**`button-primary`** — The signature primary CTA. Background `{colors.primary}`, text `{colors.on-primary}` (black on yellow — the system's iconic combination), type `{typography.button}`, padding 12px × 24px, height 40px, rounded `{rounded.md}` (6px). Press state: `button-primary-active` darkens to `{colors.primary-active}` (#f0b90b). Disabled state: `button-primary-disabled` desaturates to `{colors.primary-disabled}`.

**`button-primary-pill`** — A larger pill variant of the primary CTA used for top-of-page sign-up moments and product-launch heroes (Futures Arena "Join Now"). Same yellow + black combination, padding 14px × 32px, rounded `{rounded.pill}` (9999px). Use sparingly — the pill is a "this is THE action" signal.

**`button-secondary-on-dark`** 旧的 `{colors.canvas-dark}` 用于强调较少的行动。 `{colors.surface-card-dark}`文本中,请输入 `{colors.on-dark}`,四舍五入 `{rounded.md}`.

**`button-secondary-on-light`** ——光彩画等效。背景 `{colors.canvas-light}` 配合 `{colors.hairline-on-light}` 1px 边框,文本 `{colors.ink}`.

**`button-tertiary-text`** ——无背景的内置文本按钮,用于顶端导航和内置的"读更多"链接中的"Log In".

**`button-trading-up`** — A solid green button used on price-up signals (Buy / Long actions). Background `{colors.trading-up}`, text `{colors.on-dark}`, rounded `{rounded.sm}` (4px), padding 8px × 20px. Smaller and tighter than `{component.button-primary}` because it appears in dense trading interfaces.

**`button-trading-down`** – Sell / Short 动作的对称红色变体。形状、背景和形状相同 `{colors.trading-down}`.

**`button-subscribe`** — Compact yellow CTA used in the Smart Money traders table to subscribe to a top trader. Smaller height (28px) and tighter padding than the primary CTA — fits inside dense table rows. Same yellow + black combination.

**`text-link`** ——内置体链接于 `{colors.primary}` (黄在暗,黄在光上)。默认情况下没有下划线。类型继承 `{typography.body-md}`.

### 卡片与容器

**`hero-band-dark`** — Full-width dark band carrying the homepage h1 + sub-headline + dual CTA pair. Background `{colors.canvas-dark}`, padding `{spacing.section}` (80px). The h1 ("316,258,026 USERS TRUST US") uses `{typography.hero-display}` at 64px / 700 — the system's largest type role.

**`stat-callout-card`** ——内含黄色统计号(15,000 商贸局, 7,488,223, $429,423,449). Transparent 文本, 文本 `{colors.primary}`类型 `{typography.number-display}` 输入 BinancePlex. . 用作平面布局块,而非表面的牌——黄色文字单带视觉字重.

**`trust-badge`** ——小黑牌持"否".1 客户服务"/"No.1 B. 贸易量索赔 `{colors.surface-card-dark}`,四舍五入 `{rounded.lg}` (8px), 贴 16px × 20px黄数或字徽("号.1")坐落在一个短标签旁边.

**`markets-table-card`** — The right-side markets table on the homepage. Background `{colors.surface-card-dark}`, rounded `{rounded.xl}` (12px), padding `{spacing.lg}` (24px). Carries a tab row (Popular / New listing / Top gainers), then a 5-column row of coin pairs with last price, 24h change %, action button. Each row uses `{component.markets-row}`.

**`markets-row`** — A single row inside the markets table. Transparent background, 12px vertical padding, hairline divider between rows. Coin icon (32×32) + symbol on left; last price in `{typography.number-md}` (BinancePlex); 24h change cell colored by direction (`{component.price-up-cell}` or `{component.price-down-cell}`); right-aligned chevron icon for "view detail."

**`price-up-cell`** / **`price-down-cell`** ——价格变化的彩色文本单元格。 Transparent 文本, 文本 `{colors.trading-up}` 或 `{colors.trading-down}`类型 `{typography.number-md}` 输入 BinancePlex。总是用一个指示方向的三角形小箭头对齐。

**`feature-photo-card`** — The "Trade on the go" section's photo strip — 3 lifestyle photos showing people using the Binance app. Background `{colors.surface-card-dark}`, rounded `{rounded.xl}`. Photos crop edge-to-edge, no internal padding around the image.

**`qr-promo-card`** — The "Trade on the go. Anywhere, anytime." card with QR code. Background `{colors.surface-card-dark}`, rounded `{rounded.xl}`, padding `{spacing.xl}` (32px). Contains an h2 in `{typography.title-md}`, a body paragraph, app store badges (iOS / Android), and a centered QR code.

**`funds-safu-band`** — The yellow-headlined "FUNDS ARE SAFU" band. Background stays `{colors.canvas-dark}`, but the headline uses `{colors.primary}` at `{typography.display-lg}`. Below the headline, three large `{component.stat-callout-card}` numbers anchor the band: total BTC reserves, users helped, funds recovered.

**`faq-row`** — A single FAQ accordion row. Transparent background, padding 20px vertical, hairline divider between rows. Closed state: question in `{typography.title-sm}` + chevron icon at right. Open state: question + answer body in `{typography.body-md}`.

**`cta-band-dark`** — The "Secure, Low-Fee Trading on Binance" pre-footer CTA band. Background `{colors.surface-card-dark}` (one step elevated from canvas), rounded `{rounded.xl}`, padding `{spacing.xxl}` (48px). Carries an h2 in `{typography.display-sm}` and a `{component.button-primary}` aligned right.

### 轻模式交易组件

**`buy-crypto-amount-card`** — The right-rail card on the Buy BTC page. Background `{colors.canvas-light}`, rounded `{rounded.lg}` (8px), padding `{spacing.lg}` (24px). Carries an editable amount input in `{typography.number-display}` (BinancePlex), a currency selector, and a yellow `{component.button-primary}` for "Continue" / "Confirm Order."

**`steps-card`** — The "How to Buy Crypto" 3-up cards (Enter Amount → Confirm Order → Receive Crypto). Background `{colors.canvas-light}`, rounded `{rounded.lg}`, padding `{spacing.lg}`. Each card has a small numbered icon, a `{typography.title-sm}` step name, and a body description.

**`price-chart-card`** — The "Bitcoin Markets" card carrying the BTC price chart. Background `{colors.canvas-light}`, rounded `{rounded.lg}`. Top row carries pair selector ($79,065.04, +0.45%); main area is a candlestick / line chart in `{colors.trading-up}` and `{colors.trading-down}`; bottom row carries timeframe selector (24H / 1W / 1M / 3M / 1Y / ALL).

**`conversion-cell`** ——BTC $ 换算表单行. Transparent 文本, 文本 `{colors.body-on-light}`类型 `{typography.body-md}`左边的对等标签(BTC、USDT等);右边的等值美元。

### 输入框与表单

**`search-input-on-dark`** — The "Search currencies" input on the homepage hero. Background `{colors.surface-card-dark}`, text `{colors.on-dark}`, rounded `{rounded.lg}` (8px), padding 10px × 16px, height 40px. Carries a yellow `{component.button-primary-pill}` on the right side ("Sign Up").

**`text-input-on-light`** — Standard input on transactional pages. Background `{colors.canvas-light}`, 1px `{colors.hairline-on-light}` border, rounded `{rounded.md}` (6px), padding 10px × 16px, height 40px. Focus state inherits the focus-ring shadow.

**`cookie-consent-card`** ——主页可见的饼干旗卡. `{colors.canvas-light}`,四舍五入 `{rounded.lg}`, 编译 `{spacing.md}` (16px。正文文本输入 `{typography.body-sm}` (13px / 400),有三个堆叠的按钮选项(接受饼干和继续/拒绝额外的饼干/管理饼干).

### 智能货币子系统

**`trader-row`** — A single row in the top-traders table on /smart-money. Transparent background, padding 12px vertical, hairline divider between rows. Avatar + trader name + private/public badge on left; ROI %, AUM, mint date columns; yellow `{component.button-subscribe}` on right.

### 标志性组件

**`arena-hero-gradient`** ——未来竞技场产品发射首屏. 垂直梯度来自 `{colors.primary}` 顶端为 `{colors.canvas-dark}` 底部,有奖金库头条(4,000,000 美元) 单位 `{typography.display-lg}` 居中,A级 `{component.button-primary-pill}` ("Join Now")坐落在标题下方,只用于产品发射事件表面——不向其他首屏概括.

### Footer

**`footer-light`** ——关闭每页(包括深色扫描页)的浅灰色页脚。背景 `{colors.surface-soft-light}` (#fafafa),文本(第1行), `{colors.body-on-light}`. 6- 覆盖社区/ About Us/ 产品/ Business/ Service/ 学习列的桌面链接列表。 垂直编解 64px。暗页上的故意轻脚是其中之一。 Binance其最独特的布局选择——它以"营销重置"的表面视觉关闭页面.

## 设计建议与禁忌

> **中文导读**　应用到金融行情时，保持“黑金高对比行情台”的视觉层次。用于儿童绘本前，先复核信息密度与主操作的可见性。



**中文初译与保留英文 · 待复核**

### 建议做法
- 准备金 `{colors.primary}` (Binance 黄),用于主行动,品牌诉求头条,以及词标. 永不用于次要或装饰目的——黄的稀缺是它的力量所在.
- 保留 `{component.button-primary}` (黄色,带有黑色文字)作为通用的 暗光 模式的初级 CTA。同样的按钮在同样情况下出现 `{colors.canvas-dark}` 和 `{colors.canvas-light}`.
- 使用 `{component.button-trading-up}` (绿色)和 `{component.button-trading-down}` (red)只用于明确的买卖或长/短动作,绝不使用它们来做一般的"确认"或"取消",因为它们带有语义性的价格方向意义.
- 使用 BinancePlex 价格、数量、百分比、统计台数——全部 BinancePlex. 混合 BinanceNova 键入一个数字勾选符,打破交易平台字符。
- Choose canvas mode by surface intent: dark for marketing / product showcase / trading dashboards; light for transactional dialogs (buy / deposit / withdraw / form submission).
- 锁定每个编辑乐队 `{spacing.section}` (80px). Binance 密度比空中营销站点要大 80px 节奏很对

### 应避免的做法
- Don't introduce a second brand color. The system has exactly one accent (`{colors.primary}`) and any expansion dilutes the brand identity. The turquoise on Smart Money is a single-product experiment, not a system token.
- 身体文字或大表面填充不要用黄色,只用于焦点CTA和头条.
- Don't use `{colors.trading-up}` / `{colors.trading-down}` as background fills on cards. They are price-direction signals, expressed as text color or small badge fill — never as a card surface.
- Don't soften display weight. `{typography.hero-display}` and `{typography.display-lg}` are intentionally weight 700 — going to 400 reads as design-portfolio, not trading platform.
- Don't add atmospheric gradients to the canvas (mesh, aurora, glow effects). Binance trusts color-block contrast — adding atmospheric depth muddies the trading-platform feel.
- Don't invert `{component.button-primary}`'s text color. Black on yellow is the system's signature — white text on yellow loses contrast and brand recognition.

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。



**中文初译与保留英文 · 待复核**

### 断点

| Name | Width | Key Changes |
|---|---|---|
| Mobile | < 768px | Top nav collapses to hamburger; hero h1 drops from 64px to ~36px; markets table converts to a horizontally-scrollable card list; demo grids drop to 1-up; footer 6 columns wrap to 2 |
| Tablet | 768–1024px | Top nav stays horizontal but tightens, secondary menu items hide behind a "More" dropdown; markets table 2-up; pricing/feature grids 2-up |
| Desktop | 1024–1440px | Full top-nav with all primary menu items; 5-column markets table; trading dashboards in 8/4 split (chart + side rail) |
| Wide | > 1440px | Same as desktop with more outer breathing room; max content width caps at 1280-1440px depending on surface |

### 触控区域
- 初级协定至少提供 40 × 40px (`{component.button-primary}` 高度+加载) – 满足WCAG AA的 44 × 44 与周围的间隔。
- 订阅/ 内置动作按钮为 28 × 28 ——密度大于理想,但符合行业交易平台规范.
- 市场表格中的硬币图标是 32 × 32px,整个行可切换 44px+ 有效目标。

### 窄屏布局调整
- 顶级导航崩溃到汉堡 < 768px;菜单作为全屏工作表打开,并用同样黄色的强调色CTA固定在工作表底部.
- 市场表在移动上每对硬币回流到横向可滚动的单张卡片.
- 首屏统计数字(")316)) 缩小比例而不是包装——. Binance最大的要求必须永远读成一个街区。
- 交易仪表板在手机上改为单独展示图表，侧栏功能放入「交易」标签页。
- 轻脚在每一个断点上都保持满血状态——不会倒塌为单独的暗变体.

### 图片适配
- 铜像图标留在原地 fixed 24/32px 大小,不论断点。
- "Trade on the go"部分中的生命风格照片反应灵敏——在桌面上更宽,在移动上更高(垂直).
- 3D硬币-铸币局的插图是固定的-标注-ratio资产,其规模统一,不作裁剪.

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。



**中文初译与保留英文 · 待复核**

1. 一次聚焦一个组件。直接引用其 YAML 密钥( Q)`{component.button-primary}`, `{component.markets-row}`).
2. When adding a new component, decide first whether it lives in dark mode (marketing / product) or light mode (transactional). The same component appears in both with surface tone flipped.
3. 现有组成部分的备选案文(第2款)`-active`, `-disabled`)作为单独的条目在 `components:` 永远不能成为巢穴状态的物体
4. 使用 `{token.refs}` 各地的传言都提到一种颜色,半径,打字角色,或者一个间隔值.
5. 绝不允许文档徘徊。系统只记录默认和主动/已显示状态 。
6. Numbers always use BinancePlex; copy always uses BinanceNova. Mixing them is a system violation.
7. 贸易绿色/红色是语义性的价格符号——从不重新用于"成功"或"过错"的通用状态.

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。



**中文初译与保留英文 · 待复核**

- 被捕获的底片频率分析器 `#eaecef` (轻细边线,计数) 1022)作为最高频率的标志。品牌定义 `{colors.primary}` (#FCD535))的出现频率要低得多,因为它很少作为强调色使用——它的系统角色必须从截图中确认.
- BinanceNova 和 BinancePlex 字重轴值没有正式化为可变的font符——只有截图中观察到的静态字重被记录下来.
- 动画和过渡时间(图重划,价格变动闪存)不在范围.
- 表格验证状态超出 `{component.text-input-on-light}` 默认不提取——错误/成功输入变体需要一个注册或订单确认流来确认.
- 交易仪表板表面(Spot / Futures / Margin)没有在分析过的URL集中;其订单簿,烛台图表配置,以及位置管理卡在此没有记录.
- 光/暗主题切换行为(交易页面是否因用户偏好而被迫黑暗)是产品行为,而不是从营销表面提取.

## 设计词元原值

```yaml
---
version: alpha
name: Binance-design-analysis
description: A confident financial-platform interface anchored on a deep near-black canvas, where Binance's iconic yellow (#FCD535) carries every primary CTA, brand accent, and value-claim moment. Type runs Binance's custom BinanceNova / BinancePlex stack at modest weights — the system trusts size and yellow voltage over bold weight. Marketing and product surfaces default to the dark theme; transactional surfaces (buy crypto, deposit, exchange) flip to a light theme that shares the same yellow CTAs and gray-blue hairlines. Trading green (up) and red (down) accents thread through both modes for price-direction signals.

colors:
  primary: "#fcd535"
  primary-active: "#f0b90b"
  primary-disabled: "#3a3a1f"
  ink: "#181a20"
  body: "#eaecef"
  body-on-light: "#181a20"
  muted: "#707a8a"
  muted-strong: "#929aa5"
  hairline-on-light: "#eaecef"
  hairline-on-dark: "#2b3139"
  border-strong: "#cdd1d6"
  canvas-light: "#ffffff"
  canvas-dark: "#0b0e11"
  surface-card-dark: "#1e2329"
  surface-elevated-dark: "#2b3139"
  surface-soft-light: "#fafafa"
  surface-strong-light: "#f5f5f5"
  on-primary: "#181a20"
  on-dark: "#ffffff"
  trading-up: "#0ecb81"
  trading-down: "#f6465d"
  accent-turquoise: "#2dbdb6"
  info: "#3b82f6"
  info-ring: "#3b82f6"

typography:
  hero-display:
    fontFamily: "BinanceNova, -apple-system, BlinkMacSystemFont, sans-serif"
    fontSize: 64px
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: -1px
  display-lg:
    fontFamily: "BinanceNova, sans-serif"
    fontSize: 48px
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: -0.5px
  display-md:
    fontFamily: "BinanceNova, sans-serif"
    fontSize: 40px
    fontWeight: 600
    lineHeight: 1.15
    letterSpacing: -0.3px
  display-sm:
    fontFamily: "BinanceNova, sans-serif"
    fontSize: 32px
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: 0
  title-lg:
    fontFamily: "BinanceNova, sans-serif"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: 0
  title-md:
    fontFamily: "BinanceNova, sans-serif"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.35
    letterSpacing: 0
  title-sm:
    fontFamily: "BinanceNova, sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  number-display:
    fontFamily: "BinancePlex, BinanceNova, sans-serif"
    fontSize: 40px
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: -0.3px
  number-md:
    fontFamily: "BinancePlex, BinanceNova, sans-serif"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  number-sm:
    fontFamily: "BinancePlex, BinanceNova, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  body-md:
    fontFamily: "BinanceNova, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-sm:
    fontFamily: "BinanceNova, sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  caption:
    fontFamily: "BinanceNova, sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  button:
    fontFamily: "BinanceNova, sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1
    letterSpacing: 0
  nav-link:
    fontFamily: "BinanceNova, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0

rounded:
  xs: 2px
  sm: 4px
  md: 6px
  lg: 8px
  xl: 12px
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
  section: 80px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 12px 24px
    height: 40px
  button-primary-active:
    backgroundColor: "{colors.primary-active}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
  button-primary-disabled:
    backgroundColor: "{colors.primary-disabled}"
    textColor: "{colors.muted}"
    rounded: "{rounded.md}"
  button-primary-pill:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 14px 32px
  button-secondary-on-dark:
    backgroundColor: "{colors.surface-card-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 12px 24px
  button-secondary-on-light:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 12px 24px
  button-tertiary-text:
    backgroundColor: transparent
    textColor: "{colors.body}"
    typography: "{typography.button}"
  button-trading-up:
    backgroundColor: "{colors.trading-up}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    padding: 8px 20px
  button-trading-down:
    backgroundColor: "{colors.trading-down}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    padding: 8px 20px
  button-subscribe:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    padding: 6px 16px
    height: 28px
  text-link:
    backgroundColor: transparent
    textColor: "{colors.primary}"
    typography: "{typography.body-md}"
  top-nav-dark:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.nav-link}"
    height: 64px
  top-nav-light:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.nav-link}"
    height: 64px
  hero-band-dark:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.hero-display}"
    padding: 80px
  stat-callout-card:
    backgroundColor: transparent
    textColor: "{colors.primary}"
    typography: "{typography.number-display}"
  trust-badge:
    backgroundColor: "{colors.surface-card-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-sm}"
    rounded: "{rounded.lg}"
    padding: 16px 20px
  markets-table-card:
    backgroundColor: "{colors.surface-card-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: 24px
  markets-row:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.number-md}"
    padding: 12px 0
  price-up-cell:
    backgroundColor: transparent
    textColor: "{colors.trading-up}"
    typography: "{typography.number-md}"
  price-down-cell:
    backgroundColor: transparent
    textColor: "{colors.trading-down}"
    typography: "{typography.number-md}"
  search-input-on-dark:
    backgroundColor: "{colors.surface-card-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 10px 16px
    height: 40px
  text-input-on-light:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 10px 16px
    height: 40px
  funds-safu-band:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.primary}"
    typography: "{typography.display-lg}"
    padding: 80px
  feature-photo-card:
    backgroundColor: "{colors.surface-card-dark}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.xl}"
  qr-promo-card:
    backgroundColor: "{colors.surface-card-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-md}"
    rounded: "{rounded.xl}"
    padding: 32px
  faq-row:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.title-sm}"
    rounded: "{rounded.md}"
    padding: 20px 0
  cta-band-dark:
    backgroundColor: "{colors.surface-card-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-sm}"
    rounded: "{rounded.xl}"
    padding: 48px
  arena-hero-gradient:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.primary}"
    typography: "{typography.display-lg}"
    padding: 80px
  cookie-consent-card:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.lg}"
    padding: 16px
  buy-crypto-amount-card:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.number-display}"
    rounded: "{rounded.lg}"
    padding: 24px
  steps-card:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.title-sm}"
    rounded: "{rounded.lg}"
    padding: 24px
  price-chart-card:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  conversion-cell:
    backgroundColor: transparent
    textColor: "{colors.body-on-light}"
    typography: "{typography.body-md}"
  trader-row:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    padding: 12px 0
  footer-light:
    backgroundColor: "{colors.surface-soft-light}"
    textColor: "{colors.body-on-light}"
    typography: "{typography.body-md}"
    padding: 64px
---
```
