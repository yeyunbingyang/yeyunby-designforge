# Bugatti · 设计规范

**中文导读与初译**　按主题对应英文主稿。技术字面量、表格和难以确认的段落保留英文。译文待人工校订。

## 概览

> **中文导读**　从暗场里显露车身曲线。疏排字母和大块空白营造展厅感，装饰线保持纤细。



**中文初译与保留英文 · 待复核**

Bugatti's marketing surface is the most austere interface in luxury automotive: a near-pure black canvas (`{colors.canvas}` — #000000) holding white uppercase **letterspaced** display type and full-bleed automotive photography. The system has no accent color, no surface card decoration, no shadows, no gradients, no chrome — only **photography, typography, and the brand wordmark**. Every other luxury auto site in this category (BMW M, Aston Martin, Lamborghini) uses some form of accent color or signature element; Bugatti uses nothing. The empty space, the photograph, and the precisely-tracked Bugatti Display headline ARE the brand.

The system runs **three custom Bugatti typefaces**: **Bugatti Display** (display headlines, the "BUGATTI" wordmark, all caps with wide tracking), **Bugatti Text Regular** (body paragraphs, a serif text face), and **Bugatti Monospace** (button labels, navigation, captions, dates — anywhere precision and machined feel matters). The split is deliberate and unbreakable: never use Bugatti Text in a button, never use Bugatti Monospace in a paragraph.

Display sizes use weight 400 (regular) — never bold. Visual emphasis comes from **size and tracking**, not weight. Letter-spacing on the wordmark is 6px; on display headlines 2-4px; on uppercase labels 2-2.5px. Tight tracking is a brand violation. The wide spacing creates the "engineered precision" feel that no other luxury maker matches.

**关键特征 :**
- Pure black canvas (`{colors.canvas}` — #000000) with white type. The system does not have a light mode.
- Three custom Bugatti typefaces: **Display** (uppercase headlines + wordmark), **Text Regular** (body serif), **Monospace** (buttons, captions, nav).
- All display headlines are UPPERCASE with wide letter-spacing (2-4px). Body copy stays sentence-case at standard tracking.
- No accent color. The only non-monochrome color anywhere on the site is `{colors.link}` (#c3d9f3) — a desaturated ice-blue used on inline anchor links, and even that appears rarely.
- Buttons are pill-shaped (`{rounded.pill}`) with **transparent background** and a 1px white outline. Bugatti is the only luxury-auto brand whose primary CTA is fully transparent.
- Photography is the only depth element. No drop shadows. No gradients. No card surfaces. Surface cards are `{colors.surface-card}` (#141414) at most — a barely-different-from-black tone.
- 节奏很慷慨... `{spacing.section}` (120px)在主要乐队之间,比大多数营销网站更长,因为 Bugatti页面大多是文本密度最小的摄影.

## 配色

> **中文导读**　先看主色 `#ffffff`，再对照以下色值在背景、文字和操作中的分工。`primary`（#ffffff）、`ink`（#ffffff）、`body`（#cccccc）、`body-strong`（#e6e6e6）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#ffffff` | `主要操作` |
| `ink` | `#ffffff` | `文字与图形` |
| `body` | `#cccccc` | `正文` |
| `body-strong` | `#e6e6e6` | `正文` |
| `muted` | `#999999` | `次要信息` |
| `muted-soft` | `#666666` | `次要信息` |
| `hairline` | `#262626` | `细边线` |
| `hairline-strong` | `#3a3a3a` | `细边线` |
| `canvas` | `#000000` | `画布` |
| `surface-soft` | `#0d0d0d` | `界面表面` |
| `surface-card` | `#141414` | `界面表面` |
| `surface-elevated` | `#1f1f1f` | `界面表面` |
| `on-primary` | `#000000` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-photo` | `#ffffff` | `对应背景上的前景色` |
| `link` | `#c3d9f3` | `链接` |
| `warning` | `#d4a017` | `警告` |
| `success` | `#5fa657` | `成功` |

**中文初译与保留英文 · 待复核**

### 品牌色与强调色
- **Primary** (`{colors.primary}` — #ffffff): The single brand color. White type and white CTA outlines on the black canvas.
- **链接** (`{colors.link}` — #c3d9f3:系统中唯一的非单色色——一种在内置锚链上使用的脱饱和冰蓝色,很少在焦态上使用. Bugatti'品牌纪律如此严谨,以至于这个单一的符文本质上是黑白之外的全部色谱词汇.

### 界面表面
- **页面底色** (`{colors.canvas}` — #000000: 默认的页面层横跨每个表面。纯黑色。
- **表面软** (`{colors.surface-soft}` — #0d0d0d:一个几乎不区分的与黑色的基调,用于光谱表行和密集的数据部分.
- **表面卡片** (`{colors.surface-card}` — #141414:卡(职业呼唤,新闻室文章容器,偶尔内容卡),甚至卡片表面都保持近黑——没有对比跳.
- **地面升华** (`{colors.surface-elevated}` — #1f1f1f:离黑色更远一步,用于稀密页面上的嵌入卡片.
- **Hairline** (`{colors.hairline}` — #262626): The 1px divider tone. Visible but quiet. Used on table rows, between body sections, around card outlines.
- **发条坚固** (`{colors.hairline-strong}` — #3a3a3a:输入字段下方使用的更重的分线(输入字段没有边框——只有下划线细边线).

### 文字颜色
- **墨水/ 暗色时** (`{colors.on-dark}` — #ffffff: 暗页面底色上所有头条和主文本.
- **Body** (`{colors.body}` — #cccccc): Default running-text color (slightly cooler than pure white). Used in body paragraphs.
- **Body Strong** (`{colors.body-strong}` — #e6e6e6): Emphasized body / lead paragraph.
- **静音** (`{colors.muted}` — #999999:页脚链接,日期,标题,二级元数据. Dembrandt的频率分析证实这是调色板-2 (数) 6,中度自信).
- **静音软体** (`{colors.muted-soft}` — #666666: 二级哑音,用于非常二级文本(法律上不可声明,版权线).

### 语义色
- **警告** (`{colors.warning}` — #d4a017: 技术预警点名(规格、召回通知),几乎从未出现在市场表面。
- **成功** (`{colors.success}` — #5fa657: 订单确认状态(在营销页面上只见).

## 字体排版

> **中文导读**　标题样张使用 `Bugatti Display, sans-serif`，字号 `64px`，字重 `400`，行高 `1.1`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `Bugatti Display, sans-serif` | `64px` | `400` | `1.1` | `4px` |
| `display-lg` | `Bugatti Display, sans-serif` | `48px` | `400` | `1.15` | `3px` |
| `display-md` | `Bugatti Display, sans-serif` | `32px` | `400` | `1.2` | `2px` |
| `display-sm` | `Bugatti Display, sans-serif` | `24px` | `400` | `1.3` | `1.5px` |
| `wordmark` | `Bugatti Display, serif` | `14px` | `400` | `1` | `6px` |
| `title-md` | `Bugatti Display, sans-serif` | `20px` | `400` | `1.3` | `1px` |
| `title-sm` | `Bugatti Display, sans-serif` | `16px` | `400` | `1.3` | `1.5px` |
| `caption-uppercase` | `Bugatti Monospace, ui-monospace, monospace` | `11px` | `400` | `1.4` | `2px` |
| `body-md` | `Bugatti Text Regular, serif` | `16px` | `400` | `1.5` | `0` |
| `body-sm` | `Bugatti Text Regular, serif` | `14px` | `400` | `1.5` | `0` |
| `button` | `Bugatti Monospace, ui-monospace, monospace` | `14px` | `400` | `1` | `2.5px` |
| `nav-link` | `Bugatti Monospace, ui-monospace, monospace` | `12px` | `400` | `1.4` | `2px` |

**中文初译与保留英文 · 待复核**

### 字体族
The system runs **three custom Bugatti typefaces** as a rigid trinity:
1. **Bugatti Display** — All display headlines (h1, h2, h3), the "BUGATTI" wordmark, model name plates. Uppercase, wide-tracked. The default for any visual emphasis.
2. **Bugatti Text Regular** — A serif 文本面额完全用于运行的正文副本、引文段落、模型描述。 letter-spacing.
3. **Bugatti Monospace** 按钮标签、导航、标题、日期、单空格精度上下文。总是大写与 2-2.5px 追踪。

拆分是功能性的,而且 absolute. Bugatti Display 按钮中断开“机器精度”的声音; Bugatti Monospace 在一个段落中打破“工程优雅”的声音; Bugatti 按钮中的文字是不可想象的。

倒背堆栈走 `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif` 资源 Bugatti Display, `Garamond, "Times New Roman", serif` 资源 Bugatti Text Regular,以及 `ui-monospace, "SF Mono", "Cascadia Mono", monospace` 资源 Bugatti Monospace.

### 字号层级

| Token | Size | Weight | Line Height | Letter Spacing | Use |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 64px | 400 | 1.1 | 4px | Hero h1 ("THE BUGATTI F.K.P. HOMMAGE", "TOURBILLON") — Bugatti Display, uppercase, wide-tracked |
| `{typography.display-lg}` | 48px | 400 | 1.15 | 3px | Section heads — Bugatti Display, uppercase |
| `{typography.display-md}` | 32px | 400 | 1.2 | 2px | Sub-section heads, model names — Bugatti Display |
| `{typography.display-sm}` | 24px | 400 | 1.3 | 1.5px | Card titles — Bugatti Display |
| `{typography.wordmark}` | 14px | 400 | 1.0 | 6px | The "BUGATTI" brand wordmark in the top nav — Bugatti Display, the widest tracking in the system |
| `{typography.title-md}` | 20px | 400 | 1.3 | 1px | Career listing titles, intro paragraphs — Bugatti Display |
| `{typography.title-sm}` | 16px | 400 | 1.3 | 1.5px | Mid-tier headlines, callout cards |
| `{typography.caption-uppercase}` | 11px | 400 | 1.4 | 2px | Photo captions, metadata, "EXPLORE OUR OPPORTUNITIES" — Bugatti Monospace, uppercase |
| `{typography.body-md}` | 16px | 400 | 1.5 | 0 | Default body — Bugatti Text Regular (a serif face), sentence case, no tracking |
| `{typography.body-sm}` | 14px | 400 | 1.5 | 0 | Footer body, fine-print legal — Bugatti Text Regular |
| `{typography.button}` | 14px | 400 | 1.0 | 2.5px | All button labels — Bugatti Monospace, uppercase, 2.5px tracking |
| `{typography.nav-link}` | 12px | 400 | 1.4 | 2px | Top-nav menu items ("MENU", "STORE") — Bugatti Monospace |

### 原则
系统从未使用粗字重量。 Bugatti 类型面设定为字重 400 (定期)视觉重点来自:
1. **大小** — 64px 首屏对 16px 身体是一个 4× 等级
2. **Letter-spacing** — 6px 单词标记对 0px 体型
3. **Case** — Uppercase display vs sentence-case body
4. **家庭对比** 显示文本正则对齐 Monospace

开始字重 700 任何地方都会打破"最现代的工程"的感觉和制造 Bugatti 读起来就像通用奢侈品模板。

The serif Bugatti Text Regular sets the brand apart from the all-sans luxury crowd (BMW, Aston Martin, Lamborghini all use sans-serif body type). Bugatti's serif body voice signals literary, considered, slow-reading prose — which is the brand's editorial philosophy.

### 替代字体
If Bugatti Display, Bugatti Text Regular, and Bugatti Monospace are unavailable, the closest open-source substitutes are:
- **Bugatti Display** → **Saira Condensed** (variable, weight 400) at +0.05em letter-spacing
- **Bugatti Text Regular** → **Cormorant Garamond** (regular) or **EB Garamond**
- **Bugatti Monospace** → **JetBrains Mono** 或 **IBM 普莱克斯·莫诺** (正常字重)

替代保留了三家分家,这比准确的型面匹配更重要.

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（4px）、`xs`（8px）、`sm`（12px）、`md`（16px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `4px` |
| `xs` | `8px` |
| `sm` | `12px` |
| `md` | `16px` |
| `lg` | `24px` |
| `xl` | `40px` |
| `xxl` | `64px` |
| `section` | `120px` |

**中文初译与保留英文 · 待复核**

### 间距系统
- **基部单位:** 4px.
- **脚本 :** `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 24px · `{spacing.xl}` 40px · `{spacing.xxl}` 64px · `{spacing.section}` 120px.
- **Section padding:** `{spacing.section}` (120px) — longer than most marketing sites because Bugatti's bands are mostly photography with minimal text. The empty space frames the cars.
- **Card internal padding:** `{spacing.lg}` (24px) for newsroom and content cards; `{spacing.md}` (16px) for the career callout card; `{spacing.xxl}` (64px) inside hero photo bands.
- **Gutters:** `{spacing.xl}` (40px) between cards in 2-up grids — wider than typical because Bugatti's grids are sparse.

### 网格与容器
- **最大内容 width:** ~1280px centered. Hero photo bands bleed full-width with no max.
- **Editorial body:** Single 12-column grid; photo bands are full-bleed.
- **Newsroom layout:** 2-up article grid at desktop, 1-up at tablet+mobile.
- **职业名单:** 单列为 80px 排行间距。

### 留白规则
Bugatti uses whitespace more aggressively than any luxury-auto competitor. The homepage hero is mostly photography + huge whitespace + a single sentence + a single button. The empty black space below the photograph is intentional — it lets the car breathe. Compressing the whitespace to "fit more content" breaks the brand's fundamental contract: that less is more.

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。



**中文初译与保留英文 · 待复核**

| Level | Treatment | Use |
|---|---|---|
| Flat | No shadow, no border | Body, top nav, footer, photo bands |
| Soft hairline | 1px `{colors.hairline}` border | Section dividers, table rows |
| Card surface | `{colors.surface-card}` background — no shadow | Career callout, newsroom article container |
| Photographic depth | Full-bleed photography with edge-to-edge crop | Hero bands, model showcases — depth via subject + lens, not chrome |

系统使用无阴影,无玻璃形态,无梯度. 深度完全来自摄影(照明,镜头,主题框架),以及黑色页面底色和最小线的对比. `{colors.surface-card}`.

### 装饰性深度
- None. Bugatti is the only luxury-auto brand without a single decorative element. There is no stripe, no badge, no heritage emblem on the marketing site outside the wordmark itself.

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`pill`（9999px）、`full`（9999px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `pill` | `9999px` |
| `full` | `9999px` |

**中文初译与保留英文 · 待复核**

### 圆角层级

| Token | Value | Use |
|---|---|---|
| `{rounded.none}` | 0px | All cards, photo containers, inputs, spec cells — the dominant radius |
| `{rounded.pill}` | 9999px | All buttons (the only rounded element in the system) |
| `{rounded.full}` | 9999px / 50% | Circular icon buttons, avatar surfaces |

半径等级是二进制:除按键外,其他所有东西都是长方形的,都是胶囊形。没有 4px,没有 8px,没有 12px 两者之间,它们会感觉"设计"而不是"工程".

### 图片形状
Hero photography fills full-width with no rounding. Photo cards inside grids retain `{rounded.none}` (0px) corners, edge-to-edge images. Model detail shots use 16:9 or wider cinema-aspect ratios. Newsroom thumbnails use 16:9 with 0px corners. There are no avatars or rounded photo crops anywhere on the marketing site.

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“定制车身与缝线”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 14px 32px · 高度 44px` |
| `button-icon` | `背景色 transparent · 文字色 {colors.on-dark} · 圆角 {rounded.full} · size 40px` |
| `text-link` | `背景色 transparent · 文字色 {colors.link} · 排版 {typography.button}` |
| `top-nav` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.nav-link} · 高度 56px` |
| `wordmark-display` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.wordmark}` |
| `hero-photo-band` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.display-xl} · 内边距 96px` |
| `caption-overlay` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.caption-uppercase}` |
| `career-callout-card` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.body-sm} · 圆角 {rounded.none} · 内边距 16px · 宽度 320px` |
| `model-photo-card` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.display-md} · 圆角 {rounded.none}` |
| `newsroom-article-card` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.title-md} · 圆角 {rounded.none} · 内边距 24px` |
| `career-listing-row` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.title-md} · 内边距 24px 0` |
| `text-input` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.none} · 内边距 12px 0 · 高度 44px` |
| `spec-cell` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.title-md} · 内边距 24px 0` |
| `date-pill` | `背景色 transparent · 文字色 {colors.muted} · 排版 {typography.caption-uppercase}` |
| `category-tag` | `背景色 transparent · 文字色 {colors.muted} · 排版 {typography.caption-uppercase}` |
| `cta-band-photo` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.display-md} · 内边距 80px` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.muted} · 排版 {typography.body-sm} · 内边距 64px` |

**中文初译与保留英文 · 待复核**

### 顶端导航

**`top-nav`** — A 56px- 全部都说 transparent 导航栏覆盖在每个页面顶端的首屏照片上。没有填充,没有边框。卡莉丝“MENU”位于左侧,中间是 **wordmark-display** ("BUGATTI" , 以 14px Bugatti Display 配合 6px ),然后用一个小袋图标右侧“STORE”。 `{typography.nav-link}` (Bugatti Monospace, 12px, 2px 跟踪,大写。

**`wordmark-display`** — The "BUGATTI" wordmark itself. Bugatti Display at 14px, weight 400, 6px letter-spacing. The widest tracking in the system. Centered in the nav bar at every breakpoint.

### 按钮

**`button-primary`** — The signature primary CTA. Background **transparent**, text `{colors.on-dark}` (white), 1px white outline, rounded `{rounded.pill}` (9999px), padding 14px × 32px, height 44px. Type `{typography.button}` — Bugatti Monospace, uppercase, 14px, 2.5px tracking. The transparent fill is unique to Bugatti — every other luxury-auto brand uses a filled or outlined-with-text-shift button. Bugatti's transparent pill IS the button.

**`button-icon`** — Circular icon buttons (carousel arrows, share, language switcher). 40 × 40px, transparent background, white outline 1px, rounded `{rounded.full}`. Same outline-only treatment as the primary button.

**`text-link`** ——内置体链接于 `{colors.link}` (#c3d9f3,系统唯一的非色素颜色。默认下划线。类型继承 `{typography.body-md}` (Bugatti Text Regular, serif).

### 卡片与容器

**`hero-photo-band`** — Full-width black band with full-bleed automotive photography. The h1 in `{typography.display-xl}` sits center-aligned over the photo near the top, often paired with a small Bugatti Monospace caption (`{typography.caption-uppercase}`) below the headline and a single `{component.button-primary}` further down. Vertical padding 96px-200px depending on photo height.

**`career-callout-card`** — A small right-aligned card that floats over the hero photo on the homepage with a recruiting prompt ("Are you ready for a new adventure?"). Background `{colors.surface-card}`, rounded `{rounded.none}` (0px), padding `{spacing.md}` (16px), width 320px. Carries a small thumbnail at top, body line, and a `{typography.caption-uppercase}` link ("EXPLORE OUR OPPORTUNITIES").

**`model-photo-card`** — Used in model showcases (Tourbillon page, model lineup grid). Background `{colors.canvas}` (no card surface — just photo on black), rounded `{rounded.none}`. Top: 16:9 or 21:9 hero shot of the model. Below: model name in `{typography.display-md}` (32px Bugatti Display, 2px tracking), short specs line in `{typography.caption-uppercase}` (11px Bugatti Monospace), a `{component.text-link}` ("DISCOVER").

**`newsroom-article-card`** — Used on the newsroom page (newsroom.bugatti.com). Background `{colors.canvas}` with hairline border, rounded `{rounded.none}`, padding `{spacing.lg}` (24px). Carries a 16:9 thumbnail, a `{component.date-pill}` ("12. NOVEMBER 2025"), a `{typography.title-md}` headline, and a body excerpt in `{typography.body-md}` (Bugatti Text Regular serif).

**`career-listing-row`** — Each row of the careers page job listing. Transparent background, padding 24px vertical, hairline divider between rows. Job title in `{typography.title-md}` (Bugatti Display 20px) at left; location + department in `{typography.caption-uppercase}` at right; chevron arrow (→) at far right.

**`spec-cell`** ——车辆技术谱显示在模型细节页(Tourbilon engine specs)上. Transparent 带有带细边线的单元格间分隔符的背景(不是卡片内的单元格间)。 `{typography.title-md}` 顶部和标签 `{typography.caption-uppercase}` 铺垫 24px 垂直键。

### 输入框与表单

**`text-input`** — Standard text input on dark canvas. Background **transparent**, text `{colors.on-dark}`, 1px hairline-strong bottom border only (no top, left, right border), padding 12px × 0px, height 44px. Type `{typography.body-md}` (Bugatti Text Regular). Placeholder in `{colors.muted}`. Focus thickens the bottom border to white.

### 标记说明( C)

**`caption-overlay`** — Photo-overlay caption (e.g., "HONORING THE OEYRON AND ITS VISIONARY CREATOR"). Centered or left-aligned over photography in `{typography.caption-uppercase}` (Bugatti Monospace, 11px, 2px tracking, white).

**`category-tag`** + **`date-pill`** - 两者均构成 transparent 内嵌标签 `{typography.caption-uppercase}`颜色 `{colors.muted}`中,没有背景填充,也没有边框。“tag”是类型本身。

### 中导/页脚

**`cta-band-photo`** — A pre-footer "Discover Bugatti" band with full-bleed photography of a Bugatti car at speed and a centered headline in `{typography.display-md}` + a `{component.button-primary}` below. Vertical padding 80px. Inherits the editorial gravity of the hero through full-bleed photography.

**`footer`** — Black footer that closes every page. Background `{colors.canvas}`, text `{colors.muted}`. 4-column link list at desktop covering Bugatti / Models / Heritage / Connect. Vertical padding 64px. Bottom row carries the copyright line in `{typography.body-sm}` (Bugatti Text Regular). The wordmark sits center-aligned at the very bottom. The footer never inverts.

## 设计建议与禁忌

> **中文导读**　应用到奢侈品展陈时，保持“纯黑疏字奢华展厅”的视觉层次。用于多品比价前，先复核信息密度与主操作的可见性。



**中文初译与保留英文 · 待复核**

### 建议做法
- Anchor every page with full-bleed automotive photography. The cars are the brand voltage; chrome backs off entirely.
- 保留 UPPERCASE 中显示的所有标题 Bugatti Display 配合 2-4px letter-spacing。字签会得到 6px.
- Use Bugatti Display for headlines, Bugatti Text Regular (serif!) for body, Bugatti Monospace for buttons + captions + nav. The trinity is unbreakable.
- 保留 `{component.button-primary}` transparent 含a 1px 白色轮廓。 transparent 药是品牌按钮。
- 使用重 400 到处都是,粗体打破了品牌声音——系统没有大胆的字重角色.
- 使用 `{spacing.section}` (120px)主要编辑乐队之间,白空间是品牌的一部分.
- 准备金 `{colors.link}` (#c3d9f3),仅用于内置锚链路,是系统唯一的非单色颜色.

### 应避免的做法
- 外面别带强调色颜色 `{colors.link}`. Bugatti品牌学科是全单色+摄影。 brand-blue 或 brand-red 解除合同。
- Don't bold any type. The system has no bold weight — every typeface stays at 400.
- Don't fill primary buttons. Transparent + outline only. A solid white button reads as off-brand.
- 区间间不要压缩白空间 120px 节奏是编辑节奏的一部分.
- Don't use rounded corners outside buttons. Cards, photos, inputs all stay at 0px. Rounded cards read as consumer-tech, not luxury-engineered.
- Don't tighten letter-spacing on display headlines. 2-4px tracking on Bugatti Display is non-negotiable.
- Don't use Bugatti Display in a button (use Bugatti Monospace) or Bugatti Monospace in a paragraph (use Bugatti Text Regular). The trinity split is the brand voice.

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。



**中文初译与保留英文 · 待复核**

### 断点

| Name | Width | Key Changes |
|---|---|---|
| Mobile | < 768px | Hamburger nav; hero h1 64→32px; career callout card hides; photo bands stay full-bleed; footer 4 cols → 1 |
| Tablet | 768–1024px | Top nav stays minimal (MENU + wordmark + STORE); 2-up newsroom grid; career rows full-width |
| Desktop | 1024–1440px | Full minimal top-nav; 2-up newsroom grid; spec tables 4-up |
| Wide | > 1440px | Same as desktop with more breathing room; max content 1280px |

### 触控区域
- `{component.button-primary}` 最少实现 44 × 44px (比对WCAG AA).
- `{component.button-icon}` 完全就是这个意思 40 × 40px.
- `{component.text-input}` 高度为 44px.
- 职业上市行 24px 垂直粘贴; 有效的水龙头区域会合 44px+ 与周围间隔。

### 窄屏布局调整
- Top nav stays minimal at all breakpoints (MENU label + wordmark + STORE label). On mobile the labels hide behind a hamburger but the wordmark stays centered.
- Hero photography stays full-bleed at every breakpoint. Photo crops adjust — wider crops at desktop, vertical crops on mobile.
- The career callout card on the homepage hides at < 768px (it's a desktop-only floating element).
- 2- 新闻室的网格崩溃到 1- 上边 < 768px.
- 光谱单元格从 4- 最多为 2- 最多为 1-up;无论列数多少,数值都保持相同的显示大小。

### 图片适配
- 首屏摄影作物反应敏捷——桌面上更宽的作物,移动上垂直的作物. Bugatti 汽车总是以运动或角显示(从未显示过平面图)。
- 保留新闻室缩略图 16:9 比率和 0px 转角

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。



**中文初译与保留英文 · 待复核**

1. 一次关注一个组件。请参考其 YAML 密钥( Q)`{component.hero-photo-band}`, `{component.career-callout-card}`).
2. New components default to `{rounded.none}` (0px). Only `{component.button-primary}` and `{component.button-icon}` use pill / full radius.
3. 备选案文作为单独的条目在 `components:`.
4. 使用 `{token.refs}` 到处都是,从不内含六分法。
5. 文档永远不要徘徊。 默认和主动状态/ 已显示状态 。
6. Display headlines stay UPPERCASE Bugatti Display 400 with 2-4px tracking. Body stays sentence-case Bugatti Text Regular (serif). Button labels stay Bugatti Monospace 2.5px tracking. The trinity does not blur.
7. When in doubt about emphasis: bigger photography before bigger type.

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。



**中文初译与保留英文 · 待复核**

- The dembrandt frequency analyzer captured only 3 colors at root level (`#000000`, `#999999`, `#c3d9f3`). The white text (#ffffff) and dark surface tones (`#0d0d0d`, `#141414`, `#1f1f1f`) were inferred from screenshot — Bugatti's pages are so monochrome that the frequency-based analyzer didn't surface body text or surface tones as distinct palette entries.
- The three Bugatti typefaces (Display, Text Regular, Monospace) are licensed to Bugatti and not available as web fonts publicly. Substitutes are documented in the typography section.
- 动画和过渡时间(图片木马过渡,悬浮-阅读菜单,配置动画)不在范围.
- 格式验证状态超出下划线 `{component.text-input}` 不被提取——错误/成功状态是从一般标准推断出来的,而不是从分析过的表面推断出来的。
- 配置器表面(车辆建置页,带有自定义的油漆/内部拾取器)没有在分析的URL集中;其监视网格、定制控制以及价格汇总卡没有在此记录。
- 德语新闻室(新闻室.bugatticom/de)与英语共享系统. Bugatti.com表面——没有观察到设计-系统级别差异,只有语言本地化.
- 实际的Tourbillon页面作为被捕获截图中一个稀少的最小页面提供,暗示要么懒惰内容,要么是交互式的配置器风格UI,在静态截图中并不完全渲染;引擎-光谱布局由一般奢侈自发图案记录下来,被捕获的光谱细胞符记述.

## 设计词元原值

```yaml
---
version: alpha
name: Bugatti-design-analysis
description: An austere luxury-automotive interface that uses near-pure black canvas, white uppercase letterspaced display, and full-bleed automotive photography as the only voltage. The system runs three custom Bugatti typefaces — Bugatti Display, Bugatti Text Regular, and Bugatti Monospace — and combines them at modest weights with wide tracking to feel European-engineered, hyper-minimal, and quietly expensive. There is no accent color, no decorative element, no chrome — only photography, typography, and the brand wordmark.

colors:
  primary: "#ffffff"
  ink: "#ffffff"
  body: "#cccccc"
  body-strong: "#e6e6e6"
  muted: "#999999"
  muted-soft: "#666666"
  hairline: "#262626"
  hairline-strong: "#3a3a3a"
  canvas: "#000000"
  surface-soft: "#0d0d0d"
  surface-card: "#141414"
  surface-elevated: "#1f1f1f"
  on-primary: "#000000"
  on-dark: "#ffffff"
  on-photo: "#ffffff"
  link: "#c3d9f3"
  warning: "#d4a017"
  success: "#5fa657"

typography:
  display-xl:
    fontFamily: "Bugatti Display, sans-serif"
    fontSize: 64px
    fontWeight: 400
    lineHeight: 1.1
    letterSpacing: 4px
  display-lg:
    fontFamily: "Bugatti Display, sans-serif"
    fontSize: 48px
    fontWeight: 400
    lineHeight: 1.15
    letterSpacing: 3px
  display-md:
    fontFamily: "Bugatti Display, sans-serif"
    fontSize: 32px
    fontWeight: 400
    lineHeight: 1.2
    letterSpacing: 2px
  display-sm:
    fontFamily: "Bugatti Display, sans-serif"
    fontSize: 24px
    fontWeight: 400
    lineHeight: 1.3
    letterSpacing: 1.5px
  wordmark:
    fontFamily: "Bugatti Display, serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1
    letterSpacing: 6px
  title-md:
    fontFamily: "Bugatti Display, sans-serif"
    fontSize: 20px
    fontWeight: 400
    lineHeight: 1.3
    letterSpacing: 1px
  title-sm:
    fontFamily: "Bugatti Display, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.3
    letterSpacing: 1.5px
  caption-uppercase:
    fontFamily: "Bugatti Monospace, ui-monospace, monospace"
    fontSize: 11px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 2px
  body-md:
    fontFamily: "Bugatti Text Regular, serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-sm:
    fontFamily: "Bugatti Text Regular, serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  button:
    fontFamily: "Bugatti Monospace, ui-monospace, monospace"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1
    letterSpacing: 2.5px
  nav-link:
    fontFamily: "Bugatti Monospace, ui-monospace, monospace"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 2px

rounded:
  none: 0px
  pill: 9999px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 40px
  xxl: 64px
  section: 120px

components:
  button-primary:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 14px 32px
    height: 44px
  button-icon:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    rounded: "{rounded.full}"
    size: 40px
  text-link:
    backgroundColor: transparent
    textColor: "{colors.link}"
    typography: "{typography.button}"
  top-nav:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.nav-link}"
    height: 56px
  wordmark-display:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.wordmark}"
  hero-photo-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-xl}"
    padding: 96px
  caption-overlay:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.caption-uppercase}"
  career-callout-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"
    padding: 16px
    width: 320px
  model-photo-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-md}"
    rounded: "{rounded.none}"
  newsroom-article-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-md}"
    rounded: "{rounded.none}"
    padding: 24px
  career-listing-row:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.title-md}"
    padding: 24px 0
  text-input:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"
    padding: 12px 0
    height: 44px
  spec-cell:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.title-md}"
    padding: 24px 0
  date-pill:
    backgroundColor: transparent
    textColor: "{colors.muted}"
    typography: "{typography.caption-uppercase}"
  category-tag:
    backgroundColor: transparent
    textColor: "{colors.muted}"
    typography: "{typography.caption-uppercase}"
  cta-band-photo:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-md}"
    padding: 80px
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.muted}"
    typography: "{typography.body-sm}"
    padding: 64px
---
```
