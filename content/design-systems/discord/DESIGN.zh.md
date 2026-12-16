# Discord · 设计规范

**中文导读与初译**　按主题对应英文主稿。技术字面量、表格和难以确认的段落保留英文。译文待人工校订。

## 概览

> **中文导读**　深靛蓝分隔频道和消息列表，亮色标明未读与在线状态，头像帮助跟踪发言者。



**中文初译与保留英文 · 待复核**

Discord's marketing design is loud on purpose. The pages live on a deep-indigo canvas (`{colors.canvas}` — #0a0d3a) that is rarely still: it is washed by an animated mesh of Blurple, violet, and vibrant magenta, then punctuated by full-bleed gradient bands and oversized rounded media. Where most product sites whisper in restrained neutrals, Discord shouts in heavy all-caps ABC Ginto Nord, stacks playful 3D character art, and lets a single electric green CTA (`{colors.green}`) pop against the cool indigo. The whole system reads like an arcade cabinet: energetic, saturated, unmistakably gaming-native.

The brand anchor is **Blurple** (`{colors.primary}` — #5865f2) — Discord's signature indigo-violet. It owns the primary CTA, the marquee and CTA bands, stat cards, and the brand mark. Around it orbit two supporting accents: the electric **green** (`{colors.green}`) used for the highest-intent "get started" actions, and a vibrant **magenta** (`{colors.magenta}` — #ec48bd) that fills the gradient feature panels and step cards. Surfaces stack in cool darks — the indigo canvas, a raised indigo panel (`{colors.surface-indigo}`), an onyx UI card (`{colors.surface-onyx}`), and pure black (`{colors.surface-black}`) showcase bands.

Geometry is soft and generous. Everyday controls round at `{rounded.sm}` (12px) and `{rounded.lg}` (16px); media tiles and feature panels bow out at `{rounded.xl}` (40px) and beyond; the most expressive shapes reach `{rounded.jumbo}` (120px) and pill caps. Nothing is sharp. The result is friendly, toy-like, and built to make software feel like play.

**关键特征 :**
- 深印页面底色( 深印)`{colors.canvas}`)被动画中的Blurple-to-magenta梯度网格点燃——从不平坦或中性背景.
- 一种标志性品牌颜色:模糊( )`{colors.primary}`)拥有CTA,乐队,以及品牌标志;电绿(`{colors.green}`) 是为最高意图的行动而保留的。
- 振动色金刚( 微弱)`{colors.magenta}`)梯度特征面板和步卡携带可玩,饱和的能量.
- Heavy all-caps display type in `{typography.display-xl}` (ABC Ginto Nord 800) shouting over generously rounded media.
- 软,玩具类几何: 12–16px 控制, 40px+在媒体上,最多 `{rounded.jumbo}` 以签名形状显示。
- 页面节奏:暗印首屏 → 梯度+ 暗色特征卡 → 黑色显示乐团 → 布鲁尔玛克/CTA乐队 → 巨型文字标记页脚.

## 配色

> **中文导读**　先看主色 `#5865f2`，再对照以下色值在背景、文字和操作中的分工。`primary`（#5865f2）、`on-primary`（#ffffff）、`green`（#35ed7e）、`magenta`（#ec48bd）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#5865f2` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `green` | `#35ed7e` | `专用色，参照下文` |
| `magenta` | `#ec48bd` | `专用色，参照下文` |
| `link` | `#00b0f4` | `链接` |
| `canvas` | `#0a0d3a` | `画布` |
| `surface-indigo` | `#1e2353` | `界面表面` |
| `surface-onyx` | `#23272a` | `界面表面` |
| `surface-black` | `#000000` | `界面表面` |
| `ink` | `#ffffff` | `文字与图形` |
| `ink-dark` | `#000000` | `文字与图形` |
| `muted` | `#333333` | `次要信息` |
| `hairline` | `#23272a` | `细边线` |

**中文初译与保留英文 · 待复核**

> 源页分析:家,广告/遗书,硝基,趋势游戏. 模糊,绿色,红宝石,白色显示类型,每个页面的深印哥页面底色重复;硝基添加定价表,趋势游戏添加排名游戏列表.

### 品牌色与强调色
- **模糊** (`{colors.primary}` — #5865f2:标志性品牌颜色 初级CTA填充,marquee和CTA乐队,STAT卡,品牌标记 单曲使用最多的动作颜色.
- **电绿** (`{colors.green}` — #35ed7e: 预留最高的CTA("开始"/"下载"),总是配对 `{colors.ink-dark}` 文本中选择的文本。
- **振动的紫红色** (`{colors.magenta}` — #ec48bd:饱和粉色,可以填充梯度特征面板,步牌,以及徽章——玩法反衡酷的indigo.
- **链接青色** (`{colors.link}` — #00b0f4: 内置 text-link 颜色在暗色表面。

### 界面表面
- **印迪戈坎瓦斯语Name** (`{colors.canvas}` — #0a0d3a:深仁迪戈页面基,被动画品牌升级网格洗刷.
- **升为Indigo** (`{colors.surface-indigo}` — #1e2353:从页面底色上往上走一步——暗色特征卡,定价表,游戏排名排行,鬼按钮.
- **欧尼克斯语Name** (`{colors.surface-onyx}` — #23272a): Discord经典的暗UI表面;产品色卡和分割器.
- **黑色** (`{colors.surface-black}` — #000000:全黑显示带设定产品媒体.

### 文字颜色
- **白色** (`{colors.ink}` — #ffffff: 暗页面底色上的所有显示和体文本。 主流文本颜色 。
- **墨水( 墨水 )** (`{colors.ink-dark}` — #000000: 光线上的文字填充——白色按钮和绿色的CTA.
- **静音墨水** (`{colors.muted}` — #333333:偶尔光面的副文本(白色) product-mockup ),卡片(卡片).

### 品牌渐变
The hero and feature panels ride an animated mesh that sweeps from `{colors.primary}` (Blurple) through a deep violet into the vibrant `{colors.magenta}`, resolving back into the `{colors.canvas}` indigo at the edges. It is the brand's defining atmospheric signature — always in motion, never a flat fill.

## 字体排版

> **中文导读**　标题样张使用 `ABC Ginto Nord`，字号 `82px`，字重 `800`，行高 `1.0`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `ABC Ginto Nord` | `82px` | `800` | `1.0` | `0` |
| `display-lg` | `ABC Ginto Nord` | `62px` | `800` | `1.05` | `0` |
| `display-md` | `ABC Ginto Nord` | `56px` | `700` | `1.05` | `0` |
| `heading-lg` | `ABC Ginto Nord` | `48px` | `700` | `1.1` | `0` |
| `heading-sm` | `ABC Ginto Nord` | `22px` | `700` | `1.2` | `0` |
| `body-lg` | `ABC Ginto` | `20px` | `500` | `1.4` | `0` |
| `link-lg` | `ABC Ginto` | `18px` | `500` | `1.4` | `0` |
| `body` | `ggsans` | `16px` | `400` | `1.5` | `0` |
| `link` | `ABC Ginto` | `16px` | `500` | `1.4` | `0` |
| `link-sm` | `ABC Ginto` | `14px` | `500` | `1.4` | `0` |

**中文初译与保留英文 · 待复核**

### 字体族
- **ABC Ginto Nord** ——重的显示面孔,所有营销头条,设置在 700–800 字重,经常是全头。宽,自信,略微缩合的字符,读作“加明”。
- **ABC Ginto** – 铅段落、链接和按钮的较轻的伴奏(字重) 500).
- **ggsans** — Discord用于稠密体复制的UI sans(16px / 400).

**Note on font substitutes:** ABC Ginto Nord and ggsans are proprietary. For an open-source rebuild, pair a heavy geometric grotesque — **Hanken Grotesk** or **Space Grotesk** at 700–800 — for display, with **Inter** or **Plus Jakarta Sans** for body and UI. Keep headlines bold and tracked tight; the loud, confident display weight is the brand's voice.

### 字号层级

| Token | Size | Weight | Line Height | Letter Spacing | Use |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 82px | 800 | 1.0 | 0 | Hero headline (all-caps) |
| `{typography.display-lg}` | 62px | 800 | 1.05 | 0 | Marquee band, major headline |
| `{typography.display-md}` | 56px | 700 | 1.05 | 0 | Section headline, CTA band |
| `{typography.heading-lg}` | 48px | 700 | 1.1 | 0 | Sub-section heading |
| `{typography.heading-sm}` | 22px | 700 | 1.2 | 0 | Card heading, step label |
| `{typography.body-lg}` | 20px | 500 | 1.4 | 0 | Lead paragraph |
| `{typography.link-lg}` | 18px | 500 | 1.4 | 0 | Large button label, prominent link |
| `{typography.body}` | 16px | 400 | 1.5 | 0 | Default body copy (ggsans) |
| `{typography.link}` | 16px | 500 | 1.4 | 0 | Nav link, button label |
| `{typography.link-sm}` | 14px | 500 | 1.4 | 0 | Small link, badge, fine print |

### 原则
- Headlines are short, declarative, and frequently ALL-CAPS in ABC Ginto Nord 800 — the loudest element on every page.
- Body copy drops to the lighter ABC Ginto / ggsans 400–500 so the display type stays the hero.
- 显示到身字重量跳跃( Q)800 → 400/500)故意戏剧化;介于两者之间没有胆小的中量级.

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（4px）、`xs`（8px）、`sm`（12px）、`md`（16px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `4px` |
| `xs` | `8px` |
| `sm` | `12px` |
| `md` | `16px` |
| `lg` | `20px` |
| `xl` | `24px` |
| `xxl` | `32px` |
| `section` | `40px` |

**中文初译与保留英文 · 待复核**

### 间距系统
- **基地单位**: 8px.
- **脚本**: `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 20px · `{spacing.xl}` 24px · `{spacing.xxl}` 32px · `{spacing.section}` 40px.
- 运行卡片内置 `{spacing.xl}`–`{spacing.section}`; 按钮垫 `{spacing.sm}`–`{spacing.lg}` 垂直为 `{spacing.xl}` 水平。

### 网格与容器
- Centered max-width content column (~1200px) on the full-bleed indigo canvas.
- 特性段以叠叠的全宽梯度/暗卡轮流进行双柱分(文本+介质).
- Marquee, CTA, and showcase bands are full-bleed colour fields with their own rounded inner containers.

### 留白规则
部分通过Indigo的垂直大缺口呼吸,然后与饱和的彩带碰撞以达到节奏。在卡片内部,慷慨的垫片让超大小的尺寸。 3D艺术和产品模型随空气飘扬.

### 响应式布局

#### 断点
| Name | Width | Key Changes |
|---|---|---|
| Mobile | < 768px | Single column; nav collapses to logo + hamburger; CTAs stack full-width |
| Tablet | 768–1023px | Two-column splits begin stacking; gradient cards go full-width |
| Laptop | 1024–1279px | Container narrows; multi-column grids retained |
| Desktop | ≥ 1280px | Full multi-column grids; centered ~1200px column |

(Discord 船体高度异常密集的断点梯级——在 240px 和 ~2000px ——保持超大小显示类型, 3D艺术在每一个宽度上均匀. )

#### 触控区域
`{components.button-primary}` 和 `{components.button-green}` 清除 ≥44px 自动调试高度通过垂直的垫装。导航链接和游戏排名的行在移动中满足相同的最低要求。

#### 窄屏布局调整
暗顶导航(logo \链接 \ 登录 \ 下载 CTA ) 崩溃到下面的标志 + 汉堡 768px。双列特征列堆叠媒体上复文本;梯度和暗卡跨度全宽。硝基定价表可横向滚动;趋势游戏排名列表保持其行布局,但会减少次要列。

#### 图片适配
产品模型和 3D 字符艺术坐落在圆形媒体框内(`{rounded.lg}`–`{rounded.xl}`)或血流过卡片边缘作为装饰道具. 介质鳞片在容器内流畅,并保持其角半径每宽.

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。



**中文初译与保留英文 · 待复核**

| Level | Treatment | Use |
|---|---|---|
| 0 — Flat | No shadow; separation by colour field + large radius | Most cards, colour bands |
| 1 — Soft float | `0 3px 68px rgba(69,42,124,0.1)` — wide, violet-tinted, very diffuse | Floating media cards, elevated mockups |

Discord 倾斜 **颜色、梯度和半径** 深比深的阴影要深得多。 提取的阴影是一个宽广的紫色的 微光,它把产品介质从Indigo页面底色上移开,没有硬的边缘。

### 装饰性深度
- 动画中的Blurple-to-magenta梯度网格通过运动和发声而不是阴影来创造深度.
- 3D字符艺术和产品道具重叠卡片边缘,以构建前缘/后缘层.
- Full-bleed colour bands (Blurple, black) push depth by contrast against the indigo scroll.

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（6px）、`sm`（12px）、`md`（14px）、`lg`（16px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `6px` |
| `sm` | `12px` |
| `md` | `14px` |
| `lg` | `16px` |
| `xl` | `40px` |
| `pill` | `50px` |
| `jumbo` | `120px` |
| `full` | `9999px` |

**中文初译与保留英文 · 待复核**

### 圆角层级

| Token | Value | Use |
|---|---|---|
| `{rounded.xs}` | 6px | Small ghost buttons, compact chips |
| `{rounded.sm}` | 12px | Primary / green CTA buttons, links, table cells |
| `{rounded.md}` | 14px | Game-rank rows, mid controls |
| `{rounded.lg}` | 16px | White / ghost buttons, cards, media frames |
| `{rounded.xl}` | 40px | Gradient feature panels, large media tiles |
| `{rounded.pill}` | 50px | Pill caps, badges, avatar chips |
| `{rounded.jumbo}` | 120px | Signature oversized rounded shape cards |
| `{rounded.full}` | 9999px | Circular avatars and icon buttons |

### 图片形状
媒体在软角矩形上展示(`{rounded.lg}`–`{rounded.xl}`),从不硬化. 首屏媒体块使用方向性只底半径(英语:88px 下角),为冲动的基座. 幻象和 circular 图标控件是完全圆的。

## 组件与状态

> **中文导读**　以 `nav-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“频道权限与本地发言”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `nav-bar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.link} · 内边距 {spacing.md} {spacing.xl}` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.link-lg} · 圆角 {rounded.sm} · 内边距 {spacing.lg} {spacing.xl}` |
| `button-green` | `背景色 {colors.green} · 文字色 {colors.ink-dark} · 排版 {typography.link-lg} · 圆角 {rounded.sm} · 内边距 {spacing.sm} {spacing.xl}` |
| `button-white` | `背景色 {colors.ink} · 文字色 {colors.ink-dark} · 排版 {typography.link} · 圆角 {rounded.lg} · 内边距 {spacing.xs} {spacing.md}` |
| `button-ghost` | `背景色 {colors.surface-indigo} · 文字色 {colors.ink} · 排版 {typography.link} · 圆角 {rounded.lg} · 内边距 {spacing.md}` |
| `button-ghost-sm` | `背景色 {colors.surface-indigo} · 文字色 {colors.ink} · 排版 {typography.link-sm} · 圆角 {rounded.xs} · 内边距 {spacing.sm} {spacing.xxl}` |
| `hero` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-xl} · 内边距 {spacing.section}` |
| `feature-card-gradient` | `背景色 {colors.magenta} · 文字色 {colors.ink} · 圆角 {rounded.xl} · 内边距 {spacing.section}` |
| `feature-card-dark` | `背景色 {colors.surface-indigo} · 文字色 {colors.ink} · 圆角 {rounded.xl} · 内边距 {spacing.xxl}` |
| `showcase-band-black` | `背景色 {colors.surface-black} · 文字色 {colors.ink} · 圆角 {rounded.xl} · 内边距 {spacing.section}` |
| `stat-card` | `背景色 {colors.primary} · 文字色 {colors.ink} · 排版 {typography.display-md} · 圆角 {rounded.xl} · 内边距 {spacing.xxl}` |
| `step-card` | `背景色 {colors.magenta} · 文字色 {colors.ink} · 排版 {typography.heading-sm} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `cta-band` | `背景色 {colors.primary} · 文字色 {colors.ink} · 排版 {typography.display-md} · 圆角 {rounded.xl} · 内边距 {spacing.section}` |
| `marquee-band` | `背景色 {colors.primary} · 文字色 {colors.ink} · 排版 {typography.display-lg} · 内边距 {spacing.lg}` |
| `pricing-table` | `背景色 {colors.surface-indigo} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `game-rank-feature` | `背景色 {colors.surface-indigo} · 文字色 {colors.ink} · 排版 {typography.heading-sm} · 圆角 {rounded.lg} · 内边距 {spacing.md}` |
| `game-rank-row` | `背景色 {colors.surface-indigo} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md}` |
| `faq-accordion` | `背景色 {colors.surface-indigo} · 文字色 {colors.ink} · 排版 {typography.link-lg} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `badge` | `背景色 {colors.magenta} · 文字色 {colors.ink} · 排版 {typography.link-sm} · 圆角 {rounded.lg} · 内边距 {spacing.xxs} {spacing.sm}` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.link} · 内边距 {spacing.section}` |
| `ex-pricing-tier` | `description Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface. · 背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-pricing-tier-featured` | `description Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode). · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-product-selector` | `description What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery). · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-cart-drawer` | `description Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart). · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · item-divider {colors.hairline}` |
| `ex-app-shell-row` | `description Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md}` |
| `ex-data-table-cell` | `description Default data-table th + td chrome. Header uses small link-caps typography; body uses body. · headerBackground {colors.surface-indigo} · 表头排版 {typography.link-sm} · 正文排版 {typography.body} · cellPadding {spacing.sm} {spacing.md} · rowBorder {colors.hairline}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside. · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as feature-card with elevated shadow. · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-empty-state-card` | `description Empty-state illustration frame. · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.section} · 图注排版 {typography.body}` |
| `ex-toast` | `description Toast notification surface — feature-card shape + medium shadow. · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.sm} {spacing.md} · 排版 {typography.body}` |

**中文初译与保留英文 · 待复核**

> No hover states documented. Component specs cover Default and Active/Pressed only; variants are separate `components:` entries.

### 按钮

**`button-primary`** 蓝色胶囊形 CTA
- Background `{colors.primary}`, text `{colors.on-primary}`, type `{typography.link-lg}`, rounded `{rounded.sm}`, padding `{spacing.lg} {spacing.xl}`. The everyday action button across hero and feature sections.

**`button-green`** ——电绿高强度CTA("开始"/"下载").
- Background `{colors.green}`, text `{colors.ink-dark}`, type `{typography.link-lg}`, rounded `{rounded.sm}`, padding `{spacing.sm} {spacing.xl}`. The highest-visibility action; black label for contrast.

**`button-white`** 白色固态按钮
- Background `{colors.ink}`, text `{colors.ink-dark}`, type `{typography.link}`, rounded `{rounded.lg}`, padding `{spacing.xs} {spacing.md}`.

**`button-ghost`** ——暗面半透明indigo按钮
- Background `{colors.surface-indigo}`, text `{colors.ink}`, type `{typography.link}`, rounded `{rounded.lg}`, padding `{spacing.md}`.

**`button-ghost-sm`** – 紧凑的鬼按钮( quests CTA 列)
- Background `{colors.surface-indigo}`, text `{colors.ink}`, type `{typography.link-sm}`, rounded `{rounded.xs}`, padding `{spacing.sm} {spacing.xxl}`.

### 卡片与容器

**`hero`** - 黑暗的印度首屏 - 黑暗的印度首屏 - 黑暗的印度首屏
- Indigo `{colors.canvas}` field with the animated gradient mesh, white `{colors.ink}` all-caps headline at `{typography.display-xl}`, lead paragraph, and a CTA pair. The hero media block carries a swooping bottom-only radius.

**`feature-card-gradient`** ——生动的紫红色梯度特征面板
- Background `{colors.magenta}` gradient, white text, `{rounded.xl}` (40px), padding `{spacing.section}`. Frames a product mockup or 3D prop.

**`feature-card-dark`** ——升起的暗色特征卡
- Background `{colors.surface-indigo}`, white text, `{rounded.xl}`, padding `{spacing.xxl}`. Holds product screenshots / chat mockups.

**`showcase-band-black`** ——全黑产品展示带.
- Background `{colors.surface-black}`, white text, `{rounded.xl}`, padding `{spacing.section}`. Frames a hero product demo.

**`stat-card`** ——大号统计卡(遗书).
- Background `{colors.primary}` (Blurple), white text, headline at `{typography.display-md}`, `{rounded.xl}`, padding `{spacing.xxl}`.

**`step-card`** 编号的步面板(1/2/3 程序)
- Background `{colors.magenta}` gradient, white text, label at `{typography.heading-sm}`, `{rounded.lg}`, padding `{spacing.xl}`.

**`cta-band`** — full-bleed Blurple CTA band
- Background `{colors.primary}`, white headline at `{typography.display-md}`, `{rounded.xl}`, padding `{spacing.section}`, with a `button-white` or `button-green` CTA.

**`marquee-band`** ——卷轴全卷轴("PLAY ~ CHAT ~ HANGOUE").
- Background `{colors.primary}`, white display text at `{typography.display-lg}`, padding `{spacing.lg}`.

**`faq-accordion`** ——可折叠的FAQ行(硝基)
- Background `{colors.surface-indigo}`, white text, question at `{typography.link-lg}`, `{rounded.lg}`, padding `{spacing.xl}`.

### 输入框与表单

> Discord's marketing pages surface no standalone text inputs; forms route to the app. The kit-mirror `ex-*` form surfaces below model inputs against the brand's `{rounded.lg}` surfaces and `{colors.surface-indigo}` fills.

### 导航

**`nav-bar`** ——暗顶导航.
- Indigo `{colors.canvas}` bar, white `{colors.ink}` links at `{typography.link}`, padding `{spacing.md} {spacing.xl}`. Slots: Discord logo · text links · "Login" · a Blurple/green Download CTA. Collapses to logo + hamburger on mobile.

**`footer`** – 暗链接页脚
- 英迪戈语Name `{colors.canvas}`,白色链接,在 `{typography.link}`, 编译 `{spacing.section}`,组织成巨型之上的多列连线组 "Discord" 字标。

### 标志性组件

**`pricing-table`** ——硝基计划比较表.
- Raised-indigo `{colors.surface-indigo}` surface, body text at `{typography.body}`, `{rounded.lg}`, padding `{spacing.xl}`. Two plan columns (Nitro Basic / Nitro) with the popular tier carrying a `{colors.magenta}` badge, each row ending in a `button-primary` "Subscribe".

**`game-rank-feature`** — top-ranked game card (trending-games #1/#2/#3)
- 升职 `{colors.surface-indigo}` 牌,大介质,排名号+头衔,位于 `{typography.heading-sm}`, `{rounded.lg}`, 编译 `{spacing.md}`.

**`game-rank-row`** —— 排名游戏列表行
- 升职 `{colors.surface-indigo}`,正文文本在 `{typography.body}`, `{rounded.md}`, 编译 `{spacing.sm} {spacing.md}`。 排名 图标 标题 元数据列。

**`badge`** ——小圆形标签/类别芯片
- Background `{colors.magenta}`, white text at `{typography.link-sm}`, `{rounded.lg}`, padding `{spacing.xxs} {spacing.sm}`.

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

> **中文导读**　应用到社群邀请时，保持“深靛蓝游戏社区风”的视觉层次。用于严肃政务前，先复核信息密度与主操作的可见性。



**中文初译与保留英文 · 待复核**

### 建议做法
- 带我们去深印度页面底色`{colors.canvas}`),并让动画中的模糊到magenta梯度带大气.
- 准备金 `{colors.green}` 用于页面上单张最高的 CMA; 使用 `{colors.primary}` 其它动作都模糊不清
- 大声喊叫 `{typography.display-xl}` ABC Ginto Nord 首页中, 首页中; 下至 `{typography.body}` 供复制。
- Round generously — `{rounded.sm}`–`{rounded.lg}` on controls, `{rounded.xl}`+ on media and feature panels.
- Frame product mockups inside `{colors.magenta}` gradient panels or `{colors.surface-indigo}` dark cards.
- 来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,来,,来,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,, 3D字符艺术和道具重叠卡边,以构建游戏深度.

### 应避免的做法
- Don't flatten the canvas to a neutral grey or pure black — the indigo + gradient mesh is the brand.
- Don't use `{colors.green}` as a general accent; it is the high-intent CTA only.
- Don't set headlines in a timid mid-weight — display type is 700–800 ABC Ginto Nord or it loses the brand voice.
- Don't square off media or cards; the soft `{rounded.xl}`+ geometry is core to the playful tone.
- Don't lean on drop shadows for depth; depth comes from colour, gradient, and overlapping art.
- Don't introduce a fourth loud accent — Blurple, green, and magenta are the full chord.

## 设计词元原值

```yaml
---
version: alpha
name: Discord Analysis
description: An analysis of Discord's design language — a loud, playful gaming-native system built on a deep-indigo canvas lit by Blurple, electric green, and vibrant magenta gradients. Heavy ABC Ginto Nord display type shouts in all-caps over generously rounded media, gradient feature panels, and full-bleed Blurple bands; the mood is arcade-energetic, never corporate.

colors:
  primary: "#5865f2"
  on-primary: "#ffffff"
  green: "#35ed7e"
  magenta: "#ec48bd"
  link: "#00b0f4"
  canvas: "#0a0d3a"
  surface-indigo: "#1e2353"
  surface-onyx: "#23272a"
  surface-black: "#000000"
  ink: "#ffffff"
  ink-dark: "#000000"
  muted: "#333333"
  hairline: "#23272a"

typography:
  display-xl:
    fontFamily: ABC Ginto Nord
    fontSize: 82px
    fontWeight: 800
    lineHeight: 1.0
    letterSpacing: 0
  display-lg:
    fontFamily: ABC Ginto Nord
    fontSize: 62px
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: 0
  display-md:
    fontFamily: ABC Ginto Nord
    fontSize: 56px
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: 0
  heading-lg:
    fontFamily: ABC Ginto Nord
    fontSize: 48px
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: 0
  heading-sm:
    fontFamily: ABC Ginto Nord
    fontSize: 22px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: 0
  body-lg:
    fontFamily: ABC Ginto
    fontSize: 20px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  link-lg:
    fontFamily: ABC Ginto
    fontSize: 18px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  body:
    fontFamily: ggsans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  link:
    fontFamily: ABC Ginto
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  link-sm:
    fontFamily: ABC Ginto
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0

rounded:
  xs: 6px
  sm: 12px
  md: 14px
  lg: 16px
  xl: 40px
  pill: 50px
  jumbo: 120px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 20px
  xl: 24px
  xxl: 32px
  section: 40px

components:
  nav-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.link}"
    padding: "{spacing.md} {spacing.xl}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.link-lg}"
    rounded: "{rounded.sm}"
    padding: "{spacing.lg} {spacing.xl}"
  button-green:
    backgroundColor: "{colors.green}"
    textColor: "{colors.ink-dark}"
    typography: "{typography.link-lg}"
    rounded: "{rounded.sm}"
    padding: "{spacing.sm} {spacing.xl}"
  button-white:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.ink-dark}"
    typography: "{typography.link}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xs} {spacing.md}"
  button-ghost:
    backgroundColor: "{colors.surface-indigo}"
    textColor: "{colors.ink}"
    typography: "{typography.link}"
    rounded: "{rounded.lg}"
    padding: "{spacing.md}"
  button-ghost-sm:
    backgroundColor: "{colors.surface-indigo}"
    textColor: "{colors.ink}"
    typography: "{typography.link-sm}"
    rounded: "{rounded.xs}"
    padding: "{spacing.sm} {spacing.xxl}"
  hero:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-xl}"
    padding: "{spacing.section}"
  feature-card-gradient:
    backgroundColor: "{colors.magenta}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    padding: "{spacing.section}"
  feature-card-dark:
    backgroundColor: "{colors.surface-indigo}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xxl}"
  showcase-band-black:
    backgroundColor: "{colors.surface-black}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    padding: "{spacing.section}"
  stat-card:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.ink}"
    typography: "{typography.display-md}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xxl}"
  step-card:
    backgroundColor: "{colors.magenta}"
    textColor: "{colors.ink}"
    typography: "{typography.heading-sm}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  cta-band:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.ink}"
    typography: "{typography.display-md}"
    rounded: "{rounded.xl}"
    padding: "{spacing.section}"
  marquee-band:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.ink}"
    typography: "{typography.display-lg}"
    padding: "{spacing.lg}"
  pricing-table:
    backgroundColor: "{colors.surface-indigo}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  game-rank-feature:
    backgroundColor: "{colors.surface-indigo}"
    textColor: "{colors.ink}"
    typography: "{typography.heading-sm}"
    rounded: "{rounded.lg}"
    padding: "{spacing.md}"
  game-rank-row:
    backgroundColor: "{colors.surface-indigo}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm} {spacing.md}"
  faq-accordion:
    backgroundColor: "{colors.surface-indigo}"
    textColor: "{colors.ink}"
    typography: "{typography.link-lg}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  badge:
    backgroundColor: "{colors.magenta}"
    textColor: "{colors.ink}"
    typography: "{typography.link-sm}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxs} {spacing.sm}"
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.link}"
    padding: "{spacing.section}"

  # ─── Examples (illustrative) — auto-derived; resolve any TO_FILL markers below ───
  ex-pricing-tier:
    description: "Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface."
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-pricing-tier-featured:
    description: "Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode)."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-product-selector:
    description: "What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery)."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-cart-drawer:
    description: "Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart)."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
    item-divider: "{colors.hairline}"
  ex-app-shell-row:
    description: "Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator."
    backgroundColor: "{colors.canvas}"
    activeIndicator: "{colors.primary}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm} {spacing.md}"
  ex-data-table-cell:
    description: "Default data-table th + td chrome. Header uses small link-caps typography; body uses body."
    headerBackground: "{colors.surface-indigo}"
    headerTypography: "{typography.link-sm}"
    bodyTypography: "{typography.body}"
    cellPadding: "{spacing.sm} {spacing.md}"
    rowBorder: "{colors.hairline}"
  ex-auth-form-card:
    description: "Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as feature-card with elevated shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-empty-state-card:
    description: "Empty-state illustration frame."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.section}"
    captionTypography: "{typography.body}"
  ex-toast:
    description: "Toast notification surface — feature-card shape + medium shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.sm} {spacing.md}"
    typography: "{typography.body}"

---
```
