# Binance · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　在深灰行情表上用金色突出主要操作。涨跌配色同时配上正负号，便于快速扫读。

Binance 的视觉风格如同一个金融交易平台，既想要显得权威又充满活力。整体基调是**深近黑色背景**（`{colors.canvas-dark}` — #0b0e11），搭配白色文字和一个普遍存在的强调色：**Binance 黄色**（`{colors.primary}` — #FCD535）。这个黄色承担了品牌几乎所有核心表达——它承载了每一个主操作按钮（CTA）、每一个价值主张标题（“资金安全”）、每一个“注册”胶囊按钮、每一个特色层级标识，以及品牌标志本身。没有第二套品牌主色。系统相信黄色的张力足以完成品牌表达，它也确实做到了。

字体系统采用 Binance 自研的 **BinanceNova**（用于显示标题和正文）与 **BinancePlex**（用于数字/金融显示）的组合。BinanceNova 用于显示标题、栏目标题和正文内容。BinancePlex 出现在价格行情 ticker、大数值统计（交易量、用户数量、奖金池）等需要“表格化、可靠感”的场景中。两者字重均保持适度——标题使用 600-700 字重（比常规营销更粗，因为交易平台需要数字一眼可读），正文则维持 400 字重。

产品是**多主题**的：营销界面（首页、智能资金、期货 arena）默认为深色，而交易界面（购买加密货币、存款、取款）则切换为浅色主题。相同的黄色 CTA 和灰蓝色边线（`{colors.hairline-on-light}` — #eaecef）贯穿于两种主题中——仅画布、背景色和文字色调发生切换。交易**绿色**（`{colors.trading-up}` — #0ecb81）和**红色**（`{colors.trading-down}` — #f6465d）在表格、图表和价格ticker中用于指示价格方向，两种模式下均适用。

**关键特性：**
- 单一强调色：`{colors.primary}`（#FCD535）承载全部品牌视觉强度——主CTA、首屏标题、品牌标志、徽章。在深色主题中稀少使用以突出重点，在交易对话框中广泛使用。
- 自定义字体层级：`BinanceNova`（显示字体 + 正文）和 `BinancePlex`（数字、价格、金融数据）。大数值始终使用 BinancePlex 以保证表格一致性。
- 多主题：营销页面默认为深色（`{colors.canvas-dark}`）；交易页面切换为浅色（`{colors.canvas-light}`）。黄色CTA和交易绿色/红色在两种主题中共享。
- 深色主体上的浅色页脚：首页即使主体为深色，页脚仍使用 `{colors.surface-soft-light}`（#fafafa）——这是一种刻意的反向设计，用于在视觉上闭合页面。
- 交易语义：价格上涨为绿色，下跌为红色（`{colors.trading-up}` / `{colors.trading-down}`），以文字颜色呈现，而非徽章背景色。
- 卡片底色：深色背景上的提升卡片使用 `{colors.surface-card-dark}` (#1e2329)；浅色背景上的卡片使用 `{colors.canvas-light}`。无渐变底色，无氛围背景——整体均为平面色块。
- 圆角大小为小到中等：主要按钮使用 `{rounded.md}` (6px)，输入框和内容卡片使用 `{rounded.lg}` (8px)，提升卡片容器使用 `{rounded.xl}` (12px)，显著功能的CTA使用 `{rounded.pill}`。
- 间距遵循 4 倍数的尺度；主要编辑区域间距为 `{spacing.section}` (80px)——比典型营销网站稍紧凑，因为产品页面需要更密集的布局。

## 配色

> **中文导读**　先看主色 `#fcd535`，再对照以下色值在背景、文字和操作中的分工。`primary`（#fcd535）、`primary-active`（#f0b90b）、`primary-disabled`（#3a3a1f）、`ink`（#181a20）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#fcd535` | `主要操作` |
| `primary-active` | `#f0b90b` | `主要操作` |
| `primary-disabled` | `#3a3a1f` | `主要操作` |
| `ink` | `#181a20` | `文字与图形` |
| `body` | `#eaecef` | `正文` |
| `body-on-light` | `#181a20` | `正文` |
| `muted` | `#707a8a` | `次要信息` |
| `muted-strong` | `#929aa5` | `次要信息` |
| `hairline-on-light` | `#eaecef` | `细边线` |
| `hairline-on-dark` | `#2b3139` | `细边线` |
| `border-strong` | `#cdd1d6` | `专用色，参照下文` |
| `canvas-light` | `#ffffff` | `画布` |
| `canvas-dark` | `#0b0e11` | `画布` |
| `surface-card-dark` | `#1e2329` | `界面表面` |
| `surface-elevated-dark` | `#2b3139` | `界面表面` |
| `surface-soft-light` | `#fafafa` | `界面表面` |
| `surface-strong-light` | `#f5f5f5` | `界面表面` |
| `on-primary` | `#181a20` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `trading-up` | `#0ecb81` | `专用色，参照下文` |
| `trading-down` | `#f6465d` | `专用色，参照下文` |
| `accent-turquoise` | `#2dbdb6` | `强调` |
| `info` | `#3b82f6` | `专用色，参照下文` |
| `info-ring` | `#3b82f6` | `专用色，参照下文` |

### 品牌与强调色
- **Binance Yellow**（`{colors.primary}` — #FCD535）：唯一品牌色。用于主操作按钮背景、品牌标识、品牌主张标题（“FUNDS ARE SAFU”）、信任徽章（“No.1 Trading Volume”）、`{component.stat-callout-card}` 中的大数据数值，以及内联链接。
- **Binance Yellow Active**（`{colors.primary-active}` — #f0b90b）：点击/悬停变深版本。饱和度略高，为更浓郁的黄色。
- **Binance Yellow Disabled**（`{colors.primary-disabled}` — #3a3a1f）：一种去饱和的深黄色，用于深色背景上的禁用CTA。
- **强调青色** (`{colors.accent-turquoise}` — #2dbdb6): 用于 Smart Money 的“立即查看”主操作按钮在深色背景上的极小次要强调色，使用极为克制。将其视为单产品强调色，而非系统色。

### 界面底色

系统包含两种画布模式，对应产品场景：

**深色模式（营销默认）：**
- **画布深色** (`{colors.canvas-dark}` — #0b0e11): 主页面背景。接近黑色但带有轻微暖色调——绝不会是纯黑色。
- **卡片表面深色** (`{colors.surface-card-dark}` — #1e2329): 卡片、导航下拉菜单、深色画布上的次要按钮、市场表格。
- **提升表面深色** (`{colors.surface-elevated-dark}` — #2b3139): 比基础深色稍亮一级，用于嵌套卡片、悬停导航项以及图表背景面板。

**浅色模式（交易场景）：**
- **画布浅色** (`{colors.canvas-light}` — #ffffff): 交易页面（如购买加密货币、存款表单、账户弹窗）的页面背景。
- **柔和浅色表面** (`{colors.surface-soft-light}` — #fafafa): 页脚表面和禁用状态。
- **强烈浅色表面** (`{colors.surface-strong-light}` — #f5f5f5): 在低调场景中的表单输入背景。

### 边线与边框
- **浅色上的细线** (`{colors.hairline-on-light}` — #eaecef): 浅色背景上的 1px 边框色调。Dembrandt 的频率分析证实这是出现次数最高的 token（1022 次）——Binance 对细线的使用非常频繁。
- **深色背景上的细线** (`{colors.hairline-on-dark}` — #2b3139): 深色背景上的 1px 边框色调。与 `{colors.surface-elevated-dark}` 的 hex 值相同——边框看起来像是表面的阶梯，而非墨线。
- **强边框** (`{colors.border-strong}` — #cdd1d6): 用于禁用状态下的次要按钮的更粗边框色调。

### 文字
- **墨色** (`{colors.ink}` — #181a20): 在浅色背景上的最强文本。用于交易页面的标题。
- **暗色背景上的正文** (`{colors.body}` — #eaecef): 暗色画布上的默认运行文本——刻意不为纯白色，略偏冷调。
- **浅色背景上的正文** (`{colors.body-on-light}` — #181a20): 与墨色相同——浅色模式正文文本复用墨色 token。
- **中性色** (`{colors.muted}` — #707a8a): 页脚链接、面包屑导航、字幕、表格列标题。适用于浅色和暗色背景。
- **强中性色** (`{colors.muted-strong}` — #929aa5): 用于强调标签的第二层级中性色。
- **主色上的文字** (`{colors.on-primary}` — #181a20): 黄色主操作按钮上的黑色文字。
- **暗色背景上的文字** (`{colors.on-dark}` — #ffffff): 暗色画布上高对比度标题的纯白色文字。

### 交易语义
- **价格上涨** (`{colors.trading-up}` — #0ecb81): 价格上涨的绿色，用于表格、图表及行内行情箭头中的文本颜色。绝不作为按钮背景使用。
- **价格下跌** (`{colors.trading-down}` — #f6465d): 价格下跌的红色。使用规则与价格上涨相同。

### 信息 / 聚焦
- **信息** (`{colors.info}` — #3b82f6): 行内信息标签和聚焦环基础。由 dembrandt 提出的 Tailwind `--tw-ring-color` 字体令牌，用于输入框聚焦状态。

## 字体排版

> **中文导读**　标题样张使用 `BinanceNova, -apple-system, BlinkMacSystemFont, sans-serif`，字号 `64px`，字重 `700`，行高 `1.1`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `hero-display` | `BinanceNova, -apple-system, BlinkMacSystemFont, sans-serif` | `64px` | `700` | `1.1` | `-1px` |
| `display-lg` | `BinanceNova, sans-serif` | `48px` | `700` | `1.1` | `-0.5px` |
| `display-md` | `BinanceNova, sans-serif` | `40px` | `600` | `1.15` | `-0.3px` |
| `display-sm` | `BinanceNova, sans-serif` | `32px` | `600` | `1.2` | `0` |
| `title-lg` | `BinanceNova, sans-serif` | `24px` | `600` | `1.3` | `0` |
| `title-md` | `BinanceNova, sans-serif` | `20px` | `600` | `1.35` | `0` |
| `title-sm` | `BinanceNova, sans-serif` | `16px` | `600` | `1.4` | `0` |
| `number-display` | `BinancePlex, BinanceNova, sans-serif` | `40px` | `700` | `1.1` | `-0.3px` |
| `number-md` | `BinancePlex, BinanceNova, sans-serif` | `16px` | `500` | `1.4` | `0` |
| `number-sm` | `BinancePlex, BinanceNova, sans-serif` | `14px` | `500` | `1.4` | `0` |
| `body-md` | `BinanceNova, sans-serif` | `14px` | `400` | `1.5` | `0` |
| `body-sm` | `BinanceNova, sans-serif` | `13px` | `400` | `1.5` | `0` |
| `caption` | `BinanceNova, sans-serif` | `12px` | `500` | `1.4` | `0` |
| `button` | `BinanceNova, sans-serif` | `14px` | `600` | `1` | `0` |
| `nav-link` | `BinanceNova, sans-serif` | `14px` | `500` | `1.4` | `0` |

### 字体族
系统使用 **BinanceNova** 作为显示文本和正文，使用 **BinancePlex** 作为数值/金融数据。两者均为 Binance 自定义字体，备用层级依次为 `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif`。

这种划分是功能性的，而非装饰性的：
- BinanceNova → 编辑类文本（标题、段落、按钮标签、导航）
- BinancePlex → 表格类数值文本（价格、成交量、百分比、统计计数、奖池）

混用并非可选 —— 在价格行情中使用 BinanceNova 会丧失交易平台的特性；在段落中使用 BinancePlex 会显得过于等宽冷感。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.hero-display}` | 64px | 700 | 1.1 | -1px | 首页 h1 ("316,258,026 用户信任我们") |
| `{typography.display-lg}` | 48px | 700 | 1.1 | -0.5px | 品牌主张标题 ("资金安全")，奖池主视觉 ("期货大师竞技场") |
| `{typography.display-md}` | 40px | 600 | 1.15 | -0.3px | 长滚动页面的章节标题 |
| `{typography.display-sm}` | 32px | 600 | 1.2 | 0 | CTA 区域标题 ("在 Binance 实现安全、低手续费交易") |
| `{typography.title-lg}` | 24px | 600 | 1.3 | 0 | 子章节标题 |
| `{typography.title-md}` | 20px | 600 | 1.35 | 0 | QR 促销卡片、功能卡片标题 |
| `{typography.title-sm}` | 16px | 600 | 1.4 | 0 | 信任徽章、常见问题行、步骤标签 |
| `{typography.number-display}` | 40px | 700 | 1.1 | -0.3px | 大型统计数据（15,000 BTC，$429,423,449）—— BinancePlex |
| `{typography.number-md}` | 16px | 500 | 1.4 | 0 | 市场表格价格、表格单元格——BinancePlex |
| `{typography.number-sm}` | 14px | 500 | 1.4 | 0 | 行内价格、% 变化——BinancePlex |
| `{typography.body-md}` | 14px | 400 | 1.5 | 0 | 默认运行文本——BinanceNova |
| `{typography.body-sm}` | 13px | 400 | 1.5 | 0 | 隐私cookie同意文本、页脚正文 |
| `{typography.caption}` | 12px | 500 | 1.4 | 0 | 小型元标签 |
| `{typography.button}` | 14px | 600 | 1 | 0 | 标准CTA按钮标签 |
| `{typography.nav-link}` | 14px | 500 | 1.4 | 0 | 顶部导航菜单项 |

### 排版原则
展示字号采用字重 700——比大多数营销系统更重。这对于交易平台而言是合理的：数字需要一眼可读，标题需要在图表可视化和密集数据表格中脱颖而出。该系统不会像 Airtable 或 Stripe 那样将展示字重软化至 400。

`{typography.number-display}` 及其较小字号变体始终使用 **BinancePlex**，即使周围正文使用 BinanceNova。价格、成交量和统计数据在任何上下文中均使用 BinancePlex 显示——这是系统中的“可信数字”声音。

### 关于字体替代方案
如果 BinanceNova 和 BinancePlex 不可用，**Inter** 是 BinanceNova 最接近的开源替代方案，而 **JetBrains Mono** 或 **IBM Plex Sans** 是 BinancePlex 最接近的替代方案（取决于表格式等宽字体的精确性是否比人道比例更重要）。将显示标题的行高向下调整约 3% 以匹配 BinanceNova 更紧凑的顶部高度。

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
| `section` | `80px` |

### 间距系统
- **基线单位：** 4px。
- **代币：** `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 24px · `{spacing.xl}` 32px · `{spacing.xxl}` 48px · `{spacing.section}` 80px。
- **节区垂直内边距：** `{spacing.section}` (80px) — 比轻盈的营销网站（96px）略紧凑，因为 Binance 页面混合了营销区域与密集的产品界面（如市场表格、FAQ 折叠面板）。
- **卡片内部内边距：** `{spacing.lg}` (24px) 用于内容卡片和市场表格；`{spacing.xl}` (32px) 用于二维码促销卡片和 CTA 区域；`{spacing.md}` (16px) 用于信任徽章和表格行。
- **栏间距：** `{spacing.lg}` (24px) 用于 3 列以上的卡片布局之间；`{spacing.md}` (16px) 用于页脚列间距和密集的 FAQ 列表内部。

### 网格与容器
- **最大内容宽度：** 在营销页面上约为 ~1280px，居中显示；在产品界面（如市场、智能资金表格）中约为 ~1440px，因为横向密度更为重要。
- **正文布局：** 单列 12 格式网格；产品页面常采用 8/4 分栏布局（主面板 + 侧边栏）。
- **市场表格：** 5列表头（交易对 / 最新价格 / 24小时变动 / 24小时成交量 / 操作），第一列包含币种图标 + 交易对符号。
- **页脚：** 在桌面端以 6 列链接列表展示，平板设备上换行至 2 屏幕宽度，移动设备上换行至 1 屏幕宽度。

### 空白空间设计哲学
Binance 的信息密度高于典型营销网站——长滚动页面将首屏视觉带、市场表格、常见问题折叠面板和功能网格无缝拼接，彼此之间几乎没有留白空间。该系统依赖对比（黄色与深色背景、绿色与红色价格单元格）完成视觉分隔，而非留白。当出现留白时，始终保持统一——每两个主要视觉区块之间为 `{spacing.section}`。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 平面 | 无阴影，无边框 | 正文区域、顶部导航、首屏视觉带、页脚 |
| 软细线 | 1px `{colors.hairline-on-dark}` 或 `{colors.hairline-on-light}` | 输入框、表格分隔线、FAQ 行分隔线、次级按钮 |
| 卡片背景 | 在深色背景上为 `{colors.surface-card-dark}` 背景，在浅色背景上为 `{colors.canvas-light}` 背景——无阴影 | 所有提升层级的卡片（市场表格卡片、二维码推广卡片、功能图片卡片、信任徽章卡片） |
| 轻微的投影效果 | 当卡片置于图片之上时才可见的微弱阴影 | 仅在交易页面的“购买加密货币金额”卡片中少量使用 |
| 聚焦环 | `0 0 0 2px {colors.info-ring}` 在 50% 透明度下 | 输入框和按钮的键盘聚焦状态 |

深度设计哲学是 **平面表面通过色块分隔实现**。Binance 不使用厚重的投影或玻璃态设计——深度来源于 `{colors.canvas-dark}` 与 `{colors.surface-card-dark}` 之间的对比（一个 12 级别明暗跳跃，视觉上形成清晰的层级边界）。

### 装饰性深度
- **黄色到深色的垂直渐变背景** 用于期货竞技场首屏主视觉：`{colors.primary}` 逐渐过渡到 `{colors.canvas-dark}`。这是一种单页设计，用于产品发布/活动主视觉表面，非系统级设计风格。
- **加密货币堆叠插画** 位于大数据块两侧（3D 渲染的加密货币图标、奖杯图标）。这些是插画，非代币——应视为内容而非设计系统表面。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（2px）、`sm`（4px）、`md`（6px）、`lg`（8px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `2px` |
| `sm` | `4px` |
| `md` | `6px` |
| `lg` | `8px` |
| `xl` | `12px` |
| `pill` | `9999px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 2px | 几乎不使用——仅保留用于极小的徽章 |
| `{rounded.sm}` | 4px | 小型内联按钮（订阅、交易上/下内联按钮） |
| `{rounded.md}` | 6px | 标准的 CTA 按钮、主按钮、主输入框 |
| `{rounded.lg}` | 8px | 搜索输入框、内容卡片、信任徽章、子卡片 |
| `{rounded.xl}` | 12px | 升级的卡片容器（markets-table-card、QR-promo-card、CTA区域）|
| `{rounded.pill}` | 9999px | 显著功能按钮（“注册”胶囊按钮为深色，期货专区“立即加入”）|
| `{rounded.full}` | 9999px / 50% | 加密货币图标、头像|

Binance 的圆角层级比典型营销系统更紧凑——大多数界面底色采用 6-12px。胶囊形按钮的圆角是刻意例外，用于标识“这是页面顶部的关键操作”。

### 摄影与图标设计
- 硬币图标呈现为 24×24 或 32×32 的圆角字符（通常在圆形轮廓上采用 50% 半径 + 硬币品牌色填充）。
- 3D 渲染的硬币堆叠和奖杯插图是全彩插图，带有轻微的底部阴影——并非扁平图标。
- 摄影内容（用户使用应用部分）裁剪至 `{rounded.xl}`（12px）角落，移动端为全屏显示。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“价格区间提醒”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 12px 24px · 高度 40px` |
| `button-primary-active` | `背景色 {colors.primary-active} · 文字色 {colors.on-primary} · 圆角 {rounded.md}` |
| `button-primary-disabled` | `背景色 {colors.primary-disabled} · 文字色 {colors.muted} · 圆角 {rounded.md}` |
| `button-primary-pill` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 14px 32px` |
| `button-secondary-on-dark` | `背景色 {colors.surface-card-dark} · 文字色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 12px 24px` |
| `button-secondary-on-light` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 12px 24px` |
| `button-tertiary-text` | `背景色 transparent · 文字色 {colors.body} · 排版 {typography.button}` |
| `button-trading-up` | `背景色 {colors.trading-up} · 文字色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.sm} · 内边距 8px 20px` |
| `button-trading-down` | `背景色 {colors.trading-down} · 文字色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.sm} · 内边距 8px 20px` |
| `button-subscribe` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.sm} · 内边距 6px 16px · 高度 28px` |
| `text-link` | `背景色 transparent · 文字色 {colors.primary} · 排版 {typography.body-md}` |
| `top-nav-dark` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 排版 {typography.nav-link} · 高度 64px` |
| `top-nav-light` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.nav-link} · 高度 64px` |
| `hero-band-dark` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 排版 {typography.hero-display} · 内边距 80px` |
| `stat-callout-card` | `背景色 transparent · 文字色 {colors.primary} · 排版 {typography.number-display}` |
| `trust-badge` | `背景色 {colors.surface-card-dark} · 文字色 {colors.on-dark} · 排版 {typography.title-sm} · 圆角 {rounded.lg} · 内边距 16px 20px` |
| `markets-table-card` | `背景色 {colors.surface-card-dark} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 24px` |
| `markets-row` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.number-md} · 内边距 12px 0` |
| `price-up-cell` | `背景色 transparent · 文字色 {colors.trading-up} · 排版 {typography.number-md}` |
| `price-down-cell` | `背景色 transparent · 文字色 {colors.trading-down} · 排版 {typography.number-md}` |
| `search-input-on-dark` | `背景色 {colors.surface-card-dark} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 10px 16px · 高度 40px` |
| `text-input-on-light` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 10px 16px · 高度 40px` |
| `funds-safu-band` | `背景色 {colors.canvas-dark} · 文字色 {colors.primary} · 排版 {typography.display-lg} · 内边距 80px` |
| `feature-photo-card` | `背景色 {colors.surface-card-dark} · 文字色 {colors.on-dark} · 圆角 {rounded.xl}` |
| `qr-promo-card` | `背景色 {colors.surface-card-dark} · 文字色 {colors.on-dark} · 排版 {typography.title-md} · 圆角 {rounded.xl} · 内边距 32px` |
| `faq-row` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.title-sm} · 圆角 {rounded.md} · 内边距 20px 0` |
| `cta-band-dark` | `背景色 {colors.surface-card-dark} · 文字色 {colors.on-dark} · 排版 {typography.display-sm} · 圆角 {rounded.xl} · 内边距 48px` |
| `arena-hero-gradient` | `背景色 {colors.canvas-dark} · 文字色 {colors.primary} · 排版 {typography.display-lg} · 内边距 80px` |
| `cookie-consent-card` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.lg} · 内边距 16px` |
| `buy-crypto-amount-card` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.number-display} · 圆角 {rounded.lg} · 内边距 24px` |
| `steps-card` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.title-sm} · 圆角 {rounded.lg} · 内边距 24px` |
| `price-chart-card` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `conversion-cell` | `背景色 transparent · 文字色 {colors.body-on-light} · 排版 {typography.body-md}` |
| `trader-row` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 内边距 12px 0` |
| `footer-light` | `背景色 {colors.surface-soft-light} · 文字色 {colors.body-on-light} · 排版 {typography.body-md} · 内边距 64px` |

### 顶部导航

**`top-nav-dark`** — 黑色背景上的营销顶部导航栏。高度为 64px，背景色为 `{colors.canvas-dark}`。左侧放置 Binance 字样标志，主横向菜单（购买加密货币、市场、交易、期货、赚取、Square、智能资金、活动），右侧为语言选择器、明暗模式切换、"登录"文字链接、"注册" `{component.button-primary}`。标志中的 "BINANCE" 使用 `{colors.primary}` 字体。

**`top-nav-light`** — 首屏主视觉中的交易型顶部导航（用于购买加密货币、存款页面）。相同布局，背景为 `{colors.canvas-light}`，菜单项为 `{colors.ink}`。

### 按钮

**`button-primary`** — 首屏主视觉操作按钮。背景 `{colors.primary}`，文字 `{colors.on-primary}`（黑色在黄色背景上——系统标志性配色），字体 `{typography.button}`，内边距 12px × 24px，高度 40px，圆角 `{rounded.md}` (6px)。按下状态：`button-primary-active` 变为 `{colors.primary-active}` (#f0b90b)。禁用状态：`button-primary-disabled` 变为 `{colors.primary-disabled}`（去饱和）。

**`button-primary-pill`** — 用于页面顶部注册时刻和产品发布主视觉（如“期货竞技场”中的“立即加入”）的主操作按钮胶囊变体。保持黄色+黑色组合，内边距 14px × 32px，圆角 `{rounded.pill}` (9999px)。使用需谨慎 —— 胶囊形是“这就是唯一行动”的信号。

**`button-secondary-on-dark`** — 用于次要操作的场景，覆盖于 `{colors.canvas-dark}` 上。背景 `{colors.surface-card-dark}`，文字 `{colors.on-dark}`，圆角 `{rounded.md}`。

**`button-secondary-on-light`** — 光亮画布的等效版本。背景 `{colors.canvas-light}`，带有 `{colors.hairline-on-light}` 1px 边框，文字 `{colors.ink}`。

**`button-tertiary-text`** — 无背景的内联文本按钮。用于顶部导航中的“登录”以及内联“阅读更多”链接。

**`button-trading-up`** — 用于价格上涨信号（买入/多头操作）的实心绿色按钮。背景 `{colors.trading-up}`，文字 `{colors.on-dark}`，圆角 `{rounded.sm}` (4px)，内边距 8px × 20px。比 `{component.button-primary}` 更小更紧凑，因为出现在密集的交易界面中。

**`button-trading-down`** — 对称红色变体，用于“卖出”/“做空”操作。相同形状，背景 `{colors.trading-down}`。

**`button-subscribe`** — 紧凑黄色主操作按钮，用于智能资金交易者表格中订阅顶级交易者。高度更小（28px），内边距更紧凑，相比主操作按钮更小——适合嵌入密集的表格行中。同样采用黄色加黑色组合。

**`text-link`** — 正文中 inline 链接，在 `{colors.primary}`（深色背景上为黄色，浅色背景上也为黄色）中显示。默认无下划线。字体继承 `{typography.body-md}`。

### 卡片与容器

**`hero-band-dark`** — 全宽深色条带，包含首页 h1 标题 + 副标题 + 双操作按钮组合。背景 `{colors.canvas-dark}`，内边距 `{spacing.section}`（80px）。h1（“316,258,026 用户信任我们”）使用 `{typography.hero-display}` 字体，字重 64px / 700——系统中最大的文本角色。

**`stat-callout-card`** — 行内黄色统计数据（15,000 BTC，7,488,223，$429,423,449）。透明背景，文字 `{colors.primary}`，字体 `{typography.number-display}` 使用 BinancePlex。作为扁平布局块使用，而非带有底色的卡片——仅靠黄色文字承载视觉权重。

**`trust-badge`** — 小型深色卡片，用于展示“客户服务排名第一”/“交易量排名第一”声明。背景 `{colors.surface-card-dark}`，圆角 `{rounded.lg}`（8px），内边距 16px × 20px。黄色数字或文字徽章（“排名第一”）与短标签并列显示。

**`markets-table-card`** — 首页右侧市场表格。背景 `{colors.surface-card-dark}`，圆角 `{rounded.xl}`（12px），内边距 `{spacing.lg}`（24px）。包含一个标签行（热门 / 新上架 / 赚钱最多），然后是一行 5 列的币对，包含最新价格、24 小时变动百分比、操作按钮。每行使用 `{component.markets-row}`。

**`markets-row`** — 市场表格内的单行。透明背景，12px 垂直内边距，行间使用细线分隔。左侧为币种图标（32×32）+ 符号；最新价格使用 `{typography.number-md}`（BinancePlex）显示；24 小时变动单元格根据方向着色（`{component.price-up-cell}` 或 `{component.price-down-cell}`）；右侧对齐显示“查看详情”的箭头图标。

**`price-up-cell`** / **`price-down-cell`** — 价格变动的彩色文本单元格。透明背景，文本 `{colors.trading-up}` 或 `{colors.trading-down}`，类型 `{typography.number-md}`（BinancePlex）。始终与一个小三角箭头搭配，指示方向。

**`feature-photo-card`** — “移动交易”部分的图片条带 — 3 生活化照片，展示人们使用 Binance 应用。背景 `{colors.surface-card-dark}`，圆角 `{rounded.xl}`。照片边缘到边缘裁剪，图像周围无内部内边距。

**`qr-promo-card`** — 首屏主视觉“随时随地交易”的卡片，背景 `{colors.surface-card-dark}`，圆角 `{rounded.xl}`，内边距 `{spacing.xl}`（32px）。包含一个 `{typography.title-md}` 字体的 h2 标题，一段正文，App Store 标志（iOS / Android），以及居中的二维码。

**`funds-safu-band`** — 带黄色标题的“FUNDS ARE SAFU”横幅。背景保持 `{colors.canvas-dark}`，但标题使用 `{colors.primary}` 字体，字重 `{typography.display-lg}`。标题下方，三个大号 `{component.stat-callout-card}` 数字锚定该横幅：比特币总储备量、帮助的用户数、已追回的资金。

**`faq-row`** — 一个单行 FAQ 折叠面板。透明背景，垂直内边距 20px，行间使用细线分隔。关闭状态：问题文字在 `{typography.title-sm}`，右侧有箭头图标。打开状态：问题与答案正文均在 `{typography.body-md}`。

**`cta-band-dark`** — “在 Binance 上安全、低手续费交易”的底部栏 CTA 横幅。背景 `{colors.surface-card-dark}`（比画布高一级），圆角 `{rounded.xl}`，内边距 `{spacing.xxl}`（48px）。包含一个 `{typography.display-sm}` 字体的 h2 标题，以及一个 `{component.button-primary}` 对齐至右侧的元素。

### 亮色模式下的交易组件

**`buy-crypto-amount-card`** — 在购买 BTC 页面的右侧栏卡片。背景 `{colors.canvas-light}`，圆角 `{rounded.lg}`（8px），内边距 `{spacing.lg}`（24px）。包含一个可编辑的金额输入框在 `{typography.number-display}`（BinancePlex），一个货币选择器，以及一个黄色 `{component.button-primary}` 的“继续”/“确认订单”按钮。

**`steps-card`** — “如何购买加密货币” 3 式卡片（输入金额 → 确认订单 → 收到加密货币）。背景 `{colors.canvas-light}`，圆角 `{rounded.lg}`，内边距 `{spacing.lg}`。每个卡片包含一个小型编号图标、一个 `{typography.title-sm}` 步骤名称和一段正文描述。

**`price-chart-card`** — “比特币市场”卡片，包含比特币价格图表。背景 `{colors.canvas-light}`，圆角 `{rounded.lg}`。顶部行包含币对选择器（$79,065.04, +0.45%）；主区域为蜡烛图/折线图，采用 `{colors.trading-up}` 和 `{colors.trading-down}` 颜色；底部行包含时间周期选择器（24H / 1W / 1M / 3M / 1Y / ALL）。

**`conversion-cell`** — BTC ↔ USD 转换表中的一行。透明背景，文字 `{colors.body-on-light}`，字体类型 `{typography.body-md}`。左侧为币对标签（BTC、USDT 等）；右侧为美元等值。

### 输入与表单

**`search-input-on-dark`** — 首页首屏的“搜索货币”输入框。背景 `{colors.surface-card-dark}`，文字 `{colors.on-dark}`，圆角 `{rounded.lg}`（8px），内边距 10px × 16px，高度 40px。右侧带有黄色 `{component.button-primary-pill}`（“注册”）。

**`text-input-on-light`** — 交易页面中的标准输入框。背景 `{colors.canvas-light}`，1px `{colors.hairline-on-light}` 边框，圆角 `{rounded.md}`（6px），内边距 10px × 16px，高度 40px。聚焦状态继承聚焦环阴影。

**`cookie-consent-card`** — 首页上显示的 Cookie 提示卡片。背景 `{colors.canvas-light}`，圆角 `{rounded.lg}`，内边距 `{spacing.md}`（16px）。正文使用 `{typography.body-sm}`（13px / 400），包含三个堆叠的按钮选项（接受 Cookie 并继续 / 拒绝额外 Cookie / 管理 Cookie）。

### 智能财富子系统

**`trader-row`** — /smart-money 页面中顶部交易者表格的一行。透明背景，垂直内边距 12px，行间使用细线分隔。左侧显示头像 + 交易者姓名 + 私人/公开标签；右侧为 ROI %、AUM、铸造日期列；右侧使用黄色 `{component.button-subscribe}`。

### 标志性组件

**`arena-hero-gradient`** — 期货竞技场产品发布页的首屏主视觉。从顶部 `{colors.primary}` 到底部 `{colors.canvas-dark}` 的垂直渐变，奖池标题（4,000,000 USDT）居中使用 `{typography.display-lg}`。下方放置一个 `{component.button-primary-pill}`（“立即加入”）。仅用于产品发布事件界面，不得推广至其他首屏主视觉。

### 页脚

**`footer-light`** — 每页底部的浅灰色页脚（包括深色画布页面）。背景 `{colors.surface-soft-light}` (#fafafa)，文字 `{colors.body-on-light}`。桌面端显示 6 列链接列表，涵盖社区 / 关于我们 / 产品 / 商业 / 服务 / 学习列。垂直内边距 64px。在深色页面上采用刻意的浅色页脚，是 Binance 最具辨识度的布局选择之一——它以“营销重置”表面视觉上关闭页面。

## 设计建议与禁忌

> **中文导读**　应用到金融行情时，保持“黑金高对比行情台”的视觉层次。用于儿童绘本前，先复核信息密度与主操作的可见性。

### 做
- 保留 `{colors.primary}`（Binance 黄色）用于主要操作、品牌主张标题以及标志文字。绝不用于次要或装饰性用途——黄色的稀缺性正是其强大的原因。
- 保持 `{component.button-primary}`（黄色搭配黑色文字）作为深色与浅色模式下通用的主操作按钮。该按钮在 `{colors.canvas-dark}` 和 `{colors.canvas-light}` 上外观完全一致。
- 仅将 `{component.button-trading-up}`（绿色）和 `{component.button-trading-down}`（红色）用于明确的买入/卖出或开多/开空操作。绝不用于通用的“确认”或“取消”操作，因为它们带有价格方向的语义含义。
- 所有数字均使用 BinancePlex，包括价格、成交量、百分比、统计计数器——全部使用 BinancePlex。在数字计数器中混入 BinanceNova 会破坏交易平台的风格特征。
- 根据界面意图选择画布模式：深色用于营销 / 产品展示 / 交易仪表盘；浅色用于交易对话框（购买 / 存款 / 提现 / 表单提交）。
- 每个内容板块均以 `{spacing.section}` (80px) 为锚点。Binance 的信息密度高于空灵的营销网站 — 80px 是正确的节奏。

### 不做
- 不引入第二个品牌色。系统仅有一个强调色（`{colors.primary}`），任何扩展都会稀释品牌身份。Smart Money 上的青色仅是单产品实验，不是系统级配色。
- 不将黄色用于正文或大面积背景填充。仅用于焦点型 CTA 和标题。
- 不将 `{colors.trading-up}` / `{colors.trading-down}` 用作卡片背景填充。它们是价格方向信号，应以文字颜色或小徽章填充表达 — 从未作为卡片背景。
- 不降低显示字重。`{typography.hero-display}` 和 `{typography.display-lg}` 是刻意采用字重 700 — 转为 400 会显得像设计作品集，而非交易平台。
- 不在画布上添加氛围渐变（网格、极光、发光效果）。Binance 信任色块对比 — 增加氛围深度会模糊交易平台的感知。
- 不要反转 `{component.button-primary}` 的文字颜色。黑色在黄色背景上是系统标志性配色——白色文字在黄色背景上会失去对比度和品牌识别度。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 768px | 顶部导航折叠为汉堡菜单；首屏 h1 从 64px 缩小至 ~36px；市场表格转为横向滚动的卡片列表；演示网格降至 1 列以上；页脚 6 列自动换行至 2 列 |
| 平板 | 768–1024px | 顶部导航保持横向但更紧凑，次要菜单项隐藏在“更多”下拉菜单后；市场表格 2 列以上；定价/功能网格 2 列以上 |
| 台式机 | 1024–1440px | 完整顶部导航，包含所有主要菜单项；市场表格为 5 列；交易仪表盘采用 8 / 4 分屏布局（图表 + 侧边栏） |
| 宽屏 | > 1440px | 与台式机相同，但留有更多外边距；内容最大宽度限制在 1280–1440px 之间，具体取决于界面底色 |

### 触摸目标
- 主操作按钮（CTA）最小尺寸为 40 × 40px（`{component.button-primary}` 高度 + 内边距）——满足 WCAG AAA 标准的 44 × 44 要求，并包含周围间距。
- 订阅/内联操作按钮尺寸为 28 × 28 —— 密度高于理想值，但符合行业交易平台的常规设计。
- 市场表格中的币种图标尺寸为 32 × 32px，整行可点击，有效目标面积达 44px 以上。

### 压缩策略
- 顶部导航在 < 768px 时折叠为汉堡菜单；菜单以全屏弹出层形式展开，底部保持与 Binance 一致的黄色强调型 CTA。
- 市场表格在移动端重新布局为单个卡片横向滚动，每个币对一个卡片。
- 首屏数据数字（"316M 用户"）按比例缩小而非换行 —— Binance 最核心的主张必须始终呈现为一个完整区块。
- 交易仪表盘在移动端从图表 + 侧边栏切换为仅图表，并单独设置“交易”标签页。
- 浅色页脚在所有断点均保持全屏显示 —— 不会坍缩为独立的深色变体。

### 图片行为
- 币种图标在所有断点保持固定 24/32px 尺寸。
- “随时随地交易”部分的生活照内容响应式裁剪 —— 桌面端更宽，移动端更竖直（纵向）。
- 3D 币种堆叠插画为固定宽高比的资产，均匀缩放不裁剪。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。直接引用其 YAML 键名（`{component.button-primary}`, `{component.markets-row}`）。
2. 添加新组件时，首先判断其属于暗色模式（营销 / 产品）还是浅色模式（交易类）。同一组件在两种模式下均存在，仅底色翻转。
3. 一个现有组件的变体（`-active`、`-disabled`）在 `components:` 中作为独立条目存在——永远不会作为嵌套状态对象。
4. 在所有文本内容提及颜色、圆角、排版角色或间距值时，一律使用 `{token.refs}`。
5. 从不记录悬停状态。系统仅记录默认状态和激活/按下状态。
6. 数字始终使用 BinancePlex；文案始终使用 BinanceNova。混用属于系统违规。
7. 股价绿色/红色是语义化价格标识 —— 严禁将其用于“成功”或“错误”等通用状态。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- dembrandt 频率分析仪捕获到 `#eaecef`（浅发线，计数 1022）为最高频标记。品牌定义的 `{colors.primary}`（#FCD535）出现频率远低，因其极少作为强调色使用——其系统角色必须从截图中确认。
- BinanceNova 和 BinancePlex 的字重轴值未正式作为可变字体标记定义——仅截图中观察到的静态字重被记录。
- 动画与过渡时长（图表重绘、价格变动闪烁）不在范围内。
- 超出 `{component.text-input-on-light}` 默认值的表单验证状态未被提取——错误/成功输入变体需通过注册或下单确认流程才能确认。
- 交易仪表盘中的（现货/期货/杠杆）页面未包含在分析的URL集合中；其订单簿、K线图配置以及持仓管理卡片在此未被记录。
- 光暗主题切换行为（交易页面是否可由用户偏好强制设置为深色）属于产品行为，而非来自营销界面。

## 设计词元原值

```yaml
---
version: alpha
name: Binance-design-analysis
description: A confident financial-platform interface anchored on a deep near-black canvas, where Binance's iconic yellow (#FCD535) carries every primary CTA, brand accent, and value-claim moment. Type runs Binance's custom BinanceNova / BinancePlex stack at modest weights — the system trusts size and yellow voltage over bold weight. Marketing and product surfaces default to the dark theme; transactional surfaces (buy crypto, deposit, exchange) flip to a light theme that shares the same yellow CTAs and gray-blue hairlines. Trading green (up) and red (down) accents thread through both modes for price-direction signals.

colors:
  primary: "#fcd535"
  primary-active: "#f0b90b"
  primary-disabled: "#3a3a1f"
  ink: "#181a20"
  body: "#eaecef"
  body-on-light: "#181a20"
  muted: "#707a8a"
  muted-strong: "#929aa5"
  hairline-on-light: "#eaecef"
  hairline-on-dark: "#2b3139"
  border-strong: "#cdd1d6"
  canvas-light: "#ffffff"
  canvas-dark: "#0b0e11"
  surface-card-dark: "#1e2329"
  surface-elevated-dark: "#2b3139"
  surface-soft-light: "#fafafa"
  surface-strong-light: "#f5f5f5"
  on-primary: "#181a20"
  on-dark: "#ffffff"
  trading-up: "#0ecb81"
  trading-down: "#f6465d"
  accent-turquoise: "#2dbdb6"
  info: "#3b82f6"
  info-ring: "#3b82f6"

typography:
  hero-display:
    fontFamily: "BinanceNova, -apple-system, BlinkMacSystemFont, sans-serif"
    fontSize: 64px
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: -1px
  display-lg:
    fontFamily: "BinanceNova, sans-serif"
    fontSize: 48px
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: -0.5px
  display-md:
    fontFamily: "BinanceNova, sans-serif"
    fontSize: 40px
    fontWeight: 600
    lineHeight: 1.15
    letterSpacing: -0.3px
  display-sm:
    fontFamily: "BinanceNova, sans-serif"
    fontSize: 32px
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: 0
  title-lg:
    fontFamily: "BinanceNova, sans-serif"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: 0
  title-md:
    fontFamily: "BinanceNova, sans-serif"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.35
    letterSpacing: 0
  title-sm:
    fontFamily: "BinanceNova, sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  number-display:
    fontFamily: "BinancePlex, BinanceNova, sans-serif"
    fontSize: 40px
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: -0.3px
  number-md:
    fontFamily: "BinancePlex, BinanceNova, sans-serif"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  number-sm:
    fontFamily: "BinancePlex, BinanceNova, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  body-md:
    fontFamily: "BinanceNova, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-sm:
    fontFamily: "BinanceNova, sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  caption:
    fontFamily: "BinanceNova, sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  button:
    fontFamily: "BinanceNova, sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1
    letterSpacing: 0
  nav-link:
    fontFamily: "BinanceNova, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0

rounded:
  xs: 2px
  sm: 4px
  md: 6px
  lg: 8px
  xl: 12px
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
  section: 80px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 12px 24px
    height: 40px
  button-primary-active:
    backgroundColor: "{colors.primary-active}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
  button-primary-disabled:
    backgroundColor: "{colors.primary-disabled}"
    textColor: "{colors.muted}"
    rounded: "{rounded.md}"
  button-primary-pill:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 14px 32px
  button-secondary-on-dark:
    backgroundColor: "{colors.surface-card-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 12px 24px
  button-secondary-on-light:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 12px 24px
  button-tertiary-text:
    backgroundColor: transparent
    textColor: "{colors.body}"
    typography: "{typography.button}"
  button-trading-up:
    backgroundColor: "{colors.trading-up}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    padding: 8px 20px
  button-trading-down:
    backgroundColor: "{colors.trading-down}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    padding: 8px 20px
  button-subscribe:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.sm}"
    padding: 6px 16px
    height: 28px
  text-link:
    backgroundColor: transparent
    textColor: "{colors.primary}"
    typography: "{typography.body-md}"
  top-nav-dark:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.nav-link}"
    height: 64px
  top-nav-light:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.nav-link}"
    height: 64px
  hero-band-dark:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.hero-display}"
    padding: 80px
  stat-callout-card:
    backgroundColor: transparent
    textColor: "{colors.primary}"
    typography: "{typography.number-display}"
  trust-badge:
    backgroundColor: "{colors.surface-card-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-sm}"
    rounded: "{rounded.lg}"
    padding: 16px 20px
  markets-table-card:
    backgroundColor: "{colors.surface-card-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: 24px
  markets-row:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.number-md}"
    padding: 12px 0
  price-up-cell:
    backgroundColor: transparent
    textColor: "{colors.trading-up}"
    typography: "{typography.number-md}"
  price-down-cell:
    backgroundColor: transparent
    textColor: "{colors.trading-down}"
    typography: "{typography.number-md}"
  search-input-on-dark:
    backgroundColor: "{colors.surface-card-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 10px 16px
    height: 40px
  text-input-on-light:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 10px 16px
    height: 40px
  funds-safu-band:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.primary}"
    typography: "{typography.display-lg}"
    padding: 80px
  feature-photo-card:
    backgroundColor: "{colors.surface-card-dark}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.xl}"
  qr-promo-card:
    backgroundColor: "{colors.surface-card-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-md}"
    rounded: "{rounded.xl}"
    padding: 32px
  faq-row:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.title-sm}"
    rounded: "{rounded.md}"
    padding: 20px 0
  cta-band-dark:
    backgroundColor: "{colors.surface-card-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-sm}"
    rounded: "{rounded.xl}"
    padding: 48px
  arena-hero-gradient:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.primary}"
    typography: "{typography.display-lg}"
    padding: 80px
  cookie-consent-card:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.lg}"
    padding: 16px
  buy-crypto-amount-card:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.number-display}"
    rounded: "{rounded.lg}"
    padding: 24px
  steps-card:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.title-sm}"
    rounded: "{rounded.lg}"
    padding: 24px
  price-chart-card:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  conversion-cell:
    backgroundColor: transparent
    textColor: "{colors.body-on-light}"
    typography: "{typography.body-md}"
  trader-row:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    padding: 12px 0
  footer-light:
    backgroundColor: "{colors.surface-soft-light}"
    textColor: "{colors.body-on-light}"
    typography: "{typography.body-md}"
    padding: 64px
---
```
