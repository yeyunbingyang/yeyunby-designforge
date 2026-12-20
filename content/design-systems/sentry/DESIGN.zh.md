# Sentry · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　深紫背景用电绿色提示异常数量。堆栈采用等宽排列，便于定位重复记录。

沙特的设计语言如同一台穿着皮夹克的调试控制台。首页和产品界面采用近黑色的深紫夜色（`{colors.surface-canvas-dark}` / `{colors.surface-night}`），布满星场纹理和漂浮的贴纸风格吉祥物——宇航员、怪兽、路障——打破了可观测性产品的严肃感。标题使用一种粗犷的专有无衬线字体，其中最重要的关键词被lime-green高亮芯片（`{colors.accent-lime}`）包裹，仿佛文案本身已被开发者以红线标注过自己的控制台输出。

色彩搭配刻意保持狭窄：深夜黑色作为主背景，电光黄作为主要视觉焦点，亮粉色（`{colors.accent-pink}`）作为次要强调，紫色-中（`{colors.accent-violet-mid}`）用于标签芯片和细线描边。白色在两个场景中出现——作为深色背景上的文字，以及作为价格、联系方式和内容密集页面的背景，以便开发者能快速扫描密集表格。"单一主操作按钮"的视觉呈现根据上下文反转：在浅色背景上为黑紫填充（`{colors.primary}`），文字为白色；在深色背景上为白色填充，文字为深色。无论极性如何，按钮始终被视为最强的UI交互提示。

字体清晰分为三个家族：首屏和章节开头使用定制的无衬线显示字体（粗壮、近紧凑、略带趣味性），UI 文本角色使用 Rubik（正文、标题副标、按钮标签），代码使用 Monaco。按钮和标题几乎始终采用大写，并带有 0.2px 字距提升，以呈现终端输出的清晰感。

**关键特性：**
- 双极画布系统：营销首屏和产品功能页使用深紫夜色（`{colors.surface-canvas-dark}`），定价、联系表单和密集参考内容页使用白色（`{colors.surface-canvas-light}`）——该系统从不试图模糊两者之间的界限。
- Lime关键词高亮 (`{colors.accent-lime}`) 作为一种排版手段，而非颜色样本——它将单个词语包裹在主标题中，用以在阅读流中实现语法高亮效果。
- 贴纸插画系统：浮动的吉祥物角色，采用手绘轮廓，出现在章节交界处，绝不嵌入卡片内部——它们在密集信息块之间营造节奏与个性。
- `{typography.button-cap}` 和 `{typography.eyebrow}` 中的大写眉线与按钮帽，保持一致的 0.2px 字距提升，赋予品牌“开发者控制台”的节奏感。
- 单一主行动按钮层级：每页仅有一个填充按钮，显示为浅色背景上的 `{colors.primary}` 或深色背景上的 `{colors.on-primary}`；虚线和透明变体被降级。
- 卡片背景遵循画布规则：暗色区域嵌套暗色卡片（`{colors.ink-deep}` 带细微细线），亮色区域嵌套白色卡片，边框为 `{colors.hairline-cloud}` —— 铬色保持一致，仅极性反转。
- 首页定价页的色彩节奏为奶油白层级，其中一级深色反向“推荐”层级 (`{colors.surface-night}`)，避免采用典型的加边框推荐模式。

## 配色

> **中文导读**　先看主色 `#150f23`，再对照以下色值在背景、文字和操作中的分工。`primary`（#150f23）、`ink-deep`（#1f1633）、`on-primary`（#ffffff）、`accent-lime`（#c2ef4e）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#150f23` | `主要操作` |
| `ink-deep` | `#1f1633` | `文字与图形` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `accent-lime` | `#c2ef4e` | `强调` |
| `accent-pink` | `#fa7faa` | `强调` |
| `accent-violet` | `#6a5fc1` | `强调` |
| `accent-violet-deep` | `#422082` | `强调` |
| `accent-violet-mid` | `#79628c` | `强调` |
| `surface-canvas-dark` | `#1f1633` | `界面表面` |
| `surface-canvas-light` | `#ffffff` | `界面表面` |
| `surface-night` | `#150f23` | `界面表面` |
| `surface-press-light` | `#f0f0f0` | `界面表面` |
| `surface-press-stronger` | `#efefef` | `界面表面` |
| `hairline-violet` | `#362d59` | `细边线` |
| `hairline-cool` | `#cfcfdb` | `细边线` |
| `hairline-cloud` | `#e5e7eb` | `细边线` |
| `ink` | `#1f1633` | `文字与图形` |
| `ink-press` | `#1a1a1a` | `文字与图形` |
| `on-dark-muted` | `#bdb8c0` | `对应背景上的前景色` |
| `on-dark-faint` | `#3f3849` | `对应背景上的前景色` |
| `ring-focus` | `#9dc1f5` | `专用色，参照下文` |

> **源页面：** 首页 (`/welcome/`)，产品/错误监控，联系/企业，定价。

### 品牌与强调色
- **午夜紫** (`{colors.primary}` — `#150f23`)：系统的主行动色，也是最深的界面底色。用于浅色背景上的填充主操作按钮、代码块背景，以及最深的卡片。
- **墨紫** (`{colors.ink-deep}` — `#1f1633`)：略浅于主色，此色为营销主视觉背景，也是浅色背景上的默认正文颜色——一个色值同时承担背景与文字色的双重作用。
- **电黄绿** (`{colors.accent-lime}` — `#c2ef4e`)：标志性的高亮色。以语法高亮芯片的形式包裹单个标题关键词 (`{rounded.xs}` 角，无垂直内边距，12px 水平内边距）。也用于波浪状页脚分隔线描边。绝不作为按钮背景。
- **亮粉红** (`{colors.accent-pink}` — `#fa7faa`)：次要强调色，用于贴纸边框、图表点位及辅助强调——绝不用于按钮，绝不用于正文字号的文字。
- **紫色链接** (`{colors.accent-violet}` — `#6a5fc1`)：当需要超出下划线的强调时，用于内联链接的颜色。
- **深紫** (`{colors.accent-violet-deep}` — `#422082`): 联系表单中下拉选择框的填充色；也用于深色区域内的焦点卡片。
- **中紫** (`{colors.accent-violet-mid}` — `#79628c`): 标签芯片的填充色和深色背景上的浅强调色。

### 界面底色
- **深画布** (`{colors.surface-canvas-dark}` — `#1f1633`): 首屏、产品页和功能页的背景色。承载最深的氛围重量。
- **夜色** (`{colors.surface-night}` — `#150f23`): 深画布上的卡片、代码块，以及“推荐”定价层级。
- **浅画布** (`{colors.surface-canvas-light}` — `#ffffff`): 定价页、联系页和密集参考页的背景色。
- **表面轻压** (`{colors.surface-press-light}` — `#f0f0f0`) 和 **压强更强** (`{colors.surface-press-stronger}` — `#efefef`): 深色背景上反色按钮的按下/激活填充色。
- **发丝紫** (`{colors.hairline-violet}` — `#362d59`): 深色卡片上的 1px 边框。
- **发丝冷色** (`{colors.hairline-cool}` — `#cfcfdb`): 文本输入框和表单字段上的 1px 边框。
- **发丝云色** (`{colors.hairline-cloud}` — `#e5e7eb`): 浅画布上的定价表分隔线和定价卡片边框。

### 文字
- **主色文字** (`{colors.on-primary}` — `#ffffff`): 所有深画布上的文字，所有填充深色按钮上的 CTA 标签。
- **墨色** (`{colors.ink}` — `#1f1633`): 浅画布上的正文文字；与深画布的十六进制值相同，重新用于文字显示。
- **墨色压强** (`{colors.ink-press}` — `#1a1a1a`): 专用于深色背景上反色按钮的按下/激活状态。
- **在深色柔和背景上** (`{colors.on-dark-muted}` — `rgba(255,255,255,0.72)`): 次级文本、标题说明和表格单元格内容在深色背景上的显示。
- **在深色浅色背景上** (`{colors.on-dark-faint}` — `rgba(255,255,255,0.18)`): 透明的深色背景表面 —— 用于悬浮按钮填充和变暗的导航项。

### 语义色
- **聚焦环** (`{colors.ring-focus}` — `rgba(59,130,246,0.5)`): 透明蓝色聚焦环 —— 系统中唯一的蓝色，专用于表单字段的键盘聚焦状态。

## 字体排版

> **中文导读**　标题样张使用 `Sentri Display, Rubik, system-ui, sans-serif`，字号 `88px`，字重 `700`，行高 `1.2`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-hero` | `Sentri Display, Rubik, system-ui, sans-serif` | `88px` | `700` | `1.2` | `0` |
| `display-large` | `Sentri Display, Rubik, system-ui, sans-serif` | `60px` | `500` | `1.1` | `0` |
| `heading-xl` | `Rubik, -apple-system, system-ui, Segoe UI, Helvetica, Arial, sans-serif` | `30px` | `500` | `1.2` | `0` |
| `heading-lg` | `Rubik, -apple-system, system-ui, sans-serif` | `27px` | `500` | `1.25` | `0` |
| `heading-md` | `Rubik, -apple-system, system-ui, sans-serif` | `24px` | `500` | `1.25` | `0` |
| `heading-sm` | `Rubik, -apple-system, system-ui, sans-serif` | `20px` | `600` | `1.25` | `0` |
| `body-lg` | `Rubik, -apple-system, system-ui, sans-serif` | `16px` | `400` | `2.0` | `0` |
| `body-strong` | `Rubik, -apple-system, system-ui, sans-serif` | `16px` | `600` | `1.5` | `0` |
| `body-md` | `Rubik, -apple-system, system-ui, sans-serif` | `16px` | `500` | `1.5` | `0` |
| `eyebrow` | `Rubik, -apple-system, system-ui, sans-serif` | `15px` | `500` | `1.4` | `0` |
| `button-cap` | `Rubik, -apple-system, system-ui, sans-serif` | `14px` | `700` | `1.14` | `0.2px` |
| `button-cap-light` | `Rubik, -apple-system, system-ui, sans-serif` | `14px` | `500` | `1.29` | `0.2px` |
| `caption` | `Rubik, -apple-system, system-ui, sans-serif` | `14px` | `400` | `1.43` | `0` |
| `micro-cap` | `Rubik, -apple-system, system-ui, sans-serif` | `10px` | `600` | `1.8` | `0.25px` |
| `code` | `Monaco, Menlo, Ubuntu Mono, monospace` | `16px` | `400` | `1.5` | `0` |
| `code-strong` | `Monaco, Menlo, Ubuntu Mono, monospace` | `16px` | `700` | `1.5` | `0` |

### 字体族

显示层级是一种专有几何无衬线字体，具有粗壮、接近紧凑的比例，以及略带反叛个性（闭合开口、光学应力字形）。当不可用时，降级使用 **Rubik** 的更重字重以保证视觉连贯性。

UI 层级是 **Rubik** —— 一种开源的希伯来语/拉丁语无衬线字体，在 Google Fonts 上提供 —— 并具备系统降级方案 (`-apple-system, system-ui, Segoe UI, Helvetica, Arial`)。Rubik 负责所有正文、标题说明、按钮和标题行的显示。

代码层级是 **Monaco**，备选为 Menlo 和 Ubuntu Mono —— 用于代码块、安装片段和内联令牌。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-hero}` | 88px | 700 | 1.2 | 0 | 市场主视觉标题（单行注意力焦点） |
| `{typography.display-large}` | 60px | 500 | 1.1 | 0 | 在深色背景上的板块标题 |
| `{typography.heading-xl}` | 30px | 500 | 1.2 | 0 | 在浅色背景上的页面标题（例如：“适用于所有规模开发团队的定价方案”） |
| `{typography.heading-lg}` | 27px | 500 | 1.25 | 0 | 首屏主视觉，大卡片标题 |
| `{typography.heading-md}` | 24px | 500 | 1.25 | 0 | 卡片标题，页面内章节标题 |
| `{typography.heading-sm}` | 20px | 600 | 1.25 | 0 | 紧凑卡片标题，列表组标题 |
| `{typography.body-lg}` | 16px | 400 | 2.0 | 0 | 营销段落正文 —— 用于首屏副文本的轻盈、两行字距变体 |
| `{typography.body-strong}` | 16px | 600 | 1.5 | 0 | 加粗正文，首句 |
| `{typography.body-md}` | 16px | 500 | 1.5 | 0 | 默认 UI 正文，表格单元格，表单标签 |
| `{typography.eyebrow}` | 15px | 500 | 1.4 | 0 | 大标题上方的章节眉饰，全大写 |
| `{typography.button-cap}` | 14px | 700 | 1.14 | 0.2px | 填充按钮标签（大写） |
| `{typography.button-cap-light}` | 14px | 500 | 1.29 | 0.2px | 半透明/轮廓按钮标签（大写） |
| `{typography.caption}` | 14px | 400 | 1.43 | 0 | 底部文本，细小说明，辅助文案 |
| `{typography.micro-cap}` | 10px | 600 | 1.8 | 0.25px | 状态标签，徽章文本，微眉饰 |
| `{typography.code}` | 16px | 400 | 1.5 | 0 | 代码块内容 |
| `{typography.code-strong}` | 16px | 700 | 1.5 | 0 | 高亮代码关键词 |

### 排版原则
- **两个主导的世界。** 广告文案使用 2.0 行高在 `{typography.body-lg}` 上 —— 非常松散，留有充足的呼吸空间。功能型 UI 文案使用 1.5 行高在 `{typography.body-md}` 上 —— 更密集，更接近控制台输出。这一选择是刻意为之：广告文案读起来像散文，产品文案读起来像日志。
- **大写搭配字距。** 所有按钮标签和眉线均采用大写，并带有 0.2px 字距。这是品牌的字型标志 —— 将控制台提示的节奏应用于 UI 的交互元素。
- **标题作为语法结构。** 首屏主视觉的结构设计使得单个关键词可以被包裹在 `{colors.accent-lime}` 高亮芯片中，而不会破坏阅读顺序。将青色芯片视为字级装饰，而非独立组件。

### 关于字体替代方案
Rubik 在 Google Fonts 上开源，是除首屏主视觉外的默认安全选择。对于专有显示无衬线字体，合适的开源替代方案是 **Space Grotesk**（更重的字重）、**Archivo**（半紧凑字重）或 **Hubot Sans**（在光学尺寸轴的较重端）—— 所有字体均保持相同的粗壮、近乎紧凑的轮廓。在替换时，行高需下调 0.05，因为专有字体在大尺寸下具有更紧凑的行间距。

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
| `section` | `96px` |

### 间距系统
- **基础单位**：8px
- **令牌**: `{spacing.xxs}` 2px · `{spacing.xs}` 4px · `{spacing.sm}` 8px · `{spacing.md}` 12px · `{spacing.lg}` 16px · `{spacing.xl}` 24px · `{spacing.xxl}` 32px · `{spacing.section}` 96px
- **节区间距**: `{spacing.section}` 96px 在桌面端主要页面区块之间，移动端收缩为 `{spacing.xxl}` 32px–48px。
- **卡片内部间距**: `{spacing.xxl}` 32px 在定价卡片和大型功能卡片中；`{spacing.lg}` 16px 在紧凑标签/徽章组中。
- **表单字段间距**: `{spacing.sm}` 8px 垂直，`{spacing.md}` 12px 水平 — 与文本输入框令牌完全一致。

### 网格与容器
- 营销页面采用宽大的居中容器，外侧留有充足的栏间距；最大宽度约为 1152px（其中一个提取的断点值），内部内容在 12 概念列上自适应布局。
- 定价方案在桌面端分为 4 级卡片行，中等宽度下收缩为 2 级及以上，移动端进一步收缩为 1 级及以上。
- 联系表单采用 2 列字段布局（姓名分列并排），置于单个浅色画布面板内。
- 断点阶梯式变化为 1440 → 1152 → 992 → 768 → 640 → 576 — 参见响应式行为。

### 空白空间设计哲学
深色画布对空白区域的吸收方式与浅色画布不同。在深色背景上，品牌在条带之间充分扩展 `{spacing.section}`，以便浮动的吉祥物和星云纹理有空间呼吸。在浅色背景上（如定价页、联系方式页），空白区域收紧——内容密度优先，因为用户在浏览、比较和行动。经验法则：首屏和功能页面留白充足，交易类页面内容紧凑。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 | 画布上为平铺，无阴影 | 默认背景，深色或浅色 |
| 1 | `box-shadow: rgba(0,0,0,0.08) 0 2px 8px 0` | 深色画布上的反色按钮（浅色填充从深色背景升起） |
| 2 | `box-shadow: rgba(0,0,0,0.1) 0 10px 15px -3px, rgba(0,0,0,0.1) 0 4px 6px -4px` | 浅色画布上的浮动卡片，模态框 |
| 3 | `box-shadow: rgb(21,15,35) 0 0 8px 6px` | 深色首屏上主操作按钮周围呈现发光光环——深色本身成为阴影，形成按钮周围的画面边缘效果 |
| 4 | `box-shadow: rgba(0,0,0,0.18) 0 0.5rem 1.5rem` | 深色画布上按下状态的反色按钮 |

### 装饰性深度
Sentri 的深度并不来自阴影效果——它来自于首屏主视觉上的**星场纹理**（低透明度的浅白色在紫色背景上细小的针点），**漂浮的贴纸吉祥物**（采用手绘轮廓和饱和填充绘制，叠加在画布之上且无阴影），以及页脚上方的**青色波浪分隔线**。这些具象元素在扁平化设计系统中承担了阴影堆叠的功能——它们引导视线，明确区分一个区域的结束与另一个区域的开始。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（4px）、`sm`（6px）、`md`（8px）、`lg`（10px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `4px` |
| `sm` | `6px` |
| `md` | `8px` |
| `lg` | `10px` |
| `xl` | `12px` |
| `xxl` | `18px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 4px | 标签、状态胶囊、青色关键词高亮芯片 |
| `{rounded.sm}` | 6px | 文本输入框、搜索框 |
| `{rounded.md}` | 8px | 主按钮与反色按钮、代码块、下拉选择框 |
| `{rounded.lg}` | 10px | 通用 div、容器区块 |
| `{rounded.xl}` | 12px | 价格卡片、功能卡片、导航胶囊边框 |
| `{rounded.xxl}` | 18px | 图片容器、大尺寸首屏插图 |
| `{rounded.full}` | 9999px | 头像、圆形图标按钮 |

### 摄影几何
网站不使用传统摄影——它使用**插画贴纸和产品 UI 截图**，在几何角色上大致等同。产品 UI 草图置于 `{rounded.xxl}` 18px 容器内，通常略微倾斜轴线，置于无边框的深色画布上。贴纸吉祥物完全没有容器——直接叠加在画布上，常跨越区域边界以打破网格。客户 Logo 条款中的头像处理为简单的灰度文字标志，而非照片。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“按版本归并异常”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-cap} · 圆角 {rounded.md} · 内边距 12px 16px` |
| `button-primary-pressed` | `背景色 {colors.surface-press-stronger} · 文字色 {colors.ink-press} · 排版 {typography.button-cap} · 圆角 {rounded.md} · 内边距 12px 16px` |
| `button-inverted` | `背景色 {colors.on-primary} · 文字色 {colors.ink-deep} · 排版 {typography.button-cap} · 圆角 {rounded.md} · 内边距 12px 16px` |
| `button-inverted-pressed` | `背景色 {colors.surface-press-light} · 文字色 {colors.ink-press} · 排版 {typography.button-cap} · 圆角 {rounded.md} · 内边距 12px 16px` |
| `button-ghost-on-dark` | `背景色 {colors.on-dark-faint} · 文字色 {colors.on-primary} · 排版 {typography.button-cap} · 圆角 {rounded.xl} · 内边距 8px` |
| `button-violet-token` | `背景色 {colors.accent-violet-mid} · 文字色 {colors.on-primary} · 排版 {typography.button-cap-light} · 圆角 {rounded.xl} · 内边距 8px 16px` |
| `button-disabled` | `背景色 {colors.hairline-cloud} · 文字色 {colors.on-dark-muted} · 排版 {typography.button-cap} · 圆角 {rounded.md} · 内边距 12px 16px` |
| `pill-neutral-dark` | `背景色 {colors.surface-night} · 文字色 {colors.on-primary} · 排版 {typography.caption} · 圆角 {rounded.xs} · 内边距 4px 8px` |
| `chip-lime-keyword` | `背景色 {colors.accent-lime} · 文字色 {colors.ink-deep} · 排版 {typography.display-hero} · 圆角 {rounded.xs} · 内边距 0 12px` |
| `text-input` | `背景色 {colors.surface-canvas-light} · 文字色 {colors.ink-deep} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 8px 12px` |
| `text-input-focused` | `背景色 {colors.surface-canvas-light} · 文字色 {colors.ink-deep} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 8px 12px` |
| `select-violet` | `背景色 {colors.accent-violet-deep} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 8px 16px` |
| `card-pricing` | `背景色 {colors.surface-canvas-light} · 文字色 {colors.ink-deep} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 32px` |
| `card-pricing-featured` | `背景色 {colors.surface-night} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 32px` |
| `card-feature-dark` | `背景色 {colors.ink-deep} · 文字色 {colors.on-primary} · 排版 {typography.body-lg} · 圆角 {rounded.xxl} · 内边距 32px` |
| `card-spotlight-violet` | `背景色 {colors.accent-violet-deep} · 文字色 {colors.on-primary} · 排版 {typography.body-lg} · 圆角 {rounded.xxl} · 内边距 32px` |
| `code-block` | `背景色 {colors.surface-night} · 文字色 {colors.on-primary} · 排版 {typography.code} · 圆角 {rounded.md} · 内边距 16px` |
| `link-on-dark` | `背景色 {colors.surface-canvas-dark} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 0px` |
| `link-on-light` | `背景色 {colors.surface-canvas-light} · 文字色 {colors.ink-deep} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 0px` |
| `nav-bar-light` | `背景色 {colors.surface-canvas-light} · 文字色 {colors.ink-deep} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 16px 24px` |
| `footer-light` | `背景色 {colors.surface-canvas-light} · 文字色 {colors.ink-deep} · 排版 {typography.caption} · 圆角 {rounded.xs} · 内边距 32px 24px` |

> **未记录悬停状态。** 下方每个规范仅显示默认和按下/激活状态。变体作为前文 `components:` 块中的正式条目。

### 按钮

**`button-primary`** — 在浅色背景上占主导的 CTA。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体 `{typography.button-cap}`（大写，14px / 700，0.2px 字距），内边距 `{spacing.md} {spacing.lg}`（12px 16px），圆角 `{rounded.md}`。在深色首屏背景上，增加层级为 3 的发光光环以突出。
- 按下状态存在于 `button-primary-pressed`：背景变为 `{colors.surface-press-stronger}`，文字变为 `{colors.ink-press}`。按钮在按下时实际实现了极性反转。

**`button-inverted`** — 在深色画布上占主导的 CTA；视觉层级相同，极性反转。
- 背景 `{colors.on-primary}`（白色），文字 `{colors.ink-deep}`，字体相同 `{typography.button-cap}`，圆角 `{rounded.md}`。
- 按下 `button-inverted-pressed`：背景变为 `{colors.surface-press-light}`，文字变为 `{colors.ink-press}`。

**`button-ghost-on-dark`** — 在深色画布上的次要操作按钮（例如，“获取演示”位于“开始使用”旁边）。
- 半透明填充 `{colors.on-dark-faint}`，文字 `{colors.on-primary}`，字体 `{typography.button-cap}`，内边距 `{spacing.sm}`（8px），圆角 `{rounded.xl}`。半透明填充让画布纹理透出。

**`button-violet-token`** — 用于产品导航栏内联用的胶囊形标签/分类按钮。
- 背景 `{colors.accent-violet-mid}`，文字 `{colors.on-primary}`，字体 `{typography.button-cap-light}`，内边距 `{spacing.sm} {spacing.lg}`（8px 16px），圆角 `{rounded.xl}`，添加 1px 的细线边框，边框颜色为略微更深的紫罗兰色。

**`button-disabled`**
- 背景 `{colors.hairline-cloud}`，文字 `{colors.on-dark-muted}`，其余部分与 `button-primary` 相同。

### 卡片与容器

**`card-pricing`** — 价格页上的标准层级卡片。
- 背景 `{colors.surface-canvas-light}`，文字 `{colors.ink-deep}`，内边距 `{spacing.xxl}` 32px，圆角 `{rounded.xl}` 12px，添加 1px `{colors.hairline-cloud}` 边框。标题位于顶部，使用 `{typography.heading-md}`，价格使用 `{typography.display-large}`，功能列表使用 `{typography.body-md}`，主操作按钮固定在卡片底部。

**`card-pricing-featured`** — 深色反转的“推荐”层级（Sentri 使用“企业”层级作为推荐层级）。
- 背景 `{colors.surface-night}`，文字 `{colors.on-primary}`，其余结构与 `card-pricing` 相同。反转（而非使用边框加亮卡片）是品牌的独特选择——推荐层级体现品牌声音，而非作为营销装饰。

**`card-feature-dark`** — 大型特性带卡片，置于深色背景上，用于锚定产品特性说明。
- 背景 `{colors.ink-deep}`，文字 `{colors.on-primary}`，内边距 `{spacing.xxl}` 32px，圆角 `{rounded.xxl}` 18px。通常包含一个 UI 原型，加上一个 27px 标题和 16px 正文。

**`card-spotlight-violet`** — 强调特性卡片，采用更深的紫罗兰色填充，用于“仅 Sentry 功能”能力带。
- 背景 `{colors.accent-violet-deep}`，文字 `{colors.on-primary}`，内边距 `{spacing.xxl}`，圆角 `{rounded.xxl}`。深紫色作为特性亮点呈现，但未脱离品牌紫色家族。

**`code-block`** — 代码/安装片段。
- 背景 `{colors.surface-night}`，文字 `{colors.on-primary}` 使用 `{typography.code}` 字体。内边距 `{spacing.lg}` 16px，圆角 `{rounded.md}`。在深色画布上，代码块几乎与画布平齐，仅通过稍深的填充加以区分。

### 输入与表单

**`text-input`** — 联系表单中的首名/姓氏/邮箱等字段。
- 背景 `{colors.surface-canvas-light}`，文字 `{colors.ink-deep}`，类型 `{typography.body-md}`，内边距 `{spacing.sm} {spacing.md}`（8px 12px），圆角 `{rounded.sm}` 6px，1px `{colors.hairline-cool}` 边框。
- 聚焦状态在 `text-input-focused`：填充相同，但增加一个内嵌阴影 `rgba(0,0,0,0.15) 0 2px 10px inset`，以暗示向内按压的深度。

**`select-violet`** — 用于深色联系面板内的下拉菜单变体。
- 背景 `{colors.accent-violet-deep}`，文字 `{colors.on-primary}`，类型 `{typography.body-md}`，内边距 `{spacing.sm} {spacing.lg}`，圆角 `{rounded.md}`。因其不模仿普通文本输入，而是呈现为刻意的品牌表面而具有辨识度。

### 导航

**`nav-bar-light`** — 在浅色页面（定价、联系、文档）上的标准顶部导航栏。
- 背景 `{colors.surface-canvas-light}`，文字 `{colors.ink-deep}`，字体 `{typography.body-md}`。左侧logo文字标识尺寸约为 145×32px，主导航项居中于栏中并带有下拉箭头，右侧为一个 `Get Demo` 透明 + `Get Started` 填充的 `button-primary` 对。内边距 `{spacing.lg} {spacing.xl}`（16px 24px）。

**深色变体顶部导航栏** — 用于首页；结构相同，但极性反转，置于 `{colors.surface-canvas-dark}` 上。右侧按钮变为 `button-inverted`。

**移动端导航** — 在 768px 断点以下折叠为一个汉堡菜单切换按钮；下拉箭头变为全宽度的折叠面板项。

### 胶囊状标签、徽章和高亮标签

**`pill-neutral-dark`** — 在深色背景上使用的较小状态或分类胶囊标签。
- 背景 `{colors.surface-night}`，文字 `{colors.on-primary}`，字体 `{typography.caption}` 12px，内边距 `{spacing.xs} {spacing.sm}`（4px 8px），圆角 `{rounded.xs}` 4px。

**`chip-lime-keyword`** — 用于首屏展示标题中单个词语的标志性内联高亮标签。
- 背景 `{colors.accent-lime}`，文字 `{colors.ink-deep}`，字体与周围环境一致 `{typography.display-hero}`，圆角 `{rounded.xs}` 4px，内边距 `0 {spacing.md}`（12px 水平，0 垂直，使标签紧贴标题高度）。

### 标志性组件

**贴纸吉祥物层** — 手绘轮廓的示意图角色（宇航员、卡通怪物、交通锥、调试头像），使用饱和的 `{colors.accent-pink}` / `{colors.accent-lime}` 填充。吉祥物放置在章节交界处，常以 30–40% 高度重叠章节边界，无容器边框或阴影。它们作为装饰性章节标记和品牌个性载体——绝不嵌入卡片内，也不作为按钮使用。

**青色波浪式页脚分隔线** — 一笔手绘的 `{colors.accent-lime}` 波浪线，约 3px 描边，位于页脚上方，全容器宽度。替代原本的 1px 细线分隔线，以富有个性的笔触呈现。

**星空背景主视觉纹理** — 在主视觉画布上叠加一层极低透明度的浅白点状紫底图案。为深色画布增添氛围感深度，但不显露出装饰元素。以背景图片形式实现，而非重复的 CSS 样式。

**窗口边框 UI 模板** — 产品 UI 截图置于 `{rounded.xxl}` 容器中，常倾斜 ±2–3 度偏离轴线，位置上覆盖在深色功能页面的边界区域。边框本身仅是带有细微发丝状边线的圆角图像；内容为实际的产品 UI。

**`link-on-dark`** — 在深色背景上正文中的内联链接。默认文本为 `{colors.on-primary}`，使用 `{typography.body-md}` 字体，带有持续存在的下划线；下划线即为交互区域，无颜色变化。与正文内容紧贴，无内边距，圆角仅继承自 `{rounded.xs}`。

**`link-on-light`** — 在浅色背景上正文中的内联链接。与 `link-on-dark` 保持相同的形状规范，但文本为 `{colors.ink-deep}`。应用于定价页、联系页和文档页。

**`footer-light`** — 全站底部栏，基于浅色画布模板（适用于定价、联系、文档页面）。
- 背景 `{colors.surface-canvas-light}`，文字 `{colors.ink-deep}`，字体 `{typography.caption}`，内边距 `{spacing.xxl} {spacing.xl}`（32px 24px）。顶部为青色波浪分隔线 —— 参见标志性组件。包含三至四列的链接组，底部右角为横向社交图标条，最底部为小型法律/版权行，文字为 `{typography.caption}`。

## 设计建议与禁忌

> **中文导读**　应用到异常监控时，保持“深紫电绿插画风”的视觉层次。用于舒缓阅读前，先复核信息密度与主操作的可见性。

### 做
- 为显示标题和底部波浪分隔线中的关键词高亮标签保留 `{colors.accent-lime}` — 严禁将其用作按钮背景，严禁用于正文文本。
- 每个 `button-primary` 都需搭配大写 `{typography.button-cap}`，字距为 0.2px — 这种节奏是品牌的一部分，而非一种风格选择。
- 将深色画布（`{colors.surface-canvas-dark}`）和浅色画布（`{colors.surface-canvas-light}`）视为两个完整的世界 — 让其中一个专属于营销/功能页面，另一个专属于交易类页面，不可半途妥协。
- 使用贴纸吉祥物来打破板块边界 — 允许它们重叠、倾斜和漂浮；将其限制在卡片内会削弱其个性。
- 在特色定价列中使用 `card-pricing-featured`（深色反色层级）而非带有强调色边框的浅色层级。
- 功能型界面表面正文行高默认为 1.5，营销型界面表面为 2.0 — 这种差异是刻意设计的。

### 不做
- 不得引入除 `{colors.accent-lime}` 和 `{colors.accent-pink}` 之外的额外强调色 — 增加青色、橙色或黄色会稀释紫色与青绿色的标志性配色。
- 不要在深色画布上的卡片上添加阴影效果 — 深度来自纹理和插画，而非深色背景上的明暗阴影，否则会模糊紫色调。
- 不要在任何地方使用 `{typography.display-hero}` (88px)，除了营销首屏——即使子页面也最多限制在 `{typography.display-large}` (60px)。
- 不要把正文文字放在 `{colors.accent-lime}` 中——这是芯片色，不是字体色，会在正文尺寸下破坏对比度。
- 不要将 `{colors.primary}` 按钮软化为品牌紫——近黑色才是重点；无论背景极性如何，它都读作最具权威性的操作。
- 不要把插画吉祥物放在卡片或受限容器内——它们的职责是打破网格，而不是占据空间。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 4K / 宽屏 | ≥ 1440px | 全部 4 级定价行，首屏插画与标题并列，全尺寸显示 |
| 桌面端 | 1152–1440px | 默认内容最大宽度为 1152px，所有 4 级模式保持不变 |
| 笔记本端 | 992–1151px | 定价收缩为 2 及以上行，导航保持横向 |
| 平板端 | 768–991px | 2 列功能网格收缩为 1 及以上；导航仍横向但压缩显示 |
| 大手机端 | 640–767px | 出现汉堡菜单；首屏展示从 88px 缩小至 ~56px |
| 手机端 | 576–639px | 全部单列布局；节区边距从 96px 压缩至 32–48px |
| 小手机端 | 1–575px | 紧凑模式；贴纸吉祥物缩小或完全隐藏，以保持内容优先级 |

### 触摸目标
- 主操作按钮在移动端达到最小 44×44px（12px 垂直内边距 × 16px 字体 + 行高 = ~44px）。符合 WCAG AAA 触摸目标规范。
- 导航栏和功能区域中的胶囊标签和徽章始终保持在 32×32px 以上，即使在小型移动端断点下也保持，必要时放大而非缩小。
- 表单字段在移动端联系页面保持最小 44px 高度。

### 压缩策略
- **首屏主视觉标题** 在断点阶梯中从 88px → 60px → 48px 逐步缩小，青色关键词标签在每一步均保持内边距和圆角。
- **定价层级** 从 4-up → 2-up → 1-up 逐步递增。突出的深色层级始终在视觉上保持区分，任何断点下都不会失去其反色效果。
- **贴纸吉祥物** 逐步降低强调程度：在桌面端它们会跨越区域边界；在平板端移入区域内边距内对齐；在小型移动端通过 `display: none` 隐藏大部分，以保持内容可读性。
- **顶部导航** 在小于 768px 时折叠为汉堡菜单；下拉菜单采用与页面相同的画布对比（首屏为深色，定价页为浅色）。
- **代码块** 在每个断点处均保持 16px Monaco 字体 —— 它们从不缩小 —— 但当溢出时切换为水平滚动而非换行。

### 图片行为
- 产品 UI 原型按比例缩放；在小尺寸移动端时，通常锚定在一边并出现水平溢出，而非缩小到无法阅读。
- 粘贴人设图标在移动端断点处按 50–70% 缩放，保留其个性，但让出屏幕空间给内容。
- 绿色页脚波浪线将 SVG 缩放至容器宽度，同时保持描边宽度在视觉上一致。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。不要重建系统 —— 只是扩展它。
2. 直接引用组件名称和令牌（`{colors.accent-lime}`, `{button-primary}-pressed`, `{rounded.xxl}`）—— 不得 paraphrase。
3. 编辑后运行 `npx @google/design.md lint DESIGN.md` — `broken-ref`、`contrast-ratio` 和 `orphaned-tokens` 警告自动标记问题。
4. 新增变体作为独立组件条目（`-pressed`, `-disabled`, `-focused`）—— 不将其嵌入正文内容中。
5. 产品 UI 正文默认使用 `{typography.body-md}`，营销文案默认使用 `{typography.body-lg}` —— 两者之间的差异是刻意设计且具有承载力的。
6. 保持 `{colors.accent-lime}` 稀有 —— 每个视口仅一个绿色元素。这种标志之所以有效，正是因为其稀有。
7. 当为新界面添加极化效果时，选择一个画布（`{colors.surface-canvas-dark}` 或 `{colors.surface-canvas-light}`）并坚持使用它；不要在同一页面区域混合两种画布。

## 设计词元原值

```yaml
---
version: alpha
name: Sentri-Inspired-design-analysis
description: An inspired interpretation of Sentri's design language — a developer-tools brand built on a deep purple-violet midnight canvas, electric lime accents, and a slightly subversive illustrated personality. The system pairs a custom display sans (chunky, playful, near-condensed) with the open Rubik family for UI copy and Monaco for code, then leans on dark-on-light pricing surfaces, sticker-style mascots, and a single-color CTA hierarchy where black-violet buttons read as the primary action against either polarity.

colors:
  primary: "#150f23"
  ink-deep: "#1f1633"
  on-primary: "#ffffff"
  accent-lime: "#c2ef4e"
  accent-pink: "#fa7faa"
  accent-violet: "#6a5fc1"
  accent-violet-deep: "#422082"
  accent-violet-mid: "#79628c"
  surface-canvas-dark: "#1f1633"
  surface-canvas-light: "#ffffff"
  surface-night: "#150f23"
  surface-press-light: "#f0f0f0"
  surface-press-stronger: "#efefef"
  hairline-violet: "#362d59"
  hairline-cool: "#cfcfdb"
  hairline-cloud: "#e5e7eb"
  ink: "#1f1633"
  ink-press: "#1a1a1a"
  on-dark-muted: "#bdb8c0"
  on-dark-faint: "#3f3849"
  ring-focus: "#9dc1f5"

typography:
  display-hero:
    fontFamily: "Sentri Display, Rubik, system-ui, sans-serif"
    fontSize: 88px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: 0
  display-large:
    fontFamily: "Sentri Display, Rubik, system-ui, sans-serif"
    fontSize: 60px
    fontWeight: 500
    lineHeight: 1.1
    letterSpacing: 0
  heading-xl:
    fontFamily: "Rubik, -apple-system, system-ui, Segoe UI, Helvetica, Arial, sans-serif"
    fontSize: 30px
    fontWeight: 500
    lineHeight: 1.2
    letterSpacing: 0
  heading-lg:
    fontFamily: "Rubik, -apple-system, system-ui, sans-serif"
    fontSize: 27px
    fontWeight: 500
    lineHeight: 1.25
    letterSpacing: 0
  heading-md:
    fontFamily: "Rubik, -apple-system, system-ui, sans-serif"
    fontSize: 24px
    fontWeight: 500
    lineHeight: 1.25
    letterSpacing: 0
  heading-sm:
    fontFamily: "Rubik, -apple-system, system-ui, sans-serif"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: 0
  body-lg:
    fontFamily: "Rubik, -apple-system, system-ui, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 2.0
    letterSpacing: 0
  body-strong:
    fontFamily: "Rubik, -apple-system, system-ui, sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.5
    letterSpacing: 0
  body-md:
    fontFamily: "Rubik, -apple-system, system-ui, sans-serif"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0
  eyebrow:
    fontFamily: "Rubik, -apple-system, system-ui, sans-serif"
    fontSize: 15px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  button-cap:
    fontFamily: "Rubik, -apple-system, system-ui, sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.14
    letterSpacing: 0.2px
  button-cap-light:
    fontFamily: "Rubik, -apple-system, system-ui, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.29
    letterSpacing: 0.2px
  caption:
    fontFamily: "Rubik, -apple-system, system-ui, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
    letterSpacing: 0
  micro-cap:
    fontFamily: "Rubik, -apple-system, system-ui, sans-serif"
    fontSize: 10px
    fontWeight: 600
    lineHeight: 1.8
    letterSpacing: 0.25px
  code:
    fontFamily: "Monaco, Menlo, Ubuntu Mono, monospace"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  code-strong:
    fontFamily: "Monaco, Menlo, Ubuntu Mono, monospace"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.5
    letterSpacing: 0

rounded:
  xs: 4px
  sm: 6px
  md: 8px
  lg: 10px
  xl: 12px
  xxl: 18px
  full: 9999px

spacing:
  xxs: 2px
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
    typography: "{typography.button-cap}"
    rounded: "{rounded.md}"
    padding: 12px 16px
  button-primary-pressed:
    backgroundColor: "{colors.surface-press-stronger}"
    textColor: "{colors.ink-press}"
    typography: "{typography.button-cap}"
    rounded: "{rounded.md}"
    padding: 12px 16px
  button-inverted:
    backgroundColor: "{colors.on-primary}"
    textColor: "{colors.ink-deep}"
    typography: "{typography.button-cap}"
    rounded: "{rounded.md}"
    padding: 12px 16px
  button-inverted-pressed:
    backgroundColor: "{colors.surface-press-light}"
    textColor: "{colors.ink-press}"
    typography: "{typography.button-cap}"
    rounded: "{rounded.md}"
    padding: 12px 16px
  button-ghost-on-dark:
    backgroundColor: "{colors.on-dark-faint}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-cap}"
    rounded: "{rounded.xl}"
    padding: 8px
  button-violet-token:
    backgroundColor: "{colors.accent-violet-mid}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-cap-light}"
    rounded: "{rounded.xl}"
    padding: 8px 16px
  button-disabled:
    backgroundColor: "{colors.hairline-cloud}"
    textColor: "{colors.on-dark-muted}"
    typography: "{typography.button-cap}"
    rounded: "{rounded.md}"
    padding: 12px 16px
  pill-neutral-dark:
    backgroundColor: "{colors.surface-night}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
    padding: 4px 8px
  chip-lime-keyword:
    backgroundColor: "{colors.accent-lime}"
    textColor: "{colors.ink-deep}"
    typography: "{typography.display-hero}"
    rounded: "{rounded.xs}"
    padding: 0 12px
  text-input:
    backgroundColor: "{colors.surface-canvas-light}"
    textColor: "{colors.ink-deep}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 8px 12px
  text-input-focused:
    backgroundColor: "{colors.surface-canvas-light}"
    textColor: "{colors.ink-deep}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 8px 12px
  select-violet:
    backgroundColor: "{colors.accent-violet-deep}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 8px 16px
  card-pricing:
    backgroundColor: "{colors.surface-canvas-light}"
    textColor: "{colors.ink-deep}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: 32px
  card-pricing-featured:
    backgroundColor: "{colors.surface-night}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: 32px
  card-feature-dark:
    backgroundColor: "{colors.ink-deep}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-lg}"
    rounded: "{rounded.xxl}"
    padding: 32px
  card-spotlight-violet:
    backgroundColor: "{colors.accent-violet-deep}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-lg}"
    rounded: "{rounded.xxl}"
    padding: 32px
  code-block:
    backgroundColor: "{colors.surface-night}"
    textColor: "{colors.on-primary}"
    typography: "{typography.code}"
    rounded: "{rounded.md}"
    padding: 16px
  link-on-dark:
    backgroundColor: "{colors.surface-canvas-dark}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: 0px
  link-on-light:
    backgroundColor: "{colors.surface-canvas-light}"
    textColor: "{colors.ink-deep}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: 0px
  nav-bar-light:
    backgroundColor: "{colors.surface-canvas-light}"
    textColor: "{colors.ink-deep}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: 16px 24px
  footer-light:
    backgroundColor: "{colors.surface-canvas-light}"
    textColor: "{colors.ink-deep}"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
    padding: 32px 24px
---
```
