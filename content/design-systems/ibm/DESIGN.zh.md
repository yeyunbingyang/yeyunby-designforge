# IBM · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　直角网格和蓝色操作块构成稳定的企业界面，单元格边缘对齐以承载多列数据。

IBM 的营销系统是 **Carbon Design System** 的忠实应用 — IBM 的开源企业级设计系统。主导底色为 `{colors.canvas}` 纯白色，`{colors.surface-1}` 浅灰色用于层级，`{colors.ink}`（#161616）用于文字，IBM 蓝色 `{colors.primary}`（#0f62fe）作为唯一品牌强调色

核心选择是 **平面几何**：每一个 CTA、每一个卡片、每一个输入框、每一个容器均使用方形角 (`{rounded.none}` 0px)，搭配细 1px 边框。不存在胶囊形圆角、无软阴影、无氛围渐变。该系统是工程化设计，而非风格化设计

**IBM Plex Sans** 覆盖完整的字体层级。显示尺寸（76 / 60 / 42px）采用字重 **300** —— IBM 的标志性轻盈显示处理，使 76px 比竞争对手 700 字重的显示更显沉稳。正文字体采用字重 400，搭配 `letter-spacing: 0.16px`（碳材质的精准细节）和行高 1.50。整体语气显得谨慎、技术化且值得信赖。

系统极少使用色彩 —— IBM 蓝色用于链接、主操作按钮以及罕见的全屏 CTA 广告。其余非白色背景均采用灰黑色（Charcoal）。结果是兼具企业级质感又不失灵活：严谨、轻盈且刻意克制。

**关键特性：**
- **Carbon Design System** —— IBM 的营销铬色即为 Carbon。按钮为方形，输入框为带底边的方形，圆角保持在 0px。
- **轻盈显示字体**：Plex Sans 在字重 300 下用于 42–76px 的标题，是品牌的字体标志性特征。
- **单一强调色**：`{colors.primary}` IBM 蓝色用于所有链接、主操作按钮以及 CTA 广告。系统中不使用第二套品牌色。
- 白色背景 + 浅灰色（`{colors.surface-1}`）+ 灰黑色（`{colors.ink}`）覆盖 95% 类表面。
- 底部转为深灰（`{colors.inverse-canvas}` #161616）—— 页面断点之上唯一的深色背景。
- 卡片层级由 1px 的细线和背景色变化体现，从不依赖阴影。
- 正文中的 `letter-spacing: 0.16px` 是碳材质的精准细节——微正字距是品牌语调的一部分。
- 页面节奏：工具栏 → 顶部导航 → 首屏主视觉（轻字重标题）→ 功能卡片网格 → 客户Logo滚动条 → 企业功能行 → 培训部分 → 新闻简报 / 登录CTA → 深色底部。

## 配色

> **中文导读**　先看主色 `#0f62fe`，再对照以下色值在背景、文字和操作中的分工。`primary`（#0f62fe）、`on-primary`（#ffffff）、`ink`（#161616）、`ink-muted`（#525252）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#0f62fe` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `ink` | `#161616` | `文字与图形` |
| `ink-muted` | `#525252` | `文字与图形` |
| `ink-subtle` | `#8c8c8c` | `文字与图形` |
| `canvas` | `#ffffff` | `画布` |
| `surface-1` | `#f4f4f4` | `界面表面` |
| `surface-2` | `#e0e0e0` | `界面表面` |
| `inverse-canvas` | `#161616` | `反色` |
| `inverse-surface-1` | `#262626` | `反色` |
| `inverse-ink` | `#ffffff` | `反色` |
| `inverse-ink-muted` | `#c6c6c6` | `反色` |
| `hairline` | `#e0e0e0` | `细边线` |
| `hairline-strong` | `#161616` | `细边线` |
| `blue-60` | `#0043ce` | `专用色，参照下文` |
| `blue-80` | `#002d9c` | `专用色，参照下文` |
| `blue-hover` | `#0050e6` | `专用色，参照下文` |
| `semantic-success` | `#24a148` | `语义状态` |
| `semantic-warning` | `#f1c21b` | `语义状态` |
| `semantic-error` | `#da1e28` | `语义状态` |
| `semantic-info` | `#0f62fe` | `语义状态` |

> 来源页面：ibm.com（首页），/software/ai-productivity，/consulting，/products/cloud-pak-for-aiops，/products/bare-metal-servers，community.ibm.com。

### 品牌与强调色
- **IBM蓝**（{colors.primary}）：唯一的品牌强调色。链接、主操作按钮、CTA横幅背景、聚焦环。
- **蓝 60**（{colors.blue-60}）：链接悬停状态。
- **蓝 80**（{colors.blue-80}）：按下状态的主按钮。
- **蓝悬停**（{colors.blue-hover}）：主按钮的悬停状态。

### 界面底色
- **画布** ({colors.canvas})：默认页面背景。
- **背景色 1**（{colors.surface-1}）：浅灰（#f4f4f4）——输入框、交替行条纹、细微部分分隔线。
- **背景色 2**（{colors.surface-2}）：稍深灰（#e0e0e0）——禁用字段、分隔线以细线填充。
- **细线**（{colors.hairline}）：卡片、输入框、分隔线的 1px 边框。
- **Hairline Strong** ({colors.hairline-strong}): 1px 黑色下划线用于聚焦输入框（Carbon 的标志性聚焦处理）。
- **Inverse Canvas** ({colors.inverse-canvas}): 黑色 #161616 — 页脚底色。
- **Inverse Surface 1** ({colors.inverse-surface-1}): 比 Inverse Canvas 略浅一步 — 页脚列分隔线、悬停页脚项。

### 文字
- **Ink** ({colors.ink}): 所有标题及强调正文字体 — 黑色 #161616。
- **Ink Muted** ({colors.ink-muted}): 次级字体在 #525252 — 元数据、副标题、页脚正文。
- **Ink Subtle** ({colors.ink-subtle}): 三级字体在 #8c8c8c — 禁用状态、辅助文本、字幕。
- **Inverse Ink** ({colors.inverse-ink}): 白色在黑色背景上 — 页脚标题。
- **Inverse Ink Muted** ({colors.inverse-ink-muted}): 浅灰色在黑色背景上 — 页脚正文。

### 语义色
- **Success Green** ({colors.semantic-success}): Carbon 绿色-50 — 成功状态。
- **Warning Yellow** ({colors.semantic-warning}): Carbon 黄色-30 — 警告状态。
- **Error Red** ({colors.semantic-error}): Carbon 红色-60 — 错误状态；危险按钮背景。
- **Info Blue** ({colors.semantic-info}): 与主色相同 — 信息标签。

## 字体排版

> **中文导读**　标题样张使用 `IBM Plex Sans`，字号 `76px`，字重 `300`，行高 `1.17`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `IBM Plex Sans` | `76px` | `300` | `1.17` | `-0.5px` |
| `display-lg` | `IBM Plex Sans` | `60px` | `300` | `1.17` | `-0.4px` |
| `display-md` | `IBM Plex Sans` | `42px` | `300` | `1.2` | `0` |
| `headline` | `IBM Plex Sans` | `32px` | `400` | `1.25` | `0` |
| `card-title` | `IBM Plex Sans` | `24px` | `400` | `1.33` | `0` |
| `subhead` | `IBM Plex Sans` | `20px` | `400` | `1.4` | `0` |
| `body-lg` | `IBM Plex Sans` | `18px` | `400` | `1.5` | `0` |
| `body` | `IBM Plex Sans` | `16px` | `400` | `1.5` | `0.16px` |
| `body-sm` | `IBM Plex Sans` | `14px` | `400` | `1.29` | `0.16px` |
| `body-emphasis` | `IBM Plex Sans` | `14px` | `600` | `1.29` | `0.16px` |
| `caption` | `IBM Plex Sans` | `12px` | `400` | `1.33` | `0.32px` |
| `button` | `IBM Plex Sans` | `14px` | `400` | `1.29` | `0.16px` |
| `eyebrow` | `IBM Plex Sans` | `14px` | `400` | `1.29` | `0.16px` |

### 字体族

- **IBM Plex Sans** — IBM 的开源专有字体（可自由使用）。几何风格，略带人文主义，专为企业 UI 设计。备用字体：`Helvetica Neue, Arial, sans-serif`。

同一字体族承载显示文本、正文和小标题——不存在显示文本与正文的配对。层级通过 **字重 + 字号** 实现，而非通过字体族的更换。Plex Sans 也遵循 SIL 开源字体许可证，属于本列表中最容易在实施中替换的自定义字体。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 76px | 300 | 1.17 | -0.5px | 最大首屏标题 |
| `{typography.display-lg}` | 60px | 300 | 1.17 | -0.4px | 小节开头标题 |
| `{typography.display-md}` | 42px | 300 | 1.20 | 0 | 子小节标题、首屏卡片标题 |
| `{typography.headline}` | 32px | 400 | 1.25 | 0 | 卡片集合标题、常见问题分类 |
| `{typography.card-title}` | 24px | 400 | 1.33 | 0 | 特性卡片标题 |
| `{typography.subhead}` | 20px | 400 | 1.40 | 0 | 显示标题旁的引导正文 |
| `{typography.body-lg}` | 18px | 400 | 1.50 | 0 | 首屏副标题、引导段落 |
| `{typography.body}` | 16px | 400 | 1.50 | 0.16px | 默认正文 |
| `{typography.body-sm}` | 14px | 400 | 1.29 | 0.16px | 卡片正文、页脚列 |
| `{typography.body-emphasis}` | 14px | 600 | 1.29 | 0.16px | 选中标签、强调的正文行 |
| `{typography.caption}` | 12px | 400 | 1.33 | 0.32px | 小标题、元信息、工具栏 |
| `{typography.button}` | 14px | 400 | 1.29 | 0.16px | 所有按钮标签 |
| `{typography.eyebrow}` | 14px | 400 | 1.29 | 0.16px | 小节顶部标题（Carbon 避免使用强烈顶部标题；采用句子大小写 14px） |

### 排版原则

- **轻量化显示是品牌语调**。Plex Sans 字重 300 用于 76px 标题，显得沉稳权威——若改为 700，则会看起来像其他企业网站一样
- **Carbon的`letter-spacing: 0.16px`** 在正文尺寸上是一个精准细节。不要移除它。
- **营销界面不使用单字体**（Plex Mono 存在，但仅存在于产品界面中）。
- **标题字型采用句子大小写 14px** — Carbon 避免了其他企业品牌常见的全大写字距标题。
- **行高在展示层级收紧，在正文层级放松**：在 display-xl 时为 1.17，在正文时为 1.50 — 与尺寸成比例。

### 关于字体替代方案

IBM Plex Sans 是 **免费且开源**（SIL OFL 许可）的，可在 Google Fonts 获取。这是推荐的实现方式。Plex 字体族还包括 Plex Mono 和 Plex Serif，若出现更复杂的排版需求可扩展使用。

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

- **基础单位**：4px（Carbon 的标志性 4 像素网格）。
- **令牌（前言部分）**：`{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 24px · `{spacing.xl}` 32px · `{spacing.xxl}` 48px · `{spacing.section}` 96px。
- 卡片内部内边距：特性卡片为 `{spacing.lg}` 24px；产品卡片为 `{spacing.xl}` 32px；首屏卡片和 CTA 弹窗为 `{spacing.xxl}` 48px。
- 按钮内边距：垂直方向 12px，水平方向 16px —— 符合 Carbon 规范。
- 表单输入框内边距：垂直方向 11px，水平方向 16px。

### 网格与容器

- Carbon 的首屏主视觉在桌面端采用 16 列网格，缩放至平板 / 移动端的 8 / 4 列。
- 最大内容宽度约为 1584px（Carbon 的最大网格断点）。
- 卡片网格在桌面端为 4 列以上，在平板端为 2 列以上，在移动端为 1 列以上。
- 客户 Logo 滚动条使用固定宽度的方块在弹性行中排列，小屏幕视口下水平滚动。

### 空白空间设计哲学

Carbon 采用精确对齐到 4 像素网格作为其空白系统。各部分之间通过细灰行（`{colors.surface-1}`）分隔，而非大垂直间距。内容设计紧凑——IBM 的客户期望页面上看到大量内容，而非大量空白。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0（扁平） | 无阴影，无边框 | 用于正文、首屏文本、页脚正文的默认样式 |
| 1（极细线） | 在画布上显示 1px `{colors.hairline}` 边框 | 用于功能卡片、输入框、列表项 |
| 2（表面抬升） | 在画布上显示 `{colors.surface-1}` 背景 | 用于交替行横幅、悬停卡片 |
| 3（聚焦环） | 显示 2px `{colors.primary}` 轮廓 + 1px `{colors.hairline-strong}` 下划线 | 用于聚焦的输入框、聚焦的按钮 |

Carbon 在营销场景中避免使用阴影效果——深度通过表面变化和 1px 极细线实现。例外是产品 / 应用界面（Carbon 在文档中为提升面板定义了阴影色值），但营销站点几乎不使用阴影效果。

### 装饰性深度

- **柔和的蓝色渐变背景** 出现在部分首屏插图后方 — 一种淡淡的蓝到白的晕染，使画布更温暖，又不干扰标题呈现。
- **无氛围深度。** 无聚光灯卡片，无粉色调区块，无渐变面板。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（2px）、`sm`（4px）、`md`（6px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `2px` |
| `sm` | `4px` |
| `md` | `6px` |
| `lg` | `8px` |
| `pill` | `9999px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 默认 —— 每个按钮、卡片、输入框、容器 |
| `{rounded.xs}` | 2px | 小型徽章（罕见例外） |
| `{rounded.sm}` | 4px | 头像圆圈转为方形，下拉菜单 |
| `{rounded.md}` | 6px | （极少使用；为完整性保留记录） |
| `{rounded.lg}` | 8px | （极少使用；为完整性保留记录） |
| `{rounded.pill}` | 9999px | 状态胶囊、产品界面中的徽章（营销中罕见） |

品牌坚持使用平直的 0px 圆角。其他配色仅用于产品/移动端界面，很少出现在营销场景中。

### 摄影与插图的几何规则

- IBM 交替使用摄影（人物、硬件、跑车）和抽象插画（几何网格、点状图案）。
- 图片边框为平直 —— 无圆角。
- 客户Logo方块置于 `{rounded.none}` 0px 方块上，带有细窄的 1px 边框。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“分配企业工单”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.none} · 内边距 12px 16px` |
| `button-primary-pressed` | `背景色 {colors.blue-80} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.none}` |
| `button-secondary` | `背景色 {colors.ink} · 文字色 {colors.inverse-ink} · 排版 {typography.button} · 圆角 {rounded.none} · 内边距 12px 16px` |
| `button-tertiary` | `背景色 {colors.canvas} · 文字色 {colors.primary} · 排版 {typography.button} · 圆角 {rounded.none} · 内边距 12px 16px` |
| `button-ghost` | `背景色 {colors.canvas} · 文字色 {colors.primary} · 排版 {typography.button} · 圆角 {rounded.none} · 内边距 12px 16px` |
| `button-danger` | `背景色 {colors.semantic-error} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.none} · 内边距 12px 16px` |
| `feature-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none} · 内边距 24px` |
| `feature-card-elevated` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none} · 内边距 24px` |
| `product-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none} · 内边距 32px` |
| `hero-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-md} · 圆角 {rounded.none} · 内边距 48px` |
| `cta-banner` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.headline} · 圆角 {rounded.none} · 内边距 48px` |
| `text-input` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none} · 内边距 11px 16px` |
| `text-input-focused` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none} · 内边距 11px 16px` |
| `text-input-error` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none} · 内边距 11px 16px` |
| `newsletter-input` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none} · 内边距 11px 16px` |
| `product-tab` | `背景色 {colors.canvas} · 文字色 {colors.ink-muted} · 排版 {typography.body-sm} · 圆角 {rounded.none} · 内边距 16px 20px` |
| `product-tab-selected` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-emphasis} · 圆角 {rounded.none} · 内边距 16px 20px` |
| `resource-tile` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.none} · 内边距 16px` |
| `customer-logo-tile` | `背景色 {colors.canvas} · 文字色 {colors.ink-muted} · 排版 {typography.caption} · 圆角 {rounded.none} · 内边距 24px` |
| `top-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.none} · 高度 48px` |
| `utility-bar` | `背景色 {colors.surface-1} · 文字色 {colors.ink-muted} · 排版 {typography.caption} · 圆角 {rounded.none} · 高度 32px` |
| `footer` | `背景色 {colors.inverse-canvas} · 文字色 {colors.inverse-ink-muted} · 排版 {typography.body-sm} · 圆角 {rounded.none} · 内边距 64px 32px` |

### 按钮

**`button-primary`** —— 固蓝色主操作按钮。所有页面的默认主色。
- 背景 `{colors.primary}`，文字颜色 `{colors.on-primary}`，排版 `{typography.button}`，内边距 12px 16px，圆角 `{rounded.none}`。
- 按下状态见 `button-primary-pressed`，背景切换为 `{colors.blue-80}`。

**`button-secondary`** — 实心深灰按钮 — Carbon 的“次要”处理方式。
- 背景 `{colors.ink}`，文字颜色 `{colors.inverse-ink}`，排版 `{typography.button}`，内边距 12px 16px，圆角 `{rounded.none}`。

**`button-tertiary`** — 白色按钮，带蓝色 1px 边框 + 蓝色文字。用于三级操作按钮。
- 背景 `{colors.canvas}`，文字 `{colors.primary}`，类型 `{typography.button}`，圆角 `{rounded.none}`，内边距 12px 16px。（实现中的边框：1px `{colors.primary}`。）

**`button-ghost`** — 纯文本 + 箭头，无背景，直到悬停。
- 背景 `{colors.canvas}`，文字颜色 `{colors.primary}`，排版 `{typography.button}`，圆角 `{rounded.none}`，内边距 12px 16px。

**`button-danger`** — Carbon 的破坏性变体。
- 背景 `{colors.semantic-error}`，文字颜色 `{colors.on-primary}`，排版 `{typography.button}`，圆角 `{rounded.none}`，内边距 12px 16px。

### 卡片与容器

**`feature-card`** — 首页和产品页的默认功能高亮卡片。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，类型 `{typography.body}`，圆角 `{rounded.none}`，内边距 24px。描边为 1px `{colors.hairline}`。

**`feature-card-elevated`** — 在 `{colors.surface-1}` 背景上保持相同形状 — 用于最新内容轮播中的“推荐”卡片。
- 背景 `{colors.surface-1}`，其余结构完全相同。

**`product-card`** — 更大的产品展示卡片。
- 背景 `{colors.canvas}`，文字颜色 `{colors.ink}`，排版 `{typography.body}`，圆角 `{rounded.none}`，内边距 32px。

**`hero-card`** — 首屏主视觉卡片，采用轻量级标题、正文和操作按钮。
- 背景 `{colors.canvas}`，文字颜色 `{colors.ink}`，排版 `{typography.display-md}`，圆角 `{rounded.none}`，内边距 48px。

**`cta-banner`** — 首屏底部靠近底部的全宽蓝色主操作面板。
- 背景 `{colors.primary}`，文字颜色 `{colors.on-primary}`，排版 `{typography.headline}`，圆角 `{rounded.none}`，内边距 48px。

**`resource-tile`** — 较小的文章/案例研究卡片。
- 背景 `{colors.canvas}`，文字颜色 `{colors.ink}`，排版 `{typography.body-sm}`，圆角 `{rounded.none}`，内边距 16px。

**`customer-logo-tile`** — 首页客户滚动条中的单个卡片（如法拉利、辉瑞等）。
- 背景 `{colors.canvas}`，文字 `{colors.ink-muted}`，字体 `{typography.caption}`，圆角 `{rounded.none}`，内边距 24px。1px 线条边框。

### 输入与表单

**`text-input`** + **`text-input-focused`** + **`text-input-error`** — 卡尔森的输入控件描边。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.body}`，圆角 `{rounded.none}`，内边距 11px 16px。
- 聚焦状态将底部 1px 线条替换为 2px `{colors.primary}` 下划线（卡尔森的标志性聚焦处理）。
- 错误状态添加 2px `{colors.semantic-error}` 底部下划线。

**`newsletter-input`** — 首页的“保持连接”新闻订阅卡片。
- 背景 `{colors.surface-1}`，文字 `{colors.ink}`，字体 `{typography.body}`，圆角 `{rounded.none}`，内边距 11px 16px。相邻提交按钮为 `button-primary`。

### 选项卡

**`product-tab`** + **`product-tab-selected`** — 产品页面和首页“推荐”轮播中的水平选项卡条。
- 默认：背景 `{colors.canvas}`，文字 `{colors.ink-muted}`，圆角 `{rounded.none}`，内边距 16px 20px。底部 1px 线条。
- 选中：背景 `{colors.canvas}`，文字 `{colors.ink}`，字重 `{typography.body-emphasis}`，底部 2px `{colors.primary}` 下划线。内边距和圆角保持一致。

### 导航

**`top-nav`** — 顶部带有IBM标志的白色粘性条，左侧为IBM标志，中部为导航分类，右侧为搜索/登录图标。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-sm}`，高度 48px。1px 为底部细线。

**`utility-bar`** — 顶部导航上方的细灰色横带，包含位置切换、联系方式、搜索快捷方式。
- 背景 `{colors.surface-1}`，文字 `{colors.ink-muted}`，字体 `{typography.caption}`，高度 32px。

### 页脚

**`footer`** — 深灰底栏 (`{colors.inverse-canvas}`)，IBM 字样位于左侧，5–6 列为小标题字号链接。页面断开处唯一的反色背景。
- 背景 `{colors.inverse-canvas}`，文字 `{colors.inverse-ink-muted}`，字体 `{typography.body-sm}`，内边距 64px 32px。

## 设计建议与禁忌

> **中文导读**　应用到企业软件时，保持“企业蓝直角网格”的视觉层次。用于自由拼贴前，先复核信息密度与主操作的可见性。

### 做

- 在所有CTA、卡片、输入框和容器中使用 `{rounded.none}` 0px。扁平方形风格是品牌特征。
- 显示尺寸（42px及以上）使用Plex Sans字重 300，正文使用字重 400。避免加粗标题。
- 保留 `{colors.primary}` IBM蓝用于主要CTA、链接、聚焦输入下划线和CTA横幅。不得用于卡片背景或标题栏颜色。
- 将 `letter-spacing: 0.16px` 应用于正文尺寸。这是Carbon设计的精准细节，也是字体语调的一部分。
- 使用背景色变化（`canvas` → `surface-1`）和 1px 细线来构建卡片层级。跳过阴影效果。
- 页眉和小节标签统一使用句子大小写——Carbon拒绝全大写字距。
- 在页脚处仅反转为 `{colors.inverse-canvas}`；页面其余部分保持浅色。

### 不做

- 不对按钮、卡片或输入框添加圆角。即使 4px 的圆角也会破坏 Carbon 的设计风格。
- 不要加粗显示标题。Plex Sans 以 300 字重呈现才是品牌语调；700 字重会让其显得通用。
- 不要在文档规定的柔和蓝色首屏渐变之外添加氛围深度（如渐变背景、阴影、氛围叠加层）。
- 不得引入第二个品牌色。IBM 蓝色是唯一的色彩强调色；状态语义使用文档规定的绿色/黄色/红色。
- 不得用 Inter 或 Helvetica 替代 IBM Plex Sans，除非保留 `letter-spacing: 0.16px` 和 300 字重的显示处理。
- 不要使用胶囊形按钮。Carbon 使用方形圆角；胶囊形按钮会被视为不同品牌。
- 不要使用加粗且字距拉伸的标题行。Carbon 的标题行采用 14px 字重的句子大小写。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 最大值 | 1584px | Carbon 最大网格；栏间距扩展 |
| 桌面-XL | 1312px | 默认桌面布局 |
| 桌面 | 1056px | 卡片网格保持 4 列布局 |
| 平板 | 672px | 卡片网格从 4 列变为 2 列；导航变为汉堡菜单 |
| 移动端 | 320px | 单列布局；display-xl 尺寸缩放 76px → ~32px |

### 触摸目标

- 碳素规范：48px 最小点击目标。按钮和输入控件在触摸视口上保持 48px。
- 顶部导航链接在触摸时从 36px 增长到 48px 点击高度。
- 选项卡条行保持 48px 点击高度。

### 压缩策略

- **顶部导航**：链接收缩为一个汉堡菜单叠加在 672px 之下。徽标和搜索图标保留在栏上。
- **工具栏**：隐藏在 672px 之下以回收垂直空间。
- **卡片网格**：4 到 2 在 1056px 处 → 1 在 672px 之下。
- **显示类型**：`{typography.display-xl}` 76px 在移动端向 42px 缩放，同时保持字重为 300 的处理。
- **页脚**：6 列链接网格 → 3 列在平板端 → 1 列在移动端。

### 图片行为

- 滚动横幅中的客户Logo保持宽高比，可能在 672px 之下折叠为 2 行滚动。
- 首屏插图按比例缩放；在 672px 之下时可能堆叠在标题上方，而非与标题并列。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件，并以其 `components:` 标记名称引用。
2. 默认正文使用 `{typography.body}`，字重为 400，字距为 `letter-spacing: 0.16px`。不要移除字距。
3. 在引入新模块时，需决定其位于`{colors.canvas}`（默认）还是`{colors.surface-1}`（替代带）。双面节奏即为节奏。
4. 编辑完成后运行 `npx @google/design.md lint DESIGN.md`。
5. 新增变体作为独立组件条目 (`button-primary-pressed`, `text-input-error`, `text-input-focused`)。
6. 将 IBM 蓝色视为稀缺色：链接、主操作按钮、CTA 广告栏、聚焦下划线。超出这些范围的均为漂移。
7. 抵制圆角设计。若设计师要求 4px 圆角，说明品牌正在偏离 Carbon 设计语言。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- IBM 的产品界面（Cloud Pak、Watson、DataCap）采用了更丰富的 Carbon 组件（数据表格、图表单元格、面包屑导航、上下文菜单），这些组件在所检查的营销页面中并不存在——这些组件存在于 Carbon 文档中，而非营销页面提取内容中。
- 表单字段的错误提示与验证样式在 Carbon 文档中有明确说明，但所检查的页面未呈现错误状态。
- 深色模式在 Carbon 文档中被定义为 Gray-100 主题，但在这些营销页面中并未体现——仅页脚实现了反色，完整的深色主题是 Carbon 一个独立的配色方案，未在此处提取。
- community.ibm.com 子域名使用了不同的界面风格（community-platform 白标），其效果接近 Carbon 但并不严格遵循——所记录的系统规范仅适用于 ibm.com 正式站点。

## 设计词元原值

```yaml
---
version: alpha
name: IBM-design-analysis
description: "An enterprise-marketing canvas faithful to Carbon Design System: white surfaces, charcoal type, IBM Blue (#0f62fe) as the single confident accent, and a deliberately flat-square aesthetic where corners stay at 0–4px. Type runs IBM Plex Sans at light weight 300 for display sizes (a brand signature) and 400/600 for body and emphasis. Cards live as thin-bordered tiles with no shadow; sections separate via subtle gray rows. The chrome is square, the typography is light, and the only color in the system is one assertive blue — the result reads as old-world enterprise gravitas reframed for the cloud era."

colors:
  primary: "#0f62fe"
  on-primary: "#ffffff"
  ink: "#161616"
  ink-muted: "#525252"
  ink-subtle: "#8c8c8c"
  canvas: "#ffffff"
  surface-1: "#f4f4f4"
  surface-2: "#e0e0e0"
  inverse-canvas: "#161616"
  inverse-surface-1: "#262626"
  inverse-ink: "#ffffff"
  inverse-ink-muted: "#c6c6c6"
  hairline: "#e0e0e0"
  hairline-strong: "#161616"
  blue-60: "#0043ce"
  blue-80: "#002d9c"
  blue-hover: "#0050e6"
  semantic-success: "#24a148"
  semantic-warning: "#f1c21b"
  semantic-error: "#da1e28"
  semantic-info: "#0f62fe"

typography:
  display-xl:
    fontFamily: IBM Plex Sans
    fontSize: 76px
    fontWeight: 300
    lineHeight: 1.17
    letterSpacing: -0.5px
  display-lg:
    fontFamily: IBM Plex Sans
    fontSize: 60px
    fontWeight: 300
    lineHeight: 1.17
    letterSpacing: -0.4px
  display-md:
    fontFamily: IBM Plex Sans
    fontSize: 42px
    fontWeight: 300
    lineHeight: 1.20
    letterSpacing: 0
  headline:
    fontFamily: IBM Plex Sans
    fontSize: 32px
    fontWeight: 400
    lineHeight: 1.25
    letterSpacing: 0
  card-title:
    fontFamily: IBM Plex Sans
    fontSize: 24px
    fontWeight: 400
    lineHeight: 1.33
    letterSpacing: 0
  subhead:
    fontFamily: IBM Plex Sans
    fontSize: 20px
    fontWeight: 400
    lineHeight: 1.40
    letterSpacing: 0
  body-lg:
    fontFamily: IBM Plex Sans
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.50
    letterSpacing: 0
  body:
    fontFamily: IBM Plex Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.50
    letterSpacing: 0.16px
  body-sm:
    fontFamily: IBM Plex Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.29
    letterSpacing: 0.16px
  body-emphasis:
    fontFamily: IBM Plex Sans
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.29
    letterSpacing: 0.16px
  caption:
    fontFamily: IBM Plex Sans
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.33
    letterSpacing: 0.32px
  button:
    fontFamily: IBM Plex Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.29
    letterSpacing: 0.16px
  eyebrow:
    fontFamily: IBM Plex Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.29
    letterSpacing: 0.16px

rounded:
  none: 0px
  xs: 2px
  sm: 4px
  md: 6px
  lg: 8px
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
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 12px 16px
  button-primary-pressed:
    backgroundColor: "{colors.blue-80}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
  button-secondary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.inverse-ink}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 12px 16px
  button-tertiary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 12px 16px
  button-ghost:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 12px 16px
  button-danger:
    backgroundColor: "{colors.semantic-error}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 12px 16px
  feature-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 24px
  feature-card-elevated:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 24px
  product-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 32px
  hero-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-md}"
    rounded: "{rounded.none}"
    padding: 48px
  cta-banner:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.headline}"
    rounded: "{rounded.none}"
    padding: 48px
  text-input:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 11px 16px
  text-input-focused:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 11px 16px
  text-input-error:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 11px 16px
  newsletter-input:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 11px 16px
  product-tab:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-muted}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"
    padding: 16px 20px
  product-tab-selected:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-emphasis}"
    rounded: "{rounded.none}"
    padding: 16px 20px
  resource-tile:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"
    padding: 16px
  customer-logo-tile:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-muted}"
    typography: "{typography.caption}"
    rounded: "{rounded.none}"
    padding: 24px
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"
    height: 48px
  utility-bar:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink-muted}"
    typography: "{typography.caption}"
    rounded: "{rounded.none}"
    height: 32px
  footer:
    backgroundColor: "{colors.inverse-canvas}"
    textColor: "{colors.inverse-ink-muted}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"
    padding: 64px 32px
---
```
