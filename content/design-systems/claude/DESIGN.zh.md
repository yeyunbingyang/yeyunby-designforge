# Claude · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　在暖白纸面上以陶橙色提示写作入口。长文留出舒适行距，用短分隔线分组。

Claude.com 是 AI 产品类别中最具温度、最具编辑风格的界面。基础氛围为一个 **带色调的奶油底色**（`{colors.canvas}` — #faf9f5）——明显温暖，刻意避免其他 AI 品牌常用的冷灰白色。标题采用 **粗衬线无衬线字体**（"Copernicus" / Tiempos Headline）字重 400，并带有负字符间距，搭配 **StyreneB / Inter** 正文无衬线字体。这种组合呈现出文学出版物的质感，而非 SaaS 营销页面。

品牌调性源于 **奶油 + 珊瑚色搭配** — 珊瑚色（`{colors.primary}` — #cc785c）是 Anthropic 的标志性强调色，应用于所有主操作按钮、品牌标识以及全屏宣传卡片。珊瑚色温暖，略带沉稳，绝不会使用青色或蓝色 —— 这是对 OpenAI 冷调灰、Google 饱和蓝色以及 Microsoft 企业风青色的刻意反向设计。

系统拥有三种界面底色模式，逐页交替使用：
1. **奶油底面**（`{colors.canvas}`）——正文默认背景
2. **浅奶油卡片**（`{colors.surface-card}`）——功能卡片背景
3. **深海军产品界面**（`{colors.surface-dark}`）——代码编辑器示意图、模型展示卡片、页脚前的CTA、页脚本身

深色界面是Claude展现产品质感的区域——代码块、终端输出、模型对比表格、代理流程图。奶油到深色的对比构成了页面的节奏感。

**关键特性：**
- 温暖的奶油底面（`{colors.canvas}` — #faf9f5），搭配深色暖墨文字（`{colors.ink}` — #141413）。品牌最具代表性的配色选择。
- 珊瑚色主操作按钮（`{colors.primary}` — #cc785c）。仅少量用于单个按钮，广泛应用于全屏珊瑚色宣传卡片上。
- 使用 Copernicus / Tiempos Headline 字体，字重 400，负字距，呈现粗衬线无衬线标题。搭配人文主义无衬线正文，形成具有文学编辑风格的语感。
- 深海军蓝产品示意图卡片（`{colors.surface-dark}` — #181715），承载代码块、终端面板、模型对比数据 — 品牌以真实产品外观呈现，而非抽象化营销插图。
- 浅奶油色特性卡片（`{colors.surface-card}` — #efe9de）—— 比画布色略深，用于内容驱动的特性说明。
- Anthropic 轮辐式标志 — 一个小型黑色星形符号（4-辐轮辐）—— 作为品牌文字标志前缀，也作为内容标记出现。
- 边界圆角具有层级结构：`{rounded.md}` (8px) 用于按钮和输入框，`{rounded.lg}` (12px) 用于内容和产品卡片，`{rounded.xl}` (16px) 用于首屏视觉容器，`{rounded.pill}` 用于徽章。
- 段落节奏 `{spacing.section}` (96px) — 现代 SaaS 标准。内部卡片内边距始终保持充裕，为 `{spacing.xl}` (32px)。

## 配色

> **中文导读**　先看主色 `#cc785c`，再对照以下色值在背景、文字和操作中的分工。`primary`（#cc785c）、`primary-active`（#a9583e）、`primary-disabled`（#e6dfd8）、`ink`（#141413）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#cc785c` | `主要操作` |
| `primary-active` | `#a9583e` | `主要操作` |
| `primary-disabled` | `#e6dfd8` | `主要操作` |
| `ink` | `#141413` | `文字与图形` |
| `body` | `#3d3d3a` | `正文` |
| `body-strong` | `#252523` | `正文` |
| `muted` | `#6c6a64` | `次要信息` |
| `muted-soft` | `#8e8b82` | `次要信息` |
| `hairline` | `#e6dfd8` | `细边线` |
| `hairline-soft` | `#ebe6df` | `细边线` |
| `canvas` | `#faf9f5` | `画布` |
| `surface-soft` | `#f5f0e8` | `界面表面` |
| `surface-card` | `#efe9de` | `界面表面` |
| `surface-cream-strong` | `#e8e0d2` | `界面表面` |
| `surface-dark` | `#181715` | `界面表面` |
| `surface-dark-elevated` | `#252320` | `界面表面` |
| `surface-dark-soft` | `#1f1e1b` | `界面表面` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `on-dark` | `#faf9f5` | `对应背景上的前景色` |
| `on-dark-soft` | `#a09d96` | `对应背景上的前景色` |
| `accent-teal` | `#5db8a6` | `强调` |
| `accent-amber` | `#e8a55a` | `强调` |
| `success` | `#5db872` | `成功` |
| `warning` | `#d4a017` | `警告` |
| `error` | `#c64545` | `错误` |

### 品牌与强调色
- **珊瑚色 / 主要色** (`{colors.primary}` — #cc785c)：Anthropic 的标志性温暖珊瑚色。用于所有主操作按钮背景、全屏填充的珊瑚色提示卡片，以及品牌文字标志的强调色。在 Anthropic 标志之外，这是最被识别的颜色。
- **珊瑚活跃态** (`{colors.primary-active}` — #a9583e): 按压/悬停时变深的版本。
- **珊瑚禁用态** (`{colors.primary-disabled}` — #e6dfd8): 一种去饱和的米色调禁用状态。
- **强调青色** (`{colors.accent-teal}` — #5db8a6): 在次要产品表面少量使用（终端状态指示器、连接页面中的“活跃连接”小点）。
- **强调琥珀色** (`{colors.accent-amber}` — #e8a55a): 一种微小的暖色调，用于分类徽章和行内高亮。

### 界面底色
- **画布色** (`{colors.canvas}` — #faf9f5): 页面默认背景。带米色调——温暖，刻意不使用纯白色。
- **表面柔和** (`{colors.surface-soft}` — #f5f0e8): 区段分隔线，非常柔和的条带背景。
- **表面卡片** (`{colors.surface-card}` — #efe9de): 功能卡片、内容卡片。比画布色深一级。
- **表面米色强** (`{colors.surface-cream-strong}` — #e8e0d2): 一种最深的米色变体，用于特定分类标签和强调区条带。
- **表面深色** (`{colors.surface-dark}` — #181715): 代码编辑器模拟图、模型展示卡片、页脚。主要深色背景。
- **表面深色提升态** (`{colors.surface-dark-elevated}` — #252320): 深色条带内部的提升卡片（模拟图中的设置面板）。
- **表面深色柔和** (`{colors.surface-dark-soft}` — #1f1e1b): 略微变亮的深色，用于大深色卡片内的代码块背景。
- **极细线** (`{colors.hairline}` — #e6dfd8)：在米色背景上的 1px 边框色调。与 `{colors.primary-disabled}` 的十六进制值相同 — 边框看起来像是一个层级步骤，而非墨线。
- **细线柔和** (`{colors.hairline-soft}` — #ebe6df): 在同一区域内使用的几乎不可见的分隔线。

### 文字
- **墨色** (`{colors.ink}` — #141413): 所有标题和主要文本。暖色调深色，略偏离纯黑色。
- **正文强** (`{colors.body-strong}` — #252523): 强调段落、导语文本。
- **正文** (`{colors.body}` — #3d3d3a): 默认的行文本颜色。
- **弱化** (`{colors.muted}` — #6c6a64): 副标题、面包屑导航、靠近页脚的次要文本。
- **弱化柔和** (`{colors.muted-soft}` — #8e8b82): 标题说明、小字印刷、版权行。
- **在主色上** (`{colors.on-primary}` — #ffffff): 在珊瑚色按钮上的文本。
- **在深色背景上** (`{colors.on-dark}` — #faf9f5): 在深色背景上使用的奶油调白色（呼应画布色调）。
- **在深色背景上柔和** (`{colors.on-dark-soft}` — #a09d96): 页脚正文文本、深色原型中的次要标签。

### 语义色
- **成功** (`{colors.success}` — #5db872): 绿色状态点、"可用"指示器。
- **警告** (`{colors.warning}` — #d4a017): 警告提示（在营销界面中较少出现）。
- **错误** (`{colors.error}` — #c64545): 验证错误。

## 字体排版

> **中文导读**　标题样张使用 `Copernicus, Tiempos Headline, serif`，字号 `64px`，字重 `400`，行高 `1.05`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `Copernicus, Tiempos Headline, serif` | `64px` | `400` | `1.05` | `-1.5px` |
| `display-lg` | `Copernicus, Tiempos Headline, serif` | `48px` | `400` | `1.1` | `-1px` |
| `display-md` | `Copernicus, Tiempos Headline, serif` | `36px` | `400` | `1.15` | `-0.5px` |
| `display-sm` | `Copernicus, Tiempos Headline, serif` | `28px` | `400` | `1.2` | `-0.3px` |
| `title-lg` | `StyreneB, Inter, sans-serif` | `22px` | `500` | `1.3` | `0` |
| `title-md` | `StyreneB, Inter, sans-serif` | `18px` | `500` | `1.4` | `0` |
| `title-sm` | `StyreneB, Inter, sans-serif` | `16px` | `500` | `1.4` | `0` |
| `body-md` | `StyreneB, Inter, sans-serif` | `16px` | `400` | `1.55` | `0` |
| `body-sm` | `StyreneB, Inter, sans-serif` | `14px` | `400` | `1.55` | `0` |
| `caption` | `StyreneB, Inter, sans-serif` | `13px` | `500` | `1.4` | `0` |
| `caption-uppercase` | `StyreneB, Inter, sans-serif` | `12px` | `500` | `1.4` | `1.5px` |
| `code` | `JetBrains Mono, ui-monospace, monospace` | `14px` | `400` | `1.6` | `0` |
| `button` | `StyreneB, Inter, sans-serif` | `14px` | `500` | `1` | `0` |
| `nav-link` | `StyreneB, Inter, sans-serif` | `14px` | `500` | `1.4` | `0` |

### 字体族
系统以 **Copernicus**（或 **Tiempos Headline** 作为替代）作为标题文字的粗衬线无衬线字体，以 **StyreneB**（或 **Inter** 作为替代）作为正文、导航和 UI 标签的人体无衬线字体。**JetBrains Mono** 负责代码块。备用字体栈在显示文本中使用 `Tiempos Headline, Garamond, "Times New Roman", serif`，在正文内容中使用 `Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif`。

显示与正文的区分是编辑层面的：
- Copernicus 衬线字体（字重 400，负字距）→ h1、h2、h3、首屏主视觉
- StyreneB 无衬线字体（字重 400-500）→ 正文、导航、按钮、副标题、标签
- JetBrains Mono → 所有代码块和终端文本

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 64px | 400 | 1.05 | -1.5px | 首页 h1（“遇见你的思维伙伴”）—— Copernicus 衬线字体 |
| `{typography.display-lg}` | 48px | 400 | 1.1 | -1px | 小节标题 — Copernicus |
| `{typography.display-md}` | 36px | 400 | 1.15 | -0.5px | 子小节标题、模型名称 — Copernicus |
| `{typography.display-sm}` | 28px | 400 | 1.2 | -0.3px | 价格层级名称、提示标题 — Copernicus |
| `{typography.title-lg}` | 22px | 500 | 1.3 | 0 | 价格计划大小标签 — StyreneB |
| `{typography.title-md}` | 18px | 500 | 1.4 | 0 | 功能卡片标题、简介段落 |
| `{typography.title-sm}` | 16px | 500 | 1.4 | 0 | 连接器卡片标题、列表标签 |
| `{typography.body-md}` | 16px | 400 | 1.55 | 0 | 默认运行文本 — StyreneB |
| `{typography.body-sm}` | 14px | 400 | 1.55 | 0 | 尾部正文，细小字脚注 |
| `{typography.caption}` | 13px | 500 | 1.4 | 0 | 标签文字，图注 |
| `{typography.caption-uppercase}` | 12px | 500 | 1.4 | 1.5px | 分类标签，“新品”徽章 |
| `{typography.code}` | 14px | 400 | 1.6 | 0 | 代码块 — JetBrains Mono |
| `{typography.button}` | 14px | 500 | 1.0 | 0 | 普通按钮标签 |
| `{typography.nav-link}` | 14px | 500 | 1.4 | 0 | 顶部导航菜单项 |

### 排版原则
显示尺寸使用字重 400（常规），绝不使用粗体。负字符间距（-0.3 到 -1.5px）至关重要——没有它，Copernicus 会显得品牌不符。衬线字体赋予 Anthropic 一种文学性、思辨性的语调；切换为无衬线显示会使 Claude 与其他 AI 工具无异。

正文类型保持段落使用字重 400，标签和强调语句使用字重 500。无衬线正文采用人文主义风格（StyreneB）——绝不能使用几何风格。Inter 因其相似的人文主义比例可作为替代；Helvetica 或 Arial 会过于中性，破坏温暖的编辑风格。

### 关于字体替代方案
如果 Copernicus / Tiempos Headline 无法使用，**Cormorant Garamond** 字重 500、字距 -0.02em 是最接近的开源近似方案。**EB Garamond** 为备用方案。对于 StyreneB，**Inter** 是最接近的匹配——两者均为专为屏幕阅读设计的人体主义无衬线字体。**Söhne** 是另一种可选替代方案，但需获得授权。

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
- **节区内边距：** `{spacing.section}` (96px) — 现代 SaaS 风格的节奏。
- **卡片内部边距：** `{spacing.xl}` (32px) 用于功能卡片、定价层级卡片、模型对比卡片；`{spacing.lg}` (24px) 用于代码窗口卡片和连接器卡片。
- **提示/CTA 区域：** `{spacing.xxl}` (48px) 位于珊瑚色提示卡片内部；64px 位于较大深色 CTA 区域内部。

### 网格与容器
- **最大内容宽度：** 约 1200px，居中对齐。
- **正文内容：** 单列 12 网格；首屏常采用 6/6 分栏布局（标题左，插图右）。
- **特性卡片网格：** 桌面端 3 列以上，平板端 2 列以上，移动端 1 列以上。
- **连接器卡片网格：** 在桌面端为 4 列或 6 列，在平板端为 2 列，在移动端为 1 列。
- **定价网格：** 在桌面端为 3 列（通常为免费 / 专业 / 团队 / 企业层级），在移动端为 1 列。

### 空白空间设计哲学
奶白色画布 + 古体显示字体 + 充足的内部内边距，营造出杂志式节奏——Claude 的阅读体验更像是一篇长篇杂志专栏，而非营销模板。各板块之间的空白间距始终保持 96px；卡片内部的空白空间充裕 (32px)，让文字有呼吸的空间。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 平面 | 无阴影，无边框 | 正文区域、顶部导航、首屏主视觉板块 |
| 轻柔的发线 | 1px `{colors.hairline}` 边框 | 输入框、次级导航，偶尔出现在卡片中 |
| 奶白色卡片 | `{colors.surface-card}` 背景——无阴影 | 特色卡片、内容卡片 |
| 深色界面卡片 | `{colors.surface-dark}` 背景——无阴影 | 代码编辑器示意图、模型展示卡片 |
| 轻微的外阴影 | 低透明度的浅影 | 悬停提升状态（系统仅使用 `0 1px 3px rgba(20,20,19,0.08)` 极少） |

层级设计哲学是 **以色块优先，阴影罕见**。大部分深度来自奶白与深色界面的对比。阴影使用极简。深色界面的示意图自带内部产品细节（如代码编辑器的滚动条、行号、语法高亮），无需依赖外部阴影即可增强表现力。

### 装饰性深度
- Anthropic 的尖刺标记图形 (4-辐条星形) 出现在品牌标志中作为小黑点，且在内容中作为内容标记使用。
- 代码编辑器mockup自带内部深度：语法高亮文本使用柔和的蓝色/橙色/灰色，行号使用`{colors.muted-soft}`，底部状态栏使用`{colors.surface-dark-elevated}`。
- 部分首屏插图采用简单的线稿，珊瑚色与深海军蓝描边，背景为米色——极简，具有手绘感，绝不会呈现写实效果。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（4px）、`sm`（6px）、`md`（8px）、`lg`（12px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `4px` |
| `sm` | `6px` |
| `md` | `8px` |
| `lg` | `12px` |
| `xl` | `16px` |
| `pill` | `9999px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 4px | 专用于徽章强调色和小型下拉菜单 |
| `{rounded.sm}` | 6px | 小型内联按钮、下拉菜单项 |
| `{rounded.md}` | 8px | 标准 CTA 按钮、文本输入框、分类标签页 |
| `{rounded.lg}` | 12px | 内容卡片（功能、定价、代码窗口、模型对比） |
| `{rounded.xl}` | 16px | 首屏插图容器，较大的横幅组件 |
| `{rounded.pill}` | 9999px | 徽章胶囊形按钮、“NEW”标签 |
| `{rounded.full}` | 9999px / 50% | 头像替代项、图标按钮 |

### 摄影与插图
Claude的首屏极少使用摄影。相反，它采用：
- 简单线稿插图，珊瑚色与深海军蓝描边，背景为米色
- 代码编辑器mockup（在开发者导向页面中占主导的“首屏”处理方式）
- 终端输出mockup，使用等宽字体在深色背景上
- 模型对比卡片（Opus / Sonnet / Haiku），配有抽象几何图形缩略图

当使用摄影图片时（罕见——主要为用户见证），头像裁剪为完美圆形，直径为 40px。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“把笔记改写成提纲”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 12px 20px · 高度 40px` |
| `button-primary-active` | `背景色 {colors.primary-active} · 文字色 {colors.on-primary} · 圆角 {rounded.md}` |
| `button-primary-disabled` | `背景色 {colors.primary-disabled} · 文字色 {colors.muted} · 圆角 {rounded.md}` |
| `button-secondary` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 12px 20px · 高度 40px` |
| `button-secondary-on-dark` | `背景色 {colors.surface-dark-elevated} · 文字色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 12px 20px` |
| `button-text-link` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button}` |
| `button-icon-circular` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.full} · size 36px` |
| `text-link` | `背景色 transparent · 文字色 {colors.primary} · 排版 {typography.body-md}` |
| `top-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.nav-link} · 高度 64px` |
| `hero-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-xl} · 内边距 96px` |
| `hero-illustration-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.xl}` |
| `feature-card` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.title-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `product-mockup-card-dark` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.title-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `code-window-card` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.code} · 圆角 {rounded.lg} · 内边距 24px` |
| `model-comparison-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.title-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `pricing-tier-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.title-lg} · 圆角 {rounded.lg} · 内边距 32px` |
| `pricing-tier-card-featured` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.title-lg} · 圆角 {rounded.lg} · 内边距 32px` |
| `callout-card-coral` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.title-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `connector-tile` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.title-sm} · 圆角 {rounded.lg} · 内边距 20px` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 10px 14px · 高度 40px` |
| `text-input-focused` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.md}` |
| `cookie-consent-card` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.body-sm} · 圆角 {rounded.lg} · 内边距 24px` |
| `category-tab` | `背景色 transparent · 文字色 {colors.muted} · 排版 {typography.nav-link} · 内边距 8px 14px · 圆角 {rounded.md}` |
| `category-tab-active` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.nav-link} · 圆角 {rounded.md}` |
| `badge-pill` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.caption} · 圆角 {rounded.pill} · 内边距 4px 12px` |
| `badge-coral` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.caption-uppercase} · 圆角 {rounded.pill} · 内边距 4px 12px` |
| `cta-band-coral` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.display-sm} · 圆角 {rounded.lg} · 内边距 64px` |
| `cta-band-dark` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.display-sm} · 圆角 {rounded.lg} · 内边距 64px` |
| `footer` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark-soft} · 排版 {typography.body-sm} · 内边距 64px` |

### 顶部导航

**`top-nav`** — 奶白色导航栏固定在每页顶部。64px 高，`{colors.canvas}` 背景。左侧带有 Anthropic 的尖标 + “Claude” 字样，中部左侧为水平主菜单（Product、Solutions、Use Cases、Pricing、Research、Company），右侧为“Sign in”文本链接，“Try Claude” `{component.button-primary}`（珊瑚色）。菜单项使用 `{typography.nav-link}`（StyreneB 14px / 500）。

### 按钮

**`button-primary`** — 标志性的珊瑚色 CTA。背景 `{colors.primary}` (#cc785c)，文字 `{colors.on-primary}`（白色），字体 `{typography.button}`（StyreneB 14px / 500），内边距 12px × 20px，高度 40px，圆角 `{rounded.md}`（8px）。激活状态转为 `button-primary-active` 深色，变为 `{colors.primary-active}`（#a9583e）。

**`button-secondary`** — 奶白色按钮，带有细线边框。背景 `{colors.canvas}`，文字 `{colors.ink}`，1px 细线边框，与主按钮保持相同的内边距、高度和圆角。

**`button-secondary-on-dark`** — 用于覆盖 `{colors.surface-dark}` 卡片。背景 `{colors.surface-dark-elevated}`（#252320），文字 `{colors.on-dark}`。始终保持深色——系统永远不会在深色背景上反转为浅色次级状态。

**`button-text-link`** — 内联文本按钮，无背景。用于顶部导航中的“Sign in”以及内联 CTA 链接。

**`button-icon-circular`** — 36px 圆形图标按钮。背景 `{colors.canvas}`，细线边框，图标为墨色。用于轮播图箭头、分享、“view more”等场景。

**`text-link`** — 行内正文链接在 `{colors.primary}`（珊瑚色）中，点击时加下划线；珊瑚色行内链接是系统中最具辨识度的细节之一。

### 卡片与容器

**`hero-band`** — 奶油底色首屏，采用 6-6 网格布局：左侧为 h1 + 副标题 + 按钮行，右侧为首屏插图卡片或产品原型卡片。垂直内边距 `{spacing.section}` (96px)。

**`hero-illustration-card`** — 一个较大的卡片承载首屏右侧元素——有时是奶油背景上的珊瑚描边线条插图，有时是深色代码编辑器原型。背景为 `{colors.canvas}` 或 `{colors.surface-dark}`，取决于上下文，圆角为 `{rounded.xl}` (16px)。

**`feature-card`** — 用于 3 及以上特征网格中。背景为 `{colors.surface-card}`（#efe9de — 略深的奶油色），圆角为 `{rounded.lg}`（12px），内部内边距为 `{spacing.xl}`（32px）。顶部带有小图标，一个 `{typography.title-md}` 标题，以及 `{typography.body-md}` 正文描述。

**`product-mockup-card-dark`** — 深海军蓝卡片展示实际的 Claude 产品界面（聊天界面、代码编辑器、代理控制）。背景为 `{colors.surface-dark}`，圆角为 `{rounded.lg}`，内部内边距为 `{spacing.xl}`（32px）。包含 `{colors.on-dark}` 文字标签以及下方的产品 UI 片段。

**`code-window-card`** — 一个专门的深色卡片，展示带有行号的代码编辑器，使用 `{typography.code}`（JetBrains Mono）进行语法高亮的代码，下方有时会有一个“运行”按钮或终端输出面板。背景 `{colors.surface-dark}`，内层代码块使用 `{colors.surface-dark-soft}`，圆角 `{rounded.lg}`，内边距 `{spacing.lg}`（24px）。Claude Code 产品页面的标志性视觉元素。

**`model-comparison-card`** — 用于首页“你面临的是什么问题？”部分，对比 Opus / Sonnet / Haiku 模型。背景 `{colors.canvas}`，带有细线边框，圆角 `{rounded.lg}`，内部内边距 `{spacing.xl}`（32px）。包含模型名称、一段简短的能力说明，以及一个 `{component.text-link}` 以了解更多。

**`pricing-tier-card`** — 标准层级卡片。背景 `{colors.canvas}`，带有细线边框，圆角 `{rounded.lg}`，内边距 `{spacing.xl}`（32px）。包含计划名称以 `{typography.title-lg}`（StyreneB）显示，价格以 `{typography.display-sm}`（Copernicus serif！）显示，功能清单以 `{typography.body-md}` 显示，底部有一个 `{component.button-primary}`。

**`pricing-tier-card-featured`** — 特色层级（通常为“Pro”或“Team”）。背景切换为 `{colors.surface-dark}`，文字反转为 `{colors.on-dark}`。深色背景即为特色层级的信号。

**`callout-card-coral`** — 一个充满整个视区的珊瑚色卡片，包含主要的行动号召。背景 `{colors.primary}` (#cc785c)，文字 `{colors.on-primary}`（白色），圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`（48px）。珊瑚色背景即为电压；卡片内的行动号召采用反向按钮样式（奶油色/画布按钮置于珊瑚色背景上）。

**`connector-tile`** — 用于连接器页面的集成网格。背景 `{colors.canvas}`，带有细线边框，圆角 `{rounded.lg}`，内边距 20px。每个卡片顶部带有标志，一个 `{typography.title-sm}` 连接器名称，以及一段简短描述。

### 输入与表单

**`text-input`** — 标准文本输入。背景 `{colors.canvas}`，文字 `{colors.ink}`，类型 `{typography.body-md}`，圆角 `{rounded.md}`（8px），内边距 10px × 14px，高度 40px。1px 线条边框，颜色 `{colors.hairline}`。

**`text-input-focused`** — 聚焦状态。边框变粗或移至 `{colors.primary}`（珊瑚色）以突出强调。带有 3px 珊瑚色在 15% 透明度的外环。

**`cookie-consent-card`** — 右下角浮动的深色饼干式提示栏。背景 `{colors.surface-dark}`，文字 `{colors.on-dark}`，圆角 `{rounded.lg}`，内边距 `{spacing.lg}`（24px）。在奶油色页面中，这是少数出现小规模深色背景的区域。

### 标签 / 标记

**`badge-pill`** — 用于分类标签的小胶囊标签。背景 `{colors.surface-card}`，文字 `{colors.ink}`，字体 `{typography.caption}`（13px / 500），圆角 `{rounded.pill}`，内边距 4px × 12px。

**`badge-coral`** — 用于“NEW”、“BETA”、特色亮点的珊瑚色填充徽章。背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体 `{typography.caption-uppercase}`（12px / 500 / 1.5px 字距），圆角 `{rounded.pill}`，内边距 4px × 12px。

### 选项卡 / 过滤器

**`category-tab`** + **`category-tab-active`** — 用于解决方案页/连接器页的子导航行。未激活状态：透明背景，`{colors.muted}` 文字。激活状态：`{colors.surface-card}` 背景，`{colors.ink}` 文字。内边距 8px × 14px，圆角 `{rounded.md}`。

### CTA / 页脚

**`cta-band-coral`** — 位于页脚之前的“试用Claude”操作卡片。全宽珊瑚色填充，白色文字，圆角 `{rounded.lg}`，内边距 64px。包含一个`{typography.display-sm}`（仍为衬线字体！）的h2标题、副标题，以及一个奶油色按钮操作项。

**`cta-band-dark`** — 在开发者导向页面上的替代性页脚带。背景 `{colors.surface-dark}`，文字 `{colors.on-dark}`，圆角 `{rounded.lg}`，内边距 64px。常与代码窗口卡片搭配使用。

**`footer`** — 深海军蓝页脚，贯穿所有页面。背景 `{colors.surface-dark}`（#181715），文字 `{colors.on-dark-soft}`。桌面端采用 4 列链接列表，涵盖产品 / 公司 / 资源 / 法律。垂直内边距 64px。顶部显示Anthropic的尖标 + “Anthropic”字标，使用 `{colors.on-dark}` 字体。页脚永不反转。

## 设计建议与禁忌

> **中文导读**　应用到对话与写作时，保持“暖纸陶橙编辑风”的视觉层次。用于告警大屏前，先复核信息密度与主操作的可见性。

### 做
- 每页均以奶油色画布为锚点。纯白色看起来像“其他任何AI工具”；温暖色调是品牌差异点。
- 所有展示型标题均使用Copernicus衬线字体。搭配StyreneB无衬线正文字体。在展示尺寸上负字距为强制要求。
- 为主要操作按钮和全屏 `{component.callout-card-coral}` 场景保留 `{colors.primary}`（珊瑚色）。不要在其他强调场景中使用珊瑚色。
- 使用 `{component.product-mockup-card-dark}` 和 `{component.code-window-card}` 展示实际的 Claude 产品金属质感。不要在营销插图中使用代码颜色，而应展示真实代码。
- 以交替带状形式搭配 `{component.feature-card}`（米色）与 `{component.product-mockup-card-dark}`（深蓝）。米色到深色的节奏是品牌的节奏机制。
- 使用 Anthropic 的尖峰标记作为品牌标识前缀。在标识本身内，永远不要将该标记倒置为白底深色。
- 在主要带状之间应用 `{spacing.section}`（96px）。

### 不做
- 不要使用冷灰或纯白色作为画布颜色。米色才是品牌色。
- 不要加粗衬线字体的显示字重。Copernicus 在 700 字重下显得夸张；系统整体保持在 400。
- 不要使用冷蓝色或饱和青色作为品牌强调色。珊瑚色才是品牌的电压。
- 不要将珊瑚色到处使用。珊瑚色在单个元素上稀有，仅在全屏珊瑚色突出卡片上慷慨呈现。
- 不要使用 Inter 作为显示标题字体。衬线字体才是品牌语调。
- 不要在两个连续的带状中重复相同的界面底色模式。节奏交替为：米色 → 米色卡片 → 深色 mockup → 米色 → 珊瑚色突出卡片 → 深色页脚。
- 不要在系统已编码的样式之外增加悬停状态设计——仅在点击时主色变深；其他部分均不变化。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 768px | 菜单栏为汉堡菜单；首屏主标题 64→32px；首屏图示卡片位于内容下方；功能网格 1列及以上；连接卡片 2列及以上；定价模块 1列及以上；页脚 4列 → 1列 |
| 平板端 | 768–1024px | 顶部导航保持横向但更紧凑；功能卡片 2列及以上；连接卡片 3列及以上；定价模块 2列及以上 |
| 台式机端 | 1024–1440px | 全部顶部导航菜单展开；功能卡片 3列及以上；连接卡片 4列及以上或 6列及以上；定价层级 3列及以上 |
| 宽屏 | > 1440px | 与台式机相同，但留有更多外部空间；内容最大宽度限制为 1200px |

### 触摸目标
- `{component.button-primary}` 在最小 40 × 40px 时生效。
- `{component.button-icon-circular}` 正好为 36 × 36 — 虽略低于 WCAG 44，但视觉上居中对齐。
- `{component.text-input}` 的高度为 40px。
- 连接卡片的整个区域可点击；有效点击区域 >> 44px。

### 压缩策略
- 顶部导航在 < 768px 时折叠为汉堡菜单；菜单以全屏奶油色面板形式展开。
- 首屏带的 6-6 网格在移动端坍缩为单列布局 — 先显示 h1 + 副标题 + 按钮，然后是下方的插画/原型卡片。
- 特性网格减少列数，而非缩小卡片尺寸。
- 定价层级卡片收缩 4 → 2 → 1；特色层级的深色底面在每个断点处仍保持视觉区分度。
- 代码窗口卡片在每一个断点都通过允许卡片内横向滚动而非换行来保持代码可读性。

### 图片行为
- 深色原型中的代码块保持固定字体大小；在移动端通过横向滚动而非换行实现。
- 首屏图示按比例缩放；移动端线稿描边略微变细
- 评测中的头像照片在每一个断点均裁剪为圆形。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。参考其 YAML 键名（`{component.feature-card}`, `{component.code-window-card}`）。
2. 已有组件的变体（`-active`、`-disabled`、`-focused`）在 `components:` 中作为独立条目存在。
3. 统一使用 `{token.refs}`，不直接写入十六进制色值。
4. 只记录默认和激活或按下状态，省略悬停状态。
5. 标题保持 Copernicus serif 400，采用负字距。正文保持 StyreneB / Inter 400。这种划分是不可打破的。
6. 奶油色 + 珊瑚色 + 深藏蓝是三位一体。不要引入第四种表面色调（不使用紫色卡片，不使用绿色区块）。
7. 对于强调的疑问：优先使用更大尺寸的 Copernicus serif，再搭配更粗的字重。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- Copernicus 和 StyreneB 是 Anthropic 授权的字体，无法作为公开的网页字体使用。替代字体（衬线字体：Tiempos Headline / Cormorant Garamond / EB Garamond；无衬线字体：Inter / Söhne）已在排版部分有文档说明。
- Anthropic 的径向尖刺标记是一个品牌图形，以内联 SVG 形式呈现；此处未将其形式化为系统令牌。将其视为 logo 资产处理。
- 动画与过渡时长（聊天消息出现、首页代码块的输入效果、智能流程图动画）不在本范围之内。
- 超出 `{component.text-input-focused}` 的表单验证状态未被提取——错误/成功状态需要通过注册或反馈流程来确认。
- 其实际的Claude产品界面（claude.ai聊天界面）与营销网站共享部分元素，但增加了许多产品专属组件（聊天气泡、消息工具、文件上传标签、对话历史侧边栏），这些内容超出本营销界面文档的范围。
- 某些页面上的“代理”/“计算机使用”演示卡片展示了Claude动态控制浏览器的场景——静态截图无法完全体现动画效果的视觉细节。

## 设计词元原值

```yaml
---
version: alpha
name: Claude-design-analysis
description: A warm-canvas editorial interface for Anthropic's Claude product. The system anchors on a tinted cream canvas with serif display headlines, warm coral CTAs, and dark navy product surfaces (code editor mockups, model showcase cards). Brand voltage comes from the cream/coral pairing — deliberately warm and humanist where most AI brands use cool blue + slate. Type voice runs a slab-serif display ("Copernicus" / Tiempos Headline) for h1/h2 and a humanist sans for body. The signature Anthropic black-radial-spike mark anchors the wordmark.

colors:
  primary: "#cc785c"
  primary-active: "#a9583e"
  primary-disabled: "#e6dfd8"
  ink: "#141413"
  body: "#3d3d3a"
  body-strong: "#252523"
  muted: "#6c6a64"
  muted-soft: "#8e8b82"
  hairline: "#e6dfd8"
  hairline-soft: "#ebe6df"
  canvas: "#faf9f5"
  surface-soft: "#f5f0e8"
  surface-card: "#efe9de"
  surface-cream-strong: "#e8e0d2"
  surface-dark: "#181715"
  surface-dark-elevated: "#252320"
  surface-dark-soft: "#1f1e1b"
  on-primary: "#ffffff"
  on-dark: "#faf9f5"
  on-dark-soft: "#a09d96"
  accent-teal: "#5db8a6"
  accent-amber: "#e8a55a"
  success: "#5db872"
  warning: "#d4a017"
  error: "#c64545"

typography:
  display-xl:
    fontFamily: "Copernicus, Tiempos Headline, serif"
    fontSize: 64px
    fontWeight: 400
    lineHeight: 1.05
    letterSpacing: -1.5px
  display-lg:
    fontFamily: "Copernicus, Tiempos Headline, serif"
    fontSize: 48px
    fontWeight: 400
    lineHeight: 1.1
    letterSpacing: -1px
  display-md:
    fontFamily: "Copernicus, Tiempos Headline, serif"
    fontSize: 36px
    fontWeight: 400
    lineHeight: 1.15
    letterSpacing: -0.5px
  display-sm:
    fontFamily: "Copernicus, Tiempos Headline, serif"
    fontSize: 28px
    fontWeight: 400
    lineHeight: 1.2
    letterSpacing: -0.3px
  title-lg:
    fontFamily: "StyreneB, Inter, sans-serif"
    fontSize: 22px
    fontWeight: 500
    lineHeight: 1.3
    letterSpacing: 0
  title-md:
    fontFamily: "StyreneB, Inter, sans-serif"
    fontSize: 18px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  title-sm:
    fontFamily: "StyreneB, Inter, sans-serif"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  body-md:
    fontFamily: "StyreneB, Inter, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: 0
  body-sm:
    fontFamily: "StyreneB, Inter, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: 0
  caption:
    fontFamily: "StyreneB, Inter, sans-serif"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  caption-uppercase:
    fontFamily: "StyreneB, Inter, sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 1.5px
  code:
    fontFamily: "JetBrains Mono, ui-monospace, monospace"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: 0
  button:
    fontFamily: "StyreneB, Inter, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1
    letterSpacing: 0
  nav-link:
    fontFamily: "StyreneB, Inter, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0

rounded:
  xs: 4px
  sm: 6px
  md: 8px
  lg: 12px
  xl: 16px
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
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 12px 20px
    height: 40px
  button-secondary-on-dark:
    backgroundColor: "{colors.surface-dark-elevated}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 12px 20px
  button-text-link:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.button}"
  button-icon-circular:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    size: 36px
  text-link:
    backgroundColor: transparent
    textColor: "{colors.primary}"
    typography: "{typography.body-md}"
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.nav-link}"
    height: 64px
  hero-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-xl}"
    padding: 96px
  hero-illustration-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
  feature-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.title-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  product-mockup-card-dark:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  code-window-card:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.code}"
    rounded: "{rounded.lg}"
    padding: 24px
  model-comparison-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.title-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  pricing-tier-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.title-lg}"
    rounded: "{rounded.lg}"
    padding: 32px
  pricing-tier-card-featured:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-lg}"
    rounded: "{rounded.lg}"
    padding: 32px
  callout-card-coral:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.title-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  connector-tile:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.title-sm}"
    rounded: "{rounded.lg}"
    padding: 20px
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 10px 14px
    height: 40px
  text-input-focused:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
  cookie-consent-card:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.lg}"
    padding: 24px
  category-tab:
    backgroundColor: transparent
    textColor: "{colors.muted}"
    typography: "{typography.nav-link}"
    padding: 8px 14px
    rounded: "{rounded.md}"
  category-tab-active:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.nav-link}"
    rounded: "{rounded.md}"
  badge-pill:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    rounded: "{rounded.pill}"
    padding: 4px 12px
  badge-coral:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption-uppercase}"
    rounded: "{rounded.pill}"
    padding: 4px 12px
  cta-band-coral:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.display-sm}"
    rounded: "{rounded.lg}"
    padding: 64px
  cta-band-dark:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-sm}"
    rounded: "{rounded.lg}"
    padding: 64px
  footer:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark-soft}"
    typography: "{typography.body-sm}"
    padding: 64px
---
```
