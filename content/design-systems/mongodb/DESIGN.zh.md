# MongoDB · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　深海蓝和荧绿色形成强对比。文档字段、键值与查询条件用等宽字体排列。

MongoDB 拥有鲜明的双模式视觉标识——深 teal 首屏主视觉带搭配 unmistakable 的明亮 MongoDB 绿色（{colors.brand-green}）强调色胶囊按钮，搭配 stark white 的文档与定价界面底色。首页以“一个数据平台，无限 AI 潜力”作为主标题，置于深海军蓝首屏背景之上，绿色胶囊按钮位于视觉中心，作为主要操作按钮。页面下方，嵌入式代码模拟卡片（终端风格）置于深色首屏带之上，下方延伸出白色功能卡片。定价页面呈现 3 等级对比（免费 / 灵活 / 专属），其中突出的等级以柔和的薄荷绿背景和明亮绿色边框呈现。MongoDB 学院页面展示课程目录网格，每个卡片均带有彩色类别标签（橙色、紫色、绿色、青色）——这些是 MongoDB 的类别编码强调色，是除品牌绿色外唯一出现饱和色彩的地方。

系统采用 Euclid Circular A 作为显示字体。该字体为当代几何风格——自信但不过于活泼——与数据库产品的开发工具美学以及学习界面的教育定位自然契合。卡片使用 `{rounded.lg}` (12px) 圆角；按钮普遍使用 `{rounded.full}` 胶囊形。品牌青色调 ({colors.brand-teal-deep}) 作为主视觉带、底部栏、代码示例和深色 CTA 弹窗的锚点。

**关键特性：**
- 深海军蓝/青色主视觉带 ({colors.brand-teal-deep})，搭配明亮的 MongoDB 青色 ({colors.brand-green}) CTA 胶囊按钮
- 纯白色的价格页/文档界面，课程卡片使用彩色分类标签（紫色、橙色、绿色、青色）
- 所有 UI 表面均使用 Euclid Circular A
- 胶囊形按钮 ({rounded.full}) 和 12px 圆角的卡片
- 3 级别价格对比（免费 / 灵活 / 专属），其中突出显示“mint”特色层级
- 代码示例卡片采用终端风格深色画布

## 配色

> **中文导读**　先看主色 `#00ed64`，再对照以下色值在背景、文字和操作中的分工。`primary`（#00ed64）、`primary-deep`（#00b545）、`primary-pressed`（#008c34）、`on-primary`（#001e2b）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#00ed64` | `主要操作` |
| `primary-deep` | `#00b545` | `主要操作` |
| `primary-pressed` | `#008c34` | `主要操作` |
| `on-primary` | `#001e2b` | `对应背景上的前景色` |
| `brand-green` | `#00ed64` | `品牌色` |
| `brand-green-dark` | `#00684a` | `品牌色` |
| `brand-green-mid` | `#00a35c` | `品牌色` |
| `brand-green-soft` | `#c3f0d2` | `品牌色` |
| `brand-teal-deep` | `#001e2b` | `品牌色` |
| `brand-teal` | `#003d4f` | `品牌色` |
| `brand-teal-mid` | `#00684a` | `品牌色` |
| `accent-purple` | `#7b3ff2` | `强调` |
| `accent-orange` | `#fa6e39` | `强调` |
| `accent-pink` | `#f06bb8` | `强调` |
| `accent-blue` | `#3d4f9f` | `强调` |
| `semantic-warning-bg` | `#fff8e0` | `语义状态` |
| `semantic-warning-text` | `#946f3f` | `语义状态` |
| `canvas` | `#ffffff` | `画布` |
| `canvas-dark` | `#001e2b` | `画布` |
| `surface` | `#f9fbfa` | `界面表面` |
| `surface-soft` | `#f4f7f6` | `界面表面` |
| `surface-feature` | `#e3fcef` | `界面表面` |
| `hairline` | `#e1e5e8` | `细边线` |
| `hairline-soft` | `#eceff1` | `细边线` |
| `hairline-strong` | `#c1ccd6` | `细边线` |
| `hairline-dark` | `#1c2d38` | `细边线` |
| `ink` | `#001e2b` | `文字与图形` |
| `charcoal` | `#1c2d38` | `专用色，参照下文` |
| `slate` | `#3d4f5b` | `专用色，参照下文` |
| `steel` | `#5c6c7a` | `专用色，参照下文` |
| `stone` | `#7c8c9a` | `专用色，参照下文` |
| `muted` | `#a8b3bc` | `次要信息` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-dark-muted` | `#a8b3bc` | `对应背景上的前景色` |

> 来源页面：mongodb.com/（首页），/products/platform/atlas-database（Atlas产品页），/products/self-managed/community-edition，learn.mongodb.com/（MongoDB大学），/solutions/use-cases/artificial-intelligence（AI场景），/pricing（3级对比）。六个页面的令牌覆盖完全一致。

### 品牌与强调色
- **MongoDB绿**（{colors.brand-green}）：品牌最显著的识别信号——明亮的胶囊型CTA颜色
- **深绿**（{colors.brand-green-dark}）：行内链接颜色，次级绿色
- **中绿**（{colors.brand-green-mid}）：中频绿色，用于氛围色调
- **浅绿**（{colors.brand-green-soft}）：淡薄荷色背景色调，用于成功徽章和推荐定价层级
- **品牌青深**（{colors.brand-teal-deep}）：深海军青色，用于首屏带和页脚
- **品牌青**（{colors.brand-teal}）：中频青色
- **品牌青中**（{colors.brand-teal-mid}）：较浅的青色，用于首屏平台卡片

### 类别强调色（课程标签）
- **强调紫**（{colors.accent-purple}）：用于“数据库与安全”课程标签
- **强调橙**（{colors.accent-orange}）：用于“搜索”课程标签
- **强调粉**（{colors.accent-pink}）：课程标签变体
- **强调蓝**（{colors.accent-blue}）：用于atlas/云相关主题的课程标签变体

### 界面底色
- **画布白色** ({colors.canvas}): 页面背景和主卡片底色
- **画布深色**（{colors.canvas-dark}）：代码块背景，深色原型画布
- **界面底色** ({colors.surface}): 轻微的区域背景、搜索胶囊的默认状态
- **界面底色浅** ({colors.surface-soft}): 更安静的区域分隔
- **表面特征** ({colors.surface-feature}): 浅薄荷色背景用于主打定价层级
- **细线** ({colors.hairline}): 1px 边框和主要分隔线
- **Hairline Soft** ({colors.hairline-soft}): 更安静的分隔线
- **细线强** ({colors.hairline-strong}): 输入框中更强的 1px 边框
- **细线深色** ({colors.hairline-dark}): 深色背景上的边框

### 文字
- **墨色** ({colors.ink}): 主标题和正文文字（深海军绿）
- **Charcoal** ({colors.charcoal}): 正文强调色
- **Slate** ({colors.slate}): 次级文本
- **Steel** ({colors.steel}): 三级文本、标题说明
- **Stone** ({colors.stone}): 淡化标签
- **Muted** ({colors.muted}): 禁用状态、占位符文本
- **深色背景上** ({colors.on-dark}): 白色文字在深色背景上
- **On Dark Muted** ({colors.on-dark-muted}): 透明度降低的白色

### 语义色
- **警告背景** ({colors.semantic-warning-bg}): 浅黄色提示背景
- **警告文字** ({colors.semantic-warning-text}): 警告状态的文案颜色

## 字体排版

> **中文导读**　标题样张使用 `Euclid Circular A`，字号 `72px`，字重 `500`，行高 `1.1`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `hero-display` | `Euclid Circular A` | `72px` | `500` | `1.1` | `-1.5px` |
| `display-lg` | `Euclid Circular A` | `56px` | `500` | `1.15` | `-1px` |
| `heading-1` | `Euclid Circular A` | `48px` | `500` | `1.2` | `-0.5px` |
| `heading-2` | `Euclid Circular A` | `36px` | `500` | `1.25` | `-0.5px` |
| `heading-3` | `Euclid Circular A` | `28px` | `500` | `1.3` | `未指定` |
| `heading-4` | `Euclid Circular A` | `22px` | `500` | `1.35` | `未指定` |
| `heading-5` | `Euclid Circular A` | `18px` | `600` | `1.4` | `未指定` |
| `subtitle` | `Euclid Circular A` | `18px` | `400` | `1.5` | `未指定` |
| `body-md` | `Euclid Circular A` | `16px` | `400` | `1.55` | `未指定` |
| `body-md-medium` | `Euclid Circular A` | `16px` | `500` | `1.55` | `未指定` |
| `body-sm` | `Euclid Circular A` | `14px` | `400` | `1.5` | `未指定` |
| `body-sm-medium` | `Euclid Circular A` | `14px` | `500` | `1.5` | `未指定` |
| `caption` | `Euclid Circular A` | `13px` | `400` | `1.4` | `未指定` |
| `caption-bold` | `Euclid Circular A` | `13px` | `600` | `1.4` | `未指定` |
| `micro` | `Euclid Circular A` | `12px` | `500` | `1.4` | `未指定` |
| `micro-uppercase` | `Euclid Circular A` | `11px` | `600` | `1.4` | `1px` |
| `button-md` | `Euclid Circular A` | `14px` | `600` | `1.3` | `未指定` |
| `code-md` | `Source Code Pro` | `14px` | `400` | `1.55` | `未指定` |

### 字体族
**Euclid 圆形 A** (主色): MongoDB 的几何无衬线字体。备用字体: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif。
**Source Code Pro** (代码): 用于代码示例的等宽字体。备用字体: 'SF Mono', Menlo, Consolas, monospace。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.hero-display}` | 72px | 500 | 1.10 | -1.5px | 首屏（“一个数据平台”） |
| `{typography.display-lg}` | 56px | 500 | 1.15 | -1px | 主要部分标题 |
| `{typography.heading-1}` | 48px | 500 | 1.20 | -0.5px | 页面级标题 |
| `{typography.heading-2}` | 36px | 500 | 1.25 | -0.5px | 子部分标题 |
| `{typography.heading-3}` | 28px | 500 | 1.30 | 0 | 卡片标题 |
| `{typography.heading-4}` | 22px | 500 | 1.35 | 0 | 特性卡片标题 |
| `{typography.heading-5}` | 18px | 600 | 1.40 | 0 | 较小卡片标题、常见问题提问 |
| `{typography.subtitle}` | 18px | 400 | 1.50 | 0 | 首屏副标题，引言正文 |
| `{typography.body-md}` | 16px | 400 | 1.55 | 0 | 主要正文内容 |
| `{typography.body-sm}` | 14px | 400 | 1.50 | 0 | 次级正文，表格单元格 |
| `{typography.body-sm-medium}` | 14px | 500 | 1.50 | 0 | 激活的侧边栏、按钮标签 |
| `{typography.caption-bold}` | 13px | 600 | 1.40 | 0 | 标签标签 |
| `{typography.micro-uppercase}` | 11px | 600 | 1.40 | 1px | 首屏主视觉的标题栏，课程分类标签 |
| `{typography.button-md}` | 14px | 600 | 1.30 | 0 | 胶囊按钮的标签文字 |
| `{typography.code-md}` | 14px | 400 | 1.55 | 0 | 代码示意图 |

### 排版原则
- 首屏主视觉（1.10）在 72px 屏幕上采用紧凑布局
- 在 -1.5px 到 -0.5px 的显示尺寸上采用负字距
- 600 字重专用于按钮及小型强调（FAQ标题、徽章）
- 技术文档正文采用宽松行高（1.55），以提升可读性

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
| `section-lg` | `96px` |
| `hero` | `120px` |

### 间距系统
- **基础单位**：4px（8px 主要增量）
- **令牌**: `{spacing.xxs}` (4px) 至 `{spacing.hero}` (120px)
- **节段节奏**: 营销页面使用 `{spacing.section-lg}` (96px); 价格部分收紧至 `{spacing.section}` (64px)

### 网格与容器
- 1280px 最大宽度，搭配 32px 栏间距
- 价格：3 级别卡片行，下方为紧凑的特性对比表格
- 学习目录：3 以上课程卡片网格，4 以上认证卡片网格
- AI 使用场景：2 列布局的首屏主视觉，搭配氛围感插画

### 空白空间设计哲学
营销界面提供充足的内容留白——`{spacing.hero}` (120px) 首屏边距，用于深青色条带。定价/了解页面则大幅收紧。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0（扁平）| 无阴影；`{colors.hairline}` 边框 | 默认卡片、表格行 |
| 1（轻微）| `rgba(0, 30, 43, 0.04) 0px 1px 2px 0px` | 悬停时抬升的卡片 |
| 2 (卡片) | `rgba(0, 30, 43, 0.08) 0px 4px 12px 0px` | 特性卡片 |
| 3 (mockup) | `rgba(0, 30, 43, 0.12) 0px 12px 24px -4px` | 代码 mockup 覆盖首屏主视觉 |
| 4 (modal) | `rgba(0, 30, 43, 0.16) 0px 16px 48px -8px` | 弹窗、下拉菜单 |

### 装饰性深度
- 深青色首屏条带呈现氛围渐变深度
- 首屏代码示例卡片采用 canvas-dark 背景色，具备终端风格
- 浅薄荷色定价-功能层级使用品牌色调阴影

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
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 4px | 课程分类标签 |
| `{rounded.sm}` | 6px | 类型徽章、代码标签 |
| `{rounded.md}` | 8px | 输入框、搜索胶囊、代码块 |
| `{rounded.lg}` | 12px | 卡片、定价层级、课程卡片 |
| `{rounded.xl}` | 16px | 更大的功能面板 |
| `{rounded.xxl}` | 24px | 精选产品展示 |
| `{rounded.full}` | 9999px | 所有按钮、状态徽章 |

### 摄影几何
- 首屏主视觉插图置于全屏深色背景上
- 课程卡片缩略图使用 `{rounded.lg}` 圆角
- 客户Logo墙：字标高度保持一致 60–80px

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“查询文档集合”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.brand-green} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 10px 22px` |
| `button-primary-pressed` | `背景色 {colors.primary-pressed} · 文字色 {colors.on-primary}` |
| `button-primary-disabled` | `背景色 {colors.hairline} · 文字色 {colors.muted}` |
| `button-secondary` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 10px 22px · 边框 1px solid {colors.hairline-strong}` |
| `button-on-dark` | `背景色 {colors.brand-green} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 10px 22px` |
| `button-secondary-on-dark` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 10px 22px · 边框 1px solid {colors.hairline-dark}` |
| `button-ghost` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 8px 12px` |
| `button-link` | `背景色 transparent · 文字色 {colors.brand-green-dark} · 排版 {typography.body-sm-medium} · 内边距 0` |
| `card-base` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline}` |
| `card-feature` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 1px solid {colors.hairline}` |
| `card-product-deploy` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 1px solid {colors.hairline}` |
| `card-feature-dark` | `背景色 {colors.brand-teal-deep} · 文字色 {colors.on-dark} · 圆角 {rounded.lg} · 内边距 {spacing.xxl}` |
| `card-course` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline}` |
| `card-cert` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline}` |
| `pricing-card` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 1px solid {colors.hairline}` |
| `pricing-card-featured` | `背景色 {colors.surface-feature} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 2px solid {colors.brand-green}` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md} · 边框 1px solid {colors.hairline-strong} · 高度 44px` |
| `text-input-focused` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框 2px solid {colors.brand-green-dark}` |
| `search-pill` | `背景色 {colors.surface} · 文字色 {colors.steel} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md} · 高度 44px · 边框 1px solid {colors.hairline-strong}` |
| `search-pill-large` | `背景色 {colors.canvas} · 文字色 {colors.steel} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.md} · 高度 56px · 边框 1px solid {colors.hairline-strong}` |
| `pill-tab` | `背景色 transparent · 文字色 {colors.steel} · 排版 {typography.body-sm-medium} · 圆角 {rounded.full} · 内边距 {spacing.xs} {spacing.md} · 边框 1px solid {colors.hairline}` |
| `pill-tab-active` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 圆角 {rounded.full} · 边框 1px solid {colors.ink}` |
| `segmented-tab` | `背景色 transparent · 文字色 {colors.steel} · 排版 {typography.body-sm-medium} · 内边距 {spacing.sm} {spacing.md} · 边框 0 0 2px transparent solid` |
| `segmented-tab-active` | `背景色 transparent · 文字色 {colors.brand-green-dark} · 排版 {typography.body-sm-medium} · 边框 0 0 2px {colors.brand-green-dark} solid` |
| `badge-green` | `背景色 {colors.brand-green} · 文字色 {colors.on-primary} · 排版 {typography.caption-bold} · 圆角 {rounded.sm} · 内边距 2px 8px` |
| `badge-green-soft` | `背景色 {colors.brand-green-soft} · 文字色 {colors.brand-green-dark} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `badge-purple` | `背景色 {colors.accent-purple} · 文字色 {colors.on-dark} · 排版 {typography.caption-bold} · 圆角 {rounded.sm} · 内边距 2px 8px` |
| `badge-orange` | `背景色 {colors.accent-orange} · 文字色 {colors.on-dark} · 排版 {typography.caption-bold} · 圆角 {rounded.sm} · 内边距 2px 8px` |
| `badge-popular` | `背景色 {colors.brand-teal-deep} · 文字色 {colors.brand-green} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `promo-banner` | `背景色 {colors.brand-teal-deep} · 文字色 {colors.on-dark} · 排版 {typography.body-sm-medium} · 内边距 {spacing.sm} {spacing.md}` |
| `hero-band-dark` | `背景色 {colors.brand-teal-deep} · 文字色 {colors.on-dark} · 圆角 0 · 内边距 {spacing.hero}` |
| `hero-platform-card` | `背景色 {colors.brand-teal-mid} · 文字色 {colors.on-dark} · 圆角 {rounded.xl} · 内边距 {spacing.xxl}` |
| `cta-banner-dark` | `背景色 {colors.brand-teal-deep} · 文字色 {colors.on-dark} · 圆角 {rounded.lg} · 内边距 {spacing.section}` |
| `code-block` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 排版 {typography.code-md} · 圆角 {rounded.md} · 内边距 {spacing.md}` |
| `code-mockup-card` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `comparison-table` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.md} · 边框 1px solid {colors.hairline}` |
| `comparison-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 内边距 {spacing.md} {spacing.lg} · 边框 0 0 1px {colors.hairline-soft} solid` |
| `service-tile` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline}` |
| `why-card` | `背景色 {colors.surface} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `customer-testimonial-card` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 1px solid {colors.hairline}` |
| `logo-wall-item` | `背景色 transparent · 文字色 {colors.steel} · 排版 {typography.body-md-medium} · 内边距 {spacing.lg}` |
| `faq-accordion-item` | `背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.xl} · 边框 0 0 1px {colors.hairline} solid` |
| `footer-region` | `背景色 {colors.brand-teal-deep} · 文字色 {colors.on-dark} · 排版 {typography.body-sm} · 内边距 {spacing.section} {spacing.xxl}` |
| `footer-link` | `背景色 transparent · 文字色 {colors.on-dark-muted} · 排版 {typography.body-sm} · 内边距 {spacing.xxs} 0` |

> 根据无悬停政策，悬停状态未作文档。仅保留默认和按下/激活状态。

### 按钮

**`button-primary`** — 明亮的 MongoDB 绿色胶囊型主操作按钮，为主要行动元素。
- 背景 `{colors.brand-green}`，文字 `{colors.on-primary}`（深海军蓝），字体 `{typography.button-md}`，内边距 `10px 22px`，圆角 `{rounded.full}`。
- 按下状态 `button-primary-pressed` 变为 `{colors.primary-pressed}`。
- 禁用状态 `button-primary-disabled` 使用 `{colors.hairline}` 背景。

**`button-secondary`** — 轮廓线胶囊按钮用于次要操作
- 背景透明，文字 `{colors.ink}`，边框 `1px solid {colors.hairline-strong}`，字体 `{typography.button-md}`，内边距 `10px 22px`，圆角 `{rounded.full}`。

**`button-on-dark`** — 深绿色胶囊按钮在深色首屏带状背景上。
- 背景 `{colors.brand-green}`，文字 `{colors.on-primary}`，字体 `{typography.button-md}`，内边距 `10px 22px`，圆角 `{rounded.full}`。

**`button-secondary-on-dark`** — 在深色背景上带描边的胶囊按钮。
- 背景透明，文字 `{colors.on-dark}`，边框 `1px solid {colors.hairline-dark}`，字体 `{typography.button-md}`，内边距 `10px 22px`，圆角 `{rounded.full}`。

**`button-ghost`** — 更安静的矩形透明按钮。
- 背景透明，文字 `{colors.ink}`，字体 `{typography.button-md}`，内边距 `8px 12px`，圆角 `{rounded.md}`。

**`button-link`** — 行内绿色文字链接。
- 背景透明，文字 `{colors.brand-green-dark}`，字体 `{typography.body-sm-medium}`，内边距 `0`。

### 卡片与容器

**`card-base`** — 标准内容卡片。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xl}`，边框 `1px solid {colors.hairline}`。

**`card-feature`** — 特性卡片，内边距更大。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`，边框 `1px solid {colors.hairline}`。

**`card-product-deploy`** — 产品部署卡片（“MongoDB Atlas / Community”）。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`，边框 `1px solid {colors.hairline}`。

**`card-feature-dark`** — 深青色特性卡片在首屏带状背景上。
- 背景 `{colors.brand-teal-deep}`，文字 `{colors.on-dark}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`。

**`card-course`** — MongoDB University 课程卡片。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xl}`，边框 `1px solid {colors.hairline}`。
- 顶部：彩色分类标签。下方：标题 `{typography.heading-5}`，描述 `{typography.body-sm}`，“开始 →” 链接。

**`card-cert`** — 证书卡片。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xl}`，边框 `1px solid {colors.hairline}`。

**`pricing-card`** — 标准定价层级卡片。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`，边框 `1px solid {colors.hairline}`。

**`pricing-card-featured`** — 推荐定价层级（Flex 层级，mint 背景 + 绿色边框）。
- 背景 `{colors.surface-feature}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`，边框 `2px solid {colors.brand-green}`。

### 输入与表单

**`text-input`** — 标准文本输入框。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，边框 `1px solid {colors.hairline-strong}`，圆角 `{rounded.md}`，内边距 `{spacing.sm} {spacing.md}`，高度 44px。

**`text-input-focused`** — 已激活状态。
- 边框切换为 `2px solid {colors.brand-green-dark}`。

**`search-pill`** — 标准 44px 搜索栏。
- 背景 `{colors.surface}`，文字 `{colors.steel}`，字体 `{typography.body-md}`，圆角 `{rounded.md}`，高度 44px，边框 `1px solid {colors.hairline-strong}`。

**`search-pill-large`** — 大尺寸 56px 搜索栏（MongoDB University 目录顶部）。
- 背景 `{colors.canvas}`，文字 `{colors.steel}`，字体 `{typography.body-md}`，圆角 `{rounded.md}`，高度 56px，边框 `1px solid {colors.hairline-strong}`。

### 选项卡

**`pill-tab`** + **`pill-tab-active`** — 胶囊式标签导航（定价区域顶部：“MongoDB Atlas / Enterprise Advanced”）。
- 未激活状态：文字 `{colors.steel}`，边框 `1px solid {colors.hairline}`，内边距 `{spacing.xs} {spacing.md}`，圆角 `{rounded.full}`。
- 激活状态：背景 `{colors.ink}`，文字 `{colors.on-dark}`。

**`segmented-tab`** + **`segmented-tab-active`** — 下划线式标签导航。
- 未激活状态：文字 `{colors.steel}`，无边框。激活状态：文字 `{colors.brand-green-dark}`，底部边框为 2px，颜色 `{colors.brand-green-dark}`。

### 标签与状态

**`badge-green`** — 新产品亮点的亮绿色徽章。
- 背景 `{colors.brand-green}`，文字 `{colors.on-primary}`，字体 `{typography.caption-bold}`，圆角 `{rounded.sm}`，内边距 `2px 8px`。

**`badge-green-soft`** — 浅 mint 胶囊状标签，用于表示成功/免费标识。
- 背景 `{colors.brand-green-soft}`，文字 `{colors.brand-green-dark}`，字体 `{typography.caption-bold}`，圆角 `{rounded.full}`，内边距 `4px 10px`。

**`badge-purple`** — 紫色课程分类标签。
- 背景 `{colors.accent-purple}`，文字 `{colors.on-dark}`，字体 `{typography.caption-bold}`，圆角 `{rounded.sm}`，内边距 `2px 8px`。

**`badge-orange`** — 橙色课程分类标签。
- 背景 `{colors.accent-orange}`，文字 `{colors.on-dark}`，字体 `{typography.caption-bold}`，圆角 `{rounded.sm}`，内边距 `2px 8px`。

**`badge-popular`** — “最受欢迎”层级指示器（深青色胶囊形，绿色文字）。
- 背景 `{colors.brand-teal-deep}`，文字 `{colors.brand-green}`，字型 `{typography.caption-bold}`，圆角 `{rounded.full}`，内边距 `4px 10px`。

**`promo-banner`** — 深青色固定促销条，位于顶部导航条上方。
- 背景 `{colors.brand-teal-deep}`，文字 `{colors.on-dark}`，字型 `{typography.body-sm-medium}`，内边距 `{spacing.sm} {spacing.md}`。

### 代码

**`code-block`** — 代码容器。
- 背景 `{colors.canvas-dark}`，文字 `{colors.on-dark}`，字型 `{typography.code-md}`，圆角 `{rounded.md}`，内边距 `{spacing.md}`。

**`code-mockup-card`** — 首屏带中嵌入的代码预览。
- 背景 `{colors.canvas-dark}`，文字 `{colors.on-dark}`，圆角 `{rounded.lg}`，内边距 `{spacing.lg}`。包含终端风格代码片段。

### 表格

**`comparison-table`** — 价格功能对比表格。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-sm}`，圆角 `{rounded.md}`，边框 `1px solid {colors.hairline}`。

**`comparison-row`** — 单个功能行。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.md} {spacing.lg}`，底部边框 `1px solid {colors.hairline-soft}`。

### 文档组件

**`service-tile`** — “自定义部署”6列网格中的卡片。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xl}`，边框 `1px solid {colors.hairline}`。

**`why-card`** — “被开发者喜爱”功能卡片。
- 背景 `{colors.surface}`，圆角 `{rounded.lg}`，内边距 `{spacing.xl}`。

**`customer-testimonial-card`** — 客户评价卡片。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`，边框 `1px solid {colors.hairline}`。

**`logo-wall-item`** — 客户Logo文字标识单元格。
- 背景透明，文字 `{colors.steel}`，字体 `{typography.body-md-medium}`，内边距 `{spacing.lg}`

**`faq-accordion-item`** — 常见问题面板。
- 背景 `{colors.canvas}`，圆角 `{rounded.md}`，内边距 `{spacing.xl}`，底部边框 `1px solid {colors.hairline}`。

### 导航

**顶部导航（营销）** — 固定白色栏。
- 背景 `{colors.canvas}`，高度 ~64px，底部边框 `1px solid {colors.hairline}`
- 左侧：MongoDB 叶形 logo + “解决方案 / 资源 / 公司 / 价格”链接。
- 右侧：“登录”链接 + 明亮绿色胶囊形“免费试用”主操作按钮。

### 标志性组件

**`hero-band-dark`** — 深青色首屏主视觉带嵌入代码示意图。
- 背景 `{colors.brand-teal-deep}`，文字 `{colors.on-dark}`，内边距 `{spacing.hero}`。
- 布局：居中主标题 `{typography.hero-display}`，副标题，按钮行，`code-mockup-card` 位于下方。

**`hero-platform-card`** — 浅青色平台展示卡片置于深色首屏背景上。
- 背景 `{colors.brand-teal-mid}`，文字 `{colors.on-dark}`，圆角 `{rounded.xl}`，内边距 `{spacing.xxl}`。

**`cta-banner-dark`** — 特性页面底部的深色 CTA 广告栏。
- 背景 `{colors.brand-teal-deep}`，文字 `{colors.on-dark}`，圆角 `{rounded.lg}`，内边距 `{spacing.section}`。

**`footer-region`** — 深青色多列页脚。
- 背景 `{colors.brand-teal-deep}`，内边距 `{spacing.section} {spacing.xxl}`。
- 6 列链接网格。
- 小节标题使用 `{typography.body-sm-medium}` `{colors.on-dark}`。

**`footer-link`** — 个体页脚链接
- 背景透明，文字 `{colors.on-dark-muted}`，字体 `{typography.body-sm}`，内边距 `{spacing.xxs} 0`。

## 设计建议与禁忌

> **中文导读**　应用到数据库服务时，保持“深海蓝荧绿技术风”的视觉层次。用于生活杂志前，先复核信息密度与主操作的可见性。

### 做
- 所有主操作按钮使用 `{colors.brand-green}`（明亮的 MongoDB 绿色）
- 将深青色首屏主视觉与明亮绿色 CTA 胶囊按钮搭配
- 将 `{rounded.full}` 应用于所有按钮、所有状态徽章
- 一致地将 `{rounded.lg}`（12px）应用于卡片
- 仅在课程标签中使用类别强调色（紫色、橙色、绿色、青色）
- 所有 UI 表面统一使用 Euclid Circular A 字体
- 产品展示使用带有终端风格内容的代码示例卡片

### 不做
- 不要在正文或大面积区域使用亮绿色
- 不得引入除品牌绿色和类别编码色系之外的额外强调色
- 不对按钮圆角进行软化；胶囊形是品牌标志性设计
- 不得用白色首屏带替代深青色首屏带
- 不要在平铺文档卡片上使用厚重阴影；阴影效果仅用于代码示例
- 不使用 Source Code Pro 作为正文文本

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点
| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端（小屏） | < 480px | 单列布局。首屏区 36px。定价 1-列。课程目录 1-列。|
| 移动端（大屏） | 480 – 767px | 课程卡片 2-列。首屏区 48px。|
| 平板 | 768 – 1023px | 2 列功能网格。首屏区 56px。|
| 台式机 | 1024 – 1279px | 3 级别定价卡片行。3 门课程目录。首屏主视觉 64px |
| 宽屏台式机 | ≥ 1280px | 全屏 72px 首屏展示。|

### 触摸目标
- 胶囊按钮的实际高度为 40–44px
- 表单输入框的高度为 44px
- 大型搜索胶囊按钮高度为 56px
- 胶囊标签在移动端的切换高度为 ~32px → 44px

### 压缩策略
- **促销横幅** 保持全宽；在 < 480px 时截断
- **顶部导航** 在低于 1024px 时收起为汉堡菜单
- **首屏带状区域**：移动端代码示例卡片移至文本下方
- **定价层级**：3 列 → 2 列平板 → 1 列移动端
- **课程目录**：3 门以上 → 2 门以上平板 → 1 门以上移动端
- **首屏字体**：72px → 56px → 48px → 36px
- **页脚**：6列桌面 → 3列平板 → 折叠式移动端

### 图片行为
- 环境氛围AI图像采用 16:9 比例并全屏扩展
- 代码示例卡片内容在断点之间保持可读性
- 客户Logo墙：文字标志高度保持一致的 60–80px

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件
2. 直接引用组件名称和令牌
3. 编辑后运行 `npx @google/design.md lint DESIGN.md`
4. 新增变体作为独立的 `components:` 条目
5. 正文默认使用 `{typography.body-md}`
6. 主操作按钮保持 `{colors.brand-green}` 作为所有界面的主CTA
7. 按钮始终为胶囊形（`{rounded.full}`）
8. 深青色首屏主视觉边框框住主CTA

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- 深色模式下除首屏主视觉外的画布/界面底色具体数值未明确呈现
- 动画/过渡时长未提取；建议使用 150–200ms ease
- 表单验证成功状态未明确体现
- 课程卡片类别颜色映射基于观察结果

## 设计词元原值

```yaml
---
version: alpha
name: MongoDB-design-analysis
description: MongoDB carries a strong dual-mode visual identity — dark deep-teal hero bands with bright MongoDB green ({colors.brand-green}) CTAs paired with stark white documentation surfaces. The signature green pill button is unmistakable across product, pricing, learning, and AI use-case surfaces. The system uses Euclid Circular A as its display face, anchors a 3-tier pricing comparison (Free / Flex / Dedicated), and presents extensive course catalogs in card grids with colored category tags. Coverage spans homepage, Atlas product page, Community Edition, MongoDB University, AI use cases, and pricing.

colors:
  primary: "#00ed64"
  primary-deep: "#00b545"
  primary-pressed: "#008c34"
  on-primary: "#001e2b"
  brand-green: "#00ed64"
  brand-green-dark: "#00684a"
  brand-green-mid: "#00a35c"
  brand-green-soft: "#c3f0d2"
  brand-teal-deep: "#001e2b"
  brand-teal: "#003d4f"
  brand-teal-mid: "#00684a"
  accent-purple: "#7b3ff2"
  accent-orange: "#fa6e39"
  accent-pink: "#f06bb8"
  accent-blue: "#3d4f9f"
  semantic-warning-bg: "#fff8e0"
  semantic-warning-text: "#946f3f"
  canvas: "#ffffff"
  canvas-dark: "#001e2b"
  surface: "#f9fbfa"
  surface-soft: "#f4f7f6"
  surface-feature: "#e3fcef"
  hairline: "#e1e5e8"
  hairline-soft: "#eceff1"
  hairline-strong: "#c1ccd6"
  hairline-dark: "#1c2d38"
  ink: "#001e2b"
  charcoal: "#1c2d38"
  slate: "#3d4f5b"
  steel: "#5c6c7a"
  stone: "#7c8c9a"
  muted: "#a8b3bc"
  on-dark: "#ffffff"
  on-dark-muted: "#a8b3bc"

typography:
  hero-display:
    fontFamily: Euclid Circular A
    fontSize: 72px
    fontWeight: 500
    lineHeight: 1.10
    letterSpacing: -1.5px
  display-lg:
    fontFamily: Euclid Circular A
    fontSize: 56px
    fontWeight: 500
    lineHeight: 1.15
    letterSpacing: -1px
  heading-1:
    fontFamily: Euclid Circular A
    fontSize: 48px
    fontWeight: 500
    lineHeight: 1.20
    letterSpacing: -0.5px
  heading-2:
    fontFamily: Euclid Circular A
    fontSize: 36px
    fontWeight: 500
    lineHeight: 1.25
    letterSpacing: -0.5px
  heading-3:
    fontFamily: Euclid Circular A
    fontSize: 28px
    fontWeight: 500
    lineHeight: 1.30
  heading-4:
    fontFamily: Euclid Circular A
    fontSize: 22px
    fontWeight: 500
    lineHeight: 1.35
  heading-5:
    fontFamily: Euclid Circular A
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.40
  subtitle:
    fontFamily: Euclid Circular A
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.50
  body-md:
    fontFamily: Euclid Circular A
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.55
  body-md-medium:
    fontFamily: Euclid Circular A
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.55
  body-sm:
    fontFamily: Euclid Circular A
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.50
  body-sm-medium:
    fontFamily: Euclid Circular A
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.50
  caption:
    fontFamily: Euclid Circular A
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.40
  caption-bold:
    fontFamily: Euclid Circular A
    fontSize: 13px
    fontWeight: 600
    lineHeight: 1.40
  micro:
    fontFamily: Euclid Circular A
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.40
  micro-uppercase:
    fontFamily: Euclid Circular A
    fontSize: 11px
    fontWeight: 600
    lineHeight: 1.40
    letterSpacing: 1px
  button-md:
    fontFamily: Euclid Circular A
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.30
  code-md:
    fontFamily: Source Code Pro
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.55

rounded:
  xs: 4px
  sm: 6px
  md: 8px
  lg: 12px
  xl: 16px
  xxl: 24px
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
  section-lg: 96px
  hero: 120px

components:
  button-primary:
    backgroundColor: "{colors.brand-green}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "10px 22px"
  button-primary-pressed:
    backgroundColor: "{colors.primary-pressed}"
    textColor: "{colors.on-primary}"
  button-primary-disabled:
    backgroundColor: "{colors.hairline}"
    textColor: "{colors.muted}"
  button-secondary:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "10px 22px"
    border: "1px solid {colors.hairline-strong}"
  button-on-dark:
    backgroundColor: "{colors.brand-green}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "10px 22px"
  button-secondary-on-dark:
    backgroundColor: "transparent"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "10px 22px"
    border: "1px solid {colors.hairline-dark}"
  button-ghost:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: "8px 12px"
  button-link:
    backgroundColor: "transparent"
    textColor: "{colors.brand-green-dark}"
    typography: "{typography.body-sm-medium}"
    padding: "0"
  card-base:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
    border: "1px solid {colors.hairline}"
  card-feature:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    border: "1px solid {colors.hairline}"
  card-product-deploy:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    border: "1px solid {colors.hairline}"
  card-feature-dark:
    backgroundColor: "{colors.brand-teal-deep}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
  card-course:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
    border: "1px solid {colors.hairline}"
  card-cert:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
    border: "1px solid {colors.hairline}"
  pricing-card:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    border: "1px solid {colors.hairline}"
  pricing-card-featured:
    backgroundColor: "{colors.surface-feature}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    border: "2px solid {colors.brand-green}"
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm} {spacing.md}"
    border: "1px solid {colors.hairline-strong}"
    height: 44px
  text-input-focused:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    border: "2px solid {colors.brand-green-dark}"
  search-pill:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.steel}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm} {spacing.md}"
    height: 44px
    border: "1px solid {colors.hairline-strong}"
  search-pill-large:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.steel}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.md}"
    height: 56px
    border: "1px solid {colors.hairline-strong}"
  pill-tab:
    backgroundColor: "transparent"
    textColor: "{colors.steel}"
    typography: "{typography.body-sm-medium}"
    rounded: "{rounded.full}"
    padding: "{spacing.xs} {spacing.md}"
    border: "1px solid {colors.hairline}"
  pill-tab-active:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.full}"
    border: "1px solid {colors.ink}"
  segmented-tab:
    backgroundColor: "transparent"
    textColor: "{colors.steel}"
    typography: "{typography.body-sm-medium}"
    padding: "{spacing.sm} {spacing.md}"
    border: "0 0 2px transparent solid"
  segmented-tab-active:
    backgroundColor: "transparent"
    textColor: "{colors.brand-green-dark}"
    typography: "{typography.body-sm-medium}"
    border: "0 0 2px {colors.brand-green-dark} solid"
  badge-green:
    backgroundColor: "{colors.brand-green}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.sm}"
    padding: "2px 8px"
  badge-green-soft:
    backgroundColor: "{colors.brand-green-soft}"
    textColor: "{colors.brand-green-dark}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  badge-purple:
    backgroundColor: "{colors.accent-purple}"
    textColor: "{colors.on-dark}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.sm}"
    padding: "2px 8px"
  badge-orange:
    backgroundColor: "{colors.accent-orange}"
    textColor: "{colors.on-dark}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.sm}"
    padding: "2px 8px"
  badge-popular:
    backgroundColor: "{colors.brand-teal-deep}"
    textColor: "{colors.brand-green}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  promo-banner:
    backgroundColor: "{colors.brand-teal-deep}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm-medium}"
    padding: "{spacing.sm} {spacing.md}"
  hero-band-dark:
    backgroundColor: "{colors.brand-teal-deep}"
    textColor: "{colors.on-dark}"
    rounded: "0"
    padding: "{spacing.hero}"
  hero-platform-card:
    backgroundColor: "{colors.brand-teal-mid}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xxl}"
  cta-banner-dark:
    backgroundColor: "{colors.brand-teal-deep}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.lg}"
    padding: "{spacing.section}"
  code-block:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.code-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.md}"
  code-mockup-card:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  comparison-table:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
    border: "1px solid {colors.hairline}"
  comparison-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    padding: "{spacing.md} {spacing.lg}"
    border: "0 0 1px {colors.hairline-soft} solid"
  service-tile:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
    border: "1px solid {colors.hairline}"
  why-card:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  customer-testimonial-card:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    border: "1px solid {colors.hairline}"
  logo-wall-item:
    backgroundColor: "transparent"
    textColor: "{colors.steel}"
    typography: "{typography.body-md-medium}"
    padding: "{spacing.lg}"
  faq-accordion-item:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
    border: "0 0 1px {colors.hairline} solid"
  footer-region:
    backgroundColor: "{colors.brand-teal-deep}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm}"
    padding: "{spacing.section} {spacing.xxl}"
  footer-link:
    backgroundColor: "transparent"
    textColor: "{colors.on-dark-muted}"
    typography: "{typography.body-sm}"
    padding: "{spacing.xxs} 0"
---
```
