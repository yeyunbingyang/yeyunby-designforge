# Stripe · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　紫色渐变与轻字重标题建立支付页面的视觉节奏。订单摘要用深色文字区分费用与合计。

Stripi 的设计语言以渐变网格开启。几乎每页营销内容的上三分之一部分，都有一条宽幅的柔和奶油色、果冻橙、薰衣草紫、电光靛蓝和红宝石粉的渐变带——这是品牌极具辨识度的氛围背景。文字与产品 UI 原型悬浮于其上，位于 `{colors.canvas}`（白色）之上，渐变带既作为装饰，也作为视觉锚点。页面下部回归白色，功能说明位于 `{colors.canvas-soft}`（极淡的冷灰白），产品原型以深海军蓝的伪 IDE/控制台面板形式进行组合。

颜色系统具有两个主要作用。**靛蓝**（`{colors.primary}` — `#533afd`）是品牌的标志性 CTA 颜色，使用极为克制：每条带中仅一个填充胶囊。**深海军蓝**（`{colors.ink}` — `#0d253d`）是通用正文文字颜色，也是仪表盘原型、主打定价层级以及仪表盘跟踪界面中深色应用表面的填充色。红宝石色（`{colors.ruby}`）和洋红色（`{colors.magenta}`）出现在渐变网格内，以及产品 UI 原型中的强调点；它们不用于按钮颜色。

字体以 **Sohne** 为基准，字重 300，采用负字距——品牌编辑密度显示的标志性特征。显示尺寸（32–56px）使用 -1.4px 到 -0.64px 字距；正文尺寸使用 0；表格标题尺寸（涉及金额和数值时）使用 OpenType `tnum` 特性，并额外收紧 -0.36 到 -0.42px 字距。`ss01` 风格集在所有角色中均启用。

**关键特性：**
- 每个营销首屏均采用渐变网格背景——从上三分之一区域水平过渡奶油色/橙色/薰衣草色/靛蓝色/红宝石色。
- 单一靛蓝色 CTA 层级：仅使用填充 `{colors.primary}` 的胶囊按钮作为营销界面中的唯一填充按钮。
- Sohne 薄体（字重 300）显示层级，根据尺寸从 -1.4px 到 -0.2px 采用负字距。
- 任何包含金额或数值的单元格均使用表格数字体（`tnum`）——品牌静默的财务数据信号。
- 深色应用仪表盘风格：深海军蓝的产品 UI 模板叠加在白色画布之上，常包含渲染的代码或仪表盘表格。
- 胶囊形按钮（`{rounded.pill}` 9999px），内边距紧凑 `8px 16px` —— 短小、果断、具有交易性。
- 浅奶油色卡片 (`{colors.canvas-cream}`) 在蓝/白区块之间引入一段温暖的过渡，不破坏品牌色系逻辑。

## 配色

> **中文导读**　先看主色 `#533afd`，再对照以下色值在背景、文字和操作中的分工。`primary`（#533afd）、`primary-deep`（#4434d4）、`primary-press`（#2e2b8c）、`primary-soft`（#665efd）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#533afd` | `主要操作` |
| `primary-deep` | `#4434d4` | `主要操作` |
| `primary-press` | `#2e2b8c` | `主要操作` |
| `primary-soft` | `#665efd` | `主要操作` |
| `primary-bg-subdued-hover` | `#b9b9f9` | `主要操作` |
| `brand-dark-900` | `#1c1e54` | `品牌色` |
| `ink` | `#0d253d` | `文字与图形` |
| `ink-secondary` | `#273951` | `文字与图形` |
| `ink-mute` | `#64748d` | `文字与图形` |
| `ink-mute-2` | `#61718a` | `文字与图形` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `canvas` | `#ffffff` | `画布` |
| `canvas-soft` | `#f6f9fc` | `画布` |
| `canvas-cream` | `#f5e9d4` | `画布` |
| `hairline` | `#e3e8ee` | `细边线` |
| `hairline-input` | `#a8c3de` | `细边线` |
| `ruby` | `#ea2261` | `专用色，参照下文` |
| `magenta` | `#f96bee` | `专用色，参照下文` |
| `lemon` | `#9b6829` | `专用色，参照下文` |
| `shadow-blue` | `#003770` | `专用色，参照下文` |

> **源页面：** 首页 (`/`), `/payments`, `/pricing`, `dashboard.stripe.com/register/payments`。

### 品牌与强调色
- **靛蓝** (`{colors.primary}` — `#533afd`)：品牌的标志性 CTA 颜色。填充胶囊按钮、链接强调、渐变锚点。
- **深靛蓝** (`{colors.primary-deep}` — `#4434d4`)：用于渐变中间停顿和作为按下状态的暖色替代。
- **靛蓝压入态** (`{colors.primary-press}` — `#2e2b8c`)：主按钮的按下状态抬升效果。
- **浅靛蓝** (`{colors.primary-soft}` — `#665efd`)：用于产品 UI 强调和图表高亮。
- **低调靛蓝** (`{colors.primary-bg-subdued-hover}` — `#b9b9f9`)：浅靛蓝填充，用于柔和标签背景。
- **品牌深色 900** (`{colors.brand-dark-900}` — `#1c1e54`)：用于特色定价层级和仪表盘金属部分的深海军绿色。
- **红宝石** (`{colors.ruby}` — `#ea2261`)：渐变强调色和图表高亮；永不作为按钮使用。
- **洋红** (`{colors.magenta}` — `#f96bee`)：渐变网格中的更明亮粉色调。
- **柠檬色** (`{colors.lemon}` — `#9b6829`)：渐变背景中的温暖果味色调。

### 界面底色
- **画布色** (`{colors.canvas}` — `#ffffff`)：默认页面背景色。
- **浅画布色** (`{colors.canvas-soft}` — `#f6f9fc`)：带有冷色调的米白色，用于渐变首屏下方的特性带背景。
- **Canvas Cream** (`{colors.canvas-cream}` — `#f5e9d4`): 温暖的奶油色，用于主视觉带填充——品牌色彩间的过渡段。
- **Hairline** (`{colors.hairline}` — `#e3e8ee`): 1px 用于卡片和表格的边框。
- **Hairline Input** (`{colors.hairline-input}` — `#a8c3de`): 在表单输入上使用稍冷的 Hairline。

### 文字
- **Ink** (`{colors.ink}` — `#0d253d`): 品牌整体正文文字颜色。深海军蓝，永不为纯黑。
- **Ink Secondary** (`{colors.ink-secondary}` — `#273951`): 白色背景上的次要文字。
- **Ink Mute** (`{colors.ink-mute}` — `#64748d`): 辅助文本、标题、表格标签。
- **Ink Mute 2** (`{colors.ink-mute-2}` — `#61718a`): 与导航中使用的 ink-mute 几乎等效。
- **On Primary** (`{colors.on-primary}` — `#ffffff`): 在靛蓝/深海军蓝背景上的文字。

### 语义色
品牌在营销系统中未使用独立的语义色系——错误/成功状态仅存在于仪表盘-产品 UI 中。

## 字体排版

> **中文导读**　标题样张使用 `sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif`，字号 `56px`，字重 `300`，行高 `1.03`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xxl` | `sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif` | `56px` | `300` | `1.03` | `-1.4px` |
| `display-xl` | `sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif` | `48px` | `300` | `1.15` | `-0.96px` |
| `display-lg` | `sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif` | `32px` | `300` | `1.1` | `-0.64px` |
| `display-md` | `sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif` | `26px` | `300` | `1.12` | `-0.26px` |
| `heading-lg` | `sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif` | `22px` | `300` | `1.1` | `-0.22px` |
| `heading-md` | `sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif` | `20px` | `300` | `1.4` | `-0.2px` |
| `heading-sm` | `sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif` | `18px` | `300` | `1.4` | `0` |
| `body-lg` | `sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif` | `16px` | `300` | `1.4` | `0` |
| `body-md` | `sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif` | `15px` | `300` | `1.4` | `0` |
| `body-tabular` | `sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif` | `14px` | `300` | `1.4` | `-0.42px` |
| `button-md` | `sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif` | `16px` | `400` | `1.0` | `0` |
| `button-sm` | `sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif` | `14px` | `400` | `1.0` | `0` |
| `caption` | `sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif` | `13px` | `400` | `1.4` | `-0.39px` |
| `micro` | `sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif` | `11px` | `300` | `1.4` | `0` |
| `micro-cap` | `sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif` | `10px` | `400` | `1.15` | `0.1px` |

### 字体族

展示与 UI 层级为 **Sohne**（专有字体，授权自 Klim Type Foundry），字重 300（细）和 400（常规）。变量字体（`sohne-var`）全局启用 `font-feature-settings: "ss01"`，风格集替换单层 `a` 及其他字符变体，这些是品牌字体签名的一部分。

当 Sohne 不可用时，降级使用 **SF Pro Display** 的细字重，然后使用 system-ui。为最大程度保持品牌一致性，**Inter**（开源字体）在 300 字重下，搭配 `font-feature-settings: "ss01"` 和 `letter-spacing: -1.4px`，在显示尺寸上能近似匹配节奏。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xxl}` | 56px | 300 | 1.03 | -1.4px | 首屏主标题 |
| `{typography.display-xl}` | 48px | 300 | 1.15 | -0.96px | 小节开头文字 |
| `{typography.display-lg}` | 32px | 300 | 1.1 | -0.64px | 卡片标题 / 子章节标题 |
| `{typography.display-md}` | 26px | 300 | 1.12 | -0.26px | 精简卡片标题 |
| `{typography.heading-lg}` | 22px | 300 | 1.1 | -0.22px | 价格层级名称 |
| `{typography.heading-md}` | 20px | 300 | 1.4 | -0.2px | 小节副标题 |
| `{typography.heading-sm}` | 18px | 300 | 1.4 | 0 | 小小节标签 |
| `{typography.body-lg}` | 16px | 300 | 1.4 | 0 | 市场宣传正文首句 |
| `{typography.body-md}` | 15px | 300 | 1.4 | 0 | 默认 UI 正文 |
| `{typography.body-tabular}` | 14px | 300 | 1.4 | -0.42px | 金额/数字表格（使用 `tnum`） |
| `{typography.button-md}` | 16px | 400 | 1.0 | 0 | 胶囊按钮标签 |
| `{typography.button-sm}` | 14px | 400 | 1.0 | 0 | 精简胶囊标签 |
| `{typography.caption}` | 13px | 400 | 1.4 | -0.39px | 辅助文本、表格标签 |
| `{typography.micro}` | 11px | 300 | 1.4 | 0 | 细则说明 |
| `{typography.micro-cap}` | 10px | 400 | 1.15 | 0.1px | 全大写眉饰文字 |

### 排版原则
- **细字重是品牌特征。** 展示层级始终以字重 300 渲染。提升至 400+ 会失去品牌的编辑性气质。
- **显示文本采用负字距。** -1.4px 在 56px，按比例缩放至 -0.2px 在 20px。负字距是品牌的排版标志。
- **金额使用表格数字。** 任何单元格渲染货币、交易金额或数字计数时，均使用 `font-feature-settings: "tnum"` 并配合更紧凑的字距。品牌通过这一细节悄然传递其金融基因。
- **`ss01` 全局生效。** 将 `font-feature-settings: "ss01"` 应用于正文元素，使风格替换在所有文本角色中生效。

### 关于字体替代方案
Sohne 是专有字体。使用 **Inter**（通过 Google Fonts 开源）字重 300，并搭配 `letter-spacing: -1.4px` 和 `font-feature-settings: "ss01"` 用于展示层级——Inter 是最接近的开源替代方案。正文尺寸使用 Inter 字重 300，搭配 `font-feature-settings: "tnum"`（如适用）作为标准替代。避免使用 Helvetica 或系统默认字体——它们比品牌所需更重。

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
- **节区内边距：** 在营销界面中为 64–96px；在仪表盘/产品界面中为 32–48px。
- **卡片内部间距**：32px 用于功能卡片；24px 用于仪表盘原型。

### 网格与容器
- 营销页面居中于一个 ~1200px 容器内，渐变网格从顶部延伸至页面边缘。
- 价格页在 4 及以上 → 2 及以上 → 1 及以上时，于 1024 / 768 断点处收缩。
- 仪表盘产品原型使用自身内部网格（12 列表格、3 列卡片网格），以静态组合形式呈现。

### 空白空间设计哲学
渐变网格占据页面上三分之一区域；下方白色画布则留有充足内边距。节段间距趋向于 96px，在仪表盘/价格页中用户进行对比与操作时，内容紧缩至 32px。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 | 平面 | 默认界面底色 |
| 1 | `box-shadow: rgba(0,55,112,0.08) 0 1px 3px` | 白色背景上的卡片提升量 |
| 2 | `box-shadow: rgba(0,55,112,0.08) 0 8px 24px, rgba(0,55,112,0.04) 0 2px 6px` | 浮动面板、仪表盘原型边框 |
| 3 | 渐变网格背景 | 品牌的核心深度介质——大气色而非真实阴影 |

### 装饰性深度
渐变网格就是深度系统。以分层 SVG 或大背景图实现，而非 CSS 渐变（实际网格包含有机团块形状，无法通过 CSS 渲染）。该网格提供品牌标志性的立体感；真实阴影仅用于产品 UI 原型，且保持微妙。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（4px）、`sm`（6px）、`md`（8px）、`lg`（12px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `4px` |
| `sm` | `6px` |
| `md` | `8px` |
| `lg` | `12px` |
| `xl` | `16px` |
| `pill` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 4px | 裁切线标签、表格边框 |
| `{rounded.sm}` | 6px | 表单输入项 |
| `{rounded.md}` | 8px | 紧凑卡片、提示框 |
| `{rounded.lg}` | 12px | 价格卡片、功能卡片 |
| `{rounded.xl}` | 16px | 仪表盘产品 Mockup 的边框 |
| `{rounded.pill}` | 9999px | 所有按钮、标签胶囊形组件 |

### 摄影几何
品牌更倾向于使用 **产品 UI Mockup** 而非摄影。仪表盘合成图以伪 IDE/终端/仪表盘边框形式呈现于 `{rounded.lg}` 12px 容器中，带有微妙的 `box-shadow`。真实摄影仅出现在客户 Logo 条和极少数案例研究卡片中；被处理为内嵌的 4:3，无阴影。

## 组件与状态

> **中文导读**　以 `button-primary-pill` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“试算结账页总额”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary-pill` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.pill} · 内边距 8px 16px` |
| `button-primary-pill-pressed` | `背景色 {colors.primary-press} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.pill} · 内边距 8px 16px` |
| `button-secondary` | `背景色 {colors.canvas} · 文字色 {colors.primary} · 排版 {typography.button-md} · 圆角 {rounded.pill} · 内边距 8px 16px` |
| `button-on-dark` | `背景色 {colors.brand-dark-900} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.pill} · 内边距 8px 16px` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 8px 12px` |
| `text-input-focused` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 8px 12px` |
| `card-feature-light` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `card-pricing` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `card-pricing-featured` | `背景色 {colors.brand-dark-900} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `card-cream-band` | `背景色 {colors.canvas-cream} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `card-dashboard-mockup` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-tabular} · 圆角 {rounded.lg} · 内边距 24px` |
| `pill-tag-soft` | `背景色 {colors.primary-bg-subdued-hover} · 文字色 {colors.primary-deep} · 排版 {typography.micro-cap} · 圆角 {rounded.pill} · 内边距 4px 8px` |
| `nav-bar-on-mesh` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 16px 24px` |
| `link-on-light` | `背景色 {colors.canvas} · 文字色 {colors.primary} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 0px` |
| `footer-light` | `背景色 {colors.canvas} · 文字色 {colors.ink-mute} · 排版 {typography.caption} · 圆角 {rounded.xs} · 内边距 64px 24px` |

### 按钮

**`button-primary-pill`** — 全局主导的 CTA 系统。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体 `{typography.button-md}`，内边距 `{spacing.sm} {spacing.lg}`（8px 16px），圆角 `{rounded.pill}` 9999px。
- 按下状态 `button-primary-pill-pressed` 将背景变为 `{colors.primary-press}`。

**`button-secondary`** — 线条式变体。
- 背景 `{colors.canvas}`，文字 `{colors.primary}`，1px 实心 `{colors.primary}` 边框，保持相同的胶囊形状。

**`button-on-dark`** — 用于仪表盘/深色背景表面。
- 背景 `{colors.brand-dark-900}`，文字 `{colors.on-primary}`，保持相同的胶囊形状。

### 卡片与容器

**`card-feature-light`** — 白色背景上的功能说明卡片。
- 背景 `{colors.canvas}`，内边距 `{spacing.xxl}`，圆角 `{rounded.lg}` 12px，1px `{colors.hairline}` 边框，可选 Level 1 阴影。

**`card-pricing`** — 标准定价层级。
- 背景 `{colors.canvas}`，内边距 `{spacing.xxl}`，圆角 `{rounded.lg}`，1px `{colors.hairline}` 边框。标题 `{typography.heading-lg}`，价格 `{typography.display-md}`，正文 `{typography.body-md}`，CTA 固定在底部为 `button-primary-pill`。

**`card-pricing-featured`** — 反向深色主打层级。
- 背景`{colors.brand-dark-900}`，文字`{colors.on-primary}`，其余结构与`card-pricing`相同。深海军蓝填充是品牌特有的高级层级选择。

**`card-cream-band`** — 温暖的插页卡片。
- 背景 `{colors.canvas-cream}`，文字 `{colors.ink}`，内边距 `{spacing.xxl}`，圆角 `{rounded.lg}`。用于打破靛蓝/白色节奏的温暖感。

**`card-dashboard-mockup`** — 复合的仪表盘/产品界面截图。
- 背景 `{colors.canvas}`，字体 `{typography.body-tabular}`（带 `tnum`），内边距 `{spacing.xl}` 24px，圆角 `{rounded.lg}` 12px，层级 2 阴影。常包含嵌套的小样例：代码预览 + 仪表盘表格 + 图表卡片。

### 输入与表单

**`text-input`** — 标准表单字段。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-md}`，内边距 `{spacing.sm} {spacing.md}`（8px 12px），圆角 `{rounded.sm}` 6px，1px `{colors.hairline-input}` 边框。
- 聚焦状态 `text-input-focused`：边框切换为 `{colors.primary}`。

### 导航

**`nav-bar-on-mesh`** — 顶部导航浮于渐变首屏之上。
- 背景 `{colors.canvas}`（或根据滚动透明），文字 `{colors.ink}`，内边距 `{spacing.lg} {spacing.xl}`。左侧为品牌标志文字，中部为主导航，右侧为登录 + 填充 `button-primary-pill`。

### 胶囊、标签和芯片

**`pill-tag-soft`** — 柔和的靛蓝标签。
- 背景 `{colors.primary-bg-subdued-hover}`，文字 `{colors.primary-deep}`，字体 `{typography.micro-cap}`，内边距 `4px 8px`，圆角 `{rounded.pill}`。

### 标志性组件

**渐变网格背景** — 浅奶油 → 冰沙橙 → 薰衣草紫 → 蓝靛 → 红宝石粉，水平模糊过渡覆盖页面上三分之一区域。以 SVG 或大尺寸背景图实现 —— 不是平面 CSS 渐变（真实的网格具有有机的团块形状）。

**复合仪表盘示意** — 多层仿产品界面组合：左侧为 IDE 区域，中央为仪表盘表格，右侧为图表卡片，均以小尺寸嵌入 `{rounded.lg}` 容器内，并带有微妙的 Level 2 阴影。该复合结构是品牌最常被拍摄的特征。

**表格图表货币类型** — 每个数字渲染均表示金额、计数或交易值，使用 `font-feature-settings: "tnum"`。品牌无声的信号，表明其为金融基础设施平台。

**`link-on-light`** — 在浅色背景上呈现的内联链接。
- 文字 `{colors.primary}` 使用 `{typography.body-md}`，默认无下划线。

**`footer-light`** — 全站页脚。
- 背景 `{colors.canvas}`，文字 `{colors.ink-mute}`，字体 `{typography.caption}`，内边距 `{spacing.huge} {spacing.xl}`（64px 24px）。包含 4 至 6 列的链接组、社交图标以及一行小型法律声明。

## 设计建议与禁忌

> **中文导读**　应用到支付平台时，保持“紫色渐变轻字排版”的视觉层次。用于纯文字公告前，先复核信息密度与主操作的可见性。

### 做
- 保留 `{colors.primary}` 用于填充型 CTA 按钮和内联链接的强调 —— 应稀疏使用，每组仅一个填充按钮。
- 将渐变网格应用于所有营销首屏主视觉；空白画布风格的首屏主视觉不符合品牌调性。
- 在显示层级上使用 300 字重，并设置负字间距——细字间距是其典型的排版特征。
- 在所有金额/数值单元格中使用 `font-feature-settings: "tnum"`。
- 将 `font-feature-settings: "ss01"` 全局应用于正文元素。
- 每个功能说明均配以复合的产品 UI 原型图；品牌的论点是“看实际产品”。

### 不做
- 不要将显示字重提高到 300 — 在 400 时品牌的内容气质会崩溃。
- 不要在文档记录的渐变停点之外添加新的强调色（奶油色 / 橙色 / 紫罗兰色 / 蓝紫色 / 红色 / 玫瑰色）。
- 不要将靛蓝色 `{colors.primary}` 用作正文文字颜色——它是按钮和链接的颜色，而非正文尺寸下的字体颜色。
- 不要将按钮内边距缩小到低于 `8px 16px` —— 紧凑的胶囊形是品牌交易感的一部分。
- 不要省略 `tnum` 就渲染金额单元格——这会破坏安静的财务数据风格。
- 不要将按钮的形状替换为圆角矩形。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 宽屏 | ≥ 1440px | 渐变网格完整覆盖边缘；仪表盘合成原型在全尺寸下呈现 |
| 台式机 | 1024–1440px | 默认内容最大宽度；价格 4 级以上 |
| 平板 | 768–1023px | 价格 2 及以上；仪表盘合成原型简化为 2 个面板 |
| 移动端 | < 768px | 价格 1 起；汉堡菜单；显示内容从 56 → 36px |

### 触摸目标
- 按钮在移动端通过填充缩放达到 ≥ 40×40px。在较小屏幕上，按钮尺寸扩展至 44×44px，以满足 WCAG AAA 标准。
- 表单字段保持最小高度 40px。

### 压缩策略
- 显示层级在断点处阶梯式变化 56 → 48 → 32 → 26 → 22px。
- 渐变网格在移动端重新铺砖，以保持视觉效果而不消失。
- 仪表盘组件在移动端简化为单面板示意图；多层组合仅在桌面端及以上渲染。
- 价格层级阶梯式 4 起 → 2 起 → 1 起。

### 图片行为
产品 UI 组合使用 `srcset`，在主要断点处进行艺术指导裁剪。移动端裁剪聚焦于最易操作的内部面板；桌面端裁剪展示完整的多层组合。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。
2. 直接引用组件名称和令牌（`{colors.primary}`，`{button-primary-pill}-pressed`，`{rounded.pill}`）。
3. 编辑完成后运行 `npx @google/design.md lint DESIGN.md`。
4. 新增变体作为独立条目添加。
5. 正文默认使用 `{typography.body-md}` (15px)；任何涉及金额/数值的单元格使用 `{typography.body-tabular}`。
6. 在正文上全局应用 `ss01`；在数值内容上按元素应用 `tnum`。
7. 渐变网格在营销首屏中是不可妥协的——纯白画布的首屏会破坏品牌一致性。

## 设计词元原值

```yaml
---
version: alpha
name: Stripi-Inspired-design-analysis
description: An inspired interpretation of Stripi's design language — a financial-infrastructure brand built on a deep navy ink, an electric indigo primary, and a recurring atmospheric gradient mesh that occupies the upper third of nearly every marketing page. The system pairs the proprietary Sohne family at thin (300) weights with negative letter-spacing for editorial-density display headlines, and uses tabular-figure body type where money and numerics matter. Buttons are tight-radius pills, cards live on near-white surfaces, and the dashboard track flips polarity to a familiar dark-app shell.

colors:
  primary: "#533afd"
  primary-deep: "#4434d4"
  primary-press: "#2e2b8c"
  primary-soft: "#665efd"
  primary-bg-subdued-hover: "#b9b9f9"
  brand-dark-900: "#1c1e54"
  ink: "#0d253d"
  ink-secondary: "#273951"
  ink-mute: "#64748d"
  ink-mute-2: "#61718a"
  on-primary: "#ffffff"
  canvas: "#ffffff"
  canvas-soft: "#f6f9fc"
  canvas-cream: "#f5e9d4"
  hairline: "#e3e8ee"
  hairline-input: "#a8c3de"
  ruby: "#ea2261"
  magenta: "#f96bee"
  lemon: "#9b6829"
  shadow-blue: "#003770"

typography:
  display-xxl:
    fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif"
    fontSize: 56px
    fontWeight: 300
    lineHeight: 1.03
    letterSpacing: -1.4px
    fontFeature: ss01
  display-xl:
    fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif"
    fontSize: 48px
    fontWeight: 300
    lineHeight: 1.15
    letterSpacing: -0.96px
    fontFeature: ss01
  display-lg:
    fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif"
    fontSize: 32px
    fontWeight: 300
    lineHeight: 1.1
    letterSpacing: -0.64px
    fontFeature: ss01
  display-md:
    fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif"
    fontSize: 26px
    fontWeight: 300
    lineHeight: 1.12
    letterSpacing: -0.26px
    fontFeature: ss01
  heading-lg:
    fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif"
    fontSize: 22px
    fontWeight: 300
    lineHeight: 1.1
    letterSpacing: -0.22px
    fontFeature: ss01
  heading-md:
    fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif"
    fontSize: 20px
    fontWeight: 300
    lineHeight: 1.4
    letterSpacing: -0.2px
    fontFeature: ss01
  heading-sm:
    fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif"
    fontSize: 18px
    fontWeight: 300
    lineHeight: 1.4
    letterSpacing: 0
    fontFeature: ss01
  body-lg:
    fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif"
    fontSize: 16px
    fontWeight: 300
    lineHeight: 1.4
    letterSpacing: 0
    fontFeature: ss01
  body-md:
    fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif"
    fontSize: 15px
    fontWeight: 300
    lineHeight: 1.4
    letterSpacing: 0
    fontFeature: ss01
  body-tabular:
    fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif"
    fontSize: 14px
    fontWeight: 300
    lineHeight: 1.4
    letterSpacing: -0.42px
    fontFeature: tnum
  button-md:
    fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.0
    letterSpacing: 0
    fontFeature: ss01
  button-sm:
    fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.0
    letterSpacing: 0
    fontFeature: ss01
  caption:
    fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: -0.39px
    fontFeature: tnum
  micro:
    fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif"
    fontSize: 11px
    fontWeight: 300
    lineHeight: 1.4
    letterSpacing: 0
    fontFeature: ss01
  micro-cap:
    fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif"
    fontSize: 10px
    fontWeight: 400
    lineHeight: 1.15
    letterSpacing: 0.1px
    fontFeature: ss01

rounded:
  xs: 4px
  sm: 6px
  md: 8px
  lg: 12px
  xl: 16px
  pill: 9999px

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
  button-primary-pill:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.pill}"
    padding: 8px 16px
  button-primary-pill-pressed:
    backgroundColor: "{colors.primary-press}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.pill}"
    padding: 8px 16px
  button-secondary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.pill}"
    padding: 8px 16px
  button-on-dark:
    backgroundColor: "{colors.brand-dark-900}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.pill}"
    padding: 8px 16px
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 8px 12px
  text-input-focused:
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
    backgroundColor: "{colors.brand-dark-900}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  card-cream-band:
    backgroundColor: "{colors.canvas-cream}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  card-dashboard-mockup:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-tabular}"
    rounded: "{rounded.lg}"
    padding: 24px
  pill-tag-soft:
    backgroundColor: "{colors.primary-bg-subdued-hover}"
    textColor: "{colors.primary-deep}"
    typography: "{typography.micro-cap}"
    rounded: "{rounded.pill}"
    padding: 4px 8px
  nav-bar-on-mesh:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: 16px 24px
  link-on-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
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
