# Supabase · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　用黑白明度区分编辑器和结果表。翠绿色只提示运行与成功状态。

Supabaze 的设计语言以清晰性为核心。营销界面置于 `{colors.canvas}`（纯白色）上，文字使用 `{colors.ink}`（`#171717` — 接近黑色，绝不使用纯黑色）。在整个系统中，唯一一致的色彩事件是 **翡翠绿主色**（`{colors.primary}` — `#3ecf8e`）—— 用于填充型 CTA、偶尔的强调点，以及标志中的标志性高亮色。其余部分均是经过校准的灰度梯度，从 `#ededed` 的极冷灰到 `#171717` 的墨黑，而细黑底白的字体承担了大部分视觉表现。

字体在展示层级使用 **Circular** 字体，粗细为 500，正文层级为 400。展示层级采用紧密的负字距（-1.92px，64px），将圆润的人体感字形凝聚成编辑密度。系统中无氛围渐变，无全屏摄影，无深色画布营销板块——品牌坚持使用白色。

产品本身在每页都以拼接的 UI 截图呈现：仪表盘表格、SQL 编辑器、查询构建器、日志流。这些截图是品牌的论据。它们被放置在 `{rounded.lg}` 12px 容器内，带有细微的 1px 发线，常以 2 列或浮于首屏上方的“堆叠面板”布局呈现。

**关键特性：**
- 单一翠绿主色 (`{colors.primary}` `#3ecf8e`) 作为唯一的色彩事件；其余部分均为单色。
- 白色画布营销版面，采用灰度层级从 `{colors.hairline-cool}` 到 `{colors.ink}`。
- 自定义的人体主义无衬线显示字体，字重为 500，负字间距为 -1.92px 到 -0.42px。
- 拼接的产品 UI 截图（仪表盘、SQL 编辑器、日志流）是主要的装饰元素——绝不使用摄影，也绝不使用插画。
- 按钮的圆角为 6px / 8px，呈方形，技术感强，绝不采用胶囊形。
- 代码块以深色 `{colors.canvas-night}`（`#1c1c1c`）呈现，使用等宽内联代码；每个代码片段都体现了品牌的开发者基因。
- 价格层级采用深色反向 `{colors.canvas-night}` 的主打层级，而非绿色——绿色仅用于按钮和点状装饰。

## 配色

> **中文导读**　先看主色 `#3ecf8e`，再对照以下色值在背景、文字和操作中的分工。`primary`（#3ecf8e）、`primary-deep`（#24b47e）、`primary-soft`（#4ade80）、`ink`（#171717）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#3ecf8e` | `主要操作` |
| `primary-deep` | `#24b47e` | `主要操作` |
| `primary-soft` | `#4ade80` | `主要操作` |
| `ink` | `#171717` | `文字与图形` |
| `ink-secondary` | `#212121` | `文字与图形` |
| `ink-mute` | `#707070` | `文字与图形` |
| `ink-mute-2` | `#9a9a9a` | `文字与图形` |
| `ink-faint` | `#b2b2b2` | `文字与图形` |
| `on-primary` | `#171717` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `canvas` | `#ffffff` | `画布` |
| `canvas-soft` | `#fafafa` | `画布` |
| `canvas-night` | `#1c1c1c` | `画布` |
| `canvas-night-soft` | `#202020` | `画布` |
| `hairline` | `#dfdfdf` | `细边线` |
| `hairline-strong` | `#c7c7c7` | `细边线` |
| `hairline-cool` | `#ededed` | `细边线` |
| `hairline-cool-2` | `#efefef` | `细边线` |
| `hairline-cool-3` | `#d4d4d4` | `细边线` |
| `accent-purple` | `#6b01c2` | `强调` |
| `accent-violet` | `#644fc1` | `强调` |
| `accent-purple-soft` | `#eddbf9` | `强调` |
| `accent-yellow` | `#ffdb13` | `强调` |
| `accent-tomato` | `#ff2201` | `强调` |
| `accent-pink` | `#c7007e` | `强调` |
| `accent-indigo` | `#054cff` | `强调` |
| `accent-crimson` | `#e2005a` | `强调` |

> **源页面：** 首页 (`/`)，`/database`，`/partners/integrations`，`/partners/integrations/powersync`，`/solutions/ai-builders`，`/pricing`。

### 品牌与强调色
- **翡翠** (`{colors.primary}` — `#3ecf8e`): 主操作按钮的标志性颜色，填充背景，品牌字标强调，带点状指示器。
- **深翡翠** (`{colors.primary-deep}` — `#24b47e`): 主按钮的按下态抬升效果。
- **浅翡翠** (`{colors.primary-soft}` — `#4ade80`): 用于图表强调和产品界面的较浅翡翠色。
- **辅助紫色** (`{colors.accent-purple}` — `#6b01c2`): 罕见的辅助色，用于集成Logo和图表节点；永不作为按钮使用。
- **辅助紫罗兰** (`{colors.accent-violet}` — `#644fc1`): 与辅助紫色相同角色的次级辅助色。
- **辅助黄色** (`{colors.accent-yellow}` — `#ffdb13`): 仅用于图表强调和状态指示。
- **辅助粉 / 红色 / 蓝色 / 番茄红**: 专用于集成Logo和罕见图表高亮，永不作为系统颜色使用。

### 界面底色
- **画布色** (`{colors.canvas}` — `#ffffff`)：默认页面背景色。
- **画布浅色** (`{colors.canvas-soft}` — `#fafafa`): 极淡的米白色，用于交替区段的背景条。
- **画布夜色** (`{colors.canvas-night}` — `#1c1c1c`): 深近黑色，用于代码块、仪表盘草图、特色定价层级。
- **画布夜色浅** (`{colors.canvas-night-soft}` — `#202020`): 略微抬升的深色，用于嵌套的边框区域。
- **发线** (`{colors.hairline}` — `#dfdfdf`): 1px 用于卡片和表格的边框。
- **极细线强** (`{colors.hairline-strong}` — `#c7c7c7`): 稍暗的边框，用于强调。
- **Hairline Cool** (`{colors.hairline-cool}` — `#ededed`) / **Hairline Cool 2** (`#efefef`) / **Hairline Cool 3** (`#d4d4d4`): 品牌的灰色阶梯，用于精细的铬色设计。

### 文字
- **Ink** (`{colors.ink}` — `#171717`): 正文默认字体。接近黑色，但从不纯黑。
- **Ink Secondary** (`{colors.ink-secondary}` — `#212121`): 稍微偏冷的接近黑色，用于正文强调。
- **Ink Mute** (`{colors.ink-mute}` — `#707070`): 次级文本和辅助说明文字。
- **Ink Mute 2** (`{colors.ink-mute-2}` — `#9a9a9a`): 三级文本。
- **Ink Faint** (`{colors.ink-faint}` — `#b2b2b2`): 禁用/占位文本。
- **On Primary** (`{colors.on-primary}` — `#171717`): 在翡翠主色填充背景上的文字——接近黑色，而非白色。按钮呈现为“发光”表面，文字为深色，而非彩色块。
- **On Dark** (`{colors.on-dark}` — `#ffffff`): 在 canvas-night 背景上的文字。

## 字体排版

> **中文导读**　标题样张使用 `Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif`，字号 `64px`，字重 `500`，行高 `1.1`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xxl` | `Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif` | `64px` | `500` | `1.1` | `-1.92px` |
| `display-xl` | `Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif` | `48px` | `500` | `1.1` | `-1.44px` |
| `display-lg` | `Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif` | `36px` | `500` | `1.15` | `-0.72px` |
| `display-md` | `Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif` | `28px` | `500` | `1.2` | `-0.42px` |
| `heading-lg` | `Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif` | `22px` | `500` | `1.2` | `0` |
| `heading-md` | `Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif` | `18px` | `500` | `1.4` | `0` |
| `body-lg` | `Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif` | `18px` | `400` | `1.55` | `0` |
| `body-md` | `Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif` | `16px` | `400` | `1.5` | `0` |
| `button-md` | `Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif` | `14px` | `500` | `1.0` | `0` |
| `caption` | `Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif` | `13px` | `400` | `1.45` | `0` |
| `micro` | `Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif` | `12px` | `400` | `1.45` | `0` |
| `code` | `ui-monospace, Menlo, Monaco, Consolas, 'Liberation Mono', monospace` | `14px` | `400` | `1.5` | `0` |

### 字体族

展示与 UI 系统采用 **Circular** — 由 Lineto 设计的专有几何人文无衬线字体。备用链：`'Helvetica Neue', Helvetica, Arial`。

当 Circular 未授权时，为确保品牌一致性，使用 **Inter**（通过 Google Fonts 开源）字重 500 用于展示，`letter-spacing: -1.92px` 字体大小 64px。Inter 是最接近 Circular 几何人文风格的开源替代字体。

代码块使用 **system mono** (`ui-monospace`，Menlo / Monaco / Consolas 为备用字体）。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xxl}` | 64px | 500 | 1.1 | -1.92px | 首屏标题 |
| `{typography.display-xl}` | 48px | 500 | 1.1 | -1.44px | 首屏主视觉 |
| `{typography.display-lg}` | 36px | 500 | 1.15 | -0.72px | 子章节 / 价格层级 |
| `{typography.display-md}` | 28px | 500 | 1.2 | -0.42px | 卡片标题 |
| `{typography.heading-lg}` | 22px | 500 | 1.2 | 0 | 紧凑标题 |
| `{typography.heading-md}` | 18px | 500 | 1.4 | 0 | 小节副标题 |
| `{typography.body-lg}` | 18px | 400 | 1.55 | 0 | 市场宣传首段 |
| `{typography.body-md}` | 16px | 400 | 1.5 | 0 | 默认 UI 正文 |
| `{typography.button-md}` | 14px | 500 | 1.0 | 0 | 按钮标签 |
| `{typography.caption}` | 13px | 400 | 1.45 | 0 | 辅助说明，脚注 |
| `{typography.micro}` | 12px | 400 | 1.45 | 0 | 胶囊形标签，细小说明 |
| `{typography.code}` | 14px | 400 | 1.5 | 0 | 代码块内容 |

### 排版原则
- **字重 500 用于显示。** 中等字重呈现为工程化风格，而非装饰性。
- **显示时采用负字距。** -1.92px 在 64px 缩放比例下相应缩小 —— 将圆润的人体字形压缩成编辑内容的密度。
- **代码使用等宽字体。** 系统等宽字体族（Menlo / Monaco）—— 不使用专有等宽网络字体。

### 关于字体替代方案
圆形字体为专有字体。显示层级请使用 **Inter** 字重 500 与 `letter-spacing: -1.92px`。**Geist Sans**（来自 Vercel 的开源字体）是显示和正文的另一近似替代方案。避免使用 Helvetica 默认字体——它们更重，且缺乏几何感的温暖。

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

### 间距系统
- **基础单位：8px（配合 2 / 4 / 12 子令牌进行精细调整）。**
- **令牌**：`{spacing.xxs}` 2px · `{spacing.xs}` 4px · `{spacing.sm}` 8px · `{spacing.md}` 12px · `{spacing.lg}` 16px · `{spacing.xl}` 24px · `{spacing.xxl}` 32px · `{spacing.huge}` 64px。
- **首屏间距**：营销界面中为 64–96px。
- **卡片内部间距**：在功能/定价卡片中为 32px。

### 网格与容器
- 营销页面居中于一个约 ~1280px 的容器内，无边缘溢出；品牌将内容保留在框内。
- 价格页在 4 及以上 → 2 及以上 → 1 及以上时，于 1024 / 768 断点处收缩。
- 产品 UI 原型以 2-堆叠或渲染为同一容器内的重叠面板形式。

### 空白空间设计哲学
品牌采用充裕的 64–96px 首屏间距，不使用大气渐变填充空间——白色画布即为设计本身。组合的产品 UI 原型用于分割内容区域，无需额外装饰。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 | 平面，1px 线条 | 默认卡片 |
| 1 | `box-shadow: 0 1px 3px rgba(0,0,0,0.06)` | 轻微卡片抬升效果 |
| 2 | `box-shadow: 0 8px 24px rgba(0,0,0,0.08)` | 浮动组合 UI 原型 |
| 3 | `box-shadow: 0 16px 48px rgba(0,0,0,0.12)` | 模态层覆盖，深度层级 |

### 装饰性深度
品牌的层次感是 **产品 UI 原型** 而非渐变。堆叠的仪表盘 / SQL 编辑器 / 日志面板通过细微的 Level 2 阴影组合，暗示空间层级关系。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（4px）、`sm`（6px）、`md`（8px）、`lg`（12px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `4px` |
| `sm` | `6px` |
| `md` | `8px` |
| `lg` | `12px` |
| `xl` | `16px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 4px | 表单输入，细线标签 |
| `{rounded.sm}` | 6px | 按钮（品牌标志性的按钮圆角），代码块 |
| `{rounded.md}` | 8px | 紧凑卡片、提示框 |
| `{rounded.lg}` | 12px | 定价卡片，功能卡片，产品原型 |
| `{rounded.xl}` | 16px | 模态对话框，大容器边框 |
| `{rounded.full}` | 9999px | 胶囊标签，头像 |

### 摄影几何
品牌采用极简摄影风格。客户Logo条显示在统一高度（~24–32px）的灰度字标；案例卡片（罕见）使用 4:3 图片嵌入 `{rounded.lg}` 容器中。

## 组件与状态

> **中文导读**　以 `button-primary-green` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“查看数据表记录”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary-green` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.sm} · 内边距 8px 16px` |
| `button-primary-green-pressed` | `背景色 {colors.primary-deep} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.sm} · 内边距 8px 16px` |
| `button-secondary-outline` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.sm} · 内边距 8px 16px` |
| `button-on-dark` | `背景色 {colors.canvas-night} · 文字色 {colors.on-dark} · 排版 {typography.button-md} · 圆角 {rounded.sm} · 内边距 8px 16px` |
| `button-link` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.xs} · 内边距 0px` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 8px 12px` |
| `card-feature-light` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `card-pricing` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `card-pricing-featured` | `背景色 {colors.canvas-night} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `card-feature-dark` | `背景色 {colors.canvas-night} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `code-block` | `背景色 {colors.canvas-night} · 文字色 {colors.on-dark} · 排版 {typography.code} · 圆角 {rounded.sm} · 内边距 16px` |
| `pill-tag-green` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.micro} · 圆角 {rounded.full} · 内边距 2px 8px` |
| `pill-tag-soft` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.micro} · 圆角 {rounded.full} · 内边距 2px 8px` |
| `nav-bar-light` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 16px 24px` |
| `link-on-light` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 0px` |
| `footer-light` | `背景色 {colors.canvas} · 文字色 {colors.ink-mute} · 排版 {typography.caption} · 圆角 {rounded.xs} · 内边距 64px 24px` |

### 按钮

**`button-primary-green`** — 标志性主操作按钮。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`（接近黑色，非白色），字体 `{typography.button-md}`，内边距 `{spacing.sm} {spacing.lg}`（8px 16px），圆角 `{rounded.sm}` 6px。
- 按下状态时背景 `button-primary-green-pressed` 变为 `{colors.primary-deep}`。

**`button-secondary-outline`** — 白色背景上的轮廓替代样式。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1px 实线 `{colors.hairline-strong}` 边框，形状相同。

**`button-on-dark`** — 用于深色背景或代码块主操作按钮。
- 背景 `{colors.canvas-night}`，文字 `{colors.on-dark}`，形状相同。

**`button-link`** — 纯文本内联按钮。
- 透明背景，文字 `{colors.ink}` 使用 `{typography.button-md}` 渲染，无内边距，悬停时带有细微下划线。

### 卡片与容器

**`card-feature-light`** — 白色背景上的功能卡片。
- 背景 `{colors.canvas}`，内边距 `{spacing.xxl}`，圆角 `{rounded.lg}` 12px，1px `{colors.hairline}` 边框。

**`card-pricing`** — 标准定价层级。
- 背景 `{colors.canvas}`，内边距 `{spacing.xxl}`，圆角 `{rounded.lg}`，1px `{colors.hairline}` 边框。标题用 `{typography.heading-lg}`，价格用 `{typography.display-md}`，正文用 `{typography.body-md}`，CTA按钮用 `button-primary-green` 固定在底部。

**`card-pricing-featured`** — 反转的深色功能层级。
- 背景 `{colors.canvas-night}`，文字 `{colors.on-dark}`，其余结构相同。

**`card-feature-dark`** — 带深色填充的功能卡片。
- 背景 `{colors.canvas-night}`，文字 `{colors.on-dark}`，内边距 `{spacing.xxl}`，圆角 `{rounded.lg}`。用于代码密集型功能说明。

**`code-block`** — 代码片段容器。
- 背景 `{colors.canvas-night}`，文字 `{colors.on-dark}` 以 `{typography.code}` 显示。内边距 `{spacing.lg}` 16px，圆角 `{rounded.sm}` 6px。

### 输入与表单

**`text-input`** — 标准表单输入。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，类型 `{typography.body-md}`，内边距 `{spacing.sm} {spacing.md}`（8px 12px），圆角 `{rounded.sm}` 6px，1px `{colors.hairline}` 边框。

### 导航

**`nav-bar-light`** — 站点顶部导航。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.lg} {spacing.xl}`。左侧为Logo，中间为一级导航，“登录”链接加填充 `button-primary-green` 在右侧。

### 胶囊、标签和芯片

**`pill-tag-green`** — 小型绿色胶囊用于“新”或“精选”标识。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，类型 `{typography.micro}`，内边距 `{spacing.xxs} {spacing.sm}`，圆角 `{rounded.full}`。

**`pill-tag-soft`** — 浅色背景上的中性胶囊。
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，其余形状相同。

### 标志性组件

**组合产品 UI 原型** — 多层仪表盘 / SQL 编辑器 / 日志面板的组合，带有微妙的 Level 2 阴影。产品是品牌的论点；原型始终置于白色画布上，无周围装饰。

**`link-on-light`** — 正文中的内联链接。
- 文字 `{colors.ink}` 以 `{typography.body-md}` 显示，并带有持续的下划线。

**`footer-light`** — 全站页脚。
- 背景 `{colors.canvas}`，文字 `{colors.ink-mute}`，类型 `{typography.caption}`，内边距 `{spacing.huge} {spacing.xl}`（64px 24px）。包含 4–5 列的链接组、社交图标以及一行小的法律信息。

## 设计建议与禁忌

> **中文导读**　应用到开发后台时，保持“黑白分层翠绿操作”的视觉层次。用于复古纸刊前，先复核信息密度与主操作的可见性。

### 做
- 预留 `{colors.primary}` 绿色用于填充主操作按钮和标志文字强调色——应稀疏使用。
- 在显示层级中使用 500 字重并设置负字间距——这种精心设计的紧凑感是品牌的一部分。
- 按钮使用 `{rounded.sm}` 6px ——呈方形圆角，绝不采用胶囊形。
- 将产品 UI 原型置于 `{rounded.lg}` 容器内，并添加轻微的 Level 2 阴影。
- 在绿色按钮上使用接近黑色 `{colors.ink}`（而非白色）——深色文字在绿色背景下呈现“发光”效果，这是品牌特有的选择。
- 所有代码块使用系统等宽字体。

### 不做
- 不引入额外的强调色作为系统色——紫色、黄色和粉色仅用于图表点和集成图标中。
- 不将显示字重提升至 500 以上——品牌经过校准的中等字重在 600+ 处失效。
- 不使用胶囊形按钮；品牌按钮的圆角为方形的 6px。
- 不在绿色按钮上使用白色文字——品牌明确指定使用接近黑色。
- 不在首屏带状区域添加氛围渐变——白色画布是设计本身。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 宽屏 | ≥ 1440px | 全容器宽度；产品原型以全尺寸呈现 |
| 台式机 | 1024–1440px | 默认内容最大宽度；价格 4 级以上 |
| 平板 | 768–1023px | 价格 2 及以上；原型简化为单面板 |
| 移动端 | < 768px | 价格 1 起；汉堡菜单；展示内容下移 64 → 36px |

### 触摸目标
- 按钮在移动端触达 ≥ 36×36px；垂直内边距随尺寸放大以维持 WCAG AA 最低标准。
- 表单字段保持 36px 最小高度。

### 压缩策略
- 展示层级阶梯式 64 → 48 → 36 → 28 → 22px。
- 产品 UI 原型在移动端简化为单个主面板。
- 价格层级阶梯式 4 起 → 2 起 → 1 起；深色主打层级始终有明显区分。

### 图片行为
产品 UI 原型使用 `srcset`，桌面端与移动端裁剪；移动端裁剪聚焦于最易操作的内层面板。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。
2. 直接引用组件名称和令牌。
3. 编辑完成后运行 `npx @google/design.md lint DESIGN.md`。
4. 正文默认使用 `{typography.body-md}`；任何面向开发者的代码片段使用 `{typography.code}`。
5. 保持翡翠色稀缺性；每个视口仅一个填充绿色按钮。
6. 白底画布承诺不可更改——添加氛围背景会破坏品牌一致性。

## 设计词元原值

```yaml
---
version: alpha
name: Supabaze-Inspired-design-analysis
description: "An inspired interpretation of Supabaze's design language — an open-source database platform built on a clean white-and-near-black system with a single signature emerald-green CTA, a custom humanist sans display tier, and dense product UI mockups composited above the hero. The brand reads as quietly technical: minimal chrome, a near-monochrome palette, and the green primary acting as the only chromatic event on the page."

colors:
  primary: "#3ecf8e"
  primary-deep: "#24b47e"
  primary-soft: "#4ade80"
  ink: "#171717"
  ink-secondary: "#212121"
  ink-mute: "#707070"
  ink-mute-2: "#9a9a9a"
  ink-faint: "#b2b2b2"
  on-primary: "#171717"
  on-dark: "#ffffff"
  canvas: "#ffffff"
  canvas-soft: "#fafafa"
  canvas-night: "#1c1c1c"
  canvas-night-soft: "#202020"
  hairline: "#dfdfdf"
  hairline-strong: "#c7c7c7"
  hairline-cool: "#ededed"
  hairline-cool-2: "#efefef"
  hairline-cool-3: "#d4d4d4"
  accent-purple: "#6b01c2"
  accent-violet: "#644fc1"
  accent-purple-soft: "#eddbf9"
  accent-yellow: "#ffdb13"
  accent-tomato: "#ff2201"
  accent-pink: "#c7007e"
  accent-indigo: "#054cff"
  accent-crimson: "#e2005a"

typography:
  display-xxl:
    fontFamily: "Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif"
    fontSize: 64px
    fontWeight: 500
    lineHeight: 1.1
    letterSpacing: -1.92px
  display-xl:
    fontFamily: "Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif"
    fontSize: 48px
    fontWeight: 500
    lineHeight: 1.1
    letterSpacing: -1.44px
  display-lg:
    fontFamily: "Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif"
    fontSize: 36px
    fontWeight: 500
    lineHeight: 1.15
    letterSpacing: -0.72px
  display-md:
    fontFamily: "Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif"
    fontSize: 28px
    fontWeight: 500
    lineHeight: 1.2
    letterSpacing: -0.42px
  heading-lg:
    fontFamily: "Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif"
    fontSize: 22px
    fontWeight: 500
    lineHeight: 1.2
    letterSpacing: 0
  heading-md:
    fontFamily: "Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif"
    fontSize: 18px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  body-lg:
    fontFamily: "Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif"
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: 0
  body-md:
    fontFamily: "Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  button-md:
    fontFamily: "Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.0
    letterSpacing: 0
  caption:
    fontFamily: "Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.45
    letterSpacing: 0
  micro:
    fontFamily: "Circular, 'Helvetica Neue', Helvetica, Arial, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.45
    letterSpacing: 0
  code:
    fontFamily: "ui-monospace, Menlo, Monaco, Consolas, 'Liberation Mono', monospace"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0

rounded:
  xs: 4px
  sm: 6px
  md: 8px
  lg: 12px
  xl: 16px
  full: 9999px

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
  button-primary-green:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.sm}"
    padding: 8px 16px
  button-primary-green-pressed:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.sm}"
    padding: 8px 16px
  button-secondary-outline:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.sm}"
    padding: 8px 16px
  button-on-dark:
    backgroundColor: "{colors.canvas-night}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-md}"
    rounded: "{rounded.sm}"
    padding: 8px 16px
  button-link:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.xs}"
    padding: 0px
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 8px 12px
  card-feature-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  card-pricing:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  card-pricing-featured:
    backgroundColor: "{colors.canvas-night}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  card-feature-dark:
    backgroundColor: "{colors.canvas-night}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  code-block:
    backgroundColor: "{colors.canvas-night}"
    textColor: "{colors.on-dark}"
    typography: "{typography.code}"
    rounded: "{rounded.sm}"
    padding: 16px
  pill-tag-green:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.micro}"
    rounded: "{rounded.full}"
    padding: 2px 8px
  pill-tag-soft:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.micro}"
    rounded: "{rounded.full}"
    padding: 2px 8px
  nav-bar-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: 16px 24px
  link-on-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: 0px
  footer-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-mute}"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
    padding: 64px 24px
---
```
