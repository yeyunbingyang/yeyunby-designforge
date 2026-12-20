# Raycast · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　近黑底板用细分隔线归类命令。选中行和快捷键提示保持在视线范围内。

Raycast 的营销网站看起来像是一张扩展的产品截图。Chrome 是产品内命令面板在营销尺度上的呈现：纯近黑色画布（`{colors.canvas}` — `#07080a`），细线 1px 边框（`{colors.hairline}` — `#242728`），带有圆角的命令面板风格卡片，圆角在 6 到 16px 之间，采用 Inter 字体搭配全局启用的 **ss03 风格集**（一个单字符——替代字符 `g`——赋予 Raycast 字体其标志性的微妙差异），一个单一的白色 CTA 胶囊按钮锚定每一个主要操作，以及为分类插图保留的小块饱和强调色。

该系统实际上只有一种界面模式——深色模式——并配有微弱的三层界面层级（`{colors.canvas}` → `{colors.surface}` → `{colors.surface-elevated}` → `{colors.surface-card}`），用于承载卡片、卡片内的面板以及键位图标背景。标志性的装饰性细节是首页 hero 区域顶部的一条 **红色对角条渐变带**，作为标题背景的启动提示（红色在 chrome 中仅此一次出现）。除此之外，chrome 中的颜色仅用于扩展和功能插图内的分类强调色：Hacker News 黄色、Slack 红色、Linear 绿色、信息蓝色。

设计理念是“营销页面即产品”。页面节奏宽松（`{spacing.section}` 96px），但页面从未中断调性连续性——整个网站保持单一深色模式，全屏展示 Raycast 的实际命令面板/商店/AI 聊天界面，字体连字设置（`ss03`）继承自产品内应用的文本渲染。

**关键特性：**
- 单一深色表面模式，搭配 4 级别表面层级：`{colors.canvas}`（#07080a）→ `{colors.surface}`（#0d0d0d）→ `{colors.surface-elevated}`（#101111）→ `{colors.surface-card}`（#121212）
- 白色 CTA 胶囊按钮（`{colors.primary}` — #ffffff）是通用的主操作；其余所有元素均为单色深色
- 使用 Inter 字体，全局开启 `font-feature-settings: "calt", "kern", "liga", "ss03"` —— ss03 替代字体 `g` 是品牌语调的一部分
- 细线 1px 边框（`{colors.hairline}` — #242728）承载所有卡片边缘；系统中不存在阴影效果
- 多圆角卡片语汇：`{rounded.sm}`（6px）用于按键，`{rounded.md}`（8px）用于按钮和小型卡片，`{rounded.lg}`（10px）用于功能卡片，`{rounded.xl}`（16px）用于首屏命令面板模拟容器
- 饱和度较高的类别强调色（`{colors.accent-yellow}` 用于 Hacker News，`{colors.accent-red}` 用于 Slack/Apple，`{colors.accent-green}` 用于生产力工具，`{colors.accent-blue}` 用于信息类）仅出现在扩展程序图标图像中——绝不出现在 chrome 中
- 首屏顶部的标志性红色斜条渐变带 — 三个斜向条纹在 `{colors.hero-stripe-start}` → `{colors.hero-stripe-end}` 之间，每页最多使用一次

## 配色

> **中文导读**　先看主色 `#ffffff`，再对照以下色值在背景、文字和操作中的分工。`primary`（#ffffff）、`primary-pressed`（#e8e8e8）、`on-primary`（#000000）、`ink`（#f4f4f6）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#ffffff` | `主要操作` |
| `primary-pressed` | `#e8e8e8` | `主要操作` |
| `on-primary` | `#000000` | `对应背景上的前景色` |
| `ink` | `#f4f4f6` | `文字与图形` |
| `body` | `#cdcdcd` | `正文` |
| `charcoal` | `#d3d3d4` | `专用色，参照下文` |
| `mute` | `#9c9c9d` | `专用色，参照下文` |
| `ash` | `#6a6b6c` | `专用色，参照下文` |
| `stone` | `#434345` | `专用色，参照下文` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-dark-mute` | `rgba(255,255,255,0.72)` | `对应背景上的前景色` |
| `canvas` | `#07080a` | `画布` |
| `surface` | `#0d0d0d` | `界面表面` |
| `surface-elevated` | `#101111` | `界面表面` |
| `surface-card` | `#121212` | `界面表面` |
| `button-fg` | `#18191a` | `专用色，参照下文` |
| `hairline` | `#242728` | `细边线` |
| `hairline-soft` | `rgba(255,255,255,0.08)` | `细边线` |
| `hairline-strong` | `rgba(255,255,255,0.16)` | `细边线` |
| `accent-blue` | `#57c1ff` | `强调` |
| `accent-blue-soft` | `rgba(87,193,255,0.15)` | `强调` |
| `accent-red` | `#ff6161` | `强调` |
| `accent-red-soft` | `rgba(255,97,97,0.15)` | `强调` |
| `accent-green` | `#59d499` | `强调` |
| `accent-green-soft` | `rgba(89,212,153,0.15)` | `强调` |
| `accent-yellow` | `#ffc533` | `强调` |
| `accent-yellow-soft` | `rgba(255,197,51,0.15)` | `强调` |
| `hero-stripe-start` | `#ff5757` | `专用色，参照下文` |
| `hero-stripe-end` | `#a1131a` | `专用色，参照下文` |
| `key-bg-start` | `#121212` | `专用色，参照下文` |
| `key-bg-end` | `#0d0d0d` | `专用色，参照下文` |

> **源页面：** `/`（首页），`/store`（扩展市场页），`/core-features/ai`（功能页），`/pricing`（套餐层级页），`/thomas/hacker-news`（单个扩展详情页）。Chrome 色彩方案在所有五页中完全一致 — 深色底面阶梯、细线边框、白色 CTA、ss03 支持的字体样式在每页中均相同。

### 品牌与强调色
- **白色**（`{colors.primary}` — `#ffffff`）：通用主操作按钮胶囊形背景。“下载” / “安装扩展” / “获取专业版” — 每个主操作均采用此背景。
- **白色按压态**（`{colors.primary-pressed}` — `#e8e8e8`）：主按钮胶囊的按压状态 — 单个凹陷暗化。
- **在主色上**（`{colors.on-primary}` — `#000000`）：纯黑色文字在白色 CTA 上 — 系统中黑色文字仅出现在此位置。

### 界面底色
- **画布**（`{colors.canvas}` — `#07080a`）：纯近黑色页面背景。所有页面的主导底色。
- **底面**（`{colors.surface}` — `#0d0d0d`）：卡片和提升面板的背景 — 比画布浅一个灰度层级。
- **提升底面**（`{colors.surface-elevated}` — `#101111`）：按钮三级填充、文本输入框填充、商店搜索栏填充、胶囊标签激活填充。
- **表面卡片** (`{colors.surface-card}` — `#121212`): app-icon-tile 背景，键帽填充，命令面板行悬停状态。
- **按钮前景色（在卡片内）** (`{colors.button-fg}` — `#18191a`): 用于特色定价层级卡片背景中的稀有深色卡片变体。
- **细线** (`{colors.hairline}` — `#242728`): 全局的 1px 卡片边框，贯穿所有页面的每一条卡片边缘。
- **细线柔和** (`{colors.hairline-soft}` — `rgba(255,255,255,0.08)`): 在半透明叠加图层上的更细微边框。
- **细线加强** (`{colors.hairline-strong}` — `rgba(255,255,255,0.16)`): 在常规细线显得过于柔和时使用的更强 1px 分隔线。

### 文字
- **墨色** (`{colors.ink}` — `#f4f4f6`): 在深色画布上的主标题文字，略微偏浅白以与近黑色背景保持色调一致。
- **正文** (`{colors.body}` — `#cdcdcd`): 默认段落文字和内联链接颜色。
- **炭色** (`{colors.charcoal}` — `#d3d3d4`): 当墨色显得过暗时，略微更明亮的正文颜色。
- **中性色** (`{colors.mute}` — `#9c9c9d`): 元数据、页脚链接文字、次要标题文字。
- **灰色** (`{colors.ash}` — `#6a6b6c`): 禁用状态文字，最低优先级的辅助信息。
- **石色** (`{colors.stone}` — `#434345`): 最低优先级的标题文字和禁用图标颜色。
- **在深色背景上的文字** (`{colors.on-dark}` — `#ffffff`): 交互状态下的主文字（按钮标签、聚焦标签）。
- **在深色背景上的中性色** (`{colors.on-dark-mute}` — `rgba(255,255,255,0.72)`): 在深色表面上的半透明次要文字。

### 语义色
- **Accent Blue** (`{colors.accent-blue}` — `#57c1ff`) + **Soft** (`{colors.accent-blue-soft}` — `rgba(87,193,255,0.15)`): 信息提示和信息徽章 — 用于特征插图内部以及罕见的“新”胶囊按钮。
- **Accent Red** (`{colors.accent-red}` — `#ff6161`) + **Soft** (`{colors.accent-red-soft}` — `rgba(255,97,97,0.15)`): 破坏性/错误提示 + Slack/Apple 类别强调色，在扩展插图中使用。
- **Accent Green** (`{colors.accent-green}` — `#59d499`) + **Soft** (`{colors.accent-green-soft}` — `rgba(89,212,153,0.15)`): 成功状态 + 扩展插图中的生产力类别强调色。
- **Accent Yellow** (`{colors.accent-yellow}` — `#ffc533`) + **Soft** (`{colors.accent-yellow-soft}` — `rgba(255,197,51,0.15)`): “警告”语义 + Hacker News 的橙黄色，在首页 hero 区域中作为最显著的强调色出现。

### 品牌渐变
- **Hero Stripe Gradient** — 三条对角红色条纹叠加在首页 hero 非常顶部，从 `{colors.hero-stripe-start}` (`#ff5757`) 渐变到 `{colors.hero-stripe-end}` (`#a1131a`)。Chrome 系统中唯一的色彩渐变 — 每页最多使用一次，专用于 hero 弹窗启动时刻。
- **Keycap Gradient** — 小型键形背景使用从 `{colors.key-bg-start}` (`#121212`) 到 `{colors.key-bg-end}` (`#0d0d0d`) 的微妙线性渐变，赋予 Raycast 的键帽 UI 一丝 3D-key 的质感。

## 字体排版

> **中文导读**　标题样张使用 `Inter`，字号 `64px`，字重 `600`，行高 `1.1`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `Inter` | `64px` | `600` | `1.1` | `0` |
| `display-lg` | `Inter` | `56px` | `500` | `1.17` | `0.2px` |
| `heading-xl` | `Inter` | `24px` | `500` | `1.6` | `0.2px` |
| `heading-lg` | `Inter` | `22px` | `500` | `1.15` | `0` |
| `heading-md` | `Inter` | `20px` | `500` | `1.4` | `0.2px` |
| `heading-sm` | `Inter` | `18px` | `500` | `1.4` | `0.2px` |
| `body-lg` | `Inter` | `18px` | `400` | `1.6` | `0` |
| `body-md` | `Inter` | `16px` | `400` | `1.6` | `0` |
| `body-strong` | `Inter` | `16px` | `500` | `1.4` | `0.2px` |
| `body-sm` | `Inter` | `14px` | `400` | `1.6` | `0` |
| `body-sm-strong` | `Inter` | `14px` | `500` | `1.6` | `0.2px` |
| `caption-md` | `Inter` | `13px` | `400` | `1.4` | `0.1px` |
| `caption-sm` | `Inter` | `12px` | `400` | `1.5` | `0.4px` |
| `link-md` | `Inter` | `16px` | `500` | `1.4` | `0.3px` |
| `button-md` | `Inter` | `14px` | `500` | `1.6` | `0.2px` |

### 字体族
**Inter** 是系统的主字体，包含 `Inter Fallback` 系统的备用变体。关键的是，Raycast 全站启用 `font-feature-settings: "calt", "kern", "liga", "ss03"` —— **ss03 风格集** 替换为 Inter 的替代 `g` 字形（单层开口 `g`），这是品牌的核心字型细节。标准连字 (`liga`)、字距调整 (`kern`) 和上下文替代 (`calt`) 也均被激活。显示层级还启用 `ss02` 和 `ss08`，并禁用标准 `liga`，以呈现首屏“Raycast Pro”字标其独特的几何结构。

在文档中，除内联 `<code>` 标签外，未使用任何等宽字体；营销页面所有内容均使用 Inter。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 64px | 600 | 1.1 | 0 | 首屏“为完美工具而生” / “全新方式……”标题（含 `liga: 0`、`ss02`、`ss08`） |
| `{typography.display-lg}` | 56px | 500 | 1.17 | 0.2px | 小节标题（“探索”、“定价”、商店首屏“商店”） |
| `{typography.heading-xl}` | 24px | 500 | 1.6 | 0.2px | 子小节标题、定价层级名称 |
| `{typography.heading-lg}` | 22px | 500 | 1.15 | 0 | 中段功能标题 |
| `{typography.heading-md}` | 20px | 500 | 1.4 | 0.2px | 卡片组标题、卡片内标题 |
| `{typography.heading-sm}` | 18px | 500 | 1.4 | 0.2px | 小标题、扩展卡片标题 |
| `{typography.body-lg}` | 18px | 400 | 1.6 | 0 | 首屏主视觉，首屏副标题 |
| `{typography.body-md}` | 16px | 400 | 1.6 | 0 | 默认正文，段落文本 |
| `{typography.body-strong}` | 16px | 500 | 1.4 | 0.2px | 行内强调，主导航链接 |
| `{typography.body-sm}` | 14px | 400 | 1.6 | 0 | 卡片描述，次要文案 |
| `{typography.body-sm-strong}` | 14px | 500 | 1.6 | 0.2px | 卡片标签，表格表头文本 |
| `{typography.caption-md}` | 13px | 400 | 1.4 | 0.1px | 标注文本，元数据 |
| `{typography.caption-sm}` | 12px | 400 | 1.5 | 0.4px | 最小功能文本，徽章标签 |
| `{typography.link-md}` | 16px | 500 | 1.4 | 0.3px | 行内正文锚点链接 |
| `{typography.button-md}` | 14px | 500 | 1.6 | 0.2px | 普通按钮标签 |

### 排版原则
层级采用 1.6 行高阶梯适用于正文，采用 1.1–1.4 阶梯适用于显示/标题。字间距始终为正（0.1–0.4px），略微拉开字形，使 Raycast 的界面在深色背景下的正文部分呈现出通透感。`ss03` 的风格设定是品牌最具辨识度的排版细节；若缺少它，正文字体将与普通 Inter 无异，失去 Raycast 的独特渲染效果。

### 关于字体替代方案
Inter 是开源字体，并托管于 Google Fonts；可直接加载。为保持品牌标志性外观，必须在正文元素上启用 `font-feature-settings: "calt", "kern", "liga", "ss03"`。缺少 `ss03` 时，字体风格会明显呈现为“Inter 默认样式”而非“Raycast”风格。在无法加载 Inter 的系统中，文档规定的降级方案是 `Inter Fallback`（自托管变体）→ `system-ui`。**JetBrains Mono** 或 **Geist Mono** 可作为需要时的内联代码标签替代字体，尽管 Raycast 的营销界面极少使用代码风格文本。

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
| `section` | `96px` |

### 间距系统
- **基础单位：** 8px（支持 2/4/12px 步用于紧凑的内联间距）。
- **令牌（前言部分）：** `{spacing.xxs}` (2px) · `{spacing.xs}` (4px) · `{spacing.sm}` (8px) · `{spacing.md}` (12px) · `{spacing.lg}` (16px) · `{spacing.xl}` (24px) · `{spacing.xxl}` (32px) · `{spacing.section}` (96px)。
- **通用页面节奏：** 集合中每页均采用 `{spacing.section}` (96px) 作为主要内容区块之间的垂直间距。卡片网格使用 `{spacing.lg}` (16px) 的栏间距；卡片内边距在功能卡片中为 `{spacing.xl}` (24px)，在商店扩展卡片中为 `{spacing.lg}` (16px)。

### 网格与容器
- **最大宽度：** 桌面端内容区域约为 ~1240px，栏间距为 24px（超宽屏下约为 ~48px）。首屏命令面板 Mockup 会更宽（约为 ~1080px），页面背景延伸至全 bleed。
- **扩展插件网格：** 在桌面端为 2 列，卡片以 2 行堆叠排列，移动端收缩为 1 列。每个卡片为横向布局，左侧为大型方形应用图标，右侧为文案和“安装”按钮。
- **定价层级网格：** 在桌面端为 3 列（免费 / 专业 / 专业+高级AI），在移动端收缩为 1 列堆叠排列。
- **推荐插件卡片网格：** 在桌面端位于商店页面顶部的“推荐”行中为 3 列。
- **对比表格：** 在定价页面中位于层级卡片下方，全宽显示 —— 5 列表格（免费 / 专业 / 高级AI / 为团队定制 / 企业版），包含功能行。
- **页脚：** 在桌面端为 6 列横向链接网格，移动端在平板端收缩为 2 列，在手机端收缩为 1 列。

### 空白空间设计哲学
空白空间充裕，画布连续无断点。各板块之间间距为 96px，无任何装饰性分隔线——从首屏主视觉到页脚，深色画布始终边缘相连。在每个板块内，内容左对齐，呈紧凑列布局，首页功能行中命令面板示意图占据右侧 50 至 60% 区域。标志性的装饰元素——红色对角条渐变带——仅出现在首个主视觉区块中；从第二区块开始，页面整体为单色深灰。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 — 实线 | 无边框，无阴影 | 用于画布叠加区块、主视觉文字、页脚正文的默认样式 |
| 1 — 轻边框 | 1px 实线 `{colors.hairline}` (#242728) | `{colors.surface}` 上的所有卡片、店铺扩展卡片、定价层级卡片 |
| 2 — 强边框 | 1px 实线 `{colors.hairline-strong}` | 更强的行内分隔线，对比表格中的行分隔线 |
| 3 — 表面层级高度 | `{colors.canvas}` → `{colors.surface}` → `{colors.surface-elevated}` → `{colors.surface-card}` | 用于构建层级感的多级背景色阶梯，无需阴影实现深度感 |

系统完全不使用投影阴影层级。深度完全由表面颜色阶梯构建：在深色色阶中，每级更浅的色调均被视为离用户更近的一层。

### 装饰性深度
深度来自产品图片和一条条带渐变色的条带：
- **首屏条带渐变** — 三条对角线红色条带（`{colors.hero-stripe-start}` → `{colors.hero-stripe-end}`）叠加在首页首屏条带上，营造出发布banner/运动模糊的效果。这是系统标志性的装饰时刻。
- **命令面板示意图** — 完整 fidelity 的 Raycast 产品内 UI 截图（实际的 Spotlight 风格覆盖层，带有圆角键帽、命令行以及强调色图标）嵌入在首页首屏和功能条目中。这些才是品牌装饰。
- **应用图标方块** — 小型 48–64px 圆角方块，展示真实应用图标（Slack、Spotify、Figma、Notion、Linear、Hacker News）嵌入在商店和功能插图中。
- **键帽图标** — 在线使用微小的渐变填充圆角键帽图标，用于表示键盘快捷键（例如 `⌘ K`），并带有轻微的 `{colors.key-bg-start}` → `{colors.key-bg-end}` 线性渐变，暗示物理键帽表面。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（4px）、`sm`（6px）、`md`（8px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `4px` |
| `sm` | `6px` |
| `md` | `8px` |
| `lg` | `10px` |
| `xl` | `16px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 首屏条带、主导航、页脚、全屏结构表面 |
| `{rounded.xs}` | 4px | 键帽图标、徽章型芯片、小型内嵌标签 |
| `{rounded.sm}` | 6px | 命令面板行、内嵌按钮、微芯片 |
| `{rounded.md}` | 8px | 标准按钮、文本输入框、店铺搜索栏、应用图标卡片、店铺扩展卡片 |
| `{rounded.lg}` | 10px | 特性卡片、命令面板模拟卡片、定价层级卡片 |
| `{rounded.xl}` | 16px | 大型首屏命令面板模拟容器、超大特性面板 |
| `{rounded.full}` | 9999px | 胶囊型标签、头像圆圈 |

圆角词汇集群在 4 和 16px 之间紧密分布，大部分 chrome 为 6–10px。系统在卡片上从不采用平面设计（0px），除非是完全圆润的胶囊形组件，否则不会超过 16px。

### 摄影几何
不存在传统摄影。视觉元素仅限于：
- **命令面板模拟** —— 完整保真度的 Raycast 界面截图，尺寸为 16:9 或 4:3，置于 `{rounded.xl}`（16px）容器内。
- **应用图标卡片** —— 48–64px 的正方形，尺寸为 `{rounded.md}`（8px），显示真实应用图标。
- **头像圆圈** —— 32–40px，尺寸为 `{rounded.full}`，用于扩展插件作者署名。
- **首屏条渐变** —— 全屏填充，无宽高比。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“搜索并执行本地命令”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 8px 16px · 高度 36px` |
| `button-primary-pressed` | `背景色 {colors.primary-pressed} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.md}` |
| `button-secondary` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 8px 16px · 高度 36px` |
| `button-tertiary` | `背景色 {colors.surface-elevated} · 文字色 {colors.on-dark} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 8px 16px · 高度 36px` |
| `button-disabled` | `背景色 {colors.surface-elevated} · 文字色 {colors.ash} · 圆角 {rounded.md}` |
| `install-button` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 6px 14px` |
| `text-input` | `背景色 {colors.surface-elevated} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 8px 12px · 高度 36px` |
| `text-input-focused` | `背景色 {colors.surface-elevated} · 文字色 {colors.on-dark} · 圆角 {rounded.md}` |
| `store-search-bar` | `背景色 {colors.surface-elevated} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 10px 16px · 高度 44px` |
| `command-palette-row` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 6px 10px` |
| `command-palette-row-active` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.sm}` |
| `pill-tab` | `背景色 transparent · 文字色 {colors.body} · 排版 {typography.body-sm} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `pill-tab-active` | `背景色 {colors.surface-elevated} · 文字色 {colors.on-dark} · 排版 {typography.body-sm} · 圆角 {rounded.full}` |
| `badge-pro` | `背景色 {colors.surface-elevated} · 文字色 {colors.on-dark-mute} · 排版 {typography.caption-sm} · 圆角 {rounded.xs} · 内边距 2px 6px` |
| `badge-info-soft` | `背景色 {colors.accent-blue-soft} · 文字色 {colors.accent-blue} · 排版 {typography.caption-sm} · 圆角 {rounded.xs} · 内边距 2px 8px` |
| `keycap` | `背景色 {colors.surface-card} · 文字色 {colors.body} · 排版 {typography.caption-md} · 圆角 {rounded.xs} · 内边距 1px 6px · 高度 20px` |
| `command-palette-card` | `背景色 {colors.surface} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 0px` |
| `feature-card-dark` | `背景色 {colors.surface} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `feature-card-elevated` | `背景色 {colors.surface-elevated} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `store-extension-card` | `背景色 {colors.surface} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 16px` |
| `pricing-tier-card` | `背景色 {colors.surface} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `pricing-tier-card-featured` | `背景色 {colors.surface-elevated} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `hero-stripe-band` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.display-xl} · 圆角 {rounded.none} · 内边距 96px 48px` |
| `app-icon-tile` | `背景色 {colors.surface-card} · 圆角 {rounded.md} · size 48px` |
| `app-icon-tile-large` | `背景色 {colors.surface-card} · 圆角 {rounded.md} · size 64px` |
| `primary-nav` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.body-sm-strong} · 圆角 {rounded.none} · 高度 56px` |
| `footer-section` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-sm} · 圆角 {rounded.none} · 内边距 64px 48px` |
| `link-inline` | `文字色 {colors.on-dark} · 排版 {typography.link-md}` |

> **根据系统政策，未记录悬停状态**。每个设计规范仅包含默认状态和激活/按下状态。

### 按钮

**`button-primary`** —— Raycast 的通用 CTA
- 背景 `{colors.primary}`（白色），文字 `{colors.on-primary}`（黑色），字体 `{typography.button-md}`，内边距 `8px 16px`，高度约 36px，圆角 `{rounded.md}`。
- 用于“下载”（固定在顶部导航栏的 CTA）、“获取专业版”、“安装”——所有表面中的每一个主要操作。
- 按下状态存在于 `button-primary-pressed` — 背景变暗为 `{colors.primary-pressed}`。

**`button-secondary`** — 透明文字按钮
- 背景透明，文字 `{colors.on-dark}`，字体 `{typography.button-md}`，内边距 `8px 16px`，高度 ~36px，圆角 `{rounded.md}`。
- 低强调操作：“登录”（顶部导航）、“了解更多 →”、“在 GitHub 查看”。

**`button-tertiary`** — 软表面按钮
- 背景 `{colors.surface-elevated}`，文字 `{colors.on-dark}`，类型 `{typography.button-md}`，内边距 `8px 16px`，高度 ~36px，圆角 `{rounded.md}`。
- 中等强调：“观看演示”、“查看扩展”、“管理”按钮位于卡片内。

**`button-disabled`**
- 背景 `{colors.surface-elevated}`，文字 `{colors.ash}` — 显示为浅色的辅助状态。

**`install-button`** — 店铺页安装胶囊按钮
- 背景透明，带有 1px 实心 `{colors.hairline-strong}` 边框，文字 `{colors.on-dark}`，字体 `{typography.button-md}`，内边距 `6px 14px`，圆角 `{rounded.md}`。
- 位于每个店铺扩展卡片的右边缘，标注“安装扩展”。

### 过滤与标签芯片

**`pill-tab`** + **`pill-tab-active`** — 小型筛选标签条
- 默认：背景透明，文字 `{colors.body}`，字体 `{typography.body-sm}`，内边距 `4px 10px`，圆角 `{rounded.full}`。
- 激活状态：背景变为 `{colors.surface-elevated}`，文字 `{colors.on-dark}` — 标签“抬升”一个界面层级。
- 用于店铺筛选行（“所有扩展”、“最近添加”、“最受欢迎”）及类似分段控件。

**`badge-pro`** — 小型 Pro/计划标签
- 背景 `{colors.surface-elevated}`，文字 `{colors.on-dark-mute}`，类型 `{typography.caption-sm}`，内边距 `2px 6px`，圆角 `{rounded.xs}`。
- 价格层级卡片上的行内“Pro”/“Pro+”/“Free”层级标识。

**`badge-info-soft`** — 透明信息标签
- 背景 `{colors.accent-blue-soft}`，文字 `{colors.accent-blue}`，类型 `{typography.caption-sm}`，内边距 `2px 8px`，圆角 `{rounded.xs}`。
- 罕见的“New”/“Beta”行内标签。

### 输入与表单

**`text-input`** + **`text-input-focused`**
- 默认：背景 `{colors.surface-elevated}`，文字 `{colors.on-dark}`，1px 实线 `{colors.hairline}`，类型 `{typography.body-md}`，内边距 `8px 12px`，高度 ~36px，圆角 `{rounded.md}`。
- 聚焦状态：相同底色；1px 边框变为 `{colors.hairline-strong}` —— 是一种微妙的变亮效果，而非彩色边框。

**`store-search-bar`** — 店铺页面搜索框
- 背景 `{colors.surface-elevated}`，文字 `{colors.on-dark}`，类型 `{typography.body-md}`，内边距 `10px 16px`，高度 ~44px，圆角 `{rounded.md}`。
- 位于店铺页面首屏主视觉顶部，左侧有放大镜图标，以及“Search the store...”占位文本。高度略大于标准 `text-input`。

### 卡片与容器

**`command-palette-card`** — 首页主视觉命令面板示意
- 容器：背景 `{colors.surface}`，1px 实线 `{colors.hairline}`，内边距 0（面板内容填满卡片），圆角 `{rounded.lg}` 或 `{rounded.xl}`，取决于主视觉尺寸。
- 布局：顶部标题条带，带有 macOS 交通灯圆点 + 一个搜索输入行，主体部分为垂直堆叠的 `{component.command-palette-row}` 项目，底部右角为键帽提示集群。

**`command-palette-row`** + **`command-palette-row-active`** — 命令面板内的单行项
- 默认：透明背景，文字 `{colors.on-dark}` 使用 `{typography.body-md}`，内边距 `6px 10px`，圆角 `{rounded.sm}`。
- 激活状态：背景 `{colors.surface-card}`（比周围配色卡片浅一个等级）——表示选中状态。
- 每行包含一个小的应用图标方块 + 标签 + 可选的键位快捷键位于右侧边缘。

**`feature-card-dark`** — 标准产品功能卡片
- 容器：背景 `{colors.surface}`，1px 实心 `{colors.hairline}`，内边距 `{spacing.xl}`（24px），圆角 `{rounded.lg}`。
- 用于首页和功能页上的 2 或 3 列布局 —— 将小型产品预览图或应用图标行与正文内容及“了解更多 →”`{component.button-secondary}` 配对。

**`feature-card-elevated`** — 略微抬升的变体
- 与 `feature-card-dark` 相同的边框样式，但背景变为 `{colors.surface-elevated}` —— 用于交替功能行中打破视觉节奏。

**`store-extension-card`** — 店铺页扩展卡片
- 容器：背景 `{colors.surface}`，1px 实心 `{colors.hairline}`，内边距 `{spacing.lg}`（16px），圆角 `{rounded.md}`。
- 布局：左侧 48px `{component.app-icon-tile}`，中间垂直堆叠产品名称 + 作者元数据 + 1 行描述，右侧边缘 `{component.install-button}`。

**`pricing-tier-card`** — 价格计划卡片（默认层级）
- 容器：背景 `{colors.surface}`，1px 实心 `{colors.hairline}`，内边距 `{spacing.xl}`（24px），圆角 `{rounded.lg}`。
- 布局：层级名称使用 `{typography.heading-xl}`（24px），价格以较大数字显示在 `{typography.display-lg}`，正文描述在 `{typography.body-lg}`，CTA `{component.button-primary}`（或 `{component.button-secondary}` 用于免费层级），功能清单包含 `✓` 图标。

**`pricing-tier-card-featured`** — 中间“Pro”特色层级
- 相同的边框但背景翻转为 `{colors.surface-elevated}`（亮度降低一个等级）—— 唯一区分特色层级与周围卡片的视觉提示。

**`hero-stripe-band`** — 首页首屏主视觉，带有红色条纹渐变
- 背景 `{colors.canvas}`，顶部一半叠加三条对角红色条纹（`{colors.hero-stripe-start}` → `{colors.hero-stripe-end}`）。
- 内边距 `{spacing.section}` 96px 垂直 / 48px 水平，圆角 `{rounded.none}`。
- 包含首屏标题文字 `{typography.display-xl}` 和一个单个 `{component.button-primary}` “下载” 主操作按钮。

### 装饰性

**`app-icon-tile`** — 小型 48px 方形应用图标
- 背景 `{colors.surface-card}`，内边距 0（图标填满卡片区域），圆角 `{rounded.md}`，尺寸 48×48。
- 用于命令面板行和商店扩展卡片中。

**`app-icon-tile-large`** — 64px 特性变体
- 相同但尺寸为 64×64。用于特色商店卡片和首页主视觉插画行中。

**`keycap`** — 键盘快捷键图标
- 背景 `{colors.surface-card}`，带有微妙的线性渐变 `{colors.key-bg-start}` → `{colors.key-bg-end}`，文字 `{colors.body}` 使用 `{typography.caption-md}` 字体，内边距 `1px 6px`，高度约 20px，圆角 `{rounded.xs}`。
- 用于内联命令面板快捷键提示，如 `⌘ K`、`⏎`、`Esc`。在纯黑色背景上呈现“物理按键”的质感。

### 导航

**`primary-nav`**
- 背景 `{colors.canvas}`，文字 `{colors.on-dark}`，高度约 56px，字体 `{typography.body-sm-strong}`，圆角 `{rounded.none}`，底部带有 1px `{colors.hairline}` 边线。
- 布局（桌面端）：左侧为 Raycast 字样标志，中间对齐的导航集群（“Pro · AI · Store · Manual · Changelog · Blog · Pricing”），右侧集群（登录链接 + 始终为白色 `{component.button-primary}` 的“下载”操作按钮胶囊）。

**顶部导航（移动端）**
- 左侧为汉堡菜单图标，中央为 Raycast 字样标志，右侧为“下载”白色操作按钮胶囊。主导航折叠为一个全屏抽屉，从左侧滑出。

### 页脚

**`footer-section`**
- 背景 `{colors.canvas}`，文字 `{colors.body}`，使用 `{typography.body-sm}` 字体，内边距 `64px 48px`，带有 1px `{colors.hairline}` 的顶部分隔线。
- 布局：6 列横向链接网格（产品 · 核心功能 · 热门扩展 · 公司 · 社区 · Raycast 旗下）；列标题使用 `{typography.body-sm-strong}` `{colors.on-dark}` 字体，链接列表使用 `{typography.body-sm}` `{colors.body}` 字体。
- 底部行：小型 Raycast 字样标志 + 一个订阅新闻通讯输入框，右侧为 `{component.button-primary}` “订阅”。
- 页脚区域最顶部有一条细微的红色渐变条纹重复——是首屏对角条纹主题的微弱呼应。

### 行内

**`link-inline`** — 正文段落中的锚点链接
- 默认无下划线的 `{colors.on-dark}` 文字；聚焦时添加下划线。行内正文链接为纯白色，而非带色调的强调色，以保持深色背景在色调上的纯净。

## 设计建议与禁忌

> **中文导读**　应用到快捷启动时，保持“近黑细线命令面板”的视觉层次。用于海报画廊前，先复核信息密度与主操作的可见性。

### 做
- 整个网站统一渲染为连续的深色模式。系统中不存在浅色主题变体。
- 使用 `{colors.primary}`（白色胶囊形）作为每一个主操作按钮。没有第二种主色——白色就是品牌行动。
- 从界面底色梯度中构建层级（`{colors.canvas}` → `{colors.surface}` → `{colors.surface-elevated}` → `{colors.surface-card}`），永远不要使用阴影。
- 在正文元素上启用 `font-feature-settings: "calt", "kern", "liga", "ss03"`。ss03 替代版 `g` 是品牌标识的一部分。
- 将 `{component.command-palette-card}` 的 mockup 固定为首屏的承重视觉。真实 Raycast UI 是品牌。
- 在正文中使用 `{component.keycap}` 字形以指示键盘快捷键。微妙的键位背景渐变（`{colors.key-bg-start}` → `{colors.key-bg-end}`）是品牌唯一的“深度”装饰。
- 仅在首屏带中使用 `{colors.hero-stripe-start}` → `{colors.hero-stripe-end}` 红色渐变一次，每页仅一次。绝不在页面更深层处重复条形渐变。
- 仅在扩展功能和特性插图内部使用饱和类别强调色（`{colors.accent-yellow}`、`{colors.accent-red}`、`{colors.accent-green}`、`{colors.accent-blue}`）——绝不用于 Chrome 按钮或文本。

### 不做
- 不引入浅色模式。系统从设计上仅支持深色模式。
- 不在卡片上添加阴影效果。层级效果由表面色阶构建，而非通过阴影实现。
- 不将 `{colors.primary}`（白色）替换为带色调的强调色作为主操作按钮。纯白色是品牌行动色。
- 不要在文本、按钮或chrome表面使用饱和的强调色（`{colors.accent-yellow}`、`{colors.accent-red}`、`{colors.accent-green}`、`{colors.accent-blue}`）。这些颜色应用于扩展插件的视觉表现中。
- 不要在首屏主视觉带之外重复使用首屏条渐变。单带规则是系统的限制。
- 不要在 `ss03` 特性标志未启用的情况下使用 Inter 字体。Chrome 将失去其独特的声音。
- 不要在卡片的四周边距都添加 32px+。系统在卡片内部的边距控制在 16 至 24px 之间。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| ultrawide | 1920px+ | 内容最大宽度保持在 1240px；外侧栏间距扩展至 ~80px |
| desktop-large | 1440px | 默认 — 3 及以上为定价网格，2 及以上为商店扩展网格 |
| desktop | 1280px | 与更窄的外侧栏间距相同 |
| desktop-small | 1024px | 3 及以上定价坍缩至 2+1；主导航保持横向 |
| tablet | 768px | 定价 → 1 及以上堆叠；主导航变为汉堡菜单抽屉 |
| mobile | 480px | 所有内容为单列；首屏 `{typography.display-xl}` 尺寸缩放至 64px → ~36px |
| mobile-narrow | 320px | 段落边距收紧至 48px |

### 触摸目标
所有交互元素符合 WCAG AA 标准 36px+。`{component.button-primary}` 和 `{component.button-tertiary}` 高度为 36px，内边距为 16px。`{component.text-input}` 高度为 36px。`{component.store-search-bar}` 高度为 44px（高于 AAA）。`{component.pill-tab}` 高度约为 24–28px，内边距为 10px，延伸至 36–40px，通过内边距实现可点击（高于 AA 但低于 AAA —— 故意设计，芯片布局紧凑）。`{component.install-button}` 高度约为 ~32px，内边距为 14px。

### 压缩策略
- **主导航栏：** 桌面端水平集群 → 平板端折叠菜单抽屉 768px。白色“下载”操作按钮在所有断点均保持可见。
- **首屏命令面板示意：** 桌面端全保真 2 列布局，左侧为文案 + 右侧为示意 → 平板端垂直堆叠，示意位于文案下方 → 移动端示意缩放至约 ~80% 宽度。
- **商店扩展网格：** 2 及以上设备 → 1 及以上设备在平板端。
- **定价层级网格：** 3 及以上设备 → 2+1 在桌面小屏端 → 1 及以上设备在平板端堆叠。
- **对比表格：** 桌面端全 5 列布局 → 平板端水平滚动 → 移动端垂直卡片堆叠，每张卡片对应一个层级。
- **页脚：** 6 及以上设备链接列 → 平板端 3 列 → 移动端横屏端 2 列 → 移动端 1 列。
- **区块内边距：** `{spacing.section}`（96px）在台式机 → 64px 在平板 → 48px 在移动端。
- **首屏标题：** 桌面端为 `{typography.display-xl}`（64px），随断点层级按 56px / 44px / 36px 缩放。

### 图片行为
系统中唯一的“视觉元素”是产品内的 Raycast UI 截图和小型应用图标资产：
- **命令面板示意图** 随容器动态缩放；产品内 UI 本身是响应式的，并在每个断点处重新渲染。
- **应用图标卡片** 在每个断点处始终保持 48–64px 的固定尺寸；它们以灵活的行形式排列，当宽度变窄时自动换行。
- **首屏条形渐变** 在每个断点处始终位于首屏区域顶部，且条形角度保持不变。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。提取其 YAML 配置并验证每个属性均能正确解析。
2. 直接引用组件名称和令牌（`{colors.primary}`, `{component.button-primary-pressed}`, `{rounded.md}`）—— 不作同义改写。
3. 编辑后运行 `npx @google/design.md lint DESIGN.md` — `broken-ref`、`contrast-ratio` 和 `orphaned-tokens` 警告自动标记问题。
4. 新增变体作为独立组件条目（`-pressed`、`-disabled`、`-active`）添加——不要将其嵌套在正文内容中。
5. 默认正文使用 `{typography.body-md}`（16px / 400 / 1.6）；需要强调时使用 `{typography.body-strong}`；严格保留 `{typography.display-xl}` 仅用于首屏区域。
6. 每个视口内保持 `{colors.primary}`（白色 CTA 胶囊）的稀有性——每个折叠区域最多一个实心白色胶囊。
7. 引入新组件时，先询问是否能使用现有的界面层级 + 8px-半径 + ss03-Inter 字体词汇来表达，再添加新 token。系统的强大之处在于几乎无需新增 token。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- **移动端截图未捕获** — 响应式行为基于桌面证据和断点堆栈，合成 Raycast 的移动端模式（汉堡菜单、单列网格、首屏缩放）。
- **悬停状态未被系统政策记录**。Raycast 产品内的命令面板行具有丰富的悬停交互，本文件未涵盖这些内容。
- **产品内应用边框**（实际运行在 macOS 上的 Raycast 启动器）在营销截图中被引用，但在此未作为独立 UI 系统进行文档化。营销网站有相关记录；产品内应用界面是其自身的设计系统。
- **仅存在深色模式** — 捕获的界面中不存在亮色模式。
- **表单验证状态** 除聚焦输入框边框处理外，其余状态均未出现在捕获的界面中。
- **认证边框**（账户仪表盘、账单设置、团队管理）未包含在捕获的页面中。

## 设计词元原值

```yaml
---
version: alpha
name: Raycast-design-analysis
analysis: "A dark-canvas developer-tools system that treats the marketing page like an extended product screenshot — pure-near-black background, command-palette mockups as the hero, Inter typography with the ss03 stylistic set turned on, and a single white CTA pill that doesn't break the inky atmosphere. The chrome reads like Raycast's own command-palette UI scaled up to a marketing page: monochrome dark surfaces with a faint surface ladder (#07080a → #0d0d0d → #101111), tight 6–10px radius on cards, hairline 1px borders in #242728, and rare splashes of saturated accent (Hacker News yellow, Slack red, Mac green, info blue) reserved for product-tile category illustrations. The signature visual moment is a red gradient hero wordmark — three diagonal red stripes laid across the very top of the home page like a launch-banner — paired with full-bleed product UI screenshots that show Raycast's actual command palette, store, and AI chat surfaces."
description: |
  Raycast's marketing system reads like an extended product screenshot. The chrome IS the in-product chrome at marketing scale: pure-near-black canvas, hairline 1px borders, command-palette-style cards, Inter typography with the ss03 stylistic set enabled site-wide, white CTA pill, and a small set of saturated category accent colors (yellow / red / green / blue) reserved for extension and feature illustrations. Section rhythm is generous (~96px) but the page never breaks tonal continuity — the whole site sits in one continuous dark mode.

colors:
  primary: "#ffffff"
  primary-pressed: "#e8e8e8"
  on-primary: "#000000"
  ink: "#f4f4f6"
  body: "#cdcdcd"
  charcoal: "#d3d3d4"
  mute: "#9c9c9d"
  ash: "#6a6b6c"
  stone: "#434345"
  on-dark: "#ffffff"
  on-dark-mute: "rgba(255,255,255,0.72)"
  canvas: "#07080a"
  surface: "#0d0d0d"
  surface-elevated: "#101111"
  surface-card: "#121212"
  button-fg: "#18191a"
  hairline: "#242728"
  hairline-soft: "rgba(255,255,255,0.08)"
  hairline-strong: "rgba(255,255,255,0.16)"
  accent-blue: "#57c1ff"
  accent-blue-soft: "rgba(87,193,255,0.15)"
  accent-red: "#ff6161"
  accent-red-soft: "rgba(255,97,97,0.15)"
  accent-green: "#59d499"
  accent-green-soft: "rgba(89,212,153,0.15)"
  accent-yellow: "#ffc533"
  accent-yellow-soft: "rgba(255,197,51,0.15)"
  hero-stripe-start: "#ff5757"
  hero-stripe-end: "#a1131a"
  key-bg-start: "#121212"
  key-bg-end: "#0d0d0d"

typography:
  display-xl:
    fontFamily: Inter
    fontSize: 64px
    fontWeight: 600
    lineHeight: 1.1
    letterSpacing: 0
    fontFeature: '"calt", "kern", "liga", "ss03"'
  display-lg:
    fontFamily: Inter
    fontSize: 56px
    fontWeight: 500
    lineHeight: 1.17
    letterSpacing: 0.2px
    fontFeature: '"calt", "kern", "liga", "ss03"'
  heading-xl:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: 500
    lineHeight: 1.6
    letterSpacing: 0.2px
    fontFeature: '"calt", "kern", "liga", "ss03"'
  heading-lg:
    fontFamily: Inter
    fontSize: 22px
    fontWeight: 500
    lineHeight: 1.15
    letterSpacing: 0
    fontFeature: '"calt", "kern", "liga", "ss03"'
  heading-md:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0.2px
    fontFeature: '"calt", "kern", "liga", "ss03"'
  heading-sm:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0.2px
    fontFeature: '"calt", "kern", "liga", "ss03"'
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: 0
    fontFeature: '"calt", "kern", "liga", "ss03"'
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: 0
    fontFeature: '"calt", "kern", "liga", "ss03"'
  body-strong:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0.2px
    fontFeature: '"calt", "kern", "liga", "ss03"'
  body-sm:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: 0
    fontFeature: '"calt", "kern", "liga", "ss03"'
  body-sm-strong:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.6
    letterSpacing: 0.2px
    fontFeature: '"calt", "kern", "liga", "ss03"'
  caption-md:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0.1px
    fontFeature: '"calt", "kern", "liga", "ss03"'
  caption-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0.4px
    fontFeature: '"calt", "kern", "liga", "ss03"'
  link-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0.3px
    fontFeature: '"calt", "kern", "liga", "ss03"'
  button-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.6
    letterSpacing: 0.2px
    fontFeature: '"calt", "kern", "liga", "ss03"'

rounded:
  none: 0px
  xs: 4px
  sm: 6px
  md: 8px
  lg: 10px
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
  section: 96px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 8px 16px
    height: 36px
  button-primary-pressed:
    backgroundColor: "{colors.primary-pressed}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
  button-secondary:
    backgroundColor: "transparent"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 8px 16px
    height: 36px
  button-tertiary:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 8px 16px
    height: 36px
  button-disabled:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.ash}"
    rounded: "{rounded.md}"
  install-button:
    backgroundColor: "transparent"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 6px 14px
  text-input:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 8px 12px
    height: 36px
  text-input-focused:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.md}"
  store-search-bar:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 10px 16px
    height: 44px
  command-palette-row:
    backgroundColor: "transparent"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 6px 10px
  command-palette-row-active:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
  pill-tab:
    backgroundColor: "transparent"
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.full}"
    padding: 4px 10px
  pill-tab-active:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.full}"
  badge-pro:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.on-dark-mute}"
    typography: "{typography.caption-sm}"
    rounded: "{rounded.xs}"
    padding: 2px 6px
  badge-info-soft:
    backgroundColor: "{colors.accent-blue-soft}"
    textColor: "{colors.accent-blue}"
    typography: "{typography.caption-sm}"
    rounded: "{rounded.xs}"
    padding: 2px 8px
  keycap:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.body}"
    typography: "{typography.caption-md}"
    rounded: "{rounded.xs}"
    padding: 1px 6px
    height: 20px
  command-palette-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 0px
  feature-card-dark:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  feature-card-elevated:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  store-extension-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 16px
  pricing-tier-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  pricing-tier-card-featured:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  hero-stripe-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-xl}"
    rounded: "{rounded.none}"
    padding: 96px 48px
  app-icon-tile:
    backgroundColor: "{colors.surface-card}"
    rounded: "{rounded.md}"
    size: 48px
  app-icon-tile-large:
    backgroundColor: "{colors.surface-card}"
    rounded: "{rounded.md}"
    size: 64px
  primary-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm-strong}"
    rounded: "{rounded.none}"
    height: 56px
  footer-section:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"
    padding: 64px 48px
  link-inline:
    textColor: "{colors.on-dark}"
    typography: "{typography.link-md}"
---
```
