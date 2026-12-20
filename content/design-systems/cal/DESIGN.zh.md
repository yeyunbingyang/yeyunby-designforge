# Cal.com · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　日历用等宽格线对齐日期，白底黑键突出可用时段，选中态保持高反差。

Cal.com 的营销界面是一个简洁、友好且现代的 SaaS 风格界面 — 白色画布（`{colors.canvas}` — #ffffff），搭配黑色主操作按钮（`{colors.primary}` — #111111），采用自定义 **Cal Sans** 显示字体，以及 `{colors.surface-card}`（#f5f5f5）浅灰色卡片展示产品 UI 元素。该系统看起来自信且经过精心设计，却并不刻意炫技 — 每个层级都清晰明确，留白充足，且仅有一个主操作动作。

字体风格明确分为两个角色：**Cal Sans**（品牌自定义的几何风格显示字体 — 用于 h1、h2、h3 及首屏标题）和 **Inter**（用于其余所有内容 — 正文、按钮、导航、图注）。Cal Sans 采用字重 600，并带有负字距（-0.5px 至 -2px，根据尺寸变化）—— 整体风格现代、略显紧凑，具有鲜明的 Cal.com 特征。

组件电压来源于**直接嵌入卡片中的产品 UI 片段**——日历小部件、排期表单、自动化流程图、集成模块。Cal.com 不绘制产品营销插图；它展示实际产品界面，在营销流程中以小规模嵌入呈现。

底部翻转为 `{colors.surface-dark}` (#101010) — 一种深近黑色，视觉上闭合了所有长滚动页面。底部是系统中唯一的深色界面；上方所有内容保持白色搭配浅灰色卡片。

**关键特性：**
- 白色画布，搭配黑色主操作按钮 (`{colors.primary}` — #111111)。按钮为 `{rounded.md}` (8px)，字重为 600，标签清晰有力。标准友好的 SaaS 按钮。
- 为标题定制的 `Cal Sans` 字体（此处替换为 Inter 字重 600）。在显示尺寸上采用负字距 — 几何感、精准、略微紧凑。
- 特征卡片、用户评价和定价层级使用浅灰色卡片背景 (`{colors.surface-card}` — #f5f5f5)。主打定价层级翻转为 `{colors.surface-dark}`（轻色页面中唯一的深色卡片）。
- 产品 UI 元素直接嵌入卡片中 — Cal.com 展示真实的日程选择器、日历组件、集成网格，嵌入其营销卡片内。通过小型真实产品金属质感体现品牌张力。
- 导航胶囊组 (`{component.nav-pill-group}`) — 围绕一组导航段落（例如产品视图间的子导航切换器）设计的小胶囊圆角包装。胶囊包装是系统中的标志性交互组件之一。
- 头像为圆形（`{rounded.full}`），36px 直径，用于评测行和团队列表界面。
- 底部为深海军蓝（`{colors.surface-dark}` — #101010），文字为浅色（`{colors.on-dark-soft}` — #a1a1aa）。深色底部使每个页面都显得完整，尽管页面上方正文为白色。
- 间距节奏为 `{spacing.section}`（96px）之间主要区块——足够紧凑以呈现现代 SaaS 风格，又足够宽松以保证呼吸感。
- 圆角具有层级性：`{rounded.md}` (8px) 用于按钮 + 输入框，`{rounded.lg}` (12px) 用于内容卡片，`{rounded.xl}` (16px) 用于首屏应用预览容器，`{rounded.pill}` 用于导航胶囊组 + 标签，`{rounded.full}` 用于头像 + 图标按钮。

## 配色

> **中文导读**　先看主色 `#111111`，再对照以下色值在背景、文字和操作中的分工。`primary`（#111111）、`primary-active`（#242424）、`primary-disabled`（#e5e7eb）、`ink`（#111111）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#111111` | `主要操作` |
| `primary-active` | `#242424` | `主要操作` |
| `primary-disabled` | `#e5e7eb` | `主要操作` |
| `ink` | `#111111` | `文字与图形` |
| `body` | `#374151` | `正文` |
| `muted` | `#6b7280` | `次要信息` |
| `muted-soft` | `#898989` | `次要信息` |
| `hairline` | `#e5e7eb` | `细边线` |
| `hairline-soft` | `#f3f4f6` | `细边线` |
| `canvas` | `#ffffff` | `画布` |
| `surface-soft` | `#f8f9fa` | `界面表面` |
| `surface-card` | `#f5f5f5` | `界面表面` |
| `surface-strong` | `#e5e7eb` | `界面表面` |
| `surface-dark` | `#101010` | `界面表面` |
| `surface-dark-elevated` | `#1a1a1a` | `界面表面` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-dark-soft` | `#a1a1aa` | `对应背景上的前景色` |
| `brand-accent` | `#3b82f6` | `品牌色` |
| `success` | `#10b981` | `成功` |
| `warning` | `#f59e0b` | `警告` |
| `error` | `#ef4444` | `错误` |
| `badge-orange` | `#fb923c` | `专用色，参照下文` |
| `badge-pink` | `#ec4899` | `专用色，参照下文` |
| `badge-violet` | `#8b5cf6` | `专用色，参照下文` |
| `badge-emerald` | `#34d399` | `专用色，参照下文` |

### 品牌与强调色
- **主要色** (`{colors.primary}` — #111111)：主导行动颜色。所有主要 CTA、h1/h2 文字类型均使用此色。点击状态变为 `{colors.primary-active}` (#242424)。
- **品牌强调色** (`{colors.brand-accent}` — #3b82f6)：仅用于内联链接和小型徽章/“客户故事”高亮部分。Cal.com 是近单色品牌——蓝色出现频率极低。
- **徽章柔和色** — 一组小型柔和色，用于分类徽章和头像填充：`{colors.badge-orange}` (#fb923c)，`{colors.badge-pink}` (#ec4899)，`{colors.badge-violet}` (#8b5cf6)，`{colors.badge-emerald}` (#34d399)。这些颜色仅出现在标签胶囊和产品 UI 片段中的小强调位置，绝不用于首屏 CTA。

### 界面底色
- **画布色** (`{colors.canvas}` — #ffffff)：页面的默认背景色。
- **界面底色 软** (`{colors.surface-soft}` — #f8f9fa): 导航胶囊组背景，非常柔和的区域分隔线。
- **界面底色 卡片** (`{colors.surface-card}` — #f5f5f5): 功能卡片、评价卡片、徽章胶囊、默认头像填充。
- **界面底色 强** (`{colors.surface-strong}` — #e5e7eb): 裁剪线边框的替代方案；禁用按钮背景。
- **界面底色 深** (`{colors.surface-dark}` — #101010): 页脚背景——页面中唯一的深色界面底色。也用于主打定价层级卡片。
- **界面底色 深层级** (`{colors.surface-dark-elevated}` — #1a1a1a): 用于深色页脚或主打定价卡片内的嵌套卡片。
- **裁剪线** (`{colors.hairline}` — #e5e7eb): 在浅色界面底色上使用的 1px 边框色调。用于输入框边框、表格分隔线、内容卡片轮廓（有时）。
- **裁剪线 软** (`{colors.hairline-soft}` — #f3f4f6): 用于共享白色画布的区域之间的几乎不可见分隔线。

### 文字
- **墨色** (`{colors.ink}` — #111111): 所有标题和主文本。
- **正文** (`{colors.body}` — #374151): 默认的行文本颜色。
- **弱化色** (`{colors.muted}` — #6b7280): 次级文本——副标题、面包屑导航、页脚正文。
- **弱化色 软** (`{colors.muted-soft}` — #898989): 三级文本——说明文字、细小印刷、版权行。
- **在主色 / 在深色上** (`{colors.on-primary}` / `{colors.on-dark}` — #ffffff): 主按钮和深色页脚上的文字。
- **深色柔和模式** (`{colors.on-dark-soft}` — #a1a1aa): 底部正文文字 — 链接行使用略微淡化白色。

### 语义色
- **成功状态** (`{colors.success}` — #10b981): 确认状态、产品界面中的成功徽章。
- **警告** (`{colors.warning}` — #f59e0b): 警告提示。
- **错误状态** (`{colors.error}` — #ef4444): 表单验证错误。

## 字体排版

> **中文导读**　标题样张使用 `Cal Sans, Inter, sans-serif`，字号 `64px`，字重 `600`，行高 `1.05`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `Cal Sans, Inter, sans-serif` | `64px` | `600` | `1.05` | `-2px` |
| `display-lg` | `Cal Sans, Inter, sans-serif` | `48px` | `600` | `1.1` | `-1.5px` |
| `display-md` | `Cal Sans, Inter, sans-serif` | `36px` | `600` | `1.15` | `-1px` |
| `display-sm` | `Cal Sans, Inter, sans-serif` | `28px` | `600` | `1.2` | `-0.5px` |
| `title-lg` | `Inter, sans-serif` | `22px` | `600` | `1.3` | `-0.3px` |
| `title-md` | `Inter, sans-serif` | `18px` | `600` | `1.4` | `0` |
| `title-sm` | `Inter, sans-serif` | `16px` | `600` | `1.4` | `0` |
| `body-md` | `Inter, sans-serif` | `16px` | `400` | `1.5` | `0` |
| `body-sm` | `Inter, sans-serif` | `14px` | `400` | `1.5` | `0` |
| `caption` | `Inter, sans-serif` | `13px` | `500` | `1.4` | `0` |
| `code` | `JetBrains Mono, ui-monospace, monospace` | `14px` | `400` | `1.5` | `0` |
| `button` | `Inter, sans-serif` | `14px` | `600` | `1` | `0` |
| `nav-link` | `Inter, sans-serif` | `14px` | `500` | `1.4` | `0` |

### 字体族
系统使用 **Cal Sans** 作为显示文本和品牌标志，使用 **Inter** 作为其余内容。Cal Sans 是 Cal.com 自定义的几何风格显示字体 —— 略微紧凑，字重 600，负字距。Inter 用于正文、按钮、导航、标题和表格代码块。两种字体的后备层级依次为 `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif`。

字体划分具有功能性：
- Cal Sans（显示文本，字重 600，字距 -0.5 到 -2px）—— h1、h2、h3
- Inter（正文与 UI，字重 400-600，字距 0）—— 段落、标签、按钮、导航

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 64px | 600 | 1.05 | -2px | 首页 h1（“更高效地安排你的会议”）—— Cal Sans |
| `{typography.display-lg}` | 48px | 600 | 1.1 | -1.5px | 区域标题（“你的万能日程应用”）—— Cal Sans |
| `{typography.display-md}` | 36px | 600 | 1.15 | -1px | 子区域标题、卡片标题 — Cal Sans |
| `{typography.display-sm}` | 28px | 600 | 1.2 | -0.5px | CTA 区域标题、定价层级价格 — Cal Sans |
| `{typography.title-lg}` | 22px | 600 | 1.3 | -0.3px | 定价计划名称 — Inter |
| `{typography.title-md}` | 18px | 600 | 1.4 | 0 | 特性卡片标题，简介段落 |
| `{typography.title-sm}` | 16px | 600 | 1.4 | 0 | 小型卡片标题，列表标签 |
| `{typography.body-md}` | 16px | 400 | 1.5 | 0 | 默认运行文本 |
| `{typography.body-sm}` | 14px | 400 | 1.5 | 0 | 页脚正文，细小说明文字 |
| `{typography.caption}` | 13px | 500 | 1.4 | 0 | 标签文字，图注 |
| `{typography.code}` | 14px | 400 | 1.5 | 0 | 代码片段，API 示例 — JetBrains Mono |
| `{typography.button}` | 14px | 600 | 1.0 | 0 | 普通按钮标签 |
| `{typography.nav-link}` | 14px | 500 | 1.4 | 0 | 顶部导航菜单项 |

### 排版原则
Cal Sans 是品牌声音 — 所有展示型标题均使用它。Inter 负责辅助文本。边界严格：绝不将正文内容放入 Cal Sans，绝不将展示型标题放入 Inter。Cal Sans 若无负字距，则会显得偏离品牌 — -0.5 至 -2px 的字距是品牌声音的一部分。

展示字重在所有尺寸中始终为 600 — 决不使用 700，决不用 500。中等字重让 Cal Sans 既显得现代又自信，而不至于显得夸张。

### 关于字体替代方案
如果不可用 Cal Sans，**Inter** 字重 600、字距 -0.04em 是一个可用的近似方案。Cal Sans 的几何风格与 Inter 的人文风格不同，但该替换保留了字重与字距的特征。**Manrope** 字重 700 是另一个接近的替代方案。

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
- **板块间距：** `{spacing.section}` (96px) — 编辑内容板块之间的通用垂直节奏。
- **卡片内部间距：** 特性卡片和定价层级卡片为 `{spacing.xl}` (32px)；评价卡片和产品示意图卡片为 `{spacing.lg}` (24px)。
- **栏间距：** 在 3 列布局中卡片之间为 `{spacing.lg}`（24px）；在页脚列内为 `{spacing.md}`（16px）。

### 网格与容器
- **最大内容宽度：** 在营销页面中约 1200px，居中显示。
- **正文内容：** 单列 12 网格；首屏板块常采用 7/5 分栏布局（左为 h1，右为应用示意图卡片）。
- **特性卡片网格：** 桌面端 3 列以上，平板端 2 列以上，移动端 1 列以上。
- **定价卡片网格：** 桌面端 4 列以上，平板端 2 列以上，移动端 1 列以上。
- **页脚：** 桌面端以 4 列链接列表呈现，平板端在 2 屏幕以上换行，移动端在 1 屏幕以上换行。

### 空白空间设计哲学
Cal.com 使用充裕但不过度的空白空间——各部分内边距设定为 96px（现代 SaaS 标准），卡片内部边距保持在 32px。节奏经过校准，便于快速浏览：每个板块均包含一个 h1 + h2 加若干辅助卡片，从不密集堆叠列表。整体呈现自信而不喧宾夺主的效果。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 平面 | 无阴影，无边框 | 正文区域、顶部导航、首屏主视觉板块 |
| 轻柔细线 | 1px `{colors.hairline}` 边框 | 输入框、表格分隔线，偶尔用于卡片 |
| 卡片底色 | `{colors.surface-card}` 背景色——无阴影 | 功能卡片、用户评价卡片 |
| 轻微投影阴影 | 低透明度的微弱阴影 | 价格层级卡片、悬停提升状态（系统使用 `0 1px 2px rgba(0,0,0,0.05)` 和 `0 4px 12px rgba(0,0,0,0.08)`） |
| 精选层级 | `{colors.surface-dark}` 背景色，无需阴影 | 精选价格层级翻转为深色底面——色彩对比完成视觉抬升效果 |

抬升设计哲学是 **柔和且现代** 的——提升状态的卡片仅使用微小投影阴影，重点内容通过色块对比强调。不使用厚重阴影，不采用拟物化设计，不使用玻璃态设计。

### 装饰性深度
- 日历组件和产品 UI 片段嵌入营销卡片中时，会继承产品 UI 本身自带的内部阴影——这些并非系统色值，而是产品界面的视觉元素作为内容呈现。
- 评测部分的头像圆圈有时会使用柔和填充色（`{colors.badge-orange}`、`{colors.badge-pink}` 等）——在不破坏品牌单色调的前提下，增添细微的色彩点缀。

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
| `{rounded.xs}` | 4px | 几乎不使用 — 仅保留用于徽章强调色 |
| `{rounded.sm}` | 6px | 小型内联按钮、下拉菜单项 |
| `{rounded.md}` | 8px | 标准 CTA 按钮、文本输入框、分类标签页 |
| `{rounded.lg}` | 12px | 内容卡片（特性卡片、评测卡片、定价层级卡片） |
| `{rounded.xl}` | 16px | 首屏应用预览卡片（marquee 组件采用略微更大的圆角） |
| `{rounded.pill}` | 9999px | 导航胶囊组、徽章胶囊 |
| `{rounded.full}` | 9999px / 50% | 头像、图标按钮 |

### 摄影几何
头像照片使用 `{rounded.full}`（完美圆形）在 36px 或 40px 处。营销卡片内的产品 UI 片段保留其原生视觉风格（通常自带内部圆角，例如日历格子、按钮行）。首屏插画区域使用 16:9 或 4:3 的比例，搭配 `{rounded.xl}` 圆角。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“跨时区会议预约”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 12px 20px · 高度 40px` |
| `button-primary-active` | `背景色 {colors.primary-active} · 文字色 {colors.on-primary} · 圆角 {rounded.md}` |
| `button-primary-disabled` | `背景色 {colors.primary-disabled} · 文字色 {colors.muted} · 圆角 {rounded.md}` |
| `button-secondary` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 12px 20px · 高度 40px` |
| `button-icon-circular` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.full} · size 36px` |
| `button-text-link` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button}` |
| `text-link` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.body-md}` |
| `top-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.nav-link} · 高度 64px` |
| `nav-pill-group` | `背景色 {colors.surface-soft} · 文字色 {colors.ink} · 排版 {typography.nav-link} · 圆角 {rounded.pill} · 内边距 6px` |
| `hero-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-xl} · 内边距 96px` |
| `hero-app-mockup-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.xl}` |
| `feature-card` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.title-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `feature-icon-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.title-sm} · 圆角 {rounded.lg} · 内边距 24px` |
| `product-mockup-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.lg} · 内边距 24px` |
| `testimonial-card` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `pricing-tier-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.title-lg} · 圆角 {rounded.lg} · 内边距 32px` |
| `pricing-tier-card-featured` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.title-lg} · 圆角 {rounded.lg} · 内边距 32px` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 10px 14px · 高度 40px` |
| `text-input-focused` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.md}` |
| `category-tab` | `背景色 transparent · 文字色 {colors.muted} · 排版 {typography.nav-link} · 内边距 8px 14px · 圆角 {rounded.md}` |
| `category-tab-active` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.nav-link} · 圆角 {rounded.md}` |
| `avatar-circle` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 圆角 {rounded.full} · size 36px` |
| `badge-pill` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.caption} · 圆角 {rounded.pill} · 内边距 4px 12px` |
| `rating-stars` | `背景色 transparent · 文字色 {colors.badge-orange} · 排版 {typography.caption}` |
| `cta-band-light` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.display-sm} · 圆角 {rounded.lg} · 内边距 48px` |
| `footer` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark-soft} · 排版 {typography.body-sm} · 内边距 64px` |

### 顶部导航

**`top-nav`** — 顶部固定于每页的白色导航栏。64px 高，`{colors.canvas}` 背景。左侧显示 Cal.com 品牌标识（小写“Cal.com”搭配品牌圆圈），中间为水平主菜单（产品、解决方案、资源、定价、企业），右侧为“登录”文本链接、“免费注册”`{component.button-primary}`，语言选择器有时可见。菜单项使用 `{typography.nav-link}`（Inter 14px / 500）字重。

**`nav-pill-group`** — 包裹 2-3 子导航段的胶囊形圆角容器（例如“个人”/“团队”/“企业”模式切换器）。背景为 `{colors.surface-soft}`，内部填充 6px，圆角为 `{rounded.pill}`。当前激活的段落以白色画布的胶囊形显示，并在容器内带有轻微阴影。胶囊嵌套胶囊是 Cal.com 的标志性交互组件之一。

### 按钮

**`button-primary`** — 标志性的主操作按钮。背景 `{colors.primary}`（#111111），文字 `{colors.on-primary}`，字体 `{typography.button}`（Inter 14px / 600），内边距 12px × 20px，高度 40px，圆角 `{rounded.md}`（8px）。激活状态 `button-primary-active` 转为 `{colors.primary-active}`（#242424）。

**`button-secondary`** — 白色按钮，带有细线边框。背景为 `{colors.canvas}`，文字为 `{colors.ink}`，1px 细线边框，内边距、高度和圆角与主按钮一致。

**`button-icon-circular`** — 36 × 36px 圆形图标按钮。背景 `{colors.canvas}`，细线边框，墨色图标。用于分享、“查看更多”、轮播图箭头。

**`button-text-link`** — 行内文本按钮，无背景。用于顶部导航栏的“登录”以及卡片内的行内CTA链接。

**`text-link`** — `{colors.ink}`（品牌保持行内链接单色）中的行内正文链接。悬停时加下划线（根据无悬停政策未文档化，但为上下文提及）。

### 卡片与容器

**`hero-band`** — 白底首屏，采用 7-5 网格布局：左侧为 h1 + 副标题 + 按钮行，右侧为 `{component.hero-app-mockup-card}`。垂直内边距 `{spacing.section}`（96px）。

**`hero-app-mockup-card`** — 一个较大的产品UI示例卡片，展示实际的Cal.com预约组件，包含日历网格、时间槽以及内部的主“确认”按钮。背景 `{colors.canvas}`，1px 细线边框，圆角 `{rounded.xl}`（16px），轻微阴影。作为首屏右侧的辅助元素使用。

**`feature-card`** — 用于 3 及以上特征网格（“与我们合作，预约安排变得简单”）。背景 `{colors.surface-card}`（#f5f5f5），圆角 `{rounded.lg}`（12px），内部填充 `{spacing.xl}`（32px）。顶部带有小图标，一个 `{typography.title-md}` 标题，以及 `{typography.body-md}` 颜色的正文描述。

**`feature-icon-card`** — 一种更简洁的卡片变体，用于在密度较低的区域中 4 列布局。背景 `{colors.canvas}`，带有细线边框，圆角 `{rounded.lg}`，内边距 `{spacing.lg}`（24px）。包含一个小图标，`{typography.title-sm}` 标题，简短描述。

**`product-mockup-card`** — 一张展示实际 Cal.com 产品 UI 组件的卡片（工作流编辑器、日历网格、集成网格、自动化流程）。背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.lg}`（24px）。产品内部 UI 本身具有独立的界面元素——这些卡片展示产品内容，不会对其进行装饰。

**`testimonial-card`** — 用于客户报价网格中。背景 `{colors.surface-card}`，圆角 `{rounded.lg}`，内边距 `{spacing.lg}`（24px）。第一行包含 `{component.avatar-circle}` + 名称 + 职位；下方为评论引语，使用 `{typography.body-md}` 字体。

**`pricing-tier-card`** — 标准层级卡片。背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xl}`（32px）。包含计划名称（`{typography.title-lg}`）、价格（`{typography.display-sm}`）、功能清单（`{typography.body-md}`），底部带有 `{component.button-primary}`。

**`pricing-tier-card-featured`** — 特色层级卡片（通常为“Teams”）。背景切换为 `{colors.surface-dark}`（#101010），文字反转为 `{colors.on-dark}`。深色背景即为特色层级的信号——不添加强调边框、不加徽章、不进行层级缩放。

### 输入与表单

**`text-input`** — 标准文本输入。背景 `{colors.canvas}`，文字 `{colors.ink}`，类型 `{typography.body-md}`，圆角 `{rounded.md}`（8px），内边距 10px × 14px，高度 40px。1px 线条边框，颜色 `{colors.hairline}`。

**`text-input-focused`** — 聚焦状态。边框变粗或移至 `{colors.ink}` 以突出强调。

### 标签 / 标记

**`badge-pill`** — 小型胶囊标签，用于分类标签（“产品”、“文章”、“新品”）和柔和填充的头像替代。背景 `{colors.surface-card}` 或其中一个标记柔和色（`{colors.badge-orange}`、`{colors.badge-pink}` 等），文字 `{colors.ink}`，类型 `{typography.caption}`（13px / 500），圆角 `{rounded.pill}`，内边距 4px × 12px。

**`avatar-circle`** — 36px 直径，圆角 `{rounded.full}`。可包含一张照片或一个柔和填充的头像，初始字母使用 `{typography.caption}` 颜色。

**`rating-stars`** — 行内星级评分，颜色 `{colors.badge-orange}`（#fb923c）。用于靠近评价头像处，显示 5 星满意度评分。

### 选项卡 / 过滤器

**`category-tab`** + **`category-tab-active`** — 用于导航胶囊组内部。非激活状态：透明背景，`{colors.muted}` 文字。激活状态：`{colors.canvas}` 背景，`{colors.ink}` 文字，胶囊组容器内有轻微阴影。内边距 8px × 14px，圆角 `{rounded.md}`。

### CTA / 页脚

**`cta-band-light`** — 位于页脚之前的“更智能、更简单的排程”操作按钮卡片。背景 `{colors.surface-card}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`（48px）。包含一个 `{typography.display-sm}` 的 h2，一条副文本，以及居中的 `{component.button-primary}`。

**`footer`** — 深海军蓝色页脚，贯穿所有页面。背景 `{colors.surface-dark}` (#101010)，文字 `{colors.on-dark-soft}`。桌面端采用 4 列链接列表，涵盖产品 / 解决方案 / 公司 / 资源。垂直内边距 64px。Cal.com 标识位于左上角，使用 `{colors.on-dark}`。页脚是每个页面中唯一深色背景，这种刻意的反色视觉上实现了页面的闭合。

## 设计建议与禁忌

> **中文导读**　应用到预约排期时，保持“白底黑键极简日历”的视觉层次。用于沉浸影展前，先复核信息密度与主操作的可见性。

### 做
- 将 `{colors.primary}` (#111111) 用于主操作按钮及 h1/h2 类型标题。Cal.com 的按钮为近黑色，而非蓝色。
- 所有展示型标题均使用 Cal Sans。搭配 Inter 正文字体。始终保持两者边界清晰。
- 在展示尺寸（-0.5 至 -2px）中应用负字距。Cal Sans 若无负字距，会显得品牌不符。
- 有意使用 `{component.feature-card}`（浅灰色）和 `{component.product-mockup-card}`（带金属光泽的白色）——灰色卡片表示“抽象功能声明”，白色卡片表示“请查看实际产品”。
- 在营销卡片中嵌入真实的产物品类界面片段。当可以展示产品本身时，不要绘制产品示意图。
- 保持头像圆圈为 36px，完美圆形，有时带有柔和填充色。头像中是唯一出现徽章柔和色的位置。
- 使用 `{component.nav-pill-group}` 用于分组子导航段。胶囊嵌套胶囊的设计是标志性特征。
- 每页末尾均以深色页脚结束。从浅到深的过渡是编辑节奏的一部分。

### 不做
- 不要在主操作按钮上使用强调色（`{colors.brand-accent}`，徽章柔和色）。在操作层级上，系统为单色。
- 不要在 600 以上加粗显示字重。Cal Sans 在 700 字重下显得过于张扬。
- 不要在卡片上使用超过 `{rounded.xl}` (16px) 的圆角。较大的圆角会显得像消费者类应用，而非专业预订软件。
- 除页脚和特色定价层级外，不要在任何位置使用深色底面卡片。深色底面是刻意设计的稀缺信号。
- 不要在两个连续的区块中重复相同的底面模式。Cal.com 的节奏交替为白色 → 浅灰色 → 白色 → 产品示意图卡片 → 白色 → 深色页脚。
- 不要在系统已编码的样式之外增加悬停状态设计——仅在点击时主色变深；其他部分均不变化。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 768px | 悬挂菜单；首屏 h1 64→32px；首屏应用示意图卡片堆叠在内容下方；功能网格 1 列以上；定价 1 列以上；页脚 4 列 → 1 |
| 平板 | 768–1024px | 顶部导航保持横向但更紧凑；导航胶囊组包裹；功能卡片 2 列以上；定价 2 列以上 |
| 台式机 | 1024–1440px | 包含全部菜单项的全宽顶部导航；3个及以上特性卡片；4个及以上定价层级 |
| 宽屏 | > 1440px | 与台式机相同，但留有更多外部空间；内容最大宽度限制为 1200px |

### 触摸目标
- `{component.button-primary}` 在最小 40 × 40px 时生效。
- `{component.button-icon-circular}` 在恰好 36 × 36 时生效 —— 略低于 WCAG 的 44 × 44，但居中的图标和完整的圆形轮廓得以补偿。
- `{component.text-input}` 的高度为 40px。
- `{component.category-tab}` 在导航胶囊组内渲染时具有 8 × 14 的内边距；有效点击区域与周围胶囊组合达到 44px+。

### 压缩策略
- 顶部导航在小于 768px 时折叠为汉堡菜单；菜单以全屏弹出层形式展开。
- 首屏带的 7-5 网格在移动端收缩为单列 —— 先显示 h1 + 副标题 + 按钮，然后是下方的应用预览卡片。
- 特性网格减少列数，而非缩小卡片尺寸。
- 定价层级卡片收缩 4 → 2 → 1；特色层级的深色底面在每个断点处仍保持视觉区分度。
- 当段落无法水平容纳时，导航胶囊组在平板设备上换行显示为多行。
- 头像 + 用户评价卡片布局在每个断点处保持网格对齐。

### 图片行为
- 卡片内的产品 UI 组件保留其原始宽高比；卡片本身会进行缩放。
- 头像图片在每个断点处均裁剪为圆形。
- 首屏应用预览卡片在移动端会按比例缩放——日历网格保持可读性。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次聚焦一个组件。直接引用其 YAML 键（`{component.feature-card}`，`{component.pricing-tier-card-featured}`）。
2. 已有组件的变体（`-active`、`-disabled`、`-focused`）在 `components:` 中作为独立条目存在。
3. 统一使用 `{token.refs}`，不直接写入十六进制色值。
4. 只记录默认和激活或按下状态，省略悬停状态。
5. 标题展示保持 Cal Sans 600，负字距。正文保持 Inter 400。三者不模糊。
6. 深色页脚是大多数页面中唯一的深色背景。不要随意添加其他深色卡片。
7. 在不确定强调重点时：优先使用更大尺寸的 Cal Sans，而非更粗的 Cal Sans。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- dembrandt 频率分析器捕获到 `Buttons: 0 variants` —— Cal.com 将大多数 CTA 渲染为带样式 `<a>` 的链接元素，而非 `<button>` 标签，dembrandt 的按钮选择器无法捕获此类内容。按钮样式基于截图真实数据与标准 Cal Sans / Inter 基线文档。
- Cal Sans 由 Cal.com 授权使用，不可作为公共网页字体获取；替代字体已在排版部分有记录。
- 奖章柔和色系（橙色 / 粉色 / 紫色 / 绿色）基于观察到的头像填充颜色记录；具体十六进制值可能随季节变化。
- 动画与过渡时长（日历时间槽选择器、预约确认、集成网格悬停揭示）不在范围内。
- 超出 `{component.text-input-focused}` 的表单验证状态未被提取——错误/成功状态需要注册或预约流程来确认。
- 实际的预约组件界面（cal.com/{username}）是产品本身，而非营销界面；其规格超出范围。
- 评测部分的头像照片有时采用柔和的圆形填充并配以首字母，而非真实照片；两种处理方式在同一页面中并存。

## 设计词元原值

```yaml
---
version: alpha
name: Cal.com-design-analysis
description: A clean, calendar-software-first interface anchored on white canvas with black primary CTAs and custom Cal Sans display typography. The system reads as friendly modern SaaS — generous whitespace, soft-rounded cards (~12px), product UI fragments shown directly inside cards, and a dark navy footer that visually closes long-scroll pages. Brand voltage comes from the Cal Sans display headline (a custom geometric face) and from product UI artifacts shown in-card rather than from accent colors.

colors:
  primary: "#111111"
  primary-active: "#242424"
  primary-disabled: "#e5e7eb"
  ink: "#111111"
  body: "#374151"
  muted: "#6b7280"
  muted-soft: "#898989"
  hairline: "#e5e7eb"
  hairline-soft: "#f3f4f6"
  canvas: "#ffffff"
  surface-soft: "#f8f9fa"
  surface-card: "#f5f5f5"
  surface-strong: "#e5e7eb"
  surface-dark: "#101010"
  surface-dark-elevated: "#1a1a1a"
  on-primary: "#ffffff"
  on-dark: "#ffffff"
  on-dark-soft: "#a1a1aa"
  brand-accent: "#3b82f6"
  success: "#10b981"
  warning: "#f59e0b"
  error: "#ef4444"
  badge-orange: "#fb923c"
  badge-pink: "#ec4899"
  badge-violet: "#8b5cf6"
  badge-emerald: "#34d399"

typography:
  display-xl:
    fontFamily: "Cal Sans, Inter, sans-serif"
    fontSize: 64px
    fontWeight: 600
    lineHeight: 1.05
    letterSpacing: -2px
  display-lg:
    fontFamily: "Cal Sans, Inter, sans-serif"
    fontSize: 48px
    fontWeight: 600
    lineHeight: 1.1
    letterSpacing: -1.5px
  display-md:
    fontFamily: "Cal Sans, Inter, sans-serif"
    fontSize: 36px
    fontWeight: 600
    lineHeight: 1.15
    letterSpacing: -1px
  display-sm:
    fontFamily: "Cal Sans, Inter, sans-serif"
    fontSize: 28px
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: -0.5px
  title-lg:
    fontFamily: "Inter, sans-serif"
    fontSize: 22px
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: -0.3px
  title-md:
    fontFamily: "Inter, sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  title-sm:
    fontFamily: "Inter, sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  body-md:
    fontFamily: "Inter, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-sm:
    fontFamily: "Inter, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  caption:
    fontFamily: "Inter, sans-serif"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  code:
    fontFamily: "JetBrains Mono, ui-monospace, monospace"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  button:
    fontFamily: "Inter, sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1
    letterSpacing: 0
  nav-link:
    fontFamily: "Inter, sans-serif"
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
  button-icon-circular:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    size: 36px
  button-text-link:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.button}"
  text-link:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.nav-link}"
    height: 64px
  nav-pill-group:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.nav-link}"
    rounded: "{rounded.pill}"
    padding: 6px
  hero-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-xl}"
    padding: 96px
  hero-app-mockup-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
  feature-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.title-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  feature-icon-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.title-sm}"
    rounded: "{rounded.lg}"
    padding: 24px
  product-mockup-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
    padding: 24px
  testimonial-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 24px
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
  category-tab:
    backgroundColor: transparent
    textColor: "{colors.muted}"
    typography: "{typography.nav-link}"
    padding: 8px 14px
    rounded: "{rounded.md}"
  category-tab-active:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.nav-link}"
    rounded: "{rounded.md}"
  avatar-circle:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    size: 36px
  badge-pill:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    rounded: "{rounded.pill}"
    padding: 4px 12px
  rating-stars:
    backgroundColor: transparent
    textColor: "{colors.badge-orange}"
    typography: "{typography.caption}"
  cta-band-light:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.display-sm}"
    rounded: "{rounded.lg}"
    padding: 48px
  footer:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark-soft}"
    typography: "{typography.body-sm}"
    padding: 64px
---
```
