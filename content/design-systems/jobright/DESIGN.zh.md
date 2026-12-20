# Jobright · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　薄荷绿突出匹配分数，黑色胶囊承载主要动作。职位信息沿同一左边界排列。

Jobright 是一个 AI 求职平台的营销网站，其设计充满初创公司的活力。系统以单一的电光绿作为主色调 —— 春意薄荷绿（`{colors.primary}` — #00f0a0）—— 与清晰的黑色（`{colors.ink}`）和白色（`{colors.canvas}`）形成对比。标志性设计是浅薄荷色的横带区域（`{colors.canvas-mint}` — #ecffe0），该区域承载了页面大部分内容：首屏主视觉、功能区块、常见问题和结尾的 CTA 均位于这一柔和的绿色背景上，其间以全黑横带作为滚动职位列表和突出用户评价的分隔。

字体系统采用粗壮且略显紧凑的 Titillium Web（`{typography.display}`）用于大而自信的标题，搭配简洁的 Inter（`{typography.body-md}`）用于界面元素和正文内容。标题尺寸大且字重强；正文保持轻盈且易读。整体风格亲切且充满活力，而非企业化 —— 圆润的产品预览卡片、emoji 强调元素以及充足的留白使其更具亲和力。

CTA 系统基于高对比度的胶囊按钮构建。主要操作使用一个**黑色胶囊按钮**（`{colors.ink}` 填充，白色标签），圆角为大 28px；品牌标志性强调按钮为一个**薄荷绿胶囊按钮**（`{colors.primary}` 填充，黑色标签，细黑边框），圆角为更圆润的 36px。产品特性通过白色样张卡片展示，具有明显的 40px 非对称圆角，悬浮在薄荷色条带上。层级效果轻盈——仅使用极细的线条或极柔和的阴影，绝不使用厚重的模糊效果。

**关键特性：**
- 一个鲜明的电感色系：春季薄荷色 `{colors.primary}` 主导品牌标识、链接、标志性绿色胶囊按钮以及所有重点元素——始终以黑白色背景为对比，坚定使用。
- 浅薄荷色节段条带（`{colors.canvas-mint}`）承载页面节奏，交替出现于白色与全黑条带之间。
- 双胶囊按钮系统：黑色胶囊按钮（`{rounded.lg}`）用于主要 CTA，薄荷绿色胶囊按钮（`{rounded.pill}`）用于标志性强调操作。
- 勇敢的 Titillium Web 显示字体（`{typography.display}`）搭配轻盈简洁的 Inter 正文字体（`{typography.body-lg}`）——自信的标题，安静的正文。
- 圆角产品样张卡片，具有独特 40px 非对称圆角（`{rounded.card}`），悬浮在薄荷色条带上，用于展示 AI 功能。
- 首屏主视觉节奏：青柠主视觉 → 青柠数据展示 → 白色职位中心 → 黑色滚动动态条 → 交替出现的青柠功能区块 → 白色用户评价 → 黑色重点引述 → 青柠常见问题 → 青柠主操作按钮 → 白色页脚。

## 配色

> **中文导读**　先看主色 `#00f0a0`，再对照以下色值在背景、文字和操作中的分工。`primary`（#00f0a0）、`on-primary`（#000000）、`ink`（#000000）、`on-dark`（#ffffff）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#00f0a0` | `主要操作` |
| `on-primary` | `#000000` | `对应背景上的前景色` |
| `ink` | `#000000` | `文字与图形` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `canvas` | `#ffffff` | `画布` |
| `canvas-mint` | `#ecffe0` | `画布` |
| `muted` | `#86909c` | `次要信息` |
| `hairline` | `#e5e7eb` | `细边线` |
| `surface-soft` | `#f2f4f5` | `界面表面` |

分析页面：首页、职位推荐页、企业页、关于我们页、TNT页面。五页配色系统一致 —— 严格控制的青柠/黑色/白色体系。

### 品牌与强调色
- **春青柠** (`{colors.primary}` — #00f0a0)：品牌的唯一高亮主色。用于品牌标志、链接、标志性绿色胶囊按钮、评分高亮部分以及行内强调。
- **主色背景** (`{colors.on-primary}` — #000000)：青柠绿色按钮上叠加的黑色标签，深色文字在青柠背景下呈现最强视觉冲击力。

### 界面底色
- **画布** (`{colors.canvas}` — #ffffff)：默认页面和卡片的背景色。
- **浅青柠画布** (`{colors.canvas-mint}` — #ecffe0)：淡春青柠色带，承载首屏、功能区块、常见问题及主操作按钮等区域 —— 系统中的主要界面底色。
- **柔和底色** (`{colors.surface-soft}` — #f2f4f5)：浅灰色用于内嵌面板和输入框的填充。
- **细线边框** (`{colors.hairline}` — #e5e7eb)：1px 卡片和分隔线的边框。

### 文字
- **墨色** (`{colors.ink}` — #000000)：标题、正文内容，以及所有黑色胶囊按钮和深色区块的填充色。
- **灰度色** (`{colors.muted}` — #86909c): 次级文本、标题说明和页脚链接。
- **深色背景上** (`{colors.on-dark}` — #ffffff): 黑色滚动条和评价带上的文本。

## 字体排版

> **中文导读**　标题样张使用 `Titillium Web`，字号 `80px`，字重 `700`，行高 `1.05`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display` | `Titillium Web` | `80px` | `700` | `1.05` | `-1px` |
| `heading-1` | `Titillium Web` | `60px` | `700` | `1.1` | `-0.5px` |
| `heading-2` | `Titillium Web` | `48px` | `700` | `1.15` | `0` |
| `heading-3` | `Titillium Web` | `38px` | `700` | `1.2` | `0` |
| `heading-4` | `Titillium Web` | `32px` | `600` | `1.25` | `0` |
| `body-lg` | `Inter` | `18px` | `300` | `1.6` | `0` |
| `body-md` | `Inter` | `16px` | `500` | `1.6` | `0` |
| `body-sm` | `Inter` | `14px` | `500` | `1.5` | `0` |
| `button` | `Inter` | `16px` | `600` | `1` | `0` |
| `nav-link` | `Inter` | `14px` | `600` | `1.4` | `0` |
| `caption` | `Inter` | `13px` | `500` | `1.4` | `0` |

### 字体族
两个家庭负责工作。**Titillium Web** — 一种粗壮、略微紧凑的人体无衬线字体 — 承载所有展示标题和板块标题，赋予页面自信而充满活力的语气。**Inter** 负责所有正文内容、UI标签、按钮和说明文字，使密集内容保持清晰易读。厚重紧凑的标题与轻盈空旷的正文之间的对比，是该系统的核心排版张力。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display}` | 80px | 700 | 1.05 | -1px | 最大首屏主视觉/板块标题（Titillium Web）|
| `{typography.heading-1}` | 60px | 700 | 1.1 | -0.5px | 主板块标题（Titillium Web）|
| `{typography.heading-2}` | 48px | 700 | 1.15 | 0 | 特色带标题（Titillium Web）|
| `{typography.heading-3}` | 38px | 700 | 1.2 | 0 | 数据数值、副标题（Titillium Web）|
| `{typography.heading-4}` | 32px | 600 | 1.25 | 0 | 卡片标题、引言（Titillium Web）|
| `{typography.body-lg}` | 18px | 300 | 1.6 | 0 | 引言段落（Inter轻量）|
| `{typography.body-md}` | 16px | 500 | 1.6 | 0 | 默认正文（Inter）|
| `{typography.body-sm}` | 14px | 500 | 1.5 | 0 | 密集正文、滚动条、页脚（Inter）|
| `{typography.button}` | 16px | 600 | 1 | 0 | 按钮标签（Inter）|
| `{typography.nav-link}` | 14px | 600 | 1.4 | 0 | 顶部导航链接（Inter）|
| `{typography.caption}` | 13px | 500 | 1.4 | 0 | 细则说明、元数据（Inter）|

### 排版原则
标题大、粗重且紧凑，以增强可信度；正文保持轻盈（Inter 300）且留有充足空间。这种搭配让营销标题响亮突出，而产品详情则保持低调且易于浏览。

### 关于字体替代方案
Titillium Web 和 Inter 都是开源的 Google 字体，可直接使用。若需降级，Titillium Web 会降级为紧凑无衬线字体（例如 "Arial Narrow"、system-ui），Inter 降级为 Helvetica/Arial，且不调整度量值。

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
| `xxl` | `48px` |
| `section` | `96px` |

### 间距系统
- **基础单位**：8px。
- **令牌（前言部分）**：`{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 24px · `{spacing.xl}` 32px · `{spacing.xxl}` 48px · `{spacing.section}` 96px。
- 特性卡片间距为 `{spacing.lg}`；全宽区块间距为 `{spacing.section}`；大型主胶囊按钮采用宽 `{spacing.sm} {spacing.section}` 内边距。

### 网格与容器
内容居中于一个约 ~1200px 的容器内（在宽屏 1600→575px 的断点层级中占主导）。特性区块以两列行形式呈现——一侧为文案加 CTA，另一侧为产品示意图卡片，页面向下交替切换两侧，在窄屏上坍缩为堆叠的单列。评价内容以 3 列以上显示；页脚的求职搜索栏以单行水平控件形式呈现。

### 空白空间设计哲学
空白空间充裕且以色带为驱动。页面通过交替的全宽色带分组内容——营销部分使用浅薄荷色，中性内容使用白色，ticker 和推荐语使用全黑——并配备充足的垂直内边距，使高能量的文本不会显得拥挤。

### 响应式策略

#### 断点
| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 576px | 单列布局；导航变为汉堡菜单；功能行堆叠；胶囊形按钮全宽显示 |
| 平板 | 576–991px | 两列功能行向堆叠收缩；评价内容下移至 1–2 位置 |
| 台式机 | 992–1199px | 多列网格结构保持不变；栏间距收紧 |
| 桌面端 | ≥ 1200px | 完整布局；居中显示 ~1200px 列；色带全屏覆盖 |

#### 触摸目标
主要色 (`{component.button-primary}`) 和绿色 (`{component.button-green}`) 胶囊形按钮具有充足的内边距，确保 ≥44px 的触控高度舒适。导航在 768px 以下收缩为汉堡菜单，同时保留黑色“立即加入”胶囊形按钮。

#### 压缩策略
顶部导航在 768px 以下收缩为汉堡菜单，保留黑色 CTA 胶囊形按钮。两列功能行采用图片在下、文案在上的布局；3 及以上宽度的评价网格重新排列至 1–2 位置；底部求职搜索栏包裹其下拉控件。全宽的浅薄荷色和黑色色带在所有宽度下均保持全屏覆盖。

#### 图片行为
产品 Mockup 图片置于圆角白色卡片中（`{rounded.card}` / `{rounded.md}`），悬停在青色条带上，带有柔和阴影。首屏以一个圆角视频卡片为主视觉。头像和得分环为圆形（`{rounded.full}`）。图片在页面折叠处懒加载；工作列表滚动为持续的滚动条。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 — 平面 | 1px `{colors.hairline}` 边框或无 | 条带、列表行、输入框 |
| 1 — 薄边线 | `rgba(0,0,0,0.5)` 0px 0px 0px 0.5px 内嵌边框 | 有边框的芯片和轮廓控件 |
| 2 — 轻浮 | 微弱的投影阴影 | 产品 Mockup 卡片悬浮在青色条带上 |

层级刻意保持轻盈——设计依赖于色带对比和圆角卡片形状，而非厚重阴影。深度来自 Mockup 卡片从青色条带中升起，以及全黑条带在页面中的突出。

### 装饰性深度
不存在渐变系统；深度基于条带与卡片结构。活泼的强调元素——表情符号、粉色心形、手绘插画标记——增加轻量纹理，滚动的黑色工作列表在静态部分之间带来基于运动的深度。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`sm`（12px）、`md`（16px）、`lg`（24px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `sm` | `12px` |
| `md` | `16px` |
| `lg` | `24px` |
| `xl` | `28px` |
| `pill-nav` | `18px` |
| `pill` | `36px` |
| `card` | `40px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.sm}` | 12px | 方形深色按钮、小型芯片、输入框 |
| `{rounded.md}` | 16px | 卡片、标签列表、视频卡片 |
| `{rounded.lg}` | 24px | 评价与内容卡片 |
| `{rounded.lg}` | 28px | 主色黑色主操作胶囊按钮（大尺寸）|
| `{rounded.pill-nav}` | 18px | 紧凑型导航胶囊按钮|
| `{rounded.pill}` | 36px | 标志性的青绿色胶囊按钮|
| `{rounded.card}` | 40px | 产品示意图特征卡片（非对称 0/40/40 角）|
| `{rounded.full}` | 9999px | 头像、得分环、底部搜索栏|

### 摄影几何
产品效果图置于带有 16–40px 圆角的白色卡片中（`{rounded.md}` / `{rounded.card}`），通常包含一个非对称的锐角，以形成独特轮廓。头像和圆形评分环均为完全圆形（`{rounded.full}`）。首屏视频为一个圆角卡片（`{rounded.md}`）。

## 组件与状态

> **中文导读**　以 `nav-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“按技能匹配职位”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `nav-bar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.nav-link} · 内边距 {spacing.md}` |
| `button-primary` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.xl} · 内边距 {spacing.sm} {spacing.section}` |
| `button-primary-sm` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 排版 {typography.nav-link} · 圆角 {rounded.pill-nav} · 内边距 {spacing.xxs} {spacing.md}` |
| `button-green` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 边框色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 {spacing.sm} {spacing.xxl}` |
| `button-dark-square` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.sm} · 内边距 {spacing.sm} {spacing.md}` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-md} · 圆角 {rounded.none} · 内边距 {spacing.sm} {spacing.md}` |
| `hero` | `背景色 {colors.canvas-mint} · 文字色 {colors.ink} · 排版 {typography.display} · 内边距 {spacing.section}` |
| `video-card` | `背景色 {colors.canvas} · 边框色 {colors.ink} · 圆角 {rounded.md}` |
| `stat-item` | `背景色 {colors.canvas-mint} · 文字色 {colors.ink} · 排版 {typography.heading-3}` |
| `job-ticker` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 排版 {typography.body-sm} · 内边距 {spacing.md}` |
| `feature-band` | `背景色 {colors.canvas-mint} · 文字色 {colors.ink} · 排版 {typography.heading-2} · 内边距 {spacing.section}` |
| `feature-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.card} · 内边距 {spacing.lg}` |
| `score-ring` | `背景色 {colors.canvas} · 文字色 {colors.primary} · 排版 {typography.heading-4} · 圆角 {rounded.full} · size 64px` |
| `testimonial-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `testimonial-band-dark` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 排版 {typography.heading-4} · 内边距 {spacing.section}` |
| `faq-item` | `背景色 {colors.canvas-mint} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.md}` |
| `cta-band` | `背景色 {colors.canvas-mint} · 文字色 {colors.ink} · 排版 {typography.heading-2} · 内边距 {spacing.section}` |
| `job-search-bar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-sm} · 圆角 {rounded.full} · 内边距 {spacing.xs} {spacing.md}` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.muted} · 排版 {typography.body-sm} · 内边距 {spacing.section}` |
| `ex-pricing-tier` | `description Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface. · 背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `ex-pricing-tier-featured` | `description Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode). · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `ex-product-selector` | `description What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery). · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `ex-cart-drawer` | `description Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart). · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.lg} · item-divider {colors.hairline}` |
| `ex-app-shell-row` | `description Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.sm} · 内边距 {spacing.sm} {spacing.md}` |
| `ex-data-table-cell` | `description Default data-table th + td chrome. Header uses caption eyebrow typography; body uses body-sm. · headerBackground {colors.canvas} · 表头排版 {typography.caption} · 正文排版 {typography.body-sm} · cellPadding {spacing.sm} {spacing.md} · rowBorder {colors.hairline}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside. · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as feature-card with elevated shadow. · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `ex-empty-state-card` | `description Empty-state illustration frame. · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · 图注排版 {typography.body-md}` |
| `ex-toast` | `description Toast notification surface — feature-card shape + medium shadow. · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.sm} {spacing.md} · 排版 {typography.body-sm}` |

### 按钮

**`button-primary`** — 大型黑色胶囊型 CTA（“免费试用”、“找到我的匹配”、“开始自动填充”）
- 背景 `{colors.ink}`，白色标签 `{colors.on-dark}`，字体 `{typography.button}`，圆角 `{rounded.lg}`，宽边距 `{spacing.sm} {spacing.section}`

**`button-primary-sm`** — 紧凑的黑色导航胶囊按钮（“立即加入”）
- 背景 `{colors.ink}`，白色标签 `{colors.on-dark}`，字体 `{typography.nav-link}`，圆角 `{rounded.pill-nav}`，内边距 `{spacing.xxs} {spacing.md}`。

**`button-green`** — 具有标志性的青绿色胶囊按钮（结尾 CTA 上的“免费试用”）
- 背景 `{colors.primary}`，黑色标签 `{colors.on-primary}`，1px 黑色边框 `{colors.ink}`，字体 `{typography.button}`，圆角 `{rounded.pill}`，内边距 `{spacing.sm} {spacing.xxl}`。

**`button-dark-square`** — 一个更方正的黑色功能按钮
- 背景 `{colors.ink}`，白标 `{colors.on-dark}`，文字 `{typography.button}`，圆角 `{rounded.sm}`，内边距 `{spacing.sm} {spacing.md}`

### 卡片与容器

**`feature-card`** — 白色产品示意图卡片，展示一个AI功能
- 背景 `{colors.canvas}`，文字 `{typography.body-md}`，圆角 `{rounded.card}`（40px，其中一个角为不规则锐角），内边距 `{spacing.lg}`，悬浮在青色条带之上，带有柔和阴影

**`video-card`** — 首屏圆角视频框
- 背景 `{colors.canvas}`，1px `{colors.ink}` 边框，圆角 `{rounded.md}`

**`testimonial-card`** — 用户喜爱语录卡片
- 背景 `{colors.canvas}`，1px `{colors.hairline}` 边框，圆角 `{rounded.lg}`，内边距 `{spacing.lg}`，包含头像、姓名和引言

**`score-ring`** — 圆形 AI 匹配评分指示器
- 白色界面底色 `{colors.canvas}`，青绿色强调色 `{colors.primary}` 在 `{typography.heading-4}`，圆角 `{rounded.full}`，尺寸 64px。

### 输入与表单

**`text-input`** — 搜索与表单字段
- 背景 `{colors.canvas}`，1px `{colors.hairline}` 边框，文字 `{colors.ink}`，字体类型 `{typography.body-md}`，圆角 `{rounded.sm}`，内边距 `{spacing.sm} {spacing.md}`。

**`job-search-bar`** — 页脚求职控制行
- 白色胶囊形 `{colors.canvas}`，1px `{colors.hairline}` 边框，圆角 `{rounded.full}`，内边距 `{spacing.xs} {spacing.md}`，包含工作模式 / 位置 / 体验选择控件以及一个提交按钮。

### 导航

**`nav-bar`** — 顶部导航（桌面端）
- 背景 `{colors.canvas}`，`{colors.ink}` `{typography.nav-link}` 链接，内边距 `{spacing.md}`。Logo 左对齐，链接组居中，“登录”加上一个持久的黑色 `{component.button-primary-sm}` “立即加入”胶囊形按钮靠右。在 768px 处折叠为汉堡菜单。

**`footer`** — 网站页脚
- 背景 `{colors.canvas}`，灰化 `{colors.muted}` 链接在 `{typography.body-sm}`，内边距 `{spacing.section}`。多列链接组，Logo，社交图标，以及上方的 `{component.job-search-bar}`。

### 标志性组件

**`hero`** — 浅 mint 色首屏带
- 背景 `{colors.canvas-mint}`，黑色显示标题 `{typography.display}`，内边距 `{spacing.section}`，带有圆角 `{component.video-card}` 和黑色 `{component.button-primary}`。

**`stat-item`** — 一个信任数据指标（2、000、000 用户，80%，首选之选）
- 在铸造带 `{colors.canvas-mint}` 上，大号黑色数字 `{typography.heading-3}` 上方配以说明文字，带有小线条图标。

**`job-ticker`** — 滚动的黑色职位列表横幅
- 全宽黑色带 `{colors.ink}`，白色文字 `{colors.on-dark}` 使用 `{typography.body-sm}`，内边距 `{spacing.md}`，持续滚动职位名称和铸造 Jobright 标记。

**`feature-band`** — 铸造清洗页面上的 AI 功能模块
- 背景 `{colors.canvas-mint}`，黑色标题 `{typography.heading-2}`，内边距 `{spacing.section}`；文案 + 一侧黑色 `{component.button-primary}`，另一侧 `{component.feature-card}` 模拟图。

**`testimonial-band-dark`** — 精选黑色用户评价带
- 背景 `{colors.ink}`，白色引文 `{colors.on-dark}` 使用 `{typography.heading-4}`，内边距 `{spacing.section}`，带有作者头像和头衔。

**`faq-item`** — 一个问答折叠行
- 在铸造带 `{colors.canvas-mint}` 上，1px `{colors.hairline}` 分隔线，问题 `{colors.ink}` 使用 `{typography.body-md}`，内边距 `{spacing.md}`，带有加号/展开切换按钮。

**`cta-band`** — 结尾“让 Jobright 带你前往……”带
- 背景 `{colors.canvas-mint}`，黑色标题 `{typography.heading-2}`，内边距 `{spacing.section}`，带有 `{component.button-green}` 和手绘插图。

### 示例（示意性）

> 自动推导的套件镜像演示界面 (`scripts/derive-examples-block.mjs`)。每个 `ex-*` 条目引用品牌原生组件，以便下游消费者 (`/preview-design`, `/generate-kit`) 一致地重新包装相同的 10 界面。`TO_FILL` 标记表示缺失的组件 —— 在 LLM 判断阶段解决。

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

> **中文导读**　应用到职位匹配时，保持“薄荷绿黑色胶囊风”的视觉层次。用于档案目录前，先复核信息密度与主操作的可见性。

### 做
- 保留 `{colors.primary}` 用于 logo、链接、签名绿色胶囊，以及亮点——品牌唯一的电光强调色。
- 在浅薄荷色条带（`{colors.canvas-mint}`）上保持节律，交替使用白色和全黑色条带。
- 使用黑色胶囊按钮（`{rounded.lg}`）作为主要操作按钮，使用薄荷绿色胶囊按钮（`{rounded.pill}`）作为唯一标志性强调操作。
- 重weight Titillium Web 大标题（`{typography.display}`）搭配轻weight Inter 正文（`{typography.body-lg}`），形成自信却沉稳的层级关系。
- 将产品示意图卡片（`{rounded.card}`）悬浮在浅薄荷色条带上的柔和阴影中，以展示AI功能。
- 保持按钮为胶囊形状且高对比度——黑色配薄荷色或白色配黑色。

### 不做
- 不引入产品UI标签/评分色系（Ant风格柔和色）作为品牌元素——营销系统仅使用薄荷色、黑色和白色。
- 不将主要操作按钮默认填充为`{colors.primary}`绿色——日常主要操作按钮为黑色胶囊按钮；绿色仅为单一强调胶囊按钮。
- 不将正文使用Titillium Web或标题使用Inter——显示/UI字体角色已固定。
- 不在卡片上使用厚重阴影——层级效果仅为细线或极轻柔的浮起感。
- 不使薄荷色条带变冷或偏蓝——该区域的色彩基调为温暖的春日薄荷色`{colors.canvas-mint}`。
- 不要让胶囊按钮或mockup卡片呈现方形——带有圆角的胶囊按钮 + 40px 卡片轮廓是友好感的核心。

## 设计词元原值

```yaml
---
version: alpha
name: Jobright Analysis
description: An analysis of Jobright's design language — an AI job-hunting platform built on an energetic spring-mint green against black and white, with pale-mint section bands carrying the page rhythm. Bold condensed Titillium Web display headings pair with a clean Inter UI, and the CTA system runs on high-contrast pill buttons — black pills for primary actions, a mint-green pill for the signature accent. Rounded product-mockup cards, a scrolling black job ticker, and generous whitespace give it a friendly, high-energy startup feel.

colors:
  primary: "#00f0a0"
  on-primary: "#000000"
  ink: "#000000"
  on-dark: "#ffffff"
  canvas: "#ffffff"
  canvas-mint: "#ecffe0"
  muted: "#86909c"
  hairline: "#e5e7eb"
  surface-soft: "#f2f4f5"

typography:
  display:
    fontFamily: Titillium Web
    fontSize: 80px
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: -1px
  heading-1:
    fontFamily: Titillium Web
    fontSize: 60px
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: -0.5px
  heading-2:
    fontFamily: Titillium Web
    fontSize: 48px
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: 0
  heading-3:
    fontFamily: Titillium Web
    fontSize: 38px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: 0
  heading-4:
    fontFamily: Titillium Web
    fontSize: 32px
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: 0
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 300
    lineHeight: 1.6
    letterSpacing: 0
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.6
    letterSpacing: 0
  body-sm:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0
  button:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1
    letterSpacing: 0
  nav-link:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  caption:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0

rounded:
  none: 0px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 28px
  pill-nav: 18px
  pill: 36px
  card: 40px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  xxl: 48px
  section: 96px

components:
  nav-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.nav-link}"
    padding: "{spacing.md}"
  button-primary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.xl}"
    padding: "{spacing.sm} {spacing.section}"
  button-primary-sm:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    typography: "{typography.nav-link}"
    rounded: "{rounded.pill-nav}"
    padding: "{spacing.xxs} {spacing.md}"
  button-green:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    borderColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: "{spacing.sm} {spacing.xxl}"
  button-dark-square:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    padding: "{spacing.sm} {spacing.md}"
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"
    padding: "{spacing.sm} {spacing.md}"
  hero:
    backgroundColor: "{colors.canvas-mint}"
    textColor: "{colors.ink}"
    typography: "{typography.display}"
    padding: "{spacing.section}"
  video-card:
    backgroundColor: "{colors.canvas}"
    borderColor: "{colors.ink}"
    rounded: "{rounded.md}"
  stat-item:
    backgroundColor: "{colors.canvas-mint}"
    textColor: "{colors.ink}"
    typography: "{typography.heading-3}"
  job-ticker:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm}"
    padding: "{spacing.md}"
  feature-band:
    backgroundColor: "{colors.canvas-mint}"
    textColor: "{colors.ink}"
    typography: "{typography.heading-2}"
    padding: "{spacing.section}"
  feature-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.card}"
    padding: "{spacing.lg}"
  score-ring:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.heading-4}"
    rounded: "{rounded.full}"
    size: 64px
  testimonial-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  testimonial-band-dark:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    typography: "{typography.heading-4}"
    padding: "{spacing.section}"
  faq-item:
    backgroundColor: "{colors.canvas-mint}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.md}"
  cta-band:
    backgroundColor: "{colors.canvas-mint}"
    textColor: "{colors.ink}"
    typography: "{typography.heading-2}"
    padding: "{spacing.section}"
  job-search-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.full}"
    padding: "{spacing.xs} {spacing.md}"
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.muted}"
    typography: "{typography.body-sm}"
    padding: "{spacing.section}"

  # ─── Examples (illustrative) — auto-derived; resolve any TO_FILL markers below ───
  ex-pricing-tier:
    description: "Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface."
    backgroundColor: "{colors.canvas}"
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
    description: "What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery)."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  ex-cart-drawer:
    description: "Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart)."
    backgroundColor: "{colors.canvas}"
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
    description: "Default data-table th + td chrome. Header uses caption eyebrow typography; body uses body-sm."
    headerBackground: "{colors.canvas}"
    headerTypography: "{typography.caption}"
    bodyTypography: "{typography.body-sm}"
    cellPadding: "{spacing.sm} {spacing.md}"
    rowBorder: "{colors.hairline}"
  ex-auth-form-card:
    description: "Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as feature-card with elevated shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  ex-empty-state-card:
    description: "Empty-state illustration frame."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
    captionTypography: "{typography.body-md}"
  ex-toast:
    description: "Toast notification surface — feature-card shape + medium shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.sm} {spacing.md}"
    typography: "{typography.body-sm}"

---
```
