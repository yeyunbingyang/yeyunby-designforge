# Oura · 设计规范

**中文导读与初译**　按主题对应英文主稿。技术字面量、表格和难以确认的段落保留英文。译文待人工校订。

## 概览

> **中文导读**　暖纸色配合衬线标题，指环轮廓与圆形进度相互呼应。解释性文字保持克制。



**中文初译与保留英文 · 待复核**

Oura's web presence reads like a printed field journal that learned to breathe. The default surface is a warm paper cream (`{colors.canvas}` — #f7f1e8) rather than white, and everything sits on it with generous air: a light, high-contrast serif for the big statements, a calm grotesque sans for everything you actually read, and full-bleed lifestyle photography that carries most of the emotional weight. Where a typical wellness-tech site would reach for gradients and glassmorphism, Oura reaches for restraint — flat fills, hairline rules, and long vertical silences between sections.

系统运行着三个表面的"世界". **奶油世界( 奶油世界 )** (`{colors.canvas}`)是营销和编辑内容的母基地. **墨水世界( 墨水世界 )** (`{colors.ink-band}` / `{colors.ink-band-soft}`)是专为脚手和"新闻里"乐队保留的近黑舞台,其中奶油卡像剪辑一样漂浮在暗桌子上. **银色世界** (`{colors.surface-grey}` → `{colors.silver}`)是一种冷却的机器灰色梯度,只用于产品展示的页面,其中环像珠宝一样被拍照.

颜色纪律是签名动作。 整个调色板是土质的 —— 芥子和金色( Name`{colors.gold}`, `{colors.ochre}`), clay 和咖啡( 咖啡) (`{colors.clay}`, `{colors.espresso}`橄榄和贤淑(A.`{colors.forest}`, `{colors.sage}`) ——这些都以强调色带,插图,分数/数据可视化的形式出现,从不作为按钮. 按钮带有一个单一的,故意的例外: **动作蓝色** (`{colors.primary}` — #2a72de),仅用于决定性的转换瞬间("Explocation","Shop All Products"). 温暖的品牌中性. `{colors.stone}` (#4a4741) 比较安静的工作——文字标记,编辑胶囊形,形成字段,轮廓,和链接——所以蓝色从不用竞争.

**关键特征 :**
- Warm-paper canvas (`{colors.canvas}`) as the default surface, not white — cream is the brand's resting state.
- A two-typeface voice: `{typography.display}` (Editorial New, a light high-contrast serif) for headlines, `{typography.body}` (AkkuratLL, a neutral grotesque) for reading.
- One decisive **action blue** (`{colors.primary}`) reserved strictly for primary CTAs; every other button is warm-neutral `{colors.stone}` or cream.
- 土豆强调色家族——芥末, clay,橄榄——用于带,插图和数据视频,故意不扣.
- Fully-rounded pill buttons (`{rounded.full}`) against softly-rounded cards (`{rounded.lg}`) and large-radius product images (`{rounded.xl}`).
- 三个表面世界以可预测的节奏循环:奶油社论 → 黑色新闻/脚手乐队 → 银制品舞台.
- Photography-first hierarchy: full-bleed imagery leads, UI recedes to hairlines and quiet labels.

## 配色

> **中文导读**　先看主色 `#2a72de`，再对照以下色值在背景、文字和操作中的分工。`primary`（#2a72de）、`on-primary`（#ffffff）、`stone`（#4a4741）、`on-stone`（#ffffff）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#2a72de` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `stone` | `#4a4741` | `专用色，参照下文` |
| `on-stone` | `#ffffff` | `对应背景上的前景色` |
| `clay` | `#6b443d` | `专用色，参照下文` |
| `espresso` | `#39221e` | `专用色，参照下文` |
| `gold` | `#af751b` | `专用色，参照下文` |
| `ochre` | `#bc924c` | `专用色，参照下文` |
| `gold-soft` | `#ddaa61` | `专用色，参照下文` |
| `gold-pale` | `#ddbe78` | `专用色，参照下文` |
| `gold-deep` | `#684d07` | `专用色，参照下文` |
| `forest` | `#224228` | `专用色，参照下文` |
| `olive` | `#5c6f5d` | `专用色，参照下文` |
| `sage` | `#849671` | `专用色，参照下文` |
| `sage-mute` | `#7b886d` | `专用色，参照下文` |
| `sage-pale` | `#ced4b8` | `专用色，参照下文` |
| `canvas` | `#f7f1e8` | `画布` |
| `surface` | `#ffffff` | `界面表面` |
| `surface-grey` | `#ececec` | `界面表面` |
| `silver` | `#cccac7` | `专用色，参照下文` |
| `ink-band` | `#000000` | `文字与图形` |
| `ink-band-soft` | `#19191c` | `文字与图形` |
| `ink` | `#1c1b1a` | `文字与图形` |
| `ash` | `#838280` | `专用色，参照下文` |
| `mute` | `#a8a5a0` | `专用色，参照下文` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `hairline` | `#e1dcd3` | `细边线` |
| `error` | `#e33a22` | `错误` |

**中文初译与保留英文 · 待复核**

> 分析的资料来源:主页、 Oura 环 5 存储页面、活动与移动页面、临床与科学专家页面。下面的调色板将全部四个调和成一个系统。

### 品牌色与强调色
- **蓝色行动** (`{colors.primary}` — #2a72de: 单色转换颜色。将初级CTA丸(“爆炸”、“所有产品”)填充为 `{colors.on-primary}` 文本。没有其它地方使用,不是用于链接,也不是用于强调色。
- **Stone** (`{colors.stone}` — #4a4741): the warm taupe-brown brand neutral. Carries the wordmark, secondary/editorial pill buttons, form-field fills, circular-icon outlines, and default link color. This is the color that makes Oura feel "Oura."
- **Clay** (`{colors.clay}` — #6b443d:一种暖红褐色的,用于配音带和内容卡片(例如活动页的"你的"). Oura 活动得分"乐队.
- **埃斯佩索 爱斯佩索 Espresso** (`{colors.espresso}` — #39221e:最暗的棕色,用于深强调色填充和金色表面丰富的文字.
- **Gold** (`{colors.gold}` — #af751b) / **Ochre** (`{colors.ochre}` — #bc924c) / **Gold Soft** (`{colors.gold-soft}` — #ddaa61) / **Gold Pale** (`{colors.gold-pale}` — #ddbe78) / **Gold Deep** (`{colors.gold-deep}` — #684d07): the mustard ramp. Powers warm illustration, the activity-ring dashboard card, and score data-visualisation.
- **Forest** (`{colors.forest}` — #224228) / **Olive** (`{colors.olive}` — #5c6f5d) / **Sage** (`{colors.sage}` — #849671) / **Sage Mute** (`{colors.sage-mute}` — #7b886d) / **Sage Pale** (`{colors.sage-pale}` — #ced4b8): the olive ramp, used for calm accent bands, illustration, and secondary data-visualisation.

### 界面表面
- **页面底色** (`{colors.canvas}` — #f7f1e8:所有编辑和营销表面的签名热纸背景.
- **界面表面** (`{colors.surface}` — #ffffff:纯白的,为高的牌, circular "+"在人牌上上覆盖按钮.
- **表面灰质** (`{colors.surface-grey}` — #ececec:产品页梯度和光功率的光端填充.
- **银** (`{colors.silver}` — #cccac7:产品显示页上使用的凉爽灰色,并作为选定的tab边框.
- **墨水带** (`{colors.ink-band}` — #000000:脚步/新闻乐队的真黑舞台.
- **墨水带柔软** (`{colors.ink-band-soft}` — #19191c:指足部表面所用的近黑,比纯黑色更暖的毛发.
- **细边线** (`{colors.hairline}` — #e1dcd3: 温暖 1px 奶油上的分水器(一种低不透明度的墨水混合在页面底色上)。

### 文字颜色
- **墨水( 墨水 )** (`{colors.ink}` — #1c1b1a:主要标题和奶油上的身体文字.
- **Stone** (`{colors.stone}` — #4a4741): secondary text and editorial emphasis on cream.
- **灰尘** (`{colors.ash}` — #838280: 哑灰色表示 meta 文本、标题下的标题和工具标题。
- **静音** (`{colors.mute}` — #a8a5a0: 温暖灰色,用于最安静的字幕和暗带上的副文本.
- **黑暗时** (`{colors.on-dark}` — #ffffff: 墨水银界上的文字和图标.

### 语义色
- **错误** (`{colors.error}` — #e33a22: 形式字段的验证和焦点- 错误状态( 焦点电子邮件字段边框) 。

## 字体排版

> **中文导读**　标题样张使用 `Editorial New`，字号 `110px`，字重 `300`，行高 `1.05`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display` | `Editorial New` | `110px` | `300` | `1.05` | `0` |
| `display-2` | `Editorial New` | `80px` | `300` | `1.1` | `0` |
| `heading-1` | `Editorial New` | `68px` | `300` | `1.1` | `0` |
| `heading-2` | `Editorial New` | `40px` | `300` | `1.15` | `0` |
| `heading-3` | `AkkuratLL` | `40px` | `400` | `1.25` | `0` |
| `title` | `AkkuratLL` | `32px` | `400` | `1.25` | `0` |
| `lead` | `Editorial New` | `24px` | `100` | `1.25` | `0` |
| `body-lg` | `AkkuratLL` | `20px` | `400` | `1.5` | `0` |
| `body` | `AkkuratLL` | `18px` | `400` | `1.5` | `0` |
| `body-sm` | `AkkuratLL` | `16px` | `400` | `1.5` | `0` |
| `button` | `AkkuratLL` | `16px` | `600` | `1` | `0` |
| `ui` | `AkkuratLL` | `14px` | `400` | `1.4` | `0` |
| `caption` | `AkkuratLL` | `13px` | `400` | `1.4` | `0` |
| `eyebrow` | `AkkuratLL` | `12px` | `700` | `1.2` | `1px` |

**中文初译与保留英文 · 待复核**

### 字体族
Two families carry the entire system, and the tension between them is the point.

- **Editorial New** (`{typography.display}`, `{typography.heading-1}`, `{typography.heading-2}`, `{typography.lead}`: 轻度,高低调过渡 serif 用于显示标题、标题和偶尔出现的轻质铅段。 100 和 300 ——所以大尺寸读作优雅,而非重.活动页用斜体字("move")显示. *以手定式编辑方式繁荣。
- **AkkuratLL** (`{typography.heading-3}` 结束 `{typography.caption}`:一种中立的瑞士杂耍,它能做所有真正的阅读工作——子标题,身体,UI标签,按钮,标题. 300 / 400 / 600 / 700.

### 字号层级

| Token | Family | Size | Weight | Line Height | Use |
|---|---|---|---|---|---|
| `{typography.display}` | Editorial New | 110px | 300 | 1.05 | Homepage hero headline ("Subtle. Power.") |
| `{typography.display-2}` | Editorial New | 80px | 300 | 1.1 | Secondary-page display headlines |
| `{typography.heading-1}` | Editorial New | 68px | 300 | 1.1 | Large page titles |
| `{typography.heading-2}` | Editorial New | 40px | 300 | 1.15 | Section headlines |
| `{typography.heading-3}` | AkkuratLL | 40px | 400 | 1.25 | Sans section headings / large stats |
| `{typography.title}` | AkkuratLL | 32px | 400 | 1.25 | Card titles, sub-section titles |
| `{typography.lead}` | Editorial New | 24px | 100 | 1.25 | Light-serif intro / lead paragraphs |
| `{typography.body-lg}` | AkkuratLL | 20px | 400 | 1.5 | Emphasised body copy |
| `{typography.body}` | AkkuratLL | 18px | 400 | 1.5 | Default body text |
| `{typography.body-sm}` | AkkuratLL | 16px | 400 | 1.5 | Dense body, links, form text |
| `{typography.button}` | AkkuratLL | 16px | 600 | 1 | Button labels |
| `{typography.ui}` | AkkuratLL | 14px | 400 | 1.4 | Nav links, tabs, utility UI |
| `{typography.caption}` | AkkuratLL | 13px | 400 | 1.4 | Captions, footnotes |
| `{typography.eyebrow}` | AkkuratLL | 12px | 700 | 1.2 | Small-caps overlines ("IN THE NEWS", "FEATURED ARTICLE") |

### 原则
- Serif 感受, 求事实。 `{typography.display}` 并且其兄弟姐妹只出现在大尺寸的,高中风对比可辨别和表现; `{typography.body}`.
- 细微显示字重。 serif 头条靠着字重 100–300,所以规模——而不是大胆——就形成了等级.
- 静态超线。 区域背景设置为 `{typography.eyebrow}` (上行,轻追)而非重踢者.

### 替代字体
Both faces are proprietary. For open-source builds, substitute **Editorial New** with **Fraunces** or **Newsreader** (both high-contrast serifs — set optical size high and weight low to match the thin display feel), and **AkkuratLL** with **Inter** or **Hanken Grotesk** (neutral grotesques with similar x-height). When substituting, nudge display line-height up slightly (Fraunces runs a touch taller than Editorial New) and keep body tracking at 0.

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

**中文初译与保留英文 · 待复核**

### 间距系统
- **基地单位**: 8px.
- **脚本**: `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 24px · `{spacing.xl}` 32px.
- 纸牌内部坐着 `{spacing.lg}`; 紧凑的效用组合(窗体编版、芯片编版) , 位于 `{spacing.sm}`–`{spacing.md}`节奏故意很大——空白奶油分离内容块的纵向长空,让摄影和头条呼吸.

### 网格与容器
- Content is center-constrained within a wide max-width, with full-bleed photography breaking out to the viewport edges.
- 运行的卡网 3- 上(人牌、福利三等奖)和 4- 上(新闻/专家木马),倒塌走向 1- 上窄屏幕上。
- 产品页面替代以边际对边媒体为中心单栏展示.

### 留白规则
Empty cream is a design element, not leftover space. Large silences between sections group related content and pace the scroll like chapters. UI chrome stays minimal so the eye rests on imagery and headlines.

### 响应式布局

#### 断点
| Name | Width | Key Changes |
|---|---|---|
| Desktop | ≥ 1280px | Full multi-column grids, horizontal nav, large display type |
| Laptop | 1024–1279px | Slightly tightened gutters, same structure |
| Tablet | 768–1023px | 4-up grids → 2-up, nav begins to condense |
| Mobile | ≤ 767px | Single-column stacks, hamburger nav, display type scales down (110px → ~48px), pill CTAs go full-width-ish |

(提取的介质-清水数据跨度中观察到的断点梯度) 1280 → 1024 → 896 → 768 → 600 → 480 → 320px.)

#### 触控区域
胶囊形按钮( Name`button-primary`, `button-secondary`和 (中文(简体) ). circular 图标按钮(`button-icon-circular`) 大小,可自在地敲击;至少保持交互控制 44×44px 手提箭头和"+" person-card 按钮是 circular 和手指大小的。

#### 窄屏布局调整
- 水平导航在平板断点下方坍塌为汉堡;推车和文字标记持续.
- Multi-column card grids collapse 4-up → 2-up → 1-up.
- 银制品展示使其中心单柱媒体保持大小各异,并简单缩放图像.
- 脚注链接列从 a 重流 4- 排成一排成一排

#### 图片适配
Photography is full-bleed and art-directed, often edge-to-edge on mobile. Product imagery uses large-radius rounded frames (`{rounded.xl}`); editorial imagery is frequently un-rounded full-bleed. Images lazy-load as sections enter the viewport.

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。



**中文初译与保留英文 · 待复核**

| Level | Treatment | Use |
|---|---|---|
| 0 — Flat | No shadow; separation by color-world shift or `{colors.hairline}` rule | Default on cream; most sections |
| 1 — Resting card | Very soft, low-opacity drop shadow | News cards on the black band, the Technical Specifications card |
| 2 — Floating | Slightly deeper, more diffuse soft shadow | Product-showcase media cards, elevated content cards |
| 3 — Overlay | Strong diffuse shadow + scrim | Modals / dialogs (rare) |

深度被低估了,在奶油上,通过表面世界的变换(cream → 黑 → 银)和细边线分割器而不是沉重的高空分割器分离的片段,如果出现阴影,它们就很柔软,温暖,而且不透明——从不硬或高低的分层.

### 装饰性深度
Depth mostly comes from **photography** (full-bleed lifestyle imagery, machined product renders on the silver stage) and from **warm accent bands** (`{colors.clay}`, `{colors.gold}` families) that recede or advance a section. Subtle radial glows appear behind product imagery on the store page to lift the ring off its grey backdrop.

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（4px）、`sm`（8px）、`md`（12px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `4px` |
| `sm` | `8px` |
| `md` | `12px` |
| `lg` | `24px` |
| `xl` | `40px` |
| `full` | `9999px` |

**中文初译与保留英文 · 待复核**

### 圆角层级

| Token | Value | Use |
|---|---|---|
| `{rounded.none}` | 0px | Full-bleed imagery, bands, nav |
| `{rounded.xs}` | 4px | Small utility chips, tight controls |
| `{rounded.sm}` | 8px | Small cards, badges, list items |
| `{rounded.md}` | 12px | Form fields (email input) |
| `{rounded.lg}` | 24px | Content cards, person cards, news cards |
| `{rounded.xl}` | 40px | Large product-image cards on the store page |
| `{rounded.full}` | 9999px | Pill buttons, tabs, circular icon buttons, stat badges |

### 图片形状
Product and lifestyle imagery is generous and soft-cornered: product cards use `{rounded.xl}`, editorial and person imagery uses `{rounded.lg}` or runs full-bleed with no radius. Person cards are near-portrait rectangles with a small circular "+" affordance in the corner. Stat readouts ("99%", "95%", "90%") sit in perfect circles (`{rounded.full}`).

## 组件与状态

> **中文导读**　以 `nav-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“查看一周活动环”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `nav-bar` | `背景色 {colors.canvas} · 文字色 {colors.stone} · 排版 {typography.ui} · 圆角 {rounded.none}` |
| `announcement-bar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.eyebrow} · 圆角 {rounded.none}` |
| `hero` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display} · 圆角 {rounded.none}` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.full}` |
| `button-secondary` | `背景色 {colors.stone} · 文字色 {colors.on-stone} · 排版 {typography.button} · 圆角 {rounded.full}` |
| `button-on-dark` | `背景色 {colors.canvas} · 文字色 {colors.stone} · 排版 {typography.button} · 圆角 {rounded.full}` |
| `button-outline` | `背景色 {colors.ink-band} · 文字色 {colors.on-dark} · 边框色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.full}` |
| `button-outline-stone` | `背景色 {colors.canvas} · 文字色 {colors.stone} · 边框色 {colors.stone} · 排版 {typography.button} · 圆角 {rounded.full}` |
| `button-icon-circular` | `背景色 {colors.surface} · 文字色 {colors.stone} · 边框色 {colors.hairline} · 圆角 {rounded.full}` |
| `text-input` | `背景色 {colors.stone} · 文字色 {colors.on-stone} · 排版 {typography.body-sm} · 圆角 {rounded.md}` |
| `text-input-focused` | `背景色 {colors.surface} · 文字色 {colors.ink} · 边框色 {colors.error} · 排版 {typography.body-sm} · 圆角 {rounded.md}` |
| `feature-card` | `背景色 {colors.surface} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `feature-card-elevated` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `product-card` | `背景色 {colors.surface-grey} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.xl}` |
| `person-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.lg}` |
| `stat-badge` | `背景色 {colors.canvas} · 文字色 {colors.stone} · 排版 {typography.title} · 圆角 {rounded.full}` |
| `pill-tab` | `背景色 {colors.canvas} · 文字色 {colors.stone} · 边框色 {colors.silver} · 排版 {typography.ui} · 圆角 {rounded.full}` |
| `eyebrow-label` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.eyebrow} · 圆角 {rounded.none}` |
| `news-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `footer` | `背景色 {colors.ink-band-soft} · 文字色 {colors.on-dark} · 排版 {typography.body-sm} · 圆角 {rounded.none}` |
| `ex-pricing-tier` | `description Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface. · 背景色 {colors.surface} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `ex-pricing-tier-featured` | `description Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode). · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `ex-product-selector` | `description Color/size picker chrome — fashion / DTC variant selector. · 背景色 {colors.surface} · 圆角 {rounded.lg} · 内边距 {spacing.md}` |
| `ex-cart-drawer` | `description Shopping cart drawer — DTC / fashion brand actual cart chrome. · 背景色 {colors.surface} · 圆角 {rounded.lg} · 内边距 {spacing.lg} · item-divider {colors.hairline}` |
| `ex-app-shell-row` | `description Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.sm} · 内边距 {spacing.sm} {spacing.md}` |
| `ex-data-table-cell` | `description Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm. · headerBackground {colors.surface} · 表头排版 {typography.eyebrow} · 正文排版 {typography.body-sm} · cellPadding {spacing.sm} {spacing.md} · rowBorder {colors.hairline}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside. · 背景色 {colors.surface} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as feature-card with elevated shadow. · 背景色 {colors.surface} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `ex-empty-state-card` | `description Empty-state illustration frame. · 背景色 {colors.surface} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · 图注排版 {typography.body}` |
| `ex-toast` | `description Toast notification surface — feature-card shape + medium shadow. · 背景色 {colors.surface} · 圆角 {rounded.lg} · 内边距 {spacing.sm} {spacing.md} · 排版 {typography.body-sm}` |

**中文初译与保留英文 · 待复核**

> 仅记录默认状态和(在真正提取的情况下)活动状态/前置状态。 `components:` 输入前置事项。

### 导航

**`nav-bar`** ——奶油上方导航.
- Background `{colors.canvas}`, links in `{colors.stone}` at `{typography.ui}`, no radius. Slots: OURA wordmark (left, `{colors.stone}`), center dropdown links (Shop, Your Health, Why Oura, For Organizations), cart icon (right). Sits flush on the cream canvas with no divider until scrolled.

**`announcement-bar`** - 顶级宣传条
- Full-width cream strip above the nav, centered `{typography.eyebrow}` text in `{colors.ink}` (e.g. free-trial offer copy). No radius, no background shift — it reads as the top edge of the paper.

### 首屏们

**`hero`** ——开页发言
- Cream background, `{typography.display}` serif headline in `{colors.ink}` (homepage: "Subtle. Power."), a small serif eyebrow label above, and a single `button-primary` blue pill CTA. Often paired with full-bleed product/lifestyle photography directly beneath the headline.

### 按钮

**`button-primary`** ——初级转换型CTA.
- Background `{colors.primary}`, text `{colors.on-primary}`, type `{typography.button}`, fully rounded (`{rounded.full}`). The only blue in the interface. Used for "Explore" and "Shop All Products".

**`button-secondary`** 编辑/次要行动
- Background `{colors.stone}`, text `{colors.on-stone}`, `{typography.button}`, `{rounded.full}`. The warm-neutral pill for content actions ("Why Oura", "How It Works").

**`button-on-dark`** ——暗面乳油丸
- Background `{colors.canvas}`, text `{colors.stone}`, `{typography.button}`, `{rounded.full}`. Used for "Read More" and card actions floating on the black news band. (Extracted button variant: cream fill, stone text, full radius.)

**`button-outline`** 黑/光片的纲要胶囊形
- Transparent 结束 `{colors.ink-band}`, 1px `{colors.on-dark}` 边框,白文本, `{rounded.full}`低度行动,而不是暗影

**`button-outline-stone`** - 奶油上的避孕药
- 奶油背景, 1px `{colors.stone}` 边框, `{colors.stone}` 文本, 单词 `{rounded.full}`. 低强调行动在纸面布。

**`button-icon-circular`** — Circular 图标控件
- Circular (`{rounded.full}`) control for carousel arrows and the person-card "+" affordance. Two flavours: a white surface circle (`{colors.surface}`) with a hairline edge for the "+" overlays, and a stone-outlined circle for the carousel arrows.

### 输入框与表单

**`text-input`** 通讯/电子邮件栏
- Background `{colors.stone}`, text `{colors.on-stone}`, `{typography.body-sm}`, radius `{rounded.md}` (12px), padding roughly 8px vertical / 20px left with a trailing submit affordance on the right. The dark taupe fill makes the field feel like part of the footer rather than a bright form box.

**`text-input-focused`** ——焦点/错误字段
- 将田地抬到浅水面上(`{colors.surface}`与 `{colors.ink}` 文本和 a `{colors.error}` 用于验证- 错误状态的边框。 半径保留 `{rounded.md}`.

### 卡片与容器

**`feature-card`** 内容/福利卡
- White surface (`{colors.surface}`), `{colors.hairline}` border, `{colors.ink}` text, `{typography.body}`, radius `{rounded.lg}`, padding `{spacing.lg}`. The default soft-cornered content container on cream.

**`feature-card-elevated`** ——浮点内容卡
- Cream surface (`{colors.canvas}`) with a soft Level-1/2 shadow, `{rounded.lg}`, padding `{spacing.lg}`. Used where a card floats over imagery or the black band (news clippings, spec card).

**`product-card`** 产品展示盒媒体卡
- 凉爽的灰色表面( O)`{colors.surface-grey}`),大半径 `{rounded.xl}` (40px),在银台上持有一个机器产品渲染,在环后往往带有微妙的光圈光芒.

**`person-card`** 专家/领导证
- Cream background, portrait photo with radius `{rounded.lg}`, a white circular `button-icon-circular` "+" in the corner, name in `{typography.body}`/`{typography.title}` and role in `{colors.ash}` `{typography.caption}`. Appears in horizontal carousels.

**`news-card`** - 暗带新闻剪辑
- 奶油卡( 微量)`{colors.canvas}`浮在( 浮点) `{colors.ink-band}`, `{colors.ink}` 文本, 单词 `{typography.body}`, `{rounded.lg}`, 编译 `{spacing.lg}`。带出一个出版物引文加一个 circular 箭头链接。

### 标志性组件

**`stat-badge`** — Circular 读取数据
- 完美的圆圈( E)`{rounded.full}`奶油上加大块 `{typography.title}`/`{typography.heading-3}` 数字在 `{colors.stone}` 和下面的小标题(例如) "99% / 95% / 90%" 产品页上的准确数字 " 。

**`pill-tab`** ——产品选择器标签
- Fully-rounded (`{rounded.full}`) tab in a horizontal selector row; selected state gets a `{colors.silver}` (2px) border, label in `{typography.ui}`, `{colors.stone}` text on cream. Used for the "Everyday health sensing" category switcher.

**`eyebrow-label`** - 科室超线
- Uppercase `{typography.eyebrow}` label in `{colors.ink}` on cream, no background, marking section context ("ACTIVITY & MOVEMENT", "FROM THE PULSE BLOG", "FEATURED ARTICLE" as a small pill on imagery).

**`footer`** ——站点页脚
- Near-black surface (`{colors.ink-band-soft}`), `{colors.on-dark}` text and `{colors.mute}` secondary text, `{typography.body-sm}`. Contains the OURA wordmark, a newsletter `text-input`, payment-method icons, a 4-column link grid, and a language pill.

### 组合示例

> 自动生成的工具包-模拟演示表面(`scripts/derive-examples-block.mjs`。每个 `ex-*` 条目参考: 下游消费者的品牌原始产品(`/preview-design`, `/generate-kit`) 重新皮肤相同 10 表面一致。

**`ex-pricing-tier`**：默认套餐卡，沿用功能卡结构和品牌 canvas-soft 底色。
- 属性 : `backgroundColor`, `textColor`, `borderColor`, `rounded`, `padding`

**`ex-pricing-tier-featured`**：推荐套餐卡。浅色模式中用深底浅字，深色模式中用浅底深字。
- 属性 : `backgroundColor`, `textColor`, `rounded`, `padding`

**`ex-product-selector`** ——彩色/大小采摘者染色体——时尚/DTC变种选择器.
- 属性 : `backgroundColor`, `rounded`, `padding`

**`ex-cart-drawer`** ——购物车抽屉 DTC/时尚品牌 实际车型为界面框架.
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

> **中文导读**　应用到健康生活时，保持“暖纸衬线健康杂志”的视觉层次。用于高频交易前，先复核信息密度与主操作的可见性。



**中文初译与保留英文 · 待复核**

### 建议做法
- 准备金 `{colors.primary}` 严格用于主转换的CTA——每个视图一个蓝色瞬间,最大.
- 默认每个表面为 `{colors.canvas}` (温纸),不是白的。白色(`{colors.surface}`)是用于高卡和输入,而不是背景.
- 使用 `{colors.stone}` 用于词签,辅药,轮廓,表状填充,以及链接——它是工作马队中性.
- Pair `{typography.display}` (thin serif) at large sizes with `{typography.body}` (grotesque) for reading; let scale create hierarchy.
- 保持胶囊形全圆形(`{rounded.full}`)和软圆形的牌(`{rounded.lg}`; 使用情况 `{rounded.xl}` 仅用于大型产品图像。
- Let the earth-tone ramps (gold, clay, olive) live in bands, illustration, and data-viz — as color-blocked sections that pace the scroll.
- 给部分宽大的垂直呼吸室;将空奶油作为结构处理.

### 应避免的做法
- Don't use `{colors.primary}` for links, accents, icons, or decorative fills — it must stay unique to the primary CTA.
- Don't put the mustard/olive accent colors on buttons — they are surfaces and illustration, never actions.
- Don't set body copy in `{typography.display}`; the thin serif is display-only and gets illegible at small sizes.
- Don't default backgrounds to white — it breaks the warm-paper identity.
- Don't add heavy or hard-edged shadows; elevation here is soft, warm, and low-opacity.
- Don't crowd sections — compressing the vertical rhythm collapses the calm, editorial pacing that defines the brand.

## 设计词元原值

```yaml
---
version: alpha
name: Oura Analysis
description: An analysis of Oura's design language — a warm-paper wellness system that pairs a high-contrast Editorial serif with a quiet grotesque sans, wraps every surface in a cream-and-earth palette drawn from mustard, clay and olive, and drives conversion with a single decisive action blue against otherwise calm, photography-led layouts.

colors:
  primary: "#2a72de"
  on-primary: "#ffffff"
  stone: "#4a4741"
  on-stone: "#ffffff"
  clay: "#6b443d"
  espresso: "#39221e"
  gold: "#af751b"
  ochre: "#bc924c"
  gold-soft: "#ddaa61"
  gold-pale: "#ddbe78"
  gold-deep: "#684d07"
  forest: "#224228"
  olive: "#5c6f5d"
  sage: "#849671"
  sage-mute: "#7b886d"
  sage-pale: "#ced4b8"
  canvas: "#f7f1e8"
  surface: "#ffffff"
  surface-grey: "#ececec"
  silver: "#cccac7"
  ink-band: "#000000"
  ink-band-soft: "#19191c"
  ink: "#1c1b1a"
  ash: "#838280"
  mute: "#a8a5a0"
  on-dark: "#ffffff"
  hairline: "#e1dcd3"
  error: "#e33a22"

typography:
  display:
    fontFamily: Editorial New
    fontSize: 110px
    fontWeight: 300
    lineHeight: 1.05
    letterSpacing: 0
  display-2:
    fontFamily: Editorial New
    fontSize: 80px
    fontWeight: 300
    lineHeight: 1.1
    letterSpacing: 0
  heading-1:
    fontFamily: Editorial New
    fontSize: 68px
    fontWeight: 300
    lineHeight: 1.1
    letterSpacing: 0
  heading-2:
    fontFamily: Editorial New
    fontSize: 40px
    fontWeight: 300
    lineHeight: 1.15
    letterSpacing: 0
  heading-3:
    fontFamily: AkkuratLL
    fontSize: 40px
    fontWeight: 400
    lineHeight: 1.25
    letterSpacing: 0
  title:
    fontFamily: AkkuratLL
    fontSize: 32px
    fontWeight: 400
    lineHeight: 1.25
    letterSpacing: 0
  lead:
    fontFamily: Editorial New
    fontSize: 24px
    fontWeight: 100
    lineHeight: 1.25
    letterSpacing: 0
  body-lg:
    fontFamily: AkkuratLL
    fontSize: 20px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body:
    fontFamily: AkkuratLL
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-sm:
    fontFamily: AkkuratLL
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  button:
    fontFamily: AkkuratLL
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1
    letterSpacing: 0
  ui:
    fontFamily: AkkuratLL
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  caption:
    fontFamily: AkkuratLL
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  eyebrow:
    fontFamily: AkkuratLL
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: 1px

rounded:
  none: 0px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 24px
  xl: 40px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px

components:
  # ─── Brand-native components (extracted) ───
  nav-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.stone}"
    typography: "{typography.ui}"
    rounded: "{rounded.none}"

  announcement-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.eyebrow}"
    rounded: "{rounded.none}"

  hero:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display}"
    rounded: "{rounded.none}"

  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"

  button-secondary:
    backgroundColor: "{colors.stone}"
    textColor: "{colors.on-stone}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"

  button-on-dark:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.stone}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"

  button-outline:
    backgroundColor: "{colors.ink-band}"
    textColor: "{colors.on-dark}"
    borderColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"

  button-outline-stone:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.stone}"
    borderColor: "{colors.stone}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"

  button-icon-circular:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.stone}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.full}"

  text-input:
    backgroundColor: "{colors.stone}"
    textColor: "{colors.on-stone}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"

  text-input-focused:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    borderColor: "{colors.error}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"

  feature-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"

  feature-card-elevated:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"

  product-card:
    backgroundColor: "{colors.surface-grey}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.xl}"

  person-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.lg}"

  stat-badge:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.stone}"
    typography: "{typography.title}"
    rounded: "{rounded.full}"

  pill-tab:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.stone}"
    borderColor: "{colors.silver}"
    typography: "{typography.ui}"
    rounded: "{rounded.full}"

  eyebrow-label:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.eyebrow}"
    rounded: "{rounded.none}"

  news-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"

  footer:
    backgroundColor: "{colors.ink-band-soft}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"

  # ─── Examples (illustrative, kit-mirror) ───
  # (derived in Step 7.5 by scripts/derive-examples-block.mjs)

  ex-pricing-tier:
    description: "Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface."
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  ex-pricing-tier-featured:
    description: "Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode)."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  ex-product-selector:
    description: "Color/size picker chrome — fashion / DTC variant selector."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.md}"
  ex-cart-drawer:
    description: "Shopping cart drawer — DTC / fashion brand actual cart chrome."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
    item-divider: "{colors.hairline}"
  ex-app-shell-row:
    description: "Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator."
    backgroundColor: "{colors.canvas}"
    activeIndicator: "{colors.primary}"
    rounded: "{rounded.sm}"
    padding: "{spacing.sm} {spacing.md}"
  ex-data-table-cell:
    description: "Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm."
    headerBackground: "{colors.surface}"
    headerTypography: "{typography.eyebrow}"
    bodyTypography: "{typography.body-sm}"
    cellPadding: "{spacing.sm} {spacing.md}"
    rowBorder: "{colors.hairline}"
  ex-auth-form-card:
    description: "Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as feature-card with elevated shadow."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  ex-empty-state-card:
    description: "Empty-state illustration frame."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
    captionTypography: "{typography.body}"
  ex-toast:
    description: "Toast notification surface — feature-card shape + medium shadow."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.sm} {spacing.md}"
    typography: "{typography.body-sm}"

---
```
