# Vodafone · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　高饱和红色和重字标题快速建立层次。套餐用白色面板呈现，费用和用量并排。

万维电信是全球领先的电信超级品牌，其官网界面完美呈现了这一品牌气质：采用极具首屏感的摄影大片，偶尔会裁剪得极为紧密，仅露出一条视线和一只手握着手机的细节，顶部悬浮着一个巨大的全大写标题，使用品牌专属的重型字重字体。页面看起来更像是一则宣传海报，而非企业官网，随后转为更平和的内容节奏，以轻色背景的图文卡片为主，再通过一个红色标记（标志性的引号Logo）引导视线聚焦到品牌的核心位置。没有其他强调色与之竞争——整个装饰色系仅为`{colors.primary}` 万维电信红、近黑色`{colors.ink}`，以及周围白色和灰度中性色。

类型是第二重要的视觉表达。沃达丰的定制无衬线字体（提取为 `Vodafone`）在首屏标题中以异常厚重的字重 800 全部使用大写呈现（字号 `{typography.display-hero}` 144 px，字高 `{typography.display-xxl}` 126 px），后续的子标题则采用较轻的字重 300。正文文字保持同一字体族，字重为 400，字距中性。显示字重 800 与显示字重 300 之间的对比，正是该品牌的排版叙事：先是一声呐喊，再是平静的陈述。

每个交互式操作按钮均呈现为饱满圆润的胶囊形（`{rounded.pill-lg}` 60 px）——沃达丰多年来在营销界面中从未使用过方形按钮，该品牌的胶囊形尺寸层级从 32 px（徽章胶囊）到 60 px（操作按钮胶囊）再到 9999 px（图标圆形容器）逐步递进。卡片的圆角保持更柔和，为 `{rounded.card}` 6 px。

**关键特性：**
- 单一主操作按钮颜色`{colors.primary}`（`#e60000`）——沃达丰红。主按钮为填充胶囊，次级按钮为胶囊边框。无第三种按钮变体。
- 极大粗体的全大写显示字重 800（`{typography.display-hero}` 及同族）是品牌的标志性设计。300 字重的标题同族（`{typography.display-lg}` / `{typography.display-md}`）用于处理更平和的次要场景。
- `speechmark-logo-orb` —— 一个红色方形，内嵌沃达丰的引号图标 —— 是唯一一个非操作按钮的装饰性铬色元素。它锚定每页内容的视觉中心。
- 所有交互元素的胶囊形几何结构 —— 按钮为 `{rounded.pill-lg}` 60 px，内联徽章为 `{rounded.pill-md}` 32 px。卡片的铬色圆角保持在 `{rounded.card}` 6 px。
- 采用双层页面节奏 —— `{colors.ink}` 深色主视觉 / `{colors.canvas}` 浅色内容区域。不使用中段灰色；品牌通过界面对比度而非柔和中性色来实现层级感。
- 新闻摄影（真实人物、真实城市、真实布线）是唯一的统一装饰系统——不使用插画，不使用氛围渐变。

## 配色

> **中文导读**　先看主色 `#e60000`，再对照以下色值在背景、文字和操作中的分工。`primary`（#e60000）、`on-primary`（#ffffff）、`ink`（#25282b）、`body`（#7e7e7e）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#e60000` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `ink` | `#25282b` | `文字与图形` |
| `body` | `#7e7e7e` | `正文` |
| `mute` | `#bebebe` | `专用色，参照下文` |
| `canvas` | `#ffffff` | `画布` |
| `canvas-soft` | `#f2f2f2` | `画布` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |

### 品牌与强调色
- **Vodafone Red** (`{colors.primary}` — `#e60000`): 唯一的品牌强调色。每一个主操作按钮胶囊、每一个引号标志、每一个转化目标。电信领域最具标志性的红色——永不去饱和，永不用于正文填充（仅用于高注意力表面）。

### 界面底色
- **Canvas** (`{colors.canvas}` — `#ffffff`): 默认的浅色内容背景。
- **Canvas Soft** (`{colors.canvas-soft}` — `#f2f2f2`): 接近白色的色调，用于徽章芯片背景。
- **Ink** (`{colors.ink}` — `#25282b`): 品牌的近黑色底面——用于首屏主视觉、导航栏背景和页脚填充。在浅色背景上也作为主文本颜色。

### 文字
- **Ink** (`{colors.ink}` — `#25282b`): 浅色背景上的所有标题和正文段落。
- **Body** (`{colors.body}` — `#7e7e7e`): 浅色背景上的次要正文文本——副标题、元数据、辅助说明。
- **Mute** (`{colors.mute}` — `#bebebe`): 最低优先级的文本颜色——占位文本、低显眼度的页脚链接。
- **On Dark** (`{colors.on-dark}` — `#ffffff`): 所有在 `{colors.ink}` 背景上的文本（首屏、页脚、导航）。

### 语义色
品牌未建立独立的语义色系。主红色在需要时也作为验证或破坏性提示使用；成功或警告状态仅用于产品内部场景，不属于已文档化的营销系统。

## 字体排版

> **中文导读**　标题样张使用 `Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif`，字号 `144px`，字重 `800`，行高 `114px`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-hero` | `Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif` | `144px` | `800` | `114px` | `-1px` |
| `display-xxl` | `Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif` | `126px` | `800` | `113px` | `-1px` |
| `display-xl` | `Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif` | `90px` | `800` | `84px` | `未指定` |
| `display-lg` | `Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif` | `48px` | `300` | `52px` | `未指定` |
| `display-md` | `Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif` | `40px` | `300` | `44px` | `未指定` |
| `display-sm` | `Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif` | `32px` | `700` | `40px` | `未指定` |
| `display-xs` | `Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif` | `24px` | `700` | `24px` | `未指定` |
| `eyebrow-uppercase` | `Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif` | `16px` | `800` | `24px` | `未指定` |
| `body-lg` | `Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif` | `22px` | `400` | `24px` | `未指定` |
| `body-md` | `Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif` | `18px` | `400` | `28px` | `未指定` |
| `body-md-strong` | `Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif` | `18px` | `600` | `28px` | `未指定` |
| `body-sm` | `Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif` | `16px` | `400` | `20px` | `未指定` |
| `body-sm-strong` | `Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif` | `16px` | `700` | `22px` | `未指定` |
| `caption` | `Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif` | `14px` | `400` | `16px` | `未指定` |
| `caption-strong` | `Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif` | `14px` | `700` | `21px` | `未指定` |
| `caption-uppercase` | `Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif` | `12px` | `600` | `16px` | `0.5691px` |
| `button-md` | `Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif` | `18px` | `400` | `28px` | `未指定` |

### 字体族
整个系统仅使用一套定制字体：**Vodafone**，品牌自研的无衬线显示字体。该字体涵盖字重 300（细）、400（常规）、600、700 和 800——系统中所有角色均从中取色。无配套的等宽字体；技术标签（在营销界面中较少出现）在较小字号下沿用相同字体。

icomoon 字体加载了专有字形，但不作为排版角色呈现。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-hero}` | 144px | 800 | 114px | -1px | 首屏模板（`"STAY CONNECTED"`）——大写，超紧凑字距，品牌专属尺寸。|
| `{typography.display-xxl}` | 126px | 800 | 113px | -1px | 首屏主视觉稍小的变体。|
| `{typography.display-xl}` | 90px | 800 | 84px | 0 | 中等大小的首屏主视觉。|
| `{typography.display-lg}` | 48px | 300 | 52px | 0 | 较轻字重的章节标题副显示。|
| `{typography.display-md}` | 40px | 300 | 44px | 0 | 副章节显示。|
| `{typography.display-sm}` | 32px | 700 | 40px | 0 | 卡片标题、故事卡片标题。|
| `{typography.display-xs}` | 24px | 700 | 24px | 0 | 行内显示的小标题。|
| `{typography.eyebrow-uppercase}` | 16px | 800 | 24px | 0 | 大小标题上方的全大写眉标。|
| `{typography.body-lg}` | 22px | 400 | 24px | 0 | 引导段落正文。|
| `{typography.body-md}` | 18px | 400 | 28px | 0 | 默认段落正文。|
| `{typography.body-md-strong}` | 18px | 600 | 28px | 0 | 加粗的行内正文。|
| `{typography.body-sm}` | 16px | 400 | 20px | 0 | 次级正文。|
| `{typography.body-sm-strong}` | 16px | 700 | 22px | 0 | 加粗的短正文。|
| `{typography.caption}` | 14px | 400 | 16px | 0 | 标题字、细小印刷。|
| `{typography.caption-strong}` | 14px | 700 | 21px | 0 | 加粗标题字、徽章标签。|
| `{typography.caption-uppercase}` | 12px | 600 | 16px | 0.57px | 大写元数据，页脚眉饰。|
| `{typography.button-md}` | 18px | 400 | 28px | 0 | 默认按钮标签。|

### 排版原则
- **字重 800 + 大写 = 首屏主视觉声音。** 这正是品牌看起来像广告牌而非技术网站的原因。
- **字重 300 = 较平静的次要字体。** 在 40 – 48 px 范围内用于次级显示；始终不低于 24 px 以保证可读性。
- **全系列采用单字体体系。** 品牌在字体系统中从不混合衬线体或等宽字体。一致性是平静的体现。
- **字距在显示尺寸下保持紧凑。** `-1px` 在 144 px 处是品牌的标准设定；恢复为中性字距会削弱 stencil 风格。

### 关于字体替代方案
Vodafone 显示无衬线字体为自有产权。开源替代方案：
- **显示无衬线字体** — *Inter* 字重 800 在首屏规模下，搭配 `letter-spacing: -1px` 是最接近的免费替代方案。*Geist* 字重 700–800 是第二佳选择。
- **更轻的显示字重 (300)** — *Inter* 字重 300 在 48 px 的显示尺寸下仍保持良好的行高。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（2px）、`xs`（4px）、`sm`（8px）、`md`（12px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `2px` |
| `xs` | `4px` |
| `sm` | `8px` |
| `md` | `12px` |
| `lg` | `16px` |
| `xl` | `20px` |
| `2xl` | `24px` |
| `3xl` | `32px` |

### 间距系统
- **基单位：4 px（主要为 4 的倍数；少数 5/7 px 出现在图标内边距补偿中）。**
- **设计单元**: `{spacing.xxs}` 2 px · `{spacing.xs}` 4 px · `{spacing.sm}` 8 px · `{spacing.md}` 12 px · `{spacing.lg}` 16 px · `{spacing.xl}` 20 px · `{spacing.2xl}` 24 px · `{spacing.3xl}` 32 px。
- **Section padding**: hero bands 和 content bands 使用 `{spacing.3xl}` 32 px 栏间距；hero 内部的垂直间距为流体（填满带宽）。
- **Card interior padding**: story cards 在图像和标题周围使用 `{spacing.lg}` 16 px。
- **Inline gap**: button rows 和 chip rows 在兄弟元素之间使用 `{spacing.md}` 12 px。

### 网格与容器
- Marketing content 使用一个宽容器（在桌面端几乎边缘到边缘，带有 `{spacing.3xl}` 栏间距，移动端缩小）。
- Story-card grids：在桌面端为 2-up，移动端为 1-up。
- Hero photography 填充视口；标题叠加在左上角。

### 空白空间设计哲学
hero 的巨大显示标题占据页面顶部全部空间；下方留白充足，以便第二部分内容呼吸。在内容卡片内部，标题和正文紧贴（间距 `{spacing.sm}` 8 px），然后在下一张卡片前留出更宽的间距（`{spacing.3xl}`），底部带宽为深色且密集。

### 响应式策略

#### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| Mobile | < 600px | Hero display 缩小至 ~64 px；story-card grid 缩减为 1-up；nav 收缩为汉堡菜单。 |
| Tablet | 600–1023px | story-card grid 为 2-up；display headlines 缩小至 90 – 110 px。 |
| 桌面端 | 1024–1399px | 首屏主标题显示在 126 – 144 px；2 及以上为故事网格布局。|
| 超宽屏 | ≥ 1400px | 容器高度限制在约 1400 px；色彩条始终保持边缘对齐。|

#### 触摸目标
`button-primary` 胶囊形按钮的高度约为 ~52 px（12 px 垂直内边距 + 28 px 行高）。所有按钮在每个断点下均满足 WCAG AAA 标准。

#### 压缩策略
- **导航**: 在桌面端显示为完整的链接行。在移动端折叠为汉堡菜单；菜单以深色覆盖层形式打开，链接列表垂直堆叠。
- **首屏主视觉**: 巨大的显示标题流畅缩放。在移动端，摄影裁剪仅聚焦于人物面部。
- **故事卡片网格**：2 到 1 列在上述断点处。
- **Speechmark Logo Orb**：相对于周围内容保持一致的大小；绝不缩小至 ~48 px 以下。

#### 图片行为
- **首屏摄影**：在桌面端为全屏 16:9 或 4:3 景别；在移动端则采用更紧凑的裁剪。
- **故事卡片缩略图**：16:9 景别，嵌入 `{rounded.card}` 6 px 的边框内。
- **Speechmark Orb**：始终渲染为红色 SVG 引号图标，绝不替换。
- **logo栏（如果在合作伙伴页面存在）**：单色SVG，高度一致。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 等级 0 — 平面 | 无阴影，无边框。| 大多数卡片和面板的默认状态 — 表面对比度承担层级感的作用。|
| 等级 1 — 轻边线 | 1 px 实线 `{colors.ink}` 边框。| 表单输入项，页脚列之间的间距 `divider-on-dark`。|
| 等级 2 — 深色背景边框 | 1 px 实线 `{colors.on-dark}` 边框应用于 `{colors.ink}` 背景表面。| 位于深色首屏带上的轮廓按钮。|

品牌不使用软阴影；深度来自 `{colors.ink}` 与 `{colors.canvas}` 带之间的极性反转。

### 装饰性深度
- **专题摄影**：首屏图片（真人肖像或环境拍摄）是品牌唯一的氛围效果。
- **语标标志 orb 作为视觉锚点**：红色 orb 容纳引号图标，作为整体平面内容节奏中的单一焦点深度点。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（1px）、`sm`（6px）、`card`（6px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `1px` |
| `sm` | `6px` |
| `card` | `6px` |
| `pill-md` | `32px` |
| `pill-lg` | `60px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 全屏覆盖的首屏带、页脚、横幅条。|
| `{rounded.xs}` | 1px | 最紧凑的行内指示器（极少使用）。|
| `{rounded.sm}` | 6px | 品牌标准内容圆角 — 应用于图片和输入框。|
| `{rounded.card}` | 6px | 卡片边框和图片框架（等同于 `sm`）。|
| `{rounded.pill-md}` | 32px | 标签 / 状态芯片胶囊形。|
| `{rounded.pill-lg}` | 60px | 品牌标志性 CTA 胶囊 — 所有主按钮和次级按钮。|
| `{rounded.full}` | 9999px | 圆形图标容器（例如：视频播放/暂停）。|

### 摄影几何
- 首屏人物图：边缘到边缘 16:9 或 4:3，无内部边框。
- 故事卡片缩略图：16:9 横向图，置于 `{rounded.card}` 边框内。
- 语音标记logo圆：正方形，`{rounded.sm}` 角（视觉上为倾斜的正方形标记；SVG标记本身填充整个圆）。

## 组件与状态

> **中文导读**　以 `nav-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“比较通信套餐”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `nav-bar` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 排版 {typography.body-sm} · 内边距 {spacing.lg} {spacing.3xl}` |
| `nav-link` | `文字色 {colors.on-dark} · 排版 {typography.body-sm}` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 边框色 {colors.primary} · 排版 {typography.button-md} · 圆角 {rounded.pill-lg} · 内边距 {spacing.md} {spacing.2xl}` |
| `button-outline-red` | `背景色 {colors.canvas} · 文字色 {colors.primary} · 边框色 {colors.primary} · 排版 {typography.button-md} · 圆角 {rounded.pill-lg} · 内边距 {spacing.md} {spacing.2xl}` |
| `button-outline-dark` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.pill-lg} · 内边距 {spacing.md} {spacing.2xl}` |
| `button-icon-circular` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.canvas} · 圆角 {rounded.full}` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.sm} · 内边距 {spacing.md} {spacing.lg}` |
| `badge-chip` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.caption-strong} · 圆角 {rounded.pill-md} · 内边距 {spacing.xs} {spacing.md}` |
| `card-content` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.card} · 内边距 {spacing.lg}` |
| `card-hero` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-sm} · 圆角 {rounded.card} · 内边距 {spacing.lg}` |
| `hero-band-dark` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 排版 {typography.display-hero} · 内边距 {spacing.3xl} {spacing.3xl}` |
| `hero-band-red` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.display-xl} · 内边距 {spacing.3xl} {spacing.3xl}` |
| `content-band-light` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-md} · 内边距 {spacing.3xl} {spacing.3xl}` |
| `speechmark-logo-orb` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 圆角 {rounded.sm}` |
| `divider-on-dark` | `边框色 {colors.on-dark}` |
| `footer` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 排版 {typography.body-sm} · 内边距 {spacing.3xl} {spacing.3xl}` |
| `ex-pricing-tier` | `description Default tier card. Mirrors card-content chrome with canvas-soft surface and a hairline border. · 背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 边框色 {colors.mute} · 圆角 {rounded.card} · 内边距 {spacing.lg}` |
| `ex-pricing-tier-featured` | `description Featured tier — polarity-flipped to ink with white text and white pill CTA inside. · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.card} · 内边距 {spacing.lg}` |
| `ex-product-selector` | `description Tariff-tier picker — repurposed as the brand's plan selector with badge-chip chips inside the frame. · 背景色 {colors.canvas-soft} · 圆角 {rounded.card} · 内边距 {spacing.lg}` |
| `ex-cart-drawer` | `description Subscription summary — line items per tariff add-on, light hairline dividers. · 背景色 {colors.canvas} · 圆角 {rounded.card} · 内边距 {spacing.lg} · item-divider {colors.mute}` |
| `ex-app-shell-row` | `description Sidebar nav row. Active state uses brand primary as a left-edge indicator bar. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.sm} · 内边距 {spacing.md} {spacing.lg}` |
| `ex-data-table-cell` | `description Default data-table cell chrome. Header uses caption-uppercase mono-style eyebrow; body uses body-sm. · headerBackground {colors.canvas-soft} · 表头排版 {typography.caption-uppercase} · 正文排版 {typography.body-sm} · cellPadding {spacing.md} {spacing.lg} · rowBorder {colors.mute}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Mirrors card-content chrome with text-input primitives inside. · 背景色 {colors.canvas-soft} · 圆角 {rounded.card} · 内边距 {spacing.lg}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as card-content; brand uses scrim, not card shadow. · 背景色 {colors.canvas} · 圆角 {rounded.card} · 内边距 {spacing.lg}` |
| `ex-empty-state-card` | `description Empty-state illustration frame on canvas-soft with generous interior padding. · 背景色 {colors.canvas-soft} · 圆角 {rounded.card} · 内边距 {spacing.3xl} · 图注排版 {typography.body-md}` |
| `ex-toast` | `description Toast notification surface — card-content shape with caption-strong body. · 背景色 {colors.canvas} · 圆角 {rounded.sm} · 内边距 {spacing.md} {spacing.lg} · 排版 {typography.body-sm}` |

### 按钮

**`button-primary`** — 红色胶囊CTA，品牌的核心转化目标。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，1 px 实线 `{colors.primary}` 边框，标签设置在 `{typography.button-md}`，内边距 `{spacing.md} {spacing.2xl}`，形状 `{rounded.pill-lg}` 60 px。

**`button-outline-red`** — 次级胶囊按钮，红色文字在白色背景上，红色边框。
- 背景 `{colors.canvas}`，文字 `{colors.primary}`，1 px 实线 `{colors.primary}` 边框，标签、内边距、形状与 `button-primary` 相同。

**`button-outline-dark`** — 三级胶囊按钮，深色文字在白色背景上，深色边框。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线 `{colors.ink}` 边框，标签、内边距、形状相同。

**`button-icon-circular`** — 圆形白色图标按钮（视频播放/暂停/箭头）
- 背景 `{colors.canvas}`，墨色图标，1 px 实线 `{colors.canvas}` 边框（实际无边框），形状 `{rounded.full}`

### 卡片与容器

**`card-content`** — 默认故事卡片的边框样式
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.lg}`，形状 `{rounded.card}` 6 px。顶部包含一个 16:9 封面图 + 标题 + 正文

**`card-hero`** — 略大一些的卡片变体，用于作为首条故事
- 与 `card-content` 相同的 Chrome，但标题缩放至 `{typography.display-sm}`。

### 输入与表单

**`text-input`** — 标准文本输入框。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线 `{colors.ink}` 边框，正文在 `{typography.body-sm}`，内边距 `{spacing.md} {spacing.lg}`，形状 `{rounded.sm}` 6 px。

### 导航

**`nav-bar`** — 黑色顶部导航栏，固定在页面顶部。
- 背景 `{colors.ink}`，文字 `{colors.on-dark}`，内边距 `{spacing.lg} {spacing.3xl}`。布局：logo 左侧，链接行右侧包含登录/搜索操作。

**`nav-link`** — 位于 `nav-bar` 内的链接项。
- 文字 `{colors.on-dark}`，使用 `{typography.body-sm}` 字体。

**`footer`** — 黑色底部栏。
- 背景 `{colors.ink}`，文字 `{colors.on-dark}`，内边距 `{spacing.3xl} {spacing.3xl}`。正文使用 `{typography.body-sm}`；列标题使用 `{typography.caption-uppercase}`。

### 标志性组件

**`hero-band-dark`** — 深海军蓝/墨色首屏带，用于展示大型标题。
- 背景 `{colors.ink}`，叠加全屏编辑摄影图层，透明度降低；文字 `{colors.on-dark}`；内边距 `{spacing.3xl} {spacing.3xl}`。标题使用 `{typography.display-hero}`（大写，字重 800）。

**`hero-band-red`** — 用于标志性活动的罕见全屏红色首屏。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，内边距 `{spacing.3xl} {spacing.3xl}`。标题使用 `{typography.display-xl}`。

**`content-band-light`** — 每个首屏后跟随的白色内容区域。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.3xl} {spacing.3xl}`。小节标题使用 `{typography.display-md}` 或 `{typography.display-lg}`（字重 300）。

**`speechmark-logo-orb`** — 带有 Vodafone 引号图标的小红方块。品牌的视觉锚点。
- 背景 `{colors.primary}`，白色图标矢量，形状 `{rounded.sm}`。作为内容区块之间的视觉焦点，通常位于长页面的中心区域。

**`badge-chip`** — 故事卡片内用于分类标签的行内元数据胶囊。
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，标签在 `{typography.caption-strong}`，内边距 `{spacing.xs} {spacing.md}`，形状 `{rounded.pill-md}` 32 px。

**`divider-on-dark`** — 在深色背景上用于分隔各部分/列的 1 px 裂缝线。
- 1 px 实线 `{colors.on-dark}`（通常在组件层级以 25 % 透明度呈现）。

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

> **中文导读**　应用到通信套餐时，保持“高饱和红重字标题”的视觉层次。用于低干扰写作前，先复核信息密度与主操作的可见性。

### 做
- 保留 `{colors.primary}` Vodafone 红色用于主操作按钮和 `speechmark-logo-orb`。每个转化目标均使用红色胶囊。
- 将首屏标题设置为 `{typography.display-hero}` 字重 800 大写，字距紧凑 `-1px`。那种模板感正是品牌语调。
- 所有交互胶囊均使用 `{rounded.pill-lg}` 60 px。品牌从未在主操作按钮上使用方形角。
- 页面界面在 `{colors.ink}` 深色首屏 → `{colors.canvas}` 浅色内容 → `{colors.ink}` 页脚之间循环。界面对比度是深度提示。
- 将编辑类人物摄影与大面积标题叠加结合 —— 这种组合就是品牌的标志性特征。
- 将引号标志 logo 轮廓以与周围内容一致的尺寸呈现 —— 它是每页品牌的核心重心。

### 不做
- 不引入第二种强调色。品牌仅使用红色、墨色和灰度色。
- 不在首屏视觉中使用句子式大小标题。首屏展示必须为全大写字重 800。
- 不将主操作按钮设计为方形矩形。60 px 的胶囊形按钮是不可更改的。
- 不在卡片上添加柔和的阴影效果。品牌依赖于底色对比，而非阴影。
- 不用文字标志或其它形状替代引号标志的球形图标。球形图标是标志性元素。
- 不将字重 800 的显示字体与字距 0 在 144 px 处搭配——`-1px` 字距是品牌调校的一部分。

## 设计词元原值

```yaml
---
version: alpha
name: Vodafone-Inspired-design-analysis
description: An inspired interpretation of Vodafone's design language — a telecom super-brand whose web surface alternates between editorial photography hero bands with massive uppercase display headlines and clean white content bands, anchored by the company's signature scarlet red CTA and the proprietary Vodafone display sans set at impossibly heavy 800 weight.

colors:
  primary: "#e60000"
  on-primary: "#ffffff"
  ink: "#25282b"
  body: "#7e7e7e"
  mute: "#bebebe"
  canvas: "#ffffff"
  canvas-soft: "#f2f2f2"
  on-dark: "#ffffff"

typography:
  display-hero:
    fontFamily: Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif
    fontSize: 144px
    fontWeight: 800
    lineHeight: 114px
    letterSpacing: -1px
  display-xxl:
    fontFamily: Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif
    fontSize: 126px
    fontWeight: 800
    lineHeight: 113px
    letterSpacing: -1px
  display-xl:
    fontFamily: Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif
    fontSize: 90px
    fontWeight: 800
    lineHeight: 84px
  display-lg:
    fontFamily: Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif
    fontSize: 48px
    fontWeight: 300
    lineHeight: 52px
  display-md:
    fontFamily: Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif
    fontSize: 40px
    fontWeight: 300
    lineHeight: 44px
  display-sm:
    fontFamily: Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif
    fontSize: 32px
    fontWeight: 700
    lineHeight: 40px
  display-xs:
    fontFamily: Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif
    fontSize: 24px
    fontWeight: 700
    lineHeight: 24px
  eyebrow-uppercase:
    fontFamily: Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif
    fontSize: 16px
    fontWeight: 800
    lineHeight: 24px
  body-lg:
    fontFamily: Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif
    fontSize: 22px
    fontWeight: 400
    lineHeight: 24px
  body-md:
    fontFamily: Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28px
  body-md-strong:
    fontFamily: Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif
    fontSize: 18px
    fontWeight: 600
    lineHeight: 28px
  body-sm:
    fontFamily: Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20px
  body-sm-strong:
    fontFamily: Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif
    fontSize: 16px
    fontWeight: 700
    lineHeight: 22px
  caption:
    fontFamily: Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif
    fontSize: 14px
    fontWeight: 400
    lineHeight: 16px
  caption-strong:
    fontFamily: Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif
    fontSize: 14px
    fontWeight: 700
    lineHeight: 21px
  caption-uppercase:
    fontFamily: Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif
    fontSize: 12px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: 0.5691px
  button-md:
    fontFamily: Vodafone, Vodafone Rg, Helvetica Neue, Arial, sans-serif
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28px

rounded:
  none: 0px
  xs: 1px
  sm: 6px
  card: 6px
  pill-md: 32px
  pill-lg: 60px
  full: 9999px

spacing:
  xxs: 2px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 20px
  2xl: 24px
  3xl: 32px

components:
  nav-bar:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm}"
    padding: "{spacing.lg} {spacing.3xl}"
  nav-link:
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    borderColor: "{colors.primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.pill-lg}"
    padding: "{spacing.md} {spacing.2xl}"
  button-outline-red:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    borderColor: "{colors.primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.pill-lg}"
    padding: "{spacing.md} {spacing.2xl}"
  button-outline-dark:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.pill-lg}"
    padding: "{spacing.md} {spacing.2xl}"
  button-icon-circular:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.canvas}"
    rounded: "{rounded.full}"
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md} {spacing.lg}"
  badge-chip:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.caption-strong}"
    rounded: "{rounded.pill-md}"
    padding: "{spacing.xs} {spacing.md}"
  card-content:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.card}"
    padding: "{spacing.lg}"
  card-hero:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-sm}"
    rounded: "{rounded.card}"
    padding: "{spacing.lg}"
  hero-band-dark:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-hero}"
    padding: "{spacing.3xl} {spacing.3xl}"
  hero-band-red:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.display-xl}"
    padding: "{spacing.3xl} {spacing.3xl}"
  content-band-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-md}"
    padding: "{spacing.3xl} {spacing.3xl}"
  speechmark-logo-orb:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.sm}"
  divider-on-dark:
    borderColor: "{colors.on-dark}"
  footer:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm}"
    padding: "{spacing.3xl} {spacing.3xl}"

  # ─── Examples (illustrative) — auto-derived; resolve any TO_FILL markers below ───
  ex-pricing-tier:
    description: "Default tier card. Mirrors card-content chrome with canvas-soft surface and a hairline border."
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    borderColor: "{colors.mute}"
    rounded: "{rounded.card}"
    padding: "{spacing.lg}"
  ex-pricing-tier-featured:
    description: "Featured tier — polarity-flipped to ink with white text and white pill CTA inside."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.card}"
    padding: "{spacing.lg}"
  ex-product-selector:
    description: "Tariff-tier picker — repurposed as the brand's plan selector with badge-chip chips inside the frame."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.card}"
    padding: "{spacing.lg}"
  ex-cart-drawer:
    description: "Subscription summary — line items per tariff add-on, light hairline dividers."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.card}"
    padding: "{spacing.lg}"
    item-divider: "{colors.mute}"
  ex-app-shell-row:
    description: "Sidebar nav row. Active state uses brand primary as a left-edge indicator bar."
    backgroundColor: "{colors.canvas}"
    activeIndicator: "{colors.primary}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md} {spacing.lg}"
  ex-data-table-cell:
    description: "Default data-table cell chrome. Header uses caption-uppercase mono-style eyebrow; body uses body-sm."
    headerBackground: "{colors.canvas-soft}"
    headerTypography: "{typography.caption-uppercase}"
    bodyTypography: "{typography.body-sm}"
    cellPadding: "{spacing.md} {spacing.lg}"
    rowBorder: "{colors.mute}"
  ex-auth-form-card:
    description: "Sign-in / sign-up card. Mirrors card-content chrome with text-input primitives inside."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.card}"
    padding: "{spacing.lg}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as card-content; brand uses scrim, not card shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.card}"
    padding: "{spacing.lg}"
  ex-empty-state-card:
    description: "Empty-state illustration frame on canvas-soft with generous interior padding."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.card}"
    padding: "{spacing.3xl}"
    captionTypography: "{typography.body-md}"
  ex-toast:
    description: "Toast notification surface — card-content shape with caption-strong body."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md} {spacing.lg}"
    typography: "{typography.body-sm}"

---
```
