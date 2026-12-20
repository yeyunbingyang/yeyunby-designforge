# OpenCode · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　暖纸底配合等宽字体和极细分隔线，让命令与代码差异保持连续的阅读节奏。

OpenCode 的营销网站完全使用 Berkeley Mono 字体呈现 —— 从 38px 首屏标题到 14px 底部细小说明文字，页面上的每一个字都采用相同的等宽字体。视觉风格源于这一单一的排版决策：页面呈现出类似 manpage 或静态站点 README 的效果，使用方括号内的 `[+]` / `[-]` / `[x]` ASCII 标记替代图标或项目符号，导航栏顶部以块状像素 ASCII 艺术形式呈现品牌标志。页面中没有任何无衬线字体，没有显示字体，没有斜体，没有装饰性元素 —— 整个系统仅使用一种字体和一种字重，几乎可以被视作一个 1990s `whatis` 页面在现代分辨率下的呈现。

色彩风格简洁：温暖的米色画布（`{colors.canvas}` — `#fdfcfc` 带轻微粉调），近黑色墨色（`{colors.ink}` — `#201d1d`），以及一个 4 级中性灰阶梯用于正文、元数据和禁用文本。卡片并不存在为抬升的表面——各部分只是细线边框的文本块（`{colors.hairline}` 1px），直接置于画布上，其间有 `{spacing.section}`（96px）的空气感。整个系统中唯一的“视觉”瞬间，是一个全屏填充的深色首屏卡片（`{colors.surface-dark}` — 真正的近黑色），模拟了 OpenCode TUI 本身：一个终端框架，带有 `tab` / `ctrl-p` 的快捷键提示，一条“构建”命令行，以及以像素块 ASCII 形式呈现的 OpenCode 标识。

语义色板对于一个品牌营销页面而言是不寻常的：它完整呈现了苹果人机交互指南中的强调色渐变——`{colors.accent}`（苹果蓝 `#007aff`）、`{colors.danger}`（`#ff3b30`）、`{colors.warning}`（`#ff9f0a`）、`{colors.success}`（`#30d158`），并包含其悬停/激活状态的加深版本——尽管营销界面本身仅在深色首屏 TUI 模拟中将这些颜色作为语法高亮占位符使用。更宽的色板属于产品内部的 TUI；营销页面整体保持单色。

**关键特性：**
- 全部文本角色采用 100% Berkeley Mono 字体——在任何 chrome 中均不使用无衬线字体 fallback
- 暖奶油 `{colors.canvas}` (#fdfcfc) 作为唯一正文背景——各部分之间不切换底色
- 单一深色底面 (`{colors.surface-dark}` — #201d1d) 专用于首屏 TUI 模板
- 所有交互元素采用 4px 圆角 (`{rounded.sm}`)；各板块本身为锐角矩形，边框使用 1px 裁剪线
- 使用 ASCII 方括号标记 (`[+]`, `[-]`, `[x]`) 作为功能列表和常见问题板块中的项目符号
- 在主导航栏和首屏 TUI 内部使用块像素 ASCII 品牌标志——品牌身份即其自身的 ASCII 艺术
- 每个板块之间保持 96px `{spacing.section}` 的节奏，无装饰性分隔线；仅用细的 1px `{colors.hairline}` 线分隔内容区块

## 配色

> **中文导读**　先看主色 `#201d1d`，再对照以下色值在背景、文字和操作中的分工。`primary`（#201d1d）、`on-primary`（#fdfcfc）、`ink`（#201d1d）、`ink-deep`（#0f0000）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#201d1d` | `主要操作` |
| `on-primary` | `#fdfcfc` | `对应背景上的前景色` |
| `ink` | `#201d1d` | `文字与图形` |
| `ink-deep` | `#0f0000` | `文字与图形` |
| `charcoal` | `#302c2c` | `专用色，参照下文` |
| `body` | `#424245` | `正文` |
| `mute` | `#646262` | `专用色，参照下文` |
| `stone` | `#6e6e73` | `专用色，参照下文` |
| `ash` | `#9a9898` | `专用色，参照下文` |
| `canvas` | `#fdfcfc` | `画布` |
| `surface-soft` | `#f8f7f7` | `界面表面` |
| `surface-card` | `#f1eeee` | `界面表面` |
| `surface-dark` | `#201d1d` | `界面表面` |
| `surface-dark-elevated` | `#302c2c` | `界面表面` |
| `hairline` | `rgba(15,0,0,0.12)` | `细边线` |
| `hairline-strong` | `#646262` | `细边线` |
| `on-dark` | `#fdfcfc` | `对应背景上的前景色` |
| `on-dark-mute` | `#9a9898` | `对应背景上的前景色` |
| `accent` | `#007aff` | `强调` |
| `accent-hover` | `#0056b3` | `强调` |
| `accent-active` | `#004085` | `强调` |
| `warning` | `#ff9f0a` | `警告` |
| `warning-hover` | `#cc7f08` | `警告` |
| `warning-active` | `#995f06` | `警告` |
| `danger` | `#ff3b30` | `专用色，参照下文` |
| `danger-hover` | `#d70015` | `专用色，参照下文` |
| `danger-active` | `#a50011` | `专用色，参照下文` |
| `success` | `#30d158` | `成功` |

> **源页面：** `/`（首页），`/zen`，`/enterprise`。Chrome 色彩方案在三个页面中完全一致

### 品牌与强调色
- **墨色** (`{colors.primary}` / `{colors.ink}` — `#201d1d`)：品牌的唯一“颜色”。标题、正文、主操作按钮填充、导航链接以及所有实心图标均使用此色。将近黑色视为品牌色，而非纯黑，以确保文字在暖奶油背景上可读
- **深墨色** (`{colors.ink-deep}` — `#0f0000`)：主操作按钮的按下态。带有与背景暖调相匹配的微弱红色底色
- **奶油色** (`{colors.canvas}` — `#fdfcfc`): 品牌的标志性暖白色。用于每页正文、每个卡片底色、主色文字，以及在深色背景上的 ASCII 标记填充。

### 界面底色
- **画布奶油色** (`{colors.canvas}` — `#fdfcfc`): 每页正文、每个卡片。
- **柔和底色** (`{colors.surface-soft}` — `#f8f7f7`): 文本输入框默认背景、证言行填充、交替行色调。
- **底色卡片** (`{colors.surface-card}` — `#f1eeee`): 安装代码片段的胶囊形按钮、禁用按钮填充、略微抬升的区域行。
- **深底色** (`{colors.surface-dark}` — `#201d1d`): 首屏 TUI 模拟背景和首页深色 CTA 胶囊按钮。与 `{colors.ink}` 相同——品牌同时使用一种近黑色作为文本和深色底面。
- **深底色抬升** (`{colors.surface-dark-elevated}` — `#302c2c`): 首屏 TUI 模拟背景中的提示行，比深底色本身略浅一个等级。
- **细线** (`{colors.hairline}` — `rgba(15,0,0,0.12)`): 1px 区域的分隔线。半透明的暖色调与奶油画布的底色基调一致。
- **强细线** (`{colors.hairline-strong}` — `#646262`): 选项卡条底部边框和更明显的内联分隔线。

### 文字
- **墨色** (`{colors.ink}` — `#201d1d`): 标题、正文、主导航链接、浅色背景上的按钮文字。
- **炭黑** (`{colors.charcoal}` — `#302c2c`): 在纯墨色过于沉重时，采用稍柔和的版本用于正文。
- **正文** (`{colors.body}` — `#424245`): 默认段落文字和常见问题解答内容。
- **静音** (`{colors.mute}` — `#646262`): 选项标签（默认状态）、元数据、页脚链接文字、列表中次级注释。
- **石色** (`{colors.stone}` — `#6e6e73`): 最低强调级别的辅助文字、面包屑分隔符。
- **灰烬** (`{colors.ash}` — `#9a9898`): 禁用状态文字和深色 TUI 模拟中的次级注释，也用于 TUI 模拟的次级颜色。

### 语义色
全套苹果人机交互指南语义色阶随系统一同提供。在营销页面中，这些颜色主要出现在首屏 TUI 模拟中作为语法高亮占位；在产品内 TUI 中则承载其传统含义。

- **强调色** (`{colors.accent}` — `#007aff`): 主要信息提示、产品内链接颜色、TUI 命令高亮。
- **强调色悬停** (`{colors.accent-hover}` — `#0056b3`): 被点击的信息链接状态。
- **强调色激活** (`{colors.accent-active}` — `#004085`): 深度按下信息状态。
- **危险** (`{colors.danger}` — `#ff3b30`): 破坏性确认、错误状态。
- **危险悬停** (`{colors.danger-hover}` — `#d70015`): 被点击的破坏性状态。
- **危险激活** (`{colors.danger-active}` — `#a50011`): 深度按下破坏性状态。
- **警告** (`{colors.warning}` — `#ff9f0a`): 警告提示。
- **警告悬停** (`{colors.warning-hover}` — `#cc7f08`): 被点击的警告状态。
- **警告激活** (`{colors.warning-active}` — `#995f06`): 深度按压的警示状态。
- **成功** (`{colors.success}` — `#30d158`): 正向确认，UI 内的成功指示。

## 字体排版

> **中文导读**　标题样张使用 `Berkeley Mono`，字号 `38px`，字重 `700`，行高 `1.5`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `Berkeley Mono` | `38px` | `700` | `1.5` | `0` |
| `heading-md` | `Berkeley Mono` | `16px` | `700` | `1.5` | `0` |
| `body-md` | `Berkeley Mono` | `16px` | `400` | `1.5` | `0` |
| `body-strong` | `Berkeley Mono` | `16px` | `500` | `1.5` | `0` |
| `body-tight` | `Berkeley Mono` | `16px` | `500` | `1` | `0` |
| `link-md` | `Berkeley Mono` | `16px` | `400` | `1.5` | `0` |
| `button-md` | `Berkeley Mono` | `16px` | `500` | `2` | `0` |
| `caption-md` | `Berkeley Mono` | `14px` | `400` | `2` | `0` |

### 字体族
**Berkeley Mono** 是系统中所有文本角色使用的专有等宽字体。它包含字重 400（常规）、500（中等）和 700（粗体），并依次回退至一个长链等宽字体栈 — IBM Plex Mono → ui-monospace → SFMono-Regular → Menlo → Monaco → Consolas → Liberation Mono → Courier New。

单字体决策是品牌核心。系统中不存在显示字体、正文无衬线字体、斜体替代，也无任何位置回退至比例字体 — 即使是法律版权行也使用 Berkeley Mono 字体 14px。这是营销工具类网站中最严格的排版克制：OpenCode 的身份是“营销页面即 man page”。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 38px | 700 | 1.5 | 0 | 首屏标题（“开源 AI 编码代理”） |
| `{typography.heading-md}` | 16px | 700 | 1.5 | 0 | 区段标签（“什么是 OpenCode？”、“常见问题”、“以隐私为先”） |
| `{typography.body-md}` | 16px | 400 | 1.5 | 0 | 正文内容、段落文本、列表行文本、安装代码片段 |
| `{typography.body-strong}` | 16px | 500 | 1.5 | 0 | 行内强调，主导航链接，标签页标签激活状态 |
| `{typography.body-tight}` | 16px | 500 | 1 | 0 | 紧凑标签，无留白渲染 |
| `{typography.link-md}` | 16px | 400 | 1.5 | 0 | 正文中行内锚点链接 |
| `{typography.button-md}` | 16px | 500 | 2 | 0 | 系统中所有按钮的标签文本 |
| `{typography.caption-md}` | 14px | 400 | 2 | 0 | 页脚链接文本，徽章标签，版权行，图表标题 |

### 排版原则
层级几乎完全由单个字型的大小和字重对比构建。显示标题（38px / 700）和标题-md 标签（16px / 700）共享字重，区别仅在于大小。正文和链接在大小、字重和行高上保持一致，仅靠上下文区分。按钮采用刻意加高的行高（2.0），使标签在 4px-圆角的矩形内显得从容分布。

### 关于字体替代方案
Berkeley Mono 是一款付费商业字体。开源替代字体在正文尺寸下其度量值与 Berkeley Mono 相近，误差控制在 ~3% 内：
- **JetBrains Mono** — 字形对比和 x 高度最接近；建议在字重 400 / 500 / 700 下配对使用。
- **IBM Plex Mono** — 在文档字体堆栈中作为官方备用字体；计数器稍显开阔，但行高行为匹配。
- **Geist Mono** — 现代替代字体，具有相似的几何结构。

替换时，行高行为通过保持 `lineHeight: 1.5` 用于正文和 `lineHeight: 2` 用于按钮来维持 —— 调整字重通常不需要。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（1px）、`xs`（4px）、`sm`（8px）、`md`（12px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `1px` |
| `xs` | `4px` |
| `sm` | `8px` |
| `md` | `12px` |
| `lg` | `16px` |
| `xl` | `24px` |
| `xxl` | `32px` |
| `section` | `96px` |

### 间距系统
- **基础单位：** 8px（支持更细的 1/2/4px 步长，用于紧凑的行内间距）。
- **令牌（前言部分）：** `{spacing.xxs}` (1px) · `{spacing.xs}` (4px) · `{spacing.sm}` (8px) · `{spacing.md}` (12px) · `{spacing.lg}` (16px) · `{spacing.xl}` (24px) · `{spacing.xxl}` (32px) · `{spacing.section}` (96px)。
- **通用节段节奏：** 集合中的每一页都使用 `{spacing.section}` (96px) 作为主要内容区块之间的垂直间距。这是系统中最大的间距令牌，也是首页、`/zen` 和 `/enterprise` 页面中的主导布局提示。
- **节段内部内边距：** 节段内的内容行在垂直方向上为 `{spacing.lg}` (16px)，无水平内边距 —— 文字从节段左侧边缘对齐开始。

### 网格与容器
- **最大宽度：** 正文节段约为 ~960px 的内容列；深色首屏 TUI 模板在外部 ~1100px 内容框架内实现全屏填充。
- **双列布局：** `/enterprise` 将左侧文本块（宽 ~360px）与右侧对齐的表单列（宽 ~480px）配对。首页为单列阅读。
- **页脚：** 在桌面端显示 5 行水平链接（GitHub / Docs / Changelog / Discord / X），在平板端收缩为 2 行，在移动端收缩为 1 行。

### 空白空间设计哲学
空白空间具有结构性且充足。各部分之间间距为 96px，无装饰性分隔线——唯一的分隔信号是 `{colors.hairline}` 1px 规则。在单个部分内部，内容左对齐至列边缘，无内部缩进；项目符号使用 ASCII 方括号前缀（`[+]` / `[-]`），而非基于缩进的布局。最终效果是页面看起来像打印的代码列表，而非风格化的营销布局。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 — 平面 | 无边框，无阴影 | 用于正文部分、列表行、首屏文本块、页脚的默认样式 |
| 1 — 细线规则 | 1px 实线 `{colors.hairline}`（半透明暖色调） | 用于主要内容块之间的分隔线 |
| 2 — 细线加粗 | 1px 实线 `{colors.hairline-strong}` | 选项卡条底部规则，列表中强调的分隔线 |
| 3 — 深色反转 | `{colors.surface-dark}` 填充 | 首屏 TUI 模拟图、深色 CTA 胶囊按钮——系统中唯一的“提升层级”表面使用颜色而非阴影 |

系统中没有阴影效果。没有任何元素升起或漂浮。唯一能让一个元素被视为“在另一个元素之上”的，是首屏视觉 Mockup 中使用的深色背景表面。

### 装饰性深度
深度来源于字型密度和单一的深色 TUI 视觉 Mockup，而非 CSS 效果：
- **ASCII 块像素字标** — OpenCode 品牌名称以 5 行的等宽字符单元格构成的块像素形式呈现，用于主导航栏以及首屏 TUI 视觉 Mockup 的核心位置。
- **首屏 TUI 视觉 Mockup** — 全屏覆盖的 `{colors.surface-dark}` 矩形区域，包含一个伪终端界面：ASCII 字标、一条 `tui-prompt-row` 显示的 Build 命令行，以及底部边缘的 `tab switch agent` / `ctrl-p commands` 键位提示，以 `{colors.ash}` 显示。
- **图表卡片** — 在首页“开源 AI 编码代理”统计数据块内，包含三个细线 ASCII 图表，抽象的点划稀疏线图以 `{colors.body}` 与奶油色画布形成对比。图例位于下方，以 `{typography.caption-md}`（`Fig 1. 150K GitHub Stars`，`Fig 2. 850 Contributors`，`Fig 3. 6.5M Monthly Devs`）显示。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`sm`（4px）、`full`（9999px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `sm` | `4px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 区域、首屏 TUI 视觉 Mockup、主导航栏、页脚、列表行 — 所有非按钮的容器 |
| `{rounded.sm}` | 4px | 所有交互元素 — 主操作按钮、次级操作按钮、文本输入框、安装代码片段、徽章、提示行 |
| `{rounded.full}` | 9999px | 评测中的头像圆圈 |

圆角的术语包含两个值：4px 用于交互元素，0px 用于其余部分。测试imonials 行中的头像圆圈是系统中唯一完全圆润的元素。

### 摄影几何
无摄影。视觉元素仅限于：
- **ASCII 方块像素字标** 出现在导航栏和首屏 TUI 模板中。
- **内联 ASCII 图表** 出现在统计数据区块内——抽象的稀疏线条和点划图，无具体数据点。
- **头像圆点**（~32px）出现在 testimonials 行的 `/zen` 中——`{rounded.full}` 中的扁平彩色圆圈。
- **产品内图标**（kbd, A+, ⊕, ↻, K, Z）以小尺寸等宽字符图元形式呈现，而非位图或 SVG。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“检查补丁并预览”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.sm} · 内边距 4px 20px · 高度 36px` |
| `button-primary-active` | `背景色 {colors.ink-deep} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.sm}` |
| `button-secondary` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.sm} · 内边距 4px 20px` |
| `button-tab` | `背景色 transparent · 文字色 {colors.mute} · 排版 {typography.button-md} · 圆角 {rounded.none} · 内边距 8px 16px` |
| `button-tab-active` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.none}` |
| `button-disabled` | `背景色 {colors.surface-card} · 文字色 {colors.ash} · 圆角 {rounded.sm}` |
| `badge-news` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.caption-md} · 圆角 {rounded.sm} · 内边距 2px 8px` |
| `text-input` | `背景色 {colors.surface-soft} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 8px 12px · 高度 40px` |
| `text-input-focused` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.sm}` |
| `textarea` | `背景色 {colors.surface-soft} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 12px` |
| `install-snippet` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 12px 16px` |
| `hero-tui-mockup` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.none} · 内边距 64px 32px` |
| `tui-prompt-row` | `背景色 {colors.surface-dark-elevated} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 8px 12px` |
| `list-row` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-md} · 圆角 {rounded.none} · 内边距 8px 0px` |
| `faq-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.none} · 内边距 12px 0px` |
| `testimonial-row` | `背景色 {colors.surface-soft} · 文字色 {colors.body} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 16px 20px` |
| `chart-tile` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.caption-md} · 圆角 {rounded.none} · 内边距 16px` |
| `primary-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-strong} · 圆角 {rounded.none} · 高度 56px` |
| `footer-section` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.caption-md} · 圆角 {rounded.none} · 内边距 32px 0px` |
| `link-inline` | `文字色 {colors.ink} · 排版 {typography.link-md}` |
| `badge-section-label` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.heading-md} · 圆角 {rounded.none}` |

> **根据系统政策，未记录悬停状态**。每个设计规范仅包含默认状态和激活/按下状态。

### 按钮

**`button-primary`** — 全局通用的 OpenCode 主操作按钮
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体 `{typography.button-md}`，内边距 `4px 20px`，高度 ~36px，圆角 `{rounded.sm}`（4px）。
- 用于“下载”（顶部导航）、“开始使用 Zen”、“发送”（企业联系表单）、“订阅”（新闻通讯页脚）、“阅读文档 →”。
- 按下状态存在于 `button-primary-active` — 背景变为 `{colors.ink-deep}`。

**`button-secondary`** — 轮廓式替代方案
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1px 实线 `{colors.hairline-strong}` 边框，字体 `{typography.button-md}`，内边距 `4px 20px`，圆角 `{rounded.sm}`。
- 低优先级操作按钮——在两个操作并列时，出现在主填充按钮旁边。

**`button-tab`** + **`button-tab-active`** — 安装标签页条
- 默认：透明背景，文字 `{colors.mute}`，字体 `{typography.button-md}`，内边距 `8px 16px`，圆角 `{rounded.none}`。
- 激活状态：相同底色，文字 `{colors.ink}`，带有 2px `{colors.ash}` 的底部下划线以指示选中状态。
- 用于首页安装方式标签页（`curl` / `npm` / `bun` / `brew` / `yay`）。

**`button-disabled`**
- 背景 `{colors.surface-card}`，文字 `{colors.ash}`，圆角 `{rounded.sm}`。

### 标签与芯片

**`badge-news`** — 新闻/公告条中的小型深色芯片
- 背景 `{colors.surface-dark}`，文字 `{colors.on-dark}`，字体 `{typography.caption-md}`，内边距 `2px 8px`，圆角 `{rounded.sm}`。
- 与正文并列，作为首页首屏标题上方的“新闻”/“Beta”/“现在直播”标签出现。

**`badge-section-label`** — 括号包围的标题区域
- 背景透明，文字 `{colors.ink}`，字体 `{typography.heading-md}`，圆角 `{rounded.none}`。
- 渲染为一条裸露的 `**Heading**` 文本，位于一条 1px `{colors.hairline}` 的底边规则之上，无芯片背景——但文本的读法（"[+]"、"[x]"、`What is OpenCode?`）使其功能上表现为一个标签组件。

### 输入与表单

**`text-input`** + **`text-input-focused`**
- 默认：背景 `{colors.surface-soft}`，文字 `{colors.ink}`，1px 实线 `{colors.hairline}`，字体 `{typography.body-md}`，内边距 `8px 12px`，高度约 40px，圆角 `{rounded.sm}`。
- 聚焦状态：背景变为 `{colors.canvas}`，边框变为 1px 实线 `{colors.ink}`（画布的平面聚焦信号 —— 无光晕，无发光）。
- 用于 `/enterprise` 网站上所有联系表单字段（全名、角色、公司、公司邮箱、电话号码）以及首页页脚的订阅邮箱字段。

**`textarea`**
- 背景 `{colors.surface-soft}`，文字 `{colors.ink}`，1px 实心 `{colors.hairline}`，字体 `{typography.body-md}`，内边距 `12px`，圆角 `{rounded.sm}`。
- “你试图解决什么问题？”多行文本框位于 `/enterprise`。

**`install-snippet`** — 首页的签名安装代码块
- 背景 `{colors.surface-card}`（`#f1eeee`），文字 `{colors.ink}` 使用 `{typography.body-md}`（已为等宽字体 — Berkeley Mono），内边距 `12px 16px`，圆角 `{rounded.sm}`。
- 包含字面意义上的 `curl -fsSL https://opencode.ai/install | bash` 命令，右侧有一个小复制图标。位于安装方式标签栏下方。

### 卡片与容器

**`hero-tui-mockup`** — 首页的签名 TUI 预览
- 容器：全屏覆盖 `{colors.surface-dark}`（~近黑色），内边距 `64px 32px`，圆角 `{rounded.none}`。
- 内容（从上到下）：ASCII 方块像素“OPENCODE”标志居中置于 `{colors.on-dark}`；一个 `{component.tui-prompt-row}` 显示“Build”命令行及模型选择器文本；底部一个 `tab switch agent  ctrl-p commands` 键位提示行，颜色为 `{colors.ash}`。

**`tui-prompt-row`** — TUI 模拟框内的嵌入式命令行
- 背景 `{colors.surface-dark-elevated}`（`#302c2c`），文本 `{colors.on-dark}` 使用颜色 `{typography.body-md}`，内边距 `8px 12px`，圆角 `{rounded.sm}`。
- 渲染一个内联命令（`Build  Claude Opus 4.5  OpenCode Zen`），前面带一个垂直管道，模型名称以括号包围的标记样式呈现。

**`list-row`** — 特性/利益行，带 ASCII 方括号 bullet
- 背景 `{colors.canvas}`，文字 `{colors.body}` 使用 `{typography.body-md}` 字体，内边距 `8px 0`。
- 每行以 `[+]` / `[-]` / `[x]` ASCII 标记开头，后接粗体标签和常规描述：例如 `[+] LSP enabled    Automatically loads the right LSPs for the IDE`。方括号标记是文本内容的一部分，不是独立图标。

**`faq-row`** — 常见问题条目，带方括号切换开关
- 背景 `{colors.canvas}`，文字 `{colors.ink}` 使用 `{typography.body-md}` 字体，内边距 `12px 0`，底部带有 1px `{colors.hairline}` 分隔线。
- 每行以 `+` / `−` ASCII 标记开头，表示展开/折叠状态。始终以纯文本行呈现——不使用箭头图标，不使用动画折叠组件。

**`testimonial-row`** — `/zen` 同行引用条目
- 背景 `{colors.surface-soft}`，文字 `{colors.body}` 使用 `{typography.body-md}` 字体，内边距 `16px 20px`，圆角 `{rounded.sm}`。
- 布局：左侧为 32px 头像圆圈（`{rounded.full}`），第一行显示姓名 + 职位 + 公司（使用 `{typography.body-strong}` 字体），第二行显示引言（使用 `{typography.body-md}` `{colors.body}` 字体）。

**`chart-tile`** — 统计区块稀疏线图
- 背景 `{colors.canvas}`，文字 `{colors.body}` 使用 `{typography.caption-md}` 字体，圆角 `{rounded.none}`，内边距 `16px`。
- 包含一个内联 SVG 或 CSS 绘制的 ASCII 风格稀疏线图（虚线、抽象——永不显示具体数据点），下方配有 `Fig N. <stat label>` 标题（使用 `{colors.mute}` 字体）。

### 导航

**`primary-nav`**
- 背景 `{colors.canvas}`，文字 `{colors.ink}` 使用 `{typography.body-strong}` 字体，高度约 ~56px，圆角 `{rounded.none}`，底部带有 1px `{colors.hairline}` 分隔线。
- 布局（桌面端）：左侧放置 ASCII 方块像素 OpenCode 标志（约 120×24px），导航链接集群位于中心右侧（“GitHub [150K] · Docs · Zen · Go · Enterprise”），右侧最远端一个 `{component.button-primary}` “Download” 主操作按钮，配以小型下载图标。

**顶部导航（移动端）**
- ASCII 字标始终位于左侧，导航链接折叠为右侧汉堡菜单。在所有断点上，“下载”CTA始终可见。

### 页脚

**`footer-section`**
- 背景 `{colors.canvas}`，文字 `{colors.body}`，使用 `{typography.caption-md}`，内边距 `32px 0`，并带有 1px `{colors.hairline}` 的顶部分隔线。
- 上行：5 列横向链接网格（GitHub [150K] · Docs · Changelog · Discord · X），每个链接以居中单元格呈现，单元格间以 1px `{colors.hairline}` 的垂直分隔线分隔。
- 下行：左侧为 `©2026 Anomaly` 版权信息，右侧为 `Brand · Privacy · Terms · English ▼` 工具集群，整体均使用 `{typography.caption-md}` `{colors.mute}`。

### 行内

**`link-inline`** — 正文段落中的锚点链接
- `{colors.ink}` 文字并带有下划线。品牌唯一的链接交互提示——即使正文段落中的链接也使用墨色而非 `{colors.accent}` 蓝色。Apple Blue 仅用于产品内的TUI界面。

## 设计建议与禁忌

> **中文导读**　应用到命令行工具时，保持“暖纸等宽代码版式”的视觉层次。用于时尚大片前，先复核信息密度与主操作的可见性。

### 做
- 所有文本角色均使用 Berkeley Mono 字体呈现。单字体决策构成了整个品牌视觉体系。
- 保持 `{colors.canvas}`（`#fdfcfc`）作为唯一正文背景。不引入灰色区域分隔条。
- 使用 ASCII 方括号标记（`[+]`、`[-]`、`[x]`、`+`、`−`）作为项目符号、切换按钮和章节图标。它们是品牌的唯一图标系统。
- 将深色 `{component.hero-tui-mockup}` 每页仅锚定一次，作为首屏核心视觉。绝不将深色底面用于正文内容。
- 保留 `{colors.accent}`（苹果蓝）以及其余语义色阶用于界面内状态；营销元素保持单色。
- 所有交互元素使用 `{rounded.sm}`（4px），所有容器使用 `{rounded.none}`（0px）。
- 内容区块以 `{spacing.section}`（96px）的节奏堆叠，区块之间仅遵循 1px `{colors.hairline}` 的规则。

### 不做
- 不引入无衬线正文字体、展示字重或斜体样式。Berkeley Mono 负责所有内容。
- 不添加阴影、渐变或氛围背景。系统为平面+奶油色底面。
- 不用 SVG 图标替代 ASCII 方括号标记。方括号就是图标。
- 不在营销 CTA 上使用语义强调色阶（`{colors.accent}`、`{colors.warning}`、`{colors.danger}`、`{colors.success}`）。它们属于产品内 TUI。
- 不在卡片中添加 24px+ 内部间距。列表行垂直对齐于 8px，FAQ 行对齐于 12px。
- 不将 OpenCode 字标渲染为矢量 logo。它始终为块像素 ASCII 格式。
- 首屏主视觉不要使用摄影或插画，它仅包含文字，始终显示一条模拟的终端命令行。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 大屏桌面 | 1280px+ | 默认 — 960px 内容列，5 及以上为页脚链接网格 |
| desktop | 1024px | 相同布局；导航保持横向 |
| 平板 | 850px | 页脚收缩为 2 及以上网格；`/enterprise` 两列表单堆叠 |
| 窄平板 | 768px | 主导航变为汉堡菜单抽屉；下载 CTA 始终可见 |
| 移动端 | 640px | 全部为单列布局；首屏展示从 38px 下移至 ~28px；各部分间距收紧 |

### 触摸目标
所有交互元素在 ~36–40px 高度范围内满足 WCAG AA 标准。`{component.button-primary}` 位于 ~36px，水平间距为 20px。`{component.text-input}` 和 `{component.textarea}` 位于 ~40px。安装方式条中的 `{component.button-tab}` 行根据标签长度位于 ~32–36px，但通过内联间距扩展为完整的 44px 可点击单元格。页脚链接使用 `{typography.caption-md}`（14px），行高为 ~28px（caption-md 为 2.0），并增加 8px 垂直间距，形成舒适度的 ~44px 可点击行高。

### 压缩策略
- **主导航：** 大屏水平集群 → 窄平板汉堡菜单抽屉，位于 768px。深色“下载”CTA 在所有宽度下始终可见。
- **首屏主视觉 Mockup：** 在所有断点下保持全屏深色底色；ASCII 字标按比例缩放，关键绑定提示行在窄屏上可能换行至两行。
- **安装代码片段 + 选项卡条：** 台式机固定宽度胶囊形 → 移动端全宽度胶囊形，若标签溢出则在选项卡条上启用水平滚动。
- **页脚：** 5列水平链接网格 → 2列在平板端 → 1列在移动端（每个链接变为全宽度行）。
- **`/enterprise` 两栏布局：** 台式机 50/50 → 平板端堆叠为单栏，表单位于文本块下方。
- **区块内边距：** `{spacing.section}`（96px）在台式机 → 64px 在平板 → 48px 在移动端。
- **首屏标题：** `{typography.display-xl}`（38px）在台式机，缩放至 ~28px 在移动端，行高保持为 1.5。

### 图片行为
系统中除 favicon 和 OG 分享图外，不存在位图图像。所有视觉元素——字标、图表、图标——均以文字或内联 SVG 形式渲染，且可无宽高比限制地缩放。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。提取其 YAML 配置并验证每个属性均能正确解析。
2. 直接引用组件名称和令牌 (`{colors.ink}`, `{component.hero-tui-mockup}`, `{rounded.sm}`) — 不得 paraphrase。
3. 编辑后运行 `npx @google/design.md lint DESIGN.md` — `broken-ref`、`contrast-ratio` 和 `orphaned-tokens` 警告自动标记问题。
4. 新增变体作为独立组件条目添加 (`-active`, `-disabled`) — 不要将其嵌套在正文内容中。
5. 正文默认使用 `{typography.body-md}`；强调时使用 `{typography.body-strong}`；`{typography.display-xl}` 严格保留用于页面顶部主视觉标题。
6. 保持 `{colors.surface-dark}` 稀有性 — 每页最多一个全屏深色预览。深色背景是一种叙事手段，而非 chrome 处理。
7. 引入新组件时，先判断是否能用现有的 ASCII 括号 + 4px 字径 + Berkeley-Mono 词汇表达，再添加新 token。系统的强大之处在于几乎无需新增 token。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- **移动端截图未捕获** — 响应式行为从桌面证据和断点堆栈中合成 OpenCode 的移动端模式（汉堡菜单、单列布局、底部折叠面板）。
- **悬停状态未按系统政策记录**。
- **产品内 TUI 截图** 超出营销主视觉预览部分未包含在捕获集中；实际 `opencode` 终端界面（完整快捷键、面板、状态栏）在此未被记录。
- **`/go` 页面** 未被提取 — Go SDK 的营销页面可能共享相同 chrome，但引入了未在上文记录的代码示例区块。
- **表单验证状态样式**（成功/错误的行内提示信息）未出现在捕获的界面中。

## 设计词元原值

```yaml
---
version: alpha
name: OpenCode-design-analysis
description: |
  A terminal-native marketing system rendered entirely in Berkeley Mono — every word on the page, from the hero headline down to the footer fine print, is monospaced. The page itself reads like a manpage or a static-site README: warm cream canvas (`#fdfcfc`), nearly-black ink (`#201d1d`), 4px-radius rectangles for the few interactive elements, and bracketed `[+]`/`[-]` ASCII markers used as bullets. The brand's only "visual moment" is a single dark hero card that mocks up the OpenCode TUI itself — black background, monospaced terminal output, ASCII pipe characters, and a wordmark rendered as block-pixel ASCII. Every section sits as a hairline-bordered text block on the cream canvas with no shadows, no gradients, no decorative imagery, and no non-monospaced character anywhere in the system.

colors:
  primary: "#201d1d"
  on-primary: "#fdfcfc"
  ink: "#201d1d"
  ink-deep: "#0f0000"
  charcoal: "#302c2c"
  body: "#424245"
  mute: "#646262"
  stone: "#6e6e73"
  ash: "#9a9898"
  canvas: "#fdfcfc"
  surface-soft: "#f8f7f7"
  surface-card: "#f1eeee"
  surface-dark: "#201d1d"
  surface-dark-elevated: "#302c2c"
  hairline: "rgba(15,0,0,0.12)"
  hairline-strong: "#646262"
  on-dark: "#fdfcfc"
  on-dark-mute: "#9a9898"
  accent: "#007aff"
  accent-hover: "#0056b3"
  accent-active: "#004085"
  warning: "#ff9f0a"
  warning-hover: "#cc7f08"
  warning-active: "#995f06"
  danger: "#ff3b30"
  danger-hover: "#d70015"
  danger-active: "#a50011"
  success: "#30d158"

typography:
  display-xl:
    fontFamily: Berkeley Mono
    fontSize: 38px
    fontWeight: 700
    lineHeight: 1.5
    letterSpacing: 0
  heading-md:
    fontFamily: Berkeley Mono
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.5
    letterSpacing: 0
  body-md:
    fontFamily: Berkeley Mono
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-strong:
    fontFamily: Berkeley Mono
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0
  body-tight:
    fontFamily: Berkeley Mono
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1
    letterSpacing: 0
  link-md:
    fontFamily: Berkeley Mono
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  button-md:
    fontFamily: Berkeley Mono
    fontSize: 16px
    fontWeight: 500
    lineHeight: 2
    letterSpacing: 0
  caption-md:
    fontFamily: Berkeley Mono
    fontSize: 14px
    fontWeight: 400
    lineHeight: 2
    letterSpacing: 0

rounded:
  none: 0px
  sm: 4px
  full: 9999px

spacing:
  xxs: 1px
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
    rounded: "{rounded.sm}"
    padding: 4px 20px
    height: 36px
  button-primary-active:
    backgroundColor: "{colors.ink-deep}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.sm}"
  button-secondary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.sm}"
    padding: 4px 20px
  button-tab:
    backgroundColor: "transparent"
    textColor: "{colors.mute}"
    typography: "{typography.button-md}"
    rounded: "{rounded.none}"
    padding: 8px 16px
  button-tab-active:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.none}"
  button-disabled:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ash}"
    rounded: "{rounded.sm}"
  badge-news:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.caption-md}"
    rounded: "{rounded.sm}"
    padding: 2px 8px
  text-input:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 8px 12px
    height: 40px
  text-input-focused:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sm}"
  textarea:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 12px
  install-snippet:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 12px 16px
  hero-tui-mockup:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"
    padding: 64px 32px
  tui-prompt-row:
    backgroundColor: "{colors.surface-dark-elevated}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 8px 12px
  list-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"
    padding: 8px 0px
  faq-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"
    padding: 12px 0px
  testimonial-row:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.body}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 16px 20px
  chart-tile:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.caption-md}"
    rounded: "{rounded.none}"
    padding: 16px
  primary-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-strong}"
    rounded: "{rounded.none}"
    height: 56px
  footer-section:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.caption-md}"
    rounded: "{rounded.none}"
    padding: 32px 0px
  link-inline:
    textColor: "{colors.ink}"
    typography: "{typography.link-md}"
  badge-section-label:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.heading-md}"
    rounded: "{rounded.none}"
---
```
