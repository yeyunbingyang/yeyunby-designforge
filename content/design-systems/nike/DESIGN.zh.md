# Nike · 设计规范

**中文导读与初译**　按主题对应英文主稿。技术字面量、表格和难以确认的段落保留英文。译文待人工校订。

## 概览

> **中文导读**　让通栏运动照片承接重黑标题。选择尺码时保持白底、清晰边框和大点击区域。



**中文初译与保留英文 · 待复核**

Nike's commerce system is built on a single, almost violently simple idea: photography speaks, the chrome doesn't. Every page reads as an athletic editorial — towering uppercase Futura display lockups (`{typography.display-campaign}`) burned into full-bleed campaign imagery, with everything else (nav, filters, buttons, cards, footer) reduced to neutral typography and pill geometry on `{colors.canvas}` and `{colors.soft-cloud}`. There is no decorative gradient, no soft shadow nostalgia, no accent color used for "tone" — the system saves all chromatic energy for product photography and the small handful of moments that actually need to signal (sale price `{colors.sale}`, success `{colors.success}`, swatch dots).

The result is a layout that feels physical — campaign hero, product grid, sport tile, footer — stacked like a printed catalog rather than animated like a typical SaaS landing page. Density is high but never crowded, because the system relies on three relentless devices: square or near-square 1:1 product imagery on `{colors.soft-cloud}`, pill-shaped black CTAs (`{rounded.full}`) anchoring every actionable surface, and a tight 8px-base spacing scale that keeps cards and filters mathematically aligned across PLP, PDP, and editorial pages.

横跨 `/men`追踪的列表 泽伽玛PDP `/membership`, 和乔丹高尔夫, 同样的界面框架在比例上出现,只有摄影和复制的改变。这就是系统的标志: 图像中的最大编辑表达, 其它任何地方的最大机械约束。

**关键特征 :**
- Editorial campaign hero with `{typography.display-campaign}` (Nike Futura ND, 96px, line-height 0.9, uppercase) burned directly into full-bleed photography
- 纯黑/白/单灰色UI调色板 : `{colors.ink}`, `{colors.canvas}`,以及 `{colors.soft-cloud}` 携带 ~95% 界面框架表面面积
- Pill geometry everywhere: every CTA, search field, filter chip, and badge uses `{rounded.lg}` (30px) or `{rounded.md}` (24px) — there are no sharp-cornered buttons in the system
- 产品卡片半径为零,阴影为零,直接坐上 `{colors.soft-cloud}` 监视背景——照片是卡片
- Two-tone CTA hierarchy: `{component.button-primary}` (black on anything light) versus `{component.button-secondary}` (`{colors.soft-cloud}` on anything bright) — never both at once on the same surface
- 8px spacing system with section rhythm at `{spacing.section}` (48px) creating consistent vertical breathing across PLP, PDP, and editorial pages
- 销售信号是零售界面框架中唯一出现非中性颜色的地方: `{colors.sale}` 价格+通过原价,无徽章背景

## 配色

> **中文导读**　先看主色 `#111111`，再对照以下色值在背景、文字和操作中的分工。`primary`（#111111）、`on-primary`（#ffffff）、`canvas`（#ffffff）、`soft-cloud`（#f5f5f5）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#111111` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `canvas` | `#ffffff` | `画布` |
| `soft-cloud` | `#f5f5f5` | `专用色，参照下文` |
| `ink` | `#111111` | `文字与图形` |
| `charcoal` | `#39393b` | `专用色，参照下文` |
| `ash` | `#4b4b4d` | `专用色，参照下文` |
| `mute` | `#707072` | `专用色，参照下文` |
| `stone` | `#9e9ea0` | `专用色，参照下文` |
| `hairline` | `#cacacb` | `细边线` |
| `hairline-soft` | `#e5e5e5` | `细边线` |
| `sale` | `#d30005` | `专用色，参照下文` |
| `sale-deep` | `#780700` | `专用色，参照下文` |
| `success` | `#007d48` | `成功` |
| `success-bright` | `#1eaa52` | `成功` |
| `info` | `#1151ff` | `专用色，参照下文` |
| `info-deep` | `#0034e3` | `专用色，参照下文` |
| `accent-pink` | `#ed1aa0` | `强调` |
| `accent-pink-soft` | `#ffb0dd` | `强调` |
| `accent-purple-soft` | `#beaffd` | `强调` |
| `accent-purple-pale` | `#d6d1ff` | `强调` |
| `accent-teal` | `#0a7281` | `强调` |
| `accent-pink-deep` | `#4c012d` | `强调` |

**中文初译与保留英文 · 待复核**

> **Source pages:** `/men` (primary), `/w/mens-acg-trail-running-shoes-…`, `/t/acg-zegama-…`, `/membership`, `/w/jordan-golf-…`. The chrome palette is identical across all five — only photography varies.

### 品牌色与强调色
- **Nike Black** (`{colors.ink}` — `#111111`): The brand's only "color." It is the primary CTA, the swatch dot, the active filter chip, the campaign overlay, the headline color, and the body text. When Nike wants to assert anything, it goes black.
- **纯白** (`{colors.on-primary}`, `{colors.canvas}` — `#ffffff`: 黑方为平等的合伙人。 载录每页背景、 图像 CTA 和反向文本 `{colors.ink}` 表面, 显示

### 界面表面
- **软云** (`{colors.soft-cloud}` — `#f5f5f5`:整个系统中最常用的非白色表面. 产品卡图像背景,搜索胶囊形,二级CTA,公用事业栏,运动类的表牌,是每张产品照片舞台的"颜色".
- **细边线** (`{colors.hairline}` — `#cacacb`): 1px 过滤行、页脚列和 PDP 披露行之间的分隔。
- **柔软的细边线** (`{colors.hairline-soft}` — `#e5e5e5`: 内置 1px 阴影在下面 sticky 条和标签条,是系统唯一使用的"阴影".

### 文字颜色
- **墨水( 墨水 )** (`{colors.ink}` — `#111111`: 光表面的主要文字——头条,产品名称,价格,导航.
- **木炭矿** (`{colors.charcoal}` — `#39393b`:墨水太重的地方,身体略微柔软.
- **灰尘** (`{colors.ash}` — `#4b4b4d`: 暗面残缺二级边框和极低强调的效用文本.
- **静音** (`{colors.mute}` — `#707072`:产品分类字幕("男人的拖车跑鞋"),页脚链接文本,二级元数据.
- **石头** (`{colors.stone}` — `#9e9ea0`: 反向二次文本在暗面和最小强调的效用文本上.

### 语义色
- **销售** (`{colors.sale}` — `#d30005`:折扣价格颜色和"%关闭"副本——整个零售界面框架中唯一的红色.
- **深销** (`{colors.sale-deep}` — `#780700`:销售价格徘徊/压抑和暗模式销售主播.
- **成功** (`{colors.success}` — `#007d48`:确认信息,库存指标,资格勾选.
- **成功亮点** (`{colors.success-bright}` — `#1eaa52`:在暗面上反向成功.
- **信息** (`{colors.info}` — `#1151ff`: 成员经验点名中的信息链接/标语.
- **信息深处** (`{colors.info-deep}` — `#0034e3`:按州为信息强调色.

### 类 丙烯(运动/收集芯片)
These appear sparingly — almost exclusively as small chip backgrounds, swatch dots, or category illustrations in editorial tiles. They are never used as text or primary CTA color.
- **粉红色** (`{colors.accent-pink}` — `#ed1aa0`: SKIMS / 女性收藏时刻.
- **粉红色软** (`{colors.accent-pink-soft}` — `#ffb0dd`: 成员经验牌上软的锡化.
- **紫色圆软** (`{colors.accent-purple-soft}` — `#beaffd`:编辑swatch点,软类芯片.
- **紫色圆光** (`{colors.accent-purple-pale}` — `#d6d1ff`:最轻的软瓦填充.
- **调和Teal** (`{colors.accent-teal}` — `#0a7281`: 轨迹/户外/ACG 锁内编辑强调色.
- **粉红色深处** (`{colors.accent-pink-deep}` — `#4c012d`:最深的编辑上覆锡,用作遗产/约旦瓷砖上的洗涤.

## 字体排版

> **中文导读**　标题样张使用 `Nike Futura ND`，字号 `96px`，字重 `500`，行高 `0.9`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-campaign` | `Nike Futura ND` | `96px` | `500` | `0.9` | `0` |
| `heading-xl` | `Helvetica Now Display Medium` | `32px` | `500` | `1.2` | `0` |
| `heading-lg` | `Helvetica Now Display Medium` | `24px` | `500` | `1.2` | `0` |
| `heading-md` | `Helvetica Now Display Medium` | `16px` | `500` | `1.75` | `0` |
| `body-md` | `Helvetica Now Text` | `16px` | `400` | `1.5` | `0` |
| `body-strong` | `Helvetica Now Text Medium` | `16px` | `500` | `1.5` | `0` |
| `button-lg` | `Helvetica Now Display Medium` | `24px` | `500` | `1.2` | `0` |
| `button-md` | `Helvetica Now Text Medium` | `16px` | `500` | `1.5` | `0` |
| `button-sm` | `Helvetica Now Text Medium` | `14px` | `500` | `1.5` | `0` |
| `link-md` | `Helvetica Now Text` | `16px` | `500` | `1.75` | `0` |
| `caption-md` | `Helvetica Now Text Medium` | `14px` | `500` | `1.5` | `0` |
| `caption-sm` | `Helvetica Now Text Medium` | `12px` | `500` | `1.5` | `0` |
| `utility-xs` | `Helvetica Neue` | `9px` | `500` | `1.75` | `0` |

**中文初译与保留英文 · 待复核**

### 字体族
- **Nike Futura ND** (仅限播放)——为高耸的大写头条所制作的专有几何色标,被烧成了竞选首屏摄影。 Helvetica Now Text Medium → Helvetica → Arial.
- **Helvetica Now Display Medium** (标题) 16–32px)——现代 Helvetica 切换显示大小; 包含每个区域的标题, PDP 产品名称, 以及对话框头条 。
- **Helvetica Now Text Medium** (UI) (英语). 12–16px)——按钮,标题,监视标签,徽章文本. 系统UI工作马.
- **Helvetica Now Text** (体和链接)——长形体和下划线内链.
- **Neue Frutiger 阿拉伯语** 阿拉伯语语言的RTL配对, `{typography.heading-lg}` 和标题大小。
- **Helvetica Neue 9px** ——仅限合法印刷的实用行(`{typography.utility-xs}`).

When substituting on systems without proprietary Nike fonts: pair **Inter** (Display 700 for body chrome, Display 500 for buttons) with **Bebas Neue** or **Anton** at 96px/0.9 line-height for the campaign headline tier. Tighten letter-spacing slightly (-0.5%) on the substitute to approximate Futura ND's optical weight.

### 字号层级

| Token | Size | Weight | Line Height | Letter Spacing | Use |
|---|---|---|---|---|---|
| `{typography.display-campaign}` | 96px | 500 | 0.9 | 0 | Editorial campaign headline burned into hero photography (uppercase) |
| `{typography.heading-xl}` | 32px | 500 | 1.2 | 0 | Section headers — "FEATURED FOOTWEAR", "LATEST IN CLOTHING", PDP product title block |
| `{typography.heading-lg}` | 24px | 500 | 1.2 | 0 | Subsection / member-benefit card title, large CTA label, PDP price |
| `{typography.heading-md}` | 16px | 500 | 1.75 | 0 | Card title, FAQ row label, filter group header |
| `{typography.body-md}` | 16px | 400 | 1.5 | 0 | Body copy, search-pill placeholder, product description |
| `{typography.body-strong}` | 16px | 500 | 1.5 | 0 | Product card name, filter row label, primary nav link |
| `{typography.button-lg}` | 24px | 500 | 1.2 | 0 | Pressed-letter campaign CTA inside hero blocks |
| `{typography.button-md}` | 16px | 500 | 1.5 | 0 | Standard pill CTAs across the system |
| `{typography.button-sm}` | 14px | 500 | 1.5 | 0 | Compact pill CTA, badge label, geo-selector button |
| `{typography.link-md}` | 16px | 500 | 1.75 | 0 | Underlined inline link, "View Product Details" |
| `{typography.caption-md}` | 14px | 500 | 1.5 | 0 | Product subtitle ("Men's Trail Running Shoes"), filter count, footer link |
| `{typography.caption-sm}` | 12px | 500 | 1.5 | 0 | Filter chip label, badge text, color count |
| `{typography.utility-xs}` | 9px | 500 | 1.75 | 0 | Legal copyright / fine-print row at the very bottom |

### 原则
The system runs on extreme typographic contrast: a single 96px uppercase display tier reserved for editorial campaign moments, and a quiet 12–16px Helvetica Now Text/Medium tier carrying everything else. There is almost no middle ground — the jump from `{typography.heading-xl}` (32px) directly to `{typography.body-strong}` (16px) is intentional and creates the "billboard above, catalog below" effect across every page. Letter-spacing is left at 0 (Futura ND and Helvetica Now are both cut for tight optical fit at scale).

### 替代字体
The closest open-source path to Nike's display tier is **Bebas Neue** (free, geometric condensed) at 96px / 0.9 / uppercase / 500. For UI text, **Inter** is the safest substitute — match weights 400/500 and the system reads almost identically at button and caption sizes.

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（2px）、`xs`（4px）、`sm`（8px）、`md`（12px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `2px` |
| `xs` | `4px` |
| `sm` | `8px` |
| `md` | `12px` |
| `lg` | `18px` |
| `xl` | `24px` |
| `xxl` | `30px` |
| `section` | `48px` |

**中文初译与保留英文 · 待复核**

### 间距系统
- **基部单位:** 8px
- **托肯斯(前题):** `{spacing.xxs}` (2px) · `{spacing.xs}` (4px) · `{spacing.sm}` (8px) · `{spacing.md}` (12px) · `{spacing.lg}` (18px) · `{spacing.xl}` (24px) · `{spacing.xxl}` (30px) · `{spacing.section}` (48px+)
- **通用节奏 :** 设定中的每个页面 `{spacing.section}` (48px)作为主要内容块(运动首屏 – 趋势排行 – 特色排行 – 逐店逐店 – 最新上衣 – foder)之间的垂直差距. PLP卡网格使用 `{spacing.sm}` (8px) 沟槽。PDP 披露行堆叠在 `{spacing.xl}` (24px)垂直贴垫.
- **Card internal padding:** product cards use 0px internal padding — image is full-bleed; metadata rows sit directly below with `{spacing.sm}` (8px) gap between name, subtitle, and price.

### 网格与容器
- **最大 width:** ~1440px content area with edge gutters that grow to ~80px at 1920px (the system lets very wide viewports breathe rather than stretch).
- **Column patterns:** PLP listing uses 3-up at desktop, collapsing to 2-up at 1023px and 1-up at 599px. The men's home `/men` mixes a 2-up campaign hero row, a 3- or 4-up "Trending Now" row, a horizontal-scroll "Shop by Sport" rail, and a 4-up "Latest in Clothing" thumbnail grid.
- **过滤侧边栏 :** ~220px 固定宽度左侧铁轨在桌面上被制成 `Hide Filters` 切换宽度较小的按钮。

### 留白规则
Whitespace is a tool for separation, not for breath. Sections butt directly against each other vertically with `{spacing.section}` rhythm, and product photos tile edge-to-edge inside their grid — there is no padding wrapped around the product image itself. The "air" comes from the `{colors.soft-cloud}` background of the photograph, not from layout margin. Headlines do not have decorative whitespace above them; they sit immediately under the section divider line.

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。



**中文初译与保留英文 · 待复核**

| Level | Treatment | Use |
|---|---|---|
| 0 — Flat | No shadow, no border | Default for cards, buttons, sections — the dominant treatment |
| 1 — Hairline divider | 1px solid `{colors.hairline}` | Filter row separators, footer column borders, PDP disclosure-row separators |
| 2 — Inset bottom-line | `box-shadow: inset 0 -1px 0 {colors.hairline-soft}` | Sticky utility/sub-nav bar bottom edge, tab strip underline |

The system has no drop-shadow elevation in its retail chrome at all. Cards do not lift on the page. The only depth cue is the 1px inset hairline on sticky strips and the contrast between full-bleed photography and `{colors.soft-cloud}` product backdrops.

### 装饰性深度
深度为 Nike系统完全来自摄影,而不是CSS效果:
- **编辑活动牌** 透过电影视角创造深度——在小径上跑步,在庭院中建模——富图拉显示头条,用白色或白色覆盖,或 `{colors.ink}` 直接在图像上。
- **产品卡摄影** 被射中平面 `{colors.soft-cloud}` 以去除任何背景深度,所以产品本身是页面上唯一有形式的东西.
- **运动类牌** 电影摄影的首页是满腔热血的电影摄影 `{component.button-outline-on-image}` 胶囊形停在左下方 给一瞬间 白胶囊形与大气影像相对

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`sm`（18px）、`md`（24px）、`lg`（30px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `sm` | `18px` |
| `md` | `24px` |
| `lg` | `30px` |
| `full` | `9999px` |

**中文初译与保留英文 · 待复核**

### 圆角层级

| Token | Value | Use |
|---|---|---|
| `{rounded.none}` | 0px | Cards, campaign tiles, product imagery, navigation, footer — every container in the system |
| `{rounded.sm}` | 18px | Avatar / icon container in member-benefit lockups |
| `{rounded.md}` | 24px | Search pill, search submit, filter input |
| `{rounded.lg}` | 30px | Every CTA pill — primary, secondary, on-image, filter chip, geo-selector, "Notify Me" |
| `{rounded.full}` | 9999px | Color swatch dots and circular icon buttons (back, share, favorite, carousel paddle) |

### 图片形状
- **Product cards:** consistent 1:1 square or near-square (~4:5 portrait on tall product crops), full-bleed within the card with no padding, sitting on `{colors.soft-cloud}` backdrop.
- **编辑活动首屏:** ~16:9 或更宽广的电影作物, 充血在内容 max-width,随着富图拉显示头条被烧成左下位或左上位第三位.
- **Sport-category rail:** 4:5 portrait full-bleed thumbnails with a small CTA pill anchored bottom-left.
- **PDP main image:** square primary image with vertical thumbnail rail to its left (~5–7 thumbnails stacked at small size), enabling rapid color/angle browsing without leaving the page.
- **象形图案/ 类图标卡 :** 居中显示的图标 ~80–96px 打开 `{colors.canvas}` 配合 `{typography.caption-md}` 标签下面。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“搭配鞋码与配色”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 16px 32px · 高度 48px` |
| `button-primary-active` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.full}` |
| `button-secondary` | `背景色 {colors.soft-cloud} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 16px 32px · 高度 48px` |
| `button-outline-on-image` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 12px 24px` |
| `button-icon-circular` | `背景色 {colors.soft-cloud} · 文字色 {colors.ink} · 圆角 {rounded.full} · size 40px` |
| `search-pill` | `背景色 {colors.soft-cloud} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 8px 16px · 高度 40px` |
| `search-pill-focused` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.md}` |
| `filter-chip` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 8px 16px` |
| `filter-chip-active` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.full}` |
| `badge-promo` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.caption-sm} · 圆角 {rounded.full} · 内边距 4px 12px` |
| `badge-sale-text` | `文字色 {colors.sale} · 排版 {typography.caption-md}` |
| `product-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-strong} · 圆角 {rounded.none} · 内边距 0px` |
| `product-card-image` | `背景色 {colors.soft-cloud} · 圆角 {rounded.none}` |
| `swatch-dot` | `背景色 {colors.ink} · 圆角 {rounded.full} · size 12px` |
| `swatch-dot-active` | `背景色 {colors.ink} · 圆角 {rounded.full} · size 12px` |
| `campaign-tile` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.display-campaign} · 圆角 {rounded.none}` |
| `category-icon-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.caption-md} · 圆角 {rounded.none}` |
| `member-benefit-card` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.heading-lg} · 圆角 {rounded.none}` |
| `faq-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.heading-md} · 圆角 {rounded.none} · 内边距 24px 0px` |
| `pdp-disclosure-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-strong} · 圆角 {rounded.none} · 内边距 24px 0px` |
| `utility-bar` | `背景色 {colors.soft-cloud} · 文字色 {colors.ink} · 排版 {typography.caption-sm} · 圆角 {rounded.none} · 高度 36px` |
| `primary-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-strong} · 圆角 {rounded.none} · 高度 56px` |
| `filter-sidebar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-strong} · 圆角 {rounded.none}` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.mute} · 排版 {typography.caption-md} · 圆角 {rounded.none}` |

**中文初译与保留英文 · 待复核**

> **No hover states documented** per system policy. Each spec covers Default and Active/Pressed only; variants live as separate `components:` entries in the front matter.

### 按钮

**`button-primary`** ——普及性 Nike 反恐中心
- Background `{colors.ink}`, text `{colors.on-primary}`, type `{typography.button-md}`, padding `16px 32px`, height `{spacing.section}` (48px), rounded `{rounded.lg}` (30px pill).
- 系统每一次主动作上都使用:"签名","通知我","Buy","Türkiye"地理确认,"Shop"在运动瓦片上覆盖,"Contue".
- Pressed state lives in `button-primary-active` — the bg stays `{colors.ink}` while the surface shrinks to `scale(0.5)` with `opacity: 0.5` (Nike's signature "tap collapse" feedback that's extracted across all five pages).

**`button-secondary`** 光表面的软替代品
- Background `{colors.soft-cloud}`, text `{colors.ink}`, type `{typography.button-md}`, padding `16px 32px`, rounded `{rounded.lg}`.
- Used as the lower-emphasis alternate when a primary CTA already exists, e.g., "United States" geo-decline next to the black "Türkiye" confirm; "Cancel" or "Discover More" on light cards.

**`button-outline-on-image`** - 覆盖摄影的CTA
- Background `{colors.canvas}`, text `{colors.ink}`, type `{typography.button-md}`, padding `12px 24px`, rounded `{rounded.lg}`.
- 白白的胶囊形 将每个 运动类和编辑运动的牌子 放在左下方

**`button-icon-circular`** ——界面框架图标控制器
- Background `{colors.soft-cloud}` or transparent, icon `{colors.ink}`, rounded `{rounded.full}`, size 40px.
- 用于背面的旋转木桨(左/右),希望主义者心,分享,以及"隐藏过滤器"切换.

**`filter-chip`** + **`filter-chip-active`**
- Default: background `{colors.canvas}`, text `{colors.ink}`, 1px hairline `{colors.hairline}`, type `{typography.button-md}`, rounded `{rounded.lg}`, padding `8px 16px`.
- 活动:背景 `{colors.ink}`文本中,请输入 `{colors.on-primary}` ——芯片在选中时完全反转,没有中间状态.

### 输入框与表单

**`search-pill`** + **`search-pill-focused`**
- Default: background `{colors.soft-cloud}`, text `{colors.ink}`, type `{typography.body-md}`, rounded `{rounded.md}` (24px), padding `8px 16px`, height `40px`. Anchored to the right of the primary nav with a small magnifier icon.
- Focused: background `{colors.canvas}`, 2px solid border `{colors.ink}`, with a 12px outer halo of `{colors.soft-cloud}` (the system's only "focus ring" effect). The pill shape stays `{rounded.md}` so the halo reads as a soft glove, not a hard outline.

### 卡片与容器

**`product-card`**
- Container: background `{colors.canvas}`, rounded `{rounded.none}`, padding 0, no shadow.
- Image area: `{component.product-card-image}` — full-bleed product photo on `{colors.soft-cloud}` square.
- 下方图像( 以此顺序排列 ) `{spacing.sm}` 之间: 监视点行( 秒) (3–6 点数 : 12px circular),在适用的情况下,宣传徽章(`{component.badge-promo}` "Just In","Comeing Soon","回收材料",产品名称 . `{typography.body-strong}` `{colors.ink}`分类字幕 `{typography.caption-md}` `{colors.mute}`价格一行 价钱一行
- 价格行:正常价格 `{typography.body-strong}` `{colors.ink}`。如果在出售:折扣价格 `{colors.sale}` 之后是原创的打击 `{colors.mute}` 之后是% 关闭在 `{colors.sale}`.

**`campaign-tile`** ——品牌签名编辑单位.
- 完全流畅的摄影 `{typography.display-campaign}` 头条被烧伤(上部, 96px, line-height 0.9).
- 标题颜色为 `{colors.canvas}` 或 `{colors.ink}` 以基本图像为参照,而不是参数化; 选择每资产。
- 单人 `{component.button-outline-on-image}` 胶囊形锚在瓷砖的左下方 带有呼叫动作

**`category-icon-card`**
- 集装箱:背景 `{colors.canvas}`,四舍五入 `{rounded.none}`.
- 居中类别说明( Q)~80px+ 标签 `{typography.caption-md}` `{colors.ink}` 直接在下面,在"衣着最后"里用过 4–8- 上图条 `/men`.

**`member-benefit-card`**
- Full-bleed photographic card on a dark image background; copy slot at the bottom-left with `{typography.heading-lg}` headline `{colors.on-primary}` and a `{component.button-outline-on-image}` "Explore" pill below.
- 用于 `/membership` "会员福利" 3- 电网上

**`swatch-dot`** + **`swatch-dot-active`**
- 12px circle, rounded `{rounded.full}`, no border in default state. Renders the colorway options on every product card and PDP color picker.
- 默认:填充彩道实际产品颜色(从产品图像中在运行时间中提取), 1px 微妙的外环在 `{colors.hairline}` 白色/ 浅色的颜色通道, 使其保持可见 `{colors.canvas}`.
- 活动: 以 A 填充相同的 2px `{colors.ink}` 外环和 2px 白色内间间隙, 创建 Nike签名的同心环“ 选定” 状态。 默认和活动之间的大小不变 。

**`badge-promo`**
- Background `{colors.canvas}` with 1px hairline `{colors.hairline}`, text `{colors.ink}`, type `{typography.caption-sm}`, rounded `{rounded.lg}`, padding `4px 12px`.
- 坐在产品图像(卡片的左上方)的顶部,上面有"Just In","Coming Soon","回收材料","Member Enterpress"等拷贝.

**`badge-sale-text`**
- Inline price-row text in `{colors.sale}` with no background — the only "badge" in the system that has no container.

### 导航

**`utility-bar`** ——顶端电线条
- Background `{colors.soft-cloud}`, text `{colors.ink}`, type `{typography.caption-sm}`, height ~36px, rounded `{rounded.none}`.
- 右对齐的集群:“寻找存储 ” 帮助 —— 加入我们 —— 签名 ” 。 总是在列; 永远不会崩溃 。

**`primary-nav`** ——主导航.
- Background `{colors.canvas}`, text `{colors.ink}`, type `{typography.body-strong}` for nav links, height 56–64px, rounded `{rounded.none}`.
- Layout: Nike swoosh logo at left (32×32), centered nav row ("New & Featured · Men · Women · Kids · Jordan · Nike SKIMS · Sport"), right cluster (search pill, wishlist heart icon, bag icon).
- 活动区域得到一个 2px- 下划线在 `{colors.ink}` - 没有任何背景填充。

**Sub-nav 脱光** (PLP) ——出现在主导航下,带有面包屑+排序+隐藏式过滤器控制.
- 一样 `{colors.canvas}` 带有背景 1px 设置 hairline-soft 底边.
- 左侧:面包屑 `{typography.caption-md}` `{colors.mute}` 由 " / " 分隔开。
- 右:"隐藏过滤器"切换+"Sort By:..." 滴滴——均在 `{typography.button-md}` 带有切夫龙图标.

**顶部导航( 移动)**
- Hamburger menu icon (left), Nike swoosh (center), search + bag icons (right).
- 搜索胶囊形在窄宽处崩溃成只限图标的按钮; 点击可扩展全宽覆盖的搜索胶囊形 `{rounded.md}`.
- 初等导航崩溃成一个从左侧滑入的全高抽屉,上面列出自上而下带有的导航行 `{spacing.xl}` 垂直粘贴。

### 标志性组件

**`pdp-disclosure-row`** ——PDP信息手风琴排.
- 堆叠的行,用于“查看产品细节”、“测试和返回”、“审查(n)” `{spacing.xl}` 垂直粘贴和 a 1px `{colors.hairline}` 下方为分隔符。
- 标签 `{typography.body-strong}` `{colors.ink}` 左对齐; 切夫龙 `{colors.ink}` 右对齐。

**`faq-row`** — `/membership` 风琴
- Identical pattern to `pdp-disclosure-row` but with `{typography.heading-md}` label weight; 1px `{colors.hairline}` divider below each.

**`filter-sidebar`** - 进工党左侧栏
- 集装箱 `{colors.canvas}`,四舍五入 `{rounded.none}`.
- Section headers `{typography.body-strong}` `{colors.ink}` with `{spacing.lg}` (18px) vertical gap between groups.
- 活动过滤器获得一个 1px 墨水下划线; 括号内的计数 `{colors.mute}`.

**`footer`**
- Background `{colors.canvas}` with a single 1px `{colors.hairline}` top divider.
- Four columns: Resources / Help / Company / Promotions & Discounts, each with column header `{typography.body-strong}` `{colors.ink}` and link list `{typography.caption-md}` `{colors.mute}`.
- 列下方:水平规则,然后是 fine-print 与 `{typography.utility-xs}` `{colors.mute}` (版权、地方性转换器、术语、隐私、供应链行为)。

## 设计建议与禁忌

> **中文导读**　应用到运动新品时，保持“重黑字通栏运动摄影”的视觉层次。用于研究文献前，先复核信息密度与主操作的可见性。



**中文初译与保留英文 · 待复核**

### 建议做法
- 准备金 `{typography.display-campaign}` 专供编辑运动首屏关卡——永远不要使用 96px Futura)用于区划标题或产品标题.
- 使用 `{component.button-primary}` (`{colors.ink}` 胶囊形)作为每个景点的单项主动作。 `{component.button-secondary}` (`{colors.soft-cloud}` 胶囊形),作为柔软的替代品.
- 开始拍摄每张产品照片 `{colors.soft-cloud}` ——灰色是系统"studio".
- 保持所有CTA的胶囊形形状 `{rounded.lg}` (30px。从不引入正方形或 `{rounded.sm}` 按钮。
- 使用 `{colors.sale}` 只在价格行上——从不在背景,徽章,或界面框架上.
- 堆叠内容部分 : `{spacing.section}` (48px)节奏,没有装饰性的划分它们之间的分;摄影的血缘是分化者.
- 以图像为主的 CTAs `{component.button-outline-on-image}` (白丸)在下左——系统普遍"处理这个图像"的位置.

### 应避免的做法
- Don't introduce drop shadows or card elevation. Cards sit flat on the page; the only depth cue is the 1px inset hairline on sticky bars.
- Don't use any of the category accent colors (`{colors.accent-pink}`, `{colors.accent-purple-soft}`, `{colors.accent-teal}`) for primary chrome — they belong to swatch dots, soft tile fills, and editorial moments only.
- Don't replace `{colors.ink}` with a near-black gray like `{colors.charcoal}` for a CTA — Nike's primary pill is true `#111111`.
- Don't pad inside product cards. The image is full-bleed; metadata sits directly below with `{spacing.sm}` (8px) between rows.
- Don't put two campaign-tile lockups in the same row at the same scale — Nike alternates a single full-bleed editorial tile with a 2-up or 4-up product/category grid.
- Don't underline anything other than `{typography.link-md}` inline links and the active primary-nav indicator. Buttons, headings, and prices stay un-underlined.
- Don't introduce a third button shape. Pill or icon-circular — that's the entire button shape vocabulary.

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。



**中文初译与保留英文 · 待复核**

### 断点

| Name | Width | Key Changes |
|---|---|---|
| ultrawide | 1920px+ | Content max-width holds at ~1440px; outer gutters grow to ~80px on each side |
| desktop-large | 1440px | Default desktop layout — 3-up product grid, 4-up clothing strip, full primary nav |
| desktop | 1200px | Same as large with slightly narrower outer gutters |
| desktop-small | 1024px | Filter sidebar starts compressing; sport rail shows ~3 visible tiles |
| tablet | 1023–961px | 3-up PLP collapses to 2-up; "Hide Filters" becomes a default toggle |
| tablet-narrow | 960–640px | Primary nav center cluster collapses to a hamburger drawer; search pill becomes icon-only |
| mobile-landscape | 639–600px | 2-up PLP collapses to 1-up; product cards become full-width with image and metadata stacking |
| mobile | 599–320px | Single-column everything; campaign tiles render at full screen width with shorter Futura sizes (~64px) |

### 触控区域
All interactive elements meet WCAG AAA (44×44px minimum). Pills (`{component.button-primary}`, `{component.button-secondary}`) sit at 48px height with 32px horizontal padding. Icon-circular buttons (`{component.button-icon-circular}`) sit at 40px — Nike's PDP carousel paddle and wishlist heart sit just under AAA but above AA at 40×40, with hit-target padding extending the tappable area to 48px+. Filter-chip pills are 40px height with 16px padding.

### 窄屏布局调整
- **初等导航 :** 桌面中心集群 – 由汉堡在swoush左侧触发的移动抽屉.
- **进工党 grid:** 3-up → 2-up → 1-up at 1023, 599, and below; 沟槽从 `{spacing.sm}` 改为: `{spacing.xs}` 手机上,我刚从电话里找到的
- **过滤侧边栏 :** 220px fixed ~"隐藏过滤器"切换 ~ 关闭扫描屏全屏过滤抽屉在移动中.
- **体育栏杆:** 桌面水平滚动 ~5 可见 ~ 移动水平滚动 ~1.5 可见( peek- next- card 模式)。
- **区域间距 :** `{spacing.section}` 48px 桌面 – 数据 32px 平板电脑 24px 移动,以保持编辑节奏紧凑在小屏幕上.
- **编辑活动标题:** 桌面 96px · 平板电脑 64px ■ 流动 48px, line-height 留在原点 0.9 跨越各种大小。

### 图片适配
- 产品图像具有反应能力 1:1 在所有断点上的比例——图像尺度,比例不.
- 编辑运动用艺术指导作物:a 16:9 桌面交换中的宽首屏 4:5 移动上的照片,所以图保持中心,标题仍然有燃烧空间。
- All non-critical product imagery is lazy-loaded as the user scrolls into the next grid row.

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。



**中文初译与保留英文 · 待复核**

1. 一次聚焦一个组件。 将 YAML 输入从前置事务中拉出, 并验证每个属性解析 。
2. 直接引用组件名称和符号( Q)`{colors.ink}`, `{component.button-primary-active}`, `{rounded.lg}`)——在散文中不要用复写颜色名称或弧度来解释.
3. 运行 `npx @google/design.md lint DESIGN.md` 编辑后 - `broken-ref`, `contrast-ratio`,以及 `orphaned-tokens` 自动发出警告。
4. Add new variants as separate component entries (`-active`, `-disabled`, `-focused`) — do not bury them inside prose. Nike's pressed state (`scale(0.5) opacity 0.5`) is intentional and must be its own entry, not a hover stand-in.
5. 默认正文为 `{typography.body-md}`; 联系范围 `{typography.body-strong}` 用于产品名称和主导航链接; 保留 `{typography.display-campaign}` 严格地说,是首屏竞选的锁。
6. 保留 `{colors.ink}` 很少的每个视图——如果一个以上的固黑胶囊形或块在同一折叠中出现,则将一个中和到 `{component.button-secondary}` 或 `{component.button-outline-on-image}`.
7. 引入新组件时,询问是否可以用现有的避孕药+平卡+摄影-上-上表示.`{colors.soft-cloud}` 词汇表在添加新符号之前。系统的力量在于它几乎永远不需要新的符号。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。



**中文初译与保留英文 · 待复核**

- **Mobile screenshots not captured** — responsive behavior described above synthesizes Nike's known mobile pattern (hamburger drawer, 1-up grid, headline downscale) from desktop evidence and the breakpoint list extracted from tokens.
- **Hover states not documented** by system policy — Nike's CSS uses `--pds-color-element-hover` and `--pds-color-text-hover` tokens but these are not included here.
- **对话框/ 模式样式** 无法从捕获的表面确认除地理选择器和国证药配对之外的其他情况;没有记录袋、愿望清单和登录表。
- **窗体字段样式** 用于检查、注册和地址表的表格没有在捕获的表面中存在——只有搜索胶囊形有记录。
- **袋和许愿名单** 图标状态变体(填充的计数徽章)在捕获的页面中不可见。

## 设计词元原值

```yaml
---
version: alpha
name: Nike-design-analysis
description: |
  A photography-first commerce system built on extreme typographic contrast — towering uppercase Futura display lockups burned into editorial campaign imagery, sitting above a dense, neutral, near-monochrome retail chrome of pill-shaped black CTAs, gray search and tag pills, and tight 8px-grid product cards. The brand's voice is athletic, kinetic, and absolute: pure black, pure white, a single soft surface gray, and a deliberately small set of semantic accents (sale red, success green, restrained category tints) — every chromatic moment is reserved for editorial photography or pricing signal, never decorative chrome.

colors:
  primary: "#111111"
  on-primary: "#ffffff"
  canvas: "#ffffff"
  soft-cloud: "#f5f5f5"
  ink: "#111111"
  charcoal: "#39393b"
  ash: "#4b4b4d"
  mute: "#707072"
  stone: "#9e9ea0"
  hairline: "#cacacb"
  hairline-soft: "#e5e5e5"
  sale: "#d30005"
  sale-deep: "#780700"
  success: "#007d48"
  success-bright: "#1eaa52"
  info: "#1151ff"
  info-deep: "#0034e3"
  accent-pink: "#ed1aa0"
  accent-pink-soft: "#ffb0dd"
  accent-purple-soft: "#beaffd"
  accent-purple-pale: "#d6d1ff"
  accent-teal: "#0a7281"
  accent-pink-deep: "#4c012d"

typography:
  display-campaign:
    fontFamily: Nike Futura ND
    fontSize: 96px
    fontWeight: 500
    lineHeight: 0.9
    letterSpacing: 0
    textTransform: uppercase
  heading-xl:
    fontFamily: Helvetica Now Display Medium
    fontSize: 32px
    fontWeight: 500
    lineHeight: 1.2
    letterSpacing: 0
  heading-lg:
    fontFamily: Helvetica Now Display Medium
    fontSize: 24px
    fontWeight: 500
    lineHeight: 1.2
    letterSpacing: 0
  heading-md:
    fontFamily: Helvetica Now Display Medium
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.75
    letterSpacing: 0
  body-md:
    fontFamily: Helvetica Now Text
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-strong:
    fontFamily: Helvetica Now Text Medium
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0
  button-lg:
    fontFamily: Helvetica Now Display Medium
    fontSize: 24px
    fontWeight: 500
    lineHeight: 1.2
    letterSpacing: 0
  button-md:
    fontFamily: Helvetica Now Text Medium
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0
  button-sm:
    fontFamily: Helvetica Now Text Medium
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0
  link-md:
    fontFamily: Helvetica Now Text
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.75
    letterSpacing: 0
    textDecoration: underline
  caption-md:
    fontFamily: Helvetica Now Text Medium
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0
  caption-sm:
    fontFamily: Helvetica Now Text Medium
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0
  utility-xs:
    fontFamily: Helvetica Neue
    fontSize: 9px
    fontWeight: 500
    lineHeight: 1.75
    letterSpacing: 0

rounded:
  none: 0px
  sm: 18px
  md: 24px
  lg: 30px
  full: 9999px

spacing:
  xxs: 2px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 18px
  xl: 24px
  xxl: 30px
  section: 48px

components:
  button-primary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 16px 32px
    height: 48px
  button-primary-active:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
  button-secondary:
    backgroundColor: "{colors.soft-cloud}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 16px 32px
    height: 48px
  button-outline-on-image:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 12px 24px
  button-icon-circular:
    backgroundColor: "{colors.soft-cloud}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    size: 40px
  search-pill:
    backgroundColor: "{colors.soft-cloud}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 8px 16px
    height: 40px
  search-pill-focused:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
  filter-chip:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 8px 16px
  filter-chip-active:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
  badge-promo:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.caption-sm}"
    rounded: "{rounded.full}"
    padding: 4px 12px
  badge-sale-text:
    textColor: "{colors.sale}"
    typography: "{typography.caption-md}"
  product-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-strong}"
    rounded: "{rounded.none}"
    padding: 0px
  product-card-image:
    backgroundColor: "{colors.soft-cloud}"
    rounded: "{rounded.none}"
  swatch-dot:
    backgroundColor: "{colors.ink}"
    rounded: "{rounded.full}"
    size: 12px
  swatch-dot-active:
    backgroundColor: "{colors.ink}"
    rounded: "{rounded.full}"
    size: 12px
  campaign-tile:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.display-campaign}"
    rounded: "{rounded.none}"
  category-icon-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.caption-md}"
    rounded: "{rounded.none}"
  member-benefit-card:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.heading-lg}"
    rounded: "{rounded.none}"
  faq-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.heading-md}"
    rounded: "{rounded.none}"
    padding: 24px 0px
  pdp-disclosure-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-strong}"
    rounded: "{rounded.none}"
    padding: 24px 0px
  utility-bar:
    backgroundColor: "{colors.soft-cloud}"
    textColor: "{colors.ink}"
    typography: "{typography.caption-sm}"
    rounded: "{rounded.none}"
    height: 36px
  primary-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-strong}"
    rounded: "{rounded.none}"
    height: 56px
  filter-sidebar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-strong}"
    rounded: "{rounded.none}"
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.mute}"
    typography: "{typography.caption-md}"
    rounded: "{rounded.none}"
---
```
