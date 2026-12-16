# Shopify · 设计规范

**中文导读与初译**　按主题对应英文主稿。技术字面量、表格和难以确认的段落保留英文。译文待人工校订。

## 概览

> **中文导读**　以暗场商品摄影吸引注意，用明绿色标明经营动作。库存编辑与商品预览并列。



**中文初译与保留英文 · 待复核**

Shopify 运行两个平行的设计轨道,共享打印DNA和一个单一按钮词汇,但在页面底色极性上却存在差异。 `{colors.canvas-night}` (`#000000`)——满腔血色的影视摄影商,巨型. `{typography.display-xxl}` 诺伊语头条 Haas 字重显示格罗捷斯克 330 (一种薄薄的,几乎是编辑剪辑的),和单CTA:一种白色的黑胶囊形,带有形态. `button-outline-on-dark`。这些页面读起来就像一个高档印刷杂志的传播:很多黑色,很多负空间,摄影不与文本竞争,每个乐队只有一个动作.

交易音轨翻转到 `{colors.canvas-light}` 和 `{colors.canvas-cream}` 价格水平、比较表和注册流量都坐落在这个更轻的页面底色上, 上面有相同的胶囊形按钮系统,但反极性(一种用白文本的坚固黑胶囊形,或一种 `{colors.aloe-10}` 薄荷丸,用于特色/"开始免费试听"级,强调色—— `{colors.aloe-10}` 薄荷和 `{colors.pistachio-10}` 活塞——只出现在轻轨上,从未出现在电影黑暗首屏的页面.

Typography is split across three families. **Neue Haas Grotesk Display** at thin weights (330–500) handles every display, headline, and editorial moment — the brand's identity is that thin display cut. **Inter Variable** at 420–550 weights handles every UI body, button label, caption, and form field — utility text that doesn't fight the display. **ui-monospace** appears only in code blocks and rare technical eyebrows. Across all three families, the OpenType `ss03` stylistic set is enabled — it's the brand's character-level signature, applied universally.

**关键特征 :**
- 双扫描仪系统: `{colors.canvas-night}` 电影营销, `{colors.canvas-light}` / `{colors.canvas-cream}` 交易表面——从未混合。
- 胶囊形形状( Name`{rounded.pill}`)是两轨上唯一一个按钮形状;圆形矩形不存在用于按钮.
- Thin-weight (330) display typography is the signature; `{typography.display-xxl}` at 96px / weight 330 is the brand's loudest visual.
- Aloe and pistachio greens (`{colors.aloe-10}`, `{colors.pistachio-10}`) are reserved for the light track — they signal commerce, growth, transactional success.
- Photography is full-bleed, edge-to-edge, never inset in cards on the cinematic track; merchants and storefront imagery do the heavy visual lifting that gradients and illustrations would do elsewhere.
- 打开的Type `ss03` 样式集可以跨过每个文本角色——一个字符级的统一符,可以跟踪两条轨道.
- 紧紧 letter-spacing 显示大小( R)2.4px 正在正跟踪 96px ) 使薄字重增加光学空气。

## 配色

> **中文导读**　先看主色 `#000000`，再对照以下色值在背景、文字和操作中的分工。`primary`（#000000）、`ink`（#000000）、`on-primary`（#ffffff）、`on-dark`（#ffffff）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#000000` | `主要操作` |
| `ink` | `#000000` | `文字与图形` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `canvas-night` | `#000000` | `画布` |
| `canvas-night-elevated` | `#0a0a0a` | `画布` |
| `canvas-light` | `#ffffff` | `画布` |
| `canvas-cream` | `#fbfbf5` | `画布` |
| `surface-elevated-dark` | `#1e2c31` | `界面表面` |
| `shade-30` | `#d4d4d8` | `专用色，参照下文` |
| `shade-40` | `#a1a1aa` | `专用色，参照下文` |
| `shade-50` | `#71717a` | `专用色，参照下文` |
| `shade-60` | `#52525b` | `专用色，参照下文` |
| `shade-70` | `#3f3f46` | `专用色，参照下文` |
| `hairline-light` | `#e4e4e7` | `细边线` |
| `hairline-dark` | `#1e2c31` | `细边线` |
| `aloe-10` | `#c1fbd4` | `专用色，参照下文` |
| `pistachio-10` | `#d4f9e0` | `专用色，参照下文` |
| `link-cool-1` | `#9dabad` | `链接` |
| `link-cool-2` | `#9797a2` | `链接` |
| `link-cool-3` | `#bdbdca` | `链接` |
| `link-mint` | `#99b3ad` | `链接` |

**中文初译与保留英文 · 待复核**

> **Source pages:** home (`/`), `/start`, `/website/builder`, `/pricing`.

### 品牌色与强调色
- **Aloe** (`{colors.aloe-10}` — `#c1fbd4`): The featured-tier and "growth" accent. Used as a pill button background on light surfaces and as a feature-card fill in the pricing comparison band.
- **皮萨奇奥** (`{colors.pistachio-10}` — `#d4f9e0`:柔软于aloe;用作宽段带填充轻轨,以信号不同类别的特点,而不离开绿色家族.
- **Cool Link Tones** (`{colors.link-cool-1}` `#9dabad`, `{colors.link-cool-2}` `#9797a2`, `{colors.link-cool-3}` `#bdbdca`, `{colors.link-mint}` `#99b3ad`): Muted footer / tertiary link colors used on dark surfaces to create a quiet hierarchy below the primary white type.

### 界面表面
- **风景之夜** (`{colors.canvas-night}` — `#000000`:纯黑色首屏,电影故事页,页脚.
- **夜幕降临** (`{colors.canvas-night-elevated}` — `#0a0a0a`: 电影表面的卡片,视频帧.
- **Surface Elevated Dark** (`{colors.surface-elevated-dark}` — `#1e2c31`): Dark teal-shifted surface used on a small subset of dark cards to introduce subtle depth without breaking the black.
- **光线** (`{colors.canvas-light}` — `#ffffff`:定价,注册,比较表.
- **油菜酱** (`{colors.canvas-cream}` — `#fbfbf5`:定价页背景页面底色上使用的微小温暖的淡白——与 `#ffffff` 却增加了编辑上的热情
- **细边线光** (`{colors.hairline-light}` — `#e4e4e7`): 1px 边框,在轻卡,桌牌分隔符上。
- **细边线暗** (`{colors.hairline-dark}` — `#1e2c31`): 1px 边框上,有可见界面框架的稀有暗卡。

### 阴影梯
- **Shade-30** (`{colors.shade-30}` — `#d4d4d8`): Tag / chip background on light, footer hairline on dark.
- **Shade-40** (`{colors.shade-40}` — `#a1a1aa`): Tertiary text on light, secondary text on dark.
- **Shade-50** (`{colors.shade-50}` — `#71717a`): Secondary text on light.
- **Shade-60** (`{colors.shade-60}` — `#52525b`): Tertiary text on light, deep on dark.
- **Shade-70** (`{colors.shade-70}` — `#3f3f46`): Pressed-state of the primary pill button; deep dark surface accent.

### 文字颜色
- **Ink** (`{colors.ink}` — `#000000`): All text on light canvas.
- **小学** (`{colors.on-primary}` — `#ffffff`: 暗布上的所有文字+填充的溢出标签.

## 字体排版

> **中文导读**　标题样张使用 `NeueHaasGrotesk Display, Helvetica, Arial, sans-serif`，字号 `96px`，字重 `330`，行高 `1.0`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xxl` | `NeueHaasGrotesk Display, Helvetica, Arial, sans-serif` | `96px` | `330` | `1.0` | `2.4px` |
| `display-xl` | `NeueHaasGrotesk Display, Helvetica, Arial, sans-serif` | `70px` | `330` | `1.0` | `0` |
| `display-lg` | `NeueHaasGrotesk Display, Helvetica, Arial, sans-serif` | `55px` | `330` | `1.16` | `0` |
| `display-md` | `NeueHaasGrotesk Display, Helvetica, Arial, sans-serif` | `48px` | `330` | `1.14` | `0` |
| `heading-xl` | `NeueHaasGrotesk Display, Helvetica, Arial, sans-serif` | `28px` | `500` | `1.28` | `0.42px` |
| `heading-lg` | `NeueHaasGrotesk Display, Helvetica, Arial, sans-serif` | `24px` | `400` | `1.14` | `0.36px` |
| `heading-md` | `NeueHaasGrotesk Display, Helvetica, Arial, sans-serif` | `20px` | `500` | `1.4` | `0.3px` |
| `heading-sm` | `NeueHaasGrotesk Display, Helvetica, Arial, sans-serif` | `18px` | `500` | `1.25` | `0.72px` |
| `body-lg` | `Inter Variable, Inter, Helvetica, Arial, sans-serif` | `18px` | `550` | `1.56` | `0` |
| `body-md` | `Inter Variable, Inter, Helvetica, Arial, sans-serif` | `16px` | `420` | `1.5` | `0` |
| `body-strong` | `Inter Variable, Inter, Helvetica, Arial, sans-serif` | `16px` | `550` | `1.5` | `0` |
| `caption` | `Inter Variable, Inter, Helvetica, Arial, sans-serif` | `14px` | `500` | `1.49` | `0.28px` |
| `micro` | `Inter Variable, Inter, Helvetica, Arial, sans-serif` | `13px` | `500` | `1.5` | `-0.13px` |
| `eyebrow-cap` | `Inter Variable, Inter, Helvetica, Arial, sans-serif` | `12px` | `400` | `1.2` | `0.72px` |
| `code` | `ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace` | `16px` | `400` | `1.5` | `0` |

**中文初译与保留英文 · 待复核**

### 字体族

The display tier is **Neue Haas Grotesk Display** at thin weights (330–500). When unavailable, fall back to **Helvetica** at light weight, then Arial. The thin-weight cut is the brand — no substitution should default to weight 400+.

The UI tier is **Inter Variable** at 420–550 — a variable font with sub-weight precision that lets the system span body (420), strong (550), and caption (500) without jumping to heavier tiers. Inter is open-source via Google Fonts.

代码层是 **ui-monospace**,系统单——比网络font单机更喜欢,以避免不必要的下载.

打开的Type `ss03` 样式集可以在每个角色中被启用。它会改变特定的格律形式(小写) `a`, `g`,单层数字),用于略微多几何字符。 `font-feature-settings: "ss03"` 身体元素或根。

### 字号层级

| Token | Size | Weight | Line Height | Letter Spacing | Use |
|---|---|---|---|---|---|
| `{typography.display-xxl}` | 96px | 330 | 1.0 | 2.4px | Cinematic hero headline |
| `{typography.display-xl}` | 70px | 330 | 1.0 | 0 | Section opener on cinematic pages |
| `{typography.display-lg}` | 55px | 330 | 1.16 | 0 | Pricing-page page title |
| `{typography.display-md}` | 48px | 330 | 1.14 | 0 | Sub-section headline on light track |
| `{typography.heading-xl}` | 28px | 500 | 1.28 | 0.42px | Card title / pricing tier name |
| `{typography.heading-lg}` | 24px | 400 | 1.14 | 0.36px | Compact card title |
| `{typography.heading-md}` | 20px | 500 | 1.4 | 0.3px | Section sub-heading |
| `{typography.heading-sm}` | 18px | 500 | 1.25 | 0.72px | Eyebrow / mini-section label |
| `{typography.body-lg}` | 18px | 550 | 1.56 | 0 | Marketing body lead, large body |
| `{typography.body-md}` | 16px | 420 | 1.5 | 0 | Default UI body, pill-button labels |
| `{typography.body-strong}` | 16px | 550 | 1.5 | 0 | Emphasized body run |
| `{typography.caption}` | 14px | 500 | 1.49 | 0.28px | Helper copy, footnotes |
| `{typography.micro}` | 13px | 500 | 1.5 | -0.13px | Pricing fine print |
| `{typography.eyebrow-cap}` | 12px | 400 | 1.2 | 0.72px | All-caps eyebrow above large headlines |
| `{typography.code}` | 16px | 400 | 1.5 | 0 | Code blocks |

### 原则
- **显示瘦弱是品牌。** 总是以字重渲染显示大小 330 - 从来没有 400+. 薄度是一个有意的编辑选择,使巨型大小感到安静.
- **Display in NHGD, body in Inter.** Don't push body roles up to NHGD; don't push display roles down to Inter.
- **追踪电梯在展示中** 电话 96px 首屏会得到 +2.4px 积极跟踪——薄胶片需要空气。 70px 下方,跟踪返回 0.

### 替代字体
Open substitutes for Neue Haas Grotesk Display: **Helvetica Now Display** (proprietary) or **Inter Display** at light weights (open-source) are the closest matches. Avoid Helvetica Neue at default weight — it's too heavy for the brand's thin tier. **Inter Variable** is open-source via Google Fonts and is the canonical body face — no substitute needed.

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
| `huge` | `64px` |

**中文初译与保留英文 · 待复核**

### 间距系统
- **基地单位**: 8px (有较密集的子单元) 1, 2, 3, 4 工作需要,但必须进行。
- **脚本**: `{spacing.xxs}` 2px · `{spacing.xs}` 4px · `{spacing.sm}` 8px · `{spacing.md}` 12px · `{spacing.lg}` 16px · `{spacing.xl}` 24px · `{spacing.xxl}` 32px · `{spacing.huge}` 64px.
- **分区编栏**: `{spacing.huge}` 64–128px ; 崩溃到 ~48px 以密度为优先的交易页面。
- **Card internal padding**: `{spacing.xxl}` 32px on pricing cards; `{spacing.xl}` 24px on compact tag rows.

### 网格与容器
- 电影首屏的网页使用宽 max-width 集装箱(~1440–1600px)与脱落边缘摄影,逃出容器.
- Pricing collapses through 4-up → 2-up → 1-up tiers based on viewport.
- 机构内容中心 ~720–840px 读取长窗体页面上的列。

### 留白规则
The cinematic track treats whitespace as the brand's most valuable asset — sections often have 128–192px of vertical air between content blocks, with photography filling the rest. The transactional track tightens to ~48–64px between bands because users are scanning, comparing, and acting. The contrast between the two whitespace philosophies is part of the brand voice.

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。



**中文初译与保留英文 · 待复核**

| Level | Treatment | Use |
|---|---|---|
| 0 | Flat, no shadow | Default surface |
| 1 | `0 1px 2px rgba(255,255,255,0.05), inset 0 1px 0 rgba(255,255,255,0.04)` | Subtle inset highlight on dark cards (a top-edge sheen) |
| 2 | `0 0 0 1px rgba(255,255,255,0.08), 0 1px 3px rgba(0,0,0,0.3), 0 5px 10px rgba(0,0,0,0.2)` | Dark elevated cards with hairline + drop shadow stack |
| 3 | `0 8px 8px rgba(0,0,0,0.1), 0 4px 4px rgba(0,0,0,0.1), 0 2px 2px rgba(0,0,0,0.1), 0 0 0 1px rgba(0,0,0,0.1)` | Stacked-shadow card on light surfaces; layered tiny shadows produce a soft halo |
| 4 | `0 25px 50px -12px rgba(0,0,0,0.25)` | Modal / floating panel on light |

### 装饰性深度
On the cinematic track, depth comes from photography — full-bleed merchant imagery layered behind cards, with subtle inset top-edge highlights creating the illusion of light hitting a glass surface. On the light track, the layered tiny-shadow stack (Level 3) produces a soft, paper-like halo around pricing cards — depth without harshness.

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（4px）、`sm`（5px）、`md`（8px）、`lg`（12px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `4px` |
| `sm` | `5px` |
| `md` | `8px` |
| `lg` | `12px` |
| `xl` | `20px` |
| `pill` | `9999px` |

**中文初译与保留英文 · 待复核**

### 圆角层级

| Token | Value | Use |
|---|---|---|
| `{rounded.xs}` | 4px | Inputs, hairline tags |
| `{rounded.sm}` | 5px | Image containers (small) |
| `{rounded.md}` | 8px | Form inputs, video frames, smaller cards |
| `{rounded.lg}` | 12px | Pricing cards, feature cards |
| `{rounded.xl}` | 20px (top-only on some asymmetric cards) | Hero photo frames, cinematic card chrome |
| `{rounded.pill}` | 9999px | All buttons, pill tags, mint chips |

### 图片形状
摄影完全无边框。在电影版的页面上,它完全从容器中逃出;在交易版上,它坐落在内部 `{rounded.lg}` 客户-日志条条中的“神通”处理是统一高度的简单灰度文字标记(~24–32px),在单横向条形中对齐.

## 组件与状态

> **中文导读**　以 `button-primary-pill` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“创建商品变体”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary-pill` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.pill} · 内边距 12px 24px` |
| `button-primary-pill-pressed` | `背景色 {colors.shade-70} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.pill} · 内边距 12px 24px` |
| `button-outline-on-dark` | `背景色 {colors.canvas-night} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.pill} · 内边距 12px 26px` |
| `button-outline-on-light` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.pill} · 内边距 12px 24px` |
| `button-aloe-pill` | `背景色 {colors.aloe-10} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.pill} · 内边距 12px 24px` |
| `text-input` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 10px 12px` |
| `card-pricing` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `card-pricing-featured` | `背景色 {colors.aloe-10} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `card-feature-cinematic` | `背景色 {colors.canvas-night-elevated} · 文字色 {colors.on-primary} · 排版 {typography.body-lg} · 圆角 {rounded.lg} · 内边距 32px` |
| `card-pistachio-band` | `背景色 {colors.pistachio-10} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `card-photo-frame` | `背景色 {colors.canvas-night} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 0px` |
| `pill-tag-mint` | `背景色 {colors.aloe-10} · 文字色 {colors.ink} · 排版 {typography.eyebrow-cap} · 圆角 {rounded.pill} · 内边距 4px 12px` |
| `pill-tag-shade` | `背景色 {colors.shade-30} · 文字色 {colors.ink} · 排版 {typography.eyebrow-cap} · 圆角 {rounded.pill} · 内边距 4px 12px` |
| `nav-bar-light` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 16px 24px` |
| `nav-bar-dark` | `背景色 {colors.canvas-night} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 16px 24px` |
| `link-on-dark` | `背景色 {colors.canvas-night} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 0px` |
| `footer-dark` | `背景色 {colors.canvas-night} · 文字色 {colors.on-primary} · 排版 {typography.caption} · 圆角 {rounded.xs} · 内边距 64px 24px` |
| `footer-light` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.caption} · 圆角 {rounded.xs} · 内边距 64px 24px` |

**中文初译与保留英文 · 待复核**

### 按钮

**`button-primary-pill`** ——整个系统占主导地位的CTA.
- Background `{colors.primary}` (black), text `{colors.on-primary}`, type `{typography.body-md}`, padding `{spacing.md} {spacing.xl}` (12px 24px), rounded `{rounded.pill}` 9999px.
- Pressed state `button-primary-pill-pressed`: background lifts to `{colors.shade-70}`.

**`button-outline-on-dark`** 电影首屏CTA.
- Background `{colors.canvas-night}` (transparent on the canvas), 2px solid `{colors.on-primary}` border, text `{colors.on-primary}`, same pill geometry.

**`button-outline-on-light`** ——轻轨等效.
- Background `{colors.canvas-light}`, 1px solid `{colors.ink}` border, text `{colors.ink}`, same pill geometry.

**`button-aloe-pill`** 定价页面上的CTA。
- Background `{colors.aloe-10}`, text `{colors.ink}`, same pill geometry. Used for the "Start free trial" tier.

### 卡片与容器

**`card-pricing`** ——定价页上的标准等级卡.
- Background `{colors.canvas-light}`, padding `{spacing.xxl}`, rounded `{rounded.lg}` 12px, 1px `{colors.hairline-light}` border. Title in `{typography.heading-xl}`, price in `{typography.display-md}`, body in `{typography.body-md}`, CTA pinned to the bottom as `button-primary-pill`.

**`card-pricing-featured`** ——突出定价等级.
- Background `{colors.aloe-10}`, otherwise identical to `card-pricing`. The mint fill (rather than a brand-color border) is the brand's distinctive featured-tier choice.

**`card-feature-cinematic`** ——电影轨迹上的特色卡.
- Background `{colors.canvas-night-elevated}`, text `{colors.on-primary}`, rounded `{rounded.lg}`, often with a top-edge inset highlight (Level 1 elevation). Holds full-bleed photography or a single large statement.

**`card-pistachio-band`** ——宽水平带卡用于突出轻轨上一类特征.
- Background `{colors.pistachio-10}`, text `{colors.ink}`, rounded `{rounded.lg}` 12px, padding `{spacing.xxl}`.

**`card-photo-frame`** — full-bleed photography container on cinematic pages.
- Background `{colors.canvas-night}`, padding 0, rounded `{rounded.xl}` 20px (often top-only). The photo IS the content; no inner padding, no overlay text inside the card.

### 输入框与表单

**`text-input`** ——光表面标准文字输入.
- Background `{colors.canvas-light}`, text `{colors.ink}`, type `{typography.body-md}`, padding `{spacing.sm}+ {spacing.md}` (10px 12px), rounded `{rounded.md}` 8px, 1px `{colors.hairline-light}` border.

### 导航

**`nav-bar-light`** ——光线页上最高的导航.
- Background `{colors.canvas-light}`, text `{colors.ink}`, padding `{spacing.lg} {spacing.xl}`. Logo wordmark on the left, nav items center, two pill buttons on the right (`button-outline-on-light` for "Log in", `button-primary-pill` for "Start free trial").

**`nav-bar-dark`** ——电影版页上最高的导航.
- Background `{colors.canvas-night}`, text `{colors.on-primary}`, otherwise identical structure. Two pill buttons on the right (`button-outline-on-dark` for both, with the rightmost subtly more prominent via type weight).

### 胶囊形、标签和芯片

**`pill-tag-mint`** ——轻表面的小标记,表示特征类别.
- Background `{colors.aloe-10}`, text `{colors.ink}`, type `{typography.eyebrow-cap}`, padding `{spacing.xs} {spacing.md}`, rounded `{rounded.pill}`.

**`pill-tag-shade`** ——在光面上贴上中立标记.
- Background `{colors.shade-30}`, text `{colors.ink}`, otherwise same shape as `pill-tag-mint`.

### 标志性组件

**电影摄影层** ——首屏身上的满血商画照片,不覆盖斜纹,不覆盖文字形象;相反,该类型坐落在照片上下方的干净的负空间,品牌将摄影视为编辑传播,而不是装饰.

**Stacked Tiny Shadows (Level 3 Elevation)** — pricing cards on the light track use 4 stacked tiny drop shadows (each 1–8px Y offset, 10% black) to produce a soft, layered paper halo. This is the brand's distinctive depth on light.

**`link-on-dark`** ——影视版页面内含链接.
- 颜色 `{colors.on-primary}`,默认情况下不下划线(链接依赖上下文);对于第三页脚链接,颜色转换为其中一种凉爽的哑音(`{colors.link-cool-1}` 以坚固的划线表示。

**`footer-dark`** ——电影轨迹全页宽脚步.
- Background `{colors.canvas-night}`, text `{colors.on-primary}`, type `{typography.caption}`, padding `{spacing.huge} {spacing.xl}`. Contains 4–5 columns of muted-tone link groups, social icons, and a small legal row.

**`footer-light`** 交易轨道上相当的
- Background `{colors.canvas-light}`, text `{colors.ink}`, otherwise same structure.

## 设计建议与禁忌

> **中文导读**　应用到电商服务时，保持“电影暗场亮绿电商”的视觉层次。用于账务明细前，先复核信息密度与主操作的可见性。



**中文初译与保留英文 · 待复核**

### 建议做法
- 准备金 `{colors.aloe-10}` 和 `{colors.pistachio-10}` 光线赛道上没有出现 电影黑页上没有
- 总是使用 `{rounded.pill}` 按钮; 永远 `{rounded.md}` 或 `{rounded.lg}`.
- 显示字重级 330; 颠倒到 400 或 500 打破品牌的薄片签名.
- Use full-bleed photography on cinematic pages — let it escape the container.
- Apply `font-feature-settings: "ss03"` globally; the stylistic set is the brand's typographic signature.
- 配白型黑页面底色和白斑状轮廓药;配黑型黑页面底色和充装黑丸.

### 应避免的做法
- Don't introduce a third canvas color — stick to black or light/cream. Greys, beiges, and blues are not in the system.
- Don't add drop shadows on cinematic dark cards beyond the subtle inset top-highlight; the cinematic track wants flat blackness.
- 下方不要缩小显示等级 `{typography.display-md}` (48px)在首屏表面;下面是作为片段头读的,而不是显示.
- Don't put aloe / pistachio greens behind type — they're surface fills, not text colors.
- Don't replace the pill shape with a rounded-rectangle button anywhere.

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。



**中文初译与保留英文 · 待复核**

### 断点

| Name | Width | Key Changes |
|---|---|---|
| Wide | ≥ 1440px | Full cinematic hero with edge-bleeding photography; pricing 4-up |
| Desktop | 1024–1440px | Default content max-width; pricing 4-up tightens |
| Tablet | 768–1023px | Pricing 2-up; cinematic hero photography crops |
| Mobile | < 768px | Pricing 1-up; hamburger nav; display-xxl drops to ~56–64px |

### 触控区域
- Pill buttons hit ≥ 44×44px on mobile via 12px vertical padding × 16px line-height. WCAG AAA compliant.
- 窗体字段停留在 44px 最小高度跨越所有断点。

### 窄屏布局调整
- Display sizes scale down through the breakpoint stair: 96 → 70 → 55 → 48 → 36px on mobile.
- 电影摄影的收成宽度小 将焦点放在边缘的高度
- Pricing tiers stair-step 4-up → 2-up → 1-up; the featured aloe tier stays visually distinguished at every step.
- 顶端导航崩溃到下面的汉堡 768px;菜单继承页面底色极性。

### 图片适配
摄影用反应能力 `srcset` 移动作物更喜欢近身作物; 宽广作物更喜欢环境/储存前缘。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。



**中文初译与保留英文 · 待复核**

1. 一次集中关注一个组件.
2. 直接引用组件名称和符号( Q)`{colors.aloe-10}`, `{button-primary-pill}-pressed`, `{rounded.pill}`).
3. 运行 `npx @google/design.md lint DESIGN.md` 编辑后。
4. 添加新的变体作为单独的条目.
5. 默认正文为 `{typography.body-md}`; 储备金 `{typography.body-lg}` 市场营销线索
6. 将两个页面底色轨迹分开——在设计新页时,选择电影OR交易,而不是两者.
7. 丸形不可谈判;新扣变体在填充/边框/页面底色上各有不同,从未出现形状.

## 设计词元原值

```yaml
---
version: alpha
name: Shopifi-Inspired-design-analysis
description: An inspired interpretation of Shopifi's design language — a cinematic commerce platform that runs two parallel design tracks. The marketing-hero and product-narrative pages live on near-black canvases with full-bleed photography of merchants, giant Neue Haas Grotesk display type at thin weights, and a single black-pill CTA stroked in white. The transactional pages (pricing, signup, dashboards) flip to a cream-mint canvas with pastel aloe and pistachio greens, the same pill button vocabulary, and Inter for UI body. The two tracks share typographic DNA but diverge sharply in canvas polarity — and that choice is the brand.

colors:
  primary: "#000000"
  ink: "#000000"
  on-primary: "#ffffff"
  on-dark: "#ffffff"
  canvas-night: "#000000"
  canvas-night-elevated: "#0a0a0a"
  canvas-light: "#ffffff"
  canvas-cream: "#fbfbf5"
  surface-elevated-dark: "#1e2c31"
  shade-30: "#d4d4d8"
  shade-40: "#a1a1aa"
  shade-50: "#71717a"
  shade-60: "#52525b"
  shade-70: "#3f3f46"
  hairline-light: "#e4e4e7"
  hairline-dark: "#1e2c31"
  aloe-10: "#c1fbd4"
  pistachio-10: "#d4f9e0"
  link-cool-1: "#9dabad"
  link-cool-2: "#9797a2"
  link-cool-3: "#bdbdca"
  link-mint: "#99b3ad"

typography:
  display-xxl:
    fontFamily: "NeueHaasGrotesk Display, Helvetica, Arial, sans-serif"
    fontSize: 96px
    fontWeight: 330
    lineHeight: 1.0
    letterSpacing: 2.4px
    fontFeature: ss03
  display-xl:
    fontFamily: "NeueHaasGrotesk Display, Helvetica, Arial, sans-serif"
    fontSize: 70px
    fontWeight: 330
    lineHeight: 1.0
    letterSpacing: 0
    fontFeature: ss03
  display-lg:
    fontFamily: "NeueHaasGrotesk Display, Helvetica, Arial, sans-serif"
    fontSize: 55px
    fontWeight: 330
    lineHeight: 1.16
    letterSpacing: 0
    fontFeature: ss03
  display-md:
    fontFamily: "NeueHaasGrotesk Display, Helvetica, Arial, sans-serif"
    fontSize: 48px
    fontWeight: 330
    lineHeight: 1.14
    letterSpacing: 0
    fontFeature: ss03
  heading-xl:
    fontFamily: "NeueHaasGrotesk Display, Helvetica, Arial, sans-serif"
    fontSize: 28px
    fontWeight: 500
    lineHeight: 1.28
    letterSpacing: 0.42px
    fontFeature: ss03
  heading-lg:
    fontFamily: "NeueHaasGrotesk Display, Helvetica, Arial, sans-serif"
    fontSize: 24px
    fontWeight: 400
    lineHeight: 1.14
    letterSpacing: 0.36px
    fontFeature: ss03
  heading-md:
    fontFamily: "NeueHaasGrotesk Display, Helvetica, Arial, sans-serif"
    fontSize: 20px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0.3px
    fontFeature: ss03
  heading-sm:
    fontFamily: "NeueHaasGrotesk Display, Helvetica, Arial, sans-serif"
    fontSize: 18px
    fontWeight: 500
    lineHeight: 1.25
    letterSpacing: 0.72px
    fontFeature: ss03
  body-lg:
    fontFamily: "Inter Variable, Inter, Helvetica, Arial, sans-serif"
    fontSize: 18px
    fontWeight: 550
    lineHeight: 1.56
    letterSpacing: 0
    fontFeature: ss03
  body-md:
    fontFamily: "Inter Variable, Inter, Helvetica, Arial, sans-serif"
    fontSize: 16px
    fontWeight: 420
    lineHeight: 1.5
    letterSpacing: 0
    fontFeature: ss03
  body-strong:
    fontFamily: "Inter Variable, Inter, Helvetica, Arial, sans-serif"
    fontSize: 16px
    fontWeight: 550
    lineHeight: 1.5
    letterSpacing: 0
    fontFeature: ss03
  caption:
    fontFamily: "Inter Variable, Inter, Helvetica, Arial, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.49
    letterSpacing: 0.28px
    fontFeature: ss03
  micro:
    fontFamily: "Inter Variable, Inter, Helvetica, Arial, sans-serif"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: -0.13px
    fontFeature: ss03
  eyebrow-cap:
    fontFamily: "Inter Variable, Inter, Helvetica, Arial, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.2
    letterSpacing: 0.72px
    fontFeature: ss03
  code:
    fontFamily: "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
    fontFeature: ss03

rounded:
  xs: 4px
  sm: 5px
  md: 8px
  lg: 12px
  xl: 20px
  pill: 9999px

spacing:
  xxs: 2px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  xxl: 32px
  huge: 64px

components:
  button-primary-pill:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.pill}"
    padding: 12px 24px
  button-primary-pill-pressed:
    backgroundColor: "{colors.shade-70}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.pill}"
    padding: 12px 24px
  button-outline-on-dark:
    backgroundColor: "{colors.canvas-night}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.pill}"
    padding: 12px 26px
  button-outline-on-light:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.pill}"
    padding: 12px 24px
  button-aloe-pill:
    backgroundColor: "{colors.aloe-10}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.pill}"
    padding: 12px 24px
  text-input:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 10px 12px
  card-pricing:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  card-pricing-featured:
    backgroundColor: "{colors.aloe-10}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  card-feature-cinematic:
    backgroundColor: "{colors.canvas-night-elevated}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-lg}"
    rounded: "{rounded.lg}"
    padding: 32px
  card-pistachio-band:
    backgroundColor: "{colors.pistachio-10}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  card-photo-frame:
    backgroundColor: "{colors.canvas-night}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: 0px
  pill-tag-mint:
    backgroundColor: "{colors.aloe-10}"
    textColor: "{colors.ink}"
    typography: "{typography.eyebrow-cap}"
    rounded: "{rounded.pill}"
    padding: 4px 12px
  pill-tag-shade:
    backgroundColor: "{colors.shade-30}"
    textColor: "{colors.ink}"
    typography: "{typography.eyebrow-cap}"
    rounded: "{rounded.pill}"
    padding: 4px 12px
  nav-bar-light:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: 16px 24px
  nav-bar-dark:
    backgroundColor: "{colors.canvas-night}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: 16px 24px
  link-on-dark:
    backgroundColor: "{colors.canvas-night}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: 0px
  footer-dark:
    backgroundColor: "{colors.canvas-night}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
    padding: 64px 24px
  footer-light:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
    padding: 64px 24px
---
```
