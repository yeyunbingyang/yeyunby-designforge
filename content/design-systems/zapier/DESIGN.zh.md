# Zapier · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　用橙色连接暖白底上的流程卡片。每步只展示一个触发器或动作，方便检查数据流向。

Zapier 是最早的“连接你的应用”工作流自动化平台——而当前的营销界面呈现出自信成熟的气质。品牌采用暖奶油色背景 `{colors.canvas}` (`#fffefb`) 与深咖啡色墨迹 `{colors.ink}` (`#201515`) 相搭配，并辅以一个饱和的橙色 `{colors.primary}` (`#ff4f00`) 主操作按钮。中性色中的温暖感——略微偏奶油而非纯白——是品牌的温度信号。

字体承担着第二重声音。专有 `Degular Display` 字体族在首屏主视觉中采用 500 字重。品牌其余部分（子标题、正文、按钮、标题栏）均使用 `Inter`。这种双面搭配呈现出“品牌为突出时刻配备了专属字体，其余场景则采用实用型字体”的感觉——低调而不张扬。

卡片统一采用 `{rounded.md}` 12 px 圆角。按钮共享相同的 12 px 圆角——并非胶囊形，也非方形。品牌在友好圆润与技术方形之间，刻意保持中立位置。

**关键特性：**
- 一个主操作按钮颜色 `{colors.primary}` (`#ff4f00`) — 饱和橙色。品牌的转化标志性配色。
- 暖奶油背景 `{colors.canvas}` (`#fffefb`) — 不是纯白。温度就是品牌的声音。
- 深咖啡色墨迹 `{colors.ink}` (`#201515`) — 不是纯黑。温暖感延伸至文字中。
- 非公开的 Degular 显示字体用于首屏主视觉，Inter 用于其余场景。双面系统。
- `{rounded.md}` 12 px 用于按钮和卡片 — 品牌的中等圆角特征。
- 一种柔和的米色/咖啡中性色梯度 — `{colors.canvas-soft}` (`#f8f4f0`), `{colors.mute}` (`#c5c0b1`), `{colors.body-mid}` (`#939084`), `{colors.body}` (`#605d52`) — 每一种中性色都带有温暖感，没有冷灰色。

## 配色

> **中文导读**　先看主色 `#ff4f00`，再对照以下色值在背景、文字和操作中的分工。`primary`（#ff4f00）、`on-primary`（#fffefb）、`ink`（#201515）、`ink-soft`（#2f2a26）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#ff4f00` | `主要操作` |
| `on-primary` | `#fffefb` | `对应背景上的前景色` |
| `ink` | `#201515` | `文字与图形` |
| `ink-soft` | `#2f2a26` | `文字与图形` |
| `ink-mid` | `#36342e` | `文字与图形` |
| `body` | `#605d52` | `正文` |
| `body-mid` | `#939084` | `正文` |
| `mute` | `#c5c0b1` | `专用色，参照下文` |
| `canvas` | `#fffefb` | `画布` |
| `canvas-soft` | `#f8f4f0` | `画布` |

### 品牌与强调色
- **Zapier橙色** (`{colors.primary}` — `#ff4f00`)：唯一的品牌强调色。每一个主要操作按钮，每一个转化目标。饱和的橙色就是品牌本身。

### 界面底色
- **画布** (`{colors.canvas}` — `#fffefb`): 温暖的米白色页面背景。
- **Canvas Soft** (`{colors.canvas-soft}` — `#f8f4f0`): 奶油色调的柔和底面，用于卡片/内嵌区域。

### 文字
- **Ink** (`{colors.ink}` — `#201515`): 深咖啡色——所有标题和主要文本。
- **Ink Soft** (`{colors.ink-soft}` — `#2f2a26`): 接近黑色，带有棕色的暖意。
- **Ink Mid** (`{colors.ink-mid}` — `#36342e`): 中等强调级别的文本。
- **Body** (`{colors.body}` — `#605d52`): 默认正文文本颜色。
- **正文中等** (`{colors.body-mid}` — `#939084`): 次级正文/元数据。
- **静音** (`{colors.mute}` — `#c5c0b1`): 最低优先级文本——细小印刷、低强调的标题。

### 语义色
品牌在营销页面上不单独定义语义色系。状态/验证提示借用了 Ink 与橙色层级的组合。

## 字体排版

> **中文导读**　标题样张使用 `Degular Display, Inter, system-ui, -apple-system, sans-serif`，字号 `56px`，字重 `500`，行高 `56px`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `Degular Display, Inter, system-ui, -apple-system, sans-serif` | `56px` | `500` | `56px` | `未指定` |
| `display-lg` | `Degular Display, Inter, system-ui, sans-serif` | `48px` | `500` | `48px` | `未指定` |
| `display-md` | `Degular Display, Inter, system-ui, sans-serif` | `32px` | `500` | `36px` | `1px` |
| `display-sub-lg` | `Inter, system-ui, sans-serif` | `48px` | `500` | `49.92px` | `未指定` |
| `display-sub-md` | `Inter, system-ui, sans-serif` | `32px` | `400` | `40px` | `未指定` |
| `display-sub-sm` | `Inter, system-ui, sans-serif` | `24px` | `600` | `30px` | `-0.6px` |
| `display-xs` | `Inter, system-ui, sans-serif` | `20px` | `700` | `25px` | `-0.5px` |
| `body-lg` | `Inter, system-ui, sans-serif` | `20px` | `400` | `30px` | `-0.2px` |
| `body-md` | `Inter, system-ui, sans-serif` | `18px` | `400` | `27px` | `未指定` |
| `body-md-strong` | `Inter, system-ui, sans-serif` | `18px` | `600` | `27px` | `未指定` |
| `body-sm` | `Inter, system-ui, sans-serif` | `16px` | `400` | `24px` | `未指定` |
| `body-sm-strong` | `Inter, system-ui, sans-serif` | `16px` | `600` | `24px` | `未指定` |
| `caption` | `Inter, system-ui, sans-serif` | `14px` | `400` | `21px` | `未指定` |
| `eyebrow-uppercase` | `Degular Display, Inter, system-ui, sans-serif` | `14px` | `500` | `14px` | `1px` |
| `button-md` | `Inter, system-ui, sans-serif` | `18px` | `600` | `27px` | `未指定` |
| `button-sm` | `Inter, system-ui, sans-serif` | `14.4px` | `700` | `14.4px` | `0.144px` |

### 字体族
两种字体构成系统层级：
1. **Degular Display** — 专有几何风格无衬线字体，用于首屏主标题，字重 500。品牌的排版标志。
2. **Inter** — 用于次级显示、正文、链接、按钮和眉线。字重 400 / 500 / 600 / 700 均有。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 56px | 500 | 56px | 0 | 首屏主标题（Degular Display）。|
| `{typography.display-lg}` | 48px | 500 | 48px | 0 | 次级主标题（Degular Display）。|
| `{typography.display-md}` | 32px | 500 | 36px | 1px | 段落显示（Degular Display，正字距）。|
| `{typography.display-sub-lg}` | 48px | 500 | 49.92px | 0 | Inter 渲染的次级显示。|
| `{typography.display-sub-md}` | 32px | 400 | 40px | 0 | Inter 次级显示。|
| `{typography.display-sub-sm}` | 24px | 600 | 30px | -0.6px | 卡片标题（Inter，中粗）。|
| `{typography.display-xs}` | 20px | 700 | 25px | -0.5px | 行内显示的小标题。|
| `{typography.body-lg}` | 20px | 400 | 30px | -0.2px | 引言段落。|
| `{typography.body-md}` | 18px | 400 | 27px | 0 | 默认正文。|
| `{typography.body-md-strong}` | 18px | 600 | 27px | 0 | 加粗行内正文。|
| `{typography.body-sm}` | 16px | 400 | 24px | 0 | 次要正文。|
| `{typography.body-sm-strong}` | 16px | 600 | 24px | 0 | 加粗副标题。|
| `{typography.caption}` | 14px | 400 | 21px | 0 | 细体说明文字。|
| `{typography.eyebrow-uppercase}` | 14px | 500 | 14px | 1px | 大写眉线（Degular Display，正字距）。|
| `{typography.button-md}` | 18px | 600 | 27px | 0 | 主操作按钮文字。|
| `{typography.button-sm}` | 14.4px | 700 | 14.4px | 0.144px | 小按钮文字。|

### 排版原则
- **主视觉使用 Degular Display 500，其余场景使用 Inter。** 严格的角色分离。
- **Degular 字眉采用正向字距** — `1 px` 在 14 px 处是品牌的标志性标签样式。
- **标题采用句子大小写。** 品牌从不将显示字号大写。

### 关于字体替代方案
Degular Display 为品牌专有。开源替代方案：
- **显示字体** — *Inter* 字重 500 在主视觉尺寸下最接近。*Mona Sans* 字重 500 是更柔和的替代方案。
- **副显示 + 正文** — *Inter* 是品牌的实际第二字体。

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
| `2xl` | `32px` |
| `3xl` | `48px` |
| `4xl` | `64px` |

### 间距系统
- **基础单位**：4 px。
- **设计 token**：`{spacing.xxs}` 2 px · `{spacing.xs}` 4 px · `{spacing.sm}` 8 px · `{spacing.md}` 12 px · `{spacing.lg}` 16 px · `{spacing.xl}` 24 px · `{spacing.2xl}` 32 px · `{spacing.3xl}` 48 px · `{spacing.4xl}` 64 px。
- **节段内边距**：带状区域使用 `{spacing.4xl}` 64 px 的上/下间距。
- **卡片内部**：卡片内边距为 `{spacing.xl}` 24 px。

### 网格与容器
- 营销容器宽度为 ~1280 px；居中对齐，使用栏间距。
- 主视觉：在桌面端分割（标题在左，插图在右）；在移动端堆叠。
- 价格层级网格：在桌面端为 3 / 4 及以上。

### 响应式策略

#### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 768px | 主视觉堆叠；网格 1 及以上；汉堡菜单导航。|
| 平板 | 768–1023px | 2 列网格。 |
| 桌面端 | ≥ 1024px | 完整网格；主视觉分割。|

#### 触摸目标
按钮高度约为 ~48 px（垂直内边距 12 + 行高 27）。符合 WCAG AAA 标准。

#### 图片行为
品牌使用 zaps / 工作流的示意 SVG 图片以及产品截图，嵌入 `{rounded.md}` 边框的卡片中。摄影极少使用。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 级别 0 — 平面 | 无阴影，无边框。| 主视觉的默认样式。|
| 等级 1 — 薄边 | 1 px 实线 `{colors.ink}` 边框。| 价格层级卡片金属感，轮廓按钮。|
| 等级 2 — 软卡片 | `{colors.canvas-soft}` 米色填充 against `{colors.canvas}` 页面。| 默认内容卡片 — 底色对比体现层级。|

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`sm`（6px）、`md`（12px）、`pill`（9999px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `sm` | `6px` |
| `md` | `12px` |
| `pill` | `9999px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 全屏带状区域。|
| `{rounded.sm}` | 6px | 行内胶囊，表单输入。|
| `{rounded.md}` | 12px | 品牌标准按钮 + 卡片圆角。|
| `{rounded.pill}` | 9999px | 状态胶囊，徽章。|
| `{rounded.full}` | 9999px | 圆形图标容器。|

## 组件与状态

> **中文导读**　以 `nav-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“连接触发条件与动作”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `nav-bar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 内边距 {spacing.md} {spacing.xl}` |
| `nav-link` | `文字色 {colors.ink} · 排版 {typography.body-sm}` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 {spacing.md} {spacing.xl}` |
| `button-secondary` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 {spacing.md} {spacing.xl}` |
| `button-tertiary` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 {spacing.md} {spacing.xl}` |
| `button-text` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-sm} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.lg}` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 {spacing.md} {spacing.lg}` |
| `card-content` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.xl}` |
| `card-feature-cream` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.xl}` |
| `card-feature-dark` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.xl}` |
| `pricing-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.xl}` |
| `pricing-card-featured` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.xl}` |
| `hero-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-xl} · 内边距 {spacing.4xl} {spacing.xl}` |
| `hero-band-dark` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.display-xl} · 内边距 {spacing.4xl} {spacing.xl}` |
| `content-band-cream` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.display-lg} · 内边距 {spacing.4xl} {spacing.xl}` |
| `content-band-light` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-lg} · 内边距 {spacing.4xl} {spacing.xl}` |
| `eyebrow-uppercase` | `文字色 {colors.ink} · 排版 {typography.eyebrow-uppercase}` |
| `badge-pill` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.pill} · 内边距 {spacing.xs} {spacing.md}` |
| `footer` | `背景色 {colors.ink} · 文字色 {colors.canvas-soft} · 排版 {typography.body-sm} · 内边距 {spacing.3xl} {spacing.xl}` |
| `ex-pricing-tier` | `description Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface. · 背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 边框色 {colors.mute} · 圆角 {rounded.md} · 内边距 {spacing.xl}` |
| `ex-pricing-tier-featured` | `description Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode). · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.md} · 内边距 {spacing.xl}` |
| `ex-product-selector` | `description What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery). · 背景色 {colors.canvas-soft} · 圆角 {rounded.md} · 内边距 {spacing.xl}` |
| `ex-cart-drawer` | `description Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart). · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.xl} · item-divider {colors.mute}` |
| `ex-app-shell-row` | `description Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.sm} · 内边距 {spacing.md} {spacing.lg}` |
| `ex-data-table-cell` | `description Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm. · headerBackground {colors.canvas-soft} · 表头排版 {typography.caption} · 正文排版 {typography.body-sm} · cellPadding {spacing.md} {spacing.lg} · rowBorder {colors.mute}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside. · 背景色 {colors.canvas-soft} · 圆角 {rounded.md} · 内边距 {spacing.xl}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as feature-card with elevated shadow. · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.xl}` |
| `ex-empty-state-card` | `description Empty-state illustration frame. · 背景色 {colors.canvas-soft} · 圆角 {rounded.md} · 内边距 {spacing.3xl} · 图注排版 {typography.body-md}` |
| `ex-toast` | `description Toast notification surface — feature-card shape + medium shadow. · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.md} {spacing.lg} · 排版 {typography.body-sm}` |

### 按钮

**`button-primary`** — 橙色的主操作按钮。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`（暖白色），标签 `{typography.button-md}`，内边距 `{spacing.md} {spacing.xl}`，形状 `{rounded.md}` 12 px。

**`button-secondary`** — 深咖啡墨色的主操作按钮。
- 背景 `{colors.ink}`，文字 `{colors.on-primary}`，相同字体 / 内边距 / 形状。

**`button-tertiary`** — 边框型操作按钮。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线 `{colors.ink}` 边框，相同字体/内边距/形状。

**`button-text`** — 仅文本型操作按钮，用于卡片 / 导航内部。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，正文使用 `{typography.button-sm}`，内边距 `{spacing.sm} {spacing.lg}`，形状 `{rounded.md}`。

### 卡片与容器

**`card-content`** — 默认的米色内容卡片。
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，内边距 `{spacing.xl}`，形状 `{rounded.md}`。

**`card-feature-cream`** — 乳白色特色卡片。
- 与 `card-content` 相同的铬色。承载标题 + 正文 + 图示。

**`card-feature-dark`** — 极性反转的深咖啡色卡片。
- 背景 `{colors.ink}`，文字 `{colors.on-primary}`，内边距 `{spacing.xl}`，形状 `{rounded.md}`。

**`pricing-card`** — 默认定价层级卡片。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线 `{colors.ink}` 边框，内边距 `{spacing.xl}`，形状 `{rounded.md}`。

**`pricing-card-featured`** — 极性反转的特色定价层级。
- 背景 `{colors.ink}`，文字 `{colors.on-primary}`，相同形状 / 内边距。

### 输入与表单

**`text-input`** — 标准文本输入框。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线 `{colors.ink}` 边框，正文使用 `{typography.body-md}`，内边距 `{spacing.md} {spacing.lg}`，形状 `{rounded.sm}` 6 px。

### 导航

**`nav-bar`** — 固定在顶部的导航栏。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.md} {spacing.xl}`

**`nav-link`** — 导航栏内的链接项。
- 文字 `{colors.ink}`，使用字体 `{typography.body-sm}`。

**`footer`** — 深咖啡色页脚。
- 背景 `{colors.ink}`，文字 `{colors.canvas-soft}`，内边距 `{spacing.3xl} {spacing.xl}`。正文使用 `{typography.body-sm}`。

### 标志性组件

**`hero-band`** — 奶白色首屏带。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.4xl} {spacing.xl}`。标题使用 `{typography.display-xl}`（Degular Display 56 px / 500）。

**`hero-band-dark`** — 极性反转的深咖啡色首屏。
- 背景 `{colors.ink}`，文字 `{colors.on-primary}`，相同缩放比例。

**`content-band-cream`** — 随首屏之后的奶白色内容带。
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，内边距 `{spacing.4xl} {spacing.xl}`。章节标题使用 `{typography.display-lg}`。

**`content-band-light`** — 白色内容带。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，相同内边距 / 缩放比例。

**`eyebrow-uppercase`** — 首屏标题上方的小 UPPERCASE Degular 字眉。
- 文字 `{colors.ink}`，使用 `{typography.eyebrow-uppercase}` 字体（14 px / 500 / `1 px` 字距）。

**`badge-pill`** — 元数据/标签的 inline 胶囊按钮。
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，正文使用 `{typography.body-sm}`，内边距 `{spacing.xs} {spacing.md}`，形状 `{rounded.pill}`。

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

> **中文导读**　应用到自动化流程时，保持“暖白亮橙流程插画”的视觉层次。用于正式财报前，先复核信息密度与主操作的可见性。

### 做
- 保留 `{colors.primary}` Zapier 橙色用于所有主操作按钮。饱和橙色是转化的关键标志。
- 保持画布温暖 — `{colors.canvas}` `#fffefb` 奶油色，而非纯白色。温度是品牌调性。
- 首屏标题使用 `{typography.display-xl}` Degular Display 字重 500，句式大小写，不使用大写。
- 将 Degular Display（首屏、字眉）与 Inter（其余内容）搭配使用。两种字体，两种角色。
- 按钮和卡片使用 `{rounded.md}` 12 px。中间圆角是品牌的标志性设计。
- 橙色主操作按钮搭配奶油背景上的深墨文字 — 三元素节奏是品牌完整的转化叙事。

### 不做
- 不将奶油画布替换为纯白色。温暖感是品牌特征。
- 不使用纯黑色文字。`#201515` 中的咖啡色温暖贯穿所有文字颜色。
- 不将主操作按钮设计为胶囊形。品牌的按钮是 12 px 圆角矩形。
- 不引入第二个色彩强调。橙色 + 奶油色 + 咖啡色是整个配色方案。
- 不要将 Degular Display 替换为一种冷色调的几何无衬线字体（例如通用的 Helvetica）——品牌专属的无衬线字体具有温暖的比例，而替代字体无法体现这一点。

## 设计词元原值

```yaml
---
version: alpha
name: Zapier-Inspired-design-analysis
description: An inspired interpretation of Zapier's design language — a workflow-automation platform whose surface combines warm-cream neutrals (`#fffefb` canvas, `#f8f4f0` soft cream) with deep coffee ink (`#201515`) and a single saturated orange CTA accent (`#ff4f00`); typography pairs the proprietary Degular Display family at hero scale with Inter for sub-displays and body, giving the brand a confident-warm rather than cool-tech voice.

colors:
  primary: "#ff4f00"
  on-primary: "#fffefb"
  ink: "#201515"
  ink-soft: "#2f2a26"
  ink-mid: "#36342e"
  body: "#605d52"
  body-mid: "#939084"
  mute: "#c5c0b1"
  canvas: "#fffefb"
  canvas-soft: "#f8f4f0"

typography:
  display-xl:
    fontFamily: Degular Display, Inter, system-ui, -apple-system, sans-serif
    fontSize: 56px
    fontWeight: 500
    lineHeight: 56px
  display-lg:
    fontFamily: Degular Display, Inter, system-ui, sans-serif
    fontSize: 48px
    fontWeight: 500
    lineHeight: 48px
  display-md:
    fontFamily: Degular Display, Inter, system-ui, sans-serif
    fontSize: 32px
    fontWeight: 500
    lineHeight: 36px
    letterSpacing: 1px
  display-sub-lg:
    fontFamily: Inter, system-ui, sans-serif
    fontSize: 48px
    fontWeight: 500
    lineHeight: 49.92px
  display-sub-md:
    fontFamily: Inter, system-ui, sans-serif
    fontSize: 32px
    fontWeight: 400
    lineHeight: 40px
  display-sub-sm:
    fontFamily: Inter, system-ui, sans-serif
    fontSize: 24px
    fontWeight: 600
    lineHeight: 30px
    letterSpacing: -0.6px
  display-xs:
    fontFamily: Inter, system-ui, sans-serif
    fontSize: 20px
    fontWeight: 700
    lineHeight: 25px
    letterSpacing: -0.5px
  body-lg:
    fontFamily: Inter, system-ui, sans-serif
    fontSize: 20px
    fontWeight: 400
    lineHeight: 30px
    letterSpacing: -0.2px
  body-md:
    fontFamily: Inter, system-ui, sans-serif
    fontSize: 18px
    fontWeight: 400
    lineHeight: 27px
  body-md-strong:
    fontFamily: Inter, system-ui, sans-serif
    fontSize: 18px
    fontWeight: 600
    lineHeight: 27px
  body-sm:
    fontFamily: Inter, system-ui, sans-serif
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  body-sm-strong:
    fontFamily: Inter, system-ui, sans-serif
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  caption:
    fontFamily: Inter, system-ui, sans-serif
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  eyebrow-uppercase:
    fontFamily: Degular Display, Inter, system-ui, sans-serif
    fontSize: 14px
    fontWeight: 500
    lineHeight: 14px
    letterSpacing: 1px
  button-md:
    fontFamily: Inter, system-ui, sans-serif
    fontSize: 18px
    fontWeight: 600
    lineHeight: 27px
  button-sm:
    fontFamily: Inter, system-ui, sans-serif
    fontSize: 14.4px
    fontWeight: 700
    lineHeight: 14.4px
    letterSpacing: 0.144px

rounded:
  none: 0px
  sm: 6px
  md: 12px
  pill: 9999px
  full: 9999px

spacing:
  xxs: 2px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  2xl: 32px
  3xl: 48px
  4xl: 64px

components:
  nav-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    padding: "{spacing.md} {spacing.xl}"
  nav-link:
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.md} {spacing.xl}"
  button-secondary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.md} {spacing.xl}"
  button-tertiary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.md} {spacing.xl}"
  button-text:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-sm}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm} {spacing.lg}"
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md} {spacing.lg}"
  card-content:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
  card-feature-cream:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
  card-feature-dark:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
  pricing-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
  pricing-card-featured:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
  hero-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-xl}"
    padding: "{spacing.4xl} {spacing.xl}"
  hero-band-dark:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.display-xl}"
    padding: "{spacing.4xl} {spacing.xl}"
  content-band-cream:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.display-lg}"
    padding: "{spacing.4xl} {spacing.xl}"
  content-band-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-lg}"
    padding: "{spacing.4xl} {spacing.xl}"
  eyebrow-uppercase:
    textColor: "{colors.ink}"
    typography: "{typography.eyebrow-uppercase}"
  badge-pill:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.pill}"
    padding: "{spacing.xs} {spacing.md}"
  footer:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.canvas-soft}"
    typography: "{typography.body-sm}"
    padding: "{spacing.3xl} {spacing.xl}"

  # ─── Examples (illustrative) — auto-derived; resolve any TO_FILL markers below ───
  ex-pricing-tier:
    description: "Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface."
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    borderColor: "{colors.mute}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
  ex-pricing-tier-featured:
    description: "Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode)."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
  ex-product-selector:
    description: "What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery)."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
  ex-cart-drawer:
    description: "Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart)."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
    item-divider: "{colors.mute}"
  ex-app-shell-row:
    description: "Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator."
    backgroundColor: "{colors.canvas}"
    activeIndicator: "{colors.primary}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md} {spacing.lg}"
  ex-data-table-cell:
    description: "Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm."
    headerBackground: "{colors.canvas-soft}"
    headerTypography: "{typography.caption}"
    bodyTypography: "{typography.body-sm}"
    cellPadding: "{spacing.md} {spacing.lg}"
    rowBorder: "{colors.mute}"
  ex-auth-form-card:
    description: "Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as feature-card with elevated shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
  ex-empty-state-card:
    description: "Empty-state illustration frame."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.md}"
    padding: "{spacing.3xl}"
    captionTypography: "{typography.body-md}"
  ex-toast:
    description: "Toast notification surface — feature-card shape + medium shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.md} {spacing.lg}"
    typography: "{typography.body-sm}"

---
```
