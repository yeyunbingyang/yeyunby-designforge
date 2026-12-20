# NVIDIA · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　黑色背景和荧绿色数据突出计算结果。性能指标用大数字和简洁刻度呈现。

NVIDIA 的营销系统如同一份学习了图形设计的工程文档——每一页都是结构化、密集且信息量大的事实内容，排列在纸白色网格上，顶部和底部由深黑色的首屏/页脚章节框住。整个系统中仅有一种强调色，且它承担了所有视觉重点：NVIDIA 绿色（`{colors.primary}` — `#76b900`），用于所有主操作按钮、所有激活标签、所有在深色背景上的链接交互提示，以及标记卡片容器的小装饰角块。除此之外，没有任何其他元素争夺注意力。

该系统的风格源于极端的排版克制和近乎苛刻的角化几何结构。每个容器、按钮和图像均使用 `{rounded.sm}` (2px) —— 一种几乎不可见但又绝不为零的细线，使系统呈现出精准、技术化的 CAD 输出感，而非温暖的消费级软件界面。卡片置于纯 `{colors.canvas}` 背景上，带有极细的 `{colors.hairline}` 边框（无阴影，无层级），各卡片之间以紧凑的 8px 基础间距节奏排列。长篇页面将这些卡片堆叠成 6–10 列的多列技术网格，从未引入任何装饰性断开。

黑色画布的首屏和页脚章节是系统的“标题时刻”——一个全屏的摄影图像或 3D 渲染图像，搭配 `{typography.display-xl}` 标题文案，以白色呈现，仅包含一个绿色主操作按钮，以及一个小型绿色角落方块作为唯一装饰。其余内容均处于从属地位。

**关键特性：**
- 单色系系统：`{colors.primary}` 负责所有 CTA、激活状态及装饰元素。其余部分为纯黑/白/灰。
- 双模式界面架构：`{colors.surface-dark}` 用于首屏/页脚章节；`{colors.canvas}` 用于正文——页面下行按可预测的节奏交替呈现
- 超锐角几何结构：`{rounded.sm}`（2px）应用于所有交互元素。不存在胶囊形按钮、圆角卡片或软 chrome 效果。
- NVIDIA-EMEA 专有无衬线字体，字重为 400 和 700，在 12 级别层级中从 `{typography.utility-xs}`（10px）延伸至 `{typography.display-xl}`（48px）
- 卡片库采用细线 `{colors.hairline}` 边框和 `{colors.surface-soft}` 背景而非阴影进行分隔
- 特色装饰元素：一个微小的 `{component.corner-square}`（~12px 绿色方块），固定在资源与功能卡片的一个角落
- 密集的多列页脚，包含 4 至 6 个链接列，位于 `{colors.surface-dark}` — 每个页面均以相同的全局导航收尾

## 配色

> **中文导读**　先看主色 `#76b900`，再对照以下色值在背景、文字和操作中的分工。`primary`（#76b900）、`on-primary`（#000000）、`primary-dark`（#5a8d00）、`ink`（#000000）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#76b900` | `主要操作` |
| `on-primary` | `#000000` | `对应背景上的前景色` |
| `primary-dark` | `#5a8d00` | `主要操作` |
| `ink` | `#000000` | `文字与图形` |
| `canvas` | `#ffffff` | `画布` |
| `surface-dark` | `#000000` | `界面表面` |
| `surface-soft` | `#f7f7f7` | `界面表面` |
| `surface-elevated` | `#1a1a1a` | `界面表面` |
| `hairline` | `#cccccc` | `细边线` |
| `hairline-strong` | `#5e5e5e` | `细边线` |
| `body` | `#1a1a1a` | `正文` |
| `mute` | `#757575` | `专用色，参照下文` |
| `stone` | `#898989` | `专用色，参照下文` |
| `ash` | `#a7a7a7` | `专用色，参照下文` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-dark-mute` | `rgba(255,255,255,0.7)` | `对应背景上的前景色` |
| `link-blue` | `#0046a4` | `链接` |
| `blue-700` | `#0046a4` | `专用色，参照下文` |
| `error` | `#e52020` | `错误` |
| `error-deep` | `#650b0b` | `错误` |
| `warning` | `#df6500` | `警告` |
| `warning-bright` | `#ef9100` | `警告` |
| `success-deep` | `#3f8500` | `成功` |
| `accent-yellow-pale` | `#feeeb2` | `强调` |
| `accent-purple` | `#952fc6` | `强调` |
| `accent-purple-deep` | `#4d1368` | `强调` |
| `accent-purple-pale` | `#f9d4ff` | `强调` |
| `accent-green-pale` | `#bff230` | `强调` |

> **源页面：** `/tr-tr/`（主首页），`/en-eu/industries/healthcare-life-sciences/`，`/en-eu/solutions/ai/`，`/en-eu/ai/foundry/`。Chrome 色彩方案在所有四个页面中完全一致——仅摄影风格和文案内容有所不同。

### 品牌与强调色
- **NVIDIA 绿色**（`{colors.primary}` — `#76b900`）：品牌色。所有主操作按钮、所有激活状态、所有在深色背景上的链接交互、每个角落方块，以及品牌标识本身。
- **NVIDIA 绿色深色**（`{colors.primary-dark}` — `#5a8d00`）：主按钮的按下状态——比品牌绿色深一个细微层次。
- **强调绿色浅调**（`{colors.accent-green-pale}` — `#bff230`）：用于编辑性强调区域和装饰性微区块的稀有高光色调；绝不用于 chrome 元素。

### 界面底色
- **页面画布**（`{colors.canvas}` — `#ffffff`）：每页正文内容。卡片直接放置其上，使用细线规则。
- **柔和底色**（`{colors.surface-soft}` — `#f7f7f7`）：面包屑导航条、次级导航、并列对比面板、交替行背景。
- **黑色画布**（`{colors.surface-dark}` — `#000000`）：首屏章节、深色 CTA 区域、页脚、主导航。系统的“框架”颜色。
- **底色抬升**（`{colors.surface-elevated}` — `#1a1a1a`）：页脚内部嵌套的深色面板（列分隔线、细小印刷条）。
- **细线**（`{colors.hairline}` — `#cccccc`）：1px 卡片边框、表格规则线、页脚链接区之间的分隔线。
- **Hairline Strong** (`{colors.hairline-strong}` — `#5e5e5e`): 1px 分割线用于深色背景（页脚列规则、深色模式卡片边缘）。

### 文字
- **Ink** (`{colors.ink}` — `#000000`): 标题和正文文字在 `{colors.canvas}` 上。
- **Body** (`{colors.body}` — `#1a1a1a`): 长段落文本，纯黑色过于沉重时使用。
- **Mute** (`{colors.mute}` — `#757575`): 元数据、面包屑分隔符、页脚版权信息。
- **Stone** (`{colors.stone}` — `#898989`): 最低强调级别的文本和禁用状态。
- **Ash** (`{colors.ash}` — `#a7a7a7`): 禁用图标颜色和微弱的辅助文本。
- **On Dark** (`{colors.on-dark}` — `#ffffff`): 在 `{colors.surface-dark}` 上的主文本。
- **On Dark Mute** (`{colors.on-dark-mute}` — `rgba(255,255,255,0.7)`): 次级页脚链接文本和深色画布正文内容。

### 语义色
- **Error** (`{colors.error}` — `#e52020`): 验证消息、破坏性确认。
- **Error Deep** (`{colors.error-deep}` — `#650b0b`): 错误按钮的按下状态；悬停-按下验证图标。
- **Warning** (`{colors.warning}` — `#df6500`): 警告提示、已弃用的文档公告。
- **Warning Bright** (`{colors.warning-bright}` — `#ef9100`): 深色画布上的反向警告。
- **Success Deep** (`{colors.success-deep}` — `#3f8500`): 正向确认，避免 NVIDIA Green 饱和度冲突。
- **Link Blue** (`{colors.link-blue}` — `#0046a4`): 在浅色画布上的内联锚链接颜色——系统中唯一的蓝色，专用于嵌入文本中的超链接。

### 编辑性强调色（仅在长篇内容中少量使用）
- **强调紫色** (`{colors.accent-purple}` — `#952fc6`): 编辑内容中的研究/科学计算主题强调色。
- **深紫强调色** (`{colors.accent-purple-deep}` — `#4d1368`): 用于紫色配色方案的深色搭配。
- **浅紫强调色** (`{colors.accent-purple-pale}` — `#f9d4ff`): 用于编辑性提示的背景淡化。
- **浅黄强调色** (`{colors.accent-yellow-pale}` — `#feeeb2`): 文档提示/柔和提示的填充色。

## 字体排版

> **中文导读**　标题样张使用 `NVIDIA-EMEA`，字号 `48px`，字重 `700`，行高 `1.25`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `NVIDIA-EMEA` | `48px` | `700` | `1.25` | `0` |
| `display-lg` | `NVIDIA-EMEA` | `36px` | `700` | `1.25` | `0` |
| `heading-xl` | `NVIDIA-EMEA` | `24px` | `700` | `1.25` | `0` |
| `heading-lg` | `NVIDIA-EMEA` | `22px` | `400` | `1.75` | `0` |
| `heading-md` | `NVIDIA-EMEA` | `20px` | `700` | `1.25` | `0` |
| `heading-sm` | `NVIDIA-EMEA` | `18px` | `700` | `1.4` | `0` |
| `card-title` | `NVIDIA-EMEA` | `17px` | `700` | `1.47` | `0` |
| `body-md` | `NVIDIA-EMEA` | `16px` | `400` | `1.5` | `0` |
| `body-strong` | `NVIDIA-EMEA` | `16px` | `700` | `1.5` | `0` |
| `body-sm` | `NVIDIA-EMEA` | `15px` | `400` | `1.67` | `0` |
| `button-lg` | `NVIDIA-EMEA` | `18px` | `700` | `1.25` | `0` |
| `button-md` | `NVIDIA-EMEA` | `16px` | `700` | `1.25` | `0` |
| `button-sm` | `NVIDIA-EMEA` | `14.4px` | `700` | `1` | `0.144px` |
| `link-md` | `NVIDIA-EMEA` | `15px` | `400` | `1.5` | `0` |
| `caption-md` | `NVIDIA-EMEA` | `14px` | `700` | `1.43` | `0` |
| `caption-sm` | `NVIDIA-EMEA` | `12px` | `400` | `1.25` | `0` |
| `caption-xs` | `NVIDIA-EMEA` | `11px` | `700` | `1` | `0` |
| `utility-xs` | `NVIDIA-EMEA` | `10px` | `700` | `1.5` | `0` |

### 字体族
- **NVIDIA-EMEA** 是网站上所有文本角色使用的专有无衬线字体。该字体提供 400（常规）和 700（粗体）字重，并在无法使用时降级为 Arial → Helvetica。
- **Font Awesome 6 Pro** 和 **Font Awesome 6 Sharp** 专用于图标（箭头、社交图标、面包屑分隔符、搜索/菜单图标）在 14 至 22px 大小下的显示。

NVIDIA 的字体系统较为扁平：大多数界面元素和正文行高均保持一致（1.25–1.5），唯一有意义的差异来自字重（400 与 700）和尺寸。系统依赖字重对比而非尺寸跳跃或色彩调色来建立层级，使营销文案和技术文档呈现出类似编辑类报纸的风格。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 48px | 700 | 1.25 | 0 | 首屏标题在 `{component.hero-card-dark}` |
| `{typography.display-lg}` | 36px | 700 | 1.25 | 0 | 首屏主视觉 ("探索我们的AI解决方案"), 大型数据展示 |
| `{typography.heading-xl}` | 24px | 700 | 1.25 | 0 | 子模块标题，深色CTA条标题 |
| `{typography.heading-lg}` | 22px | 400 | 1.75 | 0 | 长段引言，兼具标题功能 |
| `{typography.heading-md}` | 20px | 700 | 1.25 | 0 | 卡片组标题，子导航锚点标题 |
| `{typography.heading-sm}` | 18px | 700 | 1.4 | 0 | 侧边栏筛选组，小型区域标签 |
| `{typography.card-title}` | 17px | 700 | 1.47 | 0 | 资源卡片标题，产品卡片标题 |
| `{typography.body-md}` | 16px | 400 | 1.5 | 0 | 正文内容，默认段落 |
| `{typography.body-strong}` | 16px | 700 | 1.5 | 0 | 行内强调，主导航链接，标签 |
| `{typography.body-sm}` | 15px | 400 | 1.67 | 0 | 卡片描述，次要内容 |
| `{typography.button-lg}` | 18px | 700 | 1.25 | 0 | 首屏主操作按钮 |
| `{typography.button-md}` | 16px | 700 | 1.25 | 0 | 标准主按钮/次按钮 |
| `{typography.button-sm}` | 14.4px | 700 | 1 | 0.144px | 紧凑胶囊式标签，卡片内次要操作按钮 |
| `{typography.link-md}` | 15px | 400 | 1.5 | 0 | 正文中的行内锚点链接 |
| `{typography.caption-md}` | 14px | 700 | 1.43 | 0 | 段落标题上方的副标题，面包屑（大写） |
| `{typography.caption-sm}` | 12px | 400 | 1.25 | 0 | 小注文本，元数据，表格标题 |
| `{typography.caption-xs}` | 11px | 700 | 1 | 0 | 胶囊形标签，工具栏文本 |
| `{typography.utility-xs}` | 10px | 700 | 1.5 | 0 | 最底部的法律声明栏（大写） |

### 排版原则
字体为品牌锁定：所有层级均使用 NVIDIA-EMEA，不使用衬线体，不使用显示变体，不使用等宽字体，不使用斜体。层级结构几乎完全由字号和字重构建——颜色仅用于强调（链接在深色背景上使用 `{colors.primary}`，在浅色背景上使用 `{colors.link-blue}`），从未用于区分字体层级。

### 关于字体替代方案
NVIDIA-EMEA 为专有字体。最接近的开源搭配是 **Inter**（字重 400/700）——其 x 高度和笔画对比度在正文尺寸下与 NVIDIA-EMEA 的光学指标相差约 2%。**Arial** 是官方文档记录的降级方案，适用于 Inter 无法使用的所有系统。避免使用 Helvetica Now 或 Helvetica Neue 替代字体；它们略微更紧凑的大写字母高度会偏离品牌的几何结构。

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
| `section` | `64px` |

### 间距系统
- **基础单位：** 8px
- **Tokens（前置内容）：** `{spacing.xxs}` (2px) · `{spacing.xs}` (4px) · `{spacing.sm}` (8px) · `{spacing.md}` (12px) · `{spacing.lg}` (16px) · `{spacing.xl}` (24px) · `{spacing.xxl}` (32px) · `{spacing.section}` (64px)
- **通用章节节奏：** 设计集中的每一页均使用 `{spacing.section}` (64px) 作为主要内容区块之间的垂直间距。卡片网格使用 `{spacing.xl}` (24px) 的栏间距；卡片内部填充为 `{spacing.xl}` 至 `{spacing.xxl}`，根据密度变化。
- **首屏章节间距：** 80px 垂直 / 48px 水平 —— 系统中最大的间距，专用于 `{component.hero-card-dark}`。

### 网格与容器
- **最大宽度：** 桌面端内容区域约为 ~1280px，搭配 24px 的栏间距，在超宽屏下扩展至 ~48px。
- **列模式：**
  - 卡片网格：桌面端 4 列，1024px 时 3 列，768px 时 2 列，480px 时 1 列。
  - 长文：桌面端采用 2 栏，正文和侧栏按 60/40 分配宽度，低于 960px 时改为单栏。
  - 页脚：桌面端链接分 6 列，平板端收为 2 列，移动端全部改用折叠面板。
- **卡片比例：** 产品卡片倾向 1:1 或 4:3，顶部采用 16:9 图片，下方配 1–2 行元数据。资源卡片采用 3:2 图片比例，并配有更长的描述区块。

### 空白空间设计哲学
空白是结构性的，而非氛围性的。各部分以 `{spacing.section}` 的节奏相互衔接——没有装饰性分隔线，没有空旷的“呼吸空间”带，也没有各部分之间的渐变过渡。空气感来自 `{colors.canvas}` 正文区块被夹在 `{colors.surface-dark}` 章节块之间，而非来自任何单一组件内部的 generous padding。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 — 实线 | 无边框，无阴影 | 层叠的画布块、首屏章节内容、页脚列正文 |
| 1 — 轻边框 | 1px 实线 `{colors.hairline}` | 所有卡片在 `{colors.canvas}` 上，表格单元格，对比面板 |
| 2 — 强边框 | 1px 实线 `{colors.hairline-strong}` | `{colors.surface-dark}` 上的分隔线（页脚列规则、深色卡片边缘） |
| 3 — 软阴影 | `0 0 5px 0 rgba(0,0,0,0.3)` | 滚动时固定导航栏底部边缘，固定 CTA 条——使用非常稀少 |

NVIDIA 的系统在卡片或内容表面中实际上没有使用 drop-shadow 的层级效果。提取的 token 中唯一的“阴影”是固定铬色栏上的细微 5px 环境阴影。卡片不会抬升；卡片是带有轻边框的平直矩形。

### 装饰性深度
NVIDIA 系统中的深度感来自摄影和 3D 渲染的首屏图像，而非 CSS 效果：
- **首屏视觉：** 全屏覆盖的摄影作品或渲染场景（数据中心硬件、神经网络可视化、生命科学显微镜图像）位于主文案背后，叠加深色渐变以确保可读性。
- **装饰性角落方块：** 小型 `{component.corner-square}`（约 12px 的实心 `{colors.primary}` 方块）固定在资源和功能卡片的左上角或右下角——系统中唯一的持续性装饰元素。
- **编辑性 3D 强调：** 以等轴或线框 3D 渲染作为插图式填充出现在长篇文章中，绝不以 chrome 形式呈现。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（1px）、`sm`（2px）、`full`（9999px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `1px` |
| `sm` | `2px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 首章、页脚、深色 CTA 条、主导航栏 |
| `{rounded.xs}` | 1px | 装饰性细线和内嵌强调条 |
| `{rounded.sm}` | 2px | 每个交互元素——按钮、卡片、输入框、胶囊标签、徽章 |
| `{rounded.full}` | 9999px / 50% | 头像圆圈、社交图标点、品牌文字标志图标 |

系统整体呈现尖锐的角状设计。除头像/图标圆圈外，所有元素的圆角均不超过 2px。2px 的圆角足以缓解锐角的视觉锯齿，又足够小，使系统呈现出工程级质感而非消费级友好感。

### 摄影几何
- **首屏视觉图片：** 全屏覆盖 16:9（桌面端），在移动端裁剪为 4:5 的竖版。
- **卡片视觉图片：** 资源卡片顶部使用 16:9 的缩略图；产品/SKU 卡片使用 1:1 的正方形；编辑类文章卡片使用 3:2。
- **装饰角方块：** 标准卡片为 12×12px，在首屏号召语中缩放为 16×16。
- **头像/社交图标：** 32–40px 的圆形，带有 1px 的发线。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“比较渲染帧率”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.sm} · 内边距 11px 24px · 高度 44px` |
| `button-primary-active` | `背景色 {colors.primary-dark} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.sm}` |
| `button-outline` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.sm} · 内边距 11px 13px` |
| `button-outline-on-dark` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.button-md} · 圆角 {rounded.sm}` |
| `button-ghost-link` | `文字色 {colors.primary} · 排版 {typography.button-md} · 圆角 {rounded.none}` |
| `button-disabled` | `背景色 {colors.surface-soft} · 文字色 {colors.ash} · 圆角 {rounded.sm}` |
| `pill-tab` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button-sm} · 圆角 {rounded.sm} · 内边距 10px 18px` |
| `pill-tab-active` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 排版 {typography.button-sm} · 圆角 {rounded.sm}` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 12px 16px · 高度 44px` |
| `text-input-focused` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.sm}` |
| `search-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 10px 16px · 高度 40px` |
| `product-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.card-title} · 圆角 {rounded.sm} · 内边距 24px` |
| `feature-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 32px` |
| `resource-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.card-title} · 圆角 {rounded.sm} · 内边距 24px` |
| `hero-card-dark` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.display-xl} · 圆角 {rounded.none} · 内边距 80px 48px` |
| `cta-strip-dark` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.heading-xl} · 圆角 {rounded.none} · 内边距 64px 48px` |
| `callout-stat` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-lg} · 圆角 {rounded.sm} · 内边距 32px` |
| `corner-square` | `背景色 {colors.primary} · 圆角 {rounded.none} · size 12px` |
| `utility-bar` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.caption-sm} · 圆角 {rounded.none} · 高度 32px` |
| `primary-nav` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.body-strong} · 圆角 {rounded.none} · 高度 64px` |
| `breadcrumb-bar` | `背景色 {colors.surface-soft} · 文字色 {colors.body} · 排版 {typography.caption-md} · 圆角 {rounded.none} · 高度 48px` |
| `sub-nav-strip` | `背景色 {colors.surface-soft} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.none} · 高度 56px` |
| `footer-section` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark-mute} · 排版 {typography.body-sm} · 圆角 {rounded.none} · 内边距 64px 48px` |
| `link-inline` | `文字色 {colors.link-blue} · 排版 {typography.link-md}` |
| `badge-tag` | `背景色 {colors.surface-soft} · 文字色 {colors.body} · 排版 {typography.caption-md} · 圆角 {rounded.sm} · 内边距 4px 10px` |

> **根据系统政策，未记录悬停状态。** 每个规范仅包含默认态和激活/按下态；变体以独立的 `components:` 条目存在于前言部分。

### 按钮

**`button-primary`** — NVIDIA 的通用主行动按钮
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体 `{typography.button-md}`，内边距 `11px 24px`，高度 `44px`，圆角 `{rounded.sm}`。
- 系统中出现频率最高的组件：首屏行动按钮、深色行动条、每组卡片上的“了解更多”，以及每个长篇页面底部的“注册”/“开始使用”。
- 按下状态存在于 `button-primary-active` — 背景变为 `{colors.primary-dark}`（`#5a8d00`），文字颜色保持不变。

**`button-outline`** — 浅色背景上的次要按钮
- 背景透明，文字 `{colors.ink}`，2px 的实线 `{colors.primary}` 边框，字体 `{typography.button-md}`，内边距 `11px 13px`，圆角 `{rounded.sm}`。
- 系统最具辨识度的次要行动按钮：一个透明面板，边框为 NVIDIA 绿色。用于“阅读文档”、“观看视频”、“对比产品”等二层级操作，仍保留品牌色。

**`button-outline-on-dark`** — 在 `{colors.surface-dark}` 上的轮廓样式
- 背景透明，文字 `{colors.on-dark}`，1px 实心 `{colors.on-dark}`，字体 `{typography.button-md}`，圆角 `{rounded.sm}`
- 白色文字搭配黑色背景，用于深色首屏/页脚CTA条，搭配一个主绿色按钮。

**`button-ghost-link`** — 行内箭头链接
- 文字 `{colors.primary}`，带一个小右箭头图标，字体 `{typography.button-md}`，无背景，无边框，圆角 `{rounded.none}`。
- “了解更多 →” 的交互提示位于资源卡片和长内容区块的底部。箭头为大写且粗体，遵循 `{typography.caption-md}` 的同等处理规范。

**`button-disabled`**
- 背景 `{colors.surface-soft}`，文字 `{colors.ash}`，圆角 `{rounded.sm}` — 平面灰色。

### 选项卡与标签

**`pill-tab`** + **`pill-tab-active`**
- 默认：透明背景，文字 `{colors.ink}`，字体 `{typography.button-sm}`，内边距 `10px 18px`，圆角 `{rounded.sm}`。
- 选中状态：背景 `{colors.ink}`，文字 `{colors.on-dark}` —— 选项卡在选择时翻转为反向。用于“AI 资源最新动态”过滤条及类似分段控件。

**`badge-tag`**
- 背景 `{colors.surface-soft}`，文字 `{colors.body}`，类型 `{typography.caption-md}`，内边距 `4px 10px`，圆角 `{rounded.sm}`（大写）。
- 资源卡片顶部的文档类型/分类标签（“白皮书”、“网络研讨会”、“博客”）。

### 输入与表单

**`text-input`** + **`text-input-focused`**
- 默认：背景 `{colors.canvas}`，文字 `{colors.ink}`，1px 实线 `{colors.hairline}`，类型 `{typography.body-md}`，内边距 `12px 16px`，高度 `44px`，圆角 `{rounded.sm}`。
- 聚焦状态：背景保持不变，边框变为 2px 实线 `{colors.primary}` —— 系统中仅使用绿色边框作为聚焦提示。

**`search-input`**
- 用于全局搜索弹窗 — 与 `text-input` 相同处理，但高度为 40px，左侧带有放大镜图标。

### 卡片

**`product-card`**
- 容器：背景 `{colors.canvas}`，1px 实心 `{colors.hairline}`，内边距 `{spacing.xl}`（24px），圆角 `{rounded.sm}`。
- 布局：顶部 16:9 产品图片，`{typography.card-title}` 标题，`{typography.body-sm}` 描述，底部 `{component.button-ghost-link}` “了解更多 →” 操作提示。
- `{component.corner-square}` 位于左上角。

**`feature-card`**
- 容器：背景 `{colors.canvas}`，1px 实心 `{colors.hairline}`，内边距 `{spacing.xxl}`（32px），圆角 `{rounded.sm}`。
- 布局：顶部使用 22–24px 的 Font Awesome 图标，颜色为 `{colors.primary}`，随后为 `{typography.heading-md}` 标题和 `{typography.body-md}` 正文。
- 用于 3 及以上或 4 及以上网格，用于说明产品能力（“代理 AI”、“数据科学”、“推理”、“对话式 AI”）。

**`resource-card`**
- 容器：背景 `{colors.canvas}`，1px 实心 `{colors.hairline}`，内边距 `{spacing.xl}`，圆角 `{rounded.sm}`。
- 顶部标签：`{component.badge-tag}` 文档类型标签。
- 正文：3:2 缩略图，`{typography.card-title}` 标题，`{typography.body-sm}` 描述。
- 底部：带有右向箭头的“阅读更多 →”虚链接，颜色为 `{colors.primary}`。

**`callout-stat`**
- 背景 `{colors.canvas}`，带有 1px 的细线 `{colors.hairline}`，内边距 `{spacing.xxl}`，圆角 `{rounded.sm}`。
- 大型 `{typography.display-lg}`（36px）数字，颜色为 `{colors.primary}`，下方配以 `{typography.body-md}` 标注（“4 倍更快训练”，“60% 更低成本”等）。用于长篇行业页面内部。

### 首屏与 CTA 条

**`hero-card-dark`**
- 背景 `{colors.surface-dark}`，全屏覆盖 16:9 的摄影/3D 图片，叠加深色渐变；左侧留出文案区域。
- `{typography.display-xl}` 标题 `{colors.on-dark}`，`{typography.heading-lg}` 副标题，单个 `{component.button-primary}` 主操作按钮（有时与 `{component.button-outline-on-dark}` 配对）。
- 固定在每个主落地页顶部。

**`cta-strip-dark`**
- 与首屏主视觉相同底色，但压缩为 1 行带，包含 `{typography.heading-xl}` 标题 + 单个主操作按钮。
- 位于内容板块之间，作为“准备开始了吗？”的连接桥。

### 装饰性

**`corner-square`**
- 12×12px 固定 `{colors.primary}` 方形，锚定在卡片角落。品牌标志性装饰图案。
- 用于资源卡片、功能卡片和编辑类提示。位置可变（左上、右下），但尺寸和颜色保持一致。

### 导航

**`utility-bar`**
- 背景 `{colors.surface-dark}`，文字 `{colors.on-dark}`，高度 32px，字体 `{typography.caption-sm}`，圆角 `{rounded.none}`。
- 右对齐组合：区域选择器 / “登录” / “账户”。始终位于页面最顶部。

**`primary-nav`**
- 背景 `{colors.surface-dark}`，文字 `{colors.on-dark}`，高度 64px，字体 `{typography.body-strong}`，圆角 `{rounded.none}`。
- 布局：左侧为 NVIDIA 标识，居中导航行（“产品 / 解决方案 / 行业 / 资源 / 支持 / 公司”），右侧组合（搜索图标 + “登录”按钮 + 绿色主操作按钮“立即开始”）。

**`breadcrumb-bar`**
- 背景 `{colors.surface-soft}`，文字 `{colors.body}`，高度 48px，字体 `{typography.caption-md}`（大写）。
- 位于每个内部页面主导航下方；使用 `{colors.mute}` 的箭头分隔符。

**`sub-nav-strip`**
- 背景 `{colors.surface-soft}`，文字 `{colors.ink}`，高度 56px，类型 `{typography.button-md}`，圆角 `{rounded.none}`。
- 针对页面的导航锚定在内容上方（例如：“医疗健康 → 药物发现 / 医疗影像 / 基因组学 / 患者护理”）。

**顶部导航（移动端）**
- 三横线菜单图标（左），NVIDIA 标识（中），搜索 + 语言图标（右）。主要导航折叠为一个全屏抽屉，从右侧滑入。

### 页脚

**`footer-section`**
- 背景 `{colors.surface-dark}`，文字 `{colors.on-dark-mute}`，内边距 `{spacing.section}` (64px) 垂直 / 48px 水平，圆角 `{rounded.none}`。
- 布局：6列链接网格（产品 / 软件 / 资源 / 公司信息 / 解决方案 / 支持），列标题使用 `{typography.body-strong}` `{colors.on-dark}` 字体，链接列表使用 `{typography.body-sm}` `{colors.on-dark-mute}` 字体。
- 列下方：社交图标条 + 语言选择器 + 法律/隐私声明行，使用 `{typography.utility-xs}`（大写）`{colors.mute}`。

### 行内

**`link-inline`**
- 正文锚点链接：`{colors.link-blue}` 文字带下划线。系统中唯一的蓝色——仅出现在 `{typography.body-md}` 段落内的内链中。

## 设计建议与禁忌

> **中文导读**　应用到计算产品时，保持“黑场亮绿计算展台”的视觉层次。用于柔和健康内容前，先复核信息密度与主操作的可见性。

### 做
- 保留 `{colors.primary}` 用于主操作按钮、激活状态、装饰角方块以及 NVIDIA 标志本身。将其视为宝贵资源。
- 将首屏主视觉/页脚章节堆叠在 `{colors.surface-dark}` 中，正文内容堆叠在 `{colors.canvas}` 中 —— 按可预测的节奏沿页面交替排列。
- 将 `{component.corner-square}` 锁定在每个可复用卡片的一个角落。它是系统的身份标签。
- 在每个交互元素上使用 `{rounded.sm}`（2px）。绝不切换至 0，绝不越过 4。
- 通过字重（400 与 700）和尺寸构建层级，而非通过颜色调性。正文文本始终为 `{colors.ink}` 或 `{colors.body}`，无论上下文如何。
- 以 `{spacing.section}`（64px）的节奏堆叠内容区块，其间不使用任何装饰性分隔线。
- 将 `{component.button-primary}`（绿色填充）与 `{component.button-outline}`（绿色边框）配对，用于主要操作与次要操作组合。

### 不做
- 不在卡片或内容表面添加阴影。唯一允许的阴影是粘性 Chrome 上的 5px 环境阴影。
- 不用 `{colors.success-deep}`、`{colors.accent-green-pale}` 或任何其他绿色替代 CTA 中的 `{colors.primary}`。品牌绿色是精确的。
- 不在行内正文链接之外使用 `{colors.link-blue}`。它不是按钮颜色，也不是 Chrome 颜色。
- 不软化几何形态。禁止使用胶囊形按钮、圆角卡片，禁止在任何地方使用 `{rounded.lg}` 或更高字重，仅限于头像和社交图标。
- 不对首屏 `{component.hero-card-dark}` 进行对称内边距处理。文案紧贴左侧三分之一；图像填充右侧。
- 不添加第二种强调色以增加多样性。系统刻意保持单色。
- 不要在 `{colors.canvas}` 背景上使用 `{component.button-primary}`，因为绿色在白色背景上会与图片内容冲突——改用 `{component.button-outline}`，并将填充色保留用于深色表面。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| ultrawide | 1920px+ | 内容最大宽度保持在 1280px；外边距扩展至 ~80px |
| desktop-large | 1440px | 默认桌面布局——4 及以上为卡片网格，6 列 footer |
| desktop | 1280px | 与 large 相同，但外边距稍窄 |
| desktop-small | 1024px | 4 及以上卡片收缩为 3 列；次导航保持横向 |
| tablet | 768px | 3 及以上卡片收缩为 2 列；主导航变为汉堡菜单抽屉 |
| mobile | 480px | 全部为单列布局；页脚列收缩为折叠面板 |
| mobile-narrow | 320px | 首屏 `{typography.display-xl}` 从 48px 缩放至 32px |

### 触摸目标
所有交互元素符合 WCAG AA 标准（≥ 44×44px）。`{component.button-primary}` 高度为 44px，水平内边距为 24px。`{component.text-input}` 位于 44px。`{component.pill-tab}` 高度约为 40px，并扩展点击目标内边距至 44px。`{component.button-outline}` 符合 44px 标准。页脚链接行高为 18–20px，垂直内边距为 8–12px，以确保点击区域在 ~36–44px 之间，具体取决于链接长度。

### 压缩策略
- **主导航：** 桌面端居中集群 → 平板端汉堡菜单抽屉位于 768px。
- **卡片网格：** 4列及以上 → 3列及以上 → 2列及以上 → 1列及以上，分别在 1024、768 和 480px 处；在移动端栏间距从 24px 降至 16px。
- **页脚：** 6列及以上链接列 → 平板端 2列及以上 → 移动端全展开折叠面板（每列标题变为可点击展开的行）。
- **首屏文案：** 桌面端 `{typography.display-xl}`（48px）→ 平板端 36px → 移动端 32px；行高保持在 1.25。
- **次级导航条：** 桌面端水平锚点行 → 平板端水平滚动 → 移动端折叠为下拉选择框。
- **板块内边距：** 桌面端 `{spacing.section}`（64px）→ 平板端 48px → 移动端 32px。
- **长文本内容：** 桌面端 60/40 正文+侧边栏 → 平板/移动端单列，侧边栏下移至底部。

### 图片行为
- 首屏图片采用艺术构图裁剪：桌面端 16:9 宽幅首屏切换为移动端 4:5 竖幅，确保主体居中且标题仍保留叠加空间。
- 卡片图片采用固定比例（资源类 16:9，产品类 1:1），在断点间按比例缩放而非重新裁剪。
- 所有非关键图片在用户滚动进入下一行网格时延迟加载。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。从前端元数据中提取其 YAML 配置，验证每个属性均能正确解析。
2. 直接引用组件名称和令牌 (`{colors.primary}`, `{component.button-primary-active}`, `{rounded.sm}`) — 不作同义改写。
3. 编辑后运行 `npx @google/design.md lint DESIGN.md` — `broken-ref`、`contrast-ratio` 和 `orphaned-tokens` 警告自动标记问题。
4. 新变体作为独立组件条目添加 (`-active`, `-disabled`, `-focused`) — 不将其嵌入正文内容中。
5. 正文默认使用 `{typography.body-md}`；强调时使用 `{typography.body-strong}`；`{typography.display-xl}` 严格保留用于首屏章节标题。
6. 每视口的 `{colors.primary}` 保持稀有性 — 若同一视图中出现多个实绿色 CTA，需将其中一个中性化为 `{component.button-outline}`。
7. 引入新组件时，先询问是否能用现有卡片 + 2px-圆角 + 角落方形 + 绿色 CTA 语汇表达，再添加新令牌。系统的优势是几乎无需新增令牌。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- **移动端截图未捕获** — 响应式行为基于桌面证据和已知断点堆栈，合成 NVIDIA 的移动端已知模式（汉堡菜单、折叠式底部、1-向上卡片网格、首屏缩小）。
- **悬停状态未按系统政策记录**。
- **对话框/模态框样式** 超出本地化选择器覆盖层的部分，在捕获的界面中不可见。
- **表单字段样式** 用于完整注册 / 联系表单的在捕获的界面中未出现 — 仅记录了内联搜索和基础文本输入。
- **登录 / 已认证界面** 在捕获的页面中未出现。

## 设计词元原值

```yaml
---
version: alpha
name: NVIDIA-design-analysis
description: |
  An engineering-grade marketing system organized around two surface modes — a deep black canvas for hero and footer chapters and a flat paper-white canvas for body content — connected by a single, almost violently saturated NVIDIA Green accent that carries every CTA, every active tab, and the small decorative corner squares that mark out cards. The system is unapologetically angular: 2px radius across every surface, tight bold sans-serif typography in NVIDIA's proprietary EMEA cut, and a hairline gray rule that separates dense multi-column technical content. There is no decorative gradient, no atmospheric mesh, no soft drop shadow — just black, white, gray, and green stacked into a structured editorial grid that scales from product cards to massive industry landing pages without bending its rules.

colors:
  primary: "#76b900"
  on-primary: "#000000"
  primary-dark: "#5a8d00"
  ink: "#000000"
  canvas: "#ffffff"
  surface-dark: "#000000"
  surface-soft: "#f7f7f7"
  surface-elevated: "#1a1a1a"
  hairline: "#cccccc"
  hairline-strong: "#5e5e5e"
  body: "#1a1a1a"
  mute: "#757575"
  stone: "#898989"
  ash: "#a7a7a7"
  on-dark: "#ffffff"
  on-dark-mute: "rgba(255,255,255,0.7)"
  link-blue: "#0046a4"
  blue-700: "#0046a4"
  error: "#e52020"
  error-deep: "#650b0b"
  warning: "#df6500"
  warning-bright: "#ef9100"
  success-deep: "#3f8500"
  accent-yellow-pale: "#feeeb2"
  accent-purple: "#952fc6"
  accent-purple-deep: "#4d1368"
  accent-purple-pale: "#f9d4ff"
  accent-green-pale: "#bff230"

typography:
  display-xl:
    fontFamily: NVIDIA-EMEA
    fontSize: 48px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: 0
  display-lg:
    fontFamily: NVIDIA-EMEA
    fontSize: 36px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: 0
  heading-xl:
    fontFamily: NVIDIA-EMEA
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: 0
  heading-lg:
    fontFamily: NVIDIA-EMEA
    fontSize: 22px
    fontWeight: 400
    lineHeight: 1.75
    letterSpacing: 0
  heading-md:
    fontFamily: NVIDIA-EMEA
    fontSize: 20px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: 0
  heading-sm:
    fontFamily: NVIDIA-EMEA
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.4
    letterSpacing: 0
  card-title:
    fontFamily: NVIDIA-EMEA
    fontSize: 17px
    fontWeight: 700
    lineHeight: 1.47
    letterSpacing: 0
  body-md:
    fontFamily: NVIDIA-EMEA
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-strong:
    fontFamily: NVIDIA-EMEA
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.5
    letterSpacing: 0
  body-sm:
    fontFamily: NVIDIA-EMEA
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.67
    letterSpacing: 0
  button-lg:
    fontFamily: NVIDIA-EMEA
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: 0
  button-md:
    fontFamily: NVIDIA-EMEA
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: 0
  button-sm:
    fontFamily: NVIDIA-EMEA
    fontSize: 14.4px
    fontWeight: 700
    lineHeight: 1
    letterSpacing: 0.144px
  link-md:
    fontFamily: NVIDIA-EMEA
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  caption-md:
    fontFamily: NVIDIA-EMEA
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.43
    letterSpacing: 0
    textTransform: uppercase
  caption-sm:
    fontFamily: NVIDIA-EMEA
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.25
    letterSpacing: 0
  caption-xs:
    fontFamily: NVIDIA-EMEA
    fontSize: 11px
    fontWeight: 700
    lineHeight: 1
    letterSpacing: 0
  utility-xs:
    fontFamily: NVIDIA-EMEA
    fontSize: 10px
    fontWeight: 700
    lineHeight: 1.5
    letterSpacing: 0
    textTransform: uppercase

rounded:
  none: 0px
  xs: 1px
  sm: 2px
  full: 9999px

spacing:
  xxs: 2px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  xxl: 32px
  section: 64px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.sm}"
    padding: 11px 24px
    height: 44px
  button-primary-active:
    backgroundColor: "{colors.primary-dark}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.sm}"
  button-outline:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.sm}"
    padding: 11px 13px
  button-outline-on-dark:
    backgroundColor: "transparent"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-md}"
    rounded: "{rounded.sm}"
  button-ghost-link:
    textColor: "{colors.primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.none}"
  button-disabled:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ash}"
    rounded: "{rounded.sm}"
  pill-tab:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.button-sm}"
    rounded: "{rounded.sm}"
    padding: 10px 18px
  pill-tab-active:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-sm}"
    rounded: "{rounded.sm}"
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 12px 16px
    height: 44px
  text-input-focused:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sm}"
  search-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 10px 16px
    height: 40px
  product-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.card-title}"
    rounded: "{rounded.sm}"
    padding: 24px
  feature-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 32px
  resource-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.card-title}"
    rounded: "{rounded.sm}"
    padding: 24px
  hero-card-dark:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-xl}"
    rounded: "{rounded.none}"
    padding: 80px 48px
  cta-strip-dark:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.heading-xl}"
    rounded: "{rounded.none}"
    padding: 64px 48px
  callout-stat:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-lg}"
    rounded: "{rounded.sm}"
    padding: 32px
  corner-square:
    backgroundColor: "{colors.primary}"
    rounded: "{rounded.none}"
    size: 12px
  utility-bar:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.caption-sm}"
    rounded: "{rounded.none}"
    height: 32px
  primary-nav:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-strong}"
    rounded: "{rounded.none}"
    height: 64px
  breadcrumb-bar:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.body}"
    typography: "{typography.caption-md}"
    rounded: "{rounded.none}"
    height: 48px
  sub-nav-strip:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.none}"
    height: 56px
  footer-section:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark-mute}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"
    padding: 64px 48px
  link-inline:
    textColor: "{colors.link-blue}"
    typography: "{typography.link-md}"
  badge-tag:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.body}"
    typography: "{typography.caption-md}"
    rounded: "{rounded.sm}"
    padding: 4px 10px
---
```
