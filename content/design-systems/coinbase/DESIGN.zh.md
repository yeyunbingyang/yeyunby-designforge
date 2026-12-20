# Coinbase · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　蓝色曲线从白色底板中浮现。总额优先，细节放在较小的数值行中。

Coinbase 的风格像一个机构金融品牌，恰好涉足加密货币交易——其营销界面沉静、以纯白为底、编辑式间距布局，几乎呈现单色调。品牌唯一的视觉张力是 **Coinbase Blue**（`{colors.primary}` — #0052ff），使用极为克制：仅用于每一个主操作按钮（pill）、品牌标识和行内强调链接。除此之外，整个系统以纯白底色、墨色文字、柔和灰阶层级条，以及深近黑色的编辑区背景（`{colors.surface-dark}` — #0a0b0d）构成，用于全屏产品原型主视觉（hero）。

字体搭配中，首屏标题使用 **CoinbaseDisplay**，正文、副标题和导航使用 **CoinbaseSans**。Display 字体采用 **weight 400**——并非交易平台常见的 700+ 字重。这一选择传达出编辑式沉稳与机构信任感，而非金融科技的紧迫感。

页面节奏呈现三种模式：明亮的白色编辑区、柔和的灰阶层级条，以及带有分层产品 UI 原型卡片的 **全屏深色编辑区主视觉（hero）**。其中，带有悬浮仪表盘原型的深色主视觉是唯一最突出的组件。

**关键特性：**
- 唯一强调色：`{colors.primary}`（#0052ff Coinbase Blue），用于所有主操作按钮、品牌标识和行内品牌链接。使用极为克制。
- 适度的字重显示 — CoinbaseDisplay 字重 400，永不 700+。
- 编辑性胶囊形状：每个 CTA 均为 `{rounded.pill}` (100px)，每个资产图标为 `{rounded.full}`，每个卡片为 `{rounded.xl}` (24px）。无尖角。
- 全屏深色首屏搭配悬浮产品 UI 卡片：`{component.hero-band-dark}` 加内嵌 `{component.product-ui-card-dark}` 模拟图是品牌的最强标志性组合。
- 交易语义：`{colors.semantic-up}` (#05b169) 与 `{colors.semantic-down}` (#cf202f) —— 仅文本颜色，绝不使用背景填充。
- 96px 部分节奏 —— 有充足的编辑性节奏。

## 配色

> **中文导读**　先看主色 `#0052ff`，再对照以下色值在背景、文字和操作中的分工。`primary`（#0052ff）、`primary-active`（#003ecc）、`primary-disabled`（#a8b8cc）、`ink`（#0a0b0d）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#0052ff` | `主要操作` |
| `primary-active` | `#003ecc` | `主要操作` |
| `primary-disabled` | `#a8b8cc` | `主要操作` |
| `ink` | `#0a0b0d` | `文字与图形` |
| `body` | `#5b616e` | `正文` |
| `body-strong` | `#0a0b0d` | `正文` |
| `muted` | `#7c828a` | `次要信息` |
| `muted-soft` | `#a8acb3` | `次要信息` |
| `hairline` | `#dee1e6` | `细边线` |
| `hairline-soft` | `#eef0f3` | `细边线` |
| `canvas` | `#ffffff` | `画布` |
| `surface-soft` | `#f7f7f7` | `界面表面` |
| `surface-card` | `#ffffff` | `界面表面` |
| `surface-strong` | `#eef0f3` | `界面表面` |
| `surface-dark` | `#0a0b0d` | `界面表面` |
| `surface-dark-elevated` | `#16181c` | `界面表面` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-dark-soft` | `#a8acb3` | `对应背景上的前景色` |
| `semantic-up` | `#05b169` | `语义状态` |
| `semantic-down` | `#cf202f` | `语义状态` |
| `accent-yellow` | `#f4b000` | `强调` |

### 品牌与强调色
- **Coinbase Blue** (`{colors.primary}` — #0052ff)：唯一品牌色。所有主操作按钮胶囊、Coinbase 标识以及内联品牌链接均使用此色。
- **Coinbase Blue Active** (`{colors.primary-active}` — #003ecc)：主按钮按下状态加深。
- **Coinbase Blue Disabled** (`{colors.primary-disabled}` — #a8b8cc)：禁用 CTA 的淡蓝色调。
- **Accent Yellow** (`{colors.accent-yellow}` — #f4b000)：一个次要品牌点缀色，极稀少地用于特征卡片内比特币/资产图标填充。仅作示意，非操作色。

### 界面底色
- **画布色** (`{colors.canvas}` — #ffffff)：页面的默认背景色。
- **Surface Soft** (`{colors.surface-soft}` — #f7f7f7)：微妙的交替条带背景。
- **Surface Strong** (`{colors.surface-strong}` — #eef0f3)：次要按钮、搜索胶囊、资产图标板后方的浅灰色填充。
- **界面底色深色** (`{colors.surface-dark}` — #0a0b0d): 深近黑色画布，用于全屏深色首屏主视觉和CTA条。与`{colors.ink}`相同的十六进制值——页面底色和文字颜色共享该值。
- **界面底色深色浮起** (`{colors.surface-dark-elevated}` — #16181c): 亮度提升一级，用于深色首屏主视觉中悬浮的产品UI示例卡片。

### 轻线
- **细线**（`{colors.hairline}` — #dee1e6）：在白色背景上的默认 1px 分隔线。
- **细线柔和** (`{colors.hairline-soft}` — #eef0f3): 更浅的分隔线——与`{colors.surface-strong}`相同的十六进制值。

### 文字
- **墨色** (`{colors.ink}` — #0a0b0d): 标题展示、主导航、正文强调。
- **正文** (`{colors.body}` — #5b616e): 默认运行文本——略偏冷的灰色。
- **正文加粗** (`{colors.body-strong}` — #0a0b0d): 与墨色相同，用于更强的强调。
- **弱化色** (`{colors.muted}` — #7c828a): 副标题、面包屑导航、页脚次级元素。
- **弱化色柔和** (`{colors.muted-soft}` — #a8acb3): 禁用链接文字。
- **主色上的文字** (`{colors.on-primary}` — #ffffff): 白色文字在Coinbase蓝CTA上。
- **深色背景上的文字** (`{colors.on-dark}` — #ffffff): 白色文字在深色首屏主视觉上。
- **深色背景柔和文字** (`{colors.on-dark-soft}` — #a8acb3): 淡灰白色，用于深色背景上的次要文字。

### 交易语义
- **语义上涨** (`{colors.semantic-up}` — #05b169): “价格上涨”绿色，仅文字颜色。
- **语义下跌** (`{colors.semantic-down}` — #cf202f): “价格下跌”红色，仅文字颜色。

## 字体排版

> **中文导读**　标题样张使用 `'Coinbase Display', -apple-system, system-ui, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif`，字号 `80px`，字重 `400`，行高 `1.0`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-mega` | `'Coinbase Display', -apple-system, system-ui, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif` | `80px` | `400` | `1.0` | `-2px` |
| `display-xl` | `'Coinbase Display', sans-serif` | `64px` | `400` | `1.0` | `-1.6px` |
| `display-lg` | `'Coinbase Display', sans-serif` | `52px` | `400` | `1.0` | `-1.3px` |
| `display-md` | `'Coinbase Display', sans-serif` | `44px` | `400` | `1.09` | `-1px` |
| `display-sm` | `'Coinbase Sans', sans-serif` | `36px` | `400` | `1.11` | `-0.5px` |
| `title-lg` | `'Coinbase Sans', sans-serif` | `32px` | `400` | `1.13` | `-0.4px` |
| `title-md` | `'Coinbase Sans', sans-serif` | `18px` | `600` | `1.33` | `0` |
| `title-sm` | `'Coinbase Sans', sans-serif` | `16px` | `600` | `1.25` | `0` |
| `body-md` | `'Coinbase Sans', sans-serif` | `16px` | `400` | `1.5` | `0` |
| `body-strong` | `'Coinbase Sans', sans-serif` | `16px` | `700` | `1.5` | `0` |
| `body-sm` | `'Coinbase Sans', sans-serif` | `14px` | `400` | `1.5` | `0` |
| `caption` | `'Coinbase Sans', sans-serif` | `13px` | `400` | `1.5` | `0` |
| `caption-strong` | `'Coinbase Sans', sans-serif` | `12px` | `600` | `1.5` | `0` |
| `number-display` | `'Coinbase Mono', 'Coinbase Sans', monospace` | `18px` | `500` | `1.4` | `0` |
| `button` | `'Coinbase Sans', sans-serif` | `16px` | `600` | `1.15` | `0` |
| `nav-link` | `'Coinbase Sans', sans-serif` | `14px` | `500` | `1.4` | `0` |

### 字体族
系统使用 **CoinbaseDisplay**（首屏主视觉），**CoinbaseSans**（正文、导航、图注、按钮），**CoinbaseIcons**（图标字体），以及 **CoinbaseMono** 用于表格数值数据。降级栈：`-apple-system, system-ui, "Segoe UI", Roboto, Helvetica, Arial, sans-serif`。

展示区与正文区的划分具有功能性：CoinbaseDisplay 仅承载首屏标题；CoinbaseSans 负责其余内容。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-mega}` | 80px | 400 | 1.0 | -2px | 首页主视觉 h1 |
| `{typography.display-xl}` | 64px | 400 | 1.0 | -1.6px | 附属主视觉 |
| `{typography.display-lg}` | 52px | 400 | 1.0 | -1.3px | 段落标题 |
| `{typography.display-md}` | 44px | 400 | 1.09 | -1px | CTA 区标题 |
| `{typography.display-sm}` | 36px | 400 | 1.11 | -0.5px | 子段落标题 — 使用 CoinbaseSans |
| `{typography.title-lg}` | 32px | 400 | 1.13 | -0.4px | 卡片组标题 |
| `{typography.title-md}` | 18px | 600 | 1.33 | 0 | 组件标题、资产行主文本 |
| `{typography.title-sm}` | 16px | 600 | 1.25 | 0 | 列表标签 |
| `{typography.body-md}` | 16px | 400 | 1.5 | 0 | 默认正文 |
| `{typography.body-strong}` | 16px | 700 | 1.5 | 0 | 加粗正文 |
| `{typography.body-sm}` | 14px | 400 | 1.5 | 0 | 底部正文 |
| `{typography.caption}` | 13px | 400 | 1.5 | 0 | 图片图注 |
| `{typography.caption-strong}` | 12px | 600 | 1.5 | 0 | 标签胶囊文本 |
| `{typography.number-display}` | 18px | 500 | 1.4 | 0 | 资产价格、百分比变动 — 使用 CoinbaseMono |
| `{typography.button}` | 16px | 600 | 1.15 | 0 | 标准 CTA 胶囊形 |
| `{typography.nav-link}` | 14px | 500 | 1.4 | 0 | 顶部导航菜单项 |

### 排版原则
- **显示字重保持为 400。** 最具辨识度的排版选择 —— 传达“稳定机构品牌”而非“交易平台紧迫感”。
- **仅在显示文本中使用负字距。** 显示文本采用 -1px 到 -2px 的字距；正文保持 0。
- **所有数字均使用 CoinbaseMono。** 资产价格、百分比变动 —— 任何表格内容均使用 CoinbaseMono。

### 关于字体替代方案
CoinbaseDisplay、CoinbaseSans 和 CoinbaseMono 均为 Coinbase 字体授权产品。
- **CoinbaseDisplay → Inter** 在字重 400、字距 -1.5% 时使用。
- **CoinbaseSans → Inter** 在字重 400/600 时使用。
- **CoinbaseMono → JetBrains Mono** 或 **Geist Mono** 在字重 500 时使用。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（4px）、`xs`（8px）、`sm`（12px）、`base`（16px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `4px` |
| `xs` | `8px` |
| `sm` | `12px` |
| `base` | `16px` |
| `md` | `20px` |
| `lg` | `24px` |
| `xl` | `32px` |
| `xxl` | `48px` |
| `section` | `96px` |

### 间距系统
- **基线单位：** 4px。
- **代币：** `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.base}` 16px · `{spacing.md}` 20px · `{spacing.lg}` 24px · `{spacing.xl}` 32px · `{spacing.xxl}` 48px · `{spacing.section}` 96px。
- **板块间距：** 每个主要内容板块为 `{spacing.section}`（96px）。
- **卡片内部间距：** 特性卡片和产品 UI 模板为 `{spacing.xl}`（32px）。

### 网格与容器
- **最大内容宽度：** 约 1200px，居中显示。首屏摄影全屏覆盖。
- **正文内容：** 单列 12 网格布局。
- **特性卡片网格：** 在桌面端首屏分屏为 2 列，收益网格为 3 列。
- **底部：** 桌面端采用 6 列链接列表。

### 空白空间设计哲学
丰富的编辑节奏——更接近彭博社或《金融时报》而非交易看板。96px 之间；卡片位于带内时彼此间距为 24px。密度存在于登录墙之后，而非营销页面上。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 平面 | 无阴影，无边框 | 80%的界面底色 |
| 超细边框 | 1px `{colors.hairline}` | 白色背景上的功能卡片轮廓 |
| 软阴影 | `0 4px 12px rgba(0, 0, 0, 0.04)` | 单层阴影——悬停状态下的卡片 |
| 摄影风格 | 全屏产品-UI 模拟图 | 首屏深度 |

### 装饰性深度
- **深色首屏中嵌套的产品-UI 卡片** 是最具辨识度的装饰模式——一个`{component.product-ui-card-dark}`浮于更深的底图之上，常伴有第二张较小卡片以倾斜角度重叠。
- **几何品牌插画** 在原本应有阴影的位置提供示意性深度。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（4px）、`sm`（8px）、`md`（12px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `4px` |
| `sm` | `8px` |
| `md` | `12px` |
| `lg` | `16px` |
| `xl` | `24px` |
| `pill` | `100px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 保留（实际上未使用） |
| `{rounded.xs}` | 4px | 行内标签 |
| `{rounded.sm}` | 8px | 紧凑行布局 |
| `{rounded.md}` | 12px | 表单输入框 |
| `{rounded.lg}` | 16px | 中等尺寸卡片 |
| `{rounded.xl}` | 24px | 功能卡片、产品-UI 模拟图、定价层级 |
| `{rounded.pill}` | 100px | 所有 CTA 按钮、搜索胶囊、徽章 |
| `{rounded.full}` | 9999px | 资产图标圆圈、头像 |

胶囊形用于交互元素，容器使用 24px 圆角，图标为完整圆形。无尖角。

## 组件与状态

> **中文导读**　以 `top-nav-light` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“资产组合回看”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `top-nav-light` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.nav-link} · 高度 64px` |
| `top-nav-on-dark` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.nav-link} · 高度 64px` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 12px 20px · 高度 44px` |
| `button-primary-active` | `背景色 {colors.primary-active} · 文字色 {colors.on-primary} · 圆角 {rounded.pill}` |
| `button-primary-disabled` | `背景色 {colors.primary-disabled} · 文字色 {colors.on-primary} · 圆角 {rounded.pill}` |
| `button-secondary-light` | `背景色 {colors.surface-strong} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 12px 20px · 高度 44px` |
| `button-secondary-dark` | `背景色 {colors.surface-dark-elevated} · 文字色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 12px 20px · 高度 44px` |
| `button-outline-on-dark` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 11px 19px · 高度 44px` |
| `button-tertiary-text` | `背景色 transparent · 文字色 {colors.primary} · 排版 {typography.button}` |
| `button-pill-cta` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 16px 32px · 高度 56px` |
| `hero-band-dark` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.display-mega} · 内边距 96px` |
| `hero-band-light` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-mega} · 内边距 96px` |
| `product-ui-card-dark` | `背景色 {colors.surface-dark-elevated} · 文字色 {colors.on-dark} · 圆角 {rounded.xl} · 内边距 32px` |
| `product-ui-card-light` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.xl} · 内边距 32px` |
| `feature-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.title-md} · 圆角 {rounded.xl} · 内边距 32px` |
| `asset-row` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.body-md} · 内边距 16px 0` |
| `price-up-cell` | `背景色 transparent · 文字色 {colors.semantic-up} · 排版 {typography.number-display}` |
| `price-down-cell` | `背景色 transparent · 文字色 {colors.semantic-down} · 排版 {typography.number-display}` |
| `pricing-tier-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 32px` |
| `pricing-tier-featured` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 32px` |
| `cta-band-dark` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.display-lg} · 内边距 96px` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 14px 16px · 高度 48px` |
| `search-input-pill` | `背景色 {colors.surface-strong} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.pill} · 内边距 12px 20px · 高度 44px` |
| `badge-pill` | `背景色 {colors.surface-strong} · 文字色 {colors.ink} · 排版 {typography.caption-strong} · 圆角 {rounded.pill} · 内边距 4px 12px` |
| `asset-icon-circular` | `背景色 {colors.surface-strong} · 圆角 {rounded.full} · size 32px` |
| `footer-light` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-sm} · 内边距 64px 48px` |
| `footer-link` | `背景色 transparent · 文字色 {colors.body} · 排版 {typography.body-sm}` |
| `legal-band` | `背景色 {colors.canvas} · 文字色 {colors.muted} · 排版 {typography.caption}` |

### 顶部导航

**`top-nav-light`** — 白色页面上的默认顶部导航栏。背景 `{colors.canvas}`，文字 `{colors.ink}`，高度 64px。布局：左侧为 Coinbase 标识，右侧为水平主菜单（加密货币 / 个人 / 企业 / 机构 / 开发者 / 公司），右侧包含搜索图标 + 地球图标 + 登录 + 注册 CTA。

**`top-nav-on-dark`** — 在深色首屏背景上的顶部导航栏。背景 `{colors.surface-dark}`，文字 `{colors.on-dark}`。布局相同。

### 按钮

**`button-primary`** — 具有标志性的 Coinbase 蓝色胶囊。背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体 `{typography.button}`（16px / 600），内边距 12px × 20px，高度 44px，圆角 `{rounded.pill}`（100px）。

**`button-primary-active`** — 点击状态。背景 `{colors.primary-active}`，更深的蓝色。

**`button-primary-disabled`** — 淡蓝色色调。背景 `{colors.primary-disabled}`。光标不可用。

**`button-secondary-light`** — 在白色背景上使用柔和灰色次级元素。背景 `{colors.surface-strong}`，文字 `{colors.ink}`，与胶囊形状一致。

**`button-secondary-dark`** — 用于深色首屏背景。背景 `{colors.surface-dark-elevated}`，文字 `{colors.on-dark}`，与胶囊形状一致。

**`button-outline-on-dark`** — 透明胶囊，带有白色边框。背景透明，文字 `{colors.on-dark}`，1px 白色边框。

**`button-tertiary-text`** — 行内文本链接。背景透明，文字 `{colors.primary}`，字体 `{typography.button}`。

**`button-pill-cta`** — 首页首屏主视觉中使用的更大胶囊型主操作按钮（“立即开始”）。采用相同的 Coinbase Blue 色彩搭配，但高度为 56px，内边距为 16px × 32px，以展现更坚定的姿态。

### 首屏带状区域

**`hero-band-dark`** — 标志性的全屏深色首屏。背景色 `{colors.surface-dark}`，文字色 `{colors.on-dark}`，全屏叠加的产品 UI 模拟卡片。标题左对齐使用 `{typography.display-mega}`（80px / 400），副标题使用 `{typography.body-md}`，包含两个主操作按钮。

**`hero-band-light`** — 用于财富和探索页面的白色画布变体。背景色 `{colors.canvas}`，文字色 `{colors.ink}`。结构相同，采用浅色调。

### 卡片

**`product-ui-card-dark`** — 浮动的产品 UI 模拟卡片。背景色 `{colors.surface-dark-elevated}`，文字色 `{colors.on-dark}`，圆角为 `{rounded.xl}`（24px）。内边距为 32px。通常以 2-3 堆叠的卡片形式呈现，轻微旋转，模拟分层仪表盘效果。

**`product-ui-card-light`** — 用于探索页面资产卡片的浅色画布变体。背景色 `{colors.canvas}`，文字色 `{colors.ink}`，几何结构相同，带有 1px 的细线边框。

**`feature-card`** — 用于 3 列和 2 列网格中。背景色 `{colors.canvas}`，文字色 `{colors.ink}`，字体类型 `{typography.title-md}`，圆角为 `{rounded.xl}`，内边距为 32px。

### 交易界面

**`asset-row`** — 资产列表中的横向行（探索、财富页面）。背景透明，带有 1px 的细线分隔线。布局：左侧为 32px 圆形资产图标，资产名称与币种，价格列在 `{typography.number-display}`，变化率列在 24h，变化值为 `{component.price-up-cell}` 或 `{component.price-down-cell}`。

**`price-up-cell`** + **`price-down-cell`** — 行内价格变动单元格。仅颜色 — `{typography.number-display}` 中绿色或红色文字，无背景填充。

**`asset-icon-circular`** — 资产图标后方的圆形面板。背景 `{colors.surface-strong}`，圆角 `{rounded.full}`，直径 32px。

### 价格

**`pricing-tier-card`** — 开发平台上的标准定价层级。背景 `{colors.canvas}`，圆角 `{rounded.xl}`，内边距 32px，1px 线条边框。布局：层级名称 + 价格 + 功能清单 + CTA 胶囊。

**`pricing-tier-featured`** — 特色层级。背景 `{colors.surface-dark}`，文字 `{colors.on-dark}`。相同结构，深色调 — 视觉反差表示“突出选择”，无需彩色条带。

### 表单

**`text-input`** — 标准文本输入框。背景 `{colors.canvas}`，文字 `{colors.ink}`，圆角 `{rounded.md}`（12px），内边距 14px × 16px，高度 48px，1px 线条边框。聚焦时，边框加粗为 2px Coinbase Blue。

**`search-input-pill`** — 胶囊形搜索栏。背景 `{colors.surface-strong}`，圆角 `{rounded.pill}`，内边距 12px × 20px，高度 44px。

### 标签与徽章

**`badge-pill`** — 用于部分标签的小型大写胶囊（“INSTITUTIONAL”、“REGULATED”）。背景 `{colors.surface-strong}`，文字 `{colors.ink}`，类型 `{typography.caption-strong}`，圆角 `{rounded.pill}`。

### CTA / 页脚

**`cta-band-dark`** — 页脚前的“掌控你的资金”条带。背景 `{colors.surface-dark}`，文字 `{colors.on-dark}`，垂直内边距 96px。居中标题 + 两个 CTA。

**`footer-light`** — 封闭白色画布页脚。背景 `{colors.canvas}`，文字 `{colors.body}`。6 列链接列表。

**`footer-link`** — 页脚单个链接。背景透明，文字 `{colors.body}`。

**`legal-band`** — 页脚列下方的底条。所有文字 `{colors.muted}`，字号 `{typography.caption}`。

## 设计建议与禁忌

> **中文导读**　应用到资产概览时，保持“亮蓝白底金融简报”的视觉层次。用于复古收藏展前，先复核信息密度与主操作的可见性。

### 做
- 保留 `{colors.primary}`（Coinbase Blue）用于主要 CTA、品牌标志、品牌图标插图、行内强调链接。
- 将每个 CTA 设为 `{rounded.pill}`（100px）；每个资产图标设为 `{rounded.full}`。
- 保持 CoinbaseDisplay 头部标题字重为 400。
- 以深色/浅色条带轮转作为页面节奏。
- 所有数值均使用 CoinbaseMono 字体，字重为 `{typography.number-display}`。
- 每个深色主视觉均搭配一层叠式的产物品类 UI 模板卡片堆叠。

### 不做
- 不引入次级品牌色。Coinbase Blue 是唯一行动色；交易绿/红仅作语义使用。
- 不加粗展示文本——展示文本字重为 400；加粗会改变品牌语调。
- 不添加阴影层级——系统仅有一个阴影层级。
- 不在 CTA 上使用尖锐的 `{rounded.none}`（0px）。
- 不在同一个标题中混用 CoinbaseDisplay 和 CoinbaseSans。
- 不将交易绿/红用作按钮背景。
- 不从第三方组件（Cookie 同意、OneTrust）中提取 CTA 颜色。品牌 CTA 颜色应是实际产品 CTA 中显示的颜色，而非注入的弹窗中的颜色。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 640px | 首屏 h1 80→40px；功能卡片网格 1列及以上；资产行堆叠；导航折叠为汉堡菜单；分层产品 UI 卡片折叠为单张卡片。 |
| 平板端 | 640–1024px | 首屏 h1 64px；功能卡片网格 2列及以上；资产行保持横向但压缩列宽。 |
| 台式机端 | 1024–1280px | 全屏首屏 h1 80px；功能卡片网格 3列及以上；完整资产行布局。 |
| 宽屏 | > 1280px | 内容高度限制在 1200px；首屏摄影图全屏展示。 |

### 触摸目标
- 主操作按钮胶囊形 44px 高度 — 符合 WCAG AAA 标准。
- 更大的首屏胶囊按钮 (`{component.button-pill-cta}`) 在 56px — 远超 AAA 标准。
- 资产图标圆圈 32px — 边界值；内边距 8px 行形成有效 48px 触摸区域。
- 搜索胶囊按钮 44px 高度 — 符合 AAA 标准。

### 压缩策略
- 顶部导航在 768px 以下切换为汉堡菜单面板。注册 CTA 保持可见。
- 首屏 h1 逐级缩小：80 → 64 → 52 → 44 → 36px 在最小屏幕尺寸上。
- 分层产品 UI 模拟卡片从 2-3 堆叠状态在移动端折叠为单张卡片。
- 价格层级行：3列及以上 → 2列及以上 → 1列及以上。
- 移动端资产行垂直堆叠：顶部为股票代码行，下方为价格与变动行。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦于一个组件。直接引用 YAML 键。
2. 新的 CTA 默认为 `{rounded.pill}` (100px)；新的图标面板默认为 `{rounded.full}`。卡片使用 `{rounded.xl}`。
3. 变体作为独立条目存在于`components:`区块内。
4. 统一使用 `{token.refs}`，不直接写入十六进制色值。
5. 悬停状态从未被记录。仅包含默认状态和激活/按下状态。
6. CoinbaseDisplay 400 用于显示，CoinbaseSans 400/600/700 用于正文。CoinbaseMono 用于所有数字。
7. Coinbase Blue 保持稀有——每组仅出现一个或两个蓝色时刻。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- CoinbaseDisplay、CoinbaseSans、CoinbaseMono已获授权；Inter和JetBrains Mono为已记录的替代方案。
- 产品内交易界面（订单簿、图表、订单表单）设有登录墙——本文件仅涵盖营销内容。
- 动画时长超出范围。
- 超出聚焦范围的表单验证状态在捕获界面中不可见。
- 强调黄色仅出现在比特币资产图标插图中；标注为仅用于插图。

## 设计词元原值

```yaml
---
version: alpha
name: Coinbase-design-analysis
description: An institutional-grade crypto exchange whose marketing surfaces read like a quietly-confident financial-services brand. The base canvas is pure white; Coinbase Blue (`#0052ff`) is the single brand voltage, used scarcely on primary CTAs, signature glyphs, and inline accent moments. Type runs Coinbase's licensed CoinbaseDisplay (display) and CoinbaseSans (body) at modest weights — display sits at weight 400 not 700, signaling editorial calm rather than fintech-bombastic. Page rhythm rotates between bright white sections, soft gray elevation bands, and full-bleed dark editorial heroes (`#0a0b0d`) carrying product-ui mockup cards. Iconography is geometric and minimal; depth comes from card-on-card layering, never decorative shadows.

colors:
  primary: "#0052ff"
  primary-active: "#003ecc"
  primary-disabled: "#a8b8cc"
  ink: "#0a0b0d"
  body: "#5b616e"
  body-strong: "#0a0b0d"
  muted: "#7c828a"
  muted-soft: "#a8acb3"
  hairline: "#dee1e6"
  hairline-soft: "#eef0f3"
  canvas: "#ffffff"
  surface-soft: "#f7f7f7"
  surface-card: "#ffffff"
  surface-strong: "#eef0f3"
  surface-dark: "#0a0b0d"
  surface-dark-elevated: "#16181c"
  on-primary: "#ffffff"
  on-dark: "#ffffff"
  on-dark-soft: "#a8acb3"
  semantic-up: "#05b169"
  semantic-down: "#cf202f"
  accent-yellow: "#f4b000"

typography:
  display-mega:
    fontFamily: "'Coinbase Display', -apple-system, system-ui, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
    fontSize: 80px
    fontWeight: 400
    lineHeight: 1.0
    letterSpacing: -2px
  display-xl:
    fontFamily: "'Coinbase Display', sans-serif"
    fontSize: 64px
    fontWeight: 400
    lineHeight: 1.0
    letterSpacing: -1.6px
  display-lg:
    fontFamily: "'Coinbase Display', sans-serif"
    fontSize: 52px
    fontWeight: 400
    lineHeight: 1.0
    letterSpacing: -1.3px
  display-md:
    fontFamily: "'Coinbase Display', sans-serif"
    fontSize: 44px
    fontWeight: 400
    lineHeight: 1.09
    letterSpacing: -1px
  display-sm:
    fontFamily: "'Coinbase Sans', sans-serif"
    fontSize: 36px
    fontWeight: 400
    lineHeight: 1.11
    letterSpacing: -0.5px
  title-lg:
    fontFamily: "'Coinbase Sans', sans-serif"
    fontSize: 32px
    fontWeight: 400
    lineHeight: 1.13
    letterSpacing: -0.4px
  title-md:
    fontFamily: "'Coinbase Sans', sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.33
    letterSpacing: 0
  title-sm:
    fontFamily: "'Coinbase Sans', sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: 0
  body-md:
    fontFamily: "'Coinbase Sans', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-strong:
    fontFamily: "'Coinbase Sans', sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.5
    letterSpacing: 0
  body-sm:
    fontFamily: "'Coinbase Sans', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  caption:
    fontFamily: "'Coinbase Sans', sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  caption-strong:
    fontFamily: "'Coinbase Sans', sans-serif"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.5
    letterSpacing: 0
  number-display:
    fontFamily: "'Coinbase Mono', 'Coinbase Sans', monospace"
    fontSize: 18px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  button:
    fontFamily: "'Coinbase Sans', sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.15
    letterSpacing: 0
  nav-link:
    fontFamily: "'Coinbase Sans', sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0

rounded:
  none: 0px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  pill: 100px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  base: 16px
  md: 20px
  lg: 24px
  xl: 32px
  xxl: 48px
  section: 96px

components:
  top-nav-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.nav-link}"
    height: 64px
  top-nav-on-dark:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.nav-link}"
    height: 64px
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 12px 20px
    height: 44px
  button-primary-active:
    backgroundColor: "{colors.primary-active}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.pill}"
  button-primary-disabled:
    backgroundColor: "{colors.primary-disabled}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.pill}"
  button-secondary-light:
    backgroundColor: "{colors.surface-strong}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 12px 20px
    height: 44px
  button-secondary-dark:
    backgroundColor: "{colors.surface-dark-elevated}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 12px 20px
    height: 44px
  button-outline-on-dark:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 11px 19px
    height: 44px
  button-tertiary-text:
    backgroundColor: transparent
    textColor: "{colors.primary}"
    typography: "{typography.button}"
  button-pill-cta:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 16px 32px
    height: 56px
  hero-band-dark:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-mega}"
    padding: 96px
  hero-band-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-mega}"
    padding: 96px
  product-ui-card-dark:
    backgroundColor: "{colors.surface-dark-elevated}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.xl}"
    padding: 32px
  product-ui-card-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    padding: 32px
  feature-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.title-md}"
    rounded: "{rounded.xl}"
    padding: 32px
  asset-row:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    padding: 16px 0
  price-up-cell:
    backgroundColor: transparent
    textColor: "{colors.semantic-up}"
    typography: "{typography.number-display}"
  price-down-cell:
    backgroundColor: transparent
    textColor: "{colors.semantic-down}"
    typography: "{typography.number-display}"
  pricing-tier-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: 32px
  pricing-tier-featured:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: 32px
  cta-band-dark:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-lg}"
    padding: 96px
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 14px 16px
    height: 48px
  search-input-pill:
    backgroundColor: "{colors.surface-strong}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.pill}"
    padding: 12px 20px
    height: 44px
  badge-pill:
    backgroundColor: "{colors.surface-strong}"
    textColor: "{colors.ink}"
    typography: "{typography.caption-strong}"
    rounded: "{rounded.pill}"
    padding: 4px 12px
  asset-icon-circular:
    backgroundColor: "{colors.surface-strong}"
    rounded: "{rounded.full}"
    size: 32px
  footer-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
    padding: 64px 48px
  footer-link:
    backgroundColor: transparent
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
  legal-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.muted}"
    typography: "{typography.caption}"
---
```
