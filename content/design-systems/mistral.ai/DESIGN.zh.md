# Mistral AI · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　暖米色背景上用日落色阶组成像素图形，文字和代码使用清晰的水平基线。

Mistral AI 有着独特而近乎电影化的视觉特征——首页以“前沿人工智能。掌握于你手中”优雅的近无衬线显示字体呈现于一幅沐浴在芥末橙色夕阳光下的山景照片之上。在首屏之下，每一页均以相同的可识别元素收尾：一条横向的“日落条带”渐变带从红色→橙色→黄色→奶油色，环绕页面底部，位于页脚之上。这条条带是品牌识别的核心——无论在首页、产品/工作室页面、解决方案/编程页面、新闻文章、联系表单还是服务层级页面，均无例外地出现。

系统在首屏主视觉中采用 PP Editorial Old（一种接近无衬线的优雅显示字重），其余部分（正文、标题、UI）则使用 Inter。奶油黄色的界面底色（{colors.cream}，{colors.surface-cream-soft}）用于固定表单面板和功能卡片；饱和橙色（{colors.primary}）用于主操作按钮；首页上的深山日落摄影与 Le Studio 内部的深色代码预览营造出画面纵深感。卡片为矩形，带有 `{rounded.lg}`（12px）圆角——明显比 Miro 或 Mintlify 处处使用胶囊按钮的设计更克制。按钮也采用 `{rounded.md}`（8px）样式，而非胶囊形——Mistral 的几何结构更为沉稳，更具编辑性。

**关键特性：**
- 氛围感的山景日落主视觉摄影（橙红黄渐变天空）
- 每页底部的横向“日落条带”带（{colors.primary} → {colors.sunshine-700} → {colors.yellow-saturated} → {colors.cream}）
- 奶油黄色界面底色（{colors.cream}，{colors.cream-soft}）用于表单面板和功能卡片
- PP Editorial Old（或类似接近无衬线的字体）用于主视觉展示；Inter 用于其余部分
- `{rounded.md}`（8px）按钮与 `{rounded.lg}`（12px）卡片——更克制，更具编辑性几何结构
- 饱和橙色主操作按钮（{colors.primary}）承载所有操作号召

## 配色

> **中文导读**　先看主色 `#fa520f`，再对照以下色值在背景、文字和操作中的分工。`primary`（#fa520f）、`primary-deep`（#cc3a05）、`on-primary`（#ffffff）、`sunshine-300`（#ffd06a）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#fa520f` | `主要操作` |
| `primary-deep` | `#cc3a05` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `sunshine-300` | `#ffd06a` | `专用色，参照下文` |
| `sunshine-500` | `#ffb83e` | `专用色，参照下文` |
| `sunshine-700` | `#ffa110` | `专用色，参照下文` |
| `sunshine-800` | `#ff8105` | `专用色，参照下文` |
| `sunshine-900` | `#ff8a00` | `专用色，参照下文` |
| `yellow-saturated` | `#ffd900` | `专用色，参照下文` |
| `cream` | `#fff8e0` | `专用色，参照下文` |
| `cream-light` | `#fffaeb` | `专用色，参照下文` |
| `cream-deeper` | `#fff0c2` | `专用色，参照下文` |
| `beige-deep` | `#e6d5a8` | `专用色，参照下文` |
| `block-5` | `#ffe295` | `专用色，参照下文` |
| `block-6` | `#ffd900` | `专用色，参照下文` |
| `block-7` | `#ff8105` | `专用色，参照下文` |
| `ink` | `#1f1f1f` | `文字与图形` |
| `ink-tint` | `#3d3d3d` | `文字与图形` |
| `charcoal` | `#2c2c2c` | `专用色，参照下文` |
| `slate` | `#4a4a4a` | `专用色，参照下文` |
| `steel` | `#6a6a6a` | `专用色，参照下文` |
| `stone` | `#8a8a8a` | `专用色，参照下文` |
| `muted` | `#a8a8a8` | `次要信息` |
| `hairline` | `#e5e5e5` | `细边线` |
| `hairline-soft` | `#ededed` | `细边线` |
| `hairline-strong` | `#c7c7c7` | `细边线` |
| `canvas` | `#ffffff` | `画布` |
| `surface` | `#fafafa` | `界面表面` |
| `surface-cream` | `#fff8e0` | `界面表面` |
| `surface-cream-soft` | `#fffaeb` | `界面表面` |
| `surface-code` | `#1c1c1e` | `界面表面` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-dark-muted` | `#a8a8a8` | `对应背景上的前景色` |
| `on-cream` | `#1f1f1f` | `对应背景上的前景色` |
| `footer-cream` | `#fff8e0` | `专用色，参照下文` |
| `link` | `#fa520f` | `链接` |

> 来源页面：mistral.ai/（首页），/products/studio（Le Studio 产品页），/solutions/coding（编码解决方案页），/news/vibe-remote-agents-mistral-medium-3-5（新闻页），/contact（联系表单页），/services（服务层级页）。所有六页的token覆盖完全一致。

### 品牌与强调色
- **Mistral橙色** ({colors.primary})：主操作按钮颜色，品牌橙色
- **深橙色** ({colors.primary-deep})：按下状态和强调变体
- **阳光 300** ({colors.sunshine-300})：氛围感的浅橙黄色
- **阳光 500** ({colors.sunshine-500})：中光谱日落橙色
- **阳光 700** ({colors.sunshine-700})：饱和的中日落渐变停点
- **阳光 800** ({colors.sunshine-800})：深日落渐变停点
- **阳光 900** ({colors.sunshine-900})：最深的日落橙色
- **饱和黄色** ({colors.yellow-saturated})：纯品牌黄色，用于日落条渐变
- **块 5/6/7** ({colors.block-5}, {colors.block-6}, {colors.block-7})：日落渐变中的光谱停点（浅黄 → 中黄 → 深橙）

### 奶油色 / 中性暖色
- **奶油色** ({colors.cream})：用于表单面板、功能卡片、页脚的暖黄色奶油底色
- **奶油浅色** ({colors.cream-soft})：更浅的奶油变体
- **奶油深色** ({colors.cream-deeper})：更饱和的奶油色，用于徽章/标签芯片
- **米色深色** ({colors.beige-deep})：奶油底色 1px 边框颜色

### 界面底色
- **Canvas White** ({colors.canvas}): 首页背景和卡片底色
- **Surface** ({colors.surface}): 轻微更安静的背景
- **Surface Cream** ({colors.surface-cream}): 带奶油黄色调的底色
- **Surface Code** ({colors.surface-code}): 深色代码块/IDE模拟底色
- **Hairline** ({colors.hairline}): 1px 边框
- **Hairline Soft** ({colors.hairline-soft}): 更安静的分隔线
- **细线强** ({colors.hairline-strong}): 输入框中更强的 1px 边框

### 文字
- **墨色** ({colors.ink}): 主标题和正文文本
- **Ink Tint** ({colors.ink-tint}): 用于首屏叠加文本的稍柔和黑色
- **Charcoal** ({colors.charcoal}): 正文强调色
- **Slate** ({colors.slate}): 次级文本
- **Steel** ({colors.steel}): 三级文本、标题说明
- **Stone** ({colors.stone}): 淡化标签
- **Muted** ({colors.muted}): 禁用状态、占位符文本
- **深色背景上** ({colors.on-dark}): 白色文字在深色背景上
- **On Dark Muted** ({colors.on-dark-muted}): 透明度降低的白色
- **On Cream** ({colors.on-cream}): 在奶油底色上显示的墨色文本

### 语义色
- **Link** ({colors.link}): 内联链接颜色（与主色橙色一致）

## 字体排版

> **中文导读**　标题样张使用 `PP Editorial Old`，字号 `84px`，字重 `400`，行高 `1.05`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `hero-display` | `PP Editorial Old` | `84px` | `400` | `1.05` | `-1.5px` |
| `display-lg` | `PP Editorial Old` | `64px` | `400` | `1.1` | `-1px` |
| `heading-1` | `PP Editorial Old` | `52px` | `400` | `1.15` | `-0.5px` |
| `heading-2` | `Inter` | `36px` | `500` | `1.2` | `-0.5px` |
| `heading-3` | `Inter` | `28px` | `500` | `1.25` | `未指定` |
| `heading-4` | `Inter` | `22px` | `500` | `1.3` | `未指定` |
| `heading-5` | `Inter` | `18px` | `500` | `1.4` | `未指定` |
| `subtitle` | `Inter` | `18px` | `400` | `1.5` | `未指定` |
| `body-md` | `Inter` | `16px` | `400` | `1.55` | `未指定` |
| `body-md-medium` | `Inter` | `16px` | `500` | `1.55` | `未指定` |
| `body-sm` | `Inter` | `14px` | `400` | `1.5` | `未指定` |
| `body-sm-medium` | `Inter` | `14px` | `500` | `1.5` | `未指定` |
| `caption` | `Inter` | `13px` | `400` | `1.4` | `未指定` |
| `caption-bold` | `Inter` | `13px` | `600` | `1.4` | `未指定` |
| `micro` | `Inter` | `12px` | `500` | `1.4` | `未指定` |
| `micro-uppercase` | `Inter` | `11px` | `600` | `1.4` | `1px` |
| `button-md` | `Inter` | `14px` | `500` | `1.3` | `未指定` |
| `stat-display` | `PP Editorial Old` | `56px` | `400` | `1.1` | `-1px` |
| `code-md` | `JetBrains Mono` | `14px` | `400` | `1.5` | `未指定` |

### 字体族
**PP Editorial Old** (显示): Mistral 的标志性近无衬线优雅显示字体，用于首屏展示、大数字、编辑部栏目开头。具有略微古典、智慧的气质，与当代产品定位形成对比。备用字体：'Times New Roman', Georgia, serif。

**Inter**（UI正文）：用于正文、导航、按钮、标签、标题的变体字体。备用字体：ui-sans-serif，system-ui，-apple-system，sans-serif。

**JetBrains Mono**（代码）：用于代码块和IDE示意图的等宽字体。备用字体：'SF Mono'，Menlo，Consolas，monospace。

### 层级

| 令牌 | 尺寸 | 字重 | 行高 | 字距 | 字体族 | 使用场景 |
|---|---|---|---|---|---|---|
| `{typography.hero-display}` | 84px | 400 | 1.05 | -1.5px | PP Editorial Old | 首屏主视觉（“前沿AI。尽在掌握。”） |
| `{typography.display-lg}` | 64px | 400 | 1.10 | -1px | PP Editorial Old | 小节开头 |
| `{typography.heading-1}` | 52px | 400 | 1.15 | -0.5px | PP Editorial Old | 页面标题（“与团队联系。”） |
| `{typography.stat-display}` | 56px | 400 | 1.10 | -1px | PP Editorial Old | 数据提示（“75%”） |
| `{typography.heading-2}` | 36px | 500 | 1.20 | -0.5px | Inter | 子章节标题 |
| `{typography.heading-3}` | 28px | 500 | 1.25 | 0 | Inter | 卡片标题 |
| `{typography.heading-4}` | 22px | 500 | 1.30 | 0 | Inter | 功能卡片标题 |
| `{typography.heading-5}` | 18px | 500 | 1.40 | 0 | Inter | 较小的卡片标题 |
| `{typography.subtitle}` | 18px | 400 | 1.50 | 0 | Inter | 首屏副标题、引言正文 |
| `{typography.body-md}` | 16px | 400 | 1.55 | 0 | Inter | 主要正文文本 |
| `{typography.body-md-medium}` | 16px | 500 | 1.55 | 0 | Inter | 正文强调文本 |
| `{typography.body-sm}` | 14px | 400 | 1.50 | 0 | Inter | 次要正文 |
| `{typography.body-sm-medium}` | 14px | 500 | 1.50 | 0 | Inter | 主侧边栏、按钮标签 |
| `{typography.caption}` | 13px | 400 | 1.40 | 0 | Inter | 辅助文本 |
| `{typography.caption-bold}` | 13px | 600 | 1.40 | 0 | Inter | 标签标签 |
| `{typography.micro}` | 12px | 500 | 1.40 | 0 | Inter | 页脚细小文字 |
| `{typography.micro-uppercase}` | 11px | 600 | 1.40 | 1px | Inter | 小标题文字 |
| `{typography.button-md}` | 14px | 500 | 1.30 | 0 | Inter | 按钮标签 |
| `{typography.code-md}` | 14px | 400 | 1.50 | 0 | JetBrains Mono | 代码块 |

### 排版原则
- **编辑类/无衬线字体搭配** — PP Editorial Old（近衬线、古典风格）锚定首屏视觉展示；Inter（几何无衬线）承担其余内容。对比即是品牌声音。
- **宽松正文间距**（1.55 在 body-md 上）以提升长篇内容的编辑可读性
- **紧密的首屏字间距** (1.05 在 84px 显示器上) 形成杂志级的排版效果
- **负字距** 随尺寸变化而递进 — 显示尺寸使用 -1.5px 到 -0.5px；较小的字头松弛至 0
- **数据展示令牌**（56px 新闻编辑）用于营销数据突出显示（“75% / 80% / 100%”）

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
- **板块节奏**：营销页面使用 `{spacing.section-lg}`（96px）；内容页面收紧至 `{spacing.section}`（64px）
- **卡片内部内边距**：紧凑卡片使用 `{spacing.xl}`（24px）；功能面板和表单面板使用 `{spacing.xxl}`（32px）

### 网格与容器
- 营销页面使用 1280px 最大宽度，搭配 32px 栏间距
- 首屏带使用桌面端 2 列分割（文字在左，日落摄影在右）
- 产品页在首屏主视觉下方使用 3 列特征网格
- 联系页采用 1 列布局，搭配居中的奶油色表单面板（宽度约 ~520px）
- 服务页使用 4 级别卡片布局，搭配奶油色功能面板分隔条

### 空白空间设计哲学
市场界面给予内容充足的空间——`{spacing.hero}`（120px）首屏内边距让山日落摄影充满画面。表单页面则显著收窄：联系表单面板使用 `{spacing.xxl}`（32px）内部边距，字段间距为 `{spacing.md}`（16px）

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

系统整体以扁平化为主，通过摄影元素赋予战略性氛围深度

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0（扁平） | 无阴影；`{colors.hairline-soft}` 边框 | 默认卡片、表格行、表单输入项 |
| 1（微妙） | `rgba(0, 0, 0, 0.04) 0px 1px 2px 0px` | 悬停抬升的卡片 |
| 2（卡片） | `rgba(0, 0, 0, 0.04) 0px 4px 12px 0px` | 标准特征卡片 |
| 3（预览图） | `rgba(0, 0, 0, 0.08) 0px 12px 24px -4px` | IDE 预览图，代码编辑器边框 |
| 4（弹窗） | `rgba(0, 0, 0, 0.12) 0px 16px 48px -8px` | 弹窗，下拉菜单 |

### 装饰性深度
- Mistral 首屏的氛围深度源自摄影风格的山景日落画面——自然光渐变完成效果
- “日落条纹”结尾带通过多级渐变（红 → 橙 → 黄 → 奶油色）营造深度
- IDE / 代码原型使用深色画布背景，并带有细微的阴影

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
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 4px | 小型标签、微控件 |
| `{rounded.sm}` | 6px | 折扣标签，简洁界面 |
| `{rounded.md}` | 8px | 按钮、输入框、搜索胶囊、代码块 |
| `{rounded.lg}` | 12px | 卡片、弹窗、面板（主导的卡片圆角） |
| `{rounded.xl}` | 16px | 更大的功能面板 |
| `{rounded.xxl}` | 20px | 精选强调卡片 |
| `{rounded.full}` | 9999px | 状态标签，胶囊标签页（使用极少——大多数按钮并非胶囊形） |

圆角尺度沉稳且具编辑性——Mistral 不使用胶囊按钮。`{rounded.md}` (8px) 用于按钮，`{rounded.lg}` (12px) 用于卡片，`{rounded.full}` 专用于标签和罕见的胶囊标签页。

### 摄影几何
- 首屏摄影采用全屏大气的山景日落画面，无内部构图
- IDE/代码示意图在深色画布上呈现 `{rounded.lg}` (12px) 圆角
- 客户Logo墙以一致的 60–80px 高度并列展示文字标志
- 产品图片（Le Studio 示意图、代理UI示意图）置于 `{rounded.lg}` 面板中，带有细微边框

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“切换提示词格式”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 10px 20px` |
| `button-primary-pressed` | `背景色 {colors.primary-deep} · 文字色 {colors.on-primary}` |
| `button-primary-disabled` | `背景色 {colors.hairline} · 文字色 {colors.muted}` |
| `button-cream` | `背景色 {colors.cream} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 10px 20px · 边框 1px solid {colors.beige-deep}` |
| `button-dark` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 10px 20px` |
| `button-secondary` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 10px 20px · 边框 1px solid {colors.hairline-strong}` |
| `button-on-cream` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 10px 20px · 边框 1px solid {colors.beige-deep}` |
| `button-link` | `背景色 transparent · 文字色 {colors.primary} · 排版 {typography.body-sm-medium} · 内边距 0` |
| `card-base` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline-soft}` |
| `card-feature` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 1px solid {colors.hairline-soft}` |
| `card-cream` | `背景色 {colors.cream} · 文字色 {colors.ink} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 1px solid {colors.beige-deep}` |
| `card-cream-soft` | `背景色 {colors.surface-cream-soft} · 文字色 {colors.ink} · 圆角 {rounded.lg} · 内边距 {spacing.xxl}` |
| `card-feature-product` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 1px solid {colors.hairline-soft} · 阴影 rgba(0, 0, 0, 0.04) 0px 4px 12px` |
| `card-photographic` | `背景色 {colors.surface-code} · 文字色 {colors.on-dark} · 圆角 {rounded.lg} · 内边距 0` |
| `pricing-card` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 1px solid {colors.hairline-soft}` |
| `pricing-card-featured` | `背景色 {colors.cream} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 2px solid {colors.primary}` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md} · 边框 1px solid {colors.hairline-strong} · 高度 44px` |
| `text-input-focused` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框 2px solid {colors.primary}` |
| `text-area` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.md} · 边框 1px solid {colors.hairline-strong}` |
| `contact-form-panel` | `背景色 {colors.cream} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 1px solid {colors.beige-deep}` |
| `pill-tab` | `背景色 {colors.canvas} · 文字色 {colors.steel} · 排版 {typography.body-sm-medium} · 圆角 {rounded.full} · 内边距 {spacing.xs} {spacing.md} · 边框 1px solid {colors.hairline}` |
| `pill-tab-active` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 圆角 {rounded.full} · 边框 1px solid {colors.ink}` |
| `segmented-tab` | `背景色 transparent · 文字色 {colors.steel} · 排版 {typography.body-sm-medium} · 内边距 {spacing.sm} {spacing.md} · 边框 0 0 2px transparent solid` |
| `segmented-tab-active` | `背景色 transparent · 文字色 {colors.primary} · 排版 {typography.body-sm-medium} · 边框 0 0 2px {colors.primary} solid` |
| `badge-orange` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `badge-cream` | `背景色 {colors.cream-deeper} · 文字色 {colors.ink} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `badge-dark` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `promo-banner` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 排版 {typography.body-sm-medium} · 内边距 {spacing.sm} {spacing.md}` |
| `hero-band-sunset` | `背景色 {colors.sunshine-700} · 文字色 {colors.ink} · 圆角 0 · 内边距 {spacing.hero}` |
| `sunset-stripe-band` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 圆角 0 · 内边距 {spacing.lg} 0` |
| `cta-banner-cream` | `背景色 {colors.cream} · 文字色 {colors.ink} · 圆角 {rounded.lg} · 内边距 {spacing.section}` |
| `code-block` | `背景色 {colors.surface-code} · 文字色 {colors.on-dark} · 排版 {typography.code-md} · 圆角 {rounded.md} · 内边距 {spacing.md}` |
| `code-block-header` | `背景色 {colors.surface-code} · 文字色 {colors.on-dark-muted} · 排版 {typography.caption} · 内边距 {spacing.xs} {spacing.md} · 边框 0 0 1px rgba(255,255,255,0.08) solid` |
| `feature-icon-tile` | `背景色 {colors.cream} · 圆角 {rounded.md} · 内边距 {spacing.md} · 边框 1px solid {colors.beige-deep}` |
| `industry-tile` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline-soft}` |
| `stat-cell` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.stat-display} · 内边距 {spacing.lg}` |
| `customer-testimonial-card` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 1px solid {colors.hairline-soft}` |
| `logo-wall-item` | `背景色 transparent · 文字色 {colors.steel} · 排版 {typography.body-md-medium} · 内边距 {spacing.lg}` |
| `faq-accordion-item` | `背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.xl} · 边框 0 0 1px {colors.hairline} solid` |
| `footer-region` | `背景色 {colors.footer-cream} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 内边距 {spacing.section} {spacing.xxl}` |
| `footer-link` | `背景色 transparent · 文字色 {colors.primary} · 排版 {typography.body-sm} · 内边距 {spacing.xxs} 0` |
| `app-store-badge` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 排版 {typography.caption-bold} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md}` |

> 根据无悬停政策，悬停状态未作文档。仅保留默认和按下/激活状态。

### 按钮

**`button-primary`** — 饱和橙色主操作按钮，为主要行动。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体 `{typography.button-md}`，内边距 `10px 20px`，圆角 `{rounded.md}`。
- 按下状态背景 `button-primary-pressed` 深化为 `{colors.primary-deep}`。
- 禁用状态 `button-primary-disabled` 使用 `{colors.hairline}` 背景和 `{colors.muted}` 文字。

**`button-cream`** — 温暖奶油黄次级操作，常见于奶油色背景区域。
- 背景 `{colors.cream}`，文字 `{colors.ink}`，边框 `1px solid {colors.beige-deep}`，字体 `{typography.button-md}`，内边距 `10px 20px`，圆角 `{rounded.md}`。

**`button-dark`** — 奶油色背景上深色/黑色主操作按钮。
- 背景 `{colors.ink}`，文字 `{colors.on-dark}`，字体 `{typography.button-md}`，内边距 `10px 20px`，圆角 `{rounded.md}`。

**`button-secondary`** — 空心次级操作。
- 背景透明，文字 `{colors.ink}`，边框 `1px solid {colors.hairline-strong}`，字体 `{typography.button-md}`，内边距 `10px 20px`，圆角 `{rounded.md}`。

**`button-on-cream`** — 白色按钮置于奶油色调背景上。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，边框 `1px solid {colors.beige-deep}`，字体 `{typography.button-md}`，内边距 `10px 20px`，圆角 `{rounded.md}`。

**`button-link`** — 行内橙色文字链接。
- 背景透明，文字 `{colors.primary}`，字体 `{typography.body-sm-medium}`，内边距 `0`。激活时带下划线。

### 卡片与容器

**`card-base`** — 标准内容卡片。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xl}`，边框 `1px solid {colors.hairline-soft}`。

**`card-feature`** — 白色特性卡片，内边距更大。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`，边框 `1px solid `{colors.hairline-soft}`

**`card-cream`** — 温暖的奶油黄色特性卡片（服务层级、权益提示）。
- 背景 `{colors.cream}`，文字 `{colors.ink}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`，边框 `1px solid {colors.beige-deep}`。

**`card-cream-soft`** — 更浅的奶油色变体。
- 背景 `{colors.surface-cream-soft}`，文字 `{colors.ink}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`。

**`card-feature-product`** — 产品展示卡片，带有微妙的层级效果。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`，边框 `1px solid {colors.hairline-soft}`，阴影 `rgba(0, 0, 0, 0.04) 0px 4px 12px`。

**`card-photographic`** — 摄影风格产品卡片，深色背景。
- 背景 `{colors.surface-code}`，文字 `{colors.on-dark}`，圆角 `{rounded.lg}`，内边距 `0`（图片填充卡片）。

**`pricing-card`** — 标准定价层级卡片。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`，边框 `1px solid {colors.hairline-soft}`。

**`pricing-card-featured`** — 突出的定价层级（奶油色背景 + 橙色边框）。
- 背景 `{colors.cream}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`，边框 `2px solid {colors.primary}`。

### 输入与表单

**`text-input`** — 标准文本输入框。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，边框 `1px solid {colors.hairline-strong}`，圆角 `{rounded.md}`，内边距 `{spacing.sm} {spacing.md}`，高度 44px。

**`text-input-focused`** — 已激活状态。
- 边框切换为 `2px solid {colors.primary}`。

**`text-area`** — 联系表单的多行文本区域。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，边框 `1px solid {colors.hairline-strong}`，圆角 `{rounded.md}`，内边距 `{spacing.md}`。

**`contact-form-panel`** — 联系页面上的奶油色调表单容器。
- 背景 `{colors.cream}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`，边框 `1px solid {colors.beige-deep}`。包含文本输入框、文本区域、提交按钮 `button-dark`。

### 选项卡

**`pill-tab`** + **`pill-tab-active`** — 胶囊式标签导航（仅在产品页面中少量使用）。
- 未激活状态：背景 `{colors.canvas}`，文字 `{colors.steel}`，边框 `1px solid {colors.hairline}`，内边距 `{spacing.xs} {spacing.md}`，圆角 `{rounded.full}`。
- 激活状态：背景 `{colors.ink}`，文字 `{colors.on-dark}`。

**`segmented-tab`** + **`segmented-tab-active`** — 下划线式标签导航。
- 非激活状态：文字 `{colors.steel}`，透明背景，内边距 `{spacing.sm} {spacing.md}`，无底部边框。
- 激活状态：文本 `{colors.primary}`，2px 底部边框在 `{colors.primary}` 中

### 标签与状态

**`badge-orange`** — 饱和橙色徽章。
- 背景 `{colors.primary}`，文本 `{colors.on-primary}`，字体 `{typography.caption-bold}`，圆角 `{rounded.full}`，内边距 `4px 10px`

**`badge-cream`** — 奶油色标签芯片。
- 背景 `{colors.cream-deeper}`，文本 `{colors.ink}`，字体 `{typography.caption-bold}`，圆角 `{rounded.full}`，内边距 `4px 10px`

**`badge-dark`** — 深色/黑色状态徽章。
- 背景 `{colors.ink}`，文字 `{colors.on-dark}`，字体 `{typography.caption-bold}`，圆角 `{rounded.full}`，内边距 `4px 10px`。

**`promo-banner`** — 粘性黑色促销条，位于顶部导航条上方。
- 背景 `{colors.ink}`，文字 `{colors.on-dark}`，字体 `{typography.body-sm-medium}`，内边距 `{spacing.sm} {spacing.md}`。包含一行文案 + 内嵌 CTA。

### 代码

**`code-block`** — 语法高亮的 IDE 风格代码块（Le Studio 页面原型，代理演示）。
- 背景 `{colors.surface-code}`，文字 `{colors.on-dark}`，字体 `{typography.code-md}`，圆角 `{rounded.md}`，内边距 `{spacing.md}`。

**`code-block-header`** — 代码块上方的标题栏。
- 背景 `{colors.surface-code}`，文字 `{colors.on-dark-muted}`，字体 `{typography.caption}`，内边距 `{spacing.xs} {spacing.md}`，底部边框 `1px solid rgba(255,255,255,0.08)`。

### 文档组件

**`feature-icon-tile`** — 奶油黄色功能图标提示。
- 背景 `{colors.cream}`，圆角 `{rounded.md}`，内边距 `{spacing.md}`，边框 `1px solid {colors.beige-deep}`。

**`industry-tile`** — 解决方案页面网格中的行业垂直标签。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xl}`，边框 `1px solid {colors.hairline-soft}`。

**`stat-cell`** — 数据行单元格（“75% 更多 / 80% 更好”）。
- 背景透明，文字 `{colors.ink}`，字体 `{typography.stat-display}`，内边距 `{spacing.lg}`。

**`customer-testimonial-card`** — 客户引言卡片（用于 Le Studio 和解决方案页面内部）。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`，边框 `1px solid {colors.hairline-soft}`。引文在 `{typography.body-md}`，署名在 `{typography.body-sm}` `{colors.steel}`。

**`logo-wall-item`** — 客户Logo文字标识单元格。
- 背景透明，文字 `{colors.steel}`，字体 `{typography.body-md-medium}`，内边距 `{spacing.lg}`

**`faq-accordion-item`** — 常见问题面板。
- 背景 `{colors.canvas}`，圆角 `{rounded.md}`，内边距 `{spacing.xl}`，底部边框 `1px solid {colors.hairline}`。

**`app-store-badge`** — App Store / Google Play 下载徽章。
- 背景 `{colors.ink}`，文字 `{colors.on-dark}`，字体 `{typography.caption-bold}`，圆角 `{rounded.md}`，内边距 `{spacing.sm} {spacing.md}`。

### 导航

**顶部导航（营销）** — 固定白色栏。
- 背景 `{colors.canvas}`，高度 ~64px，底部边框 `1px solid {colors.hairline-soft}`。
- 左侧：Mistral M 标志 + “MISTRAL AI_” 文字标志 + 水平链接列表（产品、解决方案、研究、博客、客户、公司）。
- 右侧：链接“联系销售” + 黑色胶囊形“试用 Studio”主操作按钮。

### 标志性组件

**`hero-band-sunset`** — 氛围感日落主视觉带。
- 背景渐变 `linear-gradient(135deg, {colors.sunshine-700} 0%, {colors.sunshine-900} 60%, {colors.primary} 100%)` 覆盖在摄影风格的山脉风景上。
- 布局：左侧主标题 `{typography.hero-display}`（{colors.ink}），副标题 `{typography.subtitle}`（{colors.ink-tint}），按钮行（`button-dark` + `button-secondary`），右侧氛围感山脉摄影作品。

**`sunset-stripe-band`** — 每页底部的水平收尾带。
- 多段渐变：`{colors.primary}` → `{colors.sunshine-700}` → `{colors.sunshine-500}` → `{colors.yellow-saturated}` → `{colors.cream}`。
- 内边距 `{spacing.lg} 0`。横跨全宽，位于页脚之上。这是品牌最易识别的标志性元素。

**`cta-banner-cream`** — 页脚底部的主操作带，背景为米色。
- 背景 `{colors.cream}`，文字 `{colors.ink}`，圆角 `{rounded.lg}`，内边距 `{spacing.section}`。“AI的下一章属于你”主标题 `{typography.heading-1}`（PP Editorial Old），下方为按钮行。

**`footer-region`** — 带米色色调的多列页脚。
- 背景 `{colors.footer-cream}`，内边距 `{spacing.section} {spacing.xxl}`。
- 5列链接网格（为何选择Mistral / 探索 / 构建 / 法律 + 品牌标志列）
- 底部：语言选择器 + 社交图标

**`footer-link`** — 个体页脚链接
- 背景透明，文字 `{colors.primary}`，字体 `{typography.body-sm}`，内边距 `{spacing.xxs} 0`

## 设计建议与禁忌

> **中文导读**　应用到模型发布时，保持“暖米落日渐变风”的视觉层次。用于紧凑工单前，先复核信息密度与主操作的可见性。

### 做
- 仅将 `{colors.primary}`（饱和橙色）用于主操作按钮和激活状态
- 在每页底部使用**夕阳条纹带**——这是品牌的最显著标志
- 配对 PP 编辑部旧体（显示字体）与 Inter（UI 字体）——绝不以通用替代字体替换任一
- 一致地将 `{rounded.md}`（8px）应用于按钮，`{rounded.lg}`（12px）应用于卡片
- 使用奶油黄色界面底色（{colors.cream}）用于表单面板、功能卡片和页脚
- 将首屏主视觉锚定在摄影化的山景日落画面（或其视觉等效——大气渐变天空）
- 使用数据展示令牌（PP 编辑部 56px）用于数据提示，以保持编辑风格

### 不做
- 不使用胶囊形按钮（`{rounded.full}`）——Mistral 的几何形态沉稳且具编辑性，而非玩味
- 不引入橙色/黄色/奶油色日落色系之外的额外强调色
- 不将首屏行高降低至 1.05 以下——编辑类显示需要这种杂志级的紧凑感
- 不要将 PP Editorial 旧版首屏主视觉替换成 Inter — 编辑类/无衬线风格的对比是品牌特征
- 不要在扁平化文档卡片上添加厚重阴影；阴影效果应保留于 IDE 模拟图中
- 不要从任何页面底部移除夕阳条带 — 它是品牌连续性元素

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点
| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端（小屏） | < 480px | 单列布局。首屏主视觉缩放至 40px（PP Editorial）。胶囊导航折叠为汉堡菜单。价格层级堆叠 1-列。|
| 移动端（大屏） | 480 – 767px | 功能卡片 2-列排列。首屏主视觉缩放至 52px。|
| 平板 | 768 – 1023px | 2 列功能网格布局。胶囊标签导航恢复。首屏主视觉 64px。|
| 台式机 | 1024 – 1279px | 多列布局。首屏主视觉 76px。统计行占据全宽。|
| 宽屏台式机 | ≥ 1280px | 完整呈现 84px 首屏主视觉。|

### 触摸目标
- 按钮渲染高度为 40–44px（有效高度）—— 符合 WCAG AAA 标准，配 `10px 20px` 垂直间距
- 表单输入框的高度为 44px
- 胶囊标签渲染高度约为 ~32px —— 在移动端提升至 44px

### 压缩策略
- **促销横幅** 保持全宽；在 < 480px 时截断
- **顶部导航** 在低于 1024px 时收起为汉堡菜单
- **首屏主视觉带**：2 列首屏主视觉（文本 + 摄影）在 < 1024px 时折叠为堆叠布局
- **价格层级**：4 列桌面 → 2 列平板 → 1 列移动端
- **统计行**：3 列 → 在 < 768px 时堆叠
- **首屏主视觉字体**：84px → 64px → 52px → 40px
- **页脚**：5列桌面端 → 3列平板端 → 1列移动端折叠
- **日落条纹带** 在所有断点上保持全宽

### 图片行为
- 山景日落摄影使用 16:9 比例，并保持全屏缩放
- IDE 模拟图保持在各断点上的宽高比一致
- 客户logo墙以一致的 60–80px 高度展示文字标志

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件
2. 直接引用组件名称和令牌 (`{colors.primary}`, `{component-name}-pressed`)
3. 编辑后运行 `npx @google/design.md lint DESIGN.md`
4. 新增变体作为独立的 `components:` 条目
5. 正文默认使用 `{typography.body-md}`，强调文本使用 `{typography.subtitle}`。首屏主视觉使用 `{typography.hero-display}`（PP Editorial Old）
6. 将 `{colors.primary}` 限制在主操作按钮、激活状态以及日落条纹带中
7. 卡片使用 `{rounded.lg}`（12px），按钮使用 `{rounded.md}`（8px）。胶囊形按钮（`{rounded.full}`）仅用于徽章
8. 每页mockup的底部始终包含日落条纹带组件

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- 特定深色模式令牌值未公开；品牌尚未发布正式的深色模式配色方案
- 动画/过渡时长未提取；建议 150–200ms ease 用于悬停/聚焦状态的过渡
- 表单验证成功状态除默认外未明确捕获
- 日落条纹带渐变停点为近似值——实际值在各页面间可能略有差异，但视觉节奏保持一致

## 设计词元原值

```yaml
---
version: alpha
name: Mistral-AI-design-analysis
description: Mistral AI brands itself with a singular signature — atmospheric sunset gradients (mustard, orange, deep red) layered over photography of mountains, plus a horizontal "sunset stripe" bar that closes every page. The system pairs warm cream-yellow surfaces ({colors.cream}) with a saturated orange primary CTA ({colors.primary}) and uses an elegant near-serif voice for hero displays. Coverage spans homepage (Frontier AI hero), Le Studio product page, Coding solutions, news article surfaces, contact form, and services tier page — all anchored by the signature gradient closing band.

colors:
  primary: "#fa520f"
  primary-deep: "#cc3a05"
  on-primary: "#ffffff"
  sunshine-300: "#ffd06a"
  sunshine-500: "#ffb83e"
  sunshine-700: "#ffa110"
  sunshine-800: "#ff8105"
  sunshine-900: "#ff8a00"
  yellow-saturated: "#ffd900"
  cream: "#fff8e0"
  cream-light: "#fffaeb"
  cream-deeper: "#fff0c2"
  beige-deep: "#e6d5a8"
  block-5: "#ffe295"
  block-6: "#ffd900"
  block-7: "#ff8105"
  ink: "#1f1f1f"
  ink-tint: "#3d3d3d"
  charcoal: "#2c2c2c"
  slate: "#4a4a4a"
  steel: "#6a6a6a"
  stone: "#8a8a8a"
  muted: "#a8a8a8"
  hairline: "#e5e5e5"
  hairline-soft: "#ededed"
  hairline-strong: "#c7c7c7"
  canvas: "#ffffff"
  surface: "#fafafa"
  surface-cream: "#fff8e0"
  surface-cream-soft: "#fffaeb"
  surface-code: "#1c1c1e"
  on-dark: "#ffffff"
  on-dark-muted: "#a8a8a8"
  on-cream: "#1f1f1f"
  footer-cream: "#fff8e0"
  link: "#fa520f"

typography:
  hero-display:
    fontFamily: PP Editorial Old
    fontSize: 84px
    fontWeight: 400
    lineHeight: 1.05
    letterSpacing: -1.5px
  display-lg:
    fontFamily: PP Editorial Old
    fontSize: 64px
    fontWeight: 400
    lineHeight: 1.10
    letterSpacing: -1px
  heading-1:
    fontFamily: PP Editorial Old
    fontSize: 52px
    fontWeight: 400
    lineHeight: 1.15
    letterSpacing: -0.5px
  heading-2:
    fontFamily: Inter
    fontSize: 36px
    fontWeight: 500
    lineHeight: 1.20
    letterSpacing: -0.5px
  heading-3:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: 500
    lineHeight: 1.25
  heading-4:
    fontFamily: Inter
    fontSize: 22px
    fontWeight: 500
    lineHeight: 1.30
  heading-5:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 500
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
    lineHeight: 1.55
  body-md-medium:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.55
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
    letterSpacing: 1px
  button-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.30
  stat-display:
    fontFamily: PP Editorial Old
    fontSize: 56px
    fontWeight: 400
    lineHeight: 1.10
    letterSpacing: -1px
  code-md:
    fontFamily: JetBrains Mono
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.50

rounded:
  xs: 4px
  sm: 6px
  md: 8px
  lg: 12px
  xl: 16px
  xxl: 20px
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
    rounded: "{rounded.md}"
    padding: "10px 20px"
  button-primary-pressed:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.on-primary}"
  button-primary-disabled:
    backgroundColor: "{colors.hairline}"
    textColor: "{colors.muted}"
  button-cream:
    backgroundColor: "{colors.cream}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: "10px 20px"
    border: "1px solid {colors.beige-deep}"
  button-dark:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: "10px 20px"
  button-secondary:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: "10px 20px"
    border: "1px solid {colors.hairline-strong}"
  button-on-cream:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: "10px 20px"
    border: "1px solid {colors.beige-deep}"
  button-link:
    backgroundColor: "transparent"
    textColor: "{colors.primary}"
    typography: "{typography.body-sm-medium}"
    padding: "0"
  card-base:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
    border: "1px solid {colors.hairline-soft}"
  card-feature:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    border: "1px solid {colors.hairline-soft}"
  card-cream:
    backgroundColor: "{colors.cream}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    border: "1px solid {colors.beige-deep}"
  card-cream-soft:
    backgroundColor: "{colors.surface-cream-soft}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
  card-feature-product:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    border: "1px solid {colors.hairline-soft}"
    shadow: "rgba(0, 0, 0, 0.04) 0px 4px 12px"
  card-photographic:
    backgroundColor: "{colors.surface-code}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.lg}"
    padding: "0"
  pricing-card:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    border: "1px solid {colors.hairline-soft}"
  pricing-card-featured:
    backgroundColor: "{colors.cream}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    border: "2px solid {colors.primary}"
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
    border: "2px solid {colors.primary}"
  text-area:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.md}"
    border: "1px solid {colors.hairline-strong}"
  contact-form-panel:
    backgroundColor: "{colors.cream}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    border: "1px solid {colors.beige-deep}"
  pill-tab:
    backgroundColor: "{colors.canvas}"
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
    textColor: "{colors.primary}"
    typography: "{typography.body-sm-medium}"
    border: "0 0 2px {colors.primary} solid"
  badge-orange:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  badge-cream:
    backgroundColor: "{colors.cream-deeper}"
    textColor: "{colors.ink}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  badge-dark:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  promo-banner:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm-medium}"
    padding: "{spacing.sm} {spacing.md}"
  hero-band-sunset:
    backgroundColor: "{colors.sunshine-700}"
    textColor: "{colors.ink}"
    rounded: "0"
    padding: "{spacing.hero}"
  sunset-stripe-band:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "0"
    padding: "{spacing.lg} 0"
  cta-banner-cream:
    backgroundColor: "{colors.cream}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
    padding: "{spacing.section}"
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
    border: "0 0 1px rgba(255,255,255,0.08) solid"
  feature-icon-tile:
    backgroundColor: "{colors.cream}"
    rounded: "{rounded.md}"
    padding: "{spacing.md}"
    border: "1px solid {colors.beige-deep}"
  industry-tile:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
    border: "1px solid {colors.hairline-soft}"
  stat-cell:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.stat-display}"
    padding: "{spacing.lg}"
  customer-testimonial-card:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    border: "1px solid {colors.hairline-soft}"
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
    backgroundColor: "{colors.footer-cream}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    padding: "{spacing.section} {spacing.xxl}"
  footer-link:
    backgroundColor: "transparent"
    textColor: "{colors.primary}"
    typography: "{typography.body-sm}"
    padding: "{spacing.xxs} 0"
  app-store-badge:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm} {spacing.md}"
---
```
