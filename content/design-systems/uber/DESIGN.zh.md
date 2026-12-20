# Uber · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　黑白出行界面优先展示路线与费用。实景图和简洁的上车点输入区分栏排列。

Uber 是一个集出行与配送于一体的超级应用——涵盖出行、餐饮、货运，覆盖整个城市物流层——品牌官网界面通过克制展现规模：无第三种颜色，无强调色系，无与主标题对抗的插画。页面在结构上是一场黑白二重奏，黑色 `{colors.primary}` 是转化锚点（每一个 CTA 胶囊按钮、每一个导航登录按钮、页脚填充）；`{colors.canvas}` 白色承载其余所有内容。唯一持续存在的装饰是正文中的编辑插画 4:3 —— 司机、乘客、停车场、高速公路上的车辆——这些插画为营销内容提供支撑，却未将强调色渗入系统。

字体是第二重要的表达。每页使用两种定制字体：`UberMove` 字重 700 用于标题（32 – 52 px 显示尺寸，行高紧凑 1.22 – 1.25，永不字距拉伸）；`UberMoveText` 字重 400 / 500 用于正文、按钮和链接。这种搭配呈现出工程级的严谨——无斜体，无装饰性字重，无字距修饰。标题采用句子大小写；仅在作为栏目标题时使用全大写（“为何成为”）；按钮采用句子大小写。

单一形状签名是胶囊形。每一个交互元素的圆角均为 `{rounded.pill}` 999 px —— 主操作按钮、次级操作按钮、浅灰色胶囊形、白色浮空胶囊形、分类标签、应用下载徽章。卡片与界面底色的圆角为 `{rounded.xl}` 16 px；较大尺寸的“去获取 2026”年度展示卡片采用相同的 16 px 圆角，仅在尺寸上有所调整。首屏请求骑行表单中的标签切换按钮使用非标准的 `{rounded.pill-tab}` 36 px 圆角——近乎胶囊形，刻意比标准的 999 px 胶囊形更紧凑。

**关键特性：**
- 一个双色CTA层级：黑色 `{colors.primary}` 胶囊形用于主要转化目标；白色 `{colors.canvas}` 胶囊形（有时带有轻微阴影）用于次级目标；浅灰色 `{colors.canvas-soft}` 胶囊形用于三级或标签变体。
- 胶囊形是唯一的签名形状——除标签切换按钮（`{rounded.pill-tab}` 36 px）和较大产品卡片（`{rounded.xl}` 16 px）外，所有交互元素的圆角均为 `{rounded.pill}` 999 px。
- 每个标题均采用句子大小写，字体为 `{typography.display-xl}` / `{typography.display-xxl}` 字重 700；不使用全大写显示。
- 仅限于编辑部制作的 4:3 风格的骑行者/司机/车辆插画，构成唯一的装饰系统；不使用渐变、不使用氛围背景、不使用非卡片层级提示的阴影。
- 一种标志性交替条带节奏：白色功能卡片 → 黑色促销卡片（白色文字和白色 CTA）→ 白色功能卡片 → 黑色页脚。黑色条带并非仅用于首屏；它们也会出现在页面中部作为促销提示。
- 首屏上一个标志性叫车请求表单卡片：出发点标记输入 + 目的地输入 + 日期/时间标签 + 黑色“查看价格”胶囊按钮，全部堆叠在一个 `{rounded.xl}` 阴影卡片内。

## 配色

> **中文导读**　先看主色 `#000000`，再对照以下色值在背景、文字和操作中的分工。`primary`（#000000）、`on-primary`（#ffffff）、`ink`（#000000）、`body`（#5e5e5e）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#000000` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `ink` | `#000000` | `文字与图形` |
| `body` | `#5e5e5e` | `正文` |
| `mute` | `#afafaf` | `专用色，参照下文` |
| `hairline-mid` | `#4b4b4b` | `细边线` |
| `canvas` | `#ffffff` | `画布` |
| `canvas-soft` | `#efefef` | `画布` |
| `canvas-softer` | `#f3f3f3` | `画布` |
| `surface-pressed` | `#e2e2e2` | `界面表面` |
| `link` | `#0000ee` | `链接` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `black-elevated` | `#282828` | `专用色，参照下文` |

### 品牌与强调色
- **深黑** (`{colors.primary}` — `#000000`)：品牌的唯一转化色。所有主操作按钮胶囊、页脚填充、每个深色促销条带、每个导航登录按钮均使用此色。系统中无次级强调色。
- **表面按下态** (`{colors.surface-pressed}` — `#e2e2e2`)：白色胶囊按钮的按下状态填充——一种柔和的灰色，仅用于激活或按下状态。
- **黑色抬升态** (`{colors.black-elevated}` — `#282828`)：用于悬停时的近黑色，应用于半透明白色标签切换胶囊按钮。因其在品牌控件中反复出现，被列为系统色。

### 界面底色
- **画布** (`{colors.canvas}` — `#ffffff`)：页面的默认背景色。
- **画布柔和** (`{colors.canvas-soft}` — `#efefef`)：类别标签的柔和灰色填充、叫车请求卡片内的表单输入行以及细微胶囊按钮的填充。
- **Canvas Softer** (`{colors.canvas-softer}` — `#f3f3f3`): 一种稍浅的灰色，用于白色背景上的嵌套输入框填充。

### 文字
- **墨色** (`{colors.ink}` — `#000000`): 所有标题和正文段落出现在浅色背景上。
- **Body** (`{colors.body}` — `#5e5e5e`): 次级文本——标题说明、副标题、辅助内容。
- **Hairline Mid** (`{colors.hairline-mid}` — `#4b4b4b`): 一种中灰色，用于页脚列内和面包屑式导航中的弱化链接文本。
- **Mute** (`{colors.mute}` — `#afafaf`): 最浅的文本角色——占位文本、细小印刷、低优先级元数据。
- **On Dark** (`{colors.on-dark}` — `#ffffff`): 所有在 `{colors.ink}` 背景上的文本（页脚、深色促销区块）。

### 语义色
品牌在其公开营销界面中未单独维护错误/成功/警告色系。验证提示来自主色黑色或品牌编辑插图。`#0000ee` 链接颜色是系统中唯一的彩色，即浏览器默认的链接蓝色，出现在法律条款或页脚文本中的正文内链。

## 字体排版

> **中文导读**　标题样张使用 `UberMove, UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif`，字号 `52px`，字重 `700`，行高 `64px`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xxl` | `UberMove, UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif` | `52px` | `700` | `64px` | `未指定` |
| `display-xl` | `UberMove, UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif` | `36px` | `700` | `44px` | `未指定` |
| `display-lg` | `UberMove, UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif` | `32px` | `700` | `40px` | `未指定` |
| `display-md` | `UberMove, UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif` | `24px` | `700` | `32px` | `未指定` |
| `display-sm` | `UberMove, UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif` | `20px` | `700` | `28px` | `未指定` |
| `body-lg` | `UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif` | `18px` | `500` | `24px` | `未指定` |
| `body-md` | `UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif` | `16px` | `400` | `24px` | `未指定` |
| `body-md-strong` | `UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif` | `16px` | `500` | `20px` | `未指定` |
| `body-sm` | `UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif` | `14px` | `400` | `20px` | `未指定` |
| `body-sm-strong` | `UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif` | `14px` | `500` | `16px` | `未指定` |
| `caption` | `UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif` | `12px` | `400` | `20px` | `未指定` |
| `button-large` | `UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif` | `18px` | `500` | `24px` | `未指定` |
| `button-md` | `UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif` | `16px` | `500` | `20px` | `未指定` |

### 字体族
系统采用两种定制字体：

1. **一种定制的几何无衬线显示字体**（提取为 `UberMove`），用于所有标题。仅支持 700 字重；无斜体；无字距变化。尺寸范围从 `display-sm` 20 px 到 `display-xxl` 52 px（首屏主视觉）。在显示尺寸下行高收紧至 1.22 – 1.25，以实现页面整体沉浸感。
2. **一款定制的无衬线字体**（提取为 `UberMoveText`）用于正文、按钮、链接和小标题。字重 400 和 500 为工作配对。应用于 12 – 18 px；ride-request 表单标签最大为 24 px。字距始终中性。

两个字体系列共享家族基因，但角色永不重叠——显示字体从不承载正文段落；文本字体从不承载首屏主视觉标题。

### 层级

| 字符 | 尺寸 | 字重 | 行高 | 用途 |
|---|---|---|---|---|
| `{typography.display-xxl}` | 52px | 700 | 64px | 首屏主视觉标题（“Uber 去任何地方”，“想何时出发就出发”）。 |
| `{typography.display-xl}` | 36px | 700 | 44px | 页面区域标题（“提前规划”，“安全，更简单”）。 |
| `{typography.display-lg}` | 32px | 700 | 40px | 促销卡片标题。 |
| `{typography.display-md}` | 24px | 700 | 32px | 卡片标题、带插图的促销标题。 |
| `{typography.display-sm}` | 20px | 700 | 28px | 子卡片标题。 |
| `{typography.body-lg}` | 18px | 500 | 24px | 引导段落和较大正文。 |
| `{typography.body-md}` | 16px | 400 | 24px | 默认段落正文。 |
| `{typography.body-md-strong}` | 16px | 500 | 20px | 加粗的行内正文和大多数按钮标签。 |
| `{typography.body-sm}` | 14px | 400 | 20px | 图注、次要元数据。 |
| `{typography.body-sm-strong}` | 14px | 500 | 16px | 加粗图注/标签芯片。 |
| `{typography.caption}` | 12px | 400 | 20px | 细则说明、页脚次要行。 |
| `{typography.button-large}` | 18px | 500 | 24px |  ride请求表单内使用大圆角按钮。|
| `{typography.button-md}` | 16px | 500 | 20px |  默认按钮标签。|

### 排版原则
- **句子大小写是语气。** 不使用全大写标题。眉部标签（"WHY BECOME"）是唯一例外。
- **字重 700 用于标题；字重 500 用于按钮和强调。** 不要将按钮标签提升到 700。
- **不使用字距装饰。** 字体显示面永远不进行正负字距调整。
- **两种字体，两种角色。** UberMove 用于显示；UberMoveText 用于其他所有场景。永远不要混用。

### 关于字体替代方案
两种字体均为专有字体。开源替代方案：
- **无衬线字体** — *Inter* 字重 700，启用 `font-feature-settings: "ss01"` 后效果最接近。*Geist* 字重 700 是第二佳选择。
- **无衬线字体** — *Inter* 字重 400 / 500 与几何宽度和 x 高度相匹配。如果品牌希望有更柔和的风格，可选用 *Plus Jakarta Sans*。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（4px）、`xs`（6px）、`sm`（8px）、`md`（12px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `4px` |
| `xs` | `6px` |
| `sm` | `8px` |
| `md` | `12px` |
| `lg` | `16px` |
| `xl` | `20px` |
| `2xl` | `24px` |
| `3xl` | `32px` |

### 间距系统
- **基础单位**：4 px。大多数捕获的数值都是 4 的倍数，其中少数存在 6-px 的子倍数（10、14），位于按钮内边距中。
- **令牌值**：`{spacing.xxs}` 4 px · `{spacing.xs}` 6 px · `{spacing.sm}` 8 px · `{spacing.md}` 12 px · `{spacing.lg}` 16 px · `{spacing.xl}` 20 px · `{spacing.2xl}` 24 px · `{spacing.3xl}` 32 px。
- **首屏间距**：营销区块在页面紧凑时顶部/底部为 `{spacing.3xl}` 32 px，首屏区块为 `{spacing.3xl} {spacing.3xl}`；促销卡片内嵌为 `{spacing.2xl}` 24 px。
- **卡片内部间距**：内容卡片为 `{spacing.2xl}` 24 px；请求乘车表单使用 `{spacing.lg}` 16 px 以保持表单紧凑。
- **行内间距**：按钮行、分类标签行、应用商店胶囊行在兄弟元素间使用 `{spacing.md}` 12 px。

### 网格与容器
- **最大宽度**：约 1200 px 容器；在桌面端水平间距为 `{spacing.3xl}` 32 px，移动端为 `{spacing.lg}` 16 px，居中对齐。
- **列模式**：
  - 推广卡片：桌面端 2 列，图左文右，逐行交替方向。移动端 1 列。
  - 分类标签：水平弹性布局，允许换行。
  - 常见问题：单列铺满可用宽度。
  - 应用下载胶囊按钮：桌面端 2 列（乘客端和司机端），移动端 1 列。

### 空白空间设计哲学
卡片之间的间距保持节奏感 —— 两个堆叠的促销卡片之间大约为一个完整的 `{spacing.3xl}` 32 px 间距；卡片内部的标题/段落/主操作按钮堆叠紧凑（兄弟元素间距为 `{spacing.sm}` 8 px）。黑色促销区块和底部区域无内部细线 —— 内容采用平实底色，文字为白色。

### 响应式策略

#### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 600px | 导航折叠为汉堡菜单；促销卡片堆叠；请求乘车表单变为全宽。|
| 大移动设备 | 600–767px | 与移动端相同；芯片行支持横向滚动。|
| 平板 | 768–1119px | 在较宽的上部区域显示 2 列促销网格；导航在 ≥ 1120 px 时保持横向。|
| 台式机 | 1120–1135px | 完整导航行可见；促销卡片以 2 列显示。|
| 大台式机 | ≥ 1136px | 容器高度限制在约 1200 px；条带保持边缘对齐，内容居中。|

#### 触摸目标
胶囊形 `button-primary` 高约 ~44 px（10 px 垂直内边距 + 24 px 标签行高）；较大尺寸的 `button-large-rounded` 高约 ~56 px。两者在所有断点均满足 WCAG AAA 标准。分类标签在触控视口下通过额外内边距扩展至 ≥ 44 px 高。

#### 压缩策略
- **导航栏**：在桌面端显示完整的链接行，同时包含“帮助”/“登录”/“注册”胶囊按钮。在移动端折叠为 logo 和汉堡菜单；菜单以全屏覆盖形式弹出，链接列表与桌面端一致堆叠显示。
- **叫车请求表单卡片**：在桌面端，表单嵌入一个最大 490 px 的 `{rounded.xl}` 卡片中，并带有阴影。在移动端，采用全宽布局，实现边到边显示。
- **促销卡片**：在桌面端，图片在左 + 内容在右（或交替布局）。在移动端，图片始终位于内容上方。
- **年度展示卡片**：从 2:3 的桌面框架缩放至 4:3 的移动端框架；日期文本按比例缩放。

#### 图片行为
- **专题插画**：4:3 或 16:9 的硬边矩形；绝不裁剪为圆形，绝不倾斜。保持长宽比。
- **摄影**：相同——正方形或横版；置于 `{rounded.xl}` 卡片的金属边框内。
- **请求乘车流程中的地图**：完全填充于卡片内；圆角跟随父级卡片的圆角。
- **Logo栏**：SVG矢量图，单色，高度一致。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 等级 0 — 平面 | 无阴影，无边框。 | 默认——大多数卡片和界面底色依靠画布边缘的对比度。 |
| 等级 1 — 轻微下压 | `rgba(0, 0, 0, 0.12) 0px 4px 16px 0px` | 在浅色带上的促销卡片周围呈现卡片抬升效果。 |
| 等级 2 — 卡片下压 | `rgba(0, 0, 0, 0.16) 0px 4px 16px 0px` | 在首屏中出现的请求乘车表单卡片；内容较大的卡片内嵌表单。 |
| 等级 3 — 胶囊浮起 | `rgba(0, 0, 0, 0.16) 0px 2px 8px 0px` | 浮动的白色胶囊按钮（位于首屏摄影上方的按钮）。 |

### 装饰性深度
- **黑色带作为极性反转的深度提示**：品牌使用纯黑色 `{colors.primary}` 的中页带状区域打破白色对白色节奏。极性转换即为深度提示。
- **图文插画作为卡片内的深度表现**：每个推广卡片都包含一张位于左侧或右侧的 4:3 插画。插画的视觉重量是卡片层级感知的一部分。
- **胶囊形按钮的微深度设计**：在不同按钮高度上应用 `{rounded.pill}` 999 px 的描边，形成嵌套的胶囊形按钮堆叠，构成视觉层级。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`md`（8px）、`lg`（12px）、`xl`（16px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `md` | `8px` |
| `lg` | `12px` |
| `xl` | `16px` |
| `pill` | `999px` |
| `pill-tab` | `36px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 全屏首屏区域、底部栏填充、原始图片边缘。 |
| `{rounded.md}` | 8px | 位于请求出行卡片内的表单输入字段。 |
| `{rounded.lg}` | 12px | 较小的次要卡片边框。 |
| `{rounded.xl}` | 16px | 标准卡片圆角 —— 推广卡片、内容卡片、请求出行表单卡片、年度展示卡片、大圆角按钮。 |
| `{rounded.pill}` | 999px | 品牌标志性交互形状 —— 每个胶囊按钮、分类标签、应用下载胶囊按钮、图标按钮。 |
| `{rounded.pill-tab}` | 36px | 首屏区域中半透明白色标签切换胶囊（Ride / Drive）。 |
| `{rounded.full}` | 9999px | 圆形图标容器与 `{rounded.pill}` 相同的视觉效果。 |

### 摄影几何
- **图文插画**：推广卡片内使用 4:3 横向插画；全宽展示框架使用 16:9。
- **司机/乘客头像**：使用 4:5 头像裁剪；由 `{rounded.xl}` 16 px 的卡片边框环绕。
- **年度展示图**: 2:3 普通 portrait 在桌面端，缩放至 4:3 在移动端。图片填满卡片；标题叠加在底部。
- **Logo栏**: 单色 SVG 向量，高度保持一致约 ~24 px。
- **头像**（当使用时）: 正方形或 `{rounded.full}` 圆形，绝不使用 `{rounded.lg}` 圆角方形。

## 组件与状态

> **中文导读**　以 `nav-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“选择路线与车型”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `nav-bar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md-strong} · 内边距 {spacing.lg} {spacing.3xl}` |
| `nav-link` | `文字色 {colors.ink} · 排版 {typography.body-md-strong}` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.pill} · 内边距 {spacing.md} {spacing.md}` |
| `button-secondary` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.pill} · 内边距 {spacing.md} {spacing.md}` |
| `button-subtle` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.pill} · 内边距 {spacing.md} {spacing.lg}` |
| `button-floating` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.pill} · 内边距 {spacing.md}` |
| `button-large-rounded` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-large} · 圆角 {rounded.xl} · 内边距 {spacing.lg} {spacing.xl}` |
| `button-tab-translucent` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md-strong} · 圆角 {rounded.pill-tab}` |
| `text-input` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.none} · 内边距 {spacing.lg}` |
| `text-input-on-soft` | `背景色 {colors.canvas-softer} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.none} · 内边距 {spacing.lg}` |
| `card-content` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 {spacing.2xl}` |
| `card-elevated` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 {spacing.2xl}` |
| `card-soft-tinted` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 {spacing.2xl}` |
| `promo-card-illustrated` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-md} · 圆角 {rounded.xl} · 内边距 {spacing.2xl}` |
| `promo-card-on-dark` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 排版 {typography.display-md} · 圆角 {rounded.xl} · 内边距 {spacing.2xl}` |
| `request-form-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 {spacing.lg}` |
| `request-form-input-row` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.none} · 内边距 {spacing.lg}` |
| `category-button` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.body-sm-strong} · 圆角 {rounded.pill} · 内边距 {spacing.sm} {spacing.lg}` |
| `faq-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md-strong} · 内边距 {spacing.lg} 0` |
| `app-download-pill` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 排版 {typography.body-md-strong} · 圆角 {rounded.pill} · 内边距 {spacing.md} {spacing.xl}` |
| `hero-band-light` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-xxl} · 内边距 {spacing.3xl} {spacing.3xl}` |
| `hero-band-dark` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 排版 {typography.display-xxl} · 内边距 {spacing.3xl} {spacing.3xl}` |
| `showcase-image-card` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 排版 {typography.display-xxl} · 圆角 {rounded.xl} · 内边距 {spacing.3xl}` |
| `link-blue` | `文字色 {colors.link} · 排版 {typography.body-md}` |
| `link-on-dark` | `文字色 {colors.on-dark} · 排版 {typography.body-md}` |
| `link-mute` | `文字色 {colors.hairline-mid} · 排版 {typography.body-md}` |
| `link-mute-soft` | `文字色 {colors.mute} · 排版 {typography.body-md}` |
| `icon-button-circular` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 圆角 {rounded.full}` |
| `footer` | `背景色 {colors.primary} · 文字色 {colors.on-dark} · 排版 {typography.body-sm} · 内边距 {spacing.3xl} {spacing.3xl}` |
| `ex-pricing-tier` | `description Default tier card. Mirrors card-content chrome with canvas-soft surface and a faint border. · 背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 边框色 {colors.surface-pressed} · 圆角 {rounded.xl} · 内边距 {spacing.2xl}` |
| `ex-pricing-tier-featured` | `description Featured tier — polarity-flipped to ink with white text. · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.xl} · 内边距 {spacing.2xl}` |
| `ex-product-selector` | `description Plan picker — re-purposed for the brand's Ride / Eats / Reserve tier picker. Uses category-button pills inside the frame. · 背景色 {colors.canvas-soft} · 圆角 {rounded.none} · 内边距 {spacing.2xl}` |
| `ex-cart-drawer` | `description Subscription summary — line items per add-on (NOT a literal e-commerce cart). · 背景色 {colors.canvas} · 圆角 {rounded.xl} · 内边距 {spacing.2xl} · item-divider {colors.surface-pressed}` |
| `ex-app-shell-row` | `description Sidebar nav row. Active state uses brand primary as a left-edge indicator bar. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.md} · 内边距 {spacing.md} {spacing.lg}` |
| `ex-data-table-cell` | `description Default data-table th + td chrome. Header uses body-sm-strong 500 weight; body uses body-sm. · headerBackground {colors.canvas-soft} · 表头排版 {typography.body-sm-strong} · 正文排版 {typography.body-sm} · cellPadding {spacing.md} {spacing.lg} · rowBorder {colors.surface-pressed}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Mirrors card-content chrome with text-input primitives inside. · 背景色 {colors.canvas-soft} · 圆角 {rounded.xl} · 内边距 {spacing.2xl}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as card-content with Level 2 drop shadow. · 背景色 {colors.canvas} · 圆角 {rounded.xl} · 内边距 {spacing.2xl}` |
| `ex-empty-state-card` | `description Empty-state illustration frame. Generous padding on canvas-soft surface. · 背景色 {colors.canvas-soft} · 圆角 {rounded.xl} · 内边距 {spacing.3xl} · 图注排版 {typography.body-md}` |
| `ex-toast` | `description Toast notification surface — flat-cornered card-content chrome with Level 2 drop shadow. · 背景色 {colors.canvas} · 圆角 {rounded.xl} · 内边距 {spacing.md} {spacing.lg} · 排版 {typography.body-sm}` |

### 按钮

**`button-primary`** — 标准黑色胶囊按钮，品牌转化目标。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，标签使用 `{typography.button-md}` 字体，内边距 `{spacing.md} {spacing.md}`，形状 `{rounded.pill}` 999 px。

**`button-secondary`** — 白色胶囊按钮与黑色主按钮配对。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，标签和内边距与 `button-primary` 相同，形状 `{rounded.pill}`。

**`button-subtle`** — 浅灰色次级胶囊按钮，用于卡片内的三级操作（例如：“了解更多” / “使用储备”）。
- 背景 `{colors.canvas-soft}` (`#efefef`)，文字 `{colors.ink}`，标签使用 `{typography.button-md}` 字体，内边距 `{spacing.md} {spacing.lg}`，形状 `{rounded.pill}`。

**`button-floating`** — 白色胶囊按钮带有微妙的阴影，悬浮于深色或摄影背景之上。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.md}`，形状 `{rounded.pill}`。带有 Level 3 胶囊浮影。

**`button-large-rounded`** — 更大的黑色号召行动按钮，用于请求乘车流程内部（例如：“是的，帮我”）。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，标签使用 `{typography.button-large}`，内边距 `{spacing.lg} {spacing.xl}`，形状 `{rounded.xl}` 16 px（不是胶囊形——唯一打破胶囊形规则的黑色 CTA，用于较大表单场景中）。

**`button-tab-translucent`** — 首屏请求出行表单中的选项卡切换按钮（出行 / 驾驶）
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，标签在 `{typography.body-md-strong}`，形状 `{rounded.pill-tab}` 36 px（偏离标准形态，刻意比标准 999 px 胶囊形更紧凑）

### 卡片与容器

**`card-content`** — 标准内容卡片
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.2xl}`，形状 `{rounded.xl}` 16 px。默认状态下无阴影

**`card-elevated`** — 带有 Level 1 轻微阴影的内容卡片
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，与 `card-content` 相同的内边距和形状。在 Level 1 处有阴影

**`card-soft-tinted`** — 用于页面内部子区域的灰调卡片（例如“稍后计划”提示）
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，内边距 `{spacing.2xl}`，形状 `{rounded.xl}`

**`promo-card-illustrated`** — 带有 2 列的推广卡片，一侧为插图，另一侧为文案
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.2xl}`，形状 `{rounded.xl}`。标题使用 `{typography.display-md}` 或更大字号

**`promo-card-on-dark`** — 黑色背景的反向推广卡片
- 背景 `{colors.ink}`，文字 `{colors.on-dark}`，内边距 `{spacing.2xl}`，形状 `{rounded.xl}`。用于“驾驶 Uber”中页带状区域

**`request-form-card`** — 首屏出行请求表单的界面边框
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.lg}`，形状 `{rounded.xl}`。带有层级 2 的卡片阴影。

**`request-form-input-row`** — 请求表单卡片内每个字段的行。
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，内边距 `{spacing.lg}`，形状 `{rounded.md}` 8 px。包含图标 + 标签 + 值。

**`showcase-image-card`** — 年度大型“GO•GET 2026”展示卡片。
- 背景 `{colors.ink}`，文字 `{colors.on-dark}` 层叠，内边距 `{spacing.3xl}`，形状 `{rounded.xl}`。Display-xxl 标题层叠在图片底部。

### 输入与表单

**`text-input`** — 标准文本输入框。
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，正文使用 `{typography.body-md}`，内边距 `{spacing.lg}`，形状 `{rounded.md}` 8 px。

**`text-input-on-soft`** — 白色卡片内的嵌套输入（填充略浅）。
- 背景 `{colors.canvas-softer}`，其余与 `text-input` 相同。

### 导航

**`nav-bar`** — 固定在顶部的导航栏。
- 背景 `{colors.canvas}`（在浅色页面），在罕见的深色页面（例如 Uber Eats 首屏）切换为 `{colors.ink}`（例如 Uber Eats 首屏）。内边距 `{spacing.lg} {spacing.3xl}`。

**`nav-link`** — 位于 `nav-bar` 内的链接行。
- 文字 `{colors.ink}`，使用 `{typography.body-md-strong}` 500 字重。

**`footer`** — 深黑色页脚条。
- 背景 `{colors.primary}`（品牌唯一的真正黑色底色），文字 `{colors.on-dark}`，内边距 `{spacing.3xl} {spacing.3xl}`。正文使用 `{typography.body-sm}`；列标题使用 `{typography.body-md-strong}`。

### 标志性组件

**`hero-band-light`** — 带有乘车请求卡片的白色首屏。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.3xl} {spacing.3xl}`。标题在左侧使用 `{typography.display-xxl}`（52 px / 700）；右侧使用 `request-form-card`。

**`hero-band-dark`** — 罕见的黑色首屏主视觉（用于 Uber Eats 和 Drive 首页）
- 背景 `{colors.ink}`，文字 `{colors.on-dark}`，内边距 `{spacing.3xl} {spacing.3xl}`。相同 display-xxl 标题尺寸；CTA 变为 `button-secondary` 白色胶囊形按钮

**`category-button`** — 水平滚动的分类行（“预订 / 租赁 / 青年出行 / 团购出行”）
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，标签在 `{typography.body-sm-strong}`，内边距 `{spacing.sm} {spacing.lg}`，形状 `{rounded.pill}`。标签前有一个图标

**`faq-row`** — 常见问题（FAQ）折叠项
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，问题在 `{typography.body-md-strong}`，内边距 `{spacing.lg}` 0。无卡片边框 — 行间使用细线分隔

**`app-download-pill`** — “下载乘客应用” / “下载司机应用” 胶囊按钮
- 背景 `{colors.ink}`，文字 `{colors.on-dark}`，标签在 `{typography.body-md-strong}`，内边距 `{spacing.md} {spacing.xl}`，形状 `{rounded.pill}`

**`icon-button-circular`** — 用于导航和行程请求卡片内的圆形图标容器
- 背景 `{colors.canvas-soft}`，深色图标，形状 `{rounded.full}`。无标签

### 链接

**`link-blue`** — 法律页或页脚细小文字中使用的系统默认浏览器蓝色链接
- 文字 `{colors.link}`（`#0000ee`），正文在 `{typography.body-md}`

**`link-on-dark`** — 黑色区块内的白色链接
- 文字 `{colors.on-dark}`，正文在 `{typography.body-md}`

**`link-mute`** — 页脚列中的灰度弱化链接
- 文字 `{colors.hairline-mid}`，正文使用 `{typography.body-md}`。

**`link-mute-soft`** — 最浅的灰色链接，用于在深色背景上低优先级的次要文本。
- 文字 `{colors.mute}`，正文使用 `{typography.body-md}`。

### 示例（示意性）

> 自动推导的套件镜像演示界面 (`scripts/derive-examples-block.mjs`)。每个 `ex-*` 条目引用品牌原生组件，以便下游消费者 (`/preview-design`, `/generate-kit`) 一致地重新包装相同的 10 界面。`TO_FILL` 标记表示缺失的组件 —— 在 LLM 判断阶段解决。

**`ex-pricing-tier`** — 默认定价层级卡片。复用功能卡片的边框样式，搭配品牌 canvas-soft 界面底色。
- 属性：`backgroundColor`, `textColor`, `borderColor`, `rounded`, `padding`

**`ex-pricing-tier-featured`** — 精选/突出层级 —— 极性反转的界面（浅色模式下为深色填充+浅色文字，深色模式下为浅色填充+深色文字）。
- 属性：`backgroundColor`, `textColor`, `rounded`, `padding`

**`ex-product-selector`** — 包含内容摘要卡片 —— 针对 SaaS / B2B 领域重新使用（并非实际的产品图集）。
- 属性：`backgroundColor`, `rounded`, `padding`

**`ex-cart-drawer`** — 订阅摘要 —— 针对 SaaS / B2B 领域重新使用（按附加项列出行项，非实际购物车）。
- 属性：`backgroundColor`, `rounded`, `padding`, `item-divider`

**`ex-app-shell-row`** — 应用外壳示例中的侧边栏导航行。激活状态使用品牌主色作为指示。
- 属性：`backgroundColor`, `activeIndicator`, `rounded`, `padding`

**`ex-data-table-cell`** — 默认数据表格的表头与表体边框样式。表头使用等宽大写标题字体；正文使用 body-sm 字体。
- 属性：`headerBackground`, `headerTypography`, `bodyTypography`, `cellPadding`, `rowBorder`

**`ex-auth-form-card`** — 登录/注册卡片。复用功能卡片的边框样式，内部嵌入文本输入组件。
- 属性：`backgroundColor`, `rounded`, `padding`

**`ex-modal-card`** — 模态对话框界面 — 与功能卡片相同的边框样式，带有提升的阴影。
- 属性：`backgroundColor`, `rounded`, `padding`

**`ex-empty-state-card`** — 空状态插图框架。
- 属性：`backgroundColor`, `rounded`, `padding`, `captionTypography`

**`ex-toast`** — 提示通知界面 — 功能卡片形状 + 中等阴影。
- 属性：`backgroundColor`, `rounded`, `padding`, `typography`

## 设计建议与禁忌

> **中文导读**　应用到出行平台时，保持“黑白通栏出行图文”的视觉层次。用于多色数据分析前，先复核信息密度与主操作的可见性。

### 做
- 每个主操作按钮胶囊形均使用 `{colors.primary}` (`#000000`)。每个可见视口内仅一个黑色胶囊形，即品牌完整的转化故事。
- 所有交互元素（按钮、芯片、应用胶囊形）均使用 `{rounded.pill}` 999 px 的描边。胶囊形即是品牌的几何标识。
- 卡片使用 `{rounded.xl}` 16 px 的圆角 —— 促销卡片、内容卡片、请求乘车表单卡片、年度展示卡片均共享此圆角。
- 所有标题使用 `{typography.display-*}` 字重 700，采用句子式大小写。展示字体从不承载正文内容。
- 在页面中部使用极性反转的黑色促销条，打破纯白背景的单调节奏。极性转换即是深度提示。
- 每个促销卡片均以 4:3 的编辑插图锚定；绝不使用通用库存图片。

### 不做
- 不引入第二个品牌强调色（橙色、蓝色、绿色）。品牌整个 UI 为黑白加灰度；新增强调色会破坏系统一致性。
- 除在更大的请求乘车流程中（`button-large-rounded` 为已记录的例外）外，主操作按钮不得呈现为 `{rounded.xl}` 的矩形。
- 不要使用全大写显示标题。句子式大小写是品牌语调；大写仅用于罕见的眉标签。
- 不要在每个卡片上添加软阴影。品牌默认采用 0 级扁平化；阴影仅用于浮起的胶囊按钮和叫车表单。
- 不要把品牌简化为仅靠插画系统。胶囊的几何形态加上黑白二元组合，即使没有插画也能承载品牌识别。
- 不要调整显示面的字间距。品牌从未进行字间距调整；默认字距是品牌语调的一部分。
- 不要使用 `{rounded.full}` 9999 px 来制作方形卡片——胶囊的 999 px 和完整 9999 px 效果在交互元素中是相同的，但卡片仍保持 `{rounded.xl}` 16 px。

## 设计词元原值

```yaml
---
version: alpha
name: Uber-Inspired-design-analysis
description: An inspired interpretation of Uber's design language — a transportation-and-delivery super-app brand whose web surface is a black-and-white duet, framed by a custom geometric display sans, accented by a single signature pill shape (radius 999px) on every interactive element, and decorated only by editorial 4:3 illustrations of riders, drivers, and city objects.

colors:
  primary: "#000000"
  on-primary: "#ffffff"
  ink: "#000000"
  body: "#5e5e5e"
  mute: "#afafaf"
  hairline-mid: "#4b4b4b"
  canvas: "#ffffff"
  canvas-soft: "#efefef"
  canvas-softer: "#f3f3f3"
  surface-pressed: "#e2e2e2"
  link: "#0000ee"
  on-dark: "#ffffff"
  black-elevated: "#282828"

typography:
  display-xxl:
    fontFamily: UberMove, UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif
    fontSize: 52px
    fontWeight: 700
    lineHeight: 64px
  display-xl:
    fontFamily: UberMove, UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif
    fontSize: 36px
    fontWeight: 700
    lineHeight: 44px
  display-lg:
    fontFamily: UberMove, UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif
    fontSize: 32px
    fontWeight: 700
    lineHeight: 40px
  display-md:
    fontFamily: UberMove, UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif
    fontSize: 24px
    fontWeight: 700
    lineHeight: 32px
  display-sm:
    fontFamily: UberMove, UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif
    fontSize: 20px
    fontWeight: 700
    lineHeight: 28px
  body-lg:
    fontFamily: UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif
    fontSize: 18px
    fontWeight: 500
    lineHeight: 24px
  body-md:
    fontFamily: UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  body-md-strong:
    fontFamily: UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif
    fontSize: 16px
    fontWeight: 500
    lineHeight: 20px
  body-sm:
    fontFamily: UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  body-sm-strong:
    fontFamily: UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif
    fontSize: 14px
    fontWeight: 500
    lineHeight: 16px
  caption:
    fontFamily: UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif
    fontSize: 12px
    fontWeight: 400
    lineHeight: 20px
  button-large:
    fontFamily: UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif
    fontSize: 18px
    fontWeight: 500
    lineHeight: 24px
  button-md:
    fontFamily: UberMoveText, system-ui, Helvetica Neue, Arial, sans-serif
    fontSize: 16px
    fontWeight: 500
    lineHeight: 20px

rounded:
  none: 0px
  md: 8px
  lg: 12px
  xl: 16px
  pill: 999px
  pill-tab: 36px
  full: 9999px

spacing:
  xxs: 4px
  xs: 6px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 20px
  2xl: 24px
  3xl: 32px

components:
  nav-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md-strong}"
    padding: "{spacing.lg} {spacing.3xl}"
  nav-link:
    textColor: "{colors.ink}"
    typography: "{typography.body-md-strong}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.pill}"
    padding: "{spacing.md} {spacing.md}"
  button-secondary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.pill}"
    padding: "{spacing.md} {spacing.md}"
  button-subtle:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.pill}"
    padding: "{spacing.md} {spacing.lg}"
  button-floating:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.pill}"
    padding: "{spacing.md}"
  button-large-rounded:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-large}"
    rounded: "{rounded.xl}"
    padding: "{spacing.lg} {spacing.xl}"
  button-tab-translucent:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md-strong}"
    rounded: "{rounded.pill-tab}"
  text-input:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"
    padding: "{spacing.lg}"
  text-input-on-soft:
    backgroundColor: "{colors.canvas-softer}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"
    padding: "{spacing.lg}"
  card-content:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: "{spacing.2xl}"
  card-elevated:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: "{spacing.2xl}"
  card-soft-tinted:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: "{spacing.2xl}"
  promo-card-illustrated:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-md}"
    rounded: "{rounded.xl}"
    padding: "{spacing.2xl}"
  promo-card-on-dark:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-md}"
    rounded: "{rounded.xl}"
    padding: "{spacing.2xl}"
  request-form-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: "{spacing.lg}"
  request-form-input-row:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"
    padding: "{spacing.lg}"
  category-button:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm-strong}"
    rounded: "{rounded.pill}"
    padding: "{spacing.sm} {spacing.lg}"
  faq-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md-strong}"
    padding: "{spacing.lg} 0"
  app-download-pill:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md-strong}"
    rounded: "{rounded.pill}"
    padding: "{spacing.md} {spacing.xl}"
  hero-band-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-xxl}"
    padding: "{spacing.3xl} {spacing.3xl}"
  hero-band-dark:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-xxl}"
    padding: "{spacing.3xl} {spacing.3xl}"
  showcase-image-card:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-xxl}"
    rounded: "{rounded.xl}"
    padding: "{spacing.3xl}"
  link-blue:
    textColor: "{colors.link}"
    typography: "{typography.body-md}"
  link-on-dark:
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
  link-mute:
    textColor: "{colors.hairline-mid}"
    typography: "{typography.body-md}"
  link-mute-soft:
    textColor: "{colors.mute}"
    typography: "{typography.body-md}"
  icon-button-circular:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
  footer:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm}"
    padding: "{spacing.3xl} {spacing.3xl}"

  # ─── Examples (illustrative) — auto-derived; resolve any TO_FILL markers below ───
  ex-pricing-tier:
    description: "Default tier card. Mirrors card-content chrome with canvas-soft surface and a faint border."
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    borderColor: "{colors.surface-pressed}"
    rounded: "{rounded.xl}"
    padding: "{spacing.2xl}"
  ex-pricing-tier-featured:
    description: "Featured tier — polarity-flipped to ink with white text."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.xl}"
    padding: "{spacing.2xl}"
  ex-product-selector:
    description: "Plan picker — re-purposed for the brand's Ride / Eats / Reserve tier picker. Uses category-button pills inside the frame."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.none}"
    padding: "{spacing.2xl}"
  ex-cart-drawer:
    description: "Subscription summary — line items per add-on (NOT a literal e-commerce cart)."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xl}"
    padding: "{spacing.2xl}"
    item-divider: "{colors.surface-pressed}"
  ex-app-shell-row:
    description: "Sidebar nav row. Active state uses brand primary as a left-edge indicator bar."
    backgroundColor: "{colors.canvas}"
    activeIndicator: "{colors.primary}"
    rounded: "{rounded.md}"
    padding: "{spacing.md} {spacing.lg}"
  ex-data-table-cell:
    description: "Default data-table th + td chrome. Header uses body-sm-strong 500 weight; body uses body-sm."
    headerBackground: "{colors.canvas-soft}"
    headerTypography: "{typography.body-sm-strong}"
    bodyTypography: "{typography.body-sm}"
    cellPadding: "{spacing.md} {spacing.lg}"
    rowBorder: "{colors.surface-pressed}"
  ex-auth-form-card:
    description: "Sign-in / sign-up card. Mirrors card-content chrome with text-input primitives inside."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.xl}"
    padding: "{spacing.2xl}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as card-content with Level 2 drop shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xl}"
    padding: "{spacing.2xl}"
  ex-empty-state-card:
    description: "Empty-state illustration frame. Generous padding on canvas-soft surface."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.xl}"
    padding: "{spacing.3xl}"
    captionTypography: "{typography.body-md}"
  ex-toast:
    description: "Toast notification surface — flat-cornered card-content chrome with Level 2 drop shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xl}"
    padding: "{spacing.md} {spacing.lg}"
    typography: "{typography.body-sm}"

---
```
