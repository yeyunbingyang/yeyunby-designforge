# Mintlify · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　绿色小标记提示当前章节。正文保持宽松留白，导航和示例代码各有独立边界。

Mintlify 位于精良营销展示与开发者级文档密度的交汇点。首页和初创企业页面以电影级的氛围主视觉开场——首页采用柔和的天空渐变背景并配以云朵插图，初创企业页面则使用深青绿到薄荷绿的渐变背景并搭配火箭发射场景，整体更像 SaaS 产品页的视觉风格，而非开发者工具。随后，深层界面（如定价对比页、实时文档页面）转为密集、信息量高的布局，其中 Inter 字体用于承载 14–16px 的正文内容，涵盖长篇段落、语法高亮的代码块，以及 3 列的文档网格。

品牌标志性的薄荷绿 ({colors.brand-green}) 稀少而果断地出现——在首屏“开始使用”胶囊按钮上，在列表中的绿色勾选图标、首页“精选”定价层级边框以及文档界面中的激活状态指示器上。黑色胶囊主按钮主导营销流程；在深色首屏带状区域中采用白色背景与深色背景的反差设计。Inter（正文、标题）与Geist Mono（代码块、行内引用、类型签名）的标志性搭配，强化了开发者工具的基因，无需引入第三种字体。

**关键特性：**
- 氛围渐变首屏带状区域（首页为天蓝色到米色；初创板块为青绿色到薄荷绿），提供电影级营销呈现
- 标志性的薄荷绿 ({colors.brand-green}) 仅用于强调型CTA、激活状态和功能确认
- 黑色胶囊主按钮 ({colors.primary} + `{rounded.full}`) 用于营销型CTA
- 所有UI文本使用Inter；代码块、行内代码及类型/属性签名使用Geist Mono
- 3-column 文档布局（侧边栏 / 正文 / 目录）搭配紧凑的 14px 正文字型，适用于长篇开发者阅读
- 严格控制的圆角层级：营销场景使用`{rounded.lg}`（12px），胶囊按钮使用`{rounded.full}`——无中间过渡的圆角软化
- 鲜明的用户评价卡片 (`{colors.testimonial-orange}`) 故意打破色彩节奏，以产生情感冲击

## 配色

> **中文导读**　先看主色 `#0a0a0a`，再对照以下色值在背景、文字和操作中的分工。`primary`（#0a0a0a）、`on-primary`（#ffffff）、`brand-green`（#00d4a4）、`brand-green-deep`（#00b48a）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#0a0a0a` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `brand-green` | `#00d4a4` | `品牌色` |
| `brand-green-deep` | `#00b48a` | `品牌色` |
| `brand-green-soft` | `#7cebcb` | `品牌色` |
| `brand-tag` | `#3772cf` | `品牌色` |
| `brand-warn` | `#c37d0d` | `品牌色` |
| `brand-annotate` | `#1ba673` | `品牌色` |
| `brand-error` | `#d45656` | `品牌色` |
| `brand-cursor` | `#888888` | `品牌色` |
| `hero-sky-from` | `#87a8c8` | `专用色，参照下文` |
| `hero-sky-to` | `#f5e9d8` | `专用色，参照下文` |
| `hero-dark-from` | `#1a3d4a` | `专用色，参照下文` |
| `hero-dark-to` | `#2d5a4f` | `专用色，参照下文` |
| `testimonial-orange` | `#f55a3c` | `专用色，参照下文` |
| `testimonial-orange-deep` | `#cc3a1f` | `专用色，参照下文` |
| `canvas` | `#ffffff` | `画布` |
| `canvas-dark` | `#0a0a0a` | `画布` |
| `surface` | `#f7f7f7` | `界面表面` |
| `surface-soft` | `#fafafa` | `界面表面` |
| `surface-code` | `#1c1c1e` | `界面表面` |
| `hairline` | `#e5e5e5` | `细边线` |
| `hairline-soft` | `#ededed` | `细边线` |
| `hairline-dark` | `#1f1f1f` | `细边线` |
| `ink` | `#0a0a0a` | `文字与图形` |
| `charcoal` | `#1c1c1e` | `专用色，参照下文` |
| `slate` | `#3a3a3c` | `专用色，参照下文` |
| `steel` | `#5a5a5c` | `专用色，参照下文` |
| `stone` | `#888888` | `专用色，参照下文` |
| `muted` | `#a8a8aa` | `次要信息` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-dark-muted` | `#b3b3b3` | `对应背景上的前景色` |

> 来源页面：mintlify.com/（首页），/startups（项目页），/pricing（对比页），/docs/components/tabs（实时文档）。四个页面的 Token 覆盖完全一致。

### 品牌与强调色
- **Mintlify Mint** ({colors.brand-green})：标志性强调色 — 用于首屏“立即开始”胶囊按钮，功能列表中的绿色勾选标记，特色定价层级边框强调色，侧边栏激活指示点。
- **Deep Mint** ({colors.brand-green-deep})：Mint 强调色的按下/激活变体。
- **Soft Mint** ({colors.brand-green-soft})：用于成功状态和确认界面的微妙背景渐变。
- **品牌标签** ({colors.brand-tag})：文档标签和参考色（用于 `<Tabs>` JSX 风格注释和代码标签芯片）。
- **品牌注释** ({colors.brand-annotate})：内联代码注释绿色（用于 twoslash 代码注释系统）。
- **品牌警告** ({colors.brand-warn})：代码警告高亮（已弃用，警示）。
- **品牌错误** ({colors.brand-error})：红色用于必填字段标签和错误高亮。
- **用户评价橙色** ({colors.testimonial-orange})：温暖的珊瑚橙色，用于“Cursor”用户评价卡片和暖色调提示界面。

### 界面底色
- **画布白色** ({colors.canvas})：主页面和卡片的背景色。
- **Canvas Dark** ({colors.canvas-dark}): 促销横幅，深色反转背景，代码编辑器容器。
- **Surface** ({colors.surface}): 轻微的区域背景，搜索胶囊的静止状态，代码内联背景，侧边栏激活状态。
- **Surface Soft** ({colors.surface-soft}): 更安静的区域背景和常见问题解答折叠面板。
- **Surface Code** ({colors.surface-code}): 深色代码块容器背景。
- **Hairline** ({colors.hairline}): 1px 边框和主要分隔线。
- **Hairline Soft** ({colors.hairline-soft}): 更安静的表格行分隔线和次要区域分隔。

### 首屏氛围
- **Hero Sky From / To** ({colors.hero-sky-from}, {colors.hero-sky-to}): 首页首屏从大气蓝到柔和米色的渐变。
- **Hero Dark From / To** ({colors.hero-dark-from}, {colors.hero-dark-to}): 起步页从深青到薄荷绿的渐变。

### 文字
- **Ink** ({colors.ink}): 主要标题和CTA文字。
- **Charcoal** ({colors.charcoal}): 正文内容，代码内联前景色。
- **Slate** ({colors.slate}): 次要文本和元数据。
- **Steel** ({colors.steel}): 三级文本，表格表头，侧边栏非激活项，页脚链接。
- **Stone** ({colors.stone}): 标注文字，twoslash光标颜色，弱化标签。
- **Muted** ({colors.muted}): 弱化标签和禁用文本。
- **On Dark** ({colors.on-dark}): 白色文字在深色背景上（首屏带状区域、代码块、促销横幅）。
- **深色柔和模式** ({colors.on-dark-muted}): 降低透明度的白色用于代码块标题和元数据在深色背景上。

### 语义色
- 错误色调源自 `{colors.brand-error}`，用于输入边框、必填字段标签和验证提示信息。

## 字体排版

> **中文导读**　标题样张使用 `Inter`，字号 `72px`，字重 `600`，行高 `1.05`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `hero-display` | `Inter` | `72px` | `600` | `1.05` | `-2px` |
| `display-lg` | `Inter` | `56px` | `600` | `1.1` | `-1.5px` |
| `heading-1` | `Inter` | `48px` | `600` | `1.1` | `-1px` |
| `heading-2` | `Inter` | `36px` | `600` | `1.2` | `-0.5px` |
| `heading-3` | `Inter` | `28px` | `600` | `1.25` | `未指定` |
| `heading-4` | `Inter` | `22px` | `600` | `1.3` | `未指定` |
| `heading-5` | `Inter` | `18px` | `600` | `1.4` | `未指定` |
| `subtitle` | `Inter` | `18px` | `400` | `1.5` | `未指定` |
| `body-md` | `Inter` | `16px` | `400` | `1.5` | `未指定` |
| `body-md-medium` | `Inter` | `16px` | `500` | `1.5` | `未指定` |
| `body-sm` | `Inter` | `14px` | `400` | `1.5` | `未指定` |
| `body-sm-medium` | `Inter` | `14px` | `500` | `1.5` | `未指定` |
| `caption` | `Inter` | `13px` | `400` | `1.4` | `未指定` |
| `caption-bold` | `Inter` | `13px` | `600` | `1.4` | `未指定` |
| `micro` | `Inter` | `12px` | `500` | `1.4` | `未指定` |
| `micro-uppercase` | `Inter` | `11px` | `600` | `1.4` | `0.5px` |
| `button-md` | `Inter` | `14px` | `500` | `1.3` | `未指定` |
| `code-md` | `Geist Mono` | `14px` | `400` | `1.5` | `未指定` |
| `code-sm` | `Geist Mono` | `13px` | `400` | `1.4` | `未指定` |
| `code-inline` | `Geist Mono` | `13px` | `500` | `1.3` | `未指定` |

### 字体族
**Inter** (主字体): 优化UI可读性的变体字体，应用于所有UI界面——正文、标题、导航、按钮标签、辅助文本。备用字体：-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif。

**Geist Mono** (代码): 用于代码块内部、行内代码引用、类型签名（例如 `string`, `number`, `boolean`）以及API文档中的属性名称的等宽字体。备用字体：'SF Mono', Menlo, Consolas, 'Geist Mono Fallback', monospace。

品牌不使用任一字体的斜体变体——强调通过字重（500/600）、颜色变化或背景高亮（在代码引用中）实现。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.hero-display}` | 72px | 600 | 1.05 | -2px | 营销首屏展示（“智能知识平台”） |
| `{typography.display-lg}` | 56px | 600 | 1.10 | -1.5px | 主要部分开头（“为智能时代而生”） |
| `{typography.heading-1}` | 48px | 600 | 1.10 | -1px | 页面级标题（“按您的需求定价”） |
| `{typography.heading-2}` | 36px | 600 | 1.20 | -0.5px | 小节标题（“申请加入Mintlify初创计划”） |
| `{typography.heading-3}` | 28px | 600 | 1.25 | 0 | 首屏子标题，"Tabs" 页面标题 |
| `{typography.heading-4}` | 22px | 600 | 1.30 | 0 | 卡片标题，较大的功能主标题 |
| `{typography.heading-5}` | 18px | 600 | 1.40 | 0 | 较小的功能主标题，FAQ 问题标题 |
| `{typography.subtitle}` | 18px | 400 | 1.50 | 0 | 首屏副标题，引言正文 |
| `{typography.body-md}` | 16px | 400 | 1.50 | 0 | 主要正文文本 |
| `{typography.body-md-medium}` | 16px | 500 | 1.50 | 0 | 正文强调 |
| `{typography.body-sm}` | 14px | 400 | 1.50 | 0 | 次要正文，表格单元格，导航 |
| `{typography.body-sm-medium}` | 14px | 500 | 1.50 | 0 | 激活的侧边栏导航，按钮标签，标签页标签 |
| `{typography.caption}` | 13px | 400 | 1.40 | 0 | 辅助文本，细小说明，代码块标题 |
| `{typography.caption-bold}` | 13px | 600 | 1.40 | 0 | 标签标签 |
| `{typography.micro}` | 12px | 500 | 1.40 | 0 | 底部微文本，标签芯片 |
| `{typography.micro-uppercase}` | 11px | 600 | 1.40 | 0.5px | 侧边栏部分标题，"REQUIRED" 标签 |
| `{typography.button-md}` | 14px | 500 | 1.30 | 0 | 胶囊按钮标签 |
| `{typography.code-md}` | 14px | 400 | 1.50 | 0 | 代码块内容 |
| `{typography.code-sm}` | 13px | 400 | 1.40 | 0 | 较小的代码，类型签名 |
| `{typography.code-inline}` | 13px | 500 | 1.30 | 0 | 正文中 inline `<Tabs>` 引用 |

### 排版原则
- **紧密的首屏行高** (1.05) 在 72px 首屏上创建杂志级的展示标题
- **负字距** 随尺寸反向递增 — 显示尺寸使用 -2px 到 -1.5px；较小标题则松弛至 0
- **文档级正文** (1.50 行高在 14–16px) 确保在密集的文档界面中长时间阅读的舒适性
- **Inter / Geist Mono 配对** — Inter 用于其他所有场景，Geist Mono 仅用于代码引用；两者之间的对比是品牌对开发者尊重的信号
- **大写微标签** 采用 +0.5px 字间距显示侧边栏部分标题和“REQUIRED”注释标签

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
- **设计令牌**：`{spacing.xxs}`（4px）· `{spacing.xs}`（8px）· `{spacing.sm}`（12px）· `{spacing.md}`（16px）· `{spacing.lg}`（20px）· `{spacing.xl}`（24px）· `{spacing.xxl}`（32px）· `{spacing.xxxl}`（40px）· `{spacing.section-sm}`（48px）· `{spacing.section}`（64px）· `{spacing.section-lg}`（96px）· `{spacing.hero}`（120px）
- **板块节奏**：营销页面在主要板块之间使用 `{spacing.section-lg}`（96px）；价格对比页收紧至 `{spacing.section}`（64px）；文档页面子部分之间采用 `{spacing.xxl}`（32px）
- **卡片内部内边距**：紧凑卡片使用标准 `{spacing.xl}`（24px）；价格卡片和功能面板使用 `{spacing.xxl}`（32px）；评测卡片向 `{spacing.section}`（64px）扩展以突出主视觉卡片的存在

### 网格与容器
- 营销页面采用最大宽度 1280px，栏间距为 32px
- 首屏区块和功能区块常采用 2 列布局（文本在左，插图/示意图在右）
- 价格页在桌面端以行形式渲染 3 级别卡片（FREE / Lift Off / Custom），下方再呈现一个完整的功能对比表格
- 文档页面采用严格的 3 列网格布局：左侧侧边栏导航（~240px），中心正文区域（~720px 最大宽度），右侧目录（~200px）
- Logo墙使用 6 行排列的客户Logo，每行高为 80 至 100px

### 空白空间设计哲学
市场触点内容留出充足空间 —— `{spacing.hero}`（120px）在首屏上方形成空间，便于大气渐变背景清晰可读。文档页面则大幅收紧：章节间距降至 `{spacing.xxl}`（32px），表格行压缩至 `{spacing.md}`（16px），侧边栏导航垂直节奏压缩至 `{spacing.xs}`（8px）

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

系统整体以扁平化为主，辅以战略性的大气深度

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0（平面） | 无阴影；`{colors.hairline}` 边框 | 默认卡片、表格行、表单输入项 |
| 1（微妙） | `rgba(0, 0, 0, 0.04) 0px 1px 2px 0px` | 悬停提升的卡片，轻微高光效果 |
| 2（卡片） | `rgba(0, 0, 0, 0.08) 0px 4px 12px 0px` | 标准功能卡片 |
| 3（预览图） | `rgba(0, 0, 0, 0.12) 0px 24px 48px -8px` | 首页首屏区域产品预览图框架 —— 首页首屏文档预览中的深邃漫反射效果 |
| 4（品牌调色） | `rgba(0, 212, 164, 0.08) 0px 8px 24px` | 突出定价层级的发光效果 |

### 装饰性深度
- 首页首屏采用具有氛围感的摄影背景（天空渐变上叠加云朵插画）以营造深度——无需阴影；画面本身已实现效果
- 启动企业首屏采用类似处理方式，使用火箭发射插画横贯深青色渐变背景
- 代码块通过内部语法高亮的颜色层级在深色背景上体现深度；不使用阴影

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
| `{rounded.xs}` | 4px | 行内代码标签，微标签 |
| `{rounded.sm}` | 6px | 侧边栏导航项，类型徽章 |
| `{rounded.md}` | 8px | 输入框，搜索胶囊，代码块，次要卡片 |
| `{rounded.lg}` | 12px | 标准卡片，定价层级，首屏预览，常见问题项 |
| `{rounded.xl}` | 16px | 更大的功能面板 |
| `{rounded.xxl}` | 24px | 首页产品展示卡片 |
| `{rounded.full}` | 9999px | 所有按钮、胶囊标签、徽章 |

圆角尺度严格统一——品牌从未在同一组件家族中在 `{rounded.md}` (8px) 与 `{rounded.lg}` (12px) 之间使用圆角软化。胶囊按钮 (`{rounded.full}`) 全面使用；矩形卡片始终采用 `{rounded.lg}` (12px)

### 摄影几何
- 首屏插图（云、火箭）置于全屏渐变背景上，无内部边框
- 客户Logo墙使用 1:1 比例单元格，不进行圆角处理（Logo以文字标识形式并列呈现）
- 用户评价照片采用 1:1 的长宽比，配合 `{rounded.md}` (8px) 圆角软化
- 代码编辑器 Mockup 首屏主视觉使用 `{rounded.lg}` (12px) 圆角，搭配细边框卡片和深色扩散阴影

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“查找文档片段”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 10px 20px` |
| `button-primary-pressed` | `背景色 {colors.charcoal} · 文字色 {colors.on-primary}` |
| `button-primary-disabled` | `背景色 {colors.hairline} · 文字色 {colors.muted}` |
| `button-accent-green` | `背景色 {colors.brand-green} · 文字色 {colors.primary} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 10px 20px` |
| `button-on-dark` | `背景色 {colors.on-dark} · 文字色 {colors.primary} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 10px 20px` |
| `button-secondary` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 10px 20px · 边框 1px solid {colors.hairline}` |
| `button-ghost` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 8px 12px` |
| `button-link` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.body-sm-medium} · 内边距 0` |
| `button-icon-circular` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.full} · size 32px · 边框 1px solid {colors.hairline}` |
| `card-base` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline}` |
| `card-feature` | `背景色 {colors.surface} · 圆角 {rounded.lg} · 内边距 {spacing.xxl}` |
| `card-help` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline}` |
| `card-startup-perk` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline}` |
| `pricing-card` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 1px solid {colors.hairline}` |
| `pricing-card-featured` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 2px solid {colors.brand-green} · 阴影 rgba(0, 212, 164, 0.08) 0px 8px 24px` |
| `testimonial-card-feature` | `背景色 {colors.testimonial-orange} · 文字色 {colors.on-dark} · 圆角 {rounded.lg} · 内边距 {spacing.section}` |
| `testimonial-card-quote` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 1px solid {colors.hairline}` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md} · 边框 1px solid {colors.hairline} · 高度 40px` |
| `text-input-focused` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框 2px solid {colors.brand-green}` |
| `search-pill` | `背景色 {colors.surface} · 文字色 {colors.steel} · 排版 {typography.body-sm} · 圆角 {rounded.md} · 内边距 {spacing.xs} {spacing.md} · 高度 36px · 边框 1px solid {colors.hairline}` |
| `segmented-tab` | `背景色 transparent · 文字色 {colors.steel} · 排版 {typography.body-sm-medium} · 内边距 {spacing.sm} {spacing.md} · 边框 0 0 2px transparent solid` |
| `segmented-tab-active` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.body-sm-medium} · 边框 0 0 2px {colors.ink} solid` |
| `pill-tab` | `背景色 {colors.canvas} · 文字色 {colors.steel} · 排版 {typography.body-sm-medium} · 圆角 {rounded.full} · 内边距 8px 16px · 边框 1px solid {colors.hairline}` |
| `pill-tab-active` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 圆角 {rounded.full} · 边框 1px solid {colors.primary}` |
| `toggle-monthly-yearly` | `背景色 {colors.surface} · 文字色 {colors.ink} · 圆角 {rounded.full} · 内边距 4px` |
| `badge-discount` | `背景色 {colors.brand-green} · 文字色 {colors.primary} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 2px 8px` |
| `badge-required` | `背景色 {colors.brand-error} · 文字色 {colors.on-dark} · 排版 {typography.micro-uppercase} · 圆角 {rounded.sm} · 内边距 2px 6px` |
| `badge-type` | `背景色 {colors.surface} · 文字色 {colors.steel} · 排版 {typography.code-sm} · 圆角 {rounded.sm} · 内边距 2px 6px` |
| `badge-tag` | `背景色 rgba(55, 114, 207, 0.15) · 文字色 {colors.brand-tag} · 排版 {typography.caption-bold} · 圆角 {rounded.sm} · 内边距 2px 8px` |
| `promo-banner` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 排版 {typography.body-sm-medium} · 内边距 {spacing.sm} {spacing.md}` |
| `code-block` | `背景色 {colors.surface-code} · 文字色 {colors.on-dark} · 排版 {typography.code-md} · 圆角 {rounded.md} · 内边距 {spacing.md}` |
| `code-block-header` | `背景色 {colors.surface-code} · 文字色 {colors.on-dark-muted} · 排版 {typography.caption} · 内边距 {spacing.xs} {spacing.md} · 边框 0 0 1px {colors.hairline-dark} solid` |
| `code-inline` | `背景色 {colors.surface} · 文字色 {colors.charcoal} · 排版 {typography.code-inline} · 圆角 {rounded.xs} · 内边距 2px 6px · 边框 1px solid {colors.hairline}` |
| `property-row` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.body-sm} · 内边距 {spacing.md} 0 · 边框 0 0 1px {colors.hairline-soft} solid` |
| `feature-comparison-table` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.md} · 边框 1px solid {colors.hairline}` |
| `feature-comparison-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 内边距 {spacing.md} {spacing.lg} · 边框 0 0 1px {colors.hairline-soft} solid` |
| `sidebar-nav-item` | `背景色 transparent · 文字色 {colors.steel} · 排版 {typography.body-sm} · 圆角 {rounded.sm} · 内边距 {spacing.xs} {spacing.md}` |
| `sidebar-nav-item-active` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.body-sm-medium}` |
| `sidebar-section-header` | `背景色 transparent · 文字色 {colors.steel} · 排版 {typography.micro-uppercase} · 内边距 {spacing.md} {spacing.md} {spacing.xs}` |
| `doc-toc-item` | `背景色 transparent · 文字色 {colors.steel} · 排版 {typography.body-sm} · 内边距 {spacing.xxs} 0` |
| `doc-toc-item-active` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.body-sm-medium}` |
| `copy-code-button` | `背景色 transparent · 文字色 {colors.on-dark-muted} · 排版 {typography.caption} · 圆角 {rounded.sm} · 内边距 {spacing.xxs} {spacing.xs} · 边框 1px solid {colors.hairline-dark}` |
| `hero-band-sky` | `背景色 {colors.hero-sky-from} · 文字色 {colors.on-dark} · 圆角 0 · 内边距 {spacing.hero}` |
| `hero-band-dark` | `背景色 {colors.hero-dark-from} · 文字色 {colors.on-dark} · 圆角 0 · 内边距 {spacing.hero}` |
| `hero-product-mockup` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 0 · 边框 1px solid {colors.hairline-soft} · 阴影 rgba(0, 0, 0, 0.12) 0px 24px 48px -8px` |
| `logo-wall-item` | `背景色 transparent · 文字色 {colors.steel} · 排版 {typography.body-md-medium} · 内边距 {spacing.lg}` |
| `faq-accordion-item` | `背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline-soft}` |
| `footer-region` | `背景色 {colors.canvas} · 文字色 {colors.steel} · 排版 {typography.body-sm} · 内边距 {spacing.section} {spacing.xxl} · 边框 1px solid {colors.hairline}` |
| `footer-link` | `背景色 transparent · 文字色 {colors.steel} · 排版 {typography.body-sm} · 内边距 {spacing.xxs} 0` |
| `startup-program-card` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 1px solid {colors.hairline}` |
| `founder-quote-card` | `背景色 {colors.testimonial-orange} · 文字色 {colors.on-dark} · 圆角 {rounded.lg} · 内边距 {spacing.xxl}` |

> 根据无悬停政策，悬停状态未作文档。仅保留默认和按下/激活状态。

### 按钮

**`button-primary`** — 黑色胶囊主操作按钮，贯穿所有界面的主导操作。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体 `{typography.button-md}`，内边距 `10px 20px`，圆角 `{rounded.full}`
- 按下状态 `button-primary-pressed` 会抬升至 `{colors.charcoal}`。
- 禁用状态 `button-primary-disabled` 使用 `{colors.hairline}` 背景和 `{colors.muted}` 文字。

**`button-accent-green`** — 绿色胶囊按钮用于品牌强调型CTA（首屏“开始使用”，特色定价CTA）
- 背景 `{colors.brand-green}`，文字 `{colors.primary}`，字体 `{typography.button-md}`，内边距 `10px 20px`，圆角 `{rounded.full}`

**`button-on-dark`** — 白色胶囊按钮用于深色首屏区域（初创页面“开始使用”）
- 背景 `{colors.on-dark}`，文字 `{colors.primary}`，字体 `{typography.button-md}`，内边距 `10px 20px`，圆角 `{rounded.full}`。

**`button-secondary`** — 轮廓线胶囊按钮用于次要操作
- 背景透明，文字 `{colors.ink}`，边框 `1px solid {colors.hairline}`，字体 `{typography.button-md}`，内边距 `10px 20px`，圆角 `{rounded.full}`。

**`button-ghost`** — 更安静的矩形透明按钮（侧边栏操作，三级导航）
- 背景透明，文字 `{colors.ink}`，字体 `{typography.button-md}`，内边距 `8px 12px`，圆角 `{rounded.md}`。

**`button-link`** — 行内文本链接样式为微妙按钮。
- 背景透明，文字 `{colors.ink}`，字体 `{typography.body-sm-medium}`，内边距 `0`。激活时出现下划线。

**`button-icon-circular`** — 32×32px 圆形工具按钮（关闭、复制、箭头）
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，边框 `1px solid {colors.hairline}`，圆角 `{rounded.full}`。

### 卡片与容器

**`card-base`** — 标准文档/功能卡片。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xl}`，边框 `1px solid {colors.hairline}`。

**`card-feature`** — 特色面板放置在浅灰色背景上
- 背景 `{colors.surface}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`。

**`card-help`** — “需要帮助吗？”价格对比下方的CTA卡片（“快速入门指南”，“技术写作指南”，“创始人”，“销售”）。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xl}`，边框 `1px solid {colors.hairline}`。

**`card-startup-perk`** — 启动计划福利网格项（“折扣与信用”，“优先支持”，“启动包”，“创始人社区”）。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xl}`，边框 `1px solid {colors.hairline}`。顶部带有图标，标题 `{typography.heading-5}`，描述 `{typography.body-sm}` `{colors.steel}`。

**`pricing-card`** — 标准定价层级卡片。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`，边框 `1px solid {colors.hairline}`。
- 标题 `{typography.heading-3}`，价格 `{typography.display-lg}`，功能列表 `{typography.body-sm}`，带有绿色勾选图标。

**`pricing-card-featured`** — 突出显示的定价层级（Lift Off / 推荐计划）。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`，边框 `2px solid {colors.brand-green}`，柔和的品牌色调阴影 `rgba(0, 212, 164, 0.08) 0px 8px 24px`。

**`testimonial-card-feature`** — 明亮橙色的大 testimonial 卡片，包含照片和引言（“Cursor — 我们每个 YC 批次中表现最突出的初创公司都使用 Mintlify 来构建文档。”）。
- 背景 `{colors.testimonial-orange}`，文字 `{colors.on-dark}`，圆角 `{rounded.lg}`，内边距 `{spacing.section}`。照片在右侧，左侧大引言用 `{typography.heading-3}`，署名在下方用 `{typography.body-sm-medium}`。

**`testimonial-card-quote`** — 在初创公司页面上的较小白色 testimonial 卡片。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`，边框 `1px solid {colors.hairline}`。

**`founder-quote-card`** — Cursor 创始人 testimonial 卡片变体，背景为橙色表面。
- 背景 `{colors.testimonial-orange}`，文字 `{colors.on-dark}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`。承载特定创始人头像 + 引言处理。

**`startup-program-card`** — 更大的应用/程序卡片，包含权益网格+申请操作按钮。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`，边框 `1px solid {colors.hairline}`。

### 输入与表单

**`text-input`** — 标准文本输入框。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，边框 `1px solid {colors.hairline}`，圆角 `{rounded.md}`，内边距 `{spacing.sm} {spacing.md}`，高度 40px。

**`text-input-focused`** — 已激活状态。
- 边框切换为 `2px solid {colors.brand-green}` — 聚焦时使用品牌 mint 作为激活信号。

**`search-pill`** — 文档顶部栏搜索。
- 背景 `{colors.surface}`，文字 `{colors.steel}`，字体 `{typography.body-sm}`，圆角 `{rounded.md}`，高度 36px，边框 `1px solid {colors.hairline}`。

### 选项卡

**`segmented-tab`** + **`segmented-tab-active`** — 下划线样式标签导航（用于文档 Tabs 组件中的“第一标签 / 第二标签 / 第三标签”）。
- 非激活状态：文字 `{colors.steel}`，透明背景，内边距 `{spacing.sm} {spacing.md}`。激活状态：文字 `{colors.ink}`，底部边框为 2px，边框颜色 `{colors.ink}`。

**`pill-tab`** + **`pill-tab-active`** — 胶囊样式标签导航（定价页顶部：“定价 / 路线图”）。
- 非激活状态：背景 `{colors.canvas}`，文字 `{colors.steel}`，边框 `1px solid {colors.hairline}`，内边距 `8px 16px`，圆角 `{rounded.full}`。
- 激活状态：背景 `{colors.primary}`，文字 `{colors.on-primary}`，无边框。

**`toggle-monthly-yearly`** — 二态胶囊切换（定价页：“月付 / 年付”）。
- 背景 `{colors.surface}`，圆角 `{rounded.full}`，内边距 `4px`。激活状态将白色胶囊滑块移动到选中位置。

### 标签与状态

**`badge-discount`** — 小型绿色“保存 20%”徽章附着在年付切换上。
- 背景 `{colors.brand-green}`，文字 `{colors.primary}`，字体 `{typography.caption-bold}`，圆角 `{rounded.full}`，内边距 `2px 8px`。

**`badge-required`** — 文档属性行上的红色“必填”标签。
- 背景 `{colors.brand-error}`，文字 `{colors.on-dark}`，字体 `{typography.micro-uppercase}`，圆角 `{rounded.sm}`，内边距 `2px 6px`。

**`badge-type`** — 文档中的类型签名芯片（例如 `string`、`number`、`boolean`）。
- 背景 `{colors.surface}`，文字 `{colors.steel}`，字体 `{typography.code-sm}`，圆角 `{rounded.sm}`，内边距 `2px 6px`。

**`badge-tag`** — 文档标签芯片（例如 `<Tabs>` 在正文中高亮显示）。
- 背景 `rgba(55, 114, 207, 0.15)`，文字 `{colors.brand-tag}`，字体 `{typography.caption-bold}`，圆角 `{rounded.sm}`，内边距 `2px 8px`。

**`promo-banner`** — 粘性黑色促销条，位于顶部导航条上方（当存在时）。
- 背景 `{colors.canvas-dark}`，文字 `{colors.on-dark}`，字体 `{typography.body-sm-medium}`，内边距 `{spacing.sm} {spacing.md}`。

### 代码

**`code-block`** — 语法高亮的代码容器。
- 背景 `{colors.surface-code}`，文字 `{colors.on-dark}`，字体 `{typography.code-md}`，圆角 `{rounded.md}`，内边距 `{spacing.md}`。

**`code-block-header`** — 代码上方的标题栏，包含语言标签和复制按钮。
- 背景 `{colors.surface-code}`，文字 `{colors.on-dark-muted}`，字体 `{typography.caption}`，内边距 `{spacing.xs} {spacing.md}`，底部边框 `1px solid {colors.hairline-dark}`。

**`code-inline`** — 正文中 inline 的 `<Tabs>` 引用。
- 背景 `{colors.surface}`，文字 `{colors.charcoal}`，字体 `{typography.code-inline}`，圆角 `{rounded.xs}`，内边距 `2px 6px`，边框 `1px solid {colors.hairline}`。

**`copy-code-button`** — 代码块标题中的“复制代码”按钮。
- 背景透明，文字 `{colors.on-dark-muted}`，字体 `{typography.caption}`，圆角 `{rounded.sm}`，内边距 `{spacing.xxs} {spacing.xs}`，边框 `1px solid {colors.hairline-dark}`。

### 文档组件

**`property-row`** — API 属性文档行（例如在“Tabs”页面中的 `defaultIndex`）
- 背景透明，文字 `{colors.ink}`，字体 `{typography.body-sm}`，内边距 `{spacing.md} 0`，底部边框 `1px solid {colors.hairline-soft}`
- 布局：属性名使用 `{typography.code-inline}` + 类型标签 + 可选的 REQUIRED 标签 + 描述部分使用 `{typography.body-sm}` `{colors.steel}`

**`feature-comparison-table`** — 详细定价页功能对比表格
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-sm}`，圆角 `{rounded.md}`，边框 `1px solid {colors.hairline}`。

**`feature-comparison-row`** — 对比表格中的单行
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.md} {spacing.lg}`，底部边框 `1px solid {colors.hairline-soft}`。部分分隔线使用 `{typography.micro-uppercase}` `{colors.steel}`

**`sidebar-nav-item`** + **`sidebar-nav-item-active`** — 文档左侧栏链接条目。
- 非激活状态：背景透明，文字 `{colors.steel}`，字体 `{typography.body-sm}`，圆角 `{rounded.sm}`，内边距 `{spacing.xs} {spacing.md}`
- 激活状态：背景 `{colors.surface}`，文本 `{colors.ink}`，字体样式 `{typography.body-sm-medium}`。

**`sidebar-section-header`** — 侧边栏内的大写部分标题（例如“COMPONENTS”、“PRIMITIVES”）
- 背景透明，文字 `{colors.steel}`，字体 `{typography.micro-uppercase}`，内边距 `{spacing.md} {spacing.md} {spacing.xs}`

**`doc-toc-item`** + **`doc-toc-item-active`** — 右侧栏目录链接
- 非激活状态：背景透明，文字 `{colors.steel}`，字体 `{typography.body-sm}`，内边距 `{spacing.xxs} 0`
- 激活状态：文字 `{colors.ink}`，字体 `{typography.body-sm-medium}`，可选左侧边框强调色 `{colors.brand-green}`

### 导航

**顶部导航（营销）** — 粘性白色条，包含Logo、链接列表和右侧CTA。
- 背景 `{colors.canvas}`，高度 ~64px，底部边框 `1px solid {colors.hairline-soft}`。
- 左侧：Mintlify 标识 + 水平链接列表（Solutions, Pricing, Customers, Documentation, Changelog）
- 右侧：次要的“联系销售” + 黑色胶囊按钮“开始使用”

**顶部导航（文档）** — 压缩式导航，中心为搜索胶囊，右侧为账户/升级操作按钮。
- 背景 `{colors.canvas}`，高度 ~56px。搜索胶囊居中，“文档 / 指南 / API 参考 / 版本变更”链接 + “联系我们” + 绿色“立即开始”按钮位于右侧。

### 标志性组件

**`hero-band-sky`** — 首页主视觉，采用大气的天蓝到米色渐变，并配有云朵插图。
- 背景渐变 `linear-gradient(180deg, {colors.hero-sky-from} 0%, {colors.hero-sky-to} 100%)`，文字 `{colors.on-dark}`（渐变早期部分）向下逐渐过渡到 `{colors.ink}`，内边距 `{spacing.hero}`。
- 布局：主标题居中，使用 `{typography.hero-display}` 字体，副标题居中，使用 `{typography.subtitle}` 字体，按钮行居中（`button-accent-green` “立即开始” + `button-secondary` “联系我们”），按钮下方为产品示意图。

**`hero-band-dark`** — 初创企业视觉，采用深青绿到薄荷绿渐变，并配有火箭发射插图。
- 背景渐变 `linear-gradient(135deg, {colors.hero-dark-from} 0%, {colors.hero-dark-to} 100%)`，文字 `{colors.on-dark}`，内边距 `{spacing.hero}`。
- 布局：主标题左对齐，使用 `{typography.hero-display}` `{colors.on-dark}` 字体，插图位于右侧（火箭横穿渐变区域），按钮行使用 `button-on-dark`（白色胶囊按钮）+ 半透明链接。

**`hero-product-mockup`** — 代码编辑器示意图被嵌入首页主视觉中。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，边框 `1px solid {colors.hairline-soft}`，深阴影 `rgba(0, 0, 0, 0.12) 0px 24px 48px -8px`。
- 内部承载文档页面预览（左侧为侧边栏，正文内容，模拟 UI 控件）。

**`logo-wall-item`** — 客户Logo单元格在 6列的信任行网格中（"Anthropic / Cognition / Mintlify / Vercel / react / Lovable", "Stripe / Block / PayPal / Compound / Auth"）。
- 背景透明，文字 `{colors.steel}`，字体 `{typography.body-md-medium}`，内边距 `{spacing.lg}`
- Logo以文字标识形式呈现，保持垂直居中对齐

**`faq-accordion-item`** — 常见问题面板项（在定价页可见）
- 背景 `{colors.canvas}`，圆角 `{rounded.md}`，内边距 `{spacing.xl}`，边框 `1px solid {colors.hairline-soft}`
- 问题文字 `{typography.heading-5}`，展开答案文字 `{typography.body-md}` `{colors.steel}`，箭头图标 `{colors.steel}` 16px

**`footer-region`** — 多列站点页脚
- 背景 `{colors.canvas}`，顶部边框 `1px solid {colors.hairline}`，内边距 `{spacing.section} {spacing.xxl}`
- 5 列组（探索 / 资源 / 公司 / 法律 + 品牌标识列）
- 小节标题 `{typography.body-sm-medium}` `{colors.ink}`，链接项 `{typography.body-sm}` `{colors.steel}`

**`footer-link`** — 页脚中的单个链接条目
- 背景透明，文字 `{colors.steel}`，字体 `{typography.body-sm}`，内边距 `{spacing.xxs} 0`

## 设计建议与禁忌

> **中文导读**　应用到文档中心时，保持“绿标留白文档风”的视觉层次。用于节庆促销前，先复核信息密度与主操作的可见性。

### 做
- 仅将 `{colors.brand-green}`（Mintlify mint）用于强调型CTA和激活状态指示 —— 每个视口中即使仅一个强调按钮也具有分量
- 在浅色背景上使用 `{colors.primary}`（黑色）作为主要CTA；在深色首屏区块中切换为 `button-on-dark`（白色胶囊按钮）
- 将 `{rounded.full}` 应用于所有按钮和胶囊按钮；绝不软化胶囊按钮的圆角
- Pair Inter（UI 正文）与 Geist Mono（代码）—— 从不引入第三种字体
- 少量使用氛围渐变首屏带（仅限首页和初创企业页面）；保持深层界面为平面且密集
- 在卡片上一致应用 `{rounded.lg}` (12px)；仅在搜索胶囊和代码块等紧凑 UI 中使用 `{rounded.md}` (8px)
- 将文档正文保持在 `{typography.body-md}` (16px) 字重，搭配 1.50 行高——从不压缩

### 不做
- 不要在正文文本或大面积界面中使用 `{colors.brand-green}` —— 它会削弱可读性
- 不得引入除 mint、tag-blue、error-red 和评价橙色之外的额外强调色
- 不要在平面文档卡片上使用重阴影；将层级效果保留给首屏产品示意图
- 不得将文档行高降低至 1.50 以下——长文本可读性会受损
- 不要在同一首屏中同时使用氛围渐变与多个竞争性强调色——天空/深色渐变是品牌调性；让它自然呼吸
- 不要将 Inter 用于代码，或将 Geist Mono 用于正文——字体搭配本身就是品牌语调

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点
| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端（小屏） | < 480px | 单列布局。首屏缩放至 36px。导航胶囊折叠为汉堡菜单。定价层级 1 层叠。页脚 1 列折叠面板。 |
| 移动端（大屏）| 480 – 767px | 与小屏相同，但功能卡片以 2 列显示。首屏主视觉缩放至 44px。|
| 平板 | 768 – 1023px | 2 列功能网格。胶囊式标签导航返回。文档侧边栏折叠为抽屉。首屏主视觉缩放至 56px。|
| 台式机 | 1024 – 1279px | 全部 3 列文档网格（侧边栏 / 正文 / 目录）。3 级定价卡片行。首屏主视觉位于 72px。|
| 宽屏台式机 | ≥ 1280px | 更宽的首屏栏间距，更大的产品示意图，固定 240px 侧边栏。|

### 触摸目标
- 胶囊按钮在 36–40px 高度生效 — 在移动端通过内边距覆盖提升至 44px
- 圆形图标按钮：32×32px 台式机 → 44×44px 移动端
- 表单输入框高度为 40px；在移动端提升至 44px
- 侧边栏导航项高度约为 32px — 在移动端抽屉中提升至 44px

### 压缩策略
- **促销横幅** 保持全宽；在 < 480px 时截断
- **顶部导航** 在 1024px 以下折叠为汉堡菜单；水平链接移入抽屉
- **首屏带**：2 列首屏（文本 + 示意图）在 < 1024px 时折叠为堆叠显示；在移动端示意图位于文本下方
- **文档网格**：3 列台式机 → 在 < 1024px 时变为侧边栏抽屉 → 在 < 768px 时变为单列
- **价格对比**：3列层级 → 1列堆叠在 < 768px 时；对比表格变为水平滚动
- **首屏字体**：`{typography.hero-display}` (72px) → 56px 平板 → 44px 大手机 → 36px 小手机
- **客户Logo墙**：6及以上 → 3及以上在平板 → 2及以上在手机
- **页脚**：5列桌面 → 2列平板 → 手机端为折叠面板

### 图片行为
- 首屏插图（云、火箭）与首屏带一起懒加载；在所有断点下均保持清晰（基于SVG）
- 产品示意图在所有断点下保持其宽高比；按比例缩放
- 客户Logo使用SVG文字标志；在Retina显示屏上保持清晰

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。系统具有高度的内部一致性。
2. 直接引用组件名称和令牌 (`{colors.primary}`, `{component-name}-pressed`, `{rounded.full}`) — 不得 paraphrase。
3. 编辑后运行 `npx @google/design.md lint DESIGN.md` 以检测断开的引用和对比度问题。
4. 新增变体作为独立的 `components:` 条目（`-pressed`, `-disabled`, `-focused`, `-active`）。
5. 正文默认使用 `{typography.body-md}`，强调内容使用 `{typography.subtitle}`。标题层级递减 `hero-display → display-lg → heading-1 → heading-2 → heading-3 → heading-4 → heading-5`。
6. 保持 `{colors.brand-green}` 仅用于强调色时刻。若出现在普通背景上，需确认其是否真正具备该角色。
7. 按钮采用胶囊形（`{rounded.full}`）始终；方形按钮在此语言中表示“第三方组件”。
8. 文档正文应置于 `{typography.body-md}` 16px 中，行高为 1.50 —— 任何更密集的排版都会破坏阅读体验。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- 本页面未展示画布、背景、墨色和细线的特定深色模式数值；品牌尚未发布正式的深色模式配色方案
- 动画/过渡时长未提取；建议在悬停/聚焦状态过渡中使用 150–200ms ease
- 表单验证成功状态未在默认之外明确体现——应实施以下标准绿色边框+成功徽章模式
- 文档中的代码语法高亮配色未正式化；文档示例自带其自身的 twoslash 风格注释系统标记（例如 `{colors.brand-tag}`、`{colors.brand-annotate}`、`{colors.brand-warn}`），但完整的高亮方案未列出

## 设计词元原值

```yaml
---
version: alpha
name: Mintlify-design-analysis
description: Mintlify presents documentation infrastructure with a dual-mode aesthetic — atmospheric sky-gradient marketing heroes (cloud illustration backdrops, soft cream-to-blue washes) paired with dense developer-grade documentation surfaces. The system uses Inter for UI prose, Geist Mono for code, and a signature Mintlify green ({colors.brand-green}) reserved for accent CTAs and active states. Black-pill primary buttons dominate marketing, white-on-dark inversions appear on dark hero bands, and a 3-column documentation layout (sidebar / prose / TOC) anchors the developer experience. Coverage spans homepage, startups program, pricing comparison, and the live tabs documentation page.

colors:
  primary: "#0a0a0a"
  on-primary: "#ffffff"
  brand-green: "#00d4a4"
  brand-green-deep: "#00b48a"
  brand-green-soft: "#7cebcb"
  brand-tag: "#3772cf"
  brand-warn: "#c37d0d"
  brand-annotate: "#1ba673"
  brand-error: "#d45656"
  brand-cursor: "#888888"
  hero-sky-from: "#87a8c8"
  hero-sky-to: "#f5e9d8"
  hero-dark-from: "#1a3d4a"
  hero-dark-to: "#2d5a4f"
  testimonial-orange: "#f55a3c"
  testimonial-orange-deep: "#cc3a1f"
  canvas: "#ffffff"
  canvas-dark: "#0a0a0a"
  surface: "#f7f7f7"
  surface-soft: "#fafafa"
  surface-code: "#1c1c1e"
  hairline: "#e5e5e5"
  hairline-soft: "#ededed"
  hairline-dark: "#1f1f1f"
  ink: "#0a0a0a"
  charcoal: "#1c1c1e"
  slate: "#3a3a3c"
  steel: "#5a5a5c"
  stone: "#888888"
  muted: "#a8a8aa"
  on-dark: "#ffffff"
  on-dark-muted: "#b3b3b3"

typography:
  hero-display:
    fontFamily: Inter
    fontSize: 72px
    fontWeight: 600
    lineHeight: 1.05
    letterSpacing: -2px
  display-lg:
    fontFamily: Inter
    fontSize: 56px
    fontWeight: 600
    lineHeight: 1.10
    letterSpacing: -1.5px
  heading-1:
    fontFamily: Inter
    fontSize: 48px
    fontWeight: 600
    lineHeight: 1.10
    letterSpacing: -1px
  heading-2:
    fontFamily: Inter
    fontSize: 36px
    fontWeight: 600
    lineHeight: 1.20
    letterSpacing: -0.5px
  heading-3:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: 600
    lineHeight: 1.25
  heading-4:
    fontFamily: Inter
    fontSize: 22px
    fontWeight: 600
    lineHeight: 1.30
  heading-5:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.40
  subtitle:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.50
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.50
  body-md-medium:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.50
  body-sm:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.50
  body-sm-medium:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.50
  caption:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.40
  caption-bold:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 600
    lineHeight: 1.40
  micro:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.40
  micro-uppercase:
    fontFamily: Inter
    fontSize: 11px
    fontWeight: 600
    lineHeight: 1.40
    letterSpacing: 0.5px
  button-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.30
  code-md:
    fontFamily: Geist Mono
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.50
  code-sm:
    fontFamily: Geist Mono
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.40
  code-inline:
    fontFamily: Geist Mono
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.30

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
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "10px 20px"
  button-primary-pressed:
    backgroundColor: "{colors.charcoal}"
    textColor: "{colors.on-primary}"
  button-primary-disabled:
    backgroundColor: "{colors.hairline}"
    textColor: "{colors.muted}"
  button-accent-green:
    backgroundColor: "{colors.brand-green}"
    textColor: "{colors.primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "10px 20px"
  button-on-dark:
    backgroundColor: "{colors.on-dark}"
    textColor: "{colors.primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "10px 20px"
  button-secondary:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "10px 20px"
    border: "1px solid {colors.hairline}"
  button-ghost:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: "8px 12px"
  button-link:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm-medium}"
    padding: "0"
  button-icon-circular:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    size: 32px
    border: "1px solid {colors.hairline}"
  card-base:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
    border: "1px solid {colors.hairline}"
  card-feature:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
  card-help:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
    border: "1px solid {colors.hairline}"
  card-startup-perk:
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
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    border: "2px solid {colors.brand-green}"
    shadow: "rgba(0, 212, 164, 0.08) 0px 8px 24px"
  testimonial-card-feature:
    backgroundColor: "{colors.testimonial-orange}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.lg}"
    padding: "{spacing.section}"
  testimonial-card-quote:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    border: "1px solid {colors.hairline}"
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
    border: "2px solid {colors.brand-green}"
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
    typography: "{typography.body-sm-medium}"
    padding: "{spacing.sm} {spacing.md}"
    border: "0 0 2px transparent solid"
  segmented-tab-active:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm-medium}"
    border: "0 0 2px {colors.ink} solid"
  pill-tab:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.steel}"
    typography: "{typography.body-sm-medium}"
    rounded: "{rounded.full}"
    padding: "8px 16px"
    border: "1px solid {colors.hairline}"
  pill-tab-active:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.full}"
    border: "1px solid {colors.primary}"
  toggle-monthly-yearly:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    padding: "4px"
  badge-discount:
    backgroundColor: "{colors.brand-green}"
    textColor: "{colors.primary}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "2px 8px"
  badge-required:
    backgroundColor: "{colors.brand-error}"
    textColor: "{colors.on-dark}"
    typography: "{typography.micro-uppercase}"
    rounded: "{rounded.sm}"
    padding: "2px 6px"
  badge-type:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.steel}"
    typography: "{typography.code-sm}"
    rounded: "{rounded.sm}"
    padding: "2px 6px"
  badge-tag:
    backgroundColor: "rgba(55, 114, 207, 0.15)"
    textColor: "{colors.brand-tag}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.sm}"
    padding: "2px 8px"
  promo-banner:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm-medium}"
    padding: "{spacing.sm} {spacing.md}"
  code-block:
    backgroundColor: "{colors.surface-code}"
    textColor: "{colors.on-dark}"
    typography: "{typography.code-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.md}"
  code-block-header:
    backgroundColor: "{colors.surface-code}"
    textColor: "{colors.on-dark-muted}"
    typography: "{typography.caption}"
    padding: "{spacing.xs} {spacing.md}"
    border: "0 0 1px {colors.hairline-dark} solid"
  code-inline:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.charcoal}"
    typography: "{typography.code-inline}"
    rounded: "{rounded.xs}"
    padding: "2px 6px"
    border: "1px solid {colors.hairline}"
  property-row:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    padding: "{spacing.md} 0"
    border: "0 0 1px {colors.hairline-soft} solid"
  feature-comparison-table:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
    border: "1px solid {colors.hairline}"
  feature-comparison-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    padding: "{spacing.md} {spacing.lg}"
    border: "0 0 1px {colors.hairline-soft} solid"
  sidebar-nav-item:
    backgroundColor: "transparent"
    textColor: "{colors.steel}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xs} {spacing.md}"
  sidebar-nav-item-active:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm-medium}"
  sidebar-section-header:
    backgroundColor: "transparent"
    textColor: "{colors.steel}"
    typography: "{typography.micro-uppercase}"
    padding: "{spacing.md} {spacing.md} {spacing.xs}"
  doc-toc-item:
    backgroundColor: "transparent"
    textColor: "{colors.steel}"
    typography: "{typography.body-sm}"
    padding: "{spacing.xxs} 0"
  doc-toc-item-active:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm-medium}"
  copy-code-button:
    backgroundColor: "transparent"
    textColor: "{colors.on-dark-muted}"
    typography: "{typography.caption}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xxs} {spacing.xs}"
    border: "1px solid {colors.hairline-dark}"
  hero-band-sky:
    backgroundColor: "{colors.hero-sky-from}"
    textColor: "{colors.on-dark}"
    rounded: "0"
    padding: "{spacing.hero}"
  hero-band-dark:
    backgroundColor: "{colors.hero-dark-from}"
    textColor: "{colors.on-dark}"
    rounded: "0"
    padding: "{spacing.hero}"
  hero-product-mockup:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "0"
    border: "1px solid {colors.hairline-soft}"
    shadow: "rgba(0, 0, 0, 0.12) 0px 24px 48px -8px"
  logo-wall-item:
    backgroundColor: "transparent"
    textColor: "{colors.steel}"
    typography: "{typography.body-md-medium}"
    padding: "{spacing.lg}"
  faq-accordion-item:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
    border: "1px solid {colors.hairline-soft}"
  footer-region:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.steel}"
    typography: "{typography.body-sm}"
    padding: "{spacing.section} {spacing.xxl}"
    border: "1px solid {colors.hairline}"
  footer-link:
    backgroundColor: "transparent"
    textColor: "{colors.steel}"
    typography: "{typography.body-sm}"
    padding: "{spacing.xxs} 0"
  startup-program-card:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    border: "1px solid {colors.hairline}"
  founder-quote-card:
    backgroundColor: "{colors.testimonial-orange}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
---
```
