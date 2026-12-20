# 1win · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　用炭灰面板容纳密集数字，荧光绿只点亮正在追踪的比分。

1win 是一个基于加密货币的赌场和体育博彩平台，几乎完全采用近黑色画布 (`{colors.canvas}` — #141415)，一种扁平且略带冷色调的深色背景，让成千上万的生动游戏缩略图得以凸显。内容周围的铬色设计刻意保持低调：深灰色表面 (`{colors.surface}` — #2e3035)，微弱的半透明细线，以及浅米色文字 (`{colors.ink}` — #f0f2f5)。在这样的克制基调下，两种行动色承载了全部的交互元素——“注册”主操作按钮及所有主要确认操作均采用鲜明的绿色 (`{colors.primary}` — #00b24b)，而“登录”、链接、“显示更多”胶囊按钮、激活标签和投注高亮则使用电蓝色 (`{colors.secondary}` — #0075ff)。

布局是高密度产品界面，而非营销页面。左侧固定图标轨道用于分类导航；主列是一系列横向滚动轨道的堆叠——“热门游戏”、“老虎机”、“原创内容”、游戏提供商——每个轨道均为全屏填充、色彩鲜明的 `game-tile` 图标缩略图。促销福利以渐变丰富的 `hero-banner` 卡片形式置于顶部，体育博彩部分则添加比赛行，配有 `bet-odds-button` 玩家筹码和右侧的 `betslip-panel`。字体采用 Inter，仅使用粗体字重（600 和 800）——即使是正文内容也采用半粗体——使密集的界面呈现出有力、类似应用的自信感，而非编辑风格的沉稳。

色彩纪律是正确理解该品牌的关键：屏幕上充满的鲜艳紫色、红色、琥珀色和紫色均存在于游戏画面和促销卡片插图内部——它们是内容本身，而非装饰元素。整个系统以单色深灰为基础，仅包含两个强调色：绿色代表“进行中/获胜/注册”，蓝色代表“次要操作/导航/实时状态”。所有结构元素均基于深色背景层级和这两个强调色构建。

**关键特性：**
- 近黑色 `{colors.canvas}` 基础色，搭配扁平 `{colors.surface}` 卡片/方块层级——深度来自表面色差和微弱 `{colors.hairline}` 边框，而非厚重阴影。
- 双信号操作系统：绿色 `{colors.primary}` 用于主操作按钮（注册、确认），蓝色 `{colors.secondary}` 用于次级操作、链接以及实时/下注高亮。
- Inter 字体仅在粗体字重 (600 / 800) 使用——即使 `{typography.body}` 也是中等粗体，使密集的界面更具应用级冲击力。
- 内容导向的游戏轨道——全屏填充 `game-tile` 视觉元素提供全部饱和度；周围边框保持单色深色。
- 胶囊形态用于徽章和状态 (`{rounded.full}`)，按钮上采用适度 `{rounded.lg}`–`{rounded.xl}`，在卡片、促销卡和面板上使用 `{rounded.card}` (16px)。
- 左侧图标 `sidebar-rail` 加密集的横向滚动轨道定义外壳，更接近原生应用而非网站。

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

> 分析页面：首页、促销页、下注页、会员俱乐部。

### 品牌与强调色
- **行动绿色** (`{colors.primary}` — #00b24b)：主操作色——“注册”CTA、主要确认操作、下注单提交下注、区域强调图标。品牌“行动/胜利”的信号。
- **电蓝色** (`{colors.secondary}` — #0075ff)：次级操作色——“登录”、文本链接、“更多”胶囊、激活标签、徽章以及实时/下注高亮。
- **主色** (`{colors.on-primary}` — #ffffff): 白色文字/图标置于绿色和蓝色填充背景上。

### 界面底色
- **画布** (`{colors.canvas}` — #141415): 页面背景以及导航栏和 `sidebar-rail` — 一种接近黑色的平实色。
- **界面底色** (`{colors.surface}` — #2e3035): 卡片、游戏方块、促销卡片、下注面板、功能按钮和输入框 —— 单一的抬升级深色层级。
- **细线** (`{colors.hairline}` — #2d2f33): 微弱的 1px 分隔线/卡片边框，一种半透明的冷灰色边缘，可与画布和界面底色形成对比。

### 文字
- **墨色** (`{colors.ink}` — #f0f2f5): 主要文本、品牌标识和标题 —— 一种柔和的浅白色。
- **中性色** (`{colors.muted}` — #9aa1b1): 次级标签、非激活导航图标、页脚文本。
- **极淡** (`{colors.faint}` — #53575f): 三级/占位文本和禁用标签。
- **黑色** (`{colors.black}` — #000000): 在最亮的强调色填充和浅色促销背景上使用的高对比度文本。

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

### 字体族
整个系统采用 **Inter** (`Inter, sans-serif`)，仅在粗重字重时使用 —— **600 (粗体)** 和 **800 (超粗体)**。没有常规字重的正文文本；即使是连续文本也采用粗体，这赋予了数据密集型界面鲜明、原生应用般的质感。标题和附加数字使用 800；所有功能性内容使用 600。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display}` | 33px | 800 | 1.1 | 0 | 首屏主视觉 / 页面标题（附加数据，"促销"）|
| `{typography.heading}` | 20px | 800 | 1.2 | 0 | 区域标题 + 卡片标题|
| `{typography.title}` | 16px | 600 | 1.3 | 0 | 游戏标题，行表头，轮廓胶囊形按钮|
| `{typography.body}` | 14px | 600 | 1.4 | 0 | 默认正文，按钮标签|
| `{typography.ui}` | 13px | 600 | 1.3 | 0 | 行内 UI 文本，赔率，元数据|
| `{typography.caption}` | 12px | 600 | 1.3 | 0 | 标签，芯片，微标签|

### 排版原则
层级靠字号和 600↔800 的字重差建立，不使用细体与常规体的对比。较高的最低字重使小号界面文字在繁复的深色背景上依旧清晰，也契合博彩场景的强烈动感。

### 关于字体替代方案
Inter 是 Google 开源字体，无需替换。若需备用字体，任何 grotesque 字体具备强粗体（例如 Manrope、Geist）可保留重字特征；正文保持 600+ 以维持应用级密度。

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

### 间距系统
- **基础单位**：8px。
- **令牌（前置内容）**：`{spacing.xxs}` 2px · `{spacing.xs}` 4px · `{spacing.sm}` 8px · `{spacing.md}` 12px · `{spacing.lg}` 16px · `{spacing.xl}` 20px · `{spacing.xxl}` 24px · `{spacing.xxxl}` 32px
- 控件间距紧凑 — `{spacing.sm}`×`{spacing.md}` (8×12px) 是重复出现的按钮内边距；卡片和面板使用 `{spacing.lg}`–`{spacing.xxl}` (16–24px) 内部间距。

### 网格与容器
封装是一个固定左侧图标 `sidebar-rail` 加上一个流动的内容列。发现页使用水平滚动轨道（轮播）的 `game-tile` 小图，而非包裹式网格；促销页采用 2 列卡片网格，体育博彩页则使用全宽比赛行，并配有固定在右侧的 `betslip-panel`。

### 空白空间设计哲学
密度是关键——方块紧密排列，以最大化可视游戏数量，深色画布本身即作为轨道之间的分隔。标注轨道之间的垂直间距较小；方块与画布之间的亮度差异，加上一个微弱的 `{colors.hairline}`，构成了主要结构。

### 响应式策略

#### 断点
| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 768px | 左侧轨道收缩为底部/汉堡菜单；轨道缩短；下注单变为底部弹出面板 |
| 平板 | 768–1023px | 轨道压缩；每轨道方块数量减少；保留 2 列促销网格 |
| 台式机 | 1024–1439px | 全长轨道 + 多方块轨道 |
| 桌面端 | ≥ 1440px（最多 1920px）| 最宽的轨道 + 持续存在的下注单面板 |

#### 触摸目标
按钮采用 `{spacing.sm}`×`{spacing.md}` 内边距，胶囊形按钮具有舒适的触控尺寸；绿色 `button-primary` 是最大的、优先级最高的触控区域。在密集轨道上目标尺寸应达到 44×44px。

#### 压缩策略
左侧 `sidebar-rail` 首先收起（变为汉堡菜单或底部栏）。分类标签条和 `bet-odds-button` 行变为水平滚动而非换行。游戏轨道在所有宽度下保持轮播行为，只是显示更少的卡片。`betslip-panel` 在桌面端向右 dock，移动端变为底部弹出面板。

#### 图片行为
游戏缩略图在 `{rounded.card}` 角落处全屏显示（无内部内边距），在竖向倾斜和正方形比例下；画面内容提供全部色彩。推广卡片在 `{colors.ink}` 标题后呈现边缘到边缘的摄影图。卡片在轨道滚动进入视口时懒加载，`{colors.surface}` 卡片颜色作为占位符。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

深度主要为明暗对比——采用平面两阶表面层级，而非分层阴影。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 | `{colors.canvas}` 平面 | 页面背景、导航栏、侧边栏轨道 |
| 1 | `{colors.surface}` + `{colors.hairline}` 边框 | 卡片、卡片、推广卡片、下注单、按钮、输入框 |
| 浮动 | `{colors.surface}` + 软性 `rgba(0,0,0,0.4)` 阴影 | 弹窗、下拉菜单、被提升至内容上方的 docked 下注单 |

### 装饰性深度
品牌的视觉丰富性来源于游戏和促销插画（径向渐变奖励横幅、手绘方块）叠加在扁平深色画布上，而非UI阴影。选中/激活状态使用绿色或蓝色强调色作为类似发光的突出效果，而非层级变化。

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

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 4px | 小型芯片，内部元素 |
| `{rounded.sm}` | 6px | 紧凑卡片，小型媒体 |
| `{rounded.md}` | 8px | 输入框，赔率按钮，中等元素 |
| `{rounded.lg}` | 10px | 主按钮 / 次要按钮 / 鬼按钮 |
| `{rounded.xl}` | 12px | 工具按钮 |
| `{rounded.card}` | 16px | 游戏方块，促销卡片，首屏横幅，面板 |
| `{rounded.full}` | 999px | 胶囊形元素，徽章，头像，圆形控件 |

### 摄影几何
游戏插画在 `{rounded.card}` (16px) 处裁剪并完整填充于方块内部。促销卡片采用相同的 16px 边框，且图像覆盖边缘至边缘。头像、状态徽章和提供商芯片使用 `{rounded.full}`。没有超出游戏/促销内容的裸露摄影——结构性的金属色保持几何化和扁平化。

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

> **未记录悬停状态。** 每个规范仅包含默认状态和激活/按下状态。变体作为独立的 `components:` 条目存在。

### 按钮

**`button-primary`** — 绿色“注册”/ 主确认CTA，是最具可视性的控件。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体 `{typography.body}`，圆角 `{rounded.lg}`，内边距 `{spacing.sm}` `{spacing.md}`（8×12px）

**`button-secondary`** — 蓝色的“登录”/次要操作按钮，以及“显示更多”的胶囊按钮。
- 背景 `{colors.secondary}`，文字 `{colors.on-primary}`，类型 `{typography.body}`，圆角 `{rounded.lg}`，内边距 8×12px。

**`button-tertiary`** — 深灰色的辅助按钮（“更多活动”、“阅读更多”）。
- 背景 `{colors.surface}`，文字 `{colors.ink}`，类型 `{typography.body}`，圆角 `{rounded.xl}`，内边距 8×12px。

**`button-ghost`** — 在密集行中低优先级的灰色控件。
- 背景 `{colors.surface}`，文字 `{colors.ink}`，类型 `{typography.body}`，圆角 `{rounded.lg}`，内边距 `0` `{spacing.sm}`（0×8px）。

### 导航

**`top-nav`** — 固定的头部区域，包含 1win 标识、搜索框、余额，以及绿色的“注册”和蓝色的“登录”主操作按钮。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 8×16px，带有 `{colors.hairline}` 基础边框。

**`sidebar-rail`** — 固定的左侧图标轨道（赌场、体育项目、分类）。
- 背景 `{colors.canvas}`，图标 `{colors.muted}`，内边距 `{spacing.sm}`。激活项标记为 `{colors.primary}`。

### 输入与表单

**`text-input`** — 搜索框和下注单金额输入框。
- 背景 `{colors.surface}`，文字 `{colors.ink}`，占位符 `{colors.faint}`，边框 `{colors.hairline}`，类型 `{typography.body}`，圆角 `{rounded.md}`，内边距 8×12px。

**`bet-odds-button`** — 体育博彩匹配行中的赔率芯片。
- 背景 `{colors.surface}`，文字 `{colors.ink}`，类型 `{typography.ui}`，圆角 `{rounded.md}`，内边距 8×12px。选中状态高亮为 `{colors.secondary}`。

### 胶囊按钮与徽章

**`pill-badge`** — 固态蓝色状态/计数徽章。
- 背景 `{colors.secondary}`，文字 `{colors.on-primary}`，类型 `{typography.caption}`，圆角 `{rounded.full}`，内边距 `0` `{spacing.xs}`（0×4px）。

**`pill-outline`** — 带边框的筛选/分类胶囊形按钮。
- 文字 `{colors.ink}`，类型 `{typography.title}`，圆角 `{rounded.full}`，内边距 0×8px，带有 `{colors.hairline}` 边框。

### 卡片与容器

**`game-tile`** — 核心发现单元：全屏游戏缩略图。
- 背景 `{colors.surface}`（占位图），圆角 `{rounded.card}`。画面内容边缘填充，无内边距。

**`hero-banner`** — 顶部欢迎奖励/促销横幅。
- 背景 `{colors.surface}`，带有边缘到边缘的渐变图像，标题 `{colors.ink}` 为 `{typography.display}`，圆角 `{rounded.card}`，内边距 `{spacing.xxl}`。

**`promo-card`** — 促销页面卡片（全屏照片 + 标题 + 标签）。
- 背景 `{colors.surface}`，标题 `{colors.ink}`，圆角 `{rounded.card}`，内边距 `{spacing.lg}`。

**`feature-card`** — 通用深色内容卡片。
- 背景 `{colors.surface}`，文字 `{colors.ink}`，边框 `{colors.hairline}`，圆角 `{rounded.card}`，内边距 `{spacing.lg}`。

**`feature-card-elevated`** — 特性卡片悬浮于页面之上（浮起阴影），作为模态框/提示框的底色。
- 背景 `{colors.surface}`，文字 `{colors.ink}`，圆角 `{rounded.card}`，内边距 `{spacing.lg}`，软性 `rgba(0,0,0,0.4)` 阴影。

**`betslip-panel`** — 固定的体育博彩下注单/转盘面板。
- 背景 `{colors.surface}`，文字 `{colors.ink}`，圆角 `{rounded.card}`，内边距 `{spacing.lg}`。确认操作使用 `button-primary`。

**`footer`** — 首页页脚（支持、信息、分类列）。
- 背景 `{colors.canvas}`，文字 `{colors.muted}`，标题 `{colors.ink}`，内边距 `{spacing.xxl}`。

### 示例（示意性）

> 套件镜像演示界面。每个 `ex-*` 条目引用 1win 的原生品牌组件（`{colors.surface}`、`{colors.primary}`、`{rounded.card}`、间距层级），以便下游使用者一致地重新包装相同的 10 演示界面。这些并非提取的品牌组件。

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

> **中文导读**　应用到实时看板时，保持“炭灰荧绿密集面板”的视觉层次。用于长篇阅读前，先复核信息密度与主操作的可见性。

### 做
- 为一级操作（注册、确认、下注）保留 `{colors.primary}`（绿色），为二级操作（链接、实时/下注高亮）保留 `{colors.secondary}`（蓝色）。
- 通过界面层级（`{colors.canvas}` → `{colors.surface}`）和轻微的 `{colors.hairline}` 边框构建深度；避免使用厚重阴影。
- 所有标签使用 Inter 600+（`{typography.body}` / `{typography.caption}`）；标题和奖励数值使用 800 字重。
- 让游戏和促销视觉内容提供色彩——保持周围边框为单色深色。
- 按钮使用 `{rounded.lg}`–`{rounded.xl}`，卡片/面板使用 `{rounded.card}`（16px），胶囊形按钮和徽章使用 `{rounded.full}`。
- 将强调色填充与 `{colors.on-primary}`（白色）文字搭配，以确保可读性。

### 不做
- 不要将游戏方块或奖励横幅的渐变色（紫色、红色、紫色、琥珀色）推广到UI配色中——它们是内容，不是界面元素。
- 不要添加第三个结构化强调色；系统仅包含绿色和蓝色。
- 不要使用纯常规字重——这里没有Inter 400；正文使用粗体。
- 不要为游戏方块添加内边距—— artwork 完全填充 `{rounded.card}` 角落。
- 不要依赖投影阴影来表现层级；表面亮度的层级变化才是层级语言。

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
