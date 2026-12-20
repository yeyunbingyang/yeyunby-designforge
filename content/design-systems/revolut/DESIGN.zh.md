# Revolut · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　深色画布托起钴蓝和紫色卡面。额度和剩余额度分层呈现，操作入口保持紧凑。

Revolut的营销画布采用高对比度的双模式系统：
**近黑色叙事画布**（`{colors.canvas-dark}` — `#000000`）
用于承载首屏主视觉、产品示意图以及规划部分，交替
与 **白色目录带**（`{colors.canvas-light}` — `#ffffff`）
用于承载对比表格、常见问题行以及下载卡片。两种模式以全屏带状切换，而非软过渡；各部分直接碰撞，形成品牌所熟知的杂志排版节奏。
采用全铺带状设计而非柔和过渡；各部分直接碰撞，形成品牌所熟知的杂志页节奏。
其他内容用于形成品牌所熟知的杂志页节奏。

展示文字使用 **Aeonik Pro 字重 500**，尺寸范围为
20px 到 136px。首屏主视觉（"Banking & Beyond"，"加入 70+ 百万
使用 Revolut") 位于 80–136px，搭配 `lineHeight: 1.0` 且字间距紧凑为负值
字间距。正文文字使用 **Inter** 字重 400 — 开源，
直白简洁，搭配 UI 标签上的正向字距 (`0.24px`)，以实现略微更机械化的精准度。
略微更机械化的精准度。

品牌强调色是 `{colors.primary}` (`#494fdf`) — 一种饱和的钴蓝
紫色 — 但在营销表面中几乎不出现。实际的主操作按钮在首屏是“黑色背景上的白色胶囊”（“选择您的订阅”），
首屏主视觉中的主操作按钮是 **白色胶囊在黑色背景上**（“选择您的订阅”），
而钴紫色仅用于特色计划卡片、次要操作按钮在
白色区域，以及品牌图标本身。一个宽泛的次要色系，包含深青色、浅蓝色、深粉色、浅绿色、警告橙色和黄色出现
深青色，浅蓝色，深粉色，浅绿色，警告橙色，黄色
产品 Mockup 与功能插画内部 — 永远不作为按钮表面。

**关键特性：**
- 双模式画布系统 — `{colors.canvas-dark}`（纯黑）用于叙事，`{colors.canvas-light}`（白色）用于浏览 — 通过全幅带切换。
- 展示型字体为 **Aeonik Pro 500**，尺寸范围为 20 至 136px，字重为紧致 `lineHeight: 1.0`，在展示尺寸上采用较大的负字距。
- 实际的主操作按钮为 `{component.button-primary}` — 一个 **白色胶囊形按钮，黑色文字**，置于深色画布上，成为最亮的像素点。钴紫 `{colors.primary}` 仅用于特色套餐卡片及次要操作按钮。
- 八种饱和强调色仅存在于产品示意图和插图中，绝不会作为按钮背景使用 — 青色、浅蓝色、深粉色、浅绿色、警告橙色、黄色、棕色、危险红色。
- 所有按钮为胶囊形 (`{rounded.full}`)；内容卡片使用 `{rounded.lg}` (20px)；输入框和小型标签使用 `{rounded.md}` (12px)。
- 摄影以产品为中心 — 手机示意图、卡片示意图、终端示意图 — 在深色区域全屏展示，不叠加标题说明。

## 配色

> **中文导读**　先看主色 `#494fdf`，再对照以下色值在背景、文字和操作中的分工。`primary`（#494fdf）、`primary-bright`（#4f55f1）、`primary-deep`（#3a40c4）、`on-primary`（#ffffff）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#494fdf` | `主要操作` |
| `primary-bright` | `#4f55f1` | `主要操作` |
| `primary-deep` | `#3a40c4` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `ink` | `#191c1f` | `文字与图形` |
| `body` | `#1f2226` | `正文` |
| `charcoal` | `#3a3d40` | `专用色，参照下文` |
| `mute` | `#505a63` | `专用色，参照下文` |
| `ash` | `#5c5e60` | `专用色，参照下文` |
| `stone` | `#8d969e` | `专用色，参照下文` |
| `faint` | `#c9c9cd` | `专用色，参照下文` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-dark-mute` | `rgba(255,255,255,0.72)` | `对应背景上的前景色` |
| `canvas-light` | `#ffffff` | `画布` |
| `canvas-dark` | `#000000` | `画布` |
| `surface-soft` | `#f4f4f4` | `界面表面` |
| `surface-card` | `#ffffff` | `界面表面` |
| `surface-deep` | `#0a0a0a` | `界面表面` |
| `surface-elevated` | `#16181a` | `界面表面` |
| `hairline-light` | `#e2e2e7` | `细边线` |
| `hairline-dark` | `rgba(255,255,255,0.12)` | `细边线` |
| `hairline-strong` | `#191c1f` | `细边线` |
| `divider-soft` | `rgba(255,255,255,0.06)` | `专用色，参照下文` |
| `accent-teal` | `#00a87e` | `强调` |
| `accent-blue-link` | `#376cd5` | `强调` |
| `accent-light-blue` | `#007bc2` | `强调` |
| `accent-light-green` | `#428619` | `强调` |
| `accent-green-text` | `#006400` | `强调` |
| `accent-yellow` | `#b09000` | `强调` |
| `accent-warning` | `#ec7e00` | `强调` |
| `accent-pink` | `#e61e49` | `强调` |
| `accent-danger` | `#e23b4a` | `强调` |
| `accent-deep-red` | `#8b0000` | `强调` |
| `accent-brown` | `#936d62` | `强调` |
| `link` | `#376cd5` | `链接` |

### 品牌与强调色
- **钴紫** (`{colors.primary}` — `#494fdf`)：品牌强调色。专用于主打套餐卡片 (`{component.plan-card-featured}`)、品牌标识图标，以及白色画布区域中的次要CTA。
- **钴亮** (`{colors.primary-bright}` — `#4f55f1`)：一种亮度提升的变体，用于内联链接颜色和强调图片标题。
- **钴深** (`{colors.primary-deep}` — `#3a40c4`)：钴色元素的激活/按下状态。
- **在主色上** (`{colors.on-primary}` — `#ffffff`)：在 `{colors.primary}` 表面之上显示的标签颜色。

### 界面底色
- **画布浅** (`{colors.canvas-light}` — `#ffffff`)：FAQ、下载卡片、对比表格等页面的白色目录模式。
- **画布深** (`{colors.canvas-dark}` — `#000000`)：叙事画布 — 真正的黑色，绝不接近黑色。
- **表面柔和** (`{colors.surface-soft}` — `#f4f4f4`)：一种微妙的米白色，用于下载卡片、软性按钮以及白色区域内的嵌入式卡片组。
- **界面底色卡片** (`{colors.surface-card}` — `#ffffff`): 纯白色卡片底色，用于白画布区域中的功能卡片。
- **界面深色** (`{colors.surface-deep}` — `#0a0a0a`): 黑画布区域中嵌套卡片的一步加深深色底面。
- **界面抬升** (`{colors.surface-elevated}` — `#16181a`): 规划区域卡片背景——略带发光，使计划卡片从黑画布中突出。
- **极细光**（`{colors.hairline-light}` — `#e2e2e7`）：在白色区域内部使用 1px 分隔线。
- **细线深色** (`{colors.hairline-dark}` — `rgba(255,255,255,0.12)`): 深色区域对应的低对比度分隔线。
- **细线强色** (`{colors.hairline-strong}` — `#191c1f`): 结构性全强度分隔线，以及浅色卡片的轮廓线。

### 文字
- **墨色** (`{colors.ink}` — `#191c1f`): 主要文字颜色。明显比纯黑更暖，搭配白画布以保证正文可读性。
- **正文** (`{colors.body}` — `#1f2226`): 长段正文内容，其中`{colors.ink}`会显得过于锐利。
- **炭黑** (`{colors.charcoal}` — `#3a3d40`): 标题、次要导航。
- **中性色** (`{colors.mute}` — `#505a63`): 辅助性文字。
- **灰白** (`{colors.ash}` — `#5c5e60`): 三级文字，页脚内容。
- **石色** (`{colors.stone}` — `#8d969e`): 元数据，细微标题。
- **微弱色** (`{colors.faint}` — `#c9c9cd`): 禁用状态的前景色，细线的替代色。
- **深色背景上文字** (`{colors.on-dark}` — `#ffffff`): 在`{colors.canvas-dark}`背景上的主要文字。
- **深色背景哑光** (`{colors.on-dark-mute}` — `rgba(255,255,255,0.72)`): 深色区域中的次要文本。

### 语义色
- **强调青色** (`{colors.accent-teal}` — `#00a87e`): 用于产品示意图。
- **强调浅蓝色** (`{colors.accent-light-blue}` — `#007bc2`): 在深色图片标题中的行内链接颜色。
- **强调蓝色链接** (`{colors.accent-blue-link}` — `#376cd5`): 在白色背景上的默认行内链接颜色。
- **强调浅绿色** (`{colors.accent-light-green}` — `#428619`): 成功/正面的产品提示。
- **强调绿色文本** (`{colors.accent-green-text}` — `#006400`): 行内成功状态文本。
- **强调黄色** (`{colors.accent-yellow}` — `#b09000`): 产品示意图中的警告/待处理状态。
- **强调警告色** (`{colors.accent-warning}` — `#ec7e00`): 用于警告图示的全饱和橙色。
- **强调粉红色** (`{colors.accent-pink}` — `#e61e49`): 深粉色 — 用于产品摄影和分类图标中。
- **强调危险色** (`{colors.accent-danger}` — `#e23b4a`): 破坏性/错误状态。
- **强调深红色** (`{colors.accent-deep-red}` — `#8b0000`): 行内错误文本。
- **强调棕色** (`{colors.accent-brown}` — `#936d62`): 一个温暖中性色，用于金属层级卡片的金属饰面。
- **链接** (`{colors.link}` — `#376cd5`): 默认行内链接颜色。与 `{colors.accent-blue-link}` 相同。

## 字体排版

> **中文导读**　标题样张使用 `Aeonik Pro`，字号 `136px`，字重 `500`，行高 `1.0`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xxl` | `Aeonik Pro` | `136px` | `500` | `1.0` | `-2.72px` |
| `display-xl` | `Aeonik Pro` | `80px` | `500` | `1.0` | `-0.8px` |
| `display-lg` | `Aeonik Pro` | `48px` | `500` | `1.21` | `-0.48px` |
| `display-md` | `Aeonik Pro` | `40px` | `500` | `1.2` | `-0.4px` |
| `heading-lg` | `Aeonik Pro` | `32px` | `500` | `1.19` | `-0.32px` |
| `heading-md` | `Aeonik Pro` | `24px` | `500` | `1.33` | `0` |
| `heading-sm` | `Aeonik Pro` | `20px` | `500` | `1.4` | `0` |
| `body-lg` | `Inter` | `18px` | `400` | `1.56` | `-0.09px` |
| `body-md` | `Inter` | `16px` | `400` | `1.5` | `0.24px` |
| `body-md-bold` | `Inter` | `16px` | `600` | `1.5` | `0.16px` |
| `body-sm` | `Inter` | `14px` | `400` | `1.43` | `未指定` |
| `button-lg` | `Aeonik Pro` | `20px` | `500` | `1.4` | `未指定` |
| `button-md` | `Inter` | `16px` | `600` | `1.5` | `0.24px` |
| `button-sm` | `Inter` | `14px` | `600` | `1.43` | `未指定` |
| `caption` | `Inter` | `13px` | `400` | `1.4` | `未指定` |
| `link-emph` | `Inter` | `16px` | `700` | `1.5` | `0.24px` |

### 字体族

Revolut 提供一个双族堆叠：

- **Aeonik Pro** — 专有的人体主义无衬线字体，用于所有展示尺寸（20px+）的字重 500。承载品牌编辑的自信气质；在大尺寸时通过负字距显著收紧。
- **Inter** — 开源的正文、按钮标签、标题和元数据字体。始终使用字重 400 或 600，UI 标签采用正字距（`0.16–0.24px`）。

当无法获得 Aeonik Pro 授权时，**Inter Display**、**General Sans** 或 **Söhne** 是可信替代方案——所有字体均具备温暖的几何风格。在展示尺寸上应用 -1% 字距，以匹配原始的紧凑感。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xxl}` | 136px | 500 | 1.0 | -2.72px | 首页主视觉（“银行与更多”）。每页一个。 |
| `{typography.display-xl}` | 80px | 500 | 1.0 | -0.8px | 小节开头语（“加入使用 Revolut 的 70+ 百万用户”）。 |
| `{typography.display-lg}` | 48px | 500 | 1.21 | -0.48px | 子小节标题。 |
| `{typography.display-md}` | 40px | 500 | 1.2 | -0.4px | 功能卡片标题。 |
| `{typography.heading-lg}` | 32px | 500 | 1.19 | -0.32px | 计划卡片标题。 |
| `{typography.heading-md}` | 24px | 500 | 1.33 | 0 | 小节副标题。 |
| `{typography.heading-sm}` | 20px | 500 | 1.4 | 0 | 列表标题、显著标签。 |
| `{typography.body-lg}` | 18px | 400 | 1.56 | -0.09px | 广告文案。 |
| `{typography.body-md}` | 16px | 400 | 1.5 | 0.24px | 默认正文。 |
| `{typography.body-md-bold}` | 16px | 600 | 1.5 | 0.16px | 强调正文。|
| `{typography.body-sm}` | 14px | 400 | 1.43 | 0 | 图注、元数据。|
| `{typography.button-lg}` | 20px | 500 | 1.4 | 0 | 首屏主操作按钮（Aeonik Pro）。|
| `{typography.button-md}` | 16px | 600 | 1.5 | 0.24px | 胶囊形标签，子导航。|
| `{typography.button-sm}` | 14px | 600 | 1.43 | 0 | 页脚披露信息，法规文本。|
| `{typography.caption}` | 13px | 400 | 1.4 | 0 | 深色模式下强调的内联链接。|
| `{typography.link-emph}` | 16px | 700 | 1.5 | 0.24px | 深色模式下强调的内联链接。|

### 排版原则
- 屏幕尺寸始终使用 500 字重搭配 `lineHeight: 1.0`（或 1.19–1.21 在 48px 之下）。负字距随尺寸变化而调整——字体越大，字距收缩越明显。
- Body Inter 使用 400 字重，正字距（`0.24px`）——较小的字距微调让 UI 标签略显机械感，符合金融科技的精准性。
- 首屏主操作按钮使用 Aeonik Pro `{typography.button-lg}` 变体；所有低于首屏的元素使用 Inter `{typography.button-md}`。
- 深色照片区域内的内联链接提升至 700 字重（`{typography.link-emph}`），以在背景上保持对比度，而无需使用钴色强调色。

### 关于字体替代方案

当 Aeonik Pro 不可用时，显式将显示 `lineHeight` 限制为 1.0，并在显示尺寸上应用 -1% 字距。Inter Display、General Sans 或 Söhne 的可读性最接近原始设计。Inter 为开源字体，应直接使用。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（4px）、`xs`（6px）、`sm`（8px）、`md`（14px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `4px` |
| `xs` | `6px` |
| `sm` | `8px` |
| `md` | `14px` |
| `lg` | `16px` |
| `xl` | `24px` |
| `xxl` | `32px` |
| `xxxl` | `48px` |
| `block` | `80px` |
| `section` | `88px` |
| `band` | `120px` |

### 间距系统
- **基础单位**：4px，工作比例为 4 / 8 / 16 的倍数。
- **组件单元**：`{spacing.xxs}` 4px · `{spacing.xs}` 6px · `{spacing.sm}` 8px · `{spacing.md}` 14px · `{spacing.lg}` 16px · `{spacing.xl}` 24px · `{spacing.xxl}` 32px · `{spacing.xxxl}` 48px · `{spacing.block}` 80px · `{spacing.section}` 88px · `{spacing.band}` 120px。
- 段落间距：`{spacing.section}` (88px) 在各区块之间；`{spacing.band}` (120px) 在首屏主视觉区块与结尾规划区块之间。
- 卡片内部间距：`{spacing.xxl}` (32px) 在 `{component.feature-card-light}`、`{component.plan-card}`、`{component.feature-card-dark}` 上。

### 网格与容器
- **最大内容宽度** ≈ 1200px 在正文区块中；首屏主视觉区块全屏展示。
- **计划网格**：首页显示 4 列计划卡片，平板设备为 2 列堆叠，小尺寸手机设备为 1 列堆叠。
- **功能网格**：桌面端为 3 列，平板端为 2 列，手机端为 1 列。
- **产品示意图区块**：一个完整的全宽首屏手机或卡片示意图照片，无边框装饰 —— 资产本身即为该区块。

### 空白空间设计哲学
- 空白区域宽裕且具有编辑性 —— 各区块间距为 88–120px，使标题在 80–136px 处有足够空间呈现而不显拥挤。
- 卡片内部间距保持为 32px，以确保功能文案与计划层级保持一致节奏。
- 使用 `{colors.hairline-light}` 的细线分隔线替代白色背景上的阴影；`{colors.hairline-dark}` 在深色区域承担相应角色。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 — 平面 | 无阴影，无边框 | 默认画布带（浅色或深色），首屏全开。 |
| 1 — surface card | `{colors.surface-card}`（白色）在 `{colors.surface-soft}` 贴带 | 特性卡片位于浅色贴带内。|
| 2 — surface elevated dark | `{colors.surface-elevated}`（`#16181a`）在 `{colors.canvas-dark}` | 计划卡片位于规划部分内。|
| 3 — featured surface | `{colors.primary}` 在 `{colors.canvas-dark}` | 特色计划卡片（钴紫反转）。|
| 4 — product mockup | 全覆盖照片资产 | 首屏手机/卡片/终端mockup贴带。|

该系统**没有传统阴影语言**。界面层级通过色彩分块（从浅色到深色带的切换）和表面亮度变化（`{colors.canvas-dark}` → `{colors.surface-elevated}`）实现。摄影样片的深度来自资产本身。

### 装饰性深度
- **产品样片首屏带** — 首页呈现一个全开的手机样片，背景为 `{colors.canvas-dark}`，设备自身发光提供唯一的氛围深度。无额外渐变，无阴影。
- **推荐计划卡片** — 深钴紫 `{component.plan-card-featured}` 在整体深色规划网格中以单一饱和色块呈现，视觉上标示推荐层级。
- **金属层级卡片** — 品牌使用 `{colors.accent-brown}` 和深渐变效果于金属卡片原型中，传递高端感，而不采用黑底金纹金属效果。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`sm`（8px）、`md`（12px）、`lg`（20px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `sm` | `8px` |
| `md` | `12px` |
| `lg` | `20px` |
| `xl` | `28px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 首屏带、全屏区域、页脚。|
| `{rounded.sm}` | 8px | 行内标签，小芯片。|
| `{rounded.md}` | 12px | 表单输入项，下载卡片 |
| `{rounded.lg}` | 20px | 特性卡片，计划卡片。|
| `{rounded.xl}` | 28px | 产品示意图容器。|
| `{rounded.full}` | 9999px | 按钮、胶囊形按钮、徽章、标签。|

### 摄影几何
- 手机示意图：9:19.5（竖向）在设备边框处带有 `{rounded.xl}` 圆角。
- 卡片示意图：1.586:1（信用卡比例）带有 `{rounded.lg}` 圆角。
- 终端/POS 示意图：4:3 带有 `{rounded.xl}` 圆角，并在设备周围留有显著内边距。
- 生活场景摄影（罕见）：16:9 带有 `{rounded.lg}` 圆角。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“设置虚拟卡限额”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.canvas-light} · 文字色 {colors.canvas-dark} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 14px 28px · 高度 48px` |
| `button-primary-pressed` | `背景色 {colors.faint} · 文字色 {colors.canvas-dark} · 排版 {typography.button-md} · 圆角 {rounded.full}` |
| `button-dark` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 14px 28px · 高度 48px` |
| `button-soft` | `背景色 {colors.surface-soft} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 14px 28px · 高度 48px` |
| `button-outline-light` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 13px 27px · 高度 48px` |
| `button-outline-dark` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 13px 27px · 高度 48px` |
| `button-pill-sm` | `背景色 {colors.surface-soft} · 文字色 {colors.ink} · 排版 {typography.button-sm} · 圆角 {rounded.full} · 内边距 8px 16px · 高度 36px` |
| `text-input` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 14px 16px · 高度 56px` |
| `hero-band-dark` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 排版 {typography.display-xxl} · 圆角 {rounded.none} · 内边距 88px 24px` |
| `hero-band-photo` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 排版 {typography.display-xl} · 圆角 {rounded.none} · 内边距 0` |
| `feature-card-light` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `feature-card-dark` | `背景色 {colors.surface-elevated} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `plan-card` | `背景色 {colors.surface-elevated} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `plan-card-featured` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `product-mockup` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 圆角 {rounded.xl} · 内边距 48px` |
| `download-tile` | `背景色 {colors.surface-soft} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.md} · 内边距 12px 20px · 高度 56px` |
| `badge-tag` | `背景色 {colors.surface-soft} · 文字色 {colors.ink} · 排版 {typography.caption} · 圆角 {rounded.full} · 内边距 4px 12px` |
| `badge-feature` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.caption} · 圆角 {rounded.full} · 内边距 4px 12px` |
| `nav-bar` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 排版 {typography.button-md} · 圆角 {rounded.none} · 高度 64px` |
| `sub-nav-pill` | `背景色 {colors.surface-elevated} · 文字色 {colors.on-dark} · 排版 {typography.button-sm} · 圆角 {rounded.full} · 内边距 8px 16px` |
| `footer` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark-mute} · 排版 {typography.body-sm} · 圆角 {rounded.none} · 内边距 80px 24px` |

### 按钮

**`button-primary`** — 白色 CTA 在深色背景上
- 背景 `{colors.canvas-light}`，标签 `{colors.canvas-dark}`，字体类型 `{typography.button-md}`，内边距 `14px 28px`，`rounded: {rounded.full}`，高度 48px。
- 品牌的主 CTA，用于每个深色首屏主视觉区域（“选择您的订阅”，“开始使用”）。
- 按下状态位于 `button-primary-pressed`（背景为 `{colors.faint}`）。

**`button-dark`** — 深色 CTA 在浅色背景上
- 背景 `{colors.canvas-dark}`，标签 `{colors.on-dark}`，字体类型 `{typography.button-md}`，`rounded: {rounded.full}`。
- `{component.button-primary}` 的反向画布版本 — 用于白色目录区域内部。

**`button-soft`** — 软表面 CTA
- 背景 `{colors.surface-soft}`，标签 `{colors.ink}`，类型 `{typography.button-md}`，`rounded: {rounded.full}`。
- 白色画布区域中的三级操作（“了解更多”，“查看常见问题”）。

**`button-outline-light`** — 在浅色背景上的轮廓型 CTA
- 背景 `{colors.canvas-light}`，标签 `{colors.ink}`，1px 实线 `{colors.hairline-strong}`，类型 `{typography.button-md}`，`rounded: {rounded.full}`。
- 与 `{component.button-dark}` 配对时的二级操作。

**`button-outline-dark`** — 在深色背景上的轮廓型 CTA
- 背景 `{colors.canvas-dark}`，标签 `{colors.on-dark}`，1px 实线 `{colors.on-dark}`，类型 `{typography.button-md}`，`rounded: {rounded.full}`，内边距 `13px 27px`，高度 48px
- `{component.button-outline-light}` 的深色画布对应版本；在深色首屏区块中，与 `{component.button-primary}` 配合时作为三级操作使用

**`button-pill-sm`** — 小型胶囊型标签
- 背景 `{colors.surface-soft}`，标签 `{colors.ink}`，类型 `{typography.button-sm}`，`rounded: {rounded.full}`，内边距 `8px 16px`，高度 36px
- 二级导航标签，筛选胶囊按钮

### 卡片与容器

**`hero-band-dark`** — 全屏深色主视觉
- 背景 `{colors.canvas-dark}`，文字 `{colors.on-dark}`，标题类型 `{typography.display-xxl}`，内边距 `{spacing.section}`（88px）垂直方向，`rounded: {rounded.none}`
- 仅用于首页首屏主视觉。

**`hero-band-photo`** — 图片主导的首屏
- 背景 `{colors.canvas-dark}`，采用全屏产品摄影，文字 `{colors.on-dark}`，字体 `{typography.display-xl}`，`rounded: {rounded.none}`。
- 用于产品页面——手机或卡片模组作为全屏画布。

**`feature-card-light`** — 白底上的功能卡片
- 背景 `{colors.surface-card}`，文字 `{colors.ink}`，1px 实心 `{colors.hairline-light}`，类型 `{typography.body-md}`，`rounded: {rounded.lg}`，内边距 `{spacing.xxl}`（32px）。
- 用于白底目录带中的功能对比。

**`feature-card-dark`** — 深色背景上的功能卡片
- 背景 `{colors.surface-elevated}`，文字 `{colors.on-dark}`，类型 `{typography.body-md}`，`rounded: {rounded.lg}`，内边距 `{spacing.xxl}`。
- 用于深色叙事区域内部。

**`plan-card`** — 订阅计划卡片
- 背景 `{colors.surface-elevated}`，文字 `{colors.on-dark}`，类型 `{typography.body-md}`，`rounded: {rounded.lg}`，内边距 `{spacing.xxl}`（32px）。
- 计划名称使用 `{typography.heading-lg}`（"标准"，"Plus"，"Premium"，"Metal"，"Ultra"）。

**`plan-card-featured`** — 推荐计划卡片
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，类型 `{typography.body-md}`，`rounded: {rounded.lg}`，内边距 `{spacing.xxl}`。
- 使用钴紫反色的 `{component.plan-card}` —— 用于推荐层级。

**`product-mockup`** — 全屏产品资产
- 背景 `{colors.canvas-dark}`，资产本身填充带区，`rounded: {rounded.xl}` 显示在设备边框上。
- 手机、卡片和终端 Mockup —— 无标题叠加，无周边边框。

**`download-tile`** — 应用商店下载卡片
- 背景 `{colors.surface-soft}`，文字 `{colors.ink}`，类型 `{typography.body-sm}`，`rounded: {rounded.md}`，内边距 `12px 20px`，高度 56px。
- App Store 与 Google Play 下载按钮并列排列。

### 输入与表单

**`text-input`** — 默认输入框
- 背景 `{colors.canvas-light}`，文字 `{colors.ink}`，类型 `{typography.body-md}`，1px 实心 `{colors.hairline-light}`，`rounded: {rounded.md}`，内边距 `14px 16px`，高度 56px。
- 为金融科技场景提供充足高度——舒适地超出 WCAG AAA 触摸目标。

### 导航

**`nav-bar`** — 顶部导航（桌面端）
- 背景 `{colors.canvas-dark}`，文字 `{colors.on-dark}`，类型 `{typography.button-md}`，高度 64px。
- 左侧：字标 logo。中间：一级导航（“个人”、“企业”、“公司”）。右侧：语言切换器 + “登录” + `{component.button-primary}`。

**`nav-bar`**（移动端）
- 相同高度 64px，中心导航折叠为汉堡图标。logo 保持在左侧，登录 CTA 保持在右侧。

**`sub-nav-pill`** — 二级导航标签
- 在深色区域内的水平行中设置胶囊形标签（例如“个人”、“企业”、“Premium”），`{component.sub-nav-pill}` 风格。

### 标志性组件

**`badge-tag`** — 中性标签
- 背景 `{colors.surface-soft}`，文字 `{colors.ink}`，类型 `{typography.caption}`，`rounded: {rounded.full}`，内边距 `4px 12px`。
- 特性卡片内嵌入行内标签。

**`badge-feature`** — 特性突出徽章
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，类型 `{typography.caption}`，`rounded: {rounded.full}`，内边距 `4px 12px`。
- “新”、“最受欢迎”徽章固定在计划卡片上。

**`footer`** — 全局页脚
- 背景 `{colors.canvas-dark}`，文字 `{colors.on-dark-mute}`，类型 `{typography.body-sm}`，`rounded: {rounded.none}`，内边距 `80px 24px`。
- 多列快捷链接网格位于版权及监管声明区块之上，两者之间以 `{colors.divider-soft}` 分隔。

## 设计建议与禁忌

> **中文导读**　应用到金融应用时，保持“暗场钴蓝紫金融风”的视觉层次。用于印刷新闻前，先复核信息密度与主操作的可见性。

### 做
- 在 `{colors.canvas-dark}`（叙事模式）与 `{colors.canvas-light}`（目录模式）之间切换完整条带。两种模式的节奏是核心。
- 使用 `{component.button-primary}`（白色胶囊形按钮置于深色背景）作为每个深色首屏主视觉中的主操作按钮。这是品牌的最强烈行动提示。
- 将 `{colors.primary}` 保留用于主打计划卡片和品牌标识——青色应像一种刻意的印记，而非一种色彩主题。
- 首屏标题使用 **Aeonik Pro 500** 字体，字重为 80–136px，描边为 `lineHeight: 1.0`，并采用较大的负字距。
- 正文、按钮标签、图注使用 **Inter** 字体——绝不能用 Aeonik Pro 替代正文字体。
- 所有按钮和胶囊形按钮使用 `{rounded.full}`；主打和计划卡片使用 `{rounded.lg}`（20px）；输入框使用 `{rounded.md}`（12px）。
- 在深色区域中完整填充展示产品图示——该资产即为该区域本身。
- 仅在产品图示和图标中使用宽版强调色系（`{colors.accent-teal}`、`{colors.accent-pink}`、`{colors.accent-light-green}` 等）。

### 不做
- 不要把强调色（`{colors.accent-teal}`、`{colors.accent-pink}` 等）用作按钮背景。它们仅存在于图示内部。
- 不使用接近黑色的画布。品牌是 `#000000`，而非 `#0a0a0a`。
- 不要在正文内容中将白色文字与青色紫搭配——`{colors.primary}` 仅用于主打计划卡片的背景，不适用于大量正文。
- 不在卡片上添加阴影效果。层级感由画布与背景亮度变化构成。
- 不引入第二个品牌色。青色紫是唯一的品牌印记。
- 不要将 Aeonik Pro `lineHeight` 在显示尺寸上松动超过 1.0，紧密堆叠具有结构性。
- 不要将正文 Inter 字重调整到 500。使用 400（默认）或 600（强调）——永远不要使用中间值。
- 不要将 `{colors.canvas-dark}` 与除 `{colors.surface-elevated}` 以外的更深暗色背景搭配。背景层级中仅包含两个深色层级。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 桌面 XL | ≥ 1440px | 4-列计划网格，全 bleed 产品 mockup 带，最大内容 1200。|
| 桌面 | 1280–1439px | 容器缩小；xl 侧边间距。|
| 平板大屏 | 1024–1279px | 计划网格 4-列；特性网格 3-列。|
| 平板 | 768–1023px | 计划网格 2-列；特性网格 2-列。|
| 大手机 | 426–767px | 计划网格 1-列；特性网格 1-列；导航折叠为汉堡菜单；首屏 `display-xxl` 紧贴至 64px。|
| 手机 | ≤ 425px | 所有网格 1-列；首屏紧贴至 48px；节区间距 `{spacing.section}` 折叠至 64px。|

### 触摸目标
- 所有按钮默认高度至少为 48px —— 舒适地超过 WCAG AAA (44px)。默认 `{component.button-primary}` 为 48px。
- `{component.text-input}` 高度为 56px —— 金融科技级可访问性。
- `{component.button-pill-sm}` (36px) 在移动端通过内边距调整提升至 44px。

### 压缩策略
- 一级导航在小于 1024px 时折叠为汉堡菜单；品牌标识和 `{component.button-primary}` 保持固定位置。
- 首屏 `{typography.display-xxl}` 紧贴：136px → 80px → 64px → 48px 沿断点层级变化。
- 计划网格从 4-列增至 2-列在 < 1024px 到 < 1 时增至 768px-列。
- 产品模组带在所有断点处保持全屏覆盖；素材向内裁剪而非留黑边。
- 二级导航胶囊按钮在 < 768px 时从包裹行转换为水平滚动轨道。

### 图片行为
- 手机和卡片的 Mockup 在 1.5× 和 2× 的 DPR 下提供；在 768px 以下，系统切换为更小的首屏裁剪。
- 产品摄影在每个断点处均保留其自身的氛围光照——无需响应式变体资产。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。大多数表面与`{colors.canvas-dark}`/`{colors.canvas-light}`配对使用`{rounded.full}`用于按钮，以及`{rounded.lg}`用于卡片。
2. 直接引用组件名称和令牌 (`{colors.primary}`, `{component.plan-card-featured}`, `{rounded.lg}`) — 不得 paraphrase。
3. 编辑后运行 `npx @google/design.md lint DESIGN.md`；孤立令牌警告将捕获未使用的条目。
4. 新增变体作为独立条目 (`-pressed`, `-featured`, `-disabled`) — 不要埋藏在正文之中。
5. 正文默认使用 `{typography.body-md}`（Inter 400，正向字距）；仅在强调时使用 `{typography.body-md-bold}`。
6. 保持 `{colors.primary}` 的稀缺性 — 若每个视口内出现多个钴紫元素，需考虑是否应降为 `{component.plan-card}`（`{colors.surface-elevated}`）。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- 仅对 `button-primary-pressed` 记录按下/激活的视觉状态；其他组件依赖聚焦环（浏览器默认）提供交互反馈。
- 登录态应用界面（交易、转账、账户设置）不在范围之内——仅公开营销画布被记录。
- 宽幅强调色板（`{colors.accent-teal}` 至 `{colors.accent-brown}`）来源于提取的令牌集合，但在不同市场和产品线中的具体使用存在差异；需按图示单独文档说明，而非作为系统按钮统一处理。
- 移动应用截图的艺术方向（手机边框、状态栏）属于产品摄影范畴，并未标准化为设计令牌。

## 设计词元原值

```yaml
---
version: alpha
name: Revolut-design-analysis
description: |
  Revolut's marketing surfaces pair a stark black canvas with the brand's
  cobalt-violet (`#494fdf`) and a wide accent palette of deep, fully-saturated
  product colours — teal, light-blue, deep pink, light-green, warning orange.
  The system reads as fintech-meets-product-brochure: oversized 80px–136px
  Aeonik Pro display headlines, generous whitespace, photography-led hero
  bands, and full-width product mockups (cards, phones, terminals) shown as
  hero objects inside near-black sections. Most surfaces are either black or
  off-white; pill-shaped buttons and rounded-12/20px content cards carry the
  consumer-financial-app feel without crossing into playful territory.

colors:
  primary: "#494fdf"
  primary-bright: "#4f55f1"
  primary-deep: "#3a40c4"
  on-primary: "#ffffff"
  ink: "#191c1f"
  body: "#1f2226"
  charcoal: "#3a3d40"
  mute: "#505a63"
  ash: "#5c5e60"
  stone: "#8d969e"
  faint: "#c9c9cd"
  on-dark: "#ffffff"
  on-dark-mute: "rgba(255,255,255,0.72)"
  canvas-light: "#ffffff"
  canvas-dark: "#000000"
  surface-soft: "#f4f4f4"
  surface-card: "#ffffff"
  surface-deep: "#0a0a0a"
  surface-elevated: "#16181a"
  hairline-light: "#e2e2e7"
  hairline-dark: "rgba(255,255,255,0.12)"
  hairline-strong: "#191c1f"
  divider-soft: "rgba(255,255,255,0.06)"
  accent-teal: "#00a87e"
  accent-blue-link: "#376cd5"
  accent-light-blue: "#007bc2"
  accent-light-green: "#428619"
  accent-green-text: "#006400"
  accent-yellow: "#b09000"
  accent-warning: "#ec7e00"
  accent-pink: "#e61e49"
  accent-danger: "#e23b4a"
  accent-deep-red: "#8b0000"
  accent-brown: "#936d62"
  link: "#376cd5"

typography:
  display-xxl:
    fontFamily: Aeonik Pro
    fontSize: 136px
    fontWeight: 500
    lineHeight: 1.0
    letterSpacing: -2.72px
  display-xl:
    fontFamily: Aeonik Pro
    fontSize: 80px
    fontWeight: 500
    lineHeight: 1.0
    letterSpacing: -0.8px
  display-lg:
    fontFamily: Aeonik Pro
    fontSize: 48px
    fontWeight: 500
    lineHeight: 1.21
    letterSpacing: -0.48px
  display-md:
    fontFamily: Aeonik Pro
    fontSize: 40px
    fontWeight: 500
    lineHeight: 1.2
    letterSpacing: -0.4px
  heading-lg:
    fontFamily: Aeonik Pro
    fontSize: 32px
    fontWeight: 500
    lineHeight: 1.19
    letterSpacing: -0.32px
  heading-md:
    fontFamily: Aeonik Pro
    fontSize: 24px
    fontWeight: 500
    lineHeight: 1.33
    letterSpacing: 0
  heading-sm:
    fontFamily: Aeonik Pro
    fontSize: 20px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.56
    letterSpacing: -0.09px
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0.24px
  body-md-bold:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.5
    letterSpacing: 0.16px
  body-sm:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
  button-lg:
    fontFamily: Aeonik Pro
    fontSize: 20px
    fontWeight: 500
    lineHeight: 1.4
  button-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.5
    letterSpacing: 0.24px
  button-sm:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.43
  caption:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.4
  link-emph:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.5
    letterSpacing: 0.24px

rounded:
  none: 0px
  sm: 8px
  md: 12px
  lg: 20px
  xl: 28px
  full: 9999px

spacing:
  xxs: 4px
  xs: 6px
  sm: 8px
  md: 14px
  lg: 16px
  xl: 24px
  xxl: 32px
  xxxl: 48px
  block: 80px
  section: 88px
  band: 120px

components:
  button-primary:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.canvas-dark}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 14px 28px
    height: 48px
  button-primary-pressed:
    backgroundColor: "{colors.faint}"
    textColor: "{colors.canvas-dark}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
  button-dark:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 14px 28px
    height: 48px
  button-soft:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 14px 28px
    height: 48px
  button-outline-light:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 13px 27px
    height: 48px
  button-outline-dark:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 13px 27px
    height: 48px
  button-pill-sm:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.button-sm}"
    rounded: "{rounded.full}"
    padding: 8px 16px
    height: 36px
  text-input:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 14px 16px
    height: 56px
  hero-band-dark:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-xxl}"
    rounded: "{rounded.none}"
    padding: 88px 24px
  hero-band-photo:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-xl}"
    rounded: "{rounded.none}"
    padding: 0
  feature-card-light:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  feature-card-dark:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  plan-card:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  plan-card-featured:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  product-mockup:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.xl}"
    padding: 48px
  download-tile:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
    padding: 12px 20px
    height: 56px
  badge-tag:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    rounded: "{rounded.full}"
    padding: 4px 12px
  badge-feature:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption}"
    rounded: "{rounded.full}"
    padding: 4px 12px
  nav-bar:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-md}"
    rounded: "{rounded.none}"
    height: 64px
  sub-nav-pill:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-sm}"
    rounded: "{rounded.full}"
    padding: 8px 16px
  footer:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark-mute}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"
    padding: 80px 24px
---
```
