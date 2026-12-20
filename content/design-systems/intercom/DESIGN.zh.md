# Intercom · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　暖白色对话区用橙色标出需要响应的会话。客户问题、处理人和答复顺序清楚。

Intercom 的营销视觉基调是柔和的米白底色（`{colors.canvas}` ≈ #f5f1ec）——并非纯白色。这种暖调是品牌的信号：这属于编辑性、平和且以产品为中心的设计，而非明亮的 SaaS 风格。在米白底色之上，放置白色浮空卡片（`{colors.surface-1}`），细线分隔条（`{colors.hairline}`），以及深灰字体（`{colors.ink}` #111111）。

字体类型为 **Saans** —— Intercom 自研的几何无衬线字体，字重设为 500，并采用精确测量的负字距（-2.0px 在 72px 显示中）。正文字体同属该家族，字重为 400。唯一的专有等宽字体是 **SaansMono**，仅在代码片段和嵌入营销界面中的产品 UI 截图中少量使用。

唯一的色彩强调色是 **Fin Orange**（`{colors.fin-orange}` #ff5600）——Intercom AI 产品线的品牌主色。该色彩出现在 Fin 产品主操作按钮、定价页的 Fin 标识以及少数行内强调场景中。它并非系统主色；系统主色为深灰 `{colors.ink}`。Intercom 还维护了一个小型 **报告配色方案**（`{colors.report-blue}`、`{colors.report-green}`、`{colors.report-pink}`、`{colors.report-lime}`），用于在产品内分析界面中展示的原型场景。

首屏节奏以**产品截图**为主：每个板块的内容均是一张高保真度的 Intercom 产品界面截图，置于白色卡片中，圆角为 `{rounded.xl}` 16px。营销元素刻意克制，让产品成为主角。

**关键特性：**
- **奶油底色** (`{colors.canvas}` #f5f1ec) 是品牌的定义性底色——既非白色也非灰色，刻意温暖。
- 以产品截图驱动的页面节奏：每个板块中心都是一张产品截图卡片，营销元素保持极简。
- **Saans** 自研无衬线字体承担全部层级结构；代码场景使用 SaansMono。
- **深灰** `{colors.ink}` (#111111) 为系统主色——按钮、标题、正文字体均基于深灰。
- **Fin橙色** (`{colors.fin-orange}` #ff5600) 是AI产品色——仅用于 Fin CTA 和 Fin 标签，绝不用于装饰性用途。
- 显示字距大幅负向拉伸 (-2.0px 在 72px 上)；正文字距保持在 0。
- 卡片圆角保持适度，为 `{rounded.lg}` 12px 和 `{rounded.xl}` 16px ——从不采用胶囊形，也从不为方形。

## 配色

> **中文导读**　先看主色 `#111111`，再对照以下色值在背景、文字和操作中的分工。`primary`（#111111）、`on-primary`（#ffffff）、`ink`（#111111）、`ink-muted`（#626260）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#111111` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `ink` | `#111111` | `文字与图形` |
| `ink-muted` | `#626260` | `文字与图形` |
| `ink-subtle` | `#7b7b78` | `文字与图形` |
| `ink-tertiary` | `#9c9fa5` | `文字与图形` |
| `canvas` | `#f5f1ec` | `画布` |
| `surface-1` | `#ffffff` | `界面表面` |
| `surface-2` | `#ebe7e1` | `界面表面` |
| `inverse-canvas` | `#000000` | `反色` |
| `inverse-surface-1` | `#313130` | `反色` |
| `inverse-ink` | `#ffffff` | `反色` |
| `inverse-ink-muted` | `#9c9fa5` | `反色` |
| `hairline` | `#d3cec6` | `细边线` |
| `hairline-soft` | `#ebe7e1` | `细边线` |
| `fin-orange` | `#ff5600` | `专用色，参照下文` |
| `report-orange` | `#fe4c02` | `专用色，参照下文` |
| `report-blue` | `#65b5ff` | `专用色，参照下文` |
| `report-green` | `#0bdf50` | `专用色，参照下文` |
| `report-pink` | `#ff2067` | `专用色，参照下文` |
| `report-lime` | `#b3e01c` | `专用色，参照下文` |
| `report-cyan` | `#03b2cb` | `专用色，参照下文` |
| `brand-blue` | `#0007cb` | `品牌色` |
| `semantic-error` | `#c41c1c` | `语义状态` |
| `semantic-success` | `#0bdf50` | `语义状态` |

> 来源页面：intercom.com（首页）、/pricing、/helpdesk、/customers、/helpdesk/inbox。

### 品牌与强调色
- **深灰** ({colors.ink})：系统主色底面。标题、正文字体、主操作按钮胶囊背景——全部为深灰。
- **白色** ({colors.on-primary}): 文字在炭黑色 CTA 上；浮窗卡片的画布背景。
- **Fin橙色** ({colors.fin-orange}): AI 产品强调色。用于 Fin CTA、Fin 标签以及少量 inline 强调时刻。
- **报告橙色** ({colors.report-orange}): 一种稍有差异的橙色，用于报告/分析配色中的产品内 mockup。
- **品牌蓝色** ({colors.brand-blue}): 饱和度高的品牌蓝 (#0007cb) — 用于少量营销插画。

### 界面底色
- **画布** ({colors.canvas}): 默认页面背景 — 浅奶油白 #f5f1ec。
- **表面 1** ({colors.surface-1}): 纯白色 — 用于浮窗卡片（定价、功能、产品 mockup）。
- **表面 2** ({colors.surface-2}): 稍微深一些的奶油色 — 启动折扣横幅、替代行条纹。
- **细线** ({colors.hairline}): 卡片上的 1px 边框 — 浅暖灰色 (#d3cec6)。
- **细线柔和** ({colors.hairline-soft}): FAQ 行之间及页脚列之间的更柔和分隔线。
- **反画布** ({colors.inverse-canvas}): 纯黑色 — 仅用于评价/引述提示条。
- **反表面 1** ({colors.inverse-surface-1}): 亮度提升一级 — 在深色背景下悬停的页脚元素。

### 文字
- **墨色** ({colors.ink}): 所有标题、正文字体、按钮标签 — 炭黑色 #111111。
- **墨色淡化** ({colors.ink-muted}): 次级字体 #626260 — 元数据信息、未选中的定价标签。
- **Ink Subtle** ({colors.ink-subtle}): 三级字体在 #7b7b78 — 尾栏列、辅助文本。
- **Ink Tertiary** ({colors.ink-tertiary}): 四级字体在 #9c9fa5 — 禁用状态、脚注。
- **Inverse Ink** ({colors.inverse-ink}): 白色在黑色背景 — 引用条字体。
- **Inverse Ink Muted** ({colors.inverse-ink-muted}): 浅灰色在黑色背景 — 引用条元数据。

### 语义与报告配色方案（产品内原型）
- **Error Red** ({colors.semantic-error}): 表单验证、破坏性状态。
- **Success Green** ({colors.semantic-success}): 正向状态（也用于 `{colors.report-green}`）。
- **Report Blue** ({colors.report-blue}): 分析图表蓝色。
- **Report Pink** ({colors.report-pink}): 分析图表粉色。
- **Report Lime** ({colors.report-lime}): 分析图表绿色。
- **Report Cyan** ({colors.report-cyan}): 电话国家选择器强调色。

报告配色方案出现在产品 UI 原型内部 — 这些是 Intercom 的产品内图表配色，而非营销表面配色。

## 字体排版

> **中文导读**　标题样张使用 `Saans`，字号 `72px`，字重 `500`，行高 `1.05`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `Saans` | `72px` | `500` | `1.05` | `-2.0px` |
| `display-lg` | `Saans` | `56px` | `500` | `1.1` | `-1.4px` |
| `display-md` | `Saans` | `40px` | `500` | `1.15` | `-0.8px` |
| `headline` | `Saans` | `28px` | `500` | `1.2` | `-0.5px` |
| `card-title` | `Saans` | `22px` | `500` | `1.25` | `-0.3px` |
| `subhead` | `Saans` | `20px` | `400` | `1.4` | `-0.2px` |
| `body-lg` | `Saans` | `18px` | `400` | `1.5` | `-0.1px` |
| `body` | `Saans` | `16px` | `400` | `1.5` | `0` |
| `body-sm` | `Saans` | `14px` | `400` | `1.5` | `0` |
| `caption` | `Saans` | `12px` | `400` | `1.4` | `0` |
| `button` | `Saans` | `15px` | `500` | `1.2` | `0` |
| `eyebrow` | `Saans` | `14px` | `500` | `1.3` | `0` |
| `mono` | `SaansMono` | `13px` | `400` | `1.5` | `0` |

### 字体族

- **Saans** — Intercom 的专有几何无衬线字体，备用 `Saans Fallback, ui-sans-serif, system-ui`。承载标题、正文、眉线和按钮。
- **SaansMono** — 专有等宽字体，备用 `SaansMono Fallback, ui-monospace`。用于产品原型中显示的代码片段内部。

相同字体族承载完整层级。层级由大小 + 字重 + 字距决定，而非字体变更。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 72px | 500 | 1.05 | -2.0px | 最大首屏标题 |
| `{typography.display-lg}` | 56px | 500 | 1.10 | -1.4px | 首屏主视觉标题 |
| `{typography.display-md}` | 40px | 500 | 1.15 | -0.8px | 子章节标题 |
| `{typography.headline}` | 28px | 500 | 1.20 | -0.5px | 价格层级标题，主操作横幅 |
| `{typography.card-title}` | 22px | 500 | 1.25 | -0.3px | 卡片标题，功能卡片 |
| `{typography.subhead}` | 20px | 400 | 1.40 | -0.2px | 引导正文，引言段落 |
| `{typography.body-lg}` | 18px | 400 | 1.50 | -0.1px | 首屏副标题，引导段落 |
| `{typography.body}` | 16px | 400 | 1.50 | 0 | 默认正文 |
| `{typography.body-sm}` | 14px | 400 | 1.50 | 0 | 卡片正文，页脚 |
| `{typography.caption}` | 12px | 400 | 1.40 | 0 | 图注，元数据 |
| `{typography.button}` | 15px | 500 | 1.20 | 0 | 胶囊形/方形按钮标签 |
| `{typography.eyebrow}` | 14px | 500 | 1.30 | 0 | 段落眉标题（句子大小写） |
| `{typography.mono}` | 13px | 400 | 1.50 | 0 | 在 Mockup 中代码使用 SaansMono |

### 排版原则

- **500 字重用于显示文本。** Saans 在 500 处呈现自信但不加粗。
- **负字距随尺寸变化。** -2.0px 在 72px（≈3% 的尺寸），降至 0 在正文。
- **行高在显示文本中收紧，在正文文本中放松。** 1.05 在 display-xl，1.50 在正文。
- **Chrome 中不使用等宽字体。** SaansMono 用于产品 UI；营销 Chrome 仍使用 Saans。
- **眉标题使用句子大小写** 在 14px / 500 字重 —— 无全大写字距。

### 关于字体替代方案

若未使用 Saans，可选用的替代字体包括 **Söhne**（付费）、**Inter**（免费，字重 500）或 **Geist Sans**（免费）。在字重 500 下的 Inter 是最接近的免费替代方案；SaansMono 可通过字重 400 的 **JetBrains Mono** 进行近似。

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
- 卡片内部内边距：定价/功能卡片为 `{spacing.lg}` 24px；评价/折扣卡片为 `{spacing.xl}` 32px；CTA 广告牌为 `{spacing.xxl}` 48px。
- 胶囊按钮内边距：垂直方向 10px，水平方向 18px。

### 网格与容器

- 内容最大宽度约为 1280px。
- 卡片网格在桌面端为 3 列，平板端为 2 列，移动端为 1 列。
- 定价层级网格为 3 列；下方的对比条显示各层级的勾选标记。
- 产品示意图卡片占据完整内容宽度——它们是每个板块的主角。

### 空白空间设计哲学

奶油色画布承担了其他品牌中空白区域的功能。各板块之间通过充足的垂直留白（`{spacing.section}` 96px）以及“抬升至白色”的卡片进行分隔。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0（平铺） | 无阴影，无边框 | 用于正文、首屏文字、页脚 |
| 1（抬升至奶油色） | `{colors.surface-1}` 白色背景置于 `{colors.canvas}` 奶油色背景 | 定价卡片、功能卡片、产品示意图 |
| 2（细线抬升） | `{colors.surface-1}` + 1px `{colors.hairline}` 边框 | 带额外定义的浮动卡片 |
| 3（深色强调） | `{colors.inverse-canvas}` 真正的黑色 | 引用/评价提示条 |

Intercom 不支持阴影效果。深度通过奶油色背景变为白色表面来传达。

### 装饰性深度

- **产品 UI 示意图** 占据每个板块右列或中心区域——这些是截图，而非插画。
- **无大气渐变，无聚光卡片，无粉彩区块。** 奶白 + 白色系统刻意保持克制。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（4px）、`sm`（6px）、`md`（8px）、`lg`（12px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `4px` |
| `sm` | `6px` |
| `md` | `8px` |
| `lg` | `12px` |
| `xl` | `16px` |
| `xxl` | `24px` |
| `pill` | `9999px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 4px | 小型芯片、徽章 |
| `{rounded.sm}` | 6px | 行内标签 |
| `{rounded.md}` | 8px | 所有按钮、表单输入项 |
| `{rounded.lg}` | 12px | 价格卡片、功能卡片、FAQ 行 |
| `{rounded.xl}` | 16px | 产品展示卡片 |
| `{rounded.xxl}` | 24px | 大尺寸 CTA 广告横幅 |
| `{rounded.pill}` | 9999px | 选项卡切换按钮 |
| `{rounded.full}` | 9999px | 头像圆圈 |

### 摄影与插图的几何规则

- 产品 UI 截图主导营销界面；它们位于 `{rounded.xl}` 16px 卡片中。
- 客户 Logo 卡片以小尺寸（~24–32px Logo 高度）呈现于 `{colors.canvas}` 奶油色背景中，无边框。
- 用户评价卡片中的圆形头像使用 `{rounded.full}`，尺寸为 40–48px。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“分派客服会话”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 10px 18px` |
| `button-primary-pressed` | `背景色 {colors.inverse-canvas} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.md}` |
| `button-secondary` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 10px 18px` |
| `button-tertiary` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 10px 18px` |
| `button-fin` | `背景色 {colors.fin-orange} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 10px 18px` |
| `pricing-card` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 24px` |
| `pricing-card-featured` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 24px` |
| `feature-card` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 24px` |
| `product-mockup-card` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.xl} · 内边距 24px` |
| `testimonial-card` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body-lg} · 圆角 {rounded.lg} · 内边距 32px` |
| `customer-logo-tile` | `背景色 {colors.canvas} · 文字色 {colors.ink-muted} · 排版 {typography.caption} · 圆角 {rounded.xs} · 内边距 16px` |
| `text-input` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.md} · 内边距 10px 14px` |
| `text-input-focused` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.md} · 内边距 10px 14px` |
| `pricing-tab-default` | `背景色 {colors.canvas} · 文字色 {colors.ink-muted} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 8px 16px` |
| `pricing-tab-selected` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 8px 16px` |
| `faq-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.md} · 内边距 24px` |
| `cta-banner` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.headline} · 圆角 {rounded.lg} · 内边距 48px` |
| `startup-discount-card` | `背景色 {colors.surface-2} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 32px` |
| `top-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.xs} · 高度 56px` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.ink-muted} · 排版 {typography.caption} · 圆角 {rounded.xs} · 内边距 64px 32px` |

### 按钮

**`button-primary`** — 深灰 CTA。全页面默认的主操作按钮。
- 背景 `{colors.ink}`，文字颜色 `{colors.on-primary}`，排版 `{typography.button}`，内边距 10px 18px，圆角 `{rounded.md}`。
- 按下状态保持在 `button-primary-pressed` 中。

**`button-secondary`** — 奶油色背景上的白色按钮。用于次要 CTA。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.button}`，内边距 10px 18px，圆角 `{rounded.md}`。边框为 1px `{colors.hairline}`。

**`button-tertiary`** — 普通文本按钮。
- 背景 `{colors.canvas}`，文字颜色 `{colors.ink}`，排版 `{typography.button}`，圆角 `{rounded.md}`，内边距 10px 18px。

**`button-fin`** — 金融橙 CTA — 专用于 Fin AI 产品 CTA。
- 背景 `{colors.fin-orange}`，文字颜色 `{colors.on-primary}`，排版 `{typography.button}`，圆角 `{rounded.md}`，内边距 10px 18px。

### 价格标签切换卡

**`pricing-tab-default`** + **`pricing-tab-selected`** — 在 `/pricing` 上的胶囊切换。
- 默认：背景 `{colors.canvas}`，文字 `{colors.ink-muted}`，圆角 `{rounded.pill}`。
- 选中状态：背景 `{colors.surface-1}` 白色，文字 `{colors.ink}` — 选中时抬升至白色。

### 卡片与容器

**`pricing-card`** — 每个层级在 `/pricing` 上。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.body}`，圆角 `{rounded.lg}`，内边距 24px。

**`pricing-card-featured`** — 推荐/精选层级 — 转为灰黑色。
- 背景 `{colors.ink}`，文字 `{colors.on-primary}`，其余结构完全相同。

**`feature-card`** — 通用功能突出展示。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.body}`，圆角 `{rounded.lg}`，内边距 24px。

**`product-mockup-card`** — 主要卡片类型 — 包含高保真产品 UI 截图。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.body}`，圆角 `{rounded.xl}`，内边距 24px。

**`testimonial-card`** — 客户评价，含头像 + 姓名 + 公司名称。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.body-lg}`，圆角 `{rounded.lg}`，内边距 32px。

**`startup-discount-card`** — “初创企业享 90% 折扣” 的渐变卡片。
- 背景 `{colors.surface-2}`，文字颜色 `{colors.ink}`，排版 `{typography.body}`，圆角 `{rounded.lg}`，内边距 32px。

**`customer-logo-tile`** — 客户滚动条中的小卡片。
- 背景 `{colors.canvas}`，文字颜色 `{colors.ink-muted}`，排版 `{typography.caption}`，圆角 `{rounded.xs}`，内边距 16px。

**`cta-banner`** — 页脚附近的位置关闭 CTA 区域。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.headline}`，圆角 `{rounded.lg}`，内边距 48px。

### 输入与表单

**`text-input`** + **`text-input-focused`** — 联系表单和搜索层中的输入字段。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.body}`，圆角 `{rounded.md}`，内边距 10px 14px。

### 常见问题

**`faq-row`** — 价格页常见问题中的可展开折叠项。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，类型 `{typography.body}`，圆角 `{rounded.md}`，内边距 24px。1px `{colors.hairline-soft}` 底部分隔线。

### 导航

**`top-nav`** — 固定的奶油色栏，左侧为 Intercom 标识，导航链接居中，登录 + 注册对齐在右侧。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-sm}`，高度 56px。

### 页脚

**`footer`** — 在 `{colors.canvas}` 奶油色背景上密集排列的链接网格，左侧为 Intercom 标识。
- 背景 `{colors.canvas}`，文字 `{colors.ink-muted}`，字体 `{typography.caption}`，内边距 64px 32px。

## 设计建议与禁忌

> **中文导读**　应用到客服产品时，保持“暖白橙色客服叙事”的视觉层次。用于证券交易前，先复核信息密度与主操作的可见性。

### 做

- 保留 `{colors.canvas}` 奶油色作为系统的基础底色 —— 严禁替换为纯白色。
- 将卡片从奶油色提升至白色 (`{colors.surface-1}`) 以建立层级关系。
- 仅在 Fin AI 产品 CTA 和 Fin 标签上使用 **`button-fin`** Fin Orange。
- 将 Saans 显示字重设为 500，正文字重设为 400。
- 每个部分都以产品 UI 截图作为主角。
- 卡片使用 `{rounded.lg}` 12px，产品 mockup 图片标签使用 `{rounded.xl}` 16px。
- 根据显示尺寸比例应用负字距。

### 不做

- 不使用纯白色作为画布。
- 不将 Fin Orange 用作板块背景或通用主操作按钮。
- 不为浮动卡片添加阴影。
- 不引入第二个显示字体族。
- 不使用胶囊形主操作按钮
- 不使用全大写加字距的眉部文字。
- 不将报告配色推广至品牌级界面底色。
- 不在同一视口内同时使用炭黑 CTA 和 Fin Orange CTA。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 桌面-XL | 1440px | 默认桌面布局 |
| 桌面 | 1280px | 卡片网格保持 3 列布局 |
| 平板 | 1024px | 卡片网格 3 列 → 2 列 |
| 移动端-Lg | 768px | 价格对比变为折叠面板；导航使用汉堡菜单 |
| 移动端 | 480px | 单列布局；display-xl 尺寸缩放至 72px → ~32px |

### 触摸目标

- 所有 CTA 在各视口下保持 ≥40px 的点击高度
- 价格标签标签需保持 ≥40px 的点击高度。
- 表单输入在触控下保持 ≥44px 的点击目标尺寸

### 压缩策略

- **顶部导航**：链接折叠至 768px 下方的汉堡菜单；主操作按钮保持可见。
- **卡片网格**：3 列 → 2 列在 1024px 处，低于 768px 时变为 1 列
- **价格对比**：折叠为按层级的折叠面板，位于 768px 下方。
- **显示类型**：`{typography.display-xl}` 72px 在移动端向 `{typography.display-md}` 40px 缩放。

### 图片行为

- 产品 UI 截图保持宽高比，永不裁剪。
- 滚动条中的客户Logo在 6 及以上屏幕尺寸下可能收缩至 3 及以上尺寸以下 768px。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件，并以其 `components:` 标记名称引用。
2. 在引入一个区块时，首先判断它是否基于 `{colors.canvas}` 奶白（默认）还是抬升至 `{colors.surface-1}` 白色卡片上。
3. 默认正文使用 `{typography.body}` 字重 400。
4. 编辑完成后运行 `npx @google/design.md lint DESIGN.md`。
5. 新增变体作为独立组件条目添加。
6. 将 Fin Orange 视为产品点缀：仅用于 Fin 的操作按钮（CTA）和 Fin 标签。
7. 每个部分以产品截图开头。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- **报告配色** 出现在产品分析仪表板中，这些仪表板嵌入营销原型内；它们被记录以保证完整性，但并非品牌表面配色。
- 表单字段的错误和验证样式在检查页面上不可见。
- 深色模式未被记录，因为营销站点不提供深色主题。
- 帮助台/邮箱产品界面展示了产品内的 UI 状态，而非正式的营销界面元素。
- Saans 和 SaansMono 为专有字体；可接受的开源替代方案为（Inter、Söhne、Geist）。

## 设计词元原值

```yaml
---
version: alpha
name: Intercom-design-analysis
description: "An editorial customer-service marketing canvas built around a soft cream-white ground, charcoal type set in Saans (Intercom's proprietary geometric sans), and a single confident Fin Orange (#ff5600) reserved for the Fin AI brand. Cards live as floating white tiles with thin hairline borders and minimal radii (8–16px). Display headlines run Saans at weight 500 with measured negative tracking. The system reads as a careful, product-led publication: product screenshots dominate, ornament is rare, and the only place chromatic energy enters is the Fin Orange CTA."

colors:
  primary: "#111111"
  on-primary: "#ffffff"
  ink: "#111111"
  ink-muted: "#626260"
  ink-subtle: "#7b7b78"
  ink-tertiary: "#9c9fa5"
  canvas: "#f5f1ec"
  surface-1: "#ffffff"
  surface-2: "#ebe7e1"
  inverse-canvas: "#000000"
  inverse-surface-1: "#313130"
  inverse-ink: "#ffffff"
  inverse-ink-muted: "#9c9fa5"
  hairline: "#d3cec6"
  hairline-soft: "#ebe7e1"
  fin-orange: "#ff5600"
  report-orange: "#fe4c02"
  report-blue: "#65b5ff"
  report-green: "#0bdf50"
  report-pink: "#ff2067"
  report-lime: "#b3e01c"
  report-cyan: "#03b2cb"
  brand-blue: "#0007cb"
  semantic-error: "#c41c1c"
  semantic-success: "#0bdf50"

typography:
  display-xl:
    fontFamily: Saans
    fontSize: 72px
    fontWeight: 500
    lineHeight: 1.05
    letterSpacing: -2.0px
  display-lg:
    fontFamily: Saans
    fontSize: 56px
    fontWeight: 500
    lineHeight: 1.10
    letterSpacing: -1.4px
  display-md:
    fontFamily: Saans
    fontSize: 40px
    fontWeight: 500
    lineHeight: 1.15
    letterSpacing: -0.8px
  headline:
    fontFamily: Saans
    fontSize: 28px
    fontWeight: 500
    lineHeight: 1.20
    letterSpacing: -0.5px
  card-title:
    fontFamily: Saans
    fontSize: 22px
    fontWeight: 500
    lineHeight: 1.25
    letterSpacing: -0.3px
  subhead:
    fontFamily: Saans
    fontSize: 20px
    fontWeight: 400
    lineHeight: 1.40
    letterSpacing: -0.2px
  body-lg:
    fontFamily: Saans
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.50
    letterSpacing: -0.1px
  body:
    fontFamily: Saans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.50
    letterSpacing: 0
  body-sm:
    fontFamily: Saans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.50
    letterSpacing: 0
  caption:
    fontFamily: Saans
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.40
    letterSpacing: 0
  button:
    fontFamily: Saans
    fontSize: 15px
    fontWeight: 500
    lineHeight: 1.20
    letterSpacing: 0
  eyebrow:
    fontFamily: Saans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.30
    letterSpacing: 0
  mono:
    fontFamily: SaansMono
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.50
    letterSpacing: 0

rounded:
  xs: 4px
  sm: 6px
  md: 8px
  lg: 12px
  xl: 16px
  xxl: 24px
  pill: 9999px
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
  button-primary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 10px 18px
  button-primary-pressed:
    backgroundColor: "{colors.inverse-canvas}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
  button-secondary:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 10px 18px
  button-tertiary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 10px 18px
  button-fin:
    backgroundColor: "{colors.fin-orange}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 10px 18px
  pricing-card:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: 24px
  pricing-card-featured:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: 24px
  feature-card:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: 24px
  product-mockup-card:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.xl}"
    padding: 24px
  testimonial-card:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body-lg}"
    rounded: "{rounded.lg}"
    padding: 32px
  customer-logo-tile:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-muted}"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
    padding: 16px
  text-input:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: 10px 14px
  text-input-focused:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: 10px 14px
  pricing-tab-default:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-muted}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 8px 16px
  pricing-tab-selected:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 8px 16px
  faq-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: 24px
  cta-banner:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.headline}"
    rounded: "{rounded.lg}"
    padding: 48px
  startup-discount-card:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: 32px
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.xs}"
    height: 56px
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-muted}"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
    padding: 64px 32px
---
```
