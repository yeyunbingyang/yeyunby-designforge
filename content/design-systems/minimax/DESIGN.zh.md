# MiniMax · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　在白底上按模态设置高彩渐变，每张模型卡只保留一个试用入口。

MiniMax 自身定位为一个具有复杂双重身份的中国人工智能基础设施品牌。营销页面和平台页面以 stark white canvas 为底，搭配深黑色的字体强调——品牌语气自信、技术化，几乎带有编辑风格。但每个模型发布都会拥有专属的鲜艳渐变身份卡片：M2.7 采用火山珊瑚红，Music 2.6 采用洋红粉，Hailuo 采用深蓝色，Speech 2.8 采用饱和的橙紫色。这些鲜艳的卡片共同呈现出如同专辑封面整齐排列在首页上的视觉效果——每一张都彰显其产品个性。

DM Sans 将所有界面底色从超大 80px 首屏主视觉一直延伸到 12px 微标签。该字体的几何风格兼具轻微的人文气息，既适用于内容密集的文档界面（其中 14px 正文字重采用 1.5 行高以呈现长篇文本），也适用于高冲击力的营销展示（其中 -2px 字间距收紧以突出 80px 标题）。按钮普遍采用胶囊形（`rounded-full`），并采用双层级系统：黑色胶囊形为主操作按钮（主导 CTA），轮廓胶囊形为次级按钮。卡片分为两类：充满活力的渐变色产品展示卡片（32px 角落圆润处理）和安静的白色文档卡片（16px 角落圆润处理）。

**关键特性：**
- 极简单色配色方案 — 黑色（{colors.primary}）与白色（{colors.canvas}）之间通过饱和的品牌色渐变卡片打破单调
- 明确的产品色编码：每条产品线拥有专属的鲜明品牌色（珊瑚 M2.7、洋红 Music 2.6、蓝色 Hailuo、橙色 Speech 2.8）
- 全系统采用 DM Sans；Inter 作为备用字体
- 胶囊形按钮（{rounded.full}）和胶囊形标签在全系统中广泛使用；仅在数据表格和密集文档中使用矩形形式
- 首屏字体采用紧凑的 1.10 行高与 -2px 字间距以增强视觉冲击力
- 文档界面采用 3 列布局：左侧侧边栏导航，中心正文内容，右侧目录表
- 黑色促销横幅 ({colors.primary}) 出现在导航栏上方，用于限时品牌时刻

## 配色

> **中文导读**　先看主色 `#0a0a0a`，再对照以下色值在背景、文字和操作中的分工。`primary`（#0a0a0a）、`on-primary`（#ffffff）、`primary-soft`（#181e25）、`brand-coral`（#ff5530）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#0a0a0a` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `primary-soft` | `#181e25` | `主要操作` |
| `brand-coral` | `#ff5530` | `品牌色` |
| `brand-magenta` | `#ea5ec1` | `品牌色` |
| `brand-blue` | `#1456f0` | `品牌色` |
| `brand-blue-mid` | `#3b82f6` | `品牌色` |
| `brand-blue-deep` | `#1d4ed8` | `品牌色` |
| `brand-blue-700` | `#17437d` | `品牌色` |
| `brand-cyan` | `#3daeff` | `品牌色` |
| `brand-blue-200` | `#bfdbfe` | `品牌色` |
| `brand-purple` | `#a855f7` | `品牌色` |
| `canvas` | `#ffffff` | `画布` |
| `surface` | `#f7f8fa` | `界面表面` |
| `surface-soft` | `#f2f3f5` | `界面表面` |
| `hairline` | `#e5e7eb` | `细边线` |
| `hairline-soft` | `#eaecf0` | `细边线` |
| `ink` | `#0a0a0a` | `文字与图形` |
| `ink-strong` | `#000000` | `文字与图形` |
| `charcoal` | `#222222` | `专用色，参照下文` |
| `slate` | `#45515e` | `专用色，参照下文` |
| `steel` | `#5f5f5f` | `专用色，参照下文` |
| `stone` | `#8e8e93` | `专用色，参照下文` |
| `muted` | `#a8aab2` | `次要信息` |
| `success-bg` | `#e8ffea` | `成功` |
| `success-text` | `#1ba673` | `成功` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `footer-bg` | `#0a0a0a` | `专用色，参照下文` |

> 源页面：minimax.io/（首页），/models/text/m27（产品展示页），platform.minimax.io/docs/guides/models-intro（文档页），/subscribe/token-plan（定价页）。四页的代币覆盖范围完全一致

### 品牌与强调色
- **品牌珊瑚色** ({colors.brand-coral})：标志性高冲击力强调色。用于 M2.7 产品卡片、“代币计划”首屏横幅、促销 CTA 条带以及“NEW”标识。承载品牌最具吸引力的能量
- **品牌洋红色** ({colors.brand-magenta})：次要产品卡片身份（音乐 2.6）；用于音乐/音频产品编码
- **品牌蓝色** ({colors.brand-blue})： hailuo 视频产品身份；系统中的主蓝色强调色
- **品牌深蓝色** ({colors.brand-blue-deep})：表单控件激活状态、链接强调
- **品牌蓝色 700** ({colors.brand-blue-700})：文档标签和引用文本颜色
- **品牌青色** ({colors.brand-cyan})：产品渐变和装饰性背景的氛围蓝色
- **品牌蓝色 200** ({colors.brand-blue-200})：代码标识、信息标签背景色
- **品牌紫** ({colors.brand-purple}): 语音 2.8 与次要的紫色调产品标识；用于粉红色卡片的渐变配色。

### 界面底色
- **画布白** ({colors.canvas}): 主页背景及卡片底色。
- **表面** ({colors.surface}): 次要区域背景、搜索胶囊的静止状态、侧边栏导航的激活状态。
- **表面柔和** ({colors.surface-soft}): 更安静的区域分隔。
- **细线** ({colors.hairline}): 1px 输入框边框及主分割线。
- **细线柔和** ({colors.hairline-soft}): 更安静的表格行分割线及次要区域分隔。

### 文字
- **墨色** ({colors.ink}): 主标题及CTA文本——品牌近黑色的锚点。
- **墨色强** ({colors.ink-strong}): 纯黑色用于促销横幅和首屏展示，以实现最大对比度。
- **灰黑色** ({colors.charcoal}): 浅色背景上的正文文本。
- **灰石色** ({colors.slate}): 次要文本、元数据。
- **钢色** ({colors.steel}): 三级文本、表格表头、侧边栏非激活项。
- **石色** ({colors.stone}): 淡化标题及标签页非激活标签。
- **弱化色** ({colors.muted}): 页脚链接文本及弱化标签。

### 语义色
- **成功背景** ({colors.success-bg}): 浅绿色调用于成功徽章和确认提示。
- **成功文本** ({colors.success-text}): 深绿色墨色用于成功徽章标签。
- 错误色调源自输入边框错误状态中使用的 `#d45656` 红色（未作为顶层系统令牌提取）。

## 字体排版

> **中文导读**　标题样张使用 `DM Sans`，字号 `80px`，字重 `600`，行高 `1.1`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `hero-display` | `DM Sans` | `80px` | `600` | `1.1` | `-2px` |
| `display-lg` | `DM Sans` | `56px` | `600` | `1.1` | `-1.5px` |
| `heading-lg` | `DM Sans` | `40px` | `600` | `1.2` | `-1px` |
| `heading-md` | `DM Sans` | `32px` | `600` | `1.25` | `-0.5px` |
| `heading-sm` | `DM Sans` | `24px` | `600` | `1.3` | `未指定` |
| `card-title` | `DM Sans` | `20px` | `600` | `1.4` | `未指定` |
| `subtitle` | `DM Sans` | `18px` | `500` | `1.5` | `未指定` |
| `body-md` | `DM Sans` | `16px` | `400` | `1.5` | `未指定` |
| `body-md-bold` | `DM Sans` | `16px` | `700` | `1.5` | `未指定` |
| `body-sm` | `DM Sans` | `14px` | `400` | `1.5` | `未指定` |
| `body-sm-medium` | `DM Sans` | `14px` | `500` | `1.5` | `未指定` |
| `caption` | `DM Sans` | `13px` | `400` | `1.7` | `未指定` |
| `caption-bold` | `DM Sans` | `13px` | `600` | `1.5` | `未指定` |
| `micro` | `DM Sans` | `12px` | `400` | `1.5` | `未指定` |
| `button-md` | `DM Sans` | `14px` | `600` | `1.4` | `未指定` |

### 字体族
**DM Sans**（主要字体）：几何变体无衬线字体。应用于所有界面底色和所有角色。备用字体：Inter、Helvetica Neue、Helvetica、Arial。

DM Sans 因其双重流畅性被选用：它能从 80px 首屏主视觉（其中 -2px 字距产生杂志级紧凑感）平滑过渡到 12px 微标签（其中略微的人文笔画保持可读性）。该字体在品牌应用中不包含斜体变体——强调通过字重（500/600/700）实现。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.hero-display}` | 80px | 600 | 1.10 | -2px | 首页主视觉（“MiniMax Music 2.6”） |
| `{typography.display-lg}` | 56px | 600 | 1.10 | -1.5px | 页面部分标题、主要页面主视觉 |
| `{typography.heading-lg}` | 40px | 600 | 1.20 | -1px | 子页面标题（“Token Plan”、“Models Overview”） |
| `{typography.heading-md}` | 32px | 600 | 1.25 | -0.5px | 子部分标题（“Full-Stack Model Matrix”） |
| `{typography.heading-sm}` | 24px | 600 | 1.30 | 0 | 卡片标题、功能区标题 |
| `{typography.card-title}` | 20px | 600 | 1.40 | 0 | 产品卡片标题、功能模块标题 |
| `{typography.subtitle}` | 18px | 500 | 1.50 | 0 | 部分副标题、引言正文 |
| `{typography.body-md}` | 16px | 400 | 1.50 | 0 | 主要正文文本 |
| `{typography.body-md-bold}` | 16px | 700 | 1.50 | 0 | 正文强调 |
| `{typography.body-sm}` | 14px | 400 | 1.50 | 0 | 次要正文，表格单元格，导航 |
| `{typography.body-sm-medium}` | 14px | 500 | 1.50 | 0 | 活跃侧边栏导航，按钮标签 |
| `{typography.caption}` | 13px | 400 | 1.70 | 0 | 文档图注，细小文字 |
| `{typography.caption-bold}` | 13px | 600 | 1.50 | 0 | 标签标签，表格表头文字 |
| `{typography.micro}` | 12px | 400 | 1.50 | 0 | 页脚微文本，芯片标签 |
| `{typography.button-md}` | 14px | 600 | 1.40 | 0 | 胶囊按钮标签 |

### 排版原则
- **紧凑首屏行高** (1.10) 和在显示尺寸上采用激进的负字距，形成独属于 MiniMax 的杂志级排版效果。
- **充裕正文行高** (1.50) 使长篇文档阅读舒适；图注文字向 1.70 推移，达到科学论文级清晰度。
- **字重纪律**：400（正文），500（中等强调），600（标题/按钮），700（强行内强调）。不使用更重的字重。
- **单一字体策略** —— 从不将 DM Sans 与其他无衬线字体混合。代码示例（当显示时）使用系统等宽字体作为后备，但品牌视觉中不引入第二种字体。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（4px）、`xs`（8px）、`sm`（12px）、`md`（16px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `4px` |
| `xs` | `8px` |
| `sm` | `12px` |
| `md` | `16px` |
| `lg` | `20px` |
| `xl` | `24px` |
| `xxl` | `32px` |
| `xxxl` | `40px` |
| `section-sm` | `48px` |
| `section` | `64px` |
| `section-lg` | `80px` |
| `hero` | `96px` |

### 间距系统
- **基础单位**：4px（8px 主要增量）。
- **令牌**：`{spacing.xxs}` (4px) · `{spacing.xs}` (8px) · `{spacing.sm}` (12px) · `{spacing.md}` (16px) · `{spacing.lg}` (20px) · `{spacing.xl}` (24px) · `{spacing.xxl}` (32px) · `{spacing.xxxl}` (40px) · `{spacing.section-sm}` (48px) · `{spacing.section}` (64px) · `{spacing.section-lg}` (80px) · `{spacing.hero}` (96px)。
- **Section rhythm**: 产品营销页面在首屏上方以 `{spacing.hero}` (96px) 分隔，下方以 `{spacing.section-lg}` (80px) 分隔；文档页面紧凑至 `{spacing.section}` (64px)；表格行压缩至 `{spacing.md}` (16px)。
- **卡片内部间距**：活力产品卡片使用 `{spacing.xxl}` (32px)；文档卡片使用 `{spacing.lg}–{spacing.xl}` (20–24px)；促销条扩展至 `{spacing.section}` (64px)。

### 网格与容器
- 产品营销页面使用最大宽度 1280px，栏间距为 32px。
- 首页产品矩阵以 4 列的行形式呈现，每张卡片为 32px 圆角渐变卡片，宽度约为 ~280–320px。
- 位于下方的 AI 产品矩阵采用 4 列网格，卡片为 16px 圆角白色卡片。
- 文档界面采用 3 列布局：左侧侧边栏导航 (~220px)，中心正文内容 (~720px 最大宽度)，右侧目录 (~180px)。侧边栏在桌面端持续显示；在 1024px 以下折叠为抽屉。
- 价格计划页 / 价格页面使用 2 列标签，上方为 3 列层级卡片网格。

### 空白空间设计哲学
营销页面为产品摄影和色卡留出充足的视觉空间 — `{spacing.hero}` (96px) 首屏上方区域为 80px 首屏主视觉提供了视觉呼吸空间。在内部文档中，空白区域显著收紧：节段间距缩小至 `{spacing.xxl}` (32px)，表格行压缩至 `{spacing.md}` (16px)，侧边栏导航采用 `{spacing.xs}` (8px) 的垂直节奏。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

该系统主要采用平面设计。层级效果仅用于固定面板、下拉菜单以及罕见的浮层 CTA。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0（平面） | 无阴影；`{colors.hairline}` 边框 | 默认卡片、表格行、表单输入项 |
| 1（轻微） | `rgba(0, 0, 0, 0.04) 0px 1px 2px 0px` | 卡片推荐、悬停提升的卡片项 |
| 2（卡片） | `rgba(0, 0, 0, 0.08) 0px 4px 6px 0px` | 标准功能卡片、下拉菜单 |
| 3（氛围感） | `rgba(0, 0, 0, 0.08) 0px 0px 22px 0px` | 重点产品卡片上呈现漫射光晕 |
| 4（模态） | `rgba(36, 36, 36, 0.08) 0px 12px 16px -4px` | 模态框、确认弹窗、固定面板 |

### 装饰性深度
- 具有活力渐变的产品卡片通过内部径向渐变和轮廓图像自带氛围深度 — 无需阴影；色彩本身完成工作。
- 品牌色调阴影 (`rgba(44, 30, 116, 0.16) 0px 0px 15px`) 出现在紫色主题卡片下方，提供微妙的环境提升。
- 卡片内部偶尔出现点状或颗粒纹理作为摄影内容装饰；这些未被正式定义为系统图标。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（4px）、`sm`（6px）、`md`（8px）、`lg`（12px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `4px` |
| `sm` | `6px` |
| `md` | `8px` |
| `lg` | `12px` |
| `xl` | `16px` |
| `xxl` | `20px` |
| `xxxl` | `24px` |
| `hero` | `32px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 4px | 代码芯片，微控件 |
| `{rounded.sm}` | 6px | 紧凑控件，表格单元格 |
| `{rounded.md}` | 8px | 输入框，次级按钮，搜索胶囊 |
| `{rounded.lg}` | 12px | 文档卡片，推荐卡片 |
| `{rounded.xl}` | 16px | 标准功能卡片，AI产品卡片 |
| `{rounded.xxl}` | 20px | 大型功能面板 |
| `{rounded.xxxl}` | 24px | AI产品卡片的功能变体 |
| `{rounded.hero}` | 32px | 鲜艳渐变产品卡片，促销CTA条 |
| `{rounded.full}` | 9999px | 所有按钮，所有胶囊标签，徽章 |

### 摄影几何
- 鲜艳产品卡片使用 32px 圆角软化 — 与静谧白色卡片上使用的 16px 不同。双倍圆角是“这是重点产品时刻”的视觉标识。
- 卡片内的产品图片被视为摄影内容（剪影，暗室肖像灯光）且不使用内嵌圆角边框。
- 头像圆圈（罕见，仅出现在评测中）为 `{rounded.full}` — 完美圆形。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“编排多模态任务”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 11px 24px` |
| `button-primary-pressed` | `背景色 {colors.charcoal} · 文字色 {colors.on-primary}` |
| `button-primary-disabled` | `背景色 {colors.hairline} · 文字色 {colors.muted}` |
| `button-secondary` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 11px 24px · 边框 1px solid {colors.ink}` |
| `button-tertiary` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 11px 24px · 边框 1px solid {colors.hairline}` |
| `button-link` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.body-sm-medium} · 内边距 8px 0` |
| `button-icon-circular` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.full} · size 36px · 边框 1px solid {colors.hairline}` |
| `product-card-coral` | `背景色 {colors.brand-coral} · 文字色 {colors.on-dark} · 圆角 {rounded.hero} · 内边距 {spacing.xxl}` |
| `product-card-magenta` | `背景色 {colors.brand-magenta} · 文字色 {colors.on-dark} · 圆角 {rounded.hero} · 内边距 {spacing.xxl}` |
| `product-card-blue` | `背景色 {colors.brand-blue} · 文字色 {colors.on-dark} · 圆角 {rounded.hero} · 内边距 {spacing.xxl}` |
| `product-card-purple` | `背景色 {colors.brand-purple} · 文字色 {colors.on-dark} · 圆角 {rounded.hero} · 内边距 {spacing.xxl}` |
| `product-card-photo` | `背景色 {colors.primary} · 文字色 {colors.on-dark} · 圆角 {rounded.hero} · 内边距 {spacing.xxl}` |
| `card-base` | `背景色 {colors.canvas} · 圆角 {rounded.xl} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline}` |
| `card-feature` | `背景色 {colors.surface} · 圆角 {rounded.xl} · 内边距 {spacing.xxl}` |
| `card-recommendation` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.lg} · 边框 1px solid {colors.hairline}` |
| `promo-cta-card` | `背景色 {colors.brand-coral} · 文字色 {colors.on-dark} · 圆角 {rounded.hero} · 内边距 {spacing.section}` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md} · 边框 1px solid {colors.hairline} · 高度 40px` |
| `text-input-focused` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框 2px solid {colors.brand-blue-deep}` |
| `text-input-error` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框 1px solid #d45656` |
| `search-pill` | `背景色 {colors.surface} · 文字色 {colors.steel} · 排版 {typography.body-sm} · 圆角 {rounded.md} · 内边距 {spacing.xs} {spacing.md} · 高度 36px · 边框 1px solid {colors.hairline}` |
| `segmented-tab` | `背景色 transparent · 文字色 {colors.steel} · 排版 {typography.button-md} · 圆角 0 · 内边距 {spacing.md} {spacing.lg} · 边框 0 0 2px transparent solid` |
| `segmented-tab-active` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button-md} · 边框 0 0 2px {colors.ink} solid` |
| `pill-tab` | `背景色 {colors.canvas} · 文字色 {colors.steel} · 排版 {typography.body-sm-medium} · 圆角 {rounded.full} · 内边距 {spacing.xs} {spacing.md} · 边框 1px solid {colors.hairline}` |
| `pill-tab-active` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 圆角 {rounded.full} · 边框 1px solid {colors.primary}` |
| `badge-success` | `背景色 {colors.success-bg} · 文字色 {colors.success-text} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `badge-new` | `背景色 {colors.brand-coral} · 文字色 {colors.on-dark} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `badge-beta` | `背景色 {colors.brand-blue-200} · 文字色 {colors.brand-blue-deep} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `badge-code` | `背景色 {colors.brand-blue-200} · 文字色 {colors.brand-blue-deep} · 排版 {typography.caption-bold} · 圆角 {rounded.sm} · 内边距 2px 6px` |
| `promo-banner` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.body-sm-medium} · 内边距 {spacing.sm} {spacing.lg}` |
| `data-table` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.md} · 边框 1px solid {colors.hairline}` |
| `data-table-header` | `背景色 {colors.surface} · 文字色 {colors.steel} · 排版 {typography.caption-bold} · 内边距 {spacing.sm} {spacing.md}` |
| `data-table-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 内边距 {spacing.md} · 边框 0 0 1px {colors.hairline-soft} solid` |
| `sidebar-nav-item` | `背景色 transparent · 文字色 {colors.charcoal} · 排版 {typography.body-sm} · 圆角 {rounded.sm} · 内边距 {spacing.xs} {spacing.md}` |
| `sidebar-nav-item-active` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.body-sm-medium}` |
| `doc-toc-item` | `背景色 transparent · 文字色 {colors.steel} · 排版 {typography.body-sm} · 内边距 {spacing.xs} 0` |
| `ai-product-tile` | `背景色 {colors.canvas} · 圆角 {rounded.xxxl} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline}` |
| `footer-region` | `背景色 {colors.footer-bg} · 文字色 {colors.on-dark} · 排版 {typography.body-sm} · 内边距 {spacing.section} {spacing.xxl}` |
| `footer-link` | `背景色 transparent · 文字色 {colors.muted} · 排版 {typography.body-sm} · 内边距 {spacing.xxs} 0` |
| `hero-band-marketing` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.hero-display} · 圆角 {rounded.lg} · 内边距 {spacing.hero}` |
| `product-matrix-grid` | `背景色 {colors.canvas} · 圆角 {rounded.hero} · 内边距 {spacing.xxl}` |
| `ai-product-matrix` | `背景色 {colors.canvas} · 圆角 {rounded.xxxl} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline}` |
| `docs-prose-block` | `背景色 {colors.canvas} · 文字色 {colors.charcoal} · 排版 {typography.body-md} · 内边距 {spacing.xxl}` |
| `models-comparison-table` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.md} · 边框 1px solid {colors.hairline}` |
| `testimonial-stat-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.heading-lg} · 内边距 {spacing.xl}` |

> 根据无悬停政策，悬停状态未作文档。仅保留默认和按下/激活状态。

### 按钮

**`button-primary`** — 黑色胶囊主操作按钮，贯穿所有界面的主导操作。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体 `{typography.button-md}`，内边距 `11px 24px`，圆角 `{rounded.full}`。
- 按下状态 `button-primary-pressed` 会抬升至 `{colors.charcoal}`。
- 禁用状态 `button-primary-disabled` 使用 `{colors.hairline}` 背景和 `{colors.muted}` 文字。

**`button-secondary`** — 出框胶囊型次级操作，与主操作搭配用于双CTA首屏视觉模式。
- 背景透明，文字 `{colors.ink}`，边框 `1px solid {colors.ink}`，字体 `{typography.button-md}`，内边距 `11px 24px`，圆角 `{rounded.full}`。

**`button-tertiary`** — 白色填充的低调胶囊，用于三级导航和信息类CTA。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，边框 `1px solid {colors.hairline}`，字体 `{typography.button-md}`，内边距 `11px 24px`，圆角 `{rounded.full}`。

**`button-link`** — 行内文本链接样式为微妙按钮。
- 背景透明，文字 `{colors.ink}`，字体 `{typography.body-sm-medium}`，内边距 `8px 0`。激活时出现下划线。

**`button-icon-circular`** — 36×36px 圆形工具按钮（轮播箭头、分享、复制）。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，边框 `1px solid {colors.hairline}`，圆角 `{rounded.full}`。

### 鲜明产品卡片

**`product-card-coral`** — M2.7 / Token Plan 签名卡片。
- 背景 `{colors.brand-coral}`，文字 `{colors.on-dark}`，圆角 `{rounded.hero}`（32px），内边距 `{spacing.xxl}`。
- 包含 M2.7 标识，以巨大 `{typography.display-lg}` 显示，白色标语。

**`product-card-magenta`** — 音乐 2.6 产品展示。
- 背景 `{colors.brand-magenta}`，文字 `{colors.on-dark}`，圆角 `{rounded.hero}`，内边距 `{spacing.xxl}`。

**`product-card-blue`** — Hailuo Video 产品展示。
- 背景 `{colors.brand-blue}`，文字 `{colors.on-dark}`，圆角 `{rounded.hero}`，内边距 `{spacing.xxl}`。

**`product-card-purple`** — 语音 2.8 / 变体产品展示。
- 背景 `{colors.brand-purple}`，文字 `{colors.on-dark}`，圆角 `{rounded.hero}`，内边距 `{spacing.xxl}`。

**`product-card-photo`** — 深色人像产品卡片（首页 S2 区域布局，视频情绪类产品）。
- 背景 `{colors.primary}`（黑色叠加产品照片），文字 `{colors.on-dark}`，圆角 `{rounded.hero}`，内边距 `{spacing.xxl}`。

### 卡片与容器

**`card-base`** — 标准文档/功能卡片。
- 背景 `{colors.canvas}`，圆角 `{rounded.xl}`，内边距 `{spacing.xl}`，边框 `1px solid {colors.hairline}`。

**`card-feature`** — 浅灰色背景上的静音功能面板。
- 背景 `{colors.surface}`，圆角 `{rounded.xl}`，内边距 `{spacing.xxl}`。

**`card-recommendation`** — 文档页脚“推荐阅读”卡片。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.lg}`，边框 `1px solid {colors.hairline}`。

**`promo-cta-card`** — 明亮橙色“10%...退款”促销条，内嵌 CTA 胶囊按钮。
- 背景 `{colors.brand-coral}`，文字 `{colors.on-dark}`，圆角 `{rounded.hero}`，内边距 `{spacing.section}`。嵌入按钮使用 `button-tertiary`（白色胶囊形搭配珊瑚色）实现“立即加入”操作。

**`ai-product-tile`** — AI 产品矩阵网格中的白色卡片（Agent、Hailuo Video、MiniMax Audio）。
- 背景 `{colors.canvas}`，圆角 `{rounded.xxxl}`，内边距 `{spacing.xl}`，边框 `1px solid {colors.hairline}`。包含顶部图标/插图，标题 `{typography.card-title}`，描述 `{typography.body-sm}`。

### 输入与表单

**`text-input`** — 标准文本输入框。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，边框 `1px solid {colors.hairline}`，圆角 `{rounded.md}`，内边距 `{spacing.sm} {spacing.md}`，高度 40px。

**`text-input-focused`** — 已激活状态。
- 边框切换为 `2px solid {colors.brand-blue-deep}`。

**`text-input-error`** — 验证错误状态。
- 边框切换为 `1px solid #d45656`；错误标签位于下方，使用匹配的红色 `{typography.body-sm}`。

**`search-pill`** — 文档顶部栏搜索框。
- 背景 `{colors.surface}`，文字 `{colors.steel}`，字体 `{typography.body-sm}`，圆角 `{rounded.md}`，高度 36px，边框 `1px solid {colors.hairline}`。

### 选项卡

**`segmented-tab`** + **`segmented-tab-active`** — 下划线样式标签导航（M2.7 页面的基准 / 自评 / 多智能体协作）。
- 非激活状态：文本 `{colors.steel}`，透明背景，内边距 `{spacing.md} {spacing.lg}`。激活状态：文本变为 `{colors.ink}`，底部边框变为 2px，边框颜色为 `{colors.ink}`。

**`pill-tab`** + **`pill-tab-active`** — 价格页标签导航（Token 计划 / 音频订阅 / 视频套餐）。
- 未激活状态：背景 `{colors.canvas}`，文字 `{colors.steel}`，边框 `1px solid {colors.hairline}`，内边距 `{spacing.xs} {spacing.md}`，圆角 `{rounded.full}`。
- 激活状态：背景 `{colors.primary}`，文字 `{colors.on-primary}`，无边框（或匹配的黑色边框）。

### 标签与状态

**`badge-success`** — 浅绿色确认徽章（“可用”、“激活”）。
- 背景 `{colors.success-bg}`，文字 `{colors.success-text}`，字体 `{typography.caption-bold}`，圆角 `{rounded.full}`，内边距 `4px 10px`。

**`badge-new`** — 珊瑚色“NEW”/“Live”胶囊按钮，用于新发布内容。
- 背景 `{colors.brand-coral}`，文字 `{colors.on-dark}`，字体 `{typography.caption-bold}`，圆角 `{rounded.full}`，内边距 `4px 10px`。

**`badge-beta`** — 浅蓝色的“BETA”/信息型胶囊按钮。
- 背景 `{colors.brand-blue-200}`，文字 `{colors.brand-blue-deep}`，字体 `{typography.caption-bold}`，圆角 `{rounded.full}`，内边距 `4px 10px`。

**`badge-code`** — 行内代码风格的标签（"Code"，"API"）。
- 背景 `{colors.brand-blue-200}`，文字 `{colors.brand-blue-deep}`，字体 `{typography.caption-bold}`，圆角 `{rounded.sm}`，内边距 `2px 6px`。

**`promo-banner`** — 粘性黑色促销条位于顶部导航条上方（"邀请并赚取 — 双方皆有奖励"）。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体 `{typography.body-sm-medium}`，内边距 `{spacing.sm} {spacing.lg}`。包含一行文案，可选内嵌链接。

### 数据表格

**`data-table`** — 文档模型对比表格。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-sm}`，圆角 `{rounded.md}`，边框 `1px solid {colors.hairline}`。

**`data-table-header`** — 数据表格的顶部表头行。
- 背景 `{colors.surface}`，文字 `{colors.steel}`，字体 `{typography.caption-bold}`，内边距 `{spacing.sm} {spacing.md}`。

**`data-table-row`** — 表体行。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-sm}`，内边距 `{spacing.md}`，底部边框 `1px solid {colors.hairline-soft}`。

### 导航

**顶部导航（营销）** — 粘性白色条，包含Logo、链接列表和右侧CTA。
- 背景 `{colors.canvas}`，高度 ~64px，底部边框 `1px solid {colors.hairline-soft}`。
- 左侧：MiniMax 字样标志 + 水平链接列表（Models, Product, API, Company）。
- 右侧：黑色胶囊形“Contact Us” + 空心胶囊形“Login”。

**顶部导航（文档/平台）** — 压缩式导航，中心为搜索胶囊，右侧为账户/升级操作按钮。
- 背景 `{colors.canvas}`，高度约 56px，中心放置搜索胶囊，包含“Documentation / Account / Subscribe”链接，右侧为黑色胶囊形“Sign Up”。

**`sidebar-nav-item`** + **`sidebar-nav-item-active`** — 文档左侧栏链接条目。
- 未激活状态：背景透明，文字 `{colors.charcoal}`，字体 `{typography.body-sm}`，圆角 `{rounded.sm}`，内边距 `{spacing.xs} {spacing.md}`。
- 激活状态：背景 `{colors.surface}`，文本 `{colors.ink}`，字体样式 `{typography.body-sm-medium}`。

**`doc-toc-item`** — 右侧栏目录链接。
- 背景透明，文字 `{colors.steel}`，字体 `{typography.body-sm}`，内边距 `{spacing.xs} 0`。激活项颜色变为 `{colors.ink}`。

### 标志性组件

**`hero-band-marketing`** — 中心主视觉，包含巨大 80px 显示 + 双操作按钮组合。
- 布局：`{typography.hero-display}`（{colors.ink}）中居中的标题，`{typography.subtitle}`（{colors.steel}）中居中的副标题，`button-primary` 与 `button-secondary` 中居中的按钮行。

**`product-matrix-grid`** — 4 列横向滚动的鲜艳渐变产品卡片（首页“全栈模型矩阵”）。
- 每个卡片使用 `product-card-*` 的一种变体（珊瑚色、洋红色、蓝色、紫色、照片风格）。
- 卡片标题使用 `{typography.display-lg}`（M2.7 字样）或 `{typography.heading-lg}`（Music 2.6）。
- 词标下方：细线标语，`{typography.body-sm}` 80% 白色透明度。
- 可选徽章置于右上角：`badge-new`。
- 卡片高度统一（~360–400px）；在移动端行内水平滚动。

**`ai-product-matrix`** — 炫彩矩阵下方，白色产品卡片组成的 4 列网格（Agent / Hailuo Video / Audio / Video）。
- 每个卡片为 `ai-product-tile` 铬色。
- 顶部：100px 高的插画区域（通常为线稿图标或 3D 标记）。
- 下方：标题用 `{typography.card-title}`，描述用 `{typography.body-sm}` `{colors.steel}`。

**`docs-prose-block`** — 文档主内容区域。
- 最大宽度约 ~720px，居中显示。正文使用 `{typography.body-md}` `{colors.charcoal}` 行高 1.6。
- 行内代码采用 `{typography.body-md}` 等宽字体后备，背景为 `{colors.surface}`，圆角为 `{rounded.xs}`。

**`models-comparison-table`** — 文档表格，对比模型尺寸与功能。
- 使用 `data-table` 铬色。每行包含一个模型名称（链接化，使用 `{colors.ink}` body-sm-medium），一个描述列（`{colors.charcoal}`），以及功能列表列。

**`testimonial-stat-row`** — 统计条带（“214,000+ 企业客户与开发者”，“0+ 服务国家”）。
- 水平排列的 4 统计单元格，每个单元格包含一个大数字（`{typography.heading-lg}` `{colors.ink}`）和下方标签（`{typography.body-sm}` `{colors.steel}`）。

**`footer-region`** — 密集的黑色画布多列底部栏。
- 背景 `{colors.footer-bg}`，内边距 `{spacing.section} {spacing.xxl}`。
- 顶部行：MiniMax 标识（“intelligence with everyone”标语）及社交图标（X、Twitter、GitHub 等）。
- 正文：4 列链接网格（研究 / 产品 / API / 公司 / 新闻）。
- 每个节标题使用 `{typography.body-sm-medium}` `{colors.on-dark}`。

**`footer-link`** — 脚部列中的单个链接条目。
- 背景透明，文字 `{colors.muted}`，字体 `{typography.body-sm}`，内边距 `{spacing.xxs} 0`。激活/访问状态不改变颜色——仅在激活时透明度变化。

## 设计建议与禁忌

> **中文导读**　应用到模型目录时，保持“白底高彩渐变卡片”的视觉层次。用于审计清单前，先复核信息密度与主操作的可见性。

### 做
- 使用 `{colors.primary}`（黑色）作为主要 CTA——它是品牌最显著的交互元素。
- 仅在产品身份场景中使用产品品牌色（`{colors.brand-coral}`、`{colors.brand-magenta}`、`{colors.brand-blue}`、`{colors.brand-purple}`）——绝不用于普通按钮或文本。
- 在同一视口内，将 `{rounded.hero}`（32px）渐变卡片与 `{rounded.xl}`（16px）白色卡片配对——圆角对比是视觉特征。
- 将 `{rounded.full}` 应用于所有按钮、所有胶囊标签页、所有徽章。
- 在首屏展示中使用 `{typography.hero-display}`（80px）搭配 -2px 字间距——绝不妥协行高或字间距。
- 将每个模型/产品线视为独立的颜色身份。M2.7 为珊瑚色，音乐为洋红色， hailuo 为蓝色。这些是品牌分配，而非自由选择。

### 不做
- 不要在正文或大面积背景上使用品牌珊瑚色或品牌洋红色 —— 过度使用会失去其意义。
- 不要对按钮圆角进行软化（任何小于 `{rounded.full}` 的情况）；胶囊形是品牌标志。
- 不要引入第二种显示字体；DM Sans 负责所有角色。
- 不要将首屏行距减少到低于 1.10 —— 品牌在 80px 显示中需要这样的留白空间。
- 不要在白色卡片上使用重影；带边框的平铺是文档默认样式。
- 不要在标准按钮上使用渐变背景；渐变仅保留用于产品卡片的标识时刻。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点
| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端（小屏） | < 480px | 单列布局。首屏内容下移至 40px。胶囊导航收起为汉堡菜单。产品矩阵横向滚动。页脚 1 列折叠面板。|
| 移动端（大屏） | 480 – 767px | 与小屏相同，但 AI 产品矩阵渲染 2 列以上。|
| 平板 | 768 – 1023px | 2 列 AI 产品矩阵。胶囊标签导航恢复。文档侧边栏收起为抽屉。|
| 台式机 | 1024 – 1279px | 完整的 4 列产品矩阵；3 列文档网格（侧边栏 / 正文 / 目录）。|
| 宽屏台式机 | ≥ 1280px | 更宽的首屏栏间距，更大的产品图片，固定 220px 侧边栏。|

### 触摸目标
- 胶囊形按钮在 38–40px 有效高度下渲染 — 通过内边距覆盖在移动端提升至 44px。
- 圆形图标按钮：36×36px 桌面端 → 44×44px 移动端。
- 表单输入项在 40px 高度下渲染；移动端提升至 44px。
- 侧边栏导航项在 ~32px 高度下渲染 — 移动端抽屉中提升至 44px。

### 压缩策略
- **促销横幅** 保持全宽；在 < 480px 时收缩为单行并截断。
- **顶部导航** 在 1024px 以下时收缩为汉堡菜单；水平链接移入抽屉。
- **文档网格**：3 列桌面端 → 在 < 1024px 时转为侧边栏抽屉 → 在 < 768px 时转为单列搭配可折叠侧边栏。
- **产品矩阵**：4 列桌面端 → 在 < 1024px 时转为横向滚动（轮播式，带定位点）。
- **AI 产品矩阵**：4 列 → 在平板端转为 2 列 → 在移动端转为 1 列。
- **首屏文字**：`{typography.hero-display}` (80px) → 在 < 1024px 时为 56px → 在 < 768px 时为 40px → 在 < 480px 时为 32px。
- **数据条**：4 列 → 在 < 768px 时为 2×2 → 在 < 480px 时为 1 列。

### 图片行为
- 产品卡片图片采用摄影内容并叠加内部渐变层；折叠部分懒加载。
- AI 产品卡片插图基于 SVG 实现；在所有断点下均保持清晰。
- 评测中的头像图片采用 1:1 的宽高比，并使用 `{rounded.full}` 进行遮罩。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。系统具有高度的内部一致性。
2. 直接引用组件名称和令牌 (`{colors.primary}`, `{component-name}-pressed`, `{rounded.full}`) — 不得 paraphrase。
3. 编辑后运行 `npx @google/design.md lint DESIGN.md` 以检测断开的引用和对比度问题。
4. 新变体作为独立的 `components:` 条目添加 (`-pressed`, `-disabled`, `-active`)。
5. 正文默认使用 `{typography.body-md}`，强调内容使用 `{typography.subtitle}`。标题层级递减 `hero-display → display-lg → heading-lg → heading-md → heading-sm`。
6. 保持品牌色（珊瑚色、洋红色、蓝色、紫色）仅用于产品卡片的标识。若品牌色出现在标准按钮或通用界面中，需确认该颜色是否应拥有此界面。
7. 按钮采用胶囊形（`{rounded.full}`）始终；方形按钮在此语言中表示“第三方组件”。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- 深色模式的特定 token 值（画布、界面底色、文字色、细线）未在这些页面中展示；品牌尚未发布正式的深色模式配色方案。
- 动画/过渡时长未被提取；建议使用 150–200ms 的缓动效果用于悬停和聚焦状态的过渡。
- 表单验证成功状态仅在默认值范围内被体现——应实施标准的绿色边框加成功徽标模式。
- 文档中的代码语法高亮配色未标准化；文档示例使用系统默认等宽字体并仅进行基础着色。

## 设计词元原值

```yaml
---
version: alpha
name: MiniMax-design-analysis
description: MiniMax presents itself as a premium AI infrastructure brand through a striking duality — bold black-pill CTAs and stark white canvas for marketing, paired with vibrant gradient product cards (orange-red, magenta-pink, purple, blue) that turn each model release into a distinctive visual identity. The system uses DM Sans across all surfaces, employs an oversized 80px hero display, anchors major actions in deep near-black pills, and layers content density via a 3-column documentation grid with sidebar nav, prose body, and TOC. Coverage spans the marketing homepage, model showcase pages, developer documentation, and platform pricing surfaces.

colors:
  primary: "#0a0a0a"
  on-primary: "#ffffff"
  primary-soft: "#181e25"
  brand-coral: "#ff5530"
  brand-magenta: "#ea5ec1"
  brand-blue: "#1456f0"
  brand-blue-mid: "#3b82f6"
  brand-blue-deep: "#1d4ed8"
  brand-blue-700: "#17437d"
  brand-cyan: "#3daeff"
  brand-blue-200: "#bfdbfe"
  brand-purple: "#a855f7"
  canvas: "#ffffff"
  surface: "#f7f8fa"
  surface-soft: "#f2f3f5"
  hairline: "#e5e7eb"
  hairline-soft: "#eaecf0"
  ink: "#0a0a0a"
  ink-strong: "#000000"
  charcoal: "#222222"
  slate: "#45515e"
  steel: "#5f5f5f"
  stone: "#8e8e93"
  muted: "#a8aab2"
  success-bg: "#e8ffea"
  success-text: "#1ba673"
  on-dark: "#ffffff"
  footer-bg: "#0a0a0a"

typography:
  hero-display:
    fontFamily: DM Sans
    fontSize: 80px
    fontWeight: 600
    lineHeight: 1.10
    letterSpacing: -2px
  display-lg:
    fontFamily: DM Sans
    fontSize: 56px
    fontWeight: 600
    lineHeight: 1.10
    letterSpacing: -1.5px
  heading-lg:
    fontFamily: DM Sans
    fontSize: 40px
    fontWeight: 600
    lineHeight: 1.20
    letterSpacing: -1px
  heading-md:
    fontFamily: DM Sans
    fontSize: 32px
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: -0.5px
  heading-sm:
    fontFamily: DM Sans
    fontSize: 24px
    fontWeight: 600
    lineHeight: 1.30
  card-title:
    fontFamily: DM Sans
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.40
  subtitle:
    fontFamily: DM Sans
    fontSize: 18px
    fontWeight: 500
    lineHeight: 1.50
  body-md:
    fontFamily: DM Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.50
  body-md-bold:
    fontFamily: DM Sans
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.50
  body-sm:
    fontFamily: DM Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.50
  body-sm-medium:
    fontFamily: DM Sans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.50
  caption:
    fontFamily: DM Sans
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.70
  caption-bold:
    fontFamily: DM Sans
    fontSize: 13px
    fontWeight: 600
    lineHeight: 1.50
  micro:
    fontFamily: DM Sans
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.50
  button-md:
    fontFamily: DM Sans
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.40

rounded:
  xs: 4px
  sm: 6px
  md: 8px
  lg: 12px
  xl: 16px
  xxl: 20px
  xxxl: 24px
  hero: 32px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 20px
  xl: 24px
  xxl: 32px
  xxxl: 40px
  section-sm: 48px
  section: 64px
  section-lg: 80px
  hero: 96px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "11px 24px"
  button-primary-pressed:
    backgroundColor: "{colors.charcoal}"
    textColor: "{colors.on-primary}"
  button-primary-disabled:
    backgroundColor: "{colors.hairline}"
    textColor: "{colors.muted}"
  button-secondary:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "11px 24px"
    border: "1px solid {colors.ink}"
  button-tertiary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "11px 24px"
    border: "1px solid {colors.hairline}"
  button-link:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm-medium}"
    padding: "8px 0"
  button-icon-circular:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    size: 36px
    border: "1px solid {colors.hairline}"
  product-card-coral:
    backgroundColor: "{colors.brand-coral}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.hero}"
    padding: "{spacing.xxl}"
  product-card-magenta:
    backgroundColor: "{colors.brand-magenta}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.hero}"
    padding: "{spacing.xxl}"
  product-card-blue:
    backgroundColor: "{colors.brand-blue}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.hero}"
    padding: "{spacing.xxl}"
  product-card-purple:
    backgroundColor: "{colors.brand-purple}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.hero}"
    padding: "{spacing.xxl}"
  product-card-photo:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.hero}"
    padding: "{spacing.xxl}"
  card-base:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xl}"
    border: "1px solid {colors.hairline}"
  card-feature:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xxl}"
  card-recommendation:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
    border: "1px solid {colors.hairline}"
  promo-cta-card:
    backgroundColor: "{colors.brand-coral}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.hero}"
    padding: "{spacing.section}"
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm} {spacing.md}"
    border: "1px solid {colors.hairline}"
    height: 40px
  text-input-focused:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    border: "2px solid {colors.brand-blue-deep}"
  text-input-error:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    border: "1px solid #d45656"
  search-pill:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.steel}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
    padding: "{spacing.xs} {spacing.md}"
    height: 36px
    border: "1px solid {colors.hairline}"
  segmented-tab:
    backgroundColor: "transparent"
    textColor: "{colors.steel}"
    typography: "{typography.button-md}"
    rounded: "0"
    padding: "{spacing.md} {spacing.lg}"
    border: "0 0 2px transparent solid"
  segmented-tab-active:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    border: "0 0 2px {colors.ink} solid"
  pill-tab:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.steel}"
    typography: "{typography.body-sm-medium}"
    rounded: "{rounded.full}"
    padding: "{spacing.xs} {spacing.md}"
    border: "1px solid {colors.hairline}"
  pill-tab-active:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.full}"
    border: "1px solid {colors.primary}"
  badge-success:
    backgroundColor: "{colors.success-bg}"
    textColor: "{colors.success-text}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  badge-new:
    backgroundColor: "{colors.brand-coral}"
    textColor: "{colors.on-dark}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  badge-beta:
    backgroundColor: "{colors.brand-blue-200}"
    textColor: "{colors.brand-blue-deep}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  badge-code:
    backgroundColor: "{colors.brand-blue-200}"
    textColor: "{colors.brand-blue-deep}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.sm}"
    padding: "2px 6px"
  promo-banner:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-sm-medium}"
    padding: "{spacing.sm} {spacing.lg}"
  data-table:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
    border: "1px solid {colors.hairline}"
  data-table-header:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.steel}"
    typography: "{typography.caption-bold}"
    padding: "{spacing.sm} {spacing.md}"
  data-table-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    padding: "{spacing.md}"
    border: "0 0 1px {colors.hairline-soft} solid"
  sidebar-nav-item:
    backgroundColor: "transparent"
    textColor: "{colors.charcoal}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xs} {spacing.md}"
  sidebar-nav-item-active:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm-medium}"
  doc-toc-item:
    backgroundColor: "transparent"
    textColor: "{colors.steel}"
    typography: "{typography.body-sm}"
    padding: "{spacing.xs} 0"
  ai-product-tile:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xxxl}"
    padding: "{spacing.xl}"
    border: "1px solid {colors.hairline}"
  footer-region:
    backgroundColor: "{colors.footer-bg}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm}"
    padding: "{spacing.section} {spacing.xxl}"
  footer-link:
    backgroundColor: "transparent"
    textColor: "{colors.muted}"
    typography: "{typography.body-sm}"
    padding: "{spacing.xxs} 0"
  hero-band-marketing:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.hero-display}"
    rounded: "{rounded.lg}"
    padding: "{spacing.hero}"
  product-matrix-grid:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.hero}"
    padding: "{spacing.xxl}"
  ai-product-matrix:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xxxl}"
    padding: "{spacing.xl}"
    border: "1px solid {colors.hairline}"
  docs-prose-block:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.charcoal}"
    typography: "{typography.body-md}"
    padding: "{spacing.xxl}"
  models-comparison-table:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
    border: "1px solid {colors.hairline}"
  testimonial-stat-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.heading-lg}"
    padding: "{spacing.xl}"
---
```
