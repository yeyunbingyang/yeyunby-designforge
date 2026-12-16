# Raycast · 设计规范

**中文导读与初译**　按主题对应英文主稿。技术字面量、表格和难以确认的段落保留英文。译文待人工校订。

## 概览

> **中文导读**　近黑底板用细分隔线归类命令。选中行和快捷键提示保持在视线范围内。



**中文初译与保留英文 · 待复核**

Raycast销售网站读作扩展产品截图。 界面框架是销售规模的内产指挥调色板:纯近黑页面底色( )`{colors.canvas}` — `#07080a`),细边线 1px 边框( E)`{colors.hairline}` — `#242728`),命令式纸牌,在中间有圆角 6 和 16px, Inter 带有打印 **编号03 启用全站台的样式集** (一个单一字符——候补字符) `g` ——这样就 Raycast一种白色的CTA胶囊形 将每个主动作锁定在原处 以及小片饱和强调色 保留给分类插图

该系统实际上有一个表面模式——暗色,有一个微弱的三步式表面梯子(`{colors.canvas}` → `{colors.surface}` → `{colors.surface-elevated}` → `{colors.surface-card}`) 携带卡片,卡片面板,以及密钥盖格莱弗背景。签名装饰刻度是 **红色对角- 斜线梯度带** 跨越主页的主角顶端,作为头条后面的发射屏形模具(唯一一次饱和红色出现在界面框架上),在那个单一时刻之外,界面框架中的颜色被保留给扩展内类的强调色和特征插图:Hacker News 黄色, Slack 红色 Linear 绿色,信息蓝色。

The design philosophy is "the marketing page is the product." Section rhythm is generous (`{spacing.section}` 96px) but the page never breaks tonal continuity — the whole site sits in one continuous dark mode, full-bleed product UI screenshots show Raycast's actual command palette / store / AI chat surfaces, and the typography ligature settings (`ss03`) are inherited from the in-product app's text rendering.

**关键特征 :**
- 单色暗面模式,带有 4- 步态表面梯度: `{colors.canvas}` (#07080a) → `{colors.surface}` (#0d0d0d) → `{colors.surface-elevated}` (#101111) → `{colors.surface-card}` (#121212)
- 白CTA药(`{colors.primary}` — #ffffff)是普遍的首要行动;其他一切都是单色的暗色.
- Inter 打印为 `font-feature-settings: "calt", "kern", "liga", "ss03"` 启用全站点的 Ss03 备选 `g` 也是品牌声音的一部分
- 细边线 1px 边框( E)`{colors.hairline}` — #242728) 携带每张牌边缘;系统中没有投影
- Multi-radius card vocabulary: `{rounded.sm}` (6px) for keycaps, `{rounded.md}` (8px) for buttons and small cards, `{rounded.lg}` (10px) for feature cards, `{rounded.xl}` (16px) for hero command-palette mockup containers
- 饱和类强调色(`{colors.accent-yellow}` 黑客新闻公司 `{colors.accent-red}` 资源 Slack/Apple, `{colors.accent-green}` 用于生产工具, `{colors.accent-blue}` 缩写为“在信息中”),只显示在扩展图片内——从未出现在界面框架上。
- Signature red diagonal-stripe gradient band at the very top of the hero — three angled stripes in `{colors.hero-stripe-start}` → `{colors.hero-stripe-end}`, used once per page maximum

## 配色

> **中文导读**　先看主色 `#ffffff`，再对照以下色值在背景、文字和操作中的分工。`primary`（#ffffff）、`primary-pressed`（#e8e8e8）、`on-primary`（#000000）、`ink`（#f4f4f6）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#ffffff` | `主要操作` |
| `primary-pressed` | `#e8e8e8` | `主要操作` |
| `on-primary` | `#000000` | `对应背景上的前景色` |
| `ink` | `#f4f4f6` | `文字与图形` |
| `body` | `#cdcdcd` | `正文` |
| `charcoal` | `#d3d3d4` | `专用色，参照下文` |
| `mute` | `#9c9c9d` | `专用色，参照下文` |
| `ash` | `#6a6b6c` | `专用色，参照下文` |
| `stone` | `#434345` | `专用色，参照下文` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-dark-mute` | `rgba(255,255,255,0.72)` | `对应背景上的前景色` |
| `canvas` | `#07080a` | `画布` |
| `surface` | `#0d0d0d` | `界面表面` |
| `surface-elevated` | `#101111` | `界面表面` |
| `surface-card` | `#121212` | `界面表面` |
| `button-fg` | `#18191a` | `专用色，参照下文` |
| `hairline` | `#242728` | `细边线` |
| `hairline-soft` | `rgba(255,255,255,0.08)` | `细边线` |
| `hairline-strong` | `rgba(255,255,255,0.16)` | `细边线` |
| `accent-blue` | `#57c1ff` | `强调` |
| `accent-blue-soft` | `rgba(87,193,255,0.15)` | `强调` |
| `accent-red` | `#ff6161` | `强调` |
| `accent-red-soft` | `rgba(255,97,97,0.15)` | `强调` |
| `accent-green` | `#59d499` | `强调` |
| `accent-green-soft` | `rgba(89,212,153,0.15)` | `强调` |
| `accent-yellow` | `#ffc533` | `强调` |
| `accent-yellow-soft` | `rgba(255,197,51,0.15)` | `强调` |
| `hero-stripe-start` | `#ff5757` | `专用色，参照下文` |
| `hero-stripe-end` | `#a1131a` | `专用色，参照下文` |
| `key-bg-start` | `#121212` | `专用色，参照下文` |
| `key-bg-end` | `#0d0d0d` | `专用色，参照下文` |

**中文初译与保留英文 · 待复核**

> **Source pages:** `/` (home), `/store` (extension marketplace), `/core-features/ai` (feature page), `/pricing` (plan tiers), `/thomas/hacker-news` (single extension detail). The chrome palette is identical across all five pages — the dark surface ladder, hairline borders, white CTA, and ss03-enabled typography are the same on every page.

### 品牌色与强调色
- **白色** (`{colors.primary}` — `#ffffff`:通用的初级CTA避孕药背景. "下载"/"安装扩展"/"Get Pro"——每个初级动作都携带.
- **白色按键** (`{colors.primary-pressed}` — `#e8e8e8`:按下-状态为主药——一个单调.
- **小学** (`{colors.on-primary}` — `#000000`:白色的CTA上纯黑色文本——只有黑色作为文本出现在系统中.

### 界面表面
- **页面底色** (`{colors.canvas}` — `#07080a`:纯-近黑页背景,每页的主导面.
- **界面表面** (`{colors.surface}` — `#0d0d0d`:卡片和高架面板背景——比页面底色轻一个诺奇.
- **地面升华** (`{colors.surface-elevated}` — `#101111`): button-tertiary 满, text-input 满, store-search-bar 满, pill-tab-active 满座。
- **表面卡片** (`{colors.surface-card}` — `#121212`): app-icon-tile 尾部,键盘填充,命令-盘列悬浮。
- **Button FG (in-card)** (`{colors.button-fg}` — `#18191a`): rare deep-card variant used inside featured pricing tier card backgrounds.
- **细边线** (`{colors.hairline}` — `#242728`: 普遍性 1px 纸牌边框,每页都夹着每张纸牌边框
- **柔软的细边线** (`{colors.hairline-soft}` — `rgba(255,255,255,0.08)`:甚至半透明超像覆盖上更微弱的边界.
- **发条坚固** (`{colors.hairline-strong}` — `rgba(255,255,255,0.16)`: 强壮 1px 平分,正常细边线读作太软。

### 文字颜色
- **墨水( 墨水 )** (`{colors.ink}` — `#f4f4f6`: 暗布上的主头条,略为淡白,以图与近黑背景的通体一致性.
- **体质** (`{colors.body}` — `#cdcdcd`:默认段落文本和内线链接颜色.
- **木炭矿** (`{colors.charcoal}` — `#d3d3d4`: 浅色的更亮身体,其中墨水读音太软.
- **静音** (`{colors.mute}` — `#9c9c9d`:元数据,页脚链接文本,副标题.
- **灰尘** (`{colors.ash}` — `#6a6b6c`: 禁用状态文本,最小强调的效用.
- **石头** (`{colors.stone}` — `#434345`: 最小强调标题文本和禁用的图标颜色。
- **黑暗时** (`{colors.on-dark}` — `#ffffff`:交互式状态主文本(按钮标签,焦点标签).
- **暗哑** (`{colors.on-dark-mute}` — `rgba(255,255,255,0.72)`: 暗面半透明二次文字.

### 语义色
- **蓝天** (`{colors.accent-blue}` — `#57c1ff`) + **软** (`{colors.accent-blue-soft}` — `rgba(87,193,255,0.15)`:信息与信息徽章——内用特征插图和稀有的"新"胶囊形.
- **红调** (`{colors.accent-red}` — `#ff6161`) + **软** (`{colors.accent-red-soft}` — `rgba(255,97,97,0.15)`:破坏性/误差指标+ Slack/Apple 扩展插图中的类别强调色。
- **青绿** (`{colors.accent-green}` — `#59d499`) + **软** (`{colors.accent-green-soft}` — `rgba(89,212,153,0.15)`: 扩展插图中成功状态+生产力类别强调色.
- **黄褐色** (`{colors.accent-yellow}` — `#ffc533`) + **软** (`{colors.accent-yellow-soft}` — `rgba(255,197,51,0.15)`:"警告"语义+"黑客新闻"橙黄色,作为主页首屏中最突出的强调色插图出现.

### 品牌渐变
- **首屏们 Stripe 渐变** ——三条对角红条纹层跨主页首屏顶端,从. `{colors.hero-stripe-start}` (`#ff5757`改为: `{colors.hero-stripe-end}` (`#a1131a`),系统在界面框架上唯一的色度梯度——每页最大使用一次,并保留给首屏发射-散弹瞬间.
- **键首梯度** ——小键格背景使用微妙的 linear- 毕业从 `{colors.key-bg-start}` (`#121212`改为: `{colors.key-bg-end}` (`#0d0d0d`),该数值表示 Raycast键盘盖UI的微弱 3戴基的感觉。

## 字体排版

> **中文导读**　标题样张使用 `Inter`，字号 `64px`，字重 `600`，行高 `1.1`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `Inter` | `64px` | `600` | `1.1` | `0` |
| `display-lg` | `Inter` | `56px` | `500` | `1.17` | `0.2px` |
| `heading-xl` | `Inter` | `24px` | `500` | `1.6` | `0.2px` |
| `heading-lg` | `Inter` | `22px` | `500` | `1.15` | `0` |
| `heading-md` | `Inter` | `20px` | `500` | `1.4` | `0.2px` |
| `heading-sm` | `Inter` | `18px` | `500` | `1.4` | `0.2px` |
| `body-lg` | `Inter` | `18px` | `400` | `1.6` | `0` |
| `body-md` | `Inter` | `16px` | `400` | `1.6` | `0` |
| `body-strong` | `Inter` | `16px` | `500` | `1.4` | `0.2px` |
| `body-sm` | `Inter` | `14px` | `400` | `1.6` | `0` |
| `body-sm-strong` | `Inter` | `14px` | `500` | `1.6` | `0.2px` |
| `caption-md` | `Inter` | `13px` | `400` | `1.4` | `0.1px` |
| `caption-sm` | `Inter` | `12px` | `400` | `1.5` | `0.4px` |
| `link-md` | `Inter` | `16px` | `500` | `1.4` | `0.3px` |
| `button-md` | `Inter` | `14px` | `500` | `1.6` | `0.2px` |

**中文初译与保留英文 · 待复核**

### 字体族
**Inter** is the system's primary face, loaded with the `Inter Fallback` system fallback variant. Critically, Raycast enables `font-feature-settings: "calt", "kern", "liga", "ss03"` site-wide — the **ss03 stylistic set** swaps in Inter's alternate `g` glyph (single-story open `g`), which is the brand's signature typographic detail. Standard ligatures (`liga`), kerning (`kern`), and contextual alternates (`calt`) are also active. The display tier additionally enables `ss02` and `ss08` and disables standard `liga` to render the hero "Raycast Pro" wordmark with its distinctive geometric construction.

根本没有 monospace 内含外使用的面额 `<code>` 文档中的芯片; 营销页面使用 Inter 给一切。

### 字号层级

| Token | Size | Weight | Line Height | Letter Spacing | Use |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 64px | 600 | 1.1 | 0 | Hero "Built for the perfect tools" / "The new way to..." headline (with `liga: 0`, `ss02`, `ss08`) |
| `{typography.display-lg}` | 56px | 500 | 1.17 | 0.2px | Section headline ("Explore", "Pricing", store hero "Store") |
| `{typography.heading-xl}` | 24px | 500 | 1.6 | 0.2px | Sub-section heading, pricing-tier name |
| `{typography.heading-lg}` | 22px | 500 | 1.15 | 0 | Mid-section feature heading |
| `{typography.heading-md}` | 20px | 500 | 1.4 | 0.2px | Card group title, in-card heading |
| `{typography.heading-sm}` | 18px | 500 | 1.4 | 0.2px | Small heading, extension card title |
| `{typography.body-lg}` | 18px | 400 | 1.6 | 0 | Pricing tier description, hero subtitle |
| `{typography.body-md}` | 16px | 400 | 1.6 | 0 | Default body, paragraph text |
| `{typography.body-strong}` | 16px | 500 | 1.4 | 0.2px | Inline emphasis, primary nav link |
| `{typography.body-sm}` | 14px | 400 | 1.6 | 0 | Card description, secondary copy |
| `{typography.body-sm-strong}` | 14px | 500 | 1.6 | 0.2px | In-card label, table-header text |
| `{typography.caption-md}` | 13px | 400 | 1.4 | 0.1px | Caption, metadata |
| `{typography.caption-sm}` | 12px | 400 | 1.5 | 0.4px | Smallest utility text, badge label |
| `{typography.link-md}` | 16px | 500 | 1.4 | 0.3px | Inline body anchor link |
| `{typography.button-md}` | 14px | 500 | 1.6 | 0.2px | Standard button label |

### 原则
等级制度在 1.6- 身体和一具高线梯子 1.1–1.4 用于显示/标题的梯子。 Letter-spacing 始终是积极的(0.1–0.4px)——略开类型——它给出了: Raycast界面框架是空气质量的 体型虽然深色。 `ss03` 风格化的套装是品牌最独特的印刷细节;没有它,身体面部就完全一样的变质了. Inter 输了 Raycast签名渲染。

### 替代字体
Inter is open-source and Google-Fonts-hosted; load it directly. To preserve the brand's signature look, you must enable `font-feature-settings: "calt", "kern", "liga", "ss03"` on the body element. Without `ss03`, the typography is recognizably "Inter default" rather than "Raycast." On systems where Inter cannot be loaded, the documented fallback is `Inter Fallback` (a self-hosted variant) → `system-ui`. **JetBrains Mono** or **Geist Mono** are acceptable substitutes for inline code chips when needed, though Raycast's marketing chrome rarely uses code-styled text.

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
| `xxl` | `32px` |
| `section` | `96px` |

**中文初译与保留英文 · 待复核**

### 间距系统
- **基部单位:** 8px (与 2/4/12px 步骤,以填补内在的紧缺。
- **托肯斯(前题):** `{spacing.xxs}` (2px) · `{spacing.xs}` (4px) · `{spacing.sm}` (8px) · `{spacing.md}` (12px) · `{spacing.lg}` (16px) · `{spacing.xl}` (24px) · `{spacing.xxl}` (32px) · `{spacing.section}` (96px).
- **Universal section rhythm:** every page in the set uses `{spacing.section}` (96px) as the vertical gap between major content blocks. Card grids use `{spacing.lg}` (16px) gutters; in-card padding sits at `{spacing.xl}` (24px) for feature cards and `{spacing.lg}` (16px) for store extension cards.

### 网格与容器
- **最大 width:** ~1240px content area at desktop with 24px gutters (~48px at ultrawide). Hero command-palette mockups run wider (~1080px) with the page background extending to full bleed.
- **存储扩展名 grid:** 2-up at desktop with rows of 2 cards stacked, collapsing to 1-up at mobile. Each card is a horizontal layout with a large square app icon at the left and copy + Install button at the right.
- **定价等级 grid:** 3-up at desktop (Free / Pro / Pro+Advanced AI), collapsing to 1-up stacked at mobile.
- **特性扩展卡 grid:** 3-up at desktop in the "Featured" row at the top of the store page.
- **比较表:** 等级牌以下的定价页面全宽—— 5-栏表(Free / Pro / Advanced AI / Custom for Teams / Entertainment),有特征行.
- **Footer:** 6-column horizontal link grid at desktop, collapsing to 2-up at tablet and 1-up at mobile.

### 留白规则
Whitespace is generous and the canvas is uninterrupted. Sections sit 96px apart with no decorative dividers between them — the dark canvas continues edge-to-edge from hero to footer. Inside a section, content is left-aligned in a tight column, with command-palette mockup imagery occupying the right 50–60% of the band on home-page feature rows. The signature decorative element — the red diagonal-stripe gradient band — only appears in the very first hero band; from the second section down, the page is monochrome dark.

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。



**中文初译与保留英文 · 待复核**

| Level | Treatment | Use |
|---|---|---|
| 0 — Flat | No border, no shadow | Default for canvas-on-canvas blocks, hero text, footer body |
| 1 — Hairline border | 1px solid `{colors.hairline}` (#242728) | Every card on `{colors.surface}`, store extension card, pricing tier card |
| 2 — Hairline strong | 1px solid `{colors.hairline-strong}` | Stronger inline divider, table-row separator on the comparison table |
| 3 — Surface ladder elevation | `{colors.canvas}` → `{colors.surface}` → `{colors.surface-elevated}` → `{colors.surface-card}` | Multi-step background-color ladder used to create elevation without shadows |

系统根本没有滴影高地. 深度完全由表面-颜色梯度构建:每个深尺度的 Notch 轻机读作接近查看器的一步.

### 装饰性深度
深度来自产品图像和单张 stripe- 毕业乐队:
- **首屏们 stripe 渐变** ——三条对角红条纹(.`{colors.hero-stripe-start}` → `{colors.hero-stripe-end}`) 分层跨主页首屏乐队,引出一个发射-banner / 运动-blur效果. 系统标志装饰的瞬间.
- **Command-palette mockups** — full-fidelity Raycast in-product UI screenshots (the actual Spotlight-style overlay with rounded keycaps, command rows, and accent-color glyphs) sitting inside the home-page hero and feature rows. These ARE the brand decoration.
- **应用程序图标牌** ——小额 48–64px 圆角牌砖块显示真实的应用图标(Slack, Spotify, Figma, Notion, Linear,"黑客新闻") 内置商店和特色插画.
- **键盘格片** ——微妙的梯度填充键盘盖格法,用于内含键盘快捷键(例如,. `⌘ K`), 出现晕厥 `{colors.key-bg-start}` → `{colors.key-bg-end}` linear 梯度表示物理键表面。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（4px）、`sm`（6px）、`md`（8px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `4px` |
| `sm` | `6px` |
| `md` | `8px` |
| `lg` | `10px` |
| `xl` | `16px` |
| `full` | `9999px` |

**中文初译与保留英文 · 待复核**

### 圆角层级

| Token | Value | Use |
|---|---|---|
| `{rounded.none}` | 0px | Hero band, primary nav, footer, full-bleed structural surfaces |
| `{rounded.xs}` | 4px | Keycap glyphs, badge-pro chips, small inline tags |
| `{rounded.sm}` | 6px | Command-palette row, inline buttons, micro chips |
| `{rounded.md}` | 8px | Standard buttons, text inputs, store search bar, app-icon tiles, store extension card |
| `{rounded.lg}` | 10px | Feature card, command-palette mockup card, pricing tier card |
| `{rounded.xl}` | 16px | Large hero command-palette mockup container, oversized feature panel |
| `{rounded.full}` | 9999px | Pill-tab chips, avatar circles |

半径词汇群紧密地在 4 和 16px, 以大多数界面框架在 6–10px系统从未平坦(0px)在牌上,从未超过 16px 惟圆圆丸.

### 图片形状
There is no traditional photography. Visual elements are limited to:
- **命令-盘式模型** ——完全忠诚. Raycast 用户界面截图 16:9 或 4:3 内侧 `{rounded.xl}` (16px(a) 集装箱。
- **应用程序图标牌** — 48–64px 平方圆 `{rounded.md}` (8px),显示真实的应用程序图标.
- **幻象圆圈** — 32–40px 时 间 `{rounded.full}` 用于扩展作者属性。
- **Hero stripe gradient** — full-bleed wash with no aspect ratio.

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“搜索并执行本地命令”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 8px 16px · 高度 36px` |
| `button-primary-pressed` | `背景色 {colors.primary-pressed} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.md}` |
| `button-secondary` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 8px 16px · 高度 36px` |
| `button-tertiary` | `背景色 {colors.surface-elevated} · 文字色 {colors.on-dark} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 8px 16px · 高度 36px` |
| `button-disabled` | `背景色 {colors.surface-elevated} · 文字色 {colors.ash} · 圆角 {rounded.md}` |
| `install-button` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 6px 14px` |
| `text-input` | `背景色 {colors.surface-elevated} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 8px 12px · 高度 36px` |
| `text-input-focused` | `背景色 {colors.surface-elevated} · 文字色 {colors.on-dark} · 圆角 {rounded.md}` |
| `store-search-bar` | `背景色 {colors.surface-elevated} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 10px 16px · 高度 44px` |
| `command-palette-row` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 6px 10px` |
| `command-palette-row-active` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.sm}` |
| `pill-tab` | `背景色 transparent · 文字色 {colors.body} · 排版 {typography.body-sm} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `pill-tab-active` | `背景色 {colors.surface-elevated} · 文字色 {colors.on-dark} · 排版 {typography.body-sm} · 圆角 {rounded.full}` |
| `badge-pro` | `背景色 {colors.surface-elevated} · 文字色 {colors.on-dark-mute} · 排版 {typography.caption-sm} · 圆角 {rounded.xs} · 内边距 2px 6px` |
| `badge-info-soft` | `背景色 {colors.accent-blue-soft} · 文字色 {colors.accent-blue} · 排版 {typography.caption-sm} · 圆角 {rounded.xs} · 内边距 2px 8px` |
| `keycap` | `背景色 {colors.surface-card} · 文字色 {colors.body} · 排版 {typography.caption-md} · 圆角 {rounded.xs} · 内边距 1px 6px · 高度 20px` |
| `command-palette-card` | `背景色 {colors.surface} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 0px` |
| `feature-card-dark` | `背景色 {colors.surface} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `feature-card-elevated` | `背景色 {colors.surface-elevated} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `store-extension-card` | `背景色 {colors.surface} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 16px` |
| `pricing-tier-card` | `背景色 {colors.surface} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `pricing-tier-card-featured` | `背景色 {colors.surface-elevated} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `hero-stripe-band` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.display-xl} · 圆角 {rounded.none} · 内边距 96px 48px` |
| `app-icon-tile` | `背景色 {colors.surface-card} · 圆角 {rounded.md} · size 48px` |
| `app-icon-tile-large` | `背景色 {colors.surface-card} · 圆角 {rounded.md} · size 64px` |
| `primary-nav` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.body-sm-strong} · 圆角 {rounded.none} · 高度 56px` |
| `footer-section` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-sm} · 圆角 {rounded.none} · 内边距 64px 48px` |
| `link-inline` | `文字色 {colors.on-dark} · 排版 {typography.link-md}` |

**中文初译与保留英文 · 待复核**

> **No hover states documented** per system policy. Each spec covers Default and Active/Pressed only.

### 按钮

**`button-primary`** ——普及性 Raycast 反恐中心
- Background `{colors.primary}` (white), text `{colors.on-primary}` (black), type `{typography.button-md}`, padding `8px 16px`, height ~36px, rounded `{rounded.md}`.
- 用于"下载"(Download)sticky top-nav CTA),"Get Pro","Install"——每一个跨表面的初级动作.
- 国家住在这里 `button-primary-pressed` ——背景暗淡到 `{colors.primary-pressed}`.

**`button-secondary`** — transparent 文本按钮
- Background transparent, text `{colors.on-dark}`, type `{typography.button-md}`, padding `8px 16px`, height ~36px, rounded `{rounded.md}`.
- 下划线动作:"签名"(顶部导航),"更多学习~","View on" GitHub".

**`button-tertiary`** 软表面按钮
- Background `{colors.surface-elevated}`, text `{colors.on-dark}`, type `{typography.button-md}`, padding `8px 16px`, height ~36px, rounded `{rounded.md}`.
- 中线:"看样演示","视线扩展","管理"的按钮在卡片内部.

**`button-disabled`**
- Background `{colors.surface-elevated}`, text `{colors.ash}` — dim utility state.

**`install-button`** ——存储页安装胶囊形.
- Background transparent with 1px solid `{colors.hairline-strong}` border, text `{colors.on-dark}`, type `{typography.button-md}`, padding `6px 14px`, rounded `{rounded.md}`.
- 坐在每张店铺扩展卡的右侧边缘,并贴有"Install扩展"的标签.

### 过滤标签芯片( T)

**`pill-tab`** + **`pill-tab-active`** ——小滤波芯片条
- 默认 : transparent 文本, 文本 `{colors.body}`类型 `{typography.body-sm}`, 编译 `4px 10px`,四舍五入 `{rounded.full}`.
- 活动:背景翻转到 `{colors.surface-elevated}`文本中,请输入 `{colors.on-dark}` ——芯片"升降机"由一个表面的notch.
- 用于商店过滤行("All Expletes","最近添加","Most Popular")和类似分区控件.

**`badge-pro`** 小型Pro/Plan标签
- Background `{colors.surface-elevated}`, text `{colors.on-dark-mute}`, type `{typography.caption-sm}`, padding `2px 6px`, rounded `{rounded.xs}`.
- 内置定价等级卡的"Pro"/"Pro+"/"免费"等级指标.

**`badge-info-soft`** ——半透明信息芯片
- Background `{colors.accent-blue-soft}`, text `{colors.accent-blue}`, type `{typography.caption-sm}`, padding `2px 8px`, rounded `{rounded.xs}`.
- 稀有的"新"/"Beta"内含标记.

### 输入框与表单

**`text-input`** + **`text-input-focused`**
- Default: background `{colors.surface-elevated}`, text `{colors.on-dark}`, 1px solid `{colors.hairline}`, type `{typography.body-md}`, padding `8px 12px`, height ~36px, rounded `{rounded.md}`.
- 焦点:同一表面; 1px 边框变为 `{colors.hairline-strong}` ——微妙的亮度而非彩色的戒指.

**`store-search-bar`** ——存储页面搜索字段
- Background `{colors.surface-elevated}`, text `{colors.on-dark}`, type `{typography.body-md}`, padding `10px 16px`, height ~44px, rounded `{rounded.md}`.
- 坐在商店页面的顶端,左边有一个放大镜图标,“搜索商店...” 占位符。 其高度略高于标准 。 `text-input`.

### 卡片与容器

**`command-palette-card`** ——主页首屏指挥-palette模型
- 集装箱:背景 `{colors.surface}`, 1px 固态 `{colors.hairline}`, 编译 0 (模拟内容填充卡),四舍五入 `{rounded.lg}` 或 `{rounded.xl}` 取决于首屏的大小。
- Layout: top header strip with macOS traffic-light dots + a search input row, body with a vertical stack of `{component.command-palette-row}` items, bottom-right keycap hint cluster.

**`command-palette-row`** + **`command-palette-row-active`** 命令调色板内单行
- 默认 : transparent 文本, 文本 `{colors.on-dark}` 输入 `{typography.body-md}`, 编译 `6px 10px`,四舍五入 `{rounded.sm}`.
- Active: background `{colors.surface-card}` (one notch lighter than the surrounding palette card) — the selection state.
- Each row contains a small app-icon tile + label + optional keycap shortcut at the right edge.

**`feature-card-dark`** ——标准产品特色卡.
- 集装箱:背景 `{colors.surface}`, 1px 固态 `{colors.hairline}`, 编译 `{spacing.xl}` (24px),四舍五入 `{rounded.lg}`.
- 用于 2- 或 说 3- 家庭和专题网页上的网格——将一个小产品模拟或应用相机排成一排,并附有体型副本和“更多学习” `{component.button-secondary}`.

**`feature-card-elevated`** — slightly-elevated variant
- Same chrome as `feature-card-dark` but background flips to `{colors.surface-elevated}` — used to break visual rhythm in alternating feature rows.

**`store-extension-card`** ——存储页扩展卡
- 集装箱:背景 `{colors.surface}`, 1px 固态 `{colors.hairline}`, 编译 `{spacing.lg}` (16px),四舍五入 `{rounded.md}`.
- 版式 : 48px `{component.app-icon-tile}` 左侧,名称的垂直堆栈+代理作者元数据+ 1- 中心线条描述, `{component.install-button}` 右侧边缘

**`pricing-tier-card`** ——定价计划卡(默认等级).
- 集装箱:背景 `{colors.surface}`, 1px 固态 `{colors.hairline}`, 编译 `{spacing.xl}` (24px),四舍五入 `{rounded.lg}`.
- Layout: tier name in `{typography.heading-xl}` (24px), price in larger numeric in `{typography.display-lg}`, body description in `{typography.body-lg}`, CTA `{component.button-primary}` (or `{component.button-secondary}` for free tier), feature checklist with `✓` glyphs.

**`pricing-tier-card-featured`** 中间的“Pro”等级
- 同样的界面框架,但背景翻转到 `{colors.surface-elevated}` (一个noch打火机)——唯一能将突出的等级与周围的牌区分开的视觉提示.

**`hero-stripe-band`** ——主页红字首屏. stripe 渐变
- Background `{colors.canvas}` with three diagonal red stripes layered across the top half (`{colors.hero-stripe-start}` → `{colors.hero-stripe-end}`).
- Padding `{spacing.section}` 96px vertical / 48px horizontal, rounded `{rounded.none}`.
- 将主角头条带入 `{typography.display-xl}` 和单曲 `{component.button-primary}` "下载"CTA.

### 装饰性

**`app-icon-tile`** ——小额 48px 平方应用程序图标
- Background `{colors.surface-card}`, padding 0 (icon fills the tile), rounded `{rounded.md}`, size 48×48.
- 用于命令-palette行和存储扩展卡.

**`app-icon-tile-large`** — 64px 特性变体
- 相同但时间 64×64。用于特别的商店卡和主页首屏插图行。

**`keycap`** ——键盘快捷键
- Background `{colors.surface-card}` with a subtle linear gradient `{colors.key-bg-start}` → `{colors.key-bg-end}`, text `{colors.body}` in `{typography.caption-md}`, padding `1px 6px`, height ~20px, rounded `{rounded.xs}`.
- 线性命令- palette 快捷键提示 `⌘ K`, `⏎`, `Esc`。“物理键”的签名在平面暗布上产生感觉。

### 导航

**`primary-nav`**
- Background `{colors.canvas}`, text `{colors.on-dark}`, height ~56px, type `{typography.body-sm-strong}`, rounded `{rounded.none}`, with a 1px `{colors.hairline}` bottom rule.
- Layout (desktop): Raycast wordmark at left, centered nav cluster ("Pro · AI · Store · Manual · Changelog · Blog · Pricing"), right cluster (Sign in link + the always-white `{component.button-primary}` "Download" CTA pill).

**顶部导航( 移动)**
- 汉堡菜单图标左侧, Raycast 中点为“ Download” 白色 CTA 胶囊形。 初等导航崩溃为从左侧滑动的全屏抽屉。

### Footer

**`footer-section`**
- Background `{colors.canvas}`, text `{colors.body}` in `{typography.body-sm}`, padding `64px 48px`, with a 1px `{colors.hairline}` top rule.
- Layout: 6-column horizontal link grid (Product · Core Features · Top Extensions · Company · Community · By Raycast) with column headers in `{typography.body-sm-strong}` `{colors.on-dark}` and link lists in `{typography.body-sm}` `{colors.body}`.
- Bottom row: small Raycast wordmark + a subscribe newsletter input field with `{component.button-primary}` "Subscribe" at the right.
- 脚步乐队的顶部有一道微弱的红色 stripe- 渐渐重复——小回声 首屏的对角 stripe 即时.

### 内置

**`link-inline`** ——体质-导引主机链接.
- `{colors.on-dark}` 文本默认不下划线; 突出点下划线。 内置体链接是全白的, 而不是一种锡色的强调色颜色, 使深色页面底色保持纯度。

## 设计建议与禁忌

> **中文导读**　应用到快捷启动时，保持“近黑细线命令面板”的视觉层次。用于海报画廊前，先复核信息密度与主操作的可见性。



**中文初译与保留英文 · 待复核**

### 建议做法
- 将整个站点以一个连续的暗模式渲染。 系统中没有光变体 。
- Use `{colors.primary}` (white pill) for every primary CTA. There is no second primary color — white IS the brand action.
- 建造从表面颜色梯度的高度(`{colors.canvas}` → `{colors.surface}` → `{colors.surface-elevated}` → `{colors.surface-card}`永远不要从阴影中消失
- 启用 `font-feature-settings: "calt", "kern", "liga", "ss03"` 身体元素上,这些ss03 备选 `g` 也是品牌身份的一部分。
- 锁定 a `{component.command-palette-card}` 装作首屏的影像 真实的 Raycast 联合调查局是品牌。
- 使用 `{component.keycap}` 格言内含以指示键盘快捷键。 subtle key- bg 梯度(`{colors.key-bg-start}` → `{colors.key-bg-end}`)是该品牌唯一的"深度"装饰.
- 准备金 `{colors.hero-stripe-start}` → `{colors.hero-stripe-end}` 首屏乐队每页红色梯度精确一次。 永远不要重复 stripe 页面中更深的梯度。
- 使用饱和类强调色( S)`{colors.accent-yellow}`, `{colors.accent-red}`, `{colors.accent-green}`, `{colors.accent-blue}`)只使用内部扩展和特征插图——从不使用界面框架按钮或文本.

### 应避免的做法
- Don't introduce a light mode. The system is dark-only by design.
- Don't add drop shadows on cards. Elevation is built from the surface ladder, not from shadows.
- Don't replace `{colors.primary}` (white) with a tinted accent for the primary CTA. Pure white is the brand action color.
- Don't use the saturated accent colors (`{colors.accent-yellow}`, `{colors.accent-red}`, `{colors.accent-green}`, `{colors.accent-blue}`) on text, buttons, or chrome surfaces. They belong inside extension illustrations.
- Don't repeat the hero stripe gradient outside the top hero band. The one-band rule is the system's restraint.
- Don't use Inter without the `ss03` feature flag enabled. The chrome will lose its signature voice.
- Don't pad cards with 32px+ on all sides. The system runs tight at 16–24px in-card padding.

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。



**中文初译与保留英文 · 待复核**

### 断点

| Name | Width | Key Changes |
|---|---|---|
| ultrawide | 1920px+ | Content max-width holds at 1240px; outer gutters grow to ~80px |
| desktop-large | 1440px | Default — 3-up pricing grid, 2-up store extension grid |
| desktop | 1280px | Same with narrower outer gutters |
| desktop-small | 1024px | 3-up pricing collapses to 2+1; primary nav remains horizontal |
| tablet | 768px | Pricing → 1-up stacked; primary nav becomes hamburger drawer |
| mobile | 480px | Single-column everything; hero `{typography.display-xl}` scales 64px → ~36px |
| mobile-narrow | 320px | Section padding tightens to 48px |

### 触控区域
All interactive elements meet WCAG AA at 36px+. `{component.button-primary}` and `{component.button-tertiary}` sit at 36px height with 16px padding. `{component.text-input}` sits at 36px. `{component.store-search-bar}` sits at 44px (above AAA). `{component.pill-tab}` is ~24–28px height with 10px padding extending to 36–40px tappable via inline padding (above AA but below AAA — intentional, the chips are compact). `{component.install-button}` sits at ~32px height with 14px padding.

### 窄屏布局调整
- **初等导航 :** 桌面水平组 – 平板汉堡抽屉 768px。白色的“下载”CTA在每一个断点都保持可见。
- **首屏命令- palette 模拟:** 桌面全真性 2- 列,左侧有副本 + 右侧有模拟 + 平板堆放,下方有模拟 + 移动模拟天平下至 ~80% 宽度。
- **存储扩展名 grid:** 2-up → 1-up at tablet.
- **定价等级 grid:** 3-up → 2+1 at desktop-small → 1-up stacked at tablet.
- **比较表:** 桌面全数 5-栏 ~ 平板横向卷轴 ~ 移动垂直卡堆每张卡有一层.
- **Footer:** 6-up link columns → 3-up at tablet → 2-up at mobile-landscape → 1-up at mobile.
- **科 科 padding:** `{spacing.section}` (96px(台式计算机) – 64px 平板电脑 48px 移动。
- **Hero headline:** `{typography.display-xl}` (64px) at desktop, scaling 56px / 44px / 36px down the breakpoint stack.

### 图片适配
系统里唯一的"形象"是产品 Raycast UI 截图和小型app-icon 资产 :
- **命令-盘式模型** 与容器一起流动的缩放; 产品内UI本身对每个断点具有响应性和重置性。
- **缩写** 留在原地 继续 48–64px fixed 大小,在每一断点上;它们用软的行块,以较窄的宽度包裹。
- **首屏们 stripe 渐变** 留在首屏乐队的顶端 与每一个断点 stripe 角度保留。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。



**中文初译与保留英文 · 待复核**

1. 一次聚焦一个组件。 调用其 YAML 条目并验证每个属性解析 。
2. 直接引用组件名称和符号( Q)`{colors.primary}`, `{component.button-primary-pressed}`, `{rounded.md}`)——不要用句子解释.
3. 运行 `npx @google/design.md lint DESIGN.md` 编辑后 - `broken-ref`, `contrast-ratio`,以及 `orphaned-tokens` 自动发出警告。
4. 添加新的变体作为单独的组件条目( Q)`-pressed`, `-disabled`, `-active`()——不要把他们埋在传言里.
5. 默认正文为 `{typography.body-md}` (16px / 400 / 1.6; 伸缩范围 `{typography.body-strong}` 用于强调; 储备金 `{typography.display-xl}` 严格来说是首屏乐队的
6. Keep `{colors.primary}` (white CTA pill) scarce per viewport — at most one solid white pill per fold.
7. When introducing a new component, ask whether it can be expressed with the existing surface-ladder + 8px-radius + ss03-Inter vocabulary before adding new tokens. The system's strength is that it almost never needs new ones.

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。



**中文初译与保留英文 · 待复核**

- **Mobile screenshots not captured** — responsive behavior synthesizes Raycast's mobile pattern (hamburger drawer, single-column grid, hero downscale) from desktop evidence and the breakpoint stack.
- **Hover states not documented** by system policy. Raycast's in-product app has rich hover behavior on command-palette rows that this document doesn't capture.
- **产品中的应用界面框架** (实际数) Raycast 运行于macOS上的发射装置)在营销截图中被引用,但没有作为单独的UI系统在这里被记录. 营销网站被记录;产品内应用表面是它自己的设计系统.
- **黑暗模式是唯一模式** ——在捕获的表面没有光变.
- **Form validation states** beyond the focused-input border treatment are not present in the captured surfaces.
- **认证的界面框架** (账号仪表板,计费设置,团队管理)不包含在抓取的页面中.

## 设计词元原值

```yaml
---
version: alpha
name: Raycast-design-analysis
analysis: "A dark-canvas developer-tools system that treats the marketing page like an extended product screenshot — pure-near-black background, command-palette mockups as the hero, Inter typography with the ss03 stylistic set turned on, and a single white CTA pill that doesn't break the inky atmosphere. The chrome reads like Raycast's own command-palette UI scaled up to a marketing page: monochrome dark surfaces with a faint surface ladder (#07080a → #0d0d0d → #101111), tight 6–10px radius on cards, hairline 1px borders in #242728, and rare splashes of saturated accent (Hacker News yellow, Slack red, Mac green, info blue) reserved for product-tile category illustrations. The signature visual moment is a red gradient hero wordmark — three diagonal red stripes laid across the very top of the home page like a launch-banner — paired with full-bleed product UI screenshots that show Raycast's actual command palette, store, and AI chat surfaces."
description: |
  Raycast's marketing system reads like an extended product screenshot. The chrome IS the in-product chrome at marketing scale: pure-near-black canvas, hairline 1px borders, command-palette-style cards, Inter typography with the ss03 stylistic set enabled site-wide, white CTA pill, and a small set of saturated category accent colors (yellow / red / green / blue) reserved for extension and feature illustrations. Section rhythm is generous (~96px) but the page never breaks tonal continuity — the whole site sits in one continuous dark mode.

colors:
  primary: "#ffffff"
  primary-pressed: "#e8e8e8"
  on-primary: "#000000"
  ink: "#f4f4f6"
  body: "#cdcdcd"
  charcoal: "#d3d3d4"
  mute: "#9c9c9d"
  ash: "#6a6b6c"
  stone: "#434345"
  on-dark: "#ffffff"
  on-dark-mute: "rgba(255,255,255,0.72)"
  canvas: "#07080a"
  surface: "#0d0d0d"
  surface-elevated: "#101111"
  surface-card: "#121212"
  button-fg: "#18191a"
  hairline: "#242728"
  hairline-soft: "rgba(255,255,255,0.08)"
  hairline-strong: "rgba(255,255,255,0.16)"
  accent-blue: "#57c1ff"
  accent-blue-soft: "rgba(87,193,255,0.15)"
  accent-red: "#ff6161"
  accent-red-soft: "rgba(255,97,97,0.15)"
  accent-green: "#59d499"
  accent-green-soft: "rgba(89,212,153,0.15)"
  accent-yellow: "#ffc533"
  accent-yellow-soft: "rgba(255,197,51,0.15)"
  hero-stripe-start: "#ff5757"
  hero-stripe-end: "#a1131a"
  key-bg-start: "#121212"
  key-bg-end: "#0d0d0d"

typography:
  display-xl:
    fontFamily: Inter
    fontSize: 64px
    fontWeight: 600
    lineHeight: 1.1
    letterSpacing: 0
    fontFeature: '"calt", "kern", "liga", "ss03"'
  display-lg:
    fontFamily: Inter
    fontSize: 56px
    fontWeight: 500
    lineHeight: 1.17
    letterSpacing: 0.2px
    fontFeature: '"calt", "kern", "liga", "ss03"'
  heading-xl:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: 500
    lineHeight: 1.6
    letterSpacing: 0.2px
    fontFeature: '"calt", "kern", "liga", "ss03"'
  heading-lg:
    fontFamily: Inter
    fontSize: 22px
    fontWeight: 500
    lineHeight: 1.15
    letterSpacing: 0
    fontFeature: '"calt", "kern", "liga", "ss03"'
  heading-md:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0.2px
    fontFeature: '"calt", "kern", "liga", "ss03"'
  heading-sm:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0.2px
    fontFeature: '"calt", "kern", "liga", "ss03"'
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: 0
    fontFeature: '"calt", "kern", "liga", "ss03"'
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: 0
    fontFeature: '"calt", "kern", "liga", "ss03"'
  body-strong:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0.2px
    fontFeature: '"calt", "kern", "liga", "ss03"'
  body-sm:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: 0
    fontFeature: '"calt", "kern", "liga", "ss03"'
  body-sm-strong:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.6
    letterSpacing: 0.2px
    fontFeature: '"calt", "kern", "liga", "ss03"'
  caption-md:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0.1px
    fontFeature: '"calt", "kern", "liga", "ss03"'
  caption-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0.4px
    fontFeature: '"calt", "kern", "liga", "ss03"'
  link-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0.3px
    fontFeature: '"calt", "kern", "liga", "ss03"'
  button-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.6
    letterSpacing: 0.2px
    fontFeature: '"calt", "kern", "liga", "ss03"'

rounded:
  none: 0px
  xs: 4px
  sm: 6px
  md: 8px
  lg: 10px
  xl: 16px
  full: 9999px

spacing:
  xxs: 2px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  xxl: 32px
  section: 96px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 8px 16px
    height: 36px
  button-primary-pressed:
    backgroundColor: "{colors.primary-pressed}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
  button-secondary:
    backgroundColor: "transparent"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 8px 16px
    height: 36px
  button-tertiary:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 8px 16px
    height: 36px
  button-disabled:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.ash}"
    rounded: "{rounded.md}"
  install-button:
    backgroundColor: "transparent"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 6px 14px
  text-input:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 8px 12px
    height: 36px
  text-input-focused:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.md}"
  store-search-bar:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 10px 16px
    height: 44px
  command-palette-row:
    backgroundColor: "transparent"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 6px 10px
  command-palette-row-active:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
  pill-tab:
    backgroundColor: "transparent"
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.full}"
    padding: 4px 10px
  pill-tab-active:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.full}"
  badge-pro:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.on-dark-mute}"
    typography: "{typography.caption-sm}"
    rounded: "{rounded.xs}"
    padding: 2px 6px
  badge-info-soft:
    backgroundColor: "{colors.accent-blue-soft}"
    textColor: "{colors.accent-blue}"
    typography: "{typography.caption-sm}"
    rounded: "{rounded.xs}"
    padding: 2px 8px
  keycap:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.body}"
    typography: "{typography.caption-md}"
    rounded: "{rounded.xs}"
    padding: 1px 6px
    height: 20px
  command-palette-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 0px
  feature-card-dark:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  feature-card-elevated:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  store-extension-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 16px
  pricing-tier-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  pricing-tier-card-featured:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  hero-stripe-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-xl}"
    rounded: "{rounded.none}"
    padding: 96px 48px
  app-icon-tile:
    backgroundColor: "{colors.surface-card}"
    rounded: "{rounded.md}"
    size: 48px
  app-icon-tile-large:
    backgroundColor: "{colors.surface-card}"
    rounded: "{rounded.md}"
    size: 64px
  primary-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm-strong}"
    rounded: "{rounded.none}"
    height: 56px
  footer-section:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"
    padding: 64px 48px
  link-inline:
    textColor: "{colors.on-dark}"
    typography: "{typography.link-md}"
---
```
