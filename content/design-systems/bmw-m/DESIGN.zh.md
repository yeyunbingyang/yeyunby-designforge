# BMW M · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　黑色大画幅托住车身轮廓，蓝紫红三条斜带标出运动系列，数据用短行大字。

BMW M 的营销界面底色是一块近乎纯黑的画布（`{colors.canvas}` — #000），采用白色 BMW Type Next Latin 字体呈现大标题，文字为 **自信的全大写 UPPERCASE**。该系统本身无任何装饰性元素；品牌能量源自 **全覆盖的汽车摄影** —— 车辆高速过弯、碳纤维轮毂细节、驾驶舱视角、赛车维修区场景 —— 这些画面以边缘对齐的方式填满整个区域。围绕摄影内容的 UI 银色元素保持极简：使用细的无衬线字体文字、分隔线为 1px 线条（`{colors.hairline}`），所有大写按钮标签在悬停前无填充效果。

**M 三色条纹** — `{colors.m-blue-light}` (#0066b1) → `{colors.m-blue-dark}` (#1c69d4) → `{colors.m-red}` (#e22718) — 作为品牌的标志性强调色，仅在 M 字标、赛车铬色、车辆科技亮点提示及车型标识上出现。它绝不会作为 CTA 颜色使用，也绝不用于背景填充 —— 三色条纹仅为品牌标识元素。

字体类型使用 **BMW Type Next Latin** 分为两种样式：常规字重用于显示和导航标签，轻字重用于正文和次要内容。显示尺寸采用字重 700（BMW 的标志性重但紧凑的设置），正文字体则降为字重 300（轻）。重显示与轻正文之间的对比是该系统的编辑特征。

**关键特性：**
- 几乎纯黑色的背景（`{colors.canvas}` — #000），文字为白色。系统几乎不进行任何反色处理——没有轻模式的营销界面。
- 显示标题使用大写 UPPERCASE 的 BMW Type Next Latin 字体，字重为 700。副标题保持句子格式，采用更轻的字重。
- M 三色（`{colors.m-blue-light}` / `{colors.m-blue-dark}` / `{colors.m-red}`）用于 4px 品牌条分隔线、M 字标装饰以及赛车运动铬色——绝不用于按钮或填充色。
- 照片完整填充整个区域，从边缘到边缘。车辆始终是视觉主体；UI 铬色退居为小尺寸的白色标签，叠加在照片上。
- 按钮为平面设计，圆角为 `{rounded.none}`（0px），标签采用大写且字距均匀。具有“工业精准感”的矩形轮廓就是品牌本身。
- 圆角在系统中大多为零。少数例外：`{rounded.full}` 在圆形图标按钮上（轮播箭头、聊天机器人启动器）和 `{rounded.sm}` 在少数小型切换胶囊按钮上。
- 间距充裕且对齐网格：`{spacing.section}`（96px）在主要区块之间；`{spacing.xxl}`（64px）在首屏图片区块内部；`{spacing.xl}`（40px）在内容卡片内部。

## 配色

> **中文导读**　先看主色 `#ffffff`，再对照以下色值在背景、文字和操作中的分工。`primary`（#ffffff）、`ink`（#ffffff）、`body`（#bbbbbb）、`body-strong`（#e6e6e6）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#ffffff` | `主要操作` |
| `ink` | `#ffffff` | `文字与图形` |
| `body` | `#bbbbbb` | `正文` |
| `body-strong` | `#e6e6e6` | `正文` |
| `muted` | `#7e7e7e` | `次要信息` |
| `hairline` | `#3c3c3c` | `细边线` |
| `hairline-strong` | `#262626` | `细边线` |
| `canvas` | `#000000` | `画布` |
| `surface-card` | `#1a1a1a` | `界面表面` |
| `surface-elevated` | `#262626` | `界面表面` |
| `surface-soft` | `#0d0d0d` | `界面表面` |
| `on-primary` | `#000000` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `m-blue-light` | `#0066b1` | `专用色，参照下文` |
| `m-blue-dark` | `#1c69d4` | `专用色，参照下文` |
| `m-red` | `#e22718` | `专用色，参照下文` |
| `bmw-blue` | `#1c69d4` | `专用色，参照下文` |
| `electric-blue` | `#0653b6` | `专用色，参照下文` |
| `carbon-gray` | `#2b2b2b` | `专用色，参照下文` |
| `warning` | `#f4b400` | `警告` |
| `success` | `#0fa336` | `成功` |

### 品牌与强调色
- **主要色**（`{colors.primary}` — #ffffff）：系统的主字体和主操作按钮颜色。用于 h1/h2/h3 显示、深色背景下的正文文本以及主按钮标签（按钮本身为透明或画布色——白色文字加轮廓才是按钮）。
- **M蓝光** (`{colors.m-blue-light}` — #0066b1): M三色条纹的第一个色阶，用于M徽标装饰和赛车铬色部件。
- **M深蓝** (`{colors.m-blue-dark}` — #1c69d4): 中间色阶。与`{colors.bmw-blue}`相同的十六进制颜色——宝马的传承企业蓝，重新用于M条纹的中间部分。
- **M红** (`{colors.m-red}` — #e22718): 第三个色阶。标志性的M动力红，用于条纹及赛车速度标注。
- **电蓝色** (`{colors.electric-blue}` — #0653b6): 专用于M xDrive电动车型页面的电动车装饰色。与传承蓝不同——感觉更冷，更具数字化特征。

### 界面底色
- **画布** (`{colors.canvas}` — #000000): 每个营销场景下的默认页面底色。纯黑色。
- **底色柔和** (`{colors.surface-soft}` — #0d0d0d): 与黑色几乎无差别的颜色，用于规格表单元格和靠近页脚的条带。
- **卡片底色** (`{colors.surface-card}` — #1a1a1a): 卡片、次级按钮、图标按钮的背景色。
- **抬升底色** (`{colors.surface-elevated}` — #262626): 比底色浅一级，用于深色区块内的嵌套卡片。
- **碳纤维灰** (`{colors.carbon-gray}` — #2b2b2b): 受碳纤维启发的表面色调，用于技术规格卡片。

### 边线与边框
- **细线** (`{colors.hairline}` — #3c3c3c): 在深色背景上的 1px 分隔线色调。用于段落之间、表格行之间、卡片轮廓周围。
- **强细线** (`{colors.hairline-strong}` — #262626): 与 `{colors.surface-elevated}` 相同的十六进制值——边框看起来像是抬升一级，而非墨线。

### 文字
- **墨色 / 深色背景上文字** (`{colors.on-dark}` — #ffffff): 所有标题和主要文本在深色画布上的显示颜色。
- **正文** (`{colors.body}` — #bbbbbb): 默认的行文本颜色（略偏冷于纯白）。用于正文段落和次要元数据。
- **强正文** (`{colors.body-strong}` — #e6e6e6): 强调的正文 / 首段段落。
- **弱化色** (`{colors.muted}` — #7e7e7e): 页脚链接、面包屑导航、图注。

### 语义色
- **警告色** (`{colors.warning}` — #f4b400): 非常稀少地用于技术警告提示。
- **成功** (`{colors.success}` — #0fa336): 订单确认状态（在营销界面中较为罕见）。

## 字体排版

> **中文导读**　标题样张使用 `BMWTypeNextLatin, sans-serif`，字号 `80px`，字重 `700`，行高 `1`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `BMWTypeNextLatin, sans-serif` | `80px` | `700` | `1` | `0` |
| `display-lg` | `BMWTypeNextLatin, sans-serif` | `56px` | `700` | `1.05` | `0` |
| `display-md` | `BMWTypeNextLatin, sans-serif` | `40px` | `700` | `1.1` | `0` |
| `display-sm` | `BMWTypeNextLatin, sans-serif` | `32px` | `700` | `1.15` | `0` |
| `title-lg` | `BMWTypeNextLatin, sans-serif` | `24px` | `700` | `1.3` | `0` |
| `title-md` | `BMWTypeNextLatin, sans-serif` | `20px` | `400` | `1.4` | `0` |
| `title-sm` | `BMWTypeNextLatin, sans-serif` | `18px` | `400` | `1.4` | `0` |
| `label-uppercase` | `BMWTypeNextLatin, sans-serif` | `14px` | `700` | `1.3` | `1.5px` |
| `body-md` | `BMWTypeNextLatin Light, BMWTypeNextLatin, sans-serif` | `16px` | `300` | `1.5` | `0` |
| `body-sm` | `BMWTypeNextLatin Light, sans-serif` | `14px` | `300` | `1.5` | `0` |
| `caption` | `BMWTypeNextLatin, sans-serif` | `12px` | `400` | `1.4` | `0.5px` |
| `button` | `BMWTypeNextLatin, sans-serif` | `14px` | `700` | `1` | `1.5px` |
| `nav-link` | `BMWTypeNextLatin, sans-serif` | `14px` | `400` | `1.4` | `0.5px` |

### 字体族
**BMW Type Next Latin** 是宝马官方授权的显示字体和正文字体。该系统使用两种字重：常规和轻。备用层级依次为 `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif`。

这种划分是刻意的字重配对：
- 显示 (700) 用于标题、导航标签、按钮文字和分类标签 —— “压铸”风格
- 轻 (300) 用于正文段落、描述性内容和次要元数据 —— “工程”风格

重显示字体与轻正文之间的对比是宝马编辑风格的标志 —— 请勿使用常规 (400) 显示字体或中等 (500) 正文字体来模糊这一对比。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 80px | 700 | 1.0 | 0 | 首屏主标题 (“THE ULTIMATE”, “MORE BMW M.”) |
| `{typography.display-lg}` | 56px | 700 | 1.05 | 0 | 小节标题 (“MORE FROM BMW M MAGAZINE.”) |
| `{typography.display-md}` | 40px | 700 | 1.1 | 0 | 子小节标题、车型名称 |
| `{typography.display-sm}` | 32px | 700 | 1.15 | 0 | CTA区域标题、分类页面标题 |
| `{typography.title-lg}` | 24px | 700 | 1.3 | 0 | 3 列以上卡片的标题 |
| `{typography.title-md}` | 20px | 400 | 1.4 | 0 | 卡片副标题、首段段落 |
| `{typography.title-sm}` | 18px | 400 | 1.4 | 0 | 规格标注、引言段落 |
| `{typography.label-uppercase}` | 14px | 700 | 1.3 | 1.5px | 首屏主视觉，分类标签，“查看更多”内联标签 |
| `{typography.body-md}` | 16px | 300（轻）| 1.5 | 0 | 正文默认字体 — BMW Type Next Latin Light |
| `{typography.body-sm}` | 14px | 300（轻）| 1.5 | 0 | 页脚正文、Cookie 同意弹窗、细小条款 |
| `{typography.caption}` | 12px | 400 | 1.4 | 0.5px | 图片说明、图片版权说明 |
| `{typography.button}` | 14px | 700 | 1.0 | 1.5px | 所有按钮标签 — 大写，字距 |
| `{typography.nav-link}` | 14px | 400 | 1.4 | 0.5px | 顶部导航菜单项 |

### 排版原则
系统始终将粗重标题（700）与极轻正文（300）形成对比——这种差距是编辑风格的标志。字间距非同寻常：按钮标签和分类标签采用 1.5px 字间距，使其看起来“机械感”而非“手打”。显示标题保持 0 字间距——BMW Type 的自然帽高在大尺寸下自然处理间距。

大写显示是 h1/h2 的默认语调——正文和引言段落使用句子式大写，但很少用于标题。全大写处理是品牌语调的信号，而非风格选择。

### 关于字体替代方案
如果无法使用 BMW Type Next Latin，**Inter**（可变字体）700/300 是最接近的开源替代方案。将标题字距调整为 -0.5px，以匹配 BMW Type 在大尺寸下更紧凑的间距。如果希望标题具有略微压缩的视觉效果，可选用 **Saira Condensed**。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（4px）、`xs`（8px）、`sm`（12px）、`md`（16px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `4px` |
| `xs` | `8px` |
| `sm` | `12px` |
| `md` | `16px` |
| `lg` | `24px` |
| `xl` | `40px` |
| `xxl` | `64px` |
| `section` | `96px` |

### 间距系统
- **基线单位：** 4px。
- **组件值：** `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 24px · `{spacing.xl}` 40px · `{spacing.xxl}` 64px · `{spacing.section}` 96px。
- **板块垂直间距：** `{spacing.section}`（96px）位于主要编辑板块之间。
- **首屏图片板块：** `{spacing.xxl}`（64px）为首屏 h1 与副标题配对周围设置的内部垂直间距。
- **卡片内部间距：** 内容卡片和车型卡片为 `{spacing.lg}`（24px）；规格单元表格为 `{spacing.xl}`（40px）。
- **栏间距：** 在 3 列布局中卡片之间为 `{spacing.lg}`（24px）；在页脚列内为 `{spacing.md}`（16px）。

### 网格与容器
- **最大内容宽度：** ~1440px，在营销页面居中显示——比典型 SaaS 页面更宽，为摄影内容留出空间。
- **编辑正文：** 单列 12 网格布局；图片板块全屏溢出（无最大宽度限制）。
- **卡片网格：** 桌面端为 3 列，平板端为 2 列，移动端为 1 列。
- **页脚：** 桌面端为 4 列链接列表，平板端为 2 列，移动端为 1 列。

### 空白空间设计哲学
BMW M 信任摄影来完成视觉表达。摄影周围的空间被克制地处理——车辆填满画面，文案位于其下方或旁边，以紧密对齐的列形式呈现。当出现空白区域（在正文部分之间、CTA 周围时），其始终保持统一 `{spacing.section}` (96px)。系统从不添加氛围背景、渐变或装饰——空白空间始终是纯粹的黑色画布。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 平面 | 无阴影，无边框 | 正文区域、顶部导航、底部栏、照片带 |
| 轻柔的细线 | 1px `{colors.hairline}` 边框 | 区域分隔线、卡片轮廓、表格行 |
| 卡片底面 | `{colors.surface-card}` 背景覆盖画布——无阴影 | 特写照片卡片、杂志卡片、聊天机器人启动器 |
| 摄影纵深 | 全屏摄影，边缘到边缘裁剪 | 首屏视觉带、赛车专题——纵深来自内容本身，而非金属元素 |

系统不使用投影阴影，也不使用分层金属效果。深度完全来源于摄影（主体 + 镜头 + 光线）以及黑色画布与略微抬升的 `{colors.surface-card}` 之间的对比。

### 装饰性深度
- **M Stripe Divider** (`{component.m-stripe-divider}`): 一条 4px 高的水平分隔线，承载 M 三色（`{colors.m-blue-light}` → `{colors.m-blue-dark}` → `{colors.m-red}`）。应用于赛车铬合金、车型细节标题以及品牌标识时刻。这条条纹是系统中唯一的真正“装饰性”元素——使用极为克制，用于标示重要性。
- **碳纤维表面**：技术规格页使用 `{colors.carbon-gray}` (#2b2b2b) 单元格，并叠加细微纹理。这是一种单页处理，而非系统级图案。
- **摄影纵深感**：全幅覆盖的车辆是深度感，摄影中的灯光（赛道灯、日落轮廓光）承担了在 SaaS 系统中通常由阴影实现的层级效果。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（2px）、`sm`（4px）、`md`（6px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `2px` |
| `sm` | `4px` |
| `md` | `6px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 所有按钮、卡片、图片容器、规格单元格、输入框——主导的圆角 |
| `{rounded.xs}` | 2px | 几乎不使用——仅保留用于法律类 CTA |
| `{rounded.sm}` | 4px | 配置器表面上的小切换胶囊按钮 |
| `{rounded.md}` | 6px | 罕见——小型下拉菜单项 |
| `{rounded.full}` | 9999px / 50% | 圆形图标按钮、轮播箭头、聊天机器人启动器 |

圆角层级是“几乎总是 0，有时为圆形”。这一二元圆角决策是品牌语言的刻意选择——锐利的矩形传达工程精度；圆形则代表功能控件。中间状态不存在。

### 摄影几何
首屏摄影以全宽填充，无圆角。网格内的照片卡片保留 `{rounded.none}` 角，边缘到边缘的图片。碳轮细节图和赛车维修区照片采用 16:9 或 21:9 的电影画幅比例。赛车团队网格中的车手肖像使用 4:5 的竖版裁剪，同样保持锐利的边角。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“保存驾驶模式”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.none} · 内边距 16px 32px · 高度 48px` |
| `button-primary-outline` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.none} · 内边距 16px 32px · 高度 48px` |
| `button-on-light` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.none} · 内边距 16px 32px` |
| `button-icon` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 圆角 {rounded.full} · size 48px` |
| `text-link` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.label-uppercase}` |
| `top-nav` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.nav-link} · 高度 64px` |
| `hero-photo-band` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.display-xl} · 内边距 96px` |
| `m-stripe-divider` | `背景色 transparent · 文字色 {colors.on-dark} · 高度 4px` |
| `feature-photo-card` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.title-md} · 圆角 {rounded.none} · 内边距 24px` |
| `model-card` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.title-lg} · 圆角 {rounded.none} · 内边距 24px` |
| `magazine-article-card` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.title-md} · 圆角 {rounded.none} · 内边距 24px` |
| `spec-cell` | `背景色 {colors.surface-soft} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.none} · 内边距 24px` |
| `cookie-consent-card` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.body-sm} · 圆角 {rounded.none} · 内边距 24px` |
| `category-tab` | `背景色 transparent · 文字色 {colors.body} · 排版 {typography.label-uppercase} · 内边距 12px 0` |
| `category-tab-active` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.label-uppercase} · 内边距 12px 0` |
| `text-input` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.none} · 内边距 12px 16px · 高度 48px` |
| `chatbot-launcher` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.title-md} · 圆角 {rounded.none} · 内边距 24px` |
| `cta-band-photo` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.display-md} · 内边距 80px` |
| `motorsport-photo-card` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.title-md} · 圆角 {rounded.none}` |
| `carousel-arrow` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 圆角 {rounded.full} · size 48px` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-sm} · 内边距 64px` |

### 顶部导航

**`top-nav`** — 黑色导航栏固定在每页顶部。高度为 64px，背景色为 `{colors.canvas}`。左侧显示 BMW M 标志（M 三色 + BMW 轮廓 + “M” 文字标志），主横向菜单（车型、主题、杂志、配置器、快车道），右侧区域包含语言选择器、搜索图标、账户图标。菜单项以 `{typography.nav-link}` 字重呈现，标签采用句子大小写。

### 按钮

**`button-primary`** — 首页主视觉的标志性主操作按钮。背景 `{colors.canvas}`（或在摄影图层上透明），文字 `{colors.on-dark}`（白色），1px 白色边框轮廓，圆角 `{rounded.none}`（0px），内边距 16px × 32px，高度 48px。字体 `{typography.button}` — 大写 14px / 700 / 1.5px 字距。矩形轮廓与大写字距标签是品牌按钮。

**`button-primary-outline`** — 形状与主按钮相同，但背景透明，仅白色边框轮廓。用于摄影图层上，避免实心按钮与图像冲突。

**`button-on-light`** — 用于罕见的浅色背景场景（配置器、账户弹窗）。背景 `{colors.canvas}`，文字 `{colors.on-dark}` — 黑色按钮，白色文字，与深色画布默认状态相反。

**`button-icon`** — 圆形图标按钮（轮播控制、分享、收藏）。48 × 48px，背景 `{colors.surface-card}`，居中白色图标，圆角 `{rounded.full}`。系统中唯一的非矩形按钮形状。

**`carousel-arrow`** — 特定 48 × 48 圆形箭头，用于照片轮播。形状与 `{component.button-icon}` 相同，带有箭头图标。

**`text-link`** — 行内大写字距链接（“查看所有型号”、“阅读更多”）。`{typography.label-uppercase}`，深色背景上白色文字，无下划线。箭头 → 图标通常出现在大多数链接标签旁边。

### 卡片与容器

**`hero-photo-band`** — 全宽黑色条带，以充满画面的汽车摄影填充大部分帧区域。h1 使用 `{typography.display-xl}`（80px / 700），左对齐置于照片上方，常配有下方的小副标题，使用 `{typography.body-md}`。垂直内边距 `{spacing.xxl}`（64px）。无卡片边框——照片本身就是条带。

**`feature-photo-card`** — 用于 3 列网格中的“更多来自 BMW M 杂志”及类似编辑类板块。背景 `{colors.surface-card}`，圆角 `{rounded.none}`，内部内边距 `{spacing.lg}`（24px）。卡片上半部分为 16:9 的照片（在卡片内全铺满）；照片下方为一个 `{typography.label-uppercase}` 颜色的分类标签，一个 `{typography.title-lg}` 标题，以及一段简短的正文描述。

**`model-card`** — 用于“更多新款 M 车型”3 列网格中的变体。背景 `{colors.canvas}`（无卡片底色——仅黑色背景上的照片），圆角 `{rounded.none}`。顶部：16:10 的主视觉照片。下方：车型名称使用 `{typography.display-md}`（40px / 700），简短规格行使用 `{typography.body-sm}`，一个 `{component.text-link}`（“探索此车型”）。

**`magazine-article-card`** — 一种更侧重文本的卡片变体，用于杂志概览页。背景 `{colors.canvas}`，带有细线边框，圆角 `{rounded.none}`。顶部带有小缩略图，一个 `{typography.label-uppercase}` 颜色的分类标签，标题使用 `{typography.title-lg}`，以及一段正文摘要。

**`spec-cell`** — 用于车型详情页的技术规格单元（发动机参数、重量、最高速度、0-100 时间）。背景 `{colors.surface-soft}`（#0d0d0d），圆角 `{rounded.none}`，内边距 `{spacing.lg}`（24px）。每个单元顶部显示一个 `{typography.display-sm}`（32px / 700）的数值，下方显示一个 `{typography.label-uppercase}` 的标签。

**`motorsport-photo-card`** — 用于赛车团队/赛车运动板块的全屏照片卡片。无卡片底色——仅是全屏照片，左下角有一小段白色文字叠加说明。摄影本身即为品牌表达。

**`chatbot-launcher`** — 首页右侧的卡片式入口（“BMW M CHATBOT”）。背景 `{colors.surface-card}`，圆角 `{rounded.none}`，内边距 `{spacing.lg}`（24px）。包含一个 h3 标题、一段简短提示，以及一个 `{component.button-primary}` 用于启动。

**`category-tab`** + **`category-tab-active`** — 用于杂志和专题页面的分类选择标签（例如：“ALL · MAGAZINE · MODELS · LIFESTYLE · MOTORSPORT”）。标签以纯文本形式呈现，字体为 `{typography.label-uppercase}`。激活状态将文字颜色从 `{colors.body}` 更改为 `{colors.on-dark}`，并在标签下方添加一条 2px 的白色下划线。无背景填充，无圆角。

### 输入与表单

**`text-input`** — 深色背景上的标准文本输入框。背景 `{colors.surface-card}`，文字 `{colors.on-dark}`，字体 `{typography.body-md}`，圆角 `{rounded.none}`（0px），内边距 12px × 16px，高度 48px。1px 线条边框。聚焦状态将边框加粗为白色。

**`cookie-consent-card`** — 首页右侧显示的 Cookie 提示卡片。背景 `{colors.canvas}`，带有 1px 线条边框，圆角 `{rounded.none}`，内边距 `{spacing.lg}`（24px）。正文文字使用 `{typography.body-sm}`（14px / 300）—— 法律文本也采用轻量字重。底部堆叠两个按钮：主按钮为轮廓边框 + 文本链接。

### 标志性组件

**`m-stripe-divider`** — 水平条带 4px，承载 M 三色标志（`{colors.m-blue-light}` → `{colors.m-blue-dark}` → `{colors.m-red}`）。用于运动赛车铬色背景中品牌标识部分之间的分隔线，以及分类标签悬停状态的指示。系统中最具辨识度的非文字元素。

**`cta-band-photo`** — 页脚上方的“驾驶 M”主行动带，包含全屏汽车在赛道上转弯的摄影画面，中央标题使用 `{typography.display-md}`，下方配以 `{component.button-primary-outline}`。垂直内边距 80px。该主行动按钮通过全屏摄影画面继承页面整体的视觉重心，而非使用铬色设计。

### 页脚

**`footer`** — 黑色页脚，贯穿所有页面。背景 `{colors.canvas}`，文字 `{colors.body}`。桌面端采用 4 列链接列表，涵盖 BMW M 车型 / BMW M 生活方式 / 车主 / 公司。垂直内边距 64px。底部行显示 BMW 公司免责声明（`{typography.caption}`）及语言选择器。页脚永不反转——即使正文可能过渡，页脚始终为黑色。

## 设计建议与禁忌

> **中文导读**　应用到赛事专题时，保持“黑底三色赛道海报”的视觉层次。用于财务报表前，先复核信息密度与主操作的可见性。

### 做
- 每页以全屏汽车摄影作为锚点。车辆是品牌的核心；铬色元素退居次要。
- 使用大写显示标题（`{typography.display-xl}` 或 `{typography.display-lg}`）。句式大小写显示会显得非品牌风格。
- 重字显示（700）搭配轻体正文（300）。字重对比是编辑风格的标志。
- 仅在品牌身份关键节点使用 M 三色条——如品牌标志点缀、赛车铬色元素、车型铭牌。不得用于按钮填充或界面背景。
- 默认使用 `{rounded.none}`（0px）。仅将 `{rounded.full}` 用于圆形图标按钮。
- 所有大写标签的字距设置为 1.5px。"机加工"质感不可更改。
- 在主要编辑区块之间使用 `{spacing.section}`（96px）作为分隔，形成网格对齐的垂直节奏。

### 不做
- 不得引入超出 M 三色（`{colors.m-blue-light}` / `{colors.m-blue-dark}` / `{colors.m-red}`）和传承色 `{colors.bmw-blue}` 的品牌色。
- 正文不要加粗。正文保持 300（常规）字重——提升到 400 或 500 会让人感觉像营销过度，而非欧洲工程风格。
- 不要使用圆角按钮。矩形轮廓才是品牌本色。圆角会显得像消费科技，而非赛车运动。
- 不要在首屏文字后添加渐变背景。首屏本身就是摄影——页面底色保持纯黑，照片提供深度感。
- 不要在两个连续的区块中使用相同的底色模式。节奏是：照片区块 → 规格表 → 照片区块 → 杂志网格 → 照片区块。连续两个纯文字区块会显得像企业官网。
- 不要用 M 条纹作为按钮填充。条纹是分隔线/强调元素，绝不能作为操作表面。
- 不要在按钮标签中加粗 1.5px 字重的全大写字距——正是字距让按钮看起来“机械感”十足。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 768px | 采用汉堡菜单；首屏 h1 字体缩放 80→48px；演示网格 1 列及以上；照片卡片全宽堆叠；页脚 4 列 → 1 列 |
| 平板 | 768–1024px | 顶部导航保持横向但更紧凑；2 列及以上卡片网格；规格表 2 列及以上 |
| 台式机 | 1024–1440px | 全屏顶部导航；3 列及以上卡片网格；规格表 4 列及以上 |
| 宽屏 | > 1440px | 与桌面端相同，但留有更多空间；最大内容 1440px |

### 触摸目标
- `{component.button-primary}` 在 48 × 48px 最小尺寸下渲染 — 满足 WCAG AAA 标准。
- `{component.button-icon}` 和 `{component.carousel-arrow}` 恰好为 48 × 48 — 明显高于 44 × 44 的最小要求。
- `{component.text-input}` 的高度为 48px。
- 分类标签以纯文本标签形式呈现，垂直内边距为 12px；有效点击区域满足 44px，并包含周围间距。

### 压缩策略
- 顶部导航在 < 768px 时折叠为汉堡菜单；菜单以全屏黑色覆盖层形式展开，并在顶部显示 M 三色条纹。
- 摄影内容在所有断点处保持全屏显示 — 从未收缩至带边距的容器。
- 卡片网格减少列数，而非缩小卡片尺寸；摄影内容保持其原始宽高比。
- 规格表格从 4-up 缩减至 2-up 再至 1-up；规格值始终为 `{typography.display-sm}`，与列数无关。
- M 条纹分隔线在所有断点处高度保持为 4px。

### 图片行为
- 首屏摄影内容响应式裁剪 — 桌面端为更宽裁剪，移动端为竖向裁剪。
- 生活方式与赛车摄影内容保持原始宽高比；系统从未进行黑边或边框填充。
- M 字标 + 三色标志随视口宽度按比例缩放。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。参考其 YAML 键名（`{component.hero-photo-band}`, `{component.spec-cell}`）。
2. 新组件默认为 `{rounded.none}`（0px）。仅在是圆形图标按钮时使用 `{rounded.full}`。
3. 变体（`-active`, `-disabled`）作为独立条目存在于 `components:` 中。
4. 统一使用 `{token.refs}`，不直接写入十六进制色值。
5. 从不记录悬停状态。仅记录默认状态和激活/按下状态。
6. 标题显示保持全大写 700；正文保持句子式大小写 300。永远不要降低对比度。
7. M 三色仅用于品牌标识 —— 从不将其扩展至系统令牌用于“主要操作”。
8. 对强调存疑时：优先增大图片尺寸，而非增大文字尺寸。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- dembrandt 频率分析器捕获了白色文本（计数 955）为最高频令牌。黑色画布来自截图推断 —— dembrandt 的背景采样未将其列为顶级配色，但页面明确为黑底白字。
- BMW 品牌官方指南中明确记录了 M 三色条的精确位置；截图中条纹仅作为小元素呈现，但在该分辨率下像素采样无法可靠地区分 #0066b1 与 #1c69d4。基于 BMW Design Works 发布的品牌规范，将文档记录的条纹位置视为标准。
- BMW Type Next Latin 字重轴在轻量级（300）和常规（700）之外的值未被记录——仅包含截图中观察到的静态字重。
- 动画与过渡时长（照片轮播过渡、悬停揭示效果、配置器交互）不在本范围之内。
- 除 `{component.text-input}` 默认状态外的表单验证状态未被提取——错误/成功输入变体需通过配置器或下单流程才能确认。
- 配置器界面（包含车身配置页面中的颜色/轮毂/内饰选择器）未包含在分析的 URL 集中；其色样网格、对比面板以及价格摘要卡片在此未被记录。
- Cookie 同意弹窗在截图中遮挡了首页 hero 区域的一部分；次要 hero 设计（不同车型在 hero 区轮流展示）可能包含未被捕捉到的变体。

## 设计词元原值

```yaml
---
version: alpha
name: BMW-M-design-analysis
description: A motorsport-engineering interface anchored on a near-black canvas with white BMW Type Next Latin display headlines in confident UPPERCASE. The brand carries no decorative voltage — its energy comes from full-bleed automotive photography (cars on tracks, driver-cockpit shots, carbon-fiber detail) and the iconic M tricolor stripe (light blue → dark blue → red) used sparingly as a brand signature on logos, dividers, and motorsport chrome. Type stays light to medium weight to feel European-engineered, never American-bombastic.

colors:
  primary: "#ffffff"
  ink: "#ffffff"
  body: "#bbbbbb"
  body-strong: "#e6e6e6"
  muted: "#7e7e7e"
  hairline: "#3c3c3c"
  hairline-strong: "#262626"
  canvas: "#000000"
  surface-card: "#1a1a1a"
  surface-elevated: "#262626"
  surface-soft: "#0d0d0d"
  on-primary: "#000000"
  on-dark: "#ffffff"
  m-blue-light: "#0066b1"
  m-blue-dark: "#1c69d4"
  m-red: "#e22718"
  bmw-blue: "#1c69d4"
  electric-blue: "#0653b6"
  carbon-gray: "#2b2b2b"
  warning: "#f4b400"
  success: "#0fa336"

typography:
  display-xl:
    fontFamily: "BMWTypeNextLatin, sans-serif"
    fontSize: 80px
    fontWeight: 700
    lineHeight: 1
    letterSpacing: 0
  display-lg:
    fontFamily: "BMWTypeNextLatin, sans-serif"
    fontSize: 56px
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: 0
  display-md:
    fontFamily: "BMWTypeNextLatin, sans-serif"
    fontSize: 40px
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: 0
  display-sm:
    fontFamily: "BMWTypeNextLatin, sans-serif"
    fontSize: 32px
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: 0
  title-lg:
    fontFamily: "BMWTypeNextLatin, sans-serif"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: 0
  title-md:
    fontFamily: "BMWTypeNextLatin, sans-serif"
    fontSize: 20px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  title-sm:
    fontFamily: "BMWTypeNextLatin, sans-serif"
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  label-uppercase:
    fontFamily: "BMWTypeNextLatin, sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: 1.5px
  body-md:
    fontFamily: "BMWTypeNextLatin Light, BMWTypeNextLatin, sans-serif"
    fontSize: 16px
    fontWeight: 300
    lineHeight: 1.5
    letterSpacing: 0
  body-sm:
    fontFamily: "BMWTypeNextLatin Light, sans-serif"
    fontSize: 14px
    fontWeight: 300
    lineHeight: 1.5
    letterSpacing: 0
  caption:
    fontFamily: "BMWTypeNextLatin, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0.5px
  button:
    fontFamily: "BMWTypeNextLatin, sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1
    letterSpacing: 1.5px
  nav-link:
    fontFamily: "BMWTypeNextLatin, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0.5px

rounded:
  none: 0px
  xs: 2px
  sm: 4px
  md: 6px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 40px
  xxl: 64px
  section: 96px

components:
  button-primary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 16px 32px
    height: 48px
  button-primary-outline:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 16px 32px
    height: 48px
  button-on-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 16px 32px
  button-icon:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.full}"
    size: 48px
  text-link:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.label-uppercase}"
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.nav-link}"
    height: 64px
  hero-photo-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-xl}"
    padding: 96px
  m-stripe-divider:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    height: 4px
  feature-photo-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-md}"
    rounded: "{rounded.none}"
    padding: 24px
  model-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-lg}"
    rounded: "{rounded.none}"
    padding: 24px
  magazine-article-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-md}"
    rounded: "{rounded.none}"
    padding: 24px
  spec-cell:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"
    padding: 24px
  cookie-consent-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"
    padding: 24px
  category-tab:
    backgroundColor: transparent
    textColor: "{colors.body}"
    typography: "{typography.label-uppercase}"
    padding: 12px 0
  category-tab-active:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.label-uppercase}"
    padding: 12px 0
  text-input:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"
    padding: 12px 16px
    height: 48px
  chatbot-launcher:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-md}"
    rounded: "{rounded.none}"
    padding: 24px
  cta-band-photo:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-md}"
    padding: 80px
  motorsport-photo-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-md}"
    rounded: "{rounded.none}"
  carousel-arrow:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.full}"
    size: 48px
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
    padding: 64px
---
```
