# Coinbase · 设计规范

**中文导读与初译**　按主题对应英文主稿。技术字面量、表格和难以确认的段落保留英文。译文待人工校订。

## 概览

> **中文导读**　蓝色曲线从白色底板中浮现。总额优先，细节放在较小的数值行中。



**中文初译与保留英文 · 待复核**

Coinbase reads like an institutional financial brand that happens to trade crypto — the marketing surfaces are quiet, white-canvas, editorially-spaced, and almost monochromatic. The single brand voltage is **Coinbase Blue** (`{colors.primary}` — #0052ff), used scarcely: every primary CTA pill, the brand wordmark, and inline emphasis links. Beyond that one blue, the system is white canvas + ink + soft gray elevation bands + a deep near-black editorial canvas (`{colors.surface-dark}` — #0a0b0d) for full-bleed product-mockup heroes.

Type pairs **CoinbaseDisplay** for hero headlines with **CoinbaseSans** for body, captions, and navigation. Display sits at **weight 400** — not the 700+ typical of trading platforms. The choice signals editorial calm and institutional trust rather than fintech urgency.

页面节奏旋转三种模式:亮白编辑部分,软灰色高频带,以及 **充满血迹的黑暗编辑首屏** 带有层层产品-UI模拟卡。带有浮动仪表板模拟卡的黑暗首屏是单一的最具特色的组件。

**关键特征 :**
- 单声调 color: `{colors.primary}` (#0052ff Coinbase Blue)搭载了每一个主要的CTA,单词标记,以及内线品牌链接. 很少使用.
- 适度显示字重 – 字重显示 – CoinbaseDisplay at 字重 400,从 700+.
- Editorial pill geometry: every CTA is `{rounded.pill}` (100px), every asset glyph is `{rounded.full}`, every card is `{rounded.xl}` (24px). Sharp corners absent.
- Full-bleed dark heroes with floating product-UI cards: `{component.hero-band-dark}` plus inline `{component.product-ui-card-dark}` mockups is the brand's strongest signature pattern.
- Trading semantics: `{colors.semantic-up}` (#05b169) and `{colors.semantic-down}` (#cf202f) — text color only, never background fills.
- 96px 节奏——慷慨的编辑节奏.

## 配色

> **中文导读**　先看主色 `#0052ff`，再对照以下色值在背景、文字和操作中的分工。`primary`（#0052ff）、`primary-active`（#003ecc）、`primary-disabled`（#a8b8cc）、`ink`（#0a0b0d）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#0052ff` | `主要操作` |
| `primary-active` | `#003ecc` | `主要操作` |
| `primary-disabled` | `#a8b8cc` | `主要操作` |
| `ink` | `#0a0b0d` | `文字与图形` |
| `body` | `#5b616e` | `正文` |
| `body-strong` | `#0a0b0d` | `正文` |
| `muted` | `#7c828a` | `次要信息` |
| `muted-soft` | `#a8acb3` | `次要信息` |
| `hairline` | `#dee1e6` | `细边线` |
| `hairline-soft` | `#eef0f3` | `细边线` |
| `canvas` | `#ffffff` | `画布` |
| `surface-soft` | `#f7f7f7` | `界面表面` |
| `surface-card` | `#ffffff` | `界面表面` |
| `surface-strong` | `#eef0f3` | `界面表面` |
| `surface-dark` | `#0a0b0d` | `界面表面` |
| `surface-dark-elevated` | `#16181c` | `界面表面` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-dark-soft` | `#a8acb3` | `对应背景上的前景色` |
| `semantic-up` | `#05b169` | `语义状态` |
| `semantic-down` | `#cf202f` | `语义状态` |
| `accent-yellow` | `#f4b000` | `强调` |

**中文初译与保留英文 · 待复核**

### 品牌色与强调色
- **Coinbase Blue** (`{colors.primary}` — #0052ff): The single brand color. Every primary CTA pill, the Coinbase wordmark, and inline brand links.
- **Coinbase 蓝色活动** (`{colors.primary-active}` — #003ecc:按州黑于初药.
- **Coinbase 蓝色已禁用** (`{colors.primary-disabled}` — #a8b8cc: faded-blue tint for disable CTAs. : 用于残疾的CTA 的花色蓝色色色.
- **黄褐色** (`{colors.accent-yellow}` — #f4b000:一种小的子品牌强调色在比特币/资产格莱弗上非常节制地使用了在功能卡片内填充. Illustrative- only, not a active color.

### 界面表面
- **页面底色** (`{colors.canvas}` — #ffffff:默认的页面层.
- **表面软** (`{colors.surface-soft}` — #f7f7f7: 微调交替带表面.
- **表面坚固** (`{colors.surface-strong}` — #eef0f3: 轻灰色填充在次要按钮后面, 搜索胶囊形, 资产-虹板.
- **Surface Dark** (`{colors.surface-dark}` — #0a0b0d): Deep near-black canvas for full-bleed dark heroes, CTA bands. Same hex as `{colors.ink}` — page-floor and text-color share the value.
- **Surface Dark Elevated** (`{colors.surface-dark-elevated}` — #16181c): One step lighter, used for floating product-UI mockup cards inside dark heroes.

### Hairlines
- **细边线** (`{colors.hairline}` — #dee1e6: 默认 1px 白色表面的分隔器。
- **柔软的细边线** (`{colors.hairline-soft}` — #eef0f3: 较轻的分隔器——与 `{colors.surface-strong}`.

### 文字颜色
- **墨水( 墨水 )** (`{colors.ink}` — #0a0b0d:显示标题,主导航,体格强调.
- **体质** (`{colors.body}` — #5b616e: 默认的运行文本——略凉灰色.
- **强体** (`{colors.body-strong}` — #0a0b0d:与墨水相同,用于更强的强调.
- **静音** (`{colors.muted}` — #7c828a: 字幕,面包屑,脚踏车二级.
- **静音软体** (`{colors.muted-soft}` — #a8acb3: 已禁用链接文本.
- **小学** (`{colors.on-primary}` — #ffffff: 打开白文本 Coinbase 蓝色CTAs.
- **On Dark** (`{colors.on-dark}` — #ffffff): White text on dark heroes.
- **暗软** (`{colors.on-dark-soft}` — #a8acb3: 暗时的二次文字被静音关闭。

### 贸易语义
- **语义上调** (`{colors.semantic-up}` — #05b169:"定价"绿色,文本颜色仅限.
- **语义下移** (`{colors.semantic-down}` — #cf202f:"定价下"红,文本色仅限.

## 字体排版

> **中文导读**　标题样张使用 `'Coinbase Display', -apple-system, system-ui, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif`，字号 `80px`，字重 `400`，行高 `1.0`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-mega` | `'Coinbase Display', -apple-system, system-ui, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif` | `80px` | `400` | `1.0` | `-2px` |
| `display-xl` | `'Coinbase Display', sans-serif` | `64px` | `400` | `1.0` | `-1.6px` |
| `display-lg` | `'Coinbase Display', sans-serif` | `52px` | `400` | `1.0` | `-1.3px` |
| `display-md` | `'Coinbase Display', sans-serif` | `44px` | `400` | `1.09` | `-1px` |
| `display-sm` | `'Coinbase Sans', sans-serif` | `36px` | `400` | `1.11` | `-0.5px` |
| `title-lg` | `'Coinbase Sans', sans-serif` | `32px` | `400` | `1.13` | `-0.4px` |
| `title-md` | `'Coinbase Sans', sans-serif` | `18px` | `600` | `1.33` | `0` |
| `title-sm` | `'Coinbase Sans', sans-serif` | `16px` | `600` | `1.25` | `0` |
| `body-md` | `'Coinbase Sans', sans-serif` | `16px` | `400` | `1.5` | `0` |
| `body-strong` | `'Coinbase Sans', sans-serif` | `16px` | `700` | `1.5` | `0` |
| `body-sm` | `'Coinbase Sans', sans-serif` | `14px` | `400` | `1.5` | `0` |
| `caption` | `'Coinbase Sans', sans-serif` | `13px` | `400` | `1.5` | `0` |
| `caption-strong` | `'Coinbase Sans', sans-serif` | `12px` | `600` | `1.5` | `0` |
| `number-display` | `'Coinbase Mono', 'Coinbase Sans', monospace` | `18px` | `500` | `1.4` | `0` |
| `button` | `'Coinbase Sans', sans-serif` | `16px` | `600` | `1.15` | `0` |
| `nav-link` | `'Coinbase Sans', sans-serif` | `14px` | `500` | `1.4` | `0` |

**中文初译与保留英文 · 待复核**

### 字体族
系统运行 **库因巴斯游戏** (播放头条), **库恩巴桑斯** (身体,导航,标题,按钮), **铜基孔** (虹字体),和 **库因巴索莫** 。倒数堆栈 : `-apple-system, system-ui, "Segoe UI", Roboto, Helvetica, Arial, sans-serif`.

显示/身体分裂是功能性的: CoinbaseDisplay只携带首屏头条; CoinbaseSans 携带其他一切.

### 字号层级

| Token | Size | Weight | Line Height | Letter Spacing | Use |
|---|---|---|---|---|---|
| `{typography.display-mega}` | 80px | 400 | 1.0 | -2px | Homepage hero h1 |
| `{typography.display-xl}` | 64px | 400 | 1.0 | -1.6px | Subsidiary heroes |
| `{typography.display-lg}` | 52px | 400 | 1.0 | -1.3px | Section heads |
| `{typography.display-md}` | 44px | 400 | 1.09 | -1px | CTA-band headlines |
| `{typography.display-sm}` | 36px | 400 | 1.11 | -0.5px | Sub-section heads — CoinbaseSans |
| `{typography.title-lg}` | 32px | 400 | 1.13 | -0.4px | Card group titles |
| `{typography.title-md}` | 18px | 600 | 1.33 | 0 | Component titles, asset row primary |
| `{typography.title-sm}` | 16px | 600 | 1.25 | 0 | List labels |
| `{typography.body-md}` | 16px | 400 | 1.5 | 0 | Default body |
| `{typography.body-strong}` | 16px | 700 | 1.5 | 0 | Emphasized body |
| `{typography.body-sm}` | 14px | 400 | 1.5 | 0 | Footer body |
| `{typography.caption}` | 13px | 400 | 1.5 | 0 | Photo captions |
| `{typography.caption-strong}` | 12px | 600 | 1.5 | 0 | Badge pill labels |
| `{typography.number-display}` | 18px | 500 | 1.4 | 0 | Asset prices, percent changes — CoinbaseMono |
| `{typography.button}` | 16px | 600 | 1.15 | 0 | Standard CTA pill |
| `{typography.nav-link}` | 14px | 500 | 1.4 | 0 | Top-nav menu items |

### 原则
- **显示字重停留在 400.** 唯一最独特的排版选择——表示"calm机构品牌"而不是"交易平台的迫切性".
- **负数 letter-spacing 仅显示。** 显示用途 -1px 改为: -2px 跟踪; 身体停留在 0.
- **每一个号码都写着CoinbaseMono.** 资产价格,百分比变化,任何表格都用库因巴索莫制成。

### 替代字体
库因巴斯迪斯普斯、库因巴斯桑斯和库因巴斯莫诺获得许可 Coinbase 字型为字形。
- **库因巴斯游戏 – Inter** 字重 400, letter-spacing -1.5%.
- **桑斯监狱 – Inter** 字重 400/600.
- **CoinbaseMono → JetBrains Mono** or **Geist Mono** at weight 500.

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（4px）、`xs`（8px）、`sm`（12px）、`base`（16px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `4px` |
| `xs` | `8px` |
| `sm` | `12px` |
| `base` | `16px` |
| `md` | `20px` |
| `lg` | `24px` |
| `xl` | `32px` |
| `xxl` | `48px` |
| `section` | `96px` |

**中文初译与保留英文 · 待复核**

### 间距系统
- **基部单位:** 4px.
- **脚本 :** `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.base}` 16px · `{spacing.md}` 20px · `{spacing.lg}` 24px · `{spacing.xl}` 32px · `{spacing.xxl}` 48px · `{spacing.section}` 96px.
- **Section padding:** `{spacing.section}` (96px) for every major editorial band.
- **内部卡片 padding:** `{spacing.xl}` (32px)用于特写卡和产品-UI模型.

### 网格与容器
- **最大内容 width:** ~1200px centered. Hero photography full-bleed.
- **编辑机构:** 单身 12- 列网格 - 列网格 - Colind grade.
- **Feature card grids:** 2-up at desktop for hero splits, 3-up for benefit grids.
- **Footer:** 6-column link list at desktop.

### 留白规则
慷慨的社论节奏——更接近彭博或"金融时报",而不是交易仪表板. 96px 带间; 带内卡片坐 24px 密度生活在登录墙后,而不是在营销上。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。



**中文初译与保留英文 · 待复核**

| Level | Treatment | Use |
|---|---|---|
| Flat | No shadow, no border | 80% of surfaces |
| Hairline border | 1px `{colors.hairline}` | Feature card outlines on white |
| Soft drop | `0 4px 12px rgba(0, 0, 0, 0.04)` | Single shadow tier — hovered cards |
| Photographic | Full-bleed product-UI mockups | Hero depth |

### 装饰性深度
- **Layered product-UI cards inside dark heroes** is the most distinctive decorative pattern — a `{component.product-ui-card-dark}` floats above a darker base canvas, often with a second smaller card overlapping at an angle.
- **几何品牌插图** 深处的阴影会比这更深

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（4px）、`sm`（8px）、`md`（12px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `4px` |
| `sm` | `8px` |
| `md` | `12px` |
| `lg` | `16px` |
| `xl` | `24px` |
| `pill` | `100px` |
| `full` | `9999px` |

**中文初译与保留英文 · 待复核**

### 圆角层级

| Token | Value | Use |
|---|---|---|
| `{rounded.none}` | 0px | Reserved (essentially unused) |
| `{rounded.xs}` | 4px | Inline tags |
| `{rounded.sm}` | 8px | Compact rows |
| `{rounded.md}` | 12px | Form inputs |
| `{rounded.lg}` | 16px | Mid-size cards |
| `{rounded.xl}` | 24px | Feature cards, product-UI mockups, pricing tiers |
| `{rounded.pill}` | 100px | All CTA buttons, search pills, badges |
| `{rounded.full}` | 9999px | Asset icon circles, avatars |

Pill for interactive, card-radius (24px) for containers, full circle for icons. Sharp corners absent.

## 组件与状态

> **中文导读**　以 `top-nav-light` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“资产组合回看”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `top-nav-light` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.nav-link} · 高度 64px` |
| `top-nav-on-dark` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.nav-link} · 高度 64px` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 12px 20px · 高度 44px` |
| `button-primary-active` | `背景色 {colors.primary-active} · 文字色 {colors.on-primary} · 圆角 {rounded.pill}` |
| `button-primary-disabled` | `背景色 {colors.primary-disabled} · 文字色 {colors.on-primary} · 圆角 {rounded.pill}` |
| `button-secondary-light` | `背景色 {colors.surface-strong} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 12px 20px · 高度 44px` |
| `button-secondary-dark` | `背景色 {colors.surface-dark-elevated} · 文字色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 12px 20px · 高度 44px` |
| `button-outline-on-dark` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 11px 19px · 高度 44px` |
| `button-tertiary-text` | `背景色 transparent · 文字色 {colors.primary} · 排版 {typography.button}` |
| `button-pill-cta` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 16px 32px · 高度 56px` |
| `hero-band-dark` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.display-mega} · 内边距 96px` |
| `hero-band-light` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-mega} · 内边距 96px` |
| `product-ui-card-dark` | `背景色 {colors.surface-dark-elevated} · 文字色 {colors.on-dark} · 圆角 {rounded.xl} · 内边距 32px` |
| `product-ui-card-light` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.xl} · 内边距 32px` |
| `feature-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.title-md} · 圆角 {rounded.xl} · 内边距 32px` |
| `asset-row` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.body-md} · 内边距 16px 0` |
| `price-up-cell` | `背景色 transparent · 文字色 {colors.semantic-up} · 排版 {typography.number-display}` |
| `price-down-cell` | `背景色 transparent · 文字色 {colors.semantic-down} · 排版 {typography.number-display}` |
| `pricing-tier-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 32px` |
| `pricing-tier-featured` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 32px` |
| `cta-band-dark` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.display-lg} · 内边距 96px` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 14px 16px · 高度 48px` |
| `search-input-pill` | `背景色 {colors.surface-strong} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.pill} · 内边距 12px 20px · 高度 44px` |
| `badge-pill` | `背景色 {colors.surface-strong} · 文字色 {colors.ink} · 排版 {typography.caption-strong} · 圆角 {rounded.pill} · 内边距 4px 12px` |
| `asset-icon-circular` | `背景色 {colors.surface-strong} · 圆角 {rounded.full} · size 32px` |
| `footer-light` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-sm} · 内边距 64px 48px` |
| `footer-link` | `背景色 transparent · 文字色 {colors.body} · 排版 {typography.body-sm}` |
| `legal-band` | `背景色 {colors.canvas} · 文字色 {colors.muted} · 排版 {typography.caption}` |

**中文初译与保留英文 · 待复核**

### 顶端导航

**`top-nav-light`** — Default top nav on white pages. Background `{colors.canvas}`, text `{colors.ink}`, height 64px. Layout: Coinbase wordmark left, primary horizontal menu (Cryptocurrencies / Individuals / Businesses / Institutions / Developers / Company), search-icon + globe + Sign In + Sign Up CTAs right.

**`top-nav-on-dark`** — Top nav over a dark hero band. Background `{colors.surface-dark}`, text `{colors.on-dark}`. Same layout.

### 按钮

**`button-primary`** — The signature Coinbase Blue pill. Background `{colors.primary}`, text `{colors.on-primary}`, type `{typography.button}` (16px / 600), padding 12px × 20px, height 44px, rounded `{rounded.pill}` (100px).

**`button-primary-active`** ——新闻状况。背景 `{colors.primary-active}`深蓝色

**`button-primary-disabled`** — Faded blue tint. Background `{colors.primary-disabled}`. Cursor not-allowed.

**`button-secondary-light`** ——白色表面的软灰色二级。 `{colors.surface-strong}`文本中,请输入 `{colors.ink}`同样的胶囊形几何。

**`button-secondary-dark`** — Used on dark heroes. Background `{colors.surface-dark-elevated}`, text `{colors.on-dark}`, same pill geometry.

**`button-outline-on-dark`** — Transparent pill with white outline. Background transparent, text `{colors.on-dark}`, 1px white border.

**`button-tertiary-text`** — Inline text link. Background transparent, text `{colors.primary}`, type `{typography.button}`.

**`button-pill-cta`** — Larger pill CTA used on the homepage hero ("Get started"). Same Coinbase Blue palette but with 56px height and 16px × 32px padding for a prouder stance.

### 首屏乐队

**`hero-band-dark`** — The signature full-bleed dark hero. Background `{colors.surface-dark}`, text `{colors.on-dark}`, full-bleed layered product-UI mockup cards. Display headline left in `{typography.display-mega}` (80px / 400), subhead in `{typography.body-md}`, two CTAs.

**`hero-band-light`** — White-canvas variant used on Wealth and Explore. Background `{colors.canvas}`, text `{colors.ink}`. Same skeleton, light palette.

### 纸牌

**`product-ui-card-dark`** ——浮动产品-UI模拟. `{colors.surface-dark-elevated}`文本中,请输入 `{colors.on-dark}`,四舍五入 `{rounded.xl}` (24px), 贴 32px。经常显示为 2-3 轻轻旋转时堆叠牌,模仿一层的仪表板.

**`product-ui-card-light`** — Light-canvas variant used on Explore for asset cards. Background `{colors.canvas}`, text `{colors.ink}`, same geometry, 1px hairline border.

**`feature-card`** — Used in 3-up and 2-up grids. Background `{colors.canvas}`, text `{colors.ink}`, type `{typography.title-md}`, rounded `{rounded.xl}`, padding 32px.

### 交易表面

**`asset-row`** ——资产清单(勘探,财富)的横向行. transparent, 1px 细边线分隔符。 版式 : 32px circular 资产图标左侧, 资产名称+勾选器, 价格栏 `{typography.number-display}`, 24h 更改栏为 `{component.price-up-cell}` 或 `{component.price-down-cell}`.

**`price-up-cell`** + **`price-down-cell`** —— 内置价格变化单元格。仅颜色 : 绿色或红色文本 。 `{typography.number-display}`,没有背景填充。

**`asset-icon-circular`** — Circular 盘式后资产格子。背景 `{colors.surface-strong}`,四舍五入 `{rounded.full}`, 32px 直径。

### 定价

**`pricing-tier-card`** — Standard pricing tier on Developer Platform. Background `{colors.canvas}`, rounded `{rounded.xl}`, padding 32px, 1px hairline border. Layout: tier name + price + feature checklist + CTA pill.

**`pricing-tier-featured`** — The featured tier. Background `{colors.surface-dark}`, text `{colors.on-dark}`. Same skeleton, dark palette — visual inversion signals "highlighted choice" without colored ribbons.

### Forms

**`text-input`** ——标准文本输入。背景 `{colors.canvas}`文本中,请输入 `{colors.ink}`,四舍五入 `{rounded.md}` (12px), 贴 14px × 16px高度( 高度) 48px, 1px 细边线边界,在焦点上,边界加厚到 2px Coinbase 蓝.

**`search-input-pill`** — Pill-shaped search bar. Background `{colors.surface-strong}`, rounded `{rounded.pill}`, padding 12px × 20px, height 44px.

### 标记徽章( B)

**`badge-pill`** ——小大写丸作为部分标签使用("Institutional","REGULATTED"). `{colors.surface-strong}`文本中,请输入 `{colors.ink}`类型 `{typography.caption-strong}`,四舍五入 `{rounded.pill}`.

### 中导/页脚

**`cta-band-dark`** ——脚前"控制你的钱"乐队. `{colors.surface-dark}`文本中,请输入 `{colors.on-dark}`垂直编目 96px. 居中标题+两个CTA.

**`footer-light`**：白底页脚。底色为 `{colors.canvas}`，文字为 `{colors.body}`，链接列表为 6-column（六列）。

**`footer-link`** — Individual footer link. Background transparent, text `{colors.body}`.

**`legal-band`** ——页脚下方的条条。所有文字 `{colors.muted}` 时 间 `{typography.caption}`.

## 设计建议与禁忌

> **中文导读**　应用到资产概览时，保持“亮蓝白底金融简报”的视觉层次。用于复古收藏展前，先复核信息密度与主操作的可见性。



**中文初译与保留英文 · 待复核**

### 建议做法
- 准备金 `{colors.primary}` (Coinbase Blue),用于初级CTA,词标,品牌-glyph插图,内置强调色链接.
- 将每个 CTA 设定为 `{rounded.pill}` (100px;每个资产格言为: `{rounded.full}`.
- 保持 Coinbase 显示头条重播 400.
- 使用暗/淡波段旋转作为页面节奏.
- 将 CoinbaseMano 中的每个数值通过 `{typography.number-display}`.
- 给每个黑暗首屏配上一层层的产品 -UI模拟卡堆.

### 应避免的做法
- Don't introduce a secondary brand color. Coinbase Blue is the only action color; trading green/red are semantic-only.
- Don't bold display copy — display sits at weight 400; bolding shifts the brand voice.
- Don't add drop shadow tiers — system has one shadow tier.
- Don't use sharp `{rounded.none}` (0px) on CTAs.
- Don't mix CoinbaseDisplay and CoinbaseSans inside the same headline.
- Don't use trading green/red as a button background.
- Don't extract a CTA color from a third-party widget (cookie consent, OneTrust). The brand's CTA color is what appears on actual product CTAs, not on injected modals.

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。



**中文初译与保留英文 · 待复核**

### 断点

| Name | Width | Key Changes |
|---|---|---|
| Mobile | < 640px | Hero h1 80→40px; feature card grid 1-up; asset row stacks; nav collapses to hamburger; layered product-UI cards collapse to single card. |
| Tablet | 640–1024px | Hero h1 64px; feature card grid 2-up; asset rows stay horizontal but compress columns. |
| Desktop | 1024–1280px | Full hero h1 80px; feature card grid 3-up; full asset row layout. |
| Wide | > 1280px | Content caps at 1200px; hero photography full-bleed. |

### 触控区域
- 初级CTA胶囊形, 44px 高度——位于WCAG AA.
- 更大的首屏胶囊形(`{component.button-pill-cta}`时 . 56px 远高于AAA.
- Asset icon circles at 32px — borderline; padded 8px row creates effective 48px tap zone.
- 搜索胶囊形 44px 高度——在AAA.

### 窄屏布局调整
- 顶端导航切换到下面的汉堡单 768px。签名 CTA 时保持可见。
- Hero h1 steps down: 80 → 64 → 52 → 44 → 36px on smallest screens.
- 分层产品- UI 模拟卡从崩溃 2-3 移动时堆成单张卡。
- Pricing tier rows: 3-up → 2-up → 1-up.
- 移动堆栈上的资产行垂直:上方为勾线,下方为价格+变化线.

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。



**中文初译与保留英文 · 待复核**

1. 一次聚焦单个组件,直接引用 YAML 密钥 。
2. New CTAs default to `{rounded.pill}` (100px); new icon plates default to `{rounded.full}`. Cards use `{rounded.xl}`.
3. 备选案文作为单独的条目在 `components:` 块。
4. 使用 `{token.refs}` 到处都是,从不内含六分法。
5. Hover state never documented. Only Default and Active/Pressed.
6. 库因巴斯游戏 400 用于显示的 ConbaseSans 软件 400/600/700 每一个号码都写着"库恩巴索摩诺"
7. Coinbase 蓝色仍然稀少——每个乐队一两个蓝色的时刻.

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。



**中文初译与保留英文 · 待复核**

- 库因巴斯迪斯佩克、库因巴斯桑斯、库因巴斯莫诺获得许可证; Inter 和 JetBrains Mono 被记录为替代物。
- 产品内部交易表面(订单书,图表,订单表)在登录墙后——本文件只涵盖营销.
- 动画时间超出范围.
- 形式验证状态超出焦点,在捕获的表面看不到。
- 黄角只出现在比特币资产格莱弗插图中;仅作为说明性文件记录.

## 设计词元原值

```yaml
---
version: alpha
name: Coinbase-design-analysis
description: An institutional-grade crypto exchange whose marketing surfaces read like a quietly-confident financial-services brand. The base canvas is pure white; Coinbase Blue (`#0052ff`) is the single brand voltage, used scarcely on primary CTAs, signature glyphs, and inline accent moments. Type runs Coinbase's licensed CoinbaseDisplay (display) and CoinbaseSans (body) at modest weights — display sits at weight 400 not 700, signaling editorial calm rather than fintech-bombastic. Page rhythm rotates between bright white sections, soft gray elevation bands, and full-bleed dark editorial heroes (`#0a0b0d`) carrying product-ui mockup cards. Iconography is geometric and minimal; depth comes from card-on-card layering, never decorative shadows.

colors:
  primary: "#0052ff"
  primary-active: "#003ecc"
  primary-disabled: "#a8b8cc"
  ink: "#0a0b0d"
  body: "#5b616e"
  body-strong: "#0a0b0d"
  muted: "#7c828a"
  muted-soft: "#a8acb3"
  hairline: "#dee1e6"
  hairline-soft: "#eef0f3"
  canvas: "#ffffff"
  surface-soft: "#f7f7f7"
  surface-card: "#ffffff"
  surface-strong: "#eef0f3"
  surface-dark: "#0a0b0d"
  surface-dark-elevated: "#16181c"
  on-primary: "#ffffff"
  on-dark: "#ffffff"
  on-dark-soft: "#a8acb3"
  semantic-up: "#05b169"
  semantic-down: "#cf202f"
  accent-yellow: "#f4b000"

typography:
  display-mega:
    fontFamily: "'Coinbase Display', -apple-system, system-ui, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
    fontSize: 80px
    fontWeight: 400
    lineHeight: 1.0
    letterSpacing: -2px
  display-xl:
    fontFamily: "'Coinbase Display', sans-serif"
    fontSize: 64px
    fontWeight: 400
    lineHeight: 1.0
    letterSpacing: -1.6px
  display-lg:
    fontFamily: "'Coinbase Display', sans-serif"
    fontSize: 52px
    fontWeight: 400
    lineHeight: 1.0
    letterSpacing: -1.3px
  display-md:
    fontFamily: "'Coinbase Display', sans-serif"
    fontSize: 44px
    fontWeight: 400
    lineHeight: 1.09
    letterSpacing: -1px
  display-sm:
    fontFamily: "'Coinbase Sans', sans-serif"
    fontSize: 36px
    fontWeight: 400
    lineHeight: 1.11
    letterSpacing: -0.5px
  title-lg:
    fontFamily: "'Coinbase Sans', sans-serif"
    fontSize: 32px
    fontWeight: 400
    lineHeight: 1.13
    letterSpacing: -0.4px
  title-md:
    fontFamily: "'Coinbase Sans', sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.33
    letterSpacing: 0
  title-sm:
    fontFamily: "'Coinbase Sans', sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: 0
  body-md:
    fontFamily: "'Coinbase Sans', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-strong:
    fontFamily: "'Coinbase Sans', sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.5
    letterSpacing: 0
  body-sm:
    fontFamily: "'Coinbase Sans', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  caption:
    fontFamily: "'Coinbase Sans', sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  caption-strong:
    fontFamily: "'Coinbase Sans', sans-serif"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.5
    letterSpacing: 0
  number-display:
    fontFamily: "'Coinbase Mono', 'Coinbase Sans', monospace"
    fontSize: 18px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  button:
    fontFamily: "'Coinbase Sans', sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.15
    letterSpacing: 0
  nav-link:
    fontFamily: "'Coinbase Sans', sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0

rounded:
  none: 0px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  pill: 100px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  base: 16px
  md: 20px
  lg: 24px
  xl: 32px
  xxl: 48px
  section: 96px

components:
  top-nav-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.nav-link}"
    height: 64px
  top-nav-on-dark:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.nav-link}"
    height: 64px
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 12px 20px
    height: 44px
  button-primary-active:
    backgroundColor: "{colors.primary-active}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.pill}"
  button-primary-disabled:
    backgroundColor: "{colors.primary-disabled}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.pill}"
  button-secondary-light:
    backgroundColor: "{colors.surface-strong}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 12px 20px
    height: 44px
  button-secondary-dark:
    backgroundColor: "{colors.surface-dark-elevated}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 12px 20px
    height: 44px
  button-outline-on-dark:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 11px 19px
    height: 44px
  button-tertiary-text:
    backgroundColor: transparent
    textColor: "{colors.primary}"
    typography: "{typography.button}"
  button-pill-cta:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 16px 32px
    height: 56px
  hero-band-dark:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-mega}"
    padding: 96px
  hero-band-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-mega}"
    padding: 96px
  product-ui-card-dark:
    backgroundColor: "{colors.surface-dark-elevated}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.xl}"
    padding: 32px
  product-ui-card-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    padding: 32px
  feature-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.title-md}"
    rounded: "{rounded.xl}"
    padding: 32px
  asset-row:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    padding: 16px 0
  price-up-cell:
    backgroundColor: transparent
    textColor: "{colors.semantic-up}"
    typography: "{typography.number-display}"
  price-down-cell:
    backgroundColor: transparent
    textColor: "{colors.semantic-down}"
    typography: "{typography.number-display}"
  pricing-tier-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: 32px
  pricing-tier-featured:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: 32px
  cta-band-dark:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-lg}"
    padding: 96px
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 14px 16px
    height: 48px
  search-input-pill:
    backgroundColor: "{colors.surface-strong}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.pill}"
    padding: 12px 20px
    height: 44px
  badge-pill:
    backgroundColor: "{colors.surface-strong}"
    textColor: "{colors.ink}"
    typography: "{typography.caption-strong}"
    rounded: "{rounded.pill}"
    padding: 4px 12px
  asset-icon-circular:
    backgroundColor: "{colors.surface-strong}"
    rounded: "{rounded.full}"
    size: 32px
  footer-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
    padding: 64px 48px
  footer-link:
    backgroundColor: transparent
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
  legal-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.muted}"
    typography: "{typography.caption}"
---
```
