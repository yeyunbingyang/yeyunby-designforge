# 1win · 设计规范

**中文导读与初译**　按主题对应英文主稿。技术字面量、表格和难以确认的段落保留英文。译文待人工校订。

## 概览

> **中文导读**　用炭灰面板容纳密集数字，荧光绿只点亮正在追踪的比分。



**中文初译与保留英文 · 待复核**

1win 是一个加密货币赌场和体育博彩平台。页面以近黑色 `{colors.canvas}`（#141415）为底，略偏冷的平面背景衬托大量色彩鲜明的游戏缩略图。控件使用深灰色表面 `{colors.surface}`（#2e3035）、淡色半透明细线和近白文字 `{colors.ink}`（#f0f2f5）。鲜绿色 `{colors.primary}`（#00b24b）用于注册和主要确认操作，电光蓝 `{colors.secondary}`（#0075ff）用于登录、链接、「显示更多」胶囊控件、选中标签页及投注高亮。

这是一套高密度产品界面。左侧图标栏采用 fixed 定位，提供分类导航。主栏由多条可横向滚动的列表组成，包括热门游戏、老虎机、原创游戏和游戏供应商。每行展示铺满卡片的游戏缩略图 `game-tile`。顶部渐变横幅 `hero-banner` 展示奖金活动。体育博彩界面增加赛事列表、赔率选项 `bet-odds-button` 和右侧投注单 `betslip-panel`。Inter 只用 600 和 800 两档字重，正文也采用半粗体，使高密度界面接近原生应用。

紫、红、琥珀和紫罗兰色主要出现在游戏封面和奖金插图中。界面结构以深色层次为底，并由绿、蓝两色分别标识主要操作、获胜与注册，以及次要操作、导航与直播。

**关键特征**
- 近黑 `{colors.canvas}` 和深灰 `{colors.surface}` 形成表面层次，淡色 `{colors.hairline}` 给卡片和图块描边。
- 绿色 `{colors.primary}` 用于注册和确认，蓝色 `{colors.secondary}` 用于次要操作、链接及直播或投注高亮。
- Inter 使用 600 / 800 字重，`{typography.body}` 也采用半粗体。
- 横向游戏列表中的 `game-tile` 封面铺满卡片，周围框架维持深色。
- 徽标与状态控件使用 `{rounded.full}`，按钮使用 `{rounded.lg}`–`{rounded.xl}`，图块、推广卡和面板使用 `{rounded.card}`（16px）。
- 左侧图标栏 `sidebar-rail` 与密集的横向滚动列表构成类似原生应用的界面框架。

## 配色

> **中文导读**　先看主色 `#00b24b`，再对照以下色值在背景、文字和操作中的分工。`primary`（#00b24b）、`secondary`（#0075ff）、`on-primary`（#ffffff）、`canvas`（#141415）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#00b24b` | `主要操作` |
| `secondary` | `#0075ff` | `专用色，参照下文` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `canvas` | `#141415` | `画布` |
| `surface` | `#2e3035` | `界面表面` |
| `hairline` | `#2d2f33` | `细边线` |
| `ink` | `#f0f2f5` | `文字与图形` |
| `muted` | `#9aa1b1` | `次要信息` |
| `faint` | `#53575f` | `专用色，参照下文` |
| `black` | `#000000` | `专用色，参照下文` |

**中文初译与保留英文 · 待复核**

> 采集页面包括首页、推广、投注和 VIP 俱乐部。

### 品牌色与操作色
- **操作绿**（`{colors.primary}`，#00b24b）用于注册、主要确认、投注单中的提交按钮及区块强调图标。
- **电光蓝**（`{colors.secondary}`，#0075ff）用于登录、文字链接、「显示更多」、选中标签、徽标和直播或投注高亮。
- **操作色上的文字**（`{colors.on-primary}`，#ffffff）用于绿底和蓝底上的文字及图标。

### 表面与边框
- **页面底色**（`{colors.canvas}`，#141415）为平坦的近黑色，也用于顶部导航和左侧图标栏 `sidebar-rail`。
- **深灰表面**（`{colors.surface}`，#2e3035）用于卡片、游戏图块、推广卡、投注单、工具按钮和输入框。
- **细分隔线**（`{colors.hairline}`，#2d2f33）为低对比度半透明冷灰，作为 1px 分隔线或卡片边框。

### 文字颜色
- **主文字色**（`{colors.ink}`，#f0f2f5）为柔和的近白，用于主要文字、品牌字标及标题。
- **次级文字色**（`{colors.muted}`，#9aa1b1）用于次级标签、未选中导航图标和页脚文字。
- **弱文字色**（`{colors.faint}`，#53575f）用于三级文字、占位提示和禁用标签。
- **黑色**（`{colors.black}`，#000000）用于明亮强调色底面和浅色推广区上的高对比文字。

## 字体排版

> **中文导读**　标题样张使用 `Inter`，字号 `33px`，字重 `800`，行高 `1.1`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display` | `Inter` | `33px` | `800` | `1.1` | `0` |
| `heading` | `Inter` | `20px` | `800` | `1.2` | `0` |
| `title` | `Inter` | `16px` | `600` | `1.3` | `0` |
| `body` | `Inter` | `14px` | `600` | `1.4` | `0` |
| `ui` | `Inter` | `13px` | `600` | `1.3` | `0` |
| `caption` | `Inter` | `12px` | `600` | `1.3` | `0` |

**中文初译与保留英文 · 待复核**

### 字体族
全站使用 **Inter**（`Inter, sans-serif`）的 **600 (semibold)** 和 **800 (extrabold)**。标题与奖金数字用 800，功能文案及正文用 600。

### 字号层级

| Token | Size | Weight | Line Height | Letter Spacing | Use |
|---|---|---|---|---|---|
| `{typography.display}` | 33px | 800 | 1.1 | 0 | Hero / page headlines (bonus figures, "Promotions") |
| `{typography.heading}` | 20px | 800 | 1.2 | 0 | Section + card titles |
| `{typography.title}` | 16px | 600 | 1.3 | 0 | Game titles, row headers, outlined pills |
| `{typography.body}` | 14px | 600 | 1.4 | 0 | Default body, button labels |
| `{typography.ui}` | 13px | 600 | 1.3 | 0 | Inline UI text, odds, metadata |
| `{typography.caption}` | 12px | 600 | 1.3 | 0 | Badges, chips, micro-labels |

### 排版原则
字号与 600↔800 字重共同建立层级。深色且内容密集的背景上，小字号界面文字通过半粗体保持可读。

### 替代字体
Inter 是开源 Google Font。需要回退时，可用具有清晰半粗体的无衬线字体，例如 Manrope 或 Geist。正文保留 600+ 字重，以维持应用式的视觉密度。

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
| `xxl` | `24px` |
| `xxxl` | `32px` |

**保留英文原文 · 待复核**

### Spacing System
- **Base unit**: 8px.
- **Tokens (front matter)**: `{spacing.xxs}` 2px · `{spacing.xs}` 4px · `{spacing.sm}` 8px · `{spacing.md}` 12px · `{spacing.lg}` 16px · `{spacing.xl}` 20px · `{spacing.xxl}` 24px · `{spacing.xxxl}` 32px
- Controls run tight — `{spacing.sm}`×`{spacing.md}` (8×12px) is the recurring button padding; cards and panels use `{spacing.lg}`–`{spacing.xxl}` (16–24px) interiors.

### Grid & Container
The shell is a fixed left icon `sidebar-rail` plus a fluid content column. Discovery uses horizontally-scrolling rails (carousels) of `game-tile` thumbnails rather than wrapping grids; the promotions page uses a 2-up card grid, and the sportsbook uses full-width match rows with a docked right-hand `betslip-panel`.

### Whitespace Philosophy
Density is the point — tiles pack close together to maximize the number of games in view, and the dark canvas itself does the separating between rails. Vertical gaps between labeled rails are modest; the brightness step between a tile and the canvas, plus a faint `{colors.hairline}`, supplies most of the structure.

### Responsive Strategy

#### Breakpoints
| Name | Width | Key Changes |
|---|---|---|
| Mobile | < 768px | Left rail collapses to a bottom/hamburger nav; rails shorten; betslip becomes a bottom sheet |
| Tablet | 768–1023px | Condensed rail; fewer tiles per rail; 2-up promo grid retained |
| Laptop | 1024–1439px | Full rail + multi-tile rails |
| Desktop | ≥ 1440px (up to 1920px) | Widest rails + persistent betslip panel |

#### Touch Targets
Buttons carry `{spacing.sm}`×`{spacing.md}` padding and pills clear comfortable tap sizes; the green `button-primary` is the largest, highest-priority tap surface. Aim for 44×44px minimum on the dense rails.

#### Collapsing Strategy
The left `sidebar-rail` collapses first (to a hamburger or bottom bar). Category tab strips and `bet-odds-button` rows become horizontally scrollable rather than wrapping. Game rails keep their carousel behavior at every width, simply showing fewer tiles. The `betslip-panel` docks to the right on desktop and becomes a bottom sheet on mobile.

#### Image Behavior
Game thumbnails are full-bleed inside `{rounded.card}` corners (no internal padding) in portrait-leaning and square ratios; the artwork supplies all the color. Promo cards carry edge-to-edge photography behind an `{colors.ink}` title. Tiles lazy-load as rails scroll into view, with the `{colors.surface}` tile color as the placeholder.

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。



**中文初译与保留英文 · 待复核**

页面用两阶明度区分深度。

| Level | Treatment | Use |
|---|---|---|
| 0 | `{colors.canvas}` flat | Page background, nav, sidebar rail |
| 1 | `{colors.surface}` + `{colors.hairline}` border | Cards, tiles, promo cards, betslip, buttons, inputs |
| Floating | `{colors.surface}` + soft `rgba(0,0,0,0.4)` shadow | Modals, dropdowns, the docked betslip lifted above content |

### 装饰层次
The brand's visual richness comes from the game and promo artwork (radial-gradient bonus banners, illustrated tiles) layered on the flat dark canvas — not from UI shadows. Selected/active states use the green or blue accent as a glow-like emphasis rather than elevation.

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（4px）、`sm`（6px）、`md`（8px）、`lg`（10px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `4px` |
| `sm` | `6px` |
| `md` | `8px` |
| `lg` | `10px` |
| `xl` | `12px` |
| `card` | `16px` |
| `full` | `999px` |

**中文初译与保留英文 · 待复核**

### 圆角层级

| Token | Value | Use |
|---|---|---|
| `{rounded.xs}` | 4px | Small chips, inner elements |
| `{rounded.sm}` | 6px | Compact cards, small media |
| `{rounded.md}` | 8px | Inputs, odds buttons, medium elements |
| `{rounded.lg}` | 10px | Primary / secondary / ghost buttons |
| `{rounded.xl}` | 12px | Utility buttons |
| `{rounded.card}` | 16px | Game tiles, promo cards, hero banners, panels |
| `{rounded.full}` | 999px | Pills, badges, avatars, circular controls |

### 图片形状
游戏封面铺满 `{rounded.card}`（16px）图块，推广卡用同样的 16px 圆角和铺满式图片。头像、状态徽标及供应商标签使用 `{rounded.full}`。摄影集中在游戏和活动内容里，界面框架采用平面几何形状。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“多场比分追踪”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 8px 12px` |
| `button-secondary` | `背景色 {colors.secondary} · 文字色 {colors.on-primary} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 8px 12px` |
| `button-tertiary` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.xl} · 内边距 8px 12px` |
| `button-ghost` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 0px 8px` |
| `pill-badge` | `背景色 {colors.secondary} · 文字色 {colors.on-primary} · 排版 {typography.caption} · 圆角 {rounded.full} · 内边距 0px 4px` |
| `pill-outline` | `文字色 {colors.ink} · 排版 {typography.title} · 圆角 {rounded.full} · 内边距 0px 8px` |
| `top-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 内边距 8px 16px` |
| `sidebar-rail` | `背景色 {colors.canvas} · 文字色 {colors.muted} · 内边距 8px` |
| `game-tile` | `背景色 {colors.surface} · 圆角 {rounded.card}` |
| `hero-banner` | `背景色 {colors.surface} · 文字色 {colors.ink} · 圆角 {rounded.card} · 内边距 24px` |
| `promo-card` | `背景色 {colors.surface} · 文字色 {colors.ink} · 圆角 {rounded.card} · 内边距 16px` |
| `feature-card` | `背景色 {colors.surface} · 文字色 {colors.ink} · 圆角 {rounded.card} · 内边距 16px` |
| `feature-card-elevated` | `背景色 {colors.surface} · 文字色 {colors.ink} · 圆角 {rounded.card} · 内边距 16px` |
| `bet-odds-button` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.ui} · 圆角 {rounded.md} · 内边距 8px 12px` |
| `betslip-panel` | `背景色 {colors.surface} · 文字色 {colors.ink} · 圆角 {rounded.card} · 内边距 16px` |
| `text-input` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.md} · 内边距 8px 12px` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.muted} · 内边距 24px` |
| `ex-pricing-tier` | `description Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface. · 背景色 {colors.surface} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.card} · 内边距 {spacing.lg}` |
| `ex-pricing-tier-featured` | `description Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode). · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.card} · 内边距 {spacing.lg}` |
| `ex-product-selector` | `description What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery). · 背景色 {colors.surface} · 圆角 {rounded.card} · 内边距 {spacing.lg}` |
| `ex-cart-drawer` | `description Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart). · 背景色 {colors.surface} · 圆角 {rounded.card} · 内边距 {spacing.lg} · item-divider {colors.hairline}` |
| `ex-app-shell-row` | `description Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.sm} · 内边距 {spacing.sm} {spacing.md}` |
| `ex-data-table-cell` | `description Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm. · headerBackground {colors.surface} · 表头排版 {typography.caption} · 正文排版 {typography.body} · cellPadding {spacing.sm} {spacing.md} · rowBorder {colors.hairline}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside. · 背景色 {colors.surface} · 圆角 {rounded.card} · 内边距 {spacing.lg}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as feature-card with elevated shadow. · 背景色 {colors.surface} · 圆角 {rounded.card} · 内边距 {spacing.lg}` |
| `ex-empty-state-card` | `description Empty-state illustration frame. · 背景色 {colors.surface} · 圆角 {rounded.card} · 内边距 {spacing.xxl} · 图注排版 {typography.body}` |
| `ex-toast` | `description Toast notification surface — feature-card shape + medium shadow. · 背景色 {colors.surface} · 圆角 {rounded.card} · 内边距 {spacing.md} {spacing.lg} · 排版 {typography.body}` |

**保留英文原文 · 待复核**

> **No hover states documented.** Each spec covers Default and Active/Pressed only. Variants live as separate `components:` entries.

### Buttons

**`button-primary`** — the green "Registration" / primary-confirm CTA, the highest-visibility control.
- Background `{colors.primary}`, text `{colors.on-primary}`, type `{typography.body}`, rounded `{rounded.lg}`, padding `{spacing.sm}` `{spacing.md}` (8×12px).

**`button-secondary`** — the blue "Log In" / secondary action and the "Show more" pill.
- Background `{colors.secondary}`, text `{colors.on-primary}`, type `{typography.body}`, rounded `{rounded.lg}`, padding 8×12px.

**`button-tertiary`** — the dark-grey utility button ("More events", "Read more").
- Background `{colors.surface}`, text `{colors.ink}`, type `{typography.body}`, rounded `{rounded.xl}`, padding 8×12px.

**`button-ghost`** — a low-emphasis grey control on dense rows.
- Background `{colors.surface}`, text `{colors.ink}`, type `{typography.body}`, rounded `{rounded.lg}`, padding `0` `{spacing.sm}` (0×8px).

### Navigation

**`top-nav`** — the sticky header carrying the 1win wordmark, search, balance, and the green Registration + blue Log In CTAs.
- Background `{colors.canvas}`, text `{colors.ink}`, padding 8×16px, with a `{colors.hairline}` base edge.

**`sidebar-rail`** — the fixed left icon rail (Casino, Sports, categories).
- Background `{colors.canvas}`, glyphs `{colors.muted}`, padding `{spacing.sm}`. Active item marked in `{colors.primary}`.

### Inputs & Forms

**`text-input`** — search and betslip amount fields.
- Background `{colors.surface}`, text `{colors.ink}`, placeholder `{colors.faint}`, border `{colors.hairline}`, type `{typography.body}`, rounded `{rounded.md}`, padding 8×12px.

**`bet-odds-button`** — the odds chip in sportsbook match rows.
- Background `{colors.surface}`, text `{colors.ink}`, type `{typography.ui}`, rounded `{rounded.md}`, padding 8×12px. Selected state highlights in `{colors.secondary}`.

### Pills & Badges

**`pill-badge`** — the solid blue status/count badge.
- Background `{colors.secondary}`, text `{colors.on-primary}`, type `{typography.caption}`, rounded `{rounded.full}`, padding `0` `{spacing.xs}` (0×4px).

**`pill-outline`** — the bordered filter/category pill.
- Text `{colors.ink}`, type `{typography.title}`, rounded `{rounded.full}`, padding 0×8px, with a `{colors.hairline}` border.

### Cards & Containers

**`game-tile`** — the core discovery unit: a full-bleed game thumbnail.
- Background `{colors.surface}` (placeholder), rounded `{rounded.card}`. Artwork fills edge-to-edge with no padding.

**`hero-banner`** — the top welcome-bonus / promo banner.
- Background `{colors.surface}` with edge-to-edge gradient imagery, headline `{colors.ink}` in `{typography.display}`, rounded `{rounded.card}`, padding `{spacing.xxl}`.

**`promo-card`** — a promotions-page card (full-bleed photo + title + chips).
- Background `{colors.surface}`, title `{colors.ink}`, rounded `{rounded.card}`, padding `{spacing.lg}`.

**`feature-card`** — generic dark content card.
- Background `{colors.surface}`, text `{colors.ink}`, border `{colors.hairline}`, rounded `{rounded.card}`, padding `{spacing.lg}`.

**`feature-card-elevated`** — a feature card lifted above the page (floating shadow), base for modal/toast surfaces.
- Background `{colors.surface}`, text `{colors.ink}`, rounded `{rounded.card}`, padding `{spacing.lg}`, soft `rgba(0,0,0,0.4)` shadow.

**`betslip-panel`** — the docked sportsbook betslip / wheel-of-fortune panel.
- Background `{colors.surface}`, text `{colors.ink}`, rounded `{rounded.card}`, padding `{spacing.lg}`. Confirm action uses `button-primary`.

**`footer`** — the page footer (support, information, categories columns).
- Background `{colors.canvas}`, text `{colors.muted}`, headings `{colors.ink}`, padding `{spacing.xxl}`.

### Examples (illustrative)

> Kit-mirror demonstration surfaces. Each `ex-*` entry references 1win's brand-native primitives (`{colors.surface}`, `{colors.primary}`, `{rounded.card}`, the spacing scale) so downstream consumers re-skin the same 10 illustrative surfaces consistently. These are not extracted brand components.

**`ex-pricing-tier`** — Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface.
- Properties: `backgroundColor`, `textColor`, `borderColor`, `rounded`, `padding`

**`ex-pricing-tier-featured`** — Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode).
- Properties: `backgroundColor`, `textColor`, `rounded`, `padding`

**`ex-product-selector`** — What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery).
- Properties: `backgroundColor`, `rounded`, `padding`

**`ex-cart-drawer`** — Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart).
- Properties: `backgroundColor`, `rounded`, `padding`, `item-divider`

**`ex-app-shell-row`** — Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator.
- Properties: `backgroundColor`, `activeIndicator`, `rounded`, `padding`

**`ex-data-table-cell`** — Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm.
- Properties: `headerBackground`, `headerTypography`, `bodyTypography`, `cellPadding`, `rowBorder`

**`ex-auth-form-card`** — Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside.
- Properties: `backgroundColor`, `rounded`, `padding`

**`ex-modal-card`** — Modal dialog surface — same chrome as feature-card with elevated shadow.
- Properties: `backgroundColor`, `rounded`, `padding`

**`ex-empty-state-card`** — Empty-state illustration frame.
- Properties: `backgroundColor`, `rounded`, `padding`, `captionTypography`

**`ex-toast`** — Toast notification surface — feature-card shape + medium shadow.
- Properties: `backgroundColor`, `rounded`, `padding`, `typography`

## 设计建议与禁忌

> **中文导读**　应用到实时看板时，保持“炭灰荧绿密集面板”的视觉层次。用于长篇阅读前，先复核信息密度与主操作的可见性。



**中文初译与保留英文 · 待复核**

### 建议
- 注册、确认和提交投注使用 `{colors.primary}`，次要操作、链接及直播或投注高亮使用 `{colors.secondary}`。
- 用 `{colors.canvas}` → `{colors.surface}` 的明度差和淡色 `{colors.hairline}` 区分层次。
- 标签使用 Inter 600+（`{typography.body}` 或 `{typography.caption}`），标题和奖金数字用 800。
- 游戏与活动图片负责丰富色彩，界面框架维持深色。
- 按钮用 `{rounded.lg}`–`{rounded.xl}`，图块、卡片和面板用 `{rounded.card}`（16px），胶囊控件和徽标用 `{rounded.full}`。
- 强调色底上的文字用 `{colors.on-primary}`（白色）。

### 避免
- 游戏图块和奖金横幅中的紫、红、紫罗兰与琥珀色仅用于内容展示。
- 界面结构强调色限于绿和蓝。
- Don't use pure-regular weights — there is no Inter 400 here; body copy is semibold.
- 游戏封面铺满 `{rounded.card}`，卡片内部零留白。
- 主要层次依靠表面明度差，投影留给浮层。

## 设计词元原值

```yaml
---
version: alpha
name: 1win Analysis
description: An analysis of 1win's design language — a near-black crypto casino and sportsbook built on Inter at heavy weights, where a vivid green action color and an electric blue secondary carry every CTA across dense, full-bleed game-tile rails, promo cards, and live betting panels on a flat dark-grey surface ladder.

colors:
  primary: "#00b24b"
  secondary: "#0075ff"
  on-primary: "#ffffff"
  canvas: "#141415"
  surface: "#2e3035"
  hairline: "#2d2f33"
  ink: "#f0f2f5"
  muted: "#9aa1b1"
  faint: "#53575f"
  black: "#000000"

typography:
  display:
    fontFamily: Inter
    fontSize: 33px
    fontWeight: 800
    lineHeight: 1.1
    letterSpacing: 0
  heading:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: 800
    lineHeight: 1.2
    letterSpacing: 0
  title:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: 0
  body:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  ui:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: 0
  caption:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: 0

rounded:
  xs: 4px
  sm: 6px
  md: 8px
  lg: 10px
  xl: 12px
  card: 16px
  full: 999px

spacing:
  xxs: 2px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 20px
  xxl: 24px
  xxxl: 32px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: "8px 12px"
  button-secondary:
    backgroundColor: "{colors.secondary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: "8px 12px"
  button-tertiary:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.xl}"
    padding: "8px 12px"
  button-ghost:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: "0px 8px"
  pill-badge:
    backgroundColor: "{colors.secondary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption}"
    rounded: "{rounded.full}"
    padding: "0px 4px"
  pill-outline:
    textColor: "{colors.ink}"
    typography: "{typography.title}"
    rounded: "{rounded.full}"
    padding: "0px 8px"
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    padding: "8px 16px"
  sidebar-rail:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.muted}"
    padding: "8px"
  game-tile:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.card}"
  hero-banner:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
    padding: "24px"
  promo-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
    padding: "16px"
  feature-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
    padding: "16px"
  feature-card-elevated:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
    padding: "16px"
  bet-odds-button:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.ui}"
    rounded: "{rounded.md}"
    padding: "8px 12px"
  betslip-panel:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
    padding: "16px"
  text-input:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: "8px 12px"
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.muted}"
    padding: "24px"

  # ─── Examples (illustrative) — kit-mirror surfaces ───
  ex-pricing-tier:
    description: "Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface."
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.card}"
    padding: "{spacing.lg}"
  ex-pricing-tier-featured:
    description: "Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode)."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.card}"
    padding: "{spacing.lg}"
  ex-product-selector:
    description: "What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery)."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.card}"
    padding: "{spacing.lg}"
  ex-cart-drawer:
    description: "Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart)."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.card}"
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
    headerTypography: "{typography.caption}"
    bodyTypography: "{typography.body}"
    cellPadding: "{spacing.sm} {spacing.md}"
    rowBorder: "{colors.hairline}"
  ex-auth-form-card:
    description: "Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.card}"
    padding: "{spacing.lg}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as feature-card with elevated shadow."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.card}"
    padding: "{spacing.lg}"
  ex-empty-state-card:
    description: "Empty-state illustration frame."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.card}"
    padding: "{spacing.xxl}"
    captionTypography: "{typography.body}"
  ex-toast:
    description: "Toast notification surface — feature-card shape + medium shadow."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.card}"
    padding: "{spacing.md} {spacing.lg}"
    typography: "{typography.body}"

---
```
