# Composio · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　用电蓝线条连接暗色节点。连接状态、权限和执行结果分别占用一行。

Composio 的营销网站看起来像一个严肃的开发者基础设施品牌——在氛围上更接近 Vercel 或 Stripe Docs，而非典型的 AI 工具初创公司。页面底色为近黑色 `{colors.canvas}` (#0f0f0f)，白色文字与单一的深电蓝色 **深电蓝色** (`{colors.primary}` — #0007cd) 共同构成，承载主页 hero 区域的所有主要 CTA、品牌标识以及氛围光效。

字体采用 **abcDiatype** 作为单一无衬线字体族，覆盖标题、正文、导航和图注。标题字重为 500 —— 自信但不夸张。代码块和终端模拟图切换为 JetBrains Mono。

页面节奏是单一体的：从上到下采用深色画布，通过卡片表面的细微层级变化实现层次感。品牌最鲜明的视觉特征是一个 **四栏终端风格模拟图** —— 一个 2×2 的网格，包含深色代码/输出面板，其背后有一束中央的蓝色光晕。

**关键特性：**
- 单一强调色：`{colors.primary}` (#0007cd)，用于主要 CTA、品牌标识和光晕效果。
- 单一无衬线字体族：abcDiatype 负责所有非代码内容（代码部分使用 JetBrains Mono）。
- 深色单一体画布：`{colors.canvas}` 从上到下贯穿；深度通过 `{colors.surface-card}` 和 `{colors.surface-card-elevated}` 的亮度层级变化实现。
- 首屏主视觉：2×2 的代码/输出面板网格是品牌标志。
- 紧凑胶囊形状：CTA按钮位于 `{rounded.md}` (8px)，而非完整胶囊 —— 开发工具语境。
- 聚焦光晕氛围背景：在主视觉内容后方中心呈现径向蓝色光晕。
- 96px 段落节奏。

## 配色

> **中文导读**　先看主色 `#0007cd`，再对照以下色值在背景、文字和操作中的分工。`primary`（#0007cd）、`primary-active`（#0005a3）、`primary-glow`（#1a26ff）、`ink`（#ffffff）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#0007cd` | `主要操作` |
| `primary-active` | `#0005a3` | `主要操作` |
| `primary-glow` | `#1a26ff` | `主要操作` |
| `ink` | `#ffffff` | `文字与图形` |
| `body` | `#a8a8a8` | `正文` |
| `body-strong` | `#ffffff` | `正文` |
| `muted` | `#888888` | `次要信息` |
| `muted-soft` | `#666666` | `次要信息` |
| `hairline` | `#222222` | `细边线` |
| `hairline-soft` | `#1a1a1a` | `细边线` |
| `hairline-strong` | `#333333` | `细边线` |
| `canvas` | `#0f0f0f` | `画布` |
| `canvas-deep` | `#000000` | `画布` |
| `surface-card` | `#181818` | `界面表面` |
| `surface-card-elevated` | `#222222` | `界面表面` |
| `surface-strong` | `#2a2a2a` | `界面表面` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `accent-cyan` | `#00d4ff` | `强调` |
| `accent-violet` | `#7b3aed` | `强调` |
| `semantic-error` | `#ff4d4d` | `语义状态` |
| `semantic-success` | `#33d17a` | `语义状态` |

### 品牌与强调色
- **Composio Blue** (`{colors.primary}` — #0007cd)：主操作按钮、品牌文字、聚焦光晕中心。
- **Composio Blue Active** (`{colors.primary-active}` — #0005a3)：点击状态。
- **Spotlight Glow Tone** (`{colors.primary-glow}` — #1a26ff)：用于径向氛围光晕内部的更亮蓝色。
- **Accent Cyan** (`{colors.accent-cyan}` — #00d4ff)：在数据流可视化中少量使用。
- **Accent Violet** (`{colors.accent-violet}` — #7b3aed)：仅在特定产品图示内部使用。

### 界面底色
- **Canvas** (`{colors.canvas}` — #0f0f0f)：页面底色 —— 接近黑色。
- **Canvas Deep** (`{colors.canvas-deep}` — #000000)：纯黑色，用于终端模拟网格和代码块。
- **Surface Card** (`{colors.surface-card}` — #181818)：默认内容卡片。
- **Surface Card Elevated** (`{colors.surface-card-elevated}` — #222222)：终端面板、次级按钮。
- **Surface Strong** (`{colors.surface-strong}` — #2a2a2a)：下拉菜单。

### 轻线
- **Hairline** (`{colors.hairline}` — #222222)：默认 1px 分隔线。
- **Hairline Soft** (`{colors.hairline-soft}` — #1a1a1a)：更浅的分隔线。
- **Hairline Strong** (`{colors.hairline-strong}` — #333333): 更粗的面板边框。

### 文字
- **Ink** (`{colors.ink}` — #ffffff): 用于显示标题。
- **Body** (`{colors.body}` — #a8a8a8): 默认正文文本——浅灰色。
- **Body Strong** (`{colors.body-strong}` — #ffffff): 与 Ink 相同。
- **Muted** (`{colors.muted}` — #888888): 副标题、面包屑导航。
- **Muted Soft** (`{colors.muted-soft}` — #666666): 禁用状态的文本。
- **On Primary** (`{colors.on-primary}` — #ffffff): 蓝色主操作按钮上的白色文字。

### 语义色
- **Success** (`{colors.semantic-success}` — #33d17a): “在线”、“活跃”状态指示。
- **Error** (`{colors.semantic-error}` — #ff4d4d): 表单验证错误。

## 字体排版

> **中文导读**　标题样张使用 `'abcDiatype', ui-sans-serif, system-ui, sans-serif`，字号 `72px`，字重 `500`，行高 `1.05`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-mega` | `'abcDiatype', ui-sans-serif, system-ui, sans-serif` | `72px` | `500` | `1.05` | `-2.16px` |
| `display-xl` | `'abcDiatype', ui-sans-serif, system-ui, sans-serif` | `56px` | `500` | `1.05` | `-1.68px` |
| `display-lg` | `'abcDiatype', ui-sans-serif, system-ui, sans-serif` | `44px` | `500` | `1.1` | `-1.32px` |
| `display-md` | `'abcDiatype', ui-sans-serif, system-ui, sans-serif` | `32px` | `500` | `1.15` | `-0.96px` |
| `display-sm` | `'abcDiatype', ui-sans-serif, system-ui, sans-serif` | `24px` | `500` | `1.25` | `-0.5px` |
| `title-md` | `'abcDiatype', ui-sans-serif, system-ui, sans-serif` | `18px` | `600` | `1.4` | `0` |
| `title-sm` | `'abcDiatype', ui-sans-serif, system-ui, sans-serif` | `16px` | `600` | `1.4` | `0` |
| `body-md` | `'abcDiatype', ui-sans-serif, system-ui, sans-serif` | `16px` | `400` | `1.5` | `0` |
| `body-sm` | `'abcDiatype', ui-sans-serif, system-ui, sans-serif` | `14px` | `400` | `1.5` | `0` |
| `caption` | `'abcDiatype', ui-sans-serif, system-ui, sans-serif` | `13px` | `400` | `1.4` | `0` |
| `caption-uppercase` | `'abcDiatype', ui-sans-serif, system-ui, sans-serif` | `11px` | `600` | `1.4` | `0.88px` |
| `code` | `'JetBrains Mono', 'Fira Code', monospace` | `13px` | `400` | `1.5` | `0` |
| `button` | `'abcDiatype', ui-sans-serif, system-ui, sans-serif` | `14px` | `500` | `1.0` | `0` |
| `nav-link` | `'abcDiatype', ui-sans-serif, system-ui, sans-serif` | `14px` | `500` | `1.4` | `0` |

### 字体族
系统在所有文本角色中使用 **abcDiatype** (Lineto)。代码块切换为 **JetBrains Mono**。备用字体：`ui-sans-serif, system-ui, sans-serif`。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-mega}` | 72px | 500 | 1.05 | -2.16px | 首屏主视觉 h1 |
| `{typography.display-xl}` | 56px | 500 | 1.05 | -1.68px | 附属主视觉 |
| `{typography.display-lg}` | 44px | 500 | 1.1 | -1.32px | 小节标题 |
| `{typography.display-md}` | 32px | 500 | 1.15 | -0.96px | 子小节标题 |
| `{typography.display-sm}` | 24px | 500 | 1.25 | -0.5px | 卡片组标题 |
| `{typography.title-md}` | 18px | 600 | 1.4 | 0 | 组件标题 |
| `{typography.title-sm}` | 16px | 600 | 1.4 | 0 | 工具栏卡片标题 |
| `{typography.body-md}` | 16px | 400 | 1.5 | 0 | 默认正文 |
| `{typography.body-sm}` | 14px | 400 | 1.5 | 0 | 底部正文 |
| `{typography.caption}` | 13px | 400 | 1.4 | 0 | 图片说明 |
| `{typography.caption-uppercase}` | 11px | 600 | 1.4 | 0.88px | 区段标签、徽章胶囊 |
| `{typography.code}` | 13px | 400 | 1.5 | 0 | 代码块 — JetBrains Mono |
| `{typography.button}` | 14px | 500 | 1.0 | 0 | CTA 胶囊标签 |
| `{typography.nav-link}` | 14px | 500 | 1.4 | 0 | 顶部导航菜单 |

### 排版原则
- **显示字重保持为 500。** 自信但不为显示粗体。
- **abcDiatype 在所有角色中一致。** 无显示/正文字体族分离。
- **所有代码界面使用 JetBrains Mono。**

### 关于字体替代方案
abcDiatype 是 Lineto 授权的字体。开源替代方案：**Inter** 字重 500，字间距 -1.5%。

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
- **区段内边距：** `{spacing.section}`（96px）用于主要区域。

### 网格与容器
- 最大内容宽度：约 1200px。
- 编辑正文：12 列网格。
- 终端模拟网格：2×2 等尺寸面板。
- 工具栏网格：桌面端 4 列以上，平板端 2 列以上，移动端 1 列以上。
- 页脚：桌面端为 5 列。

### 空白空间设计哲学
深色画布自带层次感——留白可以紧凑而不显拥挤。96px 之间带间距；24px 之间卡片间距。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

系统采用 **亮度阶梯层级**：界面表面通过亮度递增而非投射阴影来实现层级变化。结合微妙的径向蓝色光晕，营造出聚焦的深色模式氛围。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 平面（画布） | `{colors.canvas}` (#0f0f0f) | 正文带、页脚 |
| 嵌入式 | `{colors.canvas-deep}` (#000000) | 终端模拟网格背景、代码块 |
| 卡片 | `{colors.surface-card}` (#181818) | 默认内容卡片 |
| 升级卡片 | `{colors.surface-card-elevated}` (#222222) | 终端面板、次级按钮 |
| 大气光晕 | 使用 `{colors.primary-glow}` 的径向渐变 | 首屏聚光背景 |

### 装饰性深度
- **聚光背景光晕** —— 以蓝色径向渐变居中置于首屏内容后方。
- **终端面板亮度阶梯** —— 2×2 模拟使用画布深色外层 + 卡片层级表面面板。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（4px）、`sm`（6px）、`md`（8px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `4px` |
| `sm` | `6px` |
| `md` | `8px` |
| `lg` | `12px` |
| `xl` | `16px` |
| `pill` | `9999px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 保留 |
| `{rounded.xs}` | 4px | 行内标签 |
| `{rounded.sm}` | 6px | 紧凑行 |
| `{rounded.md}` | 8px | CTA 按钮、表单输入 |
| `{rounded.lg}` | 12px | 工具集卡片、代码块、终端面板 |
| `{rounded.xl}` | 16px | 功能卡片、终端模拟网格 |
| `{rounded.pill}` | 9999px | 区段标签徽章 |
| `{rounded.full}` | 9999px | 头像板（罕见） |

紧凑的开发者友好圆角 — 8px 主操作按钮，12 到 16px 卡片。传递“开发者工具”而非“消费者品牌”的信号。

## 组件与状态

> **中文导读**　以 `top-nav-dark` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“连接工具并测试授权”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `top-nav-dark` | `背景色 {colors.canvas} · 文字色 {colors.body-strong} · 排版 {typography.nav-link} · 高度 64px` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 10px 18px · 高度 40px` |
| `button-primary-active` | `背景色 {colors.primary-active} · 文字色 {colors.on-primary} · 圆角 {rounded.md}` |
| `button-secondary-dark` | `背景色 {colors.surface-card-elevated} · 文字色 {colors.body-strong} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 10px 18px · 高度 40px` |
| `button-outline` | `背景色 transparent · 文字色 {colors.body-strong} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 9px 17px · 高度 40px` |
| `button-tertiary-text` | `背景色 transparent · 文字色 {colors.body} · 排版 {typography.button}` |
| `hero-band` | `背景色 {colors.canvas} · 文字色 {colors.body-strong} · 排版 {typography.display-mega} · 内边距 96px` |
| `terminal-mockup-grid` | `背景色 {colors.canvas-deep} · 文字色 {colors.body-strong} · 排版 {typography.code} · 圆角 {rounded.xl} · 内边距 32px` |
| `terminal-pane` | `背景色 {colors.surface-card} · 文字色 {colors.body} · 排版 {typography.code} · 圆角 {rounded.lg} · 内边距 20px` |
| `feature-card` | `背景色 {colors.surface-card} · 文字色 {colors.body} · 排版 {typography.title-md} · 圆角 {rounded.xl} · 内边距 28px` |
| `toolkit-card` | `背景色 {colors.surface-card} · 文字色 {colors.body-strong} · 排版 {typography.title-sm} · 圆角 {rounded.lg} · 内边距 20px` |
| `toolkit-icon` | `背景色 {colors.surface-card-elevated} · 圆角 {rounded.md} · size 40px` |
| `spotlight-glow-card` | `背景色 {colors.surface-card} · 文字色 {colors.body-strong} · 排版 {typography.display-md} · 圆角 {rounded.xl} · 内边距 48px` |
| `code-block` | `背景色 {colors.canvas-deep} · 文字色 {colors.body} · 排版 {typography.code} · 圆角 {rounded.lg} · 内边距 20px` |
| `badge-pill` | `背景色 {colors.surface-card-elevated} · 文字色 {colors.body-strong} · 排版 {typography.caption-uppercase} · 圆角 {rounded.pill} · 内边距 4px 10px` |
| `text-input` | `背景色 {colors.surface-card} · 文字色 {colors.body-strong} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 12px 16px · 高度 44px` |
| `search-input` | `背景色 {colors.surface-card} · 文字色 {colors.body-strong} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 10px 16px · 高度 40px` |
| `cta-band-spotlight` | `背景色 {colors.canvas} · 文字色 {colors.body-strong} · 排版 {typography.display-lg} · 内边距 96px` |
| `testimonial-card` | `背景色 {colors.surface-card} · 文字色 {colors.body} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `footer-dark` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-sm} · 内边距 64px 48px` |
| `footer-link` | `背景色 transparent · 文字色 {colors.body} · 排版 {typography.body-sm}` |

### 顶部导航

**`top-nav-dark`** — 默认顶部导航栏。背景 `{colors.canvas}`，文字 `{colors.body-strong}`，高度 64px。布局：左侧为 Composio 字体标志，右侧为水平主菜单（产品 / 工具集 / 文档 / 价格 / 客户 / 博客），右侧包含 GitHub 星标 + 登录 + “立即开始”。

### 按钮

**`button-primary`** — Composio 蓝色主操作按钮的标志性设计。背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体 `{typography.button}`（14px / 500），内边距 10px × 18px，高度 40px，圆角 `{rounded.md}`（8px）。

**`button-primary-active`** — 点击状态。背景 `{colors.primary-active}`。

**`button-secondary-dark`** — 表面层级提升的次要元素。背景 `{colors.surface-card-elevated}`，文字 `{colors.body-strong}`。

**`button-outline`** — 透明背景，带有 1px 的细线强边框。

**`button-tertiary-text`** — 行内文本链接。

### 首屏与氛围设计

**`hero-band`** — 首页首屏。背景 `{colors.canvas}`，全宽展示标题使用 `{typography.display-mega}`（72px / 500），副标题，两个主操作按钮，以及从居中终端模拟网格后方发出的聚光背光效果。

**`terminal-mockup-grid`** — 品牌最强烈的视觉标识。2×2 的深色代码/输出面板网格，置于 `{rounded.xl}`（16px）容器内。背景 `{colors.canvas-deep}`，内边距 32px，间距 16px。

**`terminal-pane`** — mockup grid 内部的单个代码/输出面板。背景 `{colors.surface-card}`，文字 `{colors.body}`，字体 `{typography.code}`，圆角 `{rounded.lg}`（12px），内边距 20px。

**`spotlight-glow-card`** — 大型功能卡片，中间对齐显示标题，并带有径向蓝色光晕。背景 `{colors.surface-card}`，文字 `{colors.body-strong}`，字体 `{typography.display-md}`，圆角 `{rounded.xl}`，内边距 48px。

### 卡片

**`feature-card`** — 3列优势网格。背景 `{colors.surface-card}`，文字 `{colors.body}`，类型 `{typography.title-md}`，圆角 `{rounded.xl}`，内边距 28px。

**`toolkit-card`** — 4列工具网格（Slack、GitHub、Stripe、Notion、Linear 等）。背景 `{colors.surface-card}`，文字 `{colors.body-strong}`，类型 `{typography.title-sm}`，圆角 `{rounded.lg}`，内边距 20px。40px 正方形 `{component.toolkit-icon}` 顶部，工具名称，单行描述。

**`toolkit-icon`** — 正方形图标面板。背景 `{colors.surface-card-elevated}`，圆角 `{rounded.md}`，40px 尺寸。

**`testimonial-card`** — 引用卡片。背景 `{colors.surface-card}`，文字 `{colors.body}`，圆角 `{rounded.lg}`，内边距 24px。

### 代码

**`code-block`** — 行内代码/终端块。背景 `{colors.canvas-deep}`，文字 `{colors.body}`，字体 `{typography.code}`，圆角 `{rounded.lg}`，内边距 20px。

### 表单

**`text-input`** — 背景 `{colors.surface-card}`，文字 `{colors.body-strong}`，圆角 `{rounded.md}`（8px），内边距 12px × 16px，高度 44px。

**`search-input`** — 紧凑搜索框。与界面底色和圆角一致，内边距更小，高度 40px。

### 标签与徽章

**`badge-pill`** — 小型大写胶囊按钮。背景 `{colors.surface-card-elevated}`，文字 `{colors.body-strong}`，类型 `{typography.caption-uppercase}`，圆角 `{rounded.pill}`，内边距 4px × 10px。

### CTA / 页脚

**`cta-band-spotlight`** — 首屏底部带状区域。背景 `{colors.canvas}`，中心放射状光晕效果。展示标题 + 单个主操作按钮胶囊形。96px 内边距。

**`footer-dark`** — 尾部结束区域。背景 `{colors.canvas}`，文字 `{colors.body}`。5 列链接列表。64×48px 内边距。

**`footer-link`** — 背景透明，文字 `{colors.body}`，字体 `{typography.body-sm}`。

## 设计建议与禁忌

> **中文导读**　应用到接口集成时，保持“暗面电蓝开发者界面”的视觉层次。用于长篇新闻前，先复核信息密度与主操作的可见性。

### 做
- 保留 `{colors.primary}` 用于主操作按钮、品牌标识和光晕效果。
- 所有操作按钮使用 `{rounded.md}`（8px）—— 不使用完整胶囊形。
- 使用亮度阶梯来表现层级；避免使用阴影。
- 每个首屏视觉元素均需搭配一个居中的蓝色放射状光晕效果。
- 代码、CLI 命令使用 JetBrains Mono 字体通过 `{typography.code}` 渲染。
- 使用 2×2 终端模拟网格作为首页首屏锚点。

### 不做
- 不引入次级品牌色。青色和紫色仅作示意用途。
- 不在操作按钮上使用完整胶囊形。
- 不将字重降低至 400。
- 不添加阴影层级。
- 不在终端/代码区域外使用 canvas-deep（#000000）。
- 不从第三方组件（如 Cookie 同意、OneTrust）提取操作按钮颜色。品牌操作按钮颜色应与实际页面上的操作按钮一致。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 640px | 首屏 h1 72→36px；终端模拟网格收缩为单面板；工具网格 1 列以上；导航汉堡菜单。 |
| 平板 | 640–1024px | 首屏主视觉 h1 56px；终端 mockup 网格保持 2×2；工具包网格 2 及以上。|
| 台式机 | 1024–1280px | 全屏首屏主视觉 h1 72px；完整 2×2 终端 mockup；工具包网格 4 及以上。|
| 宽屏 | > 1280px | 内容高度限制在 1200px。|

### 触摸目标
- 主操作按钮高度为 40px ——符合 WCAG AA 标准，并为 AAA 标准预留了间距。
- 搜索输入框高度为 40px。

### 压缩策略
- 视口宽度低于 768px 时，顶部导航收起为汉堡菜单。
- 终端mockup 2×2 网格在移动端收缩为单个面板。
- 工具箱网格：4及以上 → 2及以上 → 1及以上。
- 首屏主视觉光晕在每个断点均保持。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 每次只调整一个组件。
2. 主操作按钮默认使用 `{rounded.md}` (8px)。卡片采用 `{rounded.lg}` 或 `{rounded.xl}`。
3. 变体作为独立条目存在于`components:`中。
4. 统一使用 `{token.refs}`，不直接写入十六进制色值。
5. 不记录悬停状态。
6. abcDiatype 500 用于显示，400/600 用于正文。JetBrains Mono 应用于所有代码界面。
7. Composio Blue 保持稀缺。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- abcDiatype 已授权；Inter 为替代字体。
- 动画时长超出范围。
- 产品内界面（工具面板、代理沙盒）需登录后访问。
- 超出聚焦范围的表单验证状态在捕获界面中不可见。

## 设计词元原值

```yaml
---
version: alpha
name: Composio-design-analysis
description: A developer-tools brand for AI-agent tool integration whose marketing surfaces lean into a dark, technical aesthetic with a single deep-electric-blue voltage (`#0007cd`). The page floor is near-black (`#0f0f0f`); cards float above on subtle gray-tinted surfaces. abcDiatype carries display and body in a single sans family with weights 400-600. The brand's strongest visual signature is a four-pane terminal-style mockup (a 2×2 grid of dark code/output panels) with a central blue spotlight glow — used as the homepage hero anchor.

colors:
  primary: "#0007cd"
  primary-active: "#0005a3"
  primary-glow: "#1a26ff"
  ink: "#ffffff"
  body: "#a8a8a8"
  body-strong: "#ffffff"
  muted: "#888888"
  muted-soft: "#666666"
  hairline: "#222222"
  hairline-soft: "#1a1a1a"
  hairline-strong: "#333333"
  canvas: "#0f0f0f"
  canvas-deep: "#000000"
  surface-card: "#181818"
  surface-card-elevated: "#222222"
  surface-strong: "#2a2a2a"
  on-primary: "#ffffff"
  on-dark: "#ffffff"
  accent-cyan: "#00d4ff"
  accent-violet: "#7b3aed"
  semantic-error: "#ff4d4d"
  semantic-success: "#33d17a"

typography:
  display-mega:
    fontFamily: "'abcDiatype', ui-sans-serif, system-ui, sans-serif"
    fontSize: 72px
    fontWeight: 500
    lineHeight: 1.05
    letterSpacing: -2.16px
  display-xl:
    fontFamily: "'abcDiatype', ui-sans-serif, system-ui, sans-serif"
    fontSize: 56px
    fontWeight: 500
    lineHeight: 1.05
    letterSpacing: -1.68px
  display-lg:
    fontFamily: "'abcDiatype', ui-sans-serif, system-ui, sans-serif"
    fontSize: 44px
    fontWeight: 500
    lineHeight: 1.1
    letterSpacing: -1.32px
  display-md:
    fontFamily: "'abcDiatype', ui-sans-serif, system-ui, sans-serif"
    fontSize: 32px
    fontWeight: 500
    lineHeight: 1.15
    letterSpacing: -0.96px
  display-sm:
    fontFamily: "'abcDiatype', ui-sans-serif, system-ui, sans-serif"
    fontSize: 24px
    fontWeight: 500
    lineHeight: 1.25
    letterSpacing: -0.5px
  title-md:
    fontFamily: "'abcDiatype', ui-sans-serif, system-ui, sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  title-sm:
    fontFamily: "'abcDiatype', ui-sans-serif, system-ui, sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  body-md:
    fontFamily: "'abcDiatype', ui-sans-serif, system-ui, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-sm:
    fontFamily: "'abcDiatype', ui-sans-serif, system-ui, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  caption:
    fontFamily: "'abcDiatype', ui-sans-serif, system-ui, sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  caption-uppercase:
    fontFamily: "'abcDiatype', ui-sans-serif, system-ui, sans-serif"
    fontSize: 11px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0.88px
    textTransform: uppercase
  code:
    fontFamily: "'JetBrains Mono', 'Fira Code', monospace"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  button:
    fontFamily: "'abcDiatype', ui-sans-serif, system-ui, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.0
    letterSpacing: 0
  nav-link:
    fontFamily: "'abcDiatype', ui-sans-serif, system-ui, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0

rounded:
  none: 0px
  xs: 4px
  sm: 6px
  md: 8px
  lg: 12px
  xl: 16px
  pill: 9999px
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
  top-nav-dark:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body-strong}"
    typography: "{typography.nav-link}"
    height: 64px
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 10px 18px
    height: 40px
  button-primary-active:
    backgroundColor: "{colors.primary-active}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
  button-secondary-dark:
    backgroundColor: "{colors.surface-card-elevated}"
    textColor: "{colors.body-strong}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 10px 18px
    height: 40px
  button-outline:
    backgroundColor: transparent
    textColor: "{colors.body-strong}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 9px 17px
    height: 40px
  button-tertiary-text:
    backgroundColor: transparent
    textColor: "{colors.body}"
    typography: "{typography.button}"
  hero-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body-strong}"
    typography: "{typography.display-mega}"
    padding: 96px
  terminal-mockup-grid:
    backgroundColor: "{colors.canvas-deep}"
    textColor: "{colors.body-strong}"
    typography: "{typography.code}"
    rounded: "{rounded.xl}"
    padding: 32px
  terminal-pane:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.body}"
    typography: "{typography.code}"
    rounded: "{rounded.lg}"
    padding: 20px
  feature-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.body}"
    typography: "{typography.title-md}"
    rounded: "{rounded.xl}"
    padding: 28px
  toolkit-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.body-strong}"
    typography: "{typography.title-sm}"
    rounded: "{rounded.lg}"
    padding: 20px
  toolkit-icon:
    backgroundColor: "{colors.surface-card-elevated}"
    rounded: "{rounded.md}"
    size: 40px
  spotlight-glow-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.body-strong}"
    typography: "{typography.display-md}"
    rounded: "{rounded.xl}"
    padding: 48px
  code-block:
    backgroundColor: "{colors.canvas-deep}"
    textColor: "{colors.body}"
    typography: "{typography.code}"
    rounded: "{rounded.lg}"
    padding: 20px
  badge-pill:
    backgroundColor: "{colors.surface-card-elevated}"
    textColor: "{colors.body-strong}"
    typography: "{typography.caption-uppercase}"
    rounded: "{rounded.pill}"
    padding: 4px 10px
  text-input:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.body-strong}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 12px 16px
    height: 44px
  search-input:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.body-strong}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 10px 16px
    height: 40px
  cta-band-spotlight:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body-strong}"
    typography: "{typography.display-lg}"
    padding: 96px
  testimonial-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.body}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  footer-dark:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
    padding: 64px 48px
  footer-link:
    backgroundColor: transparent
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
---
```
