# mydealz · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　灰色信息流用绿色标出优惠信息。折后价、原价和优惠门槛放在同一区域。

mydealz 是一个高密度的优惠社区流，呈现为一块单一的冷灰色画布（`{colors.canvas}`），层层叠加数百张白色优惠卡片（`{colors.surface}`），每张卡片都是一个紧凑的组合包，包含缩略图、标题、价格和社交信号。设计的使命是让这种信息洪流可快速扫描，它通过一种自信的品牌绿色（`{colors.primary}`）——所有价格、每一个“Zum Deal”胶囊按钮以及每一次提交操作的颜色——加上一套紧凑的状态词汇，引导视线持续移动。

标志性设计是**温度控制**：每个交易都配有显示冷蓝色下箭头（`{colors.cold}`）的胶囊形图标，代表用户投票的热度值（热红色 `{colors.hot}`），以及一个热红色上箭头——价格变成了实时投票。这种红蓝配色，通过温暖的橙色（`{colors.warm}`）表示上涨交易，以及高级紫色（`{colors.premium}`）突出重点内容，成为品牌在严谨网格中增添趣味的平衡点。折扣百分比以柔和的青绿色胶囊（`{colors.discount-surface}`）呈现，因此卡片一眼即可读取：绿色价格、红色高温热度、青绿色节省金额。

从几何学上讲，系统由一个**完全圆润的 540px 胶囊形**定义——按钮、搜索框、温度控制、过滤标签均呈现完整圆弧，而内容卡片则采用友好的 8px 圆角。Averta CY 仅使用两种字重（中等 500、粗体 700），使标题更具冲击力，同时保证正文内容清晰可读。层次感极简：卡片之间仅以极细的间距（`{colors.hairline}`）分隔，仅在必要时才使用最轻的阴影实现轻微抬升。

**关键特性：**
- 一个品牌绿色（`{colors.primary}`）贯穿所有操作与价格——在混乱的信息流中形成唯一的统一信号
- 标志性的冷热 **温度控制**：`{colors.cold}` 下投票、`{colors.hot}` 上投票及温度读数，出现在每张交易卡片上
- 所有按钮、搜索框、标签及温度控制均采用完全圆润的 `{rounded.full}`（540px）胶囊形；8px 卡片
- 青绿色折扣胶囊（`{colors.discount-surface}`），将绿色节省金额与红色高温数值并列呈现
- Averta CY 采用两种字重（500/700），构建出有力且高密度的字体系统
- 冷灰色画布（`{colors.canvas}`）承载堆叠的白色卡片（`{colors.surface}`）——形成可快速浏览的卡片流，而非营销页面
- 紧凑的强调色系统——`{colors.warm}` 橙色用于上升趋势，`{colors.premium}` 紫色用于高亮，严格保持功能性

## 配色

> **中文导读**　先看主色 `#30a83c`，再对照以下色值在背景、文字和操作中的分工。`primary`（#30a83c）、`on-primary`（#ffffff）、`green-strong`（#197e25）、`discount-surface`（#defde4）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#30a83c` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `green-strong` | `#197e25` | `专用色，参照下文` |
| `discount-surface` | `#defde4` | `专用色，参照下文` |
| `hot` | `#ce1736` | `专用色，参照下文` |
| `cold` | `#034eb1` | `专用色，参照下文` |
| `warm` | `#fb6001` | `专用色，参照下文` |
| `premium` | `#7457dd` | `专用色，参照下文` |
| `canvas` | `#f3f5f7` | `画布` |
| `surface` | `#ffffff` | `界面表面` |
| `ink` | `#000000` | `文字与图形` |
| `body` | `#6b6d70` | `正文` |
| `muted` | `#a7a9ac` | `次要信息` |
| `hairline` | `#dfe1e4` | `细边线` |
| `warning-surface` | `#faf9ca` | `警告` |
| `warning-text` | `#9f5c0c` | `警告` |

### 品牌与强调色
- **Deal Green** (`{colors.primary}` — #30a83c): 品牌的核心。填充每一个主操作按钮的胶囊形、每一个优惠价格、提交操作、激活链接以及突出显示的统计数据。同色内容为 `{colors.on-primary}`。
- **Strong Green** (`{colors.green-strong}`): 一种更深的绿色，用于浅色背景上的绿色文字（如折扣标签、轮廓按钮的图标），因为填充绿色会显得太浅。
- **Hot Red** (`{colors.hot}`): 温度“热”的信号——优惠的温度读数和点赞箭头。品牌的情绪兴奋色。
- **Cold Blue** (`{colors.cold}`): 温度“冷”的信号——点赞箭头。始终与 `{colors.hot}` 配对出现在温度控制中。
- **Rising Orange** (`{colors.warm}`): 一种温暖的强调色，用于上涨/趋势类优惠，位于冷与热之间的温度谱上。
- **Premium Violet** (`{colors.premium}`): 用于高端/推荐内容标记的突出强调色。
- **Discount Mint** (`{colors.discount-surface}`): 位于折扣百分比后面的柔和绿色胶囊。

### 界面底色
- **Canvas** (`{colors.canvas}`): 冷色调的浅灰色页面背景，白色卡片叠放在其上。
- **Surface** (`{colors.surface}`): 纯白色——所有卡片、导航栏、页脚、按钮。
- **Hairline** (`{colors.hairline}`): 卡片、按钮和分隔线上的 1px 边框。

### 文字
- **Ink** (`{colors.ink}`): 真正的黑色，用于促销标题、标题和主要文本。
- **Body** (`{colors.body}`): 中灰，用于次要内容、元数据和浅色按钮标签。
- **Muted** (`{colors.muted}`): 浅灰色，用于最安静的字幕和占位文本。

### 语义色
- **Warning Surface / Text** (`{colors.warning-surface}` / `{colors.warning-text}`): 使用柔和的黄色胶囊和琥珀棕色文本，用于即将过期或警示类促销状态。

## 字体排版

> **中文导读**　标题样张使用 `Averta CY`，字号 `48px`，字重 `700`，行高 `1.1`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display` | `Averta CY` | `48px` | `700` | `1.1` | `0` |
| `heading-lg` | `Averta CY` | `24px` | `700` | `1.2` | `0` |
| `heading` | `Averta CY` | `20px` | `700` | `1.25` | `0` |
| `lead` | `Averta CY` | `18px` | `500` | `1.4` | `0` |
| `body` | `Averta CY` | `16px` | `500` | `1.5` | `0` |
| `ui` | `Averta CY` | `14px` | `700` | `1.3` | `0` |
| `caption` | `Averta CY` | `12px` | `500` | `1.3` | `0` |
| `micro` | `Averta CY` | `10px` | `700` | `1.2` | `0` |
| `mono` | `monospace` | `16px` | `500` | `1.4` | `0` |

### 字体族

**Averta CY** — 一种人文几何无衬线字体 — 负责整个系统的字重设置：中等字重 (500) 用于正文和主内容，粗体字重 (700) 用于标题、UI标签、价格和微标签。在少数技术场景中会使用一种**等宽**字体（如优惠码）。没有浅灰或黑色字重；双字重设计确保了密集内容的视觉一致性。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display}` | 48px | 700 | 1.1 | 0 | 首屏主视觉标题 |
| `{typography.heading-lg}` | 24px | 700 | 1.2 | 0 | 小节标题、促销价格 |
| `{typography.heading}` | 20px | 700 | 1.25 | 0 | 卡片/区块标题 |
| `{typography.lead}` | 18px | 500 | 1.4 | 0 | 引导段落、显著链接 |
| `{typography.body}` | 16px | 500 | 1.5 | 0 | 正文内容、促销描述 |
| `{typography.ui}` | 14px | 700 | 1.3 | 0 | 按钮标签、温度、徽章 |
| `{typography.caption}` | 12px | 500 | 1.3 | 0 | 元数据、时间戳 |
| `{typography.micro}` | 10px | 700 | 1.2 | 0 | 微标签，计数 |
| `{typography.mono}` | 16px | 500 | 1.4 | 0 | 优惠码 |

### 排版原则
- 仅两种字重 — 500 用于阅读，700 用于所有表示或动作的内容。
- 价格和温度始终加粗；它们是卡片上最重要的两个数字。
- 密集内容流依赖于字号和字重，而非颜色，来构建文本层级（颜色仅用于状态标识）。

### 关于字体替代方案
Averta CY 是一款商用字体。对于开源版本，**Mulish** 或 **Nunito Sans** (500/700) 能以几乎相同的度量还原人文几何风格的温暖感；保持两字重的划分。任何系统等宽字体可替代优惠码字体。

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
| `xxl` | `40px` |

### 间距系统
- **基础单位**：8px
- **令牌（前缀内容）**：`{spacing.xxs}` 2px · `{spacing.xs}` 4px · `{spacing.sm}` 8px · `{spacing.md}` 12px · `{spacing.lg}` 16px · `{spacing.xl}` 24px · `{spacing.xxl}` 40px
- 卡片内边距为 `{spacing.lg}`；卡片行之间以 `{spacing.sm}`–`{spacing.md}` 的间距堆叠，以实现最大密度。

### 网格与容器
在约 ~768px 以上的双列结构：主内容流（单列全宽卡片堆叠）加上右侧边栏的优惠券、新闻和讨论卡片。在断点以下，边栏收起，内容流变为全宽。容器宽大且内容密集，而非窄幅阅读列。

### 空白空间设计哲学
空白空间是有限的——这是一款信息产品，而非营销页面。卡片之间紧密相邻，内部填充极小；浅灰色画布之间的栏间距承担了分隔作用，细线边框则确保每个卡片清晰地与邻近卡片区隔开。

### 响应式策略

#### 断点
| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 768px | 单列流式布局；侧边栏收起；导航折叠为“Menü”胶囊按钮；温度控制与主操作按钮堆叠在卡片正文下方 |
| 台式端 | ≥ 768px | 流式布局 + 右侧边栏双列结构；完整导航行，包含搜索胶囊和分类条 |

#### 触摸目标
胶囊按钮（`{components.button-primary}`）与温度控制调节按钮留出舒适的触控高度；点赞、评论、分享和收藏图标在卡片底部拥有充足的点击区域。

#### 压缩策略
分类条和右侧边栏首先收起；导航收缩为“Menü”胶囊按钮 + 搜索 + 提交按钮；在窄屏上，商品卡片从媒体左布局重新排列为堆叠的缩略图+正文布局。

#### 图片行为
商品缩略图被限制在卡片媒体侧的 `{rounded.md}` 框内，从不全屏铺满；头像为完美圆形（`{rounded.circle}`）。商家Logo和应用商店徽标以固定高度 inline 显示。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 | 平面设计 `{colors.canvas}` | 页面背景、页脚 |
| 1 | 1px `{colors.hairline}` 边框 | 展示卡片、侧边栏卡片、按钮、输入框 |
| 2 | 轻柔阴影 `rgba(11,22,44,0.09) 0 4px 12px` | 提升状态的卡片、下拉菜单 |
| 3 | 更深的阴影 `rgba(0,0,0,0.38) -1px 11px 15px -11px` | 弹出层、固定栏 |

深度以细线优先。卡片通过边框和画布栏间距分离；轻柔的 4–12px 阴影仅用于提升的元素（菜单、固定栏、提升卡片）。静止状态的Feed中没有厚重的阴影堆叠。

### 装饰性深度
品牌的趣味性体现在插画中，而非渐变——在同意页和空状态界面中出现绿色卡通青蛙吉祥物及配角角色。配色本身是扁平的，不存在品牌渐变。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（2px）、`sm`（4px）、`md`（8px）、`full`（540px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `2px` |
| `sm` | `4px` |
| `md` | `8px` |
| `full` | `540px` |
| `circle` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 2px | 最紧凑的行内标签 |
| `{rounded.sm}` | 4px | 促销/填充徽章、小标签 |
| `{rounded.md}` | 8px | 展示卡片、侧边栏卡片、缩略图、标签按钮 |
| `{rounded.full}` | 540px | 按钮、搜索胶囊、温度控制、筛选标签——胶囊的标志性设计 |
| `{rounded.circle}` | 9999px | 头像、图标按钮 |

### 摄影几何
展示缩略图位于卡片媒体列的 `{rounded.md}` 框内；作者和社区头像为圆形（`{rounded.circle}`）。没有首屏主图——产品本身就是卡片网格。

## 组件与状态

> **中文导读**　以 `nav-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“计算组合优惠”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `nav-bar` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.ui} · 边框色 {colors.hairline}` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.ui} · 圆角 {rounded.full} · 内边距 0px 14px` |
| `button-outline-green` | `背景色 {colors.surface} · 文字色 {colors.primary} · 排版 {typography.ui} · 圆角 {rounded.full} · 内边距 0px 14px · 边框色 {colors.primary}` |
| `button-outline-neutral` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.ui} · 圆角 {rounded.full} · 内边距 0px 12px · 边框色 {colors.hairline}` |
| `button-muted` | `背景色 {colors.surface} · 文字色 {colors.body} · 排版 {typography.ui} · 圆角 {rounded.full} · 内边距 0px 14px · 边框色 {colors.hairline}` |
| `button-tag` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.md} · 内边距 0px 4px` |
| `search-pill` | `背景色 {colors.surface} · 文字色 {colors.body} · 排版 {typography.body} · 圆角 {rounded.full} · 边框色 {colors.hairline}` |
| `deal-card` | `背景色 {colors.surface} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.md} · 内边距 16px` |
| `temperature-control` | `背景色 {colors.surface} · 文字色 {colors.hot} · 排版 {typography.ui} · 圆角 {rounded.full} · 边框色 {colors.hairline}` |
| `temperature-up` | `文字色 {colors.hot} · 排版 {typography.ui}` |
| `temperature-down` | `文字色 {colors.cold} · 排版 {typography.ui}` |
| `price-lockup` | `文字色 {colors.primary} · 排版 {typography.heading-lg}` |
| `discount-badge` | `背景色 {colors.discount-surface} · 文字色 {colors.green-strong} · 排版 {typography.ui} · 圆角 {rounded.sm} · 内边距 4px 8px` |
| `badge-neutral-subtle` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.md} · 内边距 0px 4px` |
| `badge-filled` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body} · 圆角 {rounded.sm} · 内边距 4px 8px · 边框色 {colors.surface}` |
| `premium-badge` | `背景色 {colors.surface} · 文字色 {colors.premium} · 排版 {typography.ui} · 圆角 {rounded.sm}` |
| `warning-badge` | `背景色 {colors.warning-surface} · 文字色 {colors.warning-text} · 排版 {typography.ui} · 圆角 {rounded.sm} · 内边距 4px 8px` |
| `text-input` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.full} · 内边距 9px 35px` |
| `email-input` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.md} · 内边距 9px 16px` |
| `timestamp-pill` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.caption} · 圆角 {rounded.md}` |
| `sidebar-card` | `背景色 {colors.surface} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.md} · 内边距 16px` |
| `avatar` | `背景色 {colors.canvas} · 圆角 {rounded.circle} · 边框色 {colors.surface}` |
| `country-selector` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.md} · 边框色 {colors.hairline}` |
| `footer` | `背景色 {colors.surface} · 文字色 {colors.body} · 边框色 {colors.hairline}` |
| `ex-pricing-tier` | `description Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface. · 背景色 {colors.surface} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.md} · 内边距 {spacing.lg}` |
| `ex-pricing-tier-featured` | `description Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode). · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.md} · 内边距 {spacing.lg}` |
| `ex-product-selector` | `description What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery). · 背景色 {colors.surface} · 圆角 {rounded.md} · 内边距 {spacing.lg}` |
| `ex-cart-drawer` | `description Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart). · 背景色 {colors.surface} · 圆角 {rounded.md} · 内边距 {spacing.lg} · item-divider {colors.hairline}` |
| `ex-app-shell-row` | `description Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.sm} · 内边距 {spacing.sm} {spacing.md}` |
| `ex-data-table-cell` | `description Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm. · headerBackground {colors.surface} · 表头排版 {typography.caption} · 正文排版 {typography.body} · cellPadding {spacing.sm} {spacing.md} · rowBorder {colors.hairline}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside. · 背景色 {colors.surface} · 圆角 {rounded.md} · 内边距 {spacing.lg}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as feature-card with elevated shadow. · 背景色 {colors.surface} · 圆角 {rounded.md} · 内边距 {spacing.lg}` |
| `ex-empty-state-card` | `description Empty-state illustration frame. · 背景色 {colors.surface} · 圆角 {rounded.md} · 内边距 {spacing.xl} · 图注排版 {typography.body}` |
| `ex-toast` | `description Toast notification surface — feature-card shape + medium shadow. · 背景色 {colors.surface} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md} · 排版 {typography.body}` |

### 按钮

**`button-primary`** — 绿色操作（“Zum Deal”、“Deal-Alarm anlegen”、“Hinzufügen”）
- 填充 `{colors.primary}`，标签 `{colors.on-primary}` 使用 `{typography.ui}` 字体，形状 `{rounded.full}`，内边距 `0px 14px`，常搭配尾部外部链接或加号图标

**`button-outline-green`** — 品牌色调的次要样式（“+ Beitrag”）
- `{colors.surface}` 填充，`{colors.primary}` 标签 + 边框，`{rounded.full}`，内边距 `0px 14px`

**`button-outline-neutral`** — 静态金属感（“Menü”）
- `{colors.surface}` 填充，`{colors.ink}` 标签，`{colors.hairline}` 边框，`{rounded.full}`，内边距 `0px 12px`

**`button-muted`** — 弱化动作（“未经同意继续”）
- `{colors.surface}` 填充，`{colors.body}` 标签，`{colors.hairline}` 边框，`{rounded.full}`

**`button-tag`** — 紧凑型功能控件
- `{colors.surface}` 填充，`{colors.ink}` 标签，`{rounded.md}`，紧凑内边距 `0px 4px`

### 卡片与容器

**`deal-card`** — 流Feed的原子单元
- `{colors.surface}` 在 `{colors.hairline}` 上，`{rounded.md}`，`{spacing.lg}` 内边距；左侧媒体缩略图，粗黑标题，一个 `price-lockup`，一个 `temperature-control`，商家+作者行，以及一个 `button-primary` 底部带有评论/分享/收藏图标

**`sidebar-card`** — 优惠券/新闻/讨论卡片
- 与 `deal-card` 相同的白色边框 `{rounded.md}` 金属感，位于右侧栏

**`timestamp-pill`** — “已发布前……” 标记
- `{colors.canvas}` 填充，`{colors.body}` `{typography.caption}`，`{rounded.md}`，固定在卡片右上角

### 输入与表单

**`search-pill`** — 头部搜索框
- `{colors.surface}` 胶囊形按钮位于 `{rounded.full}`，`{colors.hairline}` 边框，`{colors.body}` 占位符在 `{typography.body}`，左侧为放大镜图标

**`text-input`**
- `{colors.surface}` 输入框，`{colors.ink}` 文字，海军蓝半透明边框，完全圆角 `{rounded.full}`，内边距 `9px 35px`

**`email-input`**
- `{colors.surface}` 输入框位于 `{rounded.md}`（与胶囊搜索框呈方形角对齐），内边距 `9px 16px`

### 导航

**`nav-bar`**
- `{colors.surface}` 条带带 `{colors.hairline}` 底部分隔线：mydealz 蛙形Logo，`button-outline-neutral` “Menü”，`search-pill`，“Deal-Alarm anlegen” 和 “Einloggen” 文字链接，`button-outline-green` “+ Beitrag”；下方为分类条（Kategorien, Gutscheine, Freebies, Deals, Diskussionen, Club）

**`footer`**
- `{colors.surface}` 位于 `{colors.hairline}` 顶部分隔线之上；链接列（Firma, Community, Rechtliches）在 `{colors.body}`，绿色链接，社交圈图标，App Store 标志，以及一个 `country-selector`

**`country-selector`**
- `{colors.surface}` `{rounded.md}` 下拉菜单，含旗帜+标签，`{colors.hairline}` 边框

### 标志性组件

**`temperature-control`** — 品牌的核心组件
- 完全圆角的 `{rounded.full}` 胶囊：`temperature-down` 冷蓝色（`{colors.cold}`）向下箭头，优惠商品温度读数为热红色（`{colors.hot}`），以及一个 `temperature-up` 热红色向上箭头 —— 用户价格投票可视化

**`temperature-up`** / **`temperature-down`** — 投票箭头
- 上升在 `{colors.hot}`，下降在 `{colors.cold}`，两者均在 `{typography.ui}`

**`price-lockup`** — 优惠商品的编号
- `{colors.primary}` 绿色当前价格在 `{typography.heading-lg}`，划去的 `{colors.muted}` 原价，以及一个 `discount-badge`

**`discount-badge`** — 优惠金额
- `{colors.discount-surface}` 青柠色胶囊，`{colors.green-strong}` 标签在 `{typography.ui}`，`{rounded.sm}`，`4px 8px`

**`badge-neutral-subtle`** / **`badge-filled`** — 状态标签
- 轻微：白色 / 黑色 / `{rounded.md}`。填充：`{colors.canvas}` 填充，`{colors.body}` 文字，`{rounded.sm}` 带白色描边

**`premium-badge`** — 高亮内容标记
- `{colors.premium}` 紫色标签置于 `{colors.surface}`，`{rounded.sm}`

**`warning-badge`** — 过期 / 警告状态
- `{colors.warning-surface}` 浅黄色胶囊形，`{colors.warning-text}` 橄榄棕色标签，`{rounded.sm}`

**`avatar`** — 作者 / 社区
- 圆形 (`{rounded.circle}`) 放置在 `{colors.canvas}` 上，带白色环形描边

### 示例（示意性）

> 套件镜像演示界面。这些并非品牌原生组件——每个 `ex-*` 条目均引用上述品牌基础元素，因此每个示例界面均由本规范塑造，而非模板默认值。

**`ex-pricing-tier`** — 默认定价层级卡片。复用功能卡片的边框样式，搭配品牌 canvas-soft 界面底色。
- 属性：`backgroundColor`, `textColor`, `borderColor`, `rounded`, `padding`

**`ex-pricing-tier-featured`** — 精选/突出层级 —— 极性反转的界面（浅色模式下为深色填充+浅色文字，深色模式下为浅色填充+深色文字）。
- 属性：`backgroundColor`, `textColor`, `rounded`, `padding`

**`ex-product-selector`** — 包含内容摘要卡片 —— 针对 SaaS / B2B 领域重新使用（并非实际的产品图集）。
- 属性：`backgroundColor`, `rounded`, `padding`

**`ex-cart-drawer`** — 订阅摘要 —— 针对 SaaS / B2B 领域重新使用（按附加项列出行项，非实际购物车）。
- 属性：`backgroundColor`, `rounded`, `padding`, `item-divider`

**`ex-app-shell-row`** — 应用外壳示例中的侧边栏导航行。激活状态使用品牌主色作为指示。
- 属性：`backgroundColor`, `activeIndicator`, `rounded`, `padding`

**`ex-data-table-cell`** — 默认数据表格的表头与表体边框样式。表头使用等宽大写标题字体；正文使用 body-sm 字体。
- 属性：`headerBackground`, `headerTypography`, `bodyTypography`, `cellPadding`, `rowBorder`

**`ex-auth-form-card`** — 登录/注册卡片。复用功能卡片的边框样式，内部嵌入文本输入组件。
- 属性：`backgroundColor`, `rounded`, `padding`

**`ex-modal-card`** — 模态对话框界面 — 与功能卡片相同的边框样式，带有提升的阴影。
- 属性：`backgroundColor`, `rounded`, `padding`

**`ex-empty-state-card`** — 空状态插图框架。
- 属性：`backgroundColor`, `rounded`, `padding`, `captionTypography`

**`ex-toast`** — 提示通知界面 — 功能卡片形状 + 中等阴影。
- 属性：`backgroundColor`, `rounded`, `padding`, `typography`

## 设计建议与禁忌

> **中文导读**　应用到折扣社区时，保持“灰底绿标折扣信息流”的视觉层次。用于奢侈品展示前，先复核信息密度与主操作的可见性。

### 做
- 保留 `{colors.primary}` 绿色用于操作和价格——它是连接内容流的唯一主线。
- 保持 `temperature-control` 的配对完整：`{colors.cold}` 下方，`{colors.hot}` 上方，以及温度——这是品牌的标志性特征。
- 将每个按钮、芯片、搜索框以及温度控制均设为 `{rounded.full}` 胶囊形；保持内容卡片为 `{rounded.md}`。
- 将节省金额置于绿色价格旁的 `{colors.discount-surface}` 青金徽章中。
- 字体保持 Averta CY 500 / 700；所有价格和温度均使用粗体。
- 用 `{colors.hairline}` 边框和 `{colors.canvas}` 栏间距分隔卡片，而非使用厚重阴影。

### 不做
- 不要将价格或主操作元素的颜色偏离 `{colors.primary}` 绿色。
- 不要拆分温度配对或更改投票箭头颜色——冷为蓝色，热为红色，始终如一。
- 不在静止状态的食谱卡片上添加阴影；软 4–12px 阴影仅用于抬升的元素。
- 不使用第三或第四种字重——系统仅支持 500 和 700。
- 不让 `{colors.warm}` 橙色或 `{colors.premium}` 紫色演变为装饰性使用；它们是功能状态色。
- 不将胶囊形按钮做方形处理——完全圆润的 `{rounded.full}` 按钮是品牌的形状签名。

## 设计词元原值

```yaml
---
version: alpha
name: mydealz Analysis
description: An analysis of mydealz's design language — a high-density German deals-community system built on a confident brand green, where a stacked white-card feed carries thousands of deals and every card wears the signature hot/cold temperature control that turns pricing into a crowd vote. Fully-round 540px pill buttons, Averta CY at two weights, cool-gray page canvas, and a compact red/blue/orange status vocabulary keep the information-dense feed scannable and playful at once.

colors:
  primary: "#30a83c"
  on-primary: "#ffffff"
  green-strong: "#197e25"
  discount-surface: "#defde4"
  hot: "#ce1736"
  cold: "#034eb1"
  warm: "#fb6001"
  premium: "#7457dd"
  canvas: "#f3f5f7"
  surface: "#ffffff"
  ink: "#000000"
  body: "#6b6d70"
  muted: "#a7a9ac"
  hairline: "#dfe1e4"
  warning-surface: "#faf9ca"
  warning-text: "#9f5c0c"

typography:
  display:
    fontFamily: Averta CY
    fontSize: 48px
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: 0
  heading-lg:
    fontFamily: Averta CY
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: 0
  heading:
    fontFamily: Averta CY
    fontSize: 20px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: 0
  lead:
    fontFamily: Averta CY
    fontSize: 18px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  body:
    fontFamily: Averta CY
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0
  ui:
    fontFamily: Averta CY
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: 0
  caption:
    fontFamily: Averta CY
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.3
    letterSpacing: 0
  micro:
    fontFamily: Averta CY
    fontSize: 10px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: 0
  mono:
    fontFamily: monospace
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0

rounded:
  xs: 2px
  sm: 4px
  md: 8px
  full: 540px
  circle: 9999px

spacing:
  xxs: 2px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  xxl: 40px

components:
  nav-bar:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.ui}"
    borderColor: "{colors.hairline}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.ui}"
    rounded: "{rounded.full}"
    padding: "0px 14px"
  button-outline-green:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.primary}"
    typography: "{typography.ui}"
    rounded: "{rounded.full}"
    padding: "0px 14px"
    borderColor: "{colors.primary}"
  button-outline-neutral:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.ui}"
    rounded: "{rounded.full}"
    padding: "0px 12px"
    borderColor: "{colors.hairline}"
  button-muted:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.body}"
    typography: "{typography.ui}"
    rounded: "{rounded.full}"
    padding: "0px 14px"
    borderColor: "{colors.hairline}"
  button-tag:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: "0px 4px"
  search-pill:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.body}"
    typography: "{typography.body}"
    rounded: "{rounded.full}"
    borderColor: "{colors.hairline}"
  deal-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.md}"
    padding: "16px"
  temperature-control:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.hot}"
    typography: "{typography.ui}"
    rounded: "{rounded.full}"
    borderColor: "{colors.hairline}"
  temperature-up:
    textColor: "{colors.hot}"
    typography: "{typography.ui}"
  temperature-down:
    textColor: "{colors.cold}"
    typography: "{typography.ui}"
  price-lockup:
    textColor: "{colors.primary}"
    typography: "{typography.heading-lg}"
  discount-badge:
    backgroundColor: "{colors.discount-surface}"
    textColor: "{colors.green-strong}"
    typography: "{typography.ui}"
    rounded: "{rounded.sm}"
    padding: "4px 8px"
  badge-neutral-subtle:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: "0px 4px"
  badge-filled:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    padding: "4px 8px"
    borderColor: "{colors.surface}"
  premium-badge:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.premium}"
    typography: "{typography.ui}"
    rounded: "{rounded.sm}"
  warning-badge:
    backgroundColor: "{colors.warning-surface}"
    textColor: "{colors.warning-text}"
    typography: "{typography.ui}"
    rounded: "{rounded.sm}"
    padding: "4px 8px"
  text-input:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.full}"
    padding: "9px 35px"
  email-input:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: "9px 16px"
  timestamp-pill:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.caption}"
    rounded: "{rounded.md}"
  sidebar-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.md}"
    padding: "16px"
  avatar:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.circle}"
    borderColor: "{colors.surface}"
  country-selector:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    borderColor: "{colors.hairline}"
  footer:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.body}"
    borderColor: "{colors.hairline}"

  # ─── Examples (illustrative) — kit-mirror surfaces ───
  ex-pricing-tier:
    description: "Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface."
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.md}"
    padding: "{spacing.lg}"
  ex-pricing-tier-featured:
    description: "Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode)."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
    padding: "{spacing.lg}"
  ex-product-selector:
    description: "What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery)."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.md}"
    padding: "{spacing.lg}"
  ex-cart-drawer:
    description: "Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart)."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.md}"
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
    rounded: "{rounded.md}"
    padding: "{spacing.lg}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as feature-card with elevated shadow."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.md}"
    padding: "{spacing.lg}"
  ex-empty-state-card:
    description: "Empty-state illustration frame."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
    captionTypography: "{typography.body}"
  ex-toast:
    description: "Toast notification surface — feature-card shape + medium shadow."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm} {spacing.md}"
    typography: "{typography.body}"

---
```
