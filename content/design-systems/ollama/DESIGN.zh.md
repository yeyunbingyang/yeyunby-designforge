# Ollama · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　白底等宽文本把注意力集中到命令行。输入、输出与提示符仅靠字重和行距区分。

Ollama 的网站在 AI 工具领域中是设计最薄弱的营销界面，而这正是其设计意图。首页看起来就像经过精心排版的 Markdown README：一个居中的 36px 标题位于一个柔和灰色的胶囊形 `curl` 安装代码片段之上，下方是一个黑色的“下载”主操作按钮，唯一的装饰是手绘风格的 llama 动物形象。其余内容 —— 自动化工作模块、"本地启动，云端扩展" 价格组合、"你的数据始终属于你" 保证条幅、`/pricing` 处的常见问题墙 —— 都位于同一张纸白色画布（`{colors.canvas}`）上，以安静的 `{colors.body}` 中性色承载文本内容。系统即文档，文档即系统。

设计哲学是几何化的：每一个交互元素都简化为 `{rounded.full}` (9999px) —— 按钮、搜索胶囊、安装片段胶囊、文本输入框以及终端交通灯圆点。没有装饰性阴影，没有渐变，除了 llama 之外，没有其他首屏插图。卡片（仅在 `/pricing` 上出现的少数卡片）采用柔和的 `{rounded.lg}` (12px) 和一条 1px 的细线。整个系统中唯一的反向设计是深色的“Max”定价层级 —— `{colors.surface-dark}`，文字为白色，是整个刻意保持平面布局中唯一吸引注意力的表面。

字体搭配 SF Pro Rounded（用于标题，字重 500–600）与操作系统的默认无衬线字体（`ui-sans-serif`）用于正文和 `ui-monospace` 用于代码。标题字体的圆润感是 Chrome 唯一的“个性”体现——它温和呼应 `{rounded.full}` 按钮的几何形态，但并不刻意装饰。

**关键特性：**
- 白色纸面 `{colors.canvas}` 从头到尾，无界面底色切换——整页如同一张连续的纸张
- 居中对齐的首屏，标题为 `{typography.display-xl}` SF Pro Rounded，无副标题，仅在 llama 下方添加一条简短的“Power OpenClaw with Ollama”说明文字
- 胶囊形几何结构无处不在：每一个按钮和胶囊输入均为 `{rounded.full}`；卡片使用 `{rounded.lg}`；除板块分隔线外，没有任何元素具有尖角
- 单色 CTA 系统：纯黑色 `{colors.primary}` 胶囊承载所有操作；定价卡片内的“获取 Pro”/“获取 Max”是唯一变体
- 内联 `curl` 安装代码片段以胶囊形式呈现，搭配 `{typography.code-md}` —— 最具标志性的元素，直接位于首屏标题下方
- 终端模拟卡片，包含 macOS 交通灯圆点及内联 `ollama launch openclaw` 示例 —— 首页唯一的“产品预览”
- 深色反转 `{component.pricing-card-dark}` 用于最高级“Max”计划，打破整体纯白色节奏，每页仅出现一次

## 配色

> **中文导读**　先看主色 `#000000`，再对照以下色值在背景、文字和操作中的分工。`primary`（#000000）、`on-primary`（#ffffff）、`ink`（#000000）、`ink-deep`（#090909）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#000000` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `ink` | `#000000` | `文字与图形` |
| `ink-deep` | `#090909` | `文字与图形` |
| `charcoal` | `#525252` | `专用色，参照下文` |
| `body` | `#737373` | `正文` |
| `mute` | `#a3a3a3` | `专用色，参照下文` |
| `canvas` | `#ffffff` | `画布` |
| `surface-soft` | `#fafafa` | `界面表面` |
| `surface-card` | `#ffffff` | `界面表面` |
| `hairline` | `#e5e5e5` | `细边线` |
| `hairline-strong` | `#d4d4d4` | `细边线` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-dark-mute` | `rgba(255,255,255,0.7)` | `对应背景上的前景色` |
| `surface-dark` | `#171717` | `界面表面` |
| `focus-ring` | `rgba(59,130,246,0.5)` | `专用色，参照下文` |
| `link` | `#000000` | `链接` |
| `link-mute` | `#737373` | `链接` |
| `terminal-red` | `#ff5f56` | `专用色，参照下文` |
| `terminal-yellow` | `#ffbd2e` | `专用色，参照下文` |
| `terminal-green` | `#27c93f` | `专用色，参照下文` |

> **源页面：** `/`（首页）和 `/pricing`。Chrome 色彩方案在两者中完全一致 —— 仅内容不同

### 品牌与强调色
- **纯黑**（`{colors.primary}` — `#000000`）：品牌色。每一个主操作按钮、每一个黑色胶囊、导航中的每一个链接，以及每一个实心图标。不存在其他“品牌色”
- **墨深**（`{colors.ink-deep}` — `#090909`）：主胶囊的按下态黑色 —— 比纯黑深一个层级

### 界面底色
- **画布色**（`{colors.canvas}` — `#ffffff`）：页面本身。系统中几乎所有的界面底色
- **软底色** (`{colors.surface-soft}` — `#fafafa`): 搜索胶囊按钮背景，搜索胶囊，次要标签背景，需要时交替填充的行背景。
- **深底色** (`{colors.surface-dark}` — `#171717`): 深色“Max”定价卡片和深色CTA条。系统中唯一的反色底面。
- **极细线** (`{colors.hairline}` — `#e5e5e5`): 1px 卡片边框，页脚上方的分隔线，FAQ行之间的分隔线。
- **极细线加强版** (`{colors.hairline-strong}` — `#d4d4d4`): 需要额外分隔时使用的略微更粗的分隔线（例如，无关FAQ组之间）。

### 文字
- **墨色** (`{colors.ink}` — `#000000`): 所有标题，主导航链接，浅色底面上的按钮文字，定价卡片上的价格。
- **炭色** (`{colors.charcoal}` — `#525252`): 列表项文字和禁用状态的次要文本。
- **正文色** (`{colors.body}` — `#737373`): 段落文本、FAQ答案、页脚链接文字的默认正文颜色——系统中仅次于纯黑色的最常用文字颜色。
- **中性色** (`{colors.mute}` — `#a3a3a3`): 标题副文本，终端模拟器内部“评论”区域的灰色，最低优先级的辅助文本。
- **On Dark** (`{colors.on-dark}` — `#ffffff`): 在 `{colors.surface-dark}` 上的主文本。
- **深底色中性色** (`{colors.on-dark-mute}` — `rgba(255,255,255,0.7)`): 深色“Max”定价卡片内的次要文本。

### 语义色
系统在公开营销界面中并未设置任何错误/成功/警告色系——没有验证状态，没有破坏性操作流程，也没有提示栏。唯一具有语义的色彩是终端mockup中macOS终端的交通灯颜色：

- **终端红色** (`{colors.terminal-red}` — `#ff5f56`): 关闭窗口点。
- **终端黄色** (`{colors.terminal-yellow}` — `#ffbd2e`): 最小化点。
- **终端绿色** (`{colors.terminal-green}` — `#27c93f`): 放大点。

这些颜色仅出现在 `{component.terminal-card}` 内部，无其他用途。

### 聚焦状态
- **聚焦环** (`{colors.focus-ring}` — `rgba(59,130,246,0.5)`): 透明蓝色浏览器默认聚焦环，围绕可交互元素。系统中唯一的蓝色。

## 字体排版

> **中文导读**　标题样张使用 `SF Pro Rounded`，字号 `36px`，字重 `500`，行高 `1.11`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `SF Pro Rounded` | `36px` | `500` | `1.11` | `0` |
| `display-lg` | `SF Pro Rounded` | `30px` | `500` | `1.2` | `0` |
| `heading-lg` | `SF Pro Rounded` | `24px` | `600` | `1.33` | `0` |
| `heading-md` | `ui-sans-serif` | `20px` | `500` | `1.4` | `0` |
| `heading-sm` | `ui-sans-serif` | `18px` | `500` | `1.56` | `0` |
| `body-md` | `ui-sans-serif` | `16px` | `400` | `1.5` | `0` |
| `body-strong` | `ui-sans-serif` | `16px` | `500` | `1.5` | `0` |
| `body-sm` | `ui-sans-serif` | `14px` | `400` | `1.43` | `0` |
| `body-sm-strong` | `ui-sans-serif` | `14px` | `500` | `1.43` | `0` |
| `caption-sm` | `ui-sans-serif` | `12px` | `400` | `1.33` | `0` |
| `code-md` | `ui-monospace` | `16px` | `400` | `1.5` | `0` |
| `code-sm` | `ui-monospace` | `14px` | `400` | `1.43` | `0` |
| `button-md` | `ui-sans-serif` | `14px` | `500` | `1` | `0` |

### 字体族
- **SF Pro Rounded** (标题展示) — 苹果的圆角几何无衬线字体，用于标题层级 500 和 600，从 `{typography.display-xl}` (36px) 到 `{typography.heading-lg}` (24px) 的标题。若不可用则降级至 `system-ui` → `-apple-system`。
- **ui-sans-serif** (正文、链接、按钮、字幕) — 操作系统的默认无衬线字体。承担所有非展示文本角色，字重为 12 至 20px。若不可用则依次降级至 `system-ui` 及平台emoji字体族。
- **ui-monospace**（代码、安装片段、命令标签）—— 操作系统默认的等宽字体。用于终端模拟器内部、行内 `curl` 安装胶囊按钮以及任何行内 `<code>` 格式化。降级顺序为 SFMono-Regular → Menlo → Monaco → Consolas。

SF Pro Rounded 显示字体与系统无衬线正文字体搭配系统等宽代码字体，刻意呈现“原生苹果”风格——设计决策是不进行字体选择。品牌显示字体会破坏系统文档的自然感。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 36px | 500 | 1.11 | 0 | 首屏标题（“使用开源模型构建的最简单方式”）|
| `{typography.display-lg}` | 30px | 500 | 1.2 | 0 | 主要部分标题（“定价”、“常见问题”）|
| `{typography.heading-lg}` | 24px | 600 | 1.33 | 0 | 正文内的小标题（“自动化你的工作”、“本地启动，云端扩展”）|
| `{typography.heading-md}` | 20px | 500 | 1.4 | 0 | 定价层级名称（“免费”、“专业”、“旗舰”），卡片标题 |
| `{typography.heading-sm}` | 18px | 500 | 1.56 | 0 | 常见问题标签，卡片副标题 |
| `{typography.body-md}` | 16px | 400 | 1.5 | 0 | 默认正文内容，常见问题答案，段落文案 |
| `{typography.body-strong}` | 16px | 500 | 1.5 | 0 | 行内强调，主导航链接 |
| `{typography.body-sm}` | 14px | 400 | 1.43 | 0 | 特性要点（“在数据中心级硬件上访问更大模型”），页脚链接 |
| `{typography.body-sm-strong}` | 14px | 500 | 1.43 | 0 | 按钮标签，定价卡片顶部文字（“更快解决更复杂的任务”） |
| `{typography.caption-sm}` | 12px | 400 | 1.33 | 0 | 页脚版权行，最小字号的元信息文字 |
| `{typography.code-md}` | 16px | 400 | 1.5 | 0 | 安装代码片段 `curl` 行，终端命令行中 |
| `{typography.code-sm}` | 14px | 400 | 1.43 | 0 | 终端输出行，内联 `<code>` 芯片 |
| `{typography.button-md}` | 14px | 500 | 1 | 0 | 系统中每个按钮的标签 |

### 排版原则
字体设计专为在浅白色背景上小尺寸下的可读性而构建。SF Pro Rounded 在标题字面的柔和终端效果几乎承担了全部品牌表达；所有低于 20px 的内容均采用操作系统的默认无衬线字体，其显示效果与 docs.ollama.com 及 Ollama CLI 自身帮助文本在终端中的呈现方式完全一致。几乎无字间距变化，无仅用于显示的字重，无斜体，标题到正文的层级比例被紧密压缩（36 → 30 → 24 → 20 → 16），使页面呈现为一个连贯可读的列，而非营销金字塔。

### 关于字体替代方案
SF Pro Rounded 是苹果授权的，仅在 macOS/iOS 上提供。在其他系统上会降级为 `system-ui`（根据平台分别为 Segoe UI / Roboto / DejaVu Sans）—— Ollama 明确承认在 Windows/Linux 上标题字体的外观会略有不同。最接近的开源替代方案是 **Nunito**（圆角几何无衬线字体，字重 500/600）。对于正文字体，**Inter** 在渲染指标上几乎与 `system-ui` 完全匹配。对于代码，**JetBrains Mono** 或 **Fira Code** 是 `ui-monospace` 的标准开源替代方案。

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
| `section` | `88px` |

### 间距系统
- **基线单位：** 8px（可提供更细的 2/4/6px 步长以适应紧凑的行内间距）
- **令牌（前端元数据）：** `{spacing.xxs}` (2px) · `{spacing.xs}` (4px) · `{spacing.sm}` (8px) · `{spacing.md}` (12px) · `{spacing.lg}` (16px) · `{spacing.xl}` (24px) · `{spacing.xxl}` (32px) · `{spacing.section}` (88px)
- **通用板块节奏：** 每页内容区块之间的垂直间距均使用 `{spacing.section}` (88px)，例如首屏 → 自动化 → 开始本地/扩展云端 → 你的数据始终属于你 → 入门页底部号召行动。这是系统中最大的间距令牌，且被广泛使用。
- **卡片内部内边距：** 价格卡片在四周均使用 `{spacing.xxl}` (32px)；FAQ 行使用 `{spacing.lg}` (16px) 的垂直间距，无水平内边距。

### 网格与容器
- **最大宽度：** ~720px 内容列，首页布局为单列窄阅读区域，特定部分内可选 2 列分割。
- **定价网格：** 桌面端为 3 列卡片，内容最大宽度为 ~960px；在 768px 以下收缩为 1 列。
- **自动化工作拆分：** 桌面端 50/50 左文本/右终端模拟图；移动端垂直堆叠，终端位于文本下方。
- **常见问题：** 单列堆叠行，完整占据 720px 内容列宽度。
- **页脚：** 单行小体文本链接，桌面端居中对齐，窄屏下换行至两行。

### 空白空间设计哲学
空白空间是整个布局。各部分之间以 88px 的纯白色空间分隔，从不使用装饰性分隔线，也从不使用彩色条带。在每个部分内部，内容置于紧凑的阅读列中，不使用装饰性列、提示框或抬升卡片。网站将页面视为长格式 Markdown 文档，各部分之间的空白等同于 Markdown 源码中的空行。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 — 平面 | 无边框，无阴影 | 首屏、自动化工作、你的数据始终属于你、页脚 — 页面中的主要设计风格 |
| 1 — 裁边线边框 | 1px 实线 `{colors.hairline}` | 价格卡片、FAQ 行分隔线、终端模拟卡片 |
| 2 — 深色反转 | `{colors.surface-dark}` 填充 | 深色“Max”价格卡片和深色 CTA 条 — 系统中唯一的“提升”表面使用颜色，而非阴影 |

系统完全没有投影层级。没有任何部分抬升、漂浮或分层。除头发线边框外，唯一提供深度暗示的是最高层级价格卡片上的单个深色表面，用于吸引注意力。

### 装饰性深度
网站在传统意义上的装饰性深度几乎为零。所谓的“深度”完全来自两个反复出现的设计元素：
- **手绘的羊驼吉祥物** — 出现在首屏顶部、每个价格卡片顶部，以及“你的数据始终属于你”部分的锁图标旁边。它是系统中唯一的插图。
- **单线条绘制的锁图标** — 用于数据隐私部分。仅描边，无填充，使用 `{colors.ink}`。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`sm`（6px）、`md`（8px）、`lg`（12px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `sm` | `6px` |
| `md` | `8px` |
| `lg` | `12px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 导航栏、页脚、FAQ 行分隔线 — 平面结构线条 |
| `{rounded.sm}` | 6px | 内联代码标签、命令标签 |
| `{rounded.md}` | 8px | 罕见的中等圆角表面（例如下拉面板） |
| `{rounded.lg}` | 12px | 价格卡片、终端模拟卡片 |
| `{rounded.full}` | 9999px | 每个按钮、每个胶囊输入框、安装代码片段胶囊、搜索胶囊、交通灯圆点 |

主导的形状语汇仅有两个值：所有交互元素使用胶囊形（`{rounded.full}`），少数卡片使用 12px（`{rounded.lg}`）。没有中等圆角的“柔和卡片”——界面要么是胶囊形，要么是带有足够大圆角的矩形，以视觉上呈现刻意的柔和感。

### 摄影几何
没有摄影。唯一具有图像感的元素是：
- **吉祥物羊驼** — 手绘线稿插图，首屏中尺寸为~80–120px，在作为定价卡片眉标图标时尺寸为~32–48px。
- **锁图标** — 在隐私部分使用单描边线稿。
- **macOS 交通灯圆点** — 在终端模拟卡片内，三个实心圆圈位于 12px (`{rounded.full}`) 处。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“准备本地模型指令”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 8px 20px · 高度 36px` |
| `button-primary-active` | `背景色 {colors.ink-deep} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.full}` |
| `button-secondary` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 8px 20px · 高度 36px` |
| `button-pill-on-dark` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 8px 20px` |
| `button-disabled` | `背景色 {colors.surface-soft} · 文字色 {colors.mute} · 圆角 {rounded.full}` |
| `search-pill` | `背景色 {colors.surface-soft} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.full} · 内边距 8px 16px · 高度 36px` |
| `search-pill-focused` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.full}` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.full} · 内边距 8px 16px · 高度 40px` |
| `text-input-focused` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.full}` |
| `install-snippet` | `背景色 {colors.surface-soft} · 文字色 {colors.ink} · 排版 {typography.code-md} · 圆角 {rounded.full} · 内边距 12px 20px · 高度 48px` |
| `command-tag` | `背景色 {colors.surface-soft} · 文字色 {colors.ink} · 排版 {typography.code-sm} · 圆角 {rounded.full} · 内边距 6px 12px` |
| `terminal-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.code-sm} · 圆角 {rounded.lg} · 内边距 16px` |
| `terminal-traffic-lights` | `圆角 {rounded.full} · size 12px` |
| `pricing-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `pricing-card-dark` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `feature-bullet` | `文字色 {colors.charcoal} · 排版 {typography.body-sm}` |
| `faq-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.none} · 内边距 16px 0px` |
| `link-inline` | `文字色 {colors.ink} · 排版 {typography.body-md}` |
| `link-mute` | `文字色 {colors.body} · 排版 {typography.body-sm}` |
| `primary-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm-strong} · 圆角 {rounded.none} · 高度 56px` |
| `footer-section` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.caption-sm} · 圆角 {rounded.none} · 内边距 32px 24px` |
| `cta-strip-dark` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.heading-lg} · 圆角 {rounded.lg} · 内边距 24px 32px` |

> **根据系统政策，未记录悬停状态**。每个设计规范仅包含默认状态和激活/按下状态。

### 按钮

**`button-primary`** — 全系统通用的 Ollama 主操作按钮
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体 `{typography.button-md}`，内边距 `8px 20px`，高度 `36px`，圆角 `{rounded.full}`。
- 用于“下载”（顶部导航）、“登录”（顶部导航，与下载配对）、“创建账户”、“获取 Pro”、“获取 Max”——系统中的每一个主要操作。
- 按下状态存在于 `button-primary-active` — 背景变为 `{colors.ink-deep}`。

**`button-secondary`** — 光线背景上的轮廓样式替代方案
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1px 实线 `{colors.hairline-strong}`，字体 `{typography.button-md}`，内边距 `8px 20px`，高度 `36px`，圆角 `{rounded.full}`。
- 作为次要操作使用 — 例如，当与黑色“下载”胶囊按钮搭配时，顶部导航栏中的“登录”胶囊按钮；在紧凑形式下，“查看更多应用 →”箭头链接。

**`button-pill-on-dark`** — 深色背景上的白色胶囊按钮
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.button-md}`，圆角 `{rounded.full}`。
- 位于深色“Max”定价卡片内部，作为“获取 Max”主操作按钮 — 反转标准主色，使深色卡片本身成为视觉焦点，白色胶囊按钮则作为操作提示呈现。

**`button-disabled`**
- 背景 `{colors.surface-soft}`，文字 `{colors.mute}`，圆角 `{rounded.full}` — 平面柔和灰。

### 输入与表单

**`search-pill`** + **`search-pill-focused`**
- 默认：背景 `{colors.surface-soft}`，文字 `{colors.ink}`，字体 `{typography.body-sm}`，内边距 `8px 16px`，高度 `36px`，圆角 `{rounded.full}`。居中锚定于主导航栏，前缀带有小型放大镜图标，占位符为“搜索模型”。
- 聚焦状态：背景变为 `{colors.canvas}`，浏览器默认 `{colors.focus-ring}` 透明蓝色环出现。

**`text-input`** + **`text-input-focused`**
- 默认：背景 `{colors.canvas}`，1px 实线 `{colors.hairline}`，字体 `{typography.body-md}`，内边距 `8px 16px`，高度 `40px`，圆角 `{rounded.full}`。
- 聚焦状态：1px 墨色边框 + 浏览器默认聚焦环。

**`install-snippet`** — 标志性安装胶囊按钮
- 背景 `{colors.surface-soft}`，文字 `{colors.ink}` 使用 `{typography.code-md}`，内边距 `12px 20px`，高度 `48px`，圆角 `{rounded.full}`。
- 包含字面意义上的 `curl -fsSL https://ollama.com/install.sh | sh` 安装命令，右侧有一个小复制图标。位于首屏标题下方，作为页面最显著的“主操作按钮”。

**`command-tag`** — 小型内联命令标签
- 背景 `{colors.surface-soft}`，文字 `{colors.ink}` 使用 `{typography.code-sm}`，内边距 `6px 12px`，圆角 `{rounded.full}`。
- 用于“自动化你的工作”部分的 `ollama launch openclaw` 示例标签及类似内联命令演示。

### 卡片与容器

**`terminal-card`** — 首页唯一的“产品预览”
- 容器：背景 `{colors.canvas}`，1px 实心 `{colors.hairline}`，内边距 `{spacing.lg}`（16px），圆角 `{rounded.lg}`。
- 标题：三个 `{component.terminal-traffic-lights}` 点（红色/黄色/绿色位于 12px），固定在卡片左上角。
- 正文：终端输出使用 `{typography.code-sm}`，注释使用 `{colors.mute}`，活跃命令使用 `{colors.ink}`。

**`terminal-traffic-lights`**
- 三个 12px 填充圆圈位于 `{rounded.full}`：`{colors.terminal-red}`，`{colors.terminal-yellow}`，`{colors.terminal-green}`。以三列排列，圆圈之间间距为 `{spacing.xs}`。

**`pricing-card`** — 免费 / 专业版等级
- 容器：背景 `{colors.canvas}`，1px 实心 `{colors.hairline}`，内边距 `{spacing.xxl}`（32px），圆角 `{rounded.lg}`。
- 布局：顶部放置小型 llama 动物形象图标 (~32px)，层级名称使用 `{typography.heading-md}`，一行层级描述，大价格显示在 `{typography.display-lg}`（`$0` / `$20`），单个 `{component.button-primary}` 主操作按钮，分隔线，`{typography.body-sm-strong}` “全部免费，加上：” 标题，列出 `{component.feature-bullet}` 行项。

**`pricing-card-dark`** — 最高层级（反向显示）
- 与 `pricing-card` 相同的布局，但背景为 `{colors.surface-dark}`，文字为 `{colors.on-dark}`，次级文字为 `{colors.on-dark-mute}`，操作按钮为 `{component.button-pill-on-dark}`。反向设计是系统唯一的“注意此处”提示。

**`feature-bullet`** — 价格卡片列表项
- 在 `{colors.ink}` 处显示 inline `✓` 对勾，后接 `{typography.body-sm}` 文字，使用 `{colors.charcoal}` 字体。无背景，无边框，仅是行与行之间以 `{spacing.sm}` 分隔的堆叠结构。

**`faq-row`** — `/pricing` 常见问题条目
- 容器：背景 `{colors.canvas}`，内边距 `16px 0`，底部边框 1px，边框颜色 `{colors.hairline}`。
- 问题：`{typography.heading-sm}`（18px / 500）使用 `{colors.ink}` 字体。
- 回答：`{typography.body-md}`（16px / 400）使用 `{colors.body}` 字体，直接位于问题下方，间距为 `{spacing.xs}`。始终展开——无折叠 accordion。

**`cta-strip-dark`** — 罕见的深色主操作带
- 背景 `{colors.surface-dark}`，文字 `{colors.on-dark}` 使用 `{typography.heading-lg}` 字体，内边距 `24px 32px`，圆角 `{rounded.lg}`。在不同部分间稀疏使用。

### 行内

**`link-inline`** — 正文段落中的锚点链接
- `{colors.ink}` 文字带下划线。默认装饰为 `text-decoration: underline`。

**`link-mute`** — 长段落文本中的次级锚点
- `{colors.body}` 文字带下划线，默认显示——用于常见问题答案（“查看 [hello@ollama.com](mailto:)”）和页脚。

### 导航

**`primary-nav`**
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，高度 56px，类型 `{typography.body-sm-strong}`，圆角 `{rounded.none}`。
- 布局（桌面端）：左侧为 llama 图标，右侧依次为“模型 · 文档 · 价格”文本链接，居中对齐 `{component.search-pill}`，右侧集中显示“登录”+ 黑色 `{component.button-primary}` “下载”。

**顶部导航（移动端）**
- 左侧为 llama 图标，右侧为汉堡菜单触发器。搜索胶囊在触发时扩展为全宽。菜单以垂直堆叠方式列出“模型 · 文档 · 价格 · 登录 · 下载”，行间距为 `{spacing.lg}`。

### 页脚

**`footer-section`**
- 背景 `{colors.canvas}`，1px 顶部边框 `{colors.hairline}`，内边距 `32px 24px`，字体 `{typography.caption-sm}` `{colors.body}`。
- 一行小型链接： “下载 · 博客 · 文档 · GitHub · Discord · X · 联系 · 隐私 · 条款” + 右侧的“© 2026 Ollama”版权信息。在窄屏上换为两行显示。

## 设计建议与禁忌

> **中文导读**　应用到本地模型时，保持“白底单色等宽终端”的视觉层次。用于摄影杂志前，先复核信息密度与主操作的可见性。

### 做
- 将页面视为 Markdown 文档：单列阅读区，各部分之间留有充足的 `{spacing.section}` 空白，不使用装饰性分隔线。
- 所有主要操作均使用 `{component.button-primary}`（黑色胶囊）。不使用绿色，不使用蓝色，不使用品牌调色的 CTA。
- 所有交互元素默认使用 `{rounded.full}`。卡片使用 `{rounded.lg}`（12px），这是唯一例外。
- 首屏主标题使用 `{typography.display-xl}` SF Pro Rounded，其余内容使用 `{typography.body-md}` 系统无衬线字体。避免使用中间显示尺寸。
- 为每页保留 exactly 一个“请看这里”的时刻，用于 `{component.pricing-card-dark}`（深色反色背景）——绝不可重复使用。
- 将安装命令和 CLI 示例内容嵌入 `{component.install-snippet}` 或 `{component.terminal-card}` 中，使用 `{typography.code-md}` / `{typography.code-sm}` 字体。代码是第一类组件。
- 保持 llama 毛绒形象为系统中唯一的插图。它是品牌标识。

### 不做
- 不引入渐变、阴影或氛围背景。画布始终为纯 `{colors.canvas}`。
- 不添加品牌色。系统为 `{colors.primary}`（黑色）背景，`{colors.canvas}`（白色）正文，`{colors.body}`（灰色）文字。仅此而已。
- 不软化胶囊按钮或锐化卡片——胶囊保持 `{rounded.full}`，卡片保持 `{rounded.lg}`。不要为按钮引入 `{rounded.md}`，为卡片引入 `{rounded.full}`。
- 不使用阴影提升卡片。仅使用 1px `{colors.hairline}` 边框或翻转为 `{colors.surface-dark}` —— 这是卡片的唯一两种处理方式。
- 不用品牌显示正文字体替代 `ui-sans-serif`。系统依赖 `system-ui` 字体渲染以获得原生感。
- 不在长篇页面中填充营销元素。FAQ 回答保持在 `{colors.body}` body-md 正文内，无任何装饰容器。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| desktop-large | 1280px+ | 默认桌面布局 — 720px 内容列，3 起的定价网格 |
| desktop | 1024px | 相同布局；导航保持横向 |
| 平板 | 850px | 价格从 3 起降至 2 起 + 1；导航搜索胶囊形元素压缩 |
| 平板窄屏 | 768px | 价格降至 1 起堆叠显示；主导航变为汉堡菜单 |
| 移动端 | 640px | 首屏标题从 `{typography.display-xl}` (36px) 降至 ~28px；安装片段包裹显示；各部分间距收紧 |

### 触摸目标
所有交互元素在 36–40px 高度范围内满足 WCAG AA 标准。`{component.button-primary}` 和 `{component.button-secondary}` 位于 36px 高度，水平间距为 20px，形成有效可点击区域 ~36×80px，通过内边距超出 44×44px 的 AAA 阈值。`{component.text-input}` 位于 40px。`{component.search-pill}` 位于 36px 高度，间距为 16px。页脚链接使用 `{typography.caption-sm}` (12px)，但获得 ~12px 行高 + ~8px 垂直间距，形成可点击行高 ~32–36px。

### 压缩策略
- **主导航：** 桌面端横向布局 → 平板窄屏转为汉堡菜单抽屉，位于 768px。黑色“下载”操作按钮在所有宽度下始终可见，从未进入菜单折叠。
- **搜索胶囊：** 桌面端固定宽度 ~360px → 平板压缩至 ~240px → 移动端折叠为仅图标，点击时显示全宽覆盖层。
- **定价网格：** 3以上 → 2+1 → 1以上在 850、768 及以下堆叠。深色“最大”卡片在每个断点处始终保持其反向处理。
- **自动化工作划分：** 桌面端 50/50 → 平板端垂直堆叠，文本位于终端模拟图上方。
- **首屏标题：** 桌面端 `{typography.display-xl}`（36px），在移动端缩放至 ~28px，行高保持在 ~1.15。
- **节段间距：** 桌面端 `{spacing.section}`（88px）→ 平板端 64px → 移动端 48px。
- **安装代码片段胶囊形按钮：** 在窄屏上将 `curl` 文本换行至第二行，而非截断；复制图标始终锚定在右侧边缘。

### 图片行为
唯一的图像资产是 llama 品牌吉祥物（多分辨率位图 PNG：16/32/48/64/180/192/512px）。它在首屏和定价卡片中以固定像素尺寸呈现，而非响应式缩放——品牌资产被视为标志，而非首屏图片。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。从前端元数据中提取其 YAML 配置，验证每个属性均能正确解析。
2. 直接引用组件名称和令牌（`{colors.primary}`、`{component.button-primary-active}`、`{rounded.full}`）—— 不要改写。
3. 编辑后运行 `npx @google/design.md lint DESIGN.md` — `broken-ref`、`contrast-ratio` 和 `orphaned-tokens` 警告自动标记问题。
4. 新变体作为独立组件条目添加 (`-active`, `-disabled`, `-focused`) — 不将其嵌入正文内容中。
5. 正文使用 `{typography.body-md}`；页脚/辅助文本使用 `{typography.body-sm}`；页面顶部标题严格保留 `{typography.display-xl}`。
6. 每个视口保持 `{colors.primary}` 的稀缺性 — 每个折叠区域最多仅有一个黑色胶囊按钮（将导航栏、首屏 CTA 和定价卡片 CTA 一并计算在内）。设计的克制即是设计本身。
7. 在引入新组件时，应先询问是否能用现有的胶囊按钮 + 平面卡片 + 终端模拟组件词汇来表达，再添加新 token。系统的强大之处在于几乎无需新增。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- **移动端截图未捕获** — 响应式行为基于桌面证据和提取的断点堆栈，综合推导出 Ollama 已知的移动端模式（汉堡菜单、1 上移定价堆叠、安装片段包裹）。
- **悬停状态未按系统政策记录**。
- **表单字段样式** 超出搜索框和安装片段范围，未出现在捕获的界面中 — 首页或定价页上没有可见的长表单。
- **认证态界面**（账户下拉菜单、账单设置、模型仪表盘）未出现在捕获页面中。
- **模型 / 文档页面** 未包含在捕获集合中 — 这些界面可能增加了侧边栏和文档类排版层级，而本文件未涉及。

## 设计词元原值

```yaml
---
version: alpha
name: Ollama-design-analysis
description: |
  An almost defiantly minimal documentation-first system that treats the home page like a Markdown README — paper-white canvas, 36px center-aligned heading, a single black pill CTA, an inline terminal install snippet, and a hand-drawn llama mascot as the only ornamental element. No gradient, no hero photography, no marketing pyrotechnics. The chrome is a tiny utility palette of pure black, pure white, and three neutral grays; every interactive element is fully rounded into a pill (`{rounded.full}`); typography is SF Pro Rounded for headings paired with system sans for body and ui-monospace for code. Pricing tiers, FAQs, and "your data stays yours" guarantees all sit on the same flat canvas inside thin-border cards — the system is the documentation, and the documentation is the system.

colors:
  primary: "#000000"
  on-primary: "#ffffff"
  ink: "#000000"
  ink-deep: "#090909"
  charcoal: "#525252"
  body: "#737373"
  mute: "#a3a3a3"
  canvas: "#ffffff"
  surface-soft: "#fafafa"
  surface-card: "#ffffff"
  hairline: "#e5e5e5"
  hairline-strong: "#d4d4d4"
  on-dark: "#ffffff"
  on-dark-mute: "rgba(255,255,255,0.7)"
  surface-dark: "#171717"
  focus-ring: "rgba(59,130,246,0.5)"
  link: "#000000"
  link-mute: "#737373"
  terminal-red: "#ff5f56"
  terminal-yellow: "#ffbd2e"
  terminal-green: "#27c93f"

typography:
  display-xl:
    fontFamily: SF Pro Rounded
    fontSize: 36px
    fontWeight: 500
    lineHeight: 1.11
    letterSpacing: 0
  display-lg:
    fontFamily: SF Pro Rounded
    fontSize: 30px
    fontWeight: 500
    lineHeight: 1.2
    letterSpacing: 0
  heading-lg:
    fontFamily: SF Pro Rounded
    fontSize: 24px
    fontWeight: 600
    lineHeight: 1.33
    letterSpacing: 0
  heading-md:
    fontFamily: ui-sans-serif
    fontSize: 20px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  heading-sm:
    fontFamily: ui-sans-serif
    fontSize: 18px
    fontWeight: 500
    lineHeight: 1.56
    letterSpacing: 0
  body-md:
    fontFamily: ui-sans-serif
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-strong:
    fontFamily: ui-sans-serif
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0
  body-sm:
    fontFamily: ui-sans-serif
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
    letterSpacing: 0
  body-sm-strong:
    fontFamily: ui-sans-serif
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.43
    letterSpacing: 0
  caption-sm:
    fontFamily: ui-sans-serif
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.33
    letterSpacing: 0
  code-md:
    fontFamily: ui-monospace
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  code-sm:
    fontFamily: ui-monospace
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
    letterSpacing: 0
  button-md:
    fontFamily: ui-sans-serif
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1
    letterSpacing: 0

rounded:
  none: 0px
  sm: 6px
  md: 8px
  lg: 12px
  full: 9999px

spacing:
  xxs: 2px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  xxl: 32px
  section: 88px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 8px 20px
    height: 36px
  button-primary-active:
    backgroundColor: "{colors.ink-deep}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
  button-secondary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 8px 20px
    height: 36px
  button-pill-on-dark:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 8px 20px
  button-disabled:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.mute}"
    rounded: "{rounded.full}"
  search-pill:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.full}"
    padding: 8px 16px
    height: 36px
  search-pill-focused:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.full}"
    padding: 8px 16px
    height: 40px
  text-input-focused:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
  install-snippet:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.code-md}"
    rounded: "{rounded.full}"
    padding: 12px 20px
    height: 48px
  command-tag:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.code-sm}"
    rounded: "{rounded.full}"
    padding: 6px 12px
  terminal-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.code-sm}"
    rounded: "{rounded.lg}"
    padding: 16px
  terminal-traffic-lights:
    rounded: "{rounded.full}"
    size: 12px
  pricing-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  pricing-card-dark:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  feature-bullet:
    textColor: "{colors.charcoal}"
    typography: "{typography.body-sm}"
  faq-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"
    padding: 16px 0px
  link-inline:
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
  link-mute:
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
  primary-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm-strong}"
    rounded: "{rounded.none}"
    height: 56px
  footer-section:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.caption-sm}"
    rounded: "{rounded.none}"
    padding: 32px 24px
  cta-strip-dark:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.heading-lg}"
    rounded: "{rounded.lg}"
    padding: 24px 32px
---
```
