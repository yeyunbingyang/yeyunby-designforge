# ClickHouse · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　在黑色终端中用酸黄色标出查询动作。语句和结果采用等宽列，方便对照。

ClickHouse 的营销界面是数据库/数据平台类别中对比度最高的界面。基础氛围是 **近纯黑色画布** (`{colors.canvas}` — #0a0a0a)，以 **电黄色** (`{colors.primary}` — #faff69) 作为唯一的品牌主色调。黄色用于所有主要 CTA 按钮、每个数据指标提示数字，以及每一个“立即开始”徽章——在单个元素上使用极少，但在全屏填充的黄色 CTA 卡片上则大量使用。正文采用自信字重 700 的无衬线字体，锚定内容主体。

黄色与黑色的搭配使 ClickHouse 立刻变得辨识度极高。Snowflake 使用冷蓝色渐变，Databricks 使用红色与灰 slate 色，而 ClickHouse 则坚定地聚焦于一种电黄色，承担全部品牌表达。代码块、终端输出以及产品 UI 片段直接嵌入到每页的深色 `{colors.surface-card}` (#1a1a1a) 卡片中。

字体风格采用 **Inter**，在自信的字重下呈现——700 用于展示型标题（负字距 -1 到 -2.5px），600 用于副标题和按钮，400 用于正文。系统中没有无衬线字体的衬托风格；所有内容均采用同一种几何风格的人体无衬线字体，通过字重和层级进行规模与结构的调整。

**关键特性：**
- 几乎纯黑的画布 (`{colors.canvas}` — #0a0a0a)，搭配白色文字。系统中没有光线模式的营销背景。
- 电黄色主色 (`{colors.primary}` — #faff69)。用于主操作按钮、大尺寸数据突出数字（"2.8k+"、"74k+"），以及全屏填充的黄色操作带。
- Inter 字体在显示时使用 700 字重，副标题和按钮使用 600 字重，正文使用 400 字重。不使用衬线字体作对比。
- 深色背景卡片 (`{colors.surface-card}` — #1a1a1a)，用于功能卡片、代码窗口和产品原型图。卡片颜色几乎与画布相同——色块对比非常微妙。
- 代码块使用 JetBrains Mono 字体，内部 `{colors.surface-card}`。SQL 语法高亮采用柔和的蓝色/黄色/灰色。
- 数据数字使用黄色 + 等宽 700 + 极大字号，传递可信感（"779+"、"2.8k+"、"47k+" 社区/贡献者/星标数量）。
- 圆角层级化：按钮使用 `{rounded.md}`（8px），内容卡片使用 `{rounded.lg}`（12px）。除标签徽章外，不使用胶囊形。
- 主要内容区块之间的节奏间隔为 `{spacing.section}`（96px）。

## 配色

> **中文导读**　先看主色 `#faff69`，再对照以下色值在背景、文字和操作中的分工。`primary`（#faff69）、`primary-active`（#e6eb52）、`primary-disabled`（#3a3a1f）、`ink`（#ffffff）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#faff69` | `主要操作` |
| `primary-active` | `#e6eb52` | `主要操作` |
| `primary-disabled` | `#3a3a1f` | `主要操作` |
| `ink` | `#ffffff` | `文字与图形` |
| `body` | `#cccccc` | `正文` |
| `body-strong` | `#e6e6e6` | `正文` |
| `muted` | `#888888` | `次要信息` |
| `muted-soft` | `#5a5a5a` | `次要信息` |
| `hairline` | `#2a2a2a` | `细边线` |
| `hairline-strong` | `#3a3a3a` | `细边线` |
| `canvas` | `#0a0a0a` | `画布` |
| `surface-soft` | `#121212` | `界面表面` |
| `surface-card` | `#1a1a1a` | `界面表面` |
| `surface-elevated` | `#242424` | `界面表面` |
| `surface-yellow-band` | `#faff69` | `界面表面` |
| `on-primary` | `#0a0a0a` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-yellow` | `#0a0a0a` | `对应背景上的前景色` |
| `accent-emerald` | `#22c55e` | `强调` |
| `accent-rose` | `#ef4444` | `强调` |
| `accent-blue` | `#3b82f6` | `强调` |
| `success` | `#22c55e` | `成功` |
| `warning` | `#f59e0b` | `警告` |
| `error` | `#ef4444` | `错误` |

### 品牌与强调色
- **主色（电黄色）**（`{colors.primary}` — #faff69）：品牌标志性配色。所有主操作按钮背景、大尺寸数据突出数字、全屏填充的黄色操作卡片均采用此色。黄色即为品牌色。
- **主态激活** (`{colors.primary-active}` — #e6eb52): 点击 / 悬停变深版本。
- **主态禁用** (`{colors.primary-disabled}` — #3a3a1f): 在深色背景上呈现去饱和的深黄色。

### 界面底色
- **底板** (`{colors.canvas}` — #0a0a0a): 页面默认背景。接近纯黑。
- **表面柔和** (`{colors.surface-soft}` — #121212): 区段分隔线，非常柔和的条带色调。
- **表面卡片** (`{colors.surface-card}` — #1a1a1a): 功能卡片、代码窗口、产品原型图、定价层级卡片。
- **表面抬升** (`{colors.surface-elevated}` — #242424): 位于更大深色卡片内的嵌套卡片。
- **表面黄色条带** (`{colors.surface-yellow-band}` — #faff69): 黄色 CTA 卡片 / 条带填充 —— 与主色相同十六进制值。
- **细线** (`{colors.hairline}` — #2a2a2a): 卡片上的 1px 边框。
- **细线加强** (`{colors.hairline-strong}` — #3a3a3a): 输入框下划线和强调部分的更粗分隔线。

### 文字
- **墨色 / 深色背景上** (`{colors.on-dark}` — #ffffff): 所有标题和主文本。
- **正文** (`{colors.body}` — #cccccc): 默认运行文本颜色。
- **正文加强** (`{colors.body-strong}` — #e6e6e6): 强调段落。
- **弱化** (`{colors.muted}` — #888888): 页脚链接、字幕、面包屑导航。
- **弱化柔和** (`{colors.muted-soft}` — #5a5a5a): 次级文本 —— 细体说明文字。
- **主色 / 黄色背景上** (`{colors.on-primary}` / `{colors.on-yellow}` — #0a0a0a): 黑色文字在黄色 CTA 和黄色 CTA 条带上。高对比度的黄色 + 黑色组合是品牌行动信号。

### 语义 / 强调色
- **强调翡翠色** (`{colors.accent-emerald}` — #22c55e): 成功状态，产品界面中的“激活”状态指示器。
- **强调玫瑰色** (`{colors.accent-rose}` — #ef4444): 错误状态，“下线”指示器。
- **强调蓝色** (`{colors.accent-blue}` — #3b82f6): 信息状态，代码语法高亮。

## 字体排版

> **中文导读**　标题样张使用 `Inter, sans-serif`，字号 `72px`，字重 `700`，行高 `1.05`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `Inter, sans-serif` | `72px` | `700` | `1.05` | `-2.5px` |
| `display-lg` | `Inter, sans-serif` | `56px` | `700` | `1.1` | `-2px` |
| `display-md` | `Inter, sans-serif` | `40px` | `700` | `1.15` | `-1.5px` |
| `display-sm` | `Inter, sans-serif` | `32px` | `700` | `1.2` | `-1px` |
| `title-lg` | `Inter, sans-serif` | `24px` | `700` | `1.3` | `-0.3px` |
| `title-md` | `Inter, sans-serif` | `18px` | `600` | `1.4` | `0` |
| `title-sm` | `Inter, sans-serif` | `16px` | `600` | `1.4` | `0` |
| `stat-display` | `Inter, sans-serif` | `56px` | `700` | `1.0` | `-1.5px` |
| `body-md` | `Inter, sans-serif` | `16px` | `400` | `1.55` | `0` |
| `body-sm` | `Inter, sans-serif` | `14px` | `400` | `1.55` | `0` |
| `caption` | `Inter, sans-serif` | `13px` | `500` | `1.4` | `0` |
| `caption-uppercase` | `Inter, sans-serif` | `12px` | `600` | `1.4` | `1.5px` |
| `code` | `JetBrains Mono, ui-monospace, monospace` | `14px` | `400` | `1.55` | `0` |
| `button` | `Inter, sans-serif` | `14px` | `600` | `1` | `0` |
| `nav-link` | `Inter, sans-serif` | `14px` | `500` | `1.4` | `0` |

### 字体族
系统在所有场景中使用 **Inter** —— 显示文本、正文、导航、按钮、标题。**JetBrains Mono** 负责代码块。备用字体栈走 `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif`。

单字体策略是刻意为之：Inter 在字重 700 + 600 + 400 下覆盖整个层级，无需搭配衬线或展示类字体。Inter 在自信粗体字重下的几何人文风格，赋予 ClickHouse 一种精准、工程化的质感，与数据库“性能优先”的定位相契合。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 72px | 700 | 1.05 | -2.5px | 首页 h1 (“AI 领先数据库”) |
| `{typography.display-lg}` | 56px | 700 | 1.1 | -2px | 小节标题 |
| `{typography.display-md}` | 40px | 700 | 1.15 | -1.5px | 子小节标题，CTA 区域标题 |
| `{typography.display-sm}` | 32px | 700 | 1.2 | -1px | 卡片标题，定价层级价格 |
| `{typography.title-lg}` | 24px | 700 | 1.3 | -0.3px | 定价计划名称，较大功能标题 |
| `{typography.title-md}` | 18px | 600 | 1.4 | 0 | 卡片标题、引言段落 |
| `{typography.title-sm}` | 16px | 600 | 1.4 | 0 | 小型卡片标题，列表标签 |
| `{typography.stat-display}` | 56px | 700 | 1.0 | -1.5px | 数据提示（“779+”，“47k+”）—— 始终为黄色 |
| `{typography.body-md}` | 16px | 400 | 1.55 | 0 | 默认运行文本 |
| `{typography.body-sm}` | 14px | 400 | 1.55 | 0 | 尾部正文，细小字脚注 |
| `{typography.caption}` | 13px | 500 | 1.4 | 0 | 标签文字，图注 |
| `{typography.caption-uppercase}` | 12px | 600 | 1.4 | 1.5px | 标签文字，"NEW" 标记 |
| `{typography.code}` | 14px | 400 | 1.55 | 0 | 代码块 — JetBrains Mono |
| `{typography.button}` | 14px | 600 | 1.0 | 0 | 普通按钮标签 |
| `{typography.nav-link}` | 14px | 500 | 1.4 | 0 | 顶部导航菜单项 |

### 排版原则
所有尺寸下的显示字重保持在 700。负字距（-1 至 -2.5px）至关重要——Inter 在 700 字重下不使用负字距会显得过宽 / 苹果式营销。收紧字距让 ClickHouse 具备精准、工程化的质感。

正文和标签字重保持在 400 / 500 / 600。层级结构基于大小与字重构建，而非字体族的对比。

### 关于字体替代方案
Inter 是开源字体，也是官方推荐选择。**Söhne** 是获得授权后的商业替代方案。**Geist** 是另一个现代替代字体。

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
- **基线单位：** 4px。
- **令牌：** `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 24px · `{spacing.xl}` 32px · `{spacing.xxl}` 48px · `{spacing.section}` 96px。
- **首屏间距：** `{spacing.section}` (96px) 之间主要区块的间距。
- **卡片内部间距：** 特性卡片、定价层级使用 `{spacing.xl}` (32px)；代码窗口卡片和活动卡片使用 `{spacing.lg}` (24px)。

### 网格与容器
- **最大内容宽度：** 约 1280px，居中对齐。
- **正文内容：** 单列 12 网格布局；首屏常采用 7/5 分栏布局（左为 h1，右为代码示意图）。
- **特性卡片网格：** 桌面端 3 列以上，平板端 2 列以上，移动端 1 列以上。
- **定价网格：** 桌面端为 3-4，移动端为 1 及以上。

### 空白空间设计哲学
ClickHouse 采用密集且略微压缩的空白空间，符合开发者工具品牌调性——宽裕到可进行编辑性阅读，紧凑到呈现出“工程级”质感，而非“营销式”软弱。首屏主视觉的节律设定为 96px；功能卡片内部间距保持为 32px。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 平面 | 无阴影，无边框 | 正文区域、顶部导航、首屏 |
| 轻柔的发线 | 1px `{colors.hairline}` 边框 | 代码窗口卡片、内容卡片 |
| 表面卡片 | `{colors.surface-card}` 背景——无阴影 | 功能卡片、定价层级、事件卡片 |
| 黄色条带 | `{colors.primary}` 背景——无阴影 | 全屏填充的黄色 CTA 卡片/条带 |

系统不使用阴影效果。层级感来自黑色背景与 `{colors.surface-card}`（略浅于背景的色调）之间的对比——这种对比极为微妙，更像“工程级暗面板”，而非“提升层级的卡片”。

### 装饰性深度
- 代码窗口卡片自带内部产品元素——行号、语法高亮、底部状态栏——在不依赖外部阴影的情况下增加视觉密度。
- 黄色对黑色的对比为 CTA 的层级感提供了主要支撑。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（4px）、`sm`（6px）、`md`（8px）、`lg`（12px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `4px` |
| `sm` | `6px` |
| `md` | `8px` |
| `lg` | `12px` |
| `pill` | `9999px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 4px | 保留用于徽章强调色 |
| `{rounded.sm}` | 6px | 用于小型内联按钮 |
| `{rounded.md}` | 8px | 标准 CTA 按钮、文本输入框 |
| `{rounded.lg}` | 12px | 内容卡片、代码窗口卡片、定价层级 |
| `{rounded.pill}` | 9999px | 标签胶囊 |
| `{rounded.full}` | 9999px / 50% | 头像、图标按钮 |

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“聚合访问日志”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 12px 20px · 高度 40px` |
| `button-primary-active` | `背景色 {colors.primary-active} · 文字色 {colors.on-primary} · 圆角 {rounded.md}` |
| `button-primary-disabled` | `背景色 {colors.primary-disabled} · 文字色 {colors.muted} · 圆角 {rounded.md}` |
| `button-secondary` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 12px 20px · 高度 40px` |
| `button-text-link` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.button}` |
| `button-icon-circular` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 圆角 {rounded.full} · size 36px` |
| `text-link` | `背景色 transparent · 文字色 {colors.primary} · 排版 {typography.body-md}` |
| `top-nav` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.nav-link} · 高度 64px` |
| `hero-band` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.display-xl} · 内边距 96px` |
| `hero-stat-card` | `背景色 {colors.canvas} · 文字色 {colors.primary} · 排版 {typography.stat-display}` |
| `feature-card-yellow` | `背景色 {colors.surface-yellow-band} · 文字色 {colors.on-yellow} · 排版 {typography.title-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `feature-card-dark` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.title-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `code-window-card` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.code} · 圆角 {rounded.lg} · 内边距 24px` |
| `product-mockup-card` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.title-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `pricing-tier-card` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.title-lg} · 圆角 {rounded.lg} · 内边距 32px` |
| `pricing-tier-card-featured` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.title-lg} · 圆角 {rounded.lg} · 内边距 32px` |
| `stat-callout` | `背景色 transparent · 文字色 {colors.primary} · 排版 {typography.stat-display}` |
| `cta-band-yellow` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.display-md} · 圆角 {rounded.lg} · 内边距 64px` |
| `text-input` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 10px 14px · 高度 40px` |
| `text-input-focused` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 圆角 {rounded.md}` |
| `category-tab` | `背景色 transparent · 文字色 {colors.muted} · 排版 {typography.nav-link} · 圆角 {rounded.md} · 内边距 8px 14px` |
| `category-tab-active` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.nav-link} · 圆角 {rounded.md}` |
| `badge-pill` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.caption} · 圆角 {rounded.pill} · 内边距 4px 12px` |
| `badge-yellow` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.caption-uppercase} · 圆角 {rounded.pill} · 内边距 4px 12px` |
| `events-card` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.title-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `customer-logo-strip` | `背景色 {colors.canvas} · 文字色 {colors.muted} · 排版 {typography.body-md} · 内边距 32px` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.muted} · 排版 {typography.body-sm} · 内边距 64px` |

### 顶部导航

**`top-nav`** — 黑色导航栏固定在顶部。高度 64px，背景色 `{colors.canvas}`。左侧显示 ClickHouse 标志 + 文字标识，中心偏左放置主横向菜单（产品、使用场景、定价、资源、客户），右侧集群包含“登录”+“立即开始”`{component.button-primary}`（黄色）。菜单项使用 `{typography.nav-link}`（Inter 14px / 500）。

### 按钮

**`button-primary`** — 具有标志性的黄色 CTA 按钮。背景色 `{colors.primary}`（#faff69），文字 `{colors.on-primary}`（黑色），字体 `{typography.button}`（Inter 14px / 600），内边距 12px × 20px，高度 40px，圆角 `{rounded.md}`（8px）。黄色与黑色的搭配极具辨识度。

**`button-secondary`** — 深色背景卡片按钮。背景 `{colors.surface-card}`，文字 `{colors.on-dark}`，形状与主按钮相同。

**`button-text-link`** — 行内文本按钮，无背景。用于“登录”及行内链接型 CTA。

**`text-link`** — 正文中 `{colors.primary}`（深色背景上的黄色）的行内链接。加下划线。

**`button-icon-circular`** — 在深色背景上，36 × 36 的圆形图标按钮。

### 卡片与容器

**`hero-band`** — 黑色画布首屏，采用 7-5 网格布局：左侧为 h1 + 副标题 + 按钮行，右侧为代码窗口或产品原型。垂直内边距 `{spacing.section}`（96px）。

**`hero-stat-card`** — 画布上 inline 显示的黄色统计数据（"779+"、"47k+"）。无卡片背景，仅使用黄色文字 `{typography.stat-display}`（56px / 700）。

**`feature-card-yellow`** — 全屏黄色卡片（“为每一个现代数据挑战而设计”）。背景 `{colors.primary}`，文字 `{colors.on-yellow}`（黑色），圆角 `{rounded.lg}`（12px），内边距 `{spacing.xl}`（32px）。黄色卡片就是视觉重点。

**`feature-card-dark`** — 标准深色功能卡片。背景 `{colors.surface-card}`，文字 `{colors.on-dark}`，圆角 `{rounded.lg}`，内边距 `{spacing.xl}`（32px）。

**`code-window-card`** — 深色卡片展示 SQL 代码块。背景 `{colors.surface-card}`，代码使用 JetBrains Mono 字体并带有语法高亮，圆角 `{rounded.lg}`，内边距 `{spacing.lg}`（24px）。常作为开发者页面右侧的辅助元素。

**`product-mockup-card`** — 展示实际 ClickHouse 产品界面的卡片（查询编辑器、仪表盘、监控面板）。形状与 `{component.feature-card-dark}` 相同，但内部嵌入产品界面元素。

**`pricing-tier-card`** — 标准层级卡片。背景 `{colors.surface-card}`，圆角 `{rounded.lg}`，内边距 `{spacing.xl}`（32px）。

**`pricing-tier-card-featured`** — 特色层级切换为 `{colors.primary}`（黄色）。黄色背景就是特色信号。

**`stat-callout`** — 用于 inline 黄色统计数据（“779+”，“2.8k+”，“47k+”）。透明背景，文字 `{colors.primary}`，字体类型 `{typography.stat-display}`。作为扁平布局块使用，不是带有背景色的卡片。

**`events-card`** — 用于 /company/events 页面。深色卡片包含活动标题、日期 `{typography.caption-uppercase}`、地点，以及“注册”主操作按钮。圆角 `{rounded.lg}`，内边距 `{spacing.lg}`。

**`customer-logo-strip`** — 水平单色客户Logo条带。背景 `{colors.canvas}`，Logo使用 `{colors.muted}`，垂直间距 `{spacing.xl}`（32px）。

### 输入与表单

**`text-input`** — 深色文本输入框。背景 `{colors.surface-card}`，文本 `{colors.on-dark}`，圆角 `{rounded.md}`（8px），内边距 10px × 14px，高度 40px。

**`text-input-focused`** — 边框加粗至 `{colors.primary}`（黄色），用于强调。

### 标签 / 标记

**`badge-pill`** — 小型深色胶囊标签。背景 `{colors.surface-card}`，文本 `{colors.on-dark}`，字体类型 `{typography.caption}`，圆角 `{rounded.pill}`。

**`badge-yellow`** — 黄色胶囊用于“NEW”、“GET STARTED”强调。背景 `{colors.primary}`，文本 `{colors.on-primary}`，字体类型 `{typography.caption-uppercase}`，圆角 `{rounded.pill}`。

### 选项卡 / 过滤器

**`category-tab`** + **`category-tab-active`** — 深色标签导航。非激活状态：透明 + 淡化文本。激活状态：卡片背景色 + 深色文本。内边距 8px × 14px，圆角 `{rounded.md}`。

### CTA / 页脚

**`cta-band-yellow`** — 位于页脚之前的“按需部署”CTA条带。全黄色填充，黑色文本，圆角 `{rounded.lg}`，内边距 64px。包含一个 `{typography.display-md}` 标题和一个CTA——通常为黄色背景上的黑色按钮。

**`footer`** — 黑色页脚，贯穿所有页面。背景 `{colors.canvas}`，文本 `{colors.muted}`。桌面端显示 4 列链接列表，涵盖产品 / 使用场景 / 资源 / 公司。垂直间距 64px。ClickHouse品牌标识位于顶部，使用 `{colors.on-dark}` 字体。

## 设计建议与禁忌

> **中文导读**　应用到数据库产品时，保持“黑底酸黄技术排版”的视觉层次。用于生活方式杂志前，先复核信息密度与主操作的可见性。

### 做
- 每页均锚定在黑色画布上。黄色与黑色的搭配是品牌张力。
- 预留 `{colors.primary}`（黄色）用于主操作按钮、数据强调数字以及全屏填充的黄色 CTA 区域。元素层级上的黄色稀缺性与带层级上的广泛使用，使其具有强大表现力。
- 所有展示标题均使用 Inter 字体，字重 700，字间距 -1 到 -2.5px。
- 在 `{component.code-window-card}` 中展示真实的 SQL 代码块——ClickHouse 是数据库，展示查询语句，不要绘制营销性质的查询示意图。
- 使用 `{component.stat-callout}` 数字来建立可信度（社区规模、贡献者数量、性能基准）。黄色数据数字是标志性设计。
- 每个模块均以 `{spacing.section}`（96px）的垂直节奏为基准对齐。

### 不做
- 不引入第二个品牌色。ClickHouse 为单色系 + 黄色。
- 不在标题中使用粗体字重超过 700，或在标题中使用字重 500。层级关系取决于尺寸，而非字重渐变。
- 不在正文或大面积背景填充中使用黄色，除非是刻意设计的黄色卡片。
- 不在小徽标外使用圆角按钮 / 胶囊形按钮。标准按钮的圆角为 8px（md）。
- 不在连续两个带中重复相同的背景模式。黑色画布 → 深色功能卡片 → 黄色 CTA 卡片 → 黑色画布 → 代码窗口卡片。
- 不要用抽象插图替换 SQL 代码示意图。代码本身就是营销的驱动力。
- 不在系统已编码的范围内添加悬停状态样式。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 768px | 汉堡菜单；首屏 h1 72→36px；代码窗口卡片在下方堆叠；特性网格 1列以上；定价 1列以上 |
| 平板端 | 768–1024px | 顶部导航更紧凑；特性卡片 2及以上显示；定价 2及以上显示 |
| 台式机 | 1024–1440px | 全部顶部导航；3列以上特性卡片；3–4列以上定价层级 |
| 宽屏 | > 1440px | 与台式机相同，但留有更多空间；最大内容 1280px |

### 触摸目标
- `{component.button-primary}` 在最小 40 × 40px 时生效。
- `{component.button-icon-circular}` 严格为 36 × 36 —— 略低于 WCAG 44，视觉居中。
- `{component.text-input}` 的高度为 40px。

### 压缩策略
- 顶部导航在 < 768px 时折叠为汉堡菜单。
- 首屏 7-5 网格在移动端变为单列。
- 特性卡片网格减少列数，而非缩放。
- 代码窗口卡片保持字体大小；移动端卡片内支持水平滚动。
- 定价层级卡片收缩 4 → 2 → 1；特色层级黄色保持独立。

### 图片行为
- 深色原型中的代码块保持固定字体大小；在移动端通过横向滚动而非换行实现。
- 客户Logo单色条保持原生宽度；移动端行自动换行。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。参考其 YAML 键名（`{component.code-window-card}`, `{component.pricing-tier-card-featured}`）。
2. 原有组件的变体（`-active`、`-disabled`、`-focused`）作为独立条目存在。
3. 统一使用 `{token.refs}`，不直接写入十六进制色值。
4. 只记录默认和激活或按下状态，省略悬停状态。
5. 标题展示保持 Inter 700 字体，负字距。正文保持 Inter 400。
6. 黄色与黑色的搭配是品牌规范。不要用次要强调色软化这一搭配。
7. 对强调存疑时：先增大 Inter 700 字体大小，再添加颜色。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- 精确的黄色十六进制色（#faff69）来自截图采样；ClickHouse 可能会发布略有不同的官方品牌色。
- 超过 400 / 500 / 600 / 700 的 Inter 字重轴值未被正式化——仅记录了观察到的静态字重。
- 动画与过渡时长（代码打字效果、统计数值动画）不在范围内。
- 超出 `{component.text-input-focused}` 的表单验证状态未被提取。
- ClickHouse Cloud 产品实际界面（查询控制台、监控仪表盘、表浏览器）与营销网站共享部分设计令牌，但增加了许多产品专属组件，这些组件超出范围。
- 客户Logo条的精确透明度/处理方式存在差异——灰调是近似值。

## 设计词元原值

```yaml
---
version: alpha
name: ClickHouse-design-analysis
description: A high-performance database interface anchored on near-pure black canvas with electric yellow as the brand voltage. White typography in confident sans, yellow CTAs, and yellow-text stat numbers carry the brand voice across every page. Code blocks and product UI fragments embed directly in dark cards. The yellow + black pairing (and yellow used scarcely as accent) is the system's signature — brand identity without atmospheric decoration.

colors:
  primary: "#faff69"
  primary-active: "#e6eb52"
  primary-disabled: "#3a3a1f"
  ink: "#ffffff"
  body: "#cccccc"
  body-strong: "#e6e6e6"
  muted: "#888888"
  muted-soft: "#5a5a5a"
  hairline: "#2a2a2a"
  hairline-strong: "#3a3a3a"
  canvas: "#0a0a0a"
  surface-soft: "#121212"
  surface-card: "#1a1a1a"
  surface-elevated: "#242424"
  surface-yellow-band: "#faff69"
  on-primary: "#0a0a0a"
  on-dark: "#ffffff"
  on-yellow: "#0a0a0a"
  accent-emerald: "#22c55e"
  accent-rose: "#ef4444"
  accent-blue: "#3b82f6"
  success: "#22c55e"
  warning: "#f59e0b"
  error: "#ef4444"

typography:
  display-xl:
    fontFamily: "Inter, sans-serif"
    fontSize: 72px
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: -2.5px
  display-lg:
    fontFamily: "Inter, sans-serif"
    fontSize: 56px
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: -2px
  display-md:
    fontFamily: "Inter, sans-serif"
    fontSize: 40px
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: -1.5px
  display-sm:
    fontFamily: "Inter, sans-serif"
    fontSize: 32px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: -1px
  title-lg:
    fontFamily: "Inter, sans-serif"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: -0.3px
  title-md:
    fontFamily: "Inter, sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  title-sm:
    fontFamily: "Inter, sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  stat-display:
    fontFamily: "Inter, sans-serif"
    fontSize: 56px
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: -1.5px
  body-md:
    fontFamily: "Inter, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: 0
  body-sm:
    fontFamily: "Inter, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: 0
  caption:
    fontFamily: "Inter, sans-serif"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  caption-uppercase:
    fontFamily: "Inter, sans-serif"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 1.5px
  code:
    fontFamily: "JetBrains Mono, ui-monospace, monospace"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: 0
  button:
    fontFamily: "Inter, sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1
    letterSpacing: 0
  nav-link:
    fontFamily: "Inter, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0

rounded:
  xs: 4px
  sm: 6px
  md: 8px
  lg: 12px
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
    rounded: "{rounded.md}"
    padding: 12px 20px
    height: 40px
  button-primary-active:
    backgroundColor: "{colors.primary-active}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
  button-primary-disabled:
    backgroundColor: "{colors.primary-disabled}"
    textColor: "{colors.muted}"
    rounded: "{rounded.md}"
  button-secondary:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 12px 20px
    height: 40px
  button-text-link:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
  button-icon-circular:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.full}"
    size: 36px
  text-link:
    backgroundColor: transparent
    textColor: "{colors.primary}"
    typography: "{typography.body-md}"
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.nav-link}"
    height: 64px
  hero-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-xl}"
    padding: 96px
  hero-stat-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.stat-display}"
  feature-card-yellow:
    backgroundColor: "{colors.surface-yellow-band}"
    textColor: "{colors.on-yellow}"
    typography: "{typography.title-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  feature-card-dark:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  code-window-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.code}"
    rounded: "{rounded.lg}"
    padding: 24px
  product-mockup-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  pricing-tier-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-lg}"
    rounded: "{rounded.lg}"
    padding: 32px
  pricing-tier-card-featured:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.title-lg}"
    rounded: "{rounded.lg}"
    padding: 32px
  stat-callout:
    backgroundColor: transparent
    textColor: "{colors.primary}"
    typography: "{typography.stat-display}"
  cta-band-yellow:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.display-md}"
    rounded: "{rounded.lg}"
    padding: 64px
  text-input:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 10px 14px
    height: 40px
  text-input-focused:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.md}"
  category-tab:
    backgroundColor: transparent
    textColor: "{colors.muted}"
    typography: "{typography.nav-link}"
    rounded: "{rounded.md}"
    padding: 8px 14px
  category-tab-active:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.nav-link}"
    rounded: "{rounded.md}"
  badge-pill:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.caption}"
    rounded: "{rounded.pill}"
    padding: 4px 12px
  badge-yellow:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption-uppercase}"
    rounded: "{rounded.pill}"
    padding: 4px 12px
  events-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  customer-logo-strip:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.muted}"
    typography: "{typography.body-md}"
    padding: 32px
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.muted}"
    typography: "{typography.body-sm}"
    padding: 64px
---
```
