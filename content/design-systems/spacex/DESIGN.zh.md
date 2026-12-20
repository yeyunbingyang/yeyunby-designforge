# SpaceX · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　白色大标题叠在深色任务摄影上。时间轴用简短节点和细边线标示任务进程。

Spasex 的设计语言是一种否定练习：纯黑色画布，白色显示文字采用紧密的垂直字距和大写，全幅摄影或自动播放的火箭发射视频作为唯一的金属质感元素。除黑白之外，没有品牌色；没有装饰性图形；营销页面上没有卡片网格或价格表。每个主视觉都是一张完整的视口照片或视频，搭配一个全大写标题 `{typography.display-xxl}`（80px D-DIN-Bold），以及一个无描边的胶囊型 CTA。整体构图更接近电影标题卡，而非 SaaS 产品落地页。

品牌的深度源于摄影。火星地貌、火箭尾焰、夕阳下发射台上的 F9 发射器——这些构成了设计系统。文字以高透明度叠加其上，无遮罩，无渐变层；照片经过调色，使文字能够干净落地。当文字需要背景时，它置于 `{colors.canvas-night-soft}`（几乎抬升的深黑色）上，搭配 1px 的细线描边，使用 `{colors.hairline-on-dark}` 字体。

字体层级在**D-DIN-Bold**用于展示层级（大写，字距紧凑，视觉收敛感），以及**D-DIN**常规字体用于正文和按钮标签。没有第三个字体族——即使在店铺页面上，价格也仅使用相同的两种字型。展示尺寸在垂直行距上异常紧凑（0.95–1.25），在水平字距上异常松散（1.6px 正值 80px）——品牌呈现出工程化而非设计感。

**关键特性：**
- 单一画布：营销场景使用纯 `{colors.canvas-night}` (`#000000`)；`{colors.canvas-light}` 仅在店铺页面出现。
- 展示层级采用大写 D-DIN-Bold，带有正向水平字距（1.6px 在 80px）——这是品牌的字体标志性特征。
- 全幅摄影或自动播放视频作为主要装饰元素；文字直接置于图像之上，无遮罩层。
- 每个板块仅一个无填充的胶囊形 CTA，半径为 `{rounded.pill}` 32px —— 从未填充，也从未使用强调色。
- 全大写标题微文本（`{typography.micro-cap}` 和 `{typography.button-cap}`），带有正向 0.96–1.17px 字距——每个 chrome 元素均以大写形式突出。
- 固定顶部导航层叠在摄影图像上——无不透明背景，仅为图像上的白色文字。
- 0.95 行高应用于 80px 展示尺寸——垂直压缩是工程美学的体现。

## 配色

> **中文导读**　先看主色 `#000000`，再对照以下色值在背景、文字和操作中的分工。`primary`（#000000）、`ink`（#000000）、`on-primary`（#ffffff）、`on-primary-mute`（#f0f0fa）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#000000` | `主要操作` |
| `ink` | `#000000` | `文字与图形` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `on-primary-mute` | `#f0f0fa` | `对应背景上的前景色` |
| `canvas-night` | `#000000` | `画布` |
| `canvas-night-soft` | `#0a0a0a` | `画布` |
| `canvas-light` | `#ffffff` | `画布` |
| `canvas-cool` | `#f0f0fa` | `画布` |
| `hairline-on-dark` | `#3a3a3f` | `细边线` |
| `hairline-on-light` | `#e0e0e8` | `细边线` |
| `link-on-dark` | `#ffffff` | `链接` |
| `link-blue-fallback` | `#0000ee` | `链接` |
| `ink-mute` | `#5a5a5f` | `文字与图形` |

> **源页面：** 首页 (`/`)，`/shop`，`/vehicles/starship`，`/humanspaceflight/overview`，`/mission`。

### 品牌与强调色
品牌没有强调色。黑色和白色承担了所有色彩表现；摄影素材提供其他所有色调。

### 界面底色
- **深夜画布** (`{colors.canvas-night}` — `#000000`)：默认营销画布。纯黑色，无色调偏移。
- **深夜画布柔和** (`{colors.canvas-night-soft}` — `#0a0a0a`)：接近黑色但略有提亮，用于需要与纯黑色首屏内容微妙区分的内容区域。
- **浅色画布** (`{colors.canvas-light}` — `#ffffff`)：店铺网站的产品界面底色。
- **清凉画布** (`{colors.canvas-cool}` — `#f0f0fa`)：一种浅冷蓝色白色，用于店铺网站的次要界面底色，以及部分透明按钮的悬停画布。
- **深色背景上的细线** (`{colors.hairline-on-dark}` — `#3a3a3f`)：1px 在深色界面底色上的边框。
- **浅色背景上的细线** (`{colors.hairline-on-light}` — `#e0e0e8`)：店铺网站卡片上的边框。

### 文字
- **主色文字** (`{colors.on-primary}` — `#ffffff`)：深色画布上的默认文字；营销网站中占主导地位的文字颜色。
- **主色弱化文字** (`{colors.on-primary-mute}` — `#f0f0fa`)：略微偏冷的白色，用于深色背景上的次要文字——与`{colors.on-primary}`几乎难以区分，但足以暗示层级关系。
- **墨色** (`{colors.ink}` — `#000000`)：浅色背景上的默认文字（店铺网站）。
- **墨色弱化** (`{colors.ink-mute}` — `#5a5a5f`)：浅色背景上的次要文字。

### 链接
- **深色背景下的链接** (`{colors.link-on-dark}` — `#ffffff`): 深色画布上的下划线内联链接。
- **蓝色链接备用方案** (`{colors.link-blue-fallback}` — `#0000ee`): 浏览器默认样式，在未设置样式的 fallback 场景中出现 —— 仅作完整性说明，不作为品牌色使用。

## 字体排版

> **中文导读**　标题样张使用 `D-DIN-Bold, Arial Narrow, Arial, Verdana, sans-serif`，字号 `80px`，字重 `700`，行高 `0.95`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xxl` | `D-DIN-Bold, Arial Narrow, Arial, Verdana, sans-serif` | `80px` | `700` | `0.95` | `1.6px` |
| `display-xl` | `D-DIN-Bold, Arial Narrow, Arial, Verdana, sans-serif` | `60px` | `700` | `1.2` | `1.2px` |
| `display-lg` | `D-DIN-Bold, Arial Narrow, Arial, Verdana, sans-serif` | `48px` | `700` | `1.25` | `0.96px` |
| `body-lg` | `D-DIN, Arial, Verdana, sans-serif` | `16px` | `400` | `1.7` | `0.32px` |
| `body-md` | `D-DIN, Arial, Verdana, sans-serif` | `16px` | `400` | `1.5` | `0.32px` |
| `button-cap` | `D-DIN, Arial, Verdana, sans-serif` | `13.008px` | `700` | `0.94` | `1.17px` |
| `micro-cap` | `D-DIN, Arial, Verdana, sans-serif` | `12px` | `400` | `2.0` | `0.96px` |
| `caption` | `D-DIN, Arial, Verdana, sans-serif` | `13.008px` | `400` | `1.5` | `0` |

### 字体族

显示层级为 **D-DIN-Bold** —— 一种紧凑的工业无衬线字体，灵感源自德国 DIN 1451 标准（曾用于高速公路路牌和工程蓝图）。当不可用时，依次降级为 **Arial Narrow**，然后是 Arial，再是 Verdana —— 降级链优先考虑宽度压缩，而非装饰性。

UI 层级为 **D-DIN**（常规字重）—— 同一字体族，标准宽度，用于正文、按钮标签和标题说明。

D-DIN 可从 **DIN 字体厂商** 免费获取（同名的免费版本也广泛传播）。为确保品牌一致性，建议直接使用 D-DIN；若需替代，使用 **Inter** 重字重（700+）且字间距为 1.6px 正向字距，可模拟其节奏。避免使用衬线体或人文主义无衬线体替代方案。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xxl}` | 80px | 700 | 0.95 | 1.6px | 首屏标题（大写） |
| `{typography.display-xl}` | 60px | 700 | 1.2 | 1.2px | 小节开头（大写） |
| `{typography.display-lg}` | 48px | 700 | 1.25 | 0.96px | 标题副标题（大写）|
| `{typography.body-lg}` | 16px | 400 | 1.7 | 0.32px | 营销正文首句|
| `{typography.body-md}` | 16px | 400 | 1.5 | 0.32px | 默认 UI 正文|
| `{typography.button-cap}` | 13.008px | 700 | 0.94 | 1.17px | 全大写按钮标签|
| `{typography.micro-cap}` | 12px | 400 | 2.0 | 0.96px | 全大写眉饰 / 导航项|
| `{typography.caption}` | 13.008px | 400 | 1.5 | 0 | 辅助 / 底部文本|

### 排版原则
- **全大写显示。** 所有显示层级均采用大写。品牌从不使用句子式大写标题。
- **显示层级行高紧凑。** 0.95 在 80px，1.2 在 60px —— 字体堆叠紧密。
- **横向字距宽泛。** 在显示尺寸上采用正向 0.96–1.6px 字距；在大写眉饰上采用正向 0.96–1.17px。宽泛字距是品牌视觉呼吸感的标志。
- **不使用等宽字体。** 代码块不属于品牌字体系统的一部分。

### 关于字体替代方案
**D-DIN** 可自由使用（该名称下原始的 DIN 风格字体广泛传播）。当不可用时，使用 **Inter** 字重 700，字距 `letter-spacing: 1.6px`、`text-transform: uppercase`、`line-height: 0.95` 用于显示尺寸 —— 这与节奏一致。避免使用 Helvetica 或 Arial 的默认字重 —— 品牌需要的是紧凑工业风格。完全避免使用衬线字体作为后备。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（4px）、`xs`（8px）、`sm`（12px）、`md`（16px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `4px` |
| `xs` | `8px` |
| `sm` | `12px` |
| `md` | `16px` |
| `lg` | `18px` |
| `xl` | `24px` |
| `xxl` | `32px` |
| `huge` | `48px` |

### 间距系统
- **基础单位**：8px（包含更密集的子单位 4 / 12 / 16 / 18 / 24）。
- **组件**：`{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 18px · `{spacing.xl}` 24px · `{spacing.xxl}` 32px · `{spacing.huge}` 48px。
- **区块内边距**：在营销页面上采用全视口带状布局——上下无内部边距；照片本身就是该区块。在商城页面，区块使用 48–64px 的垂直边距。

### 网格与容器
- 营销页面无容器——每个区块均为全视口宽度、全视口高度（或接近此尺寸），照片填充整个画面。
- 商品网格布局：在桌面端为 4 列以上，在平板端为 2 列以上，在移动端为 1 列以上。
- 字体内容置于一个内嵌的约 ~1200px 的阅读列中，水平居中对齐于全幅照片之上。

### 空白空间设计哲学
营销页面采用极简的传统留白——照片占据全部空间。“留白”在此指火箭照片中的深色天空或火星地表的空旷区域。负空间是摄影构成的，而非 UI 设计选择。在商城页面，留白恢复为标准 32px 网格栏间距。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 | 平面 | 默认——且是营销界面中唯一的层级 |
| 1 | 照片类——全视口填充的图片或视频 | 主要的深度媒介；照片承担了所有视觉层次的构建 |

品牌不使用阴影、模糊、光晕或渐变叠加。深度来自摄影：黄昏时火箭升空的自然大气层次，是任何 CSS 阴影都无法模拟的。当文字需要与图像分离时，是将图像调暗而非使用半透明遮罩。

### 装饰性深度
照片和自动播放的火箭发射视频是唯一的装饰性深度。没有插画，除导航和 CTA 悬停状态中极简的 SVG 箭头外，不使用任何图标。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（4px）、`sm`（8px）、`md`（16px）、`pill`（32px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `4px` |
| `sm` | `8px` |
| `md` | `16px` |
| `pill` | `32px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 4px | 表单输入（商城网站） |
| `{rounded.sm}` | 8px | 商城产品卡片边框、视频帧 |
| `{rounded.md}` | 16px | 较大区域的底边框 |
| `{rounded.pill}` | 32px | 虚线描边的胶囊形 CTA 按钮（品牌标志性按钮形状） |
| `{rounded.full}` | 9999px | 视频帧上的圆形播放按钮叠加 |

### 摄影几何
每张照片均为全视口填充、边缘到边缘，绝不嵌入营销页面的卡片中。在商城网站上，产品照片置于 `{rounded.sm}` 8px 容器内，无阴影。营销页面中的照片长宽比随原始图片而变化——没有强制比例；照片本身主导布局。

## 组件与状态

> **中文导读**　以 `button-ghost-on-dark` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“回看任务时间线”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-ghost-on-dark` | `背景色 {colors.canvas-night} · 文字色 {colors.on-primary} · 排版 {typography.button-cap} · 圆角 {rounded.pill} · 内边距 18px 24px` |
| `button-ghost-on-light` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.button-cap} · 圆角 {rounded.pill} · 内边距 18px 24px` |
| `button-filled-cool` | `背景色 {colors.canvas-cool} · 文字色 {colors.ink} · 排版 {typography.button-cap} · 圆角 {rounded.pill} · 内边距 18px 24px` |
| `text-input` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 12px 16px` |
| `card-photo-band` | `背景色 {colors.canvas-night} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 0px` |
| `card-shop-product` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 16px` |
| `nav-bar-overlay` | `背景色 {colors.canvas-night} · 文字色 {colors.on-primary} · 排版 {typography.button-cap} · 圆角 {rounded.xs} · 内边距 24px 32px` |
| `link-on-dark` | `背景色 {colors.canvas-night} · 文字色 {colors.link-on-dark} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 0px` |
| `link-on-light` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 0px` |
| `footer-dark` | `背景色 {colors.canvas-night} · 文字色 {colors.on-primary} · 排版 {typography.caption} · 圆角 {rounded.xs} · 内边距 32px 24px` |

### 按钮

**`button-ghost-on-dark`** — 市场营销场景中的通用 CTA。
- 背景 `{colors.canvas-night}`（在拍摄画布上透明），1px 实线 `{colors.on-primary}` 边框，文字 `{colors.on-primary}`，字体 `{typography.button-cap}`（大写，13px / 700 / 1.17px 字距），内边距 `{spacing.lg} {spacing.xl}`（18px 24px），圆角 `{rounded.pill}` 32px。

**`button-ghost-on-light`** — 在店铺页/浅色页面上的相同按钮。
- 背景 `{colors.canvas-light}`（在浅色画布上透明），1px 实线 `{colors.ink}` 边框，文字 `{colors.ink}`，其余完全一致。

**`button-filled-cool`** — 店铺产品卡片上的填充变体。
- 背景 `{colors.canvas-cool}`，文字 `{colors.ink}`，保持胶囊形状。用于“加入购物车”或类似的产品 CTA。

### 卡片与容器

**`card-photo-band`** — 市场营销页面上的全宽照片带。
- 背景 `{colors.canvas-night}`，内边距 0，圆角 `{rounded.xs}`。照片填充整个带区；文字和 CTA 重叠显示。

**`card-shop-product`** — 店铺页面上的产品卡片。
- 背景 `{colors.canvas-light}`，内边距 `{spacing.md}` 16px，圆角 `{rounded.sm}` 8px，1px `{colors.hairline-on-light}` 边框。顶部为产品图片，名称用 `{typography.body-md}`，价格用 `{typography.body-md}` 700 字重，“加入购物车”按钮位于底部。

### 输入与表单

**`text-input`** — 店铺页面上的表单输入框。
- 背景 `{colors.canvas-light}`，文字 `{colors.ink}`，字体 `{typography.body-md}`，内边距 `{spacing.sm} {spacing.md}`（12px 16px），圆角 `{rounded.xs}` 4px，1px `{colors.hairline-on-light}` 边框。

### 导航

**`nav-bar-overlay`** — 市场营销页面上的顶部导航。
- 背景 `{colors.canvas-night}`（在首屏照片上透明叠加），文字 `{colors.on-primary}`，字体 `{typography.button-cap}`（大写）。左侧logo以 ~147×19px 显示，导航项水平排列为大写，内边距 `{spacing.xl} {spacing.xxl}`（24px 32px）。导航栏在滚动时固定/粘性，保持叠加处理效果。

### 标志性组件

**全视口照片/视频首屏** — 每个营销模块均为全视口照片或自动播放的火箭发射视频。文字与CTA以高透明度叠加在照片上，不使用遮罩层。照片经过调色处理，确保文字清晰呈现，无需叠加层。

**大写显示主标题** — 80px D-DIN-Bold 大写主标题，1.6px 正向字距，是品牌最具识别度的字体时刻。始终大写，始终加粗字重，始终正向字距。

**`link-on-dark`** — 在深色画布上显示内联链接。
- 文字 `{colors.link-on-dark}`（白色）带有持续下划线。

**`link-on-light`** — 在浅色画布上显示内联链接。
- 文字 `{colors.ink}` 带有持续下划线。

**`footer-dark`** — 全站底部栏。
- 背景 `{colors.canvas-night}`，文字 `{colors.on-primary}`，字体 `{typography.caption}`，内边距 `{spacing.xxl} {spacing.xl}`（32px 24px）。包含导航列在 `{typography.micro-cap}`（大写），底部保留一小行法律/版权信息。

## 设计建议与禁忌

> **中文导读**　应用到航天任务时，保持“黑白通栏航天摄影”的视觉层次。用于商品比价前，先复核信息密度与主操作的可见性。

### 做
- 每个营销模块均以全幅摄影或自动播放视频作为主导装饰元素。
- 显示层级使用大写 D-DIN-Bold 字体，正向 0.96–1.6px 字间距——宽字距是标志性特征。
- 每个模块仅使用一个 `{button-ghost-on-dark}` —— 品牌不会在营销表面并列展示两个CTA。
- 每张照片均搭配尊重影像的排版——禁止使用遮罩、渐变或叠加层。以照片质量为评判标准，而非画布。
- 营销页面保持导航层样式（透明，白色文字在影像上）。

### 不做
- 不引入品牌强调色——黑色、白色和摄影是整个配色方案。
- 不在深色画布上使用阴影或渐变叠加——这些会破坏摄影效果。
- 不使用句子式或标题式大小写——全大写是品牌规范。
- 不在营销表面使用填充按钮——仅胶囊形虚线按钮是唯一的营销CTA。
- 不使用衬线体或人文风格无衬线体替代——紧凑工业风DIN字体是不可更改的。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 宽屏 | ≥ 1500px | 全屏首屏摄影；最大内容列宽度为 1200px |
| 台式机 | 1280–1499px | 默认台式机布局 |
| 笔记本 | 961–1279px | 列布局收紧；照片裁剪调整 |
| 平板 | 768–960px | 屏幕尺寸缩小 80 → 60px；导航栏压缩 |
| 移动端 | 600–767px | 屏幕尺寸缩小至 48px；幽灵按钮保持胶囊形状 |
| 小尺寸移动端 | < 600px | 屏幕尺寸缩小至 40px；导航变为汉堡菜单 |

### 触摸目标
- 幽灵胶囊按钮在 ≥ 50×50px 时触发，由于 18px 垂直内边距 × 13px 行高所致。符合 WCAG AAA 标准。
- 表单字段保持 44px 最小高度。

### 压缩策略
- 屏幕尺寸在断点处阶梯式变化 80 → 60 → 48 → 40px。
- 在更窄宽度下，摄影画面重新裁剪至主体焦点（火箭居中，火星风景居中）。
- 顶部导航在低于 768px 时折叠为汉堡菜单；菜单保留深色覆盖效果。
- 商品网格在断点处阶梯式变化 4-up → 2-up → 1-up。

### 图片行为
市场摄影在桌面/平板/移动端使用 `srcset`，在主要断点处进行艺术化裁剪。移动端裁剪侧重主体中心；宽幅裁剪侧重环境背景（完整发射台，完整火星地平线）。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。
2. 直接引用组件名称和令牌 (`{colors.canvas-night}`, `{button-ghost-on-dark}`, `{rounded.pill}`)。
3. 编辑完成后运行 `npx @google/design.md lint DESIGN.md`。
4. 新增变体作为独立条目添加。
5. 正文默认使用 `{typography.body-md}`；营销引导保留 `{typography.body-lg}`。
6. 黑白专属规则至关重要——加入品牌辅助色会破坏整个系统。
7. 幽灵胶囊是唯一的营销行动号召；填充按钮仅存在于店铺页面。

## 设计词元原值

```yaml
---
version: alpha
name: Spacex-Inspired-design-analysis
description: An inspired interpretation of Spasex's design language — a mission-oriented aerospace brand built on pure black canvas, full-bleed photographic and video heroes of rockets and Mars landscapes, and uppercase D-DIN display type set in tight vertical leading. UI chrome is intentionally minimal a single ghost outlined pill button per band, all-caps eyebrow microtext, and a fixed top nav over photography. The system is unapologetically austere — black, white, and the imagery itself.

colors:
  primary: "#000000"
  ink: "#000000"
  on-primary: "#ffffff"
  on-primary-mute: "#f0f0fa"
  canvas-night: "#000000"
  canvas-night-soft: "#0a0a0a"
  canvas-light: "#ffffff"
  canvas-cool: "#f0f0fa"
  hairline-on-dark: "#3a3a3f"
  hairline-on-light: "#e0e0e8"
  link-on-dark: "#ffffff"
  link-blue-fallback: "#0000ee"
  ink-mute: "#5a5a5f"

typography:
  display-xxl:
    fontFamily: "D-DIN-Bold, Arial Narrow, Arial, Verdana, sans-serif"
    fontSize: 80px
    fontWeight: 700
    lineHeight: 0.95
    letterSpacing: 1.6px
  display-xl:
    fontFamily: "D-DIN-Bold, Arial Narrow, Arial, Verdana, sans-serif"
    fontSize: 60px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: 1.2px
  display-lg:
    fontFamily: "D-DIN-Bold, Arial Narrow, Arial, Verdana, sans-serif"
    fontSize: 48px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: 0.96px
  body-lg:
    fontFamily: "D-DIN, Arial, Verdana, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.7
    letterSpacing: 0.32px
  body-md:
    fontFamily: "D-DIN, Arial, Verdana, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0.32px
  button-cap:
    fontFamily: "D-DIN, Arial, Verdana, sans-serif"
    fontSize: 13.008px
    fontWeight: 700
    lineHeight: 0.94
    letterSpacing: 1.17px
  micro-cap:
    fontFamily: "D-DIN, Arial, Verdana, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 2.0
    letterSpacing: 0.96px
  caption:
    fontFamily: "D-DIN, Arial, Verdana, sans-serif"
    fontSize: 13.008px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0

rounded:
  xs: 4px
  sm: 8px
  md: 16px
  pill: 32px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 18px
  xl: 24px
  xxl: 32px
  huge: 48px

components:
  button-ghost-on-dark:
    backgroundColor: "{colors.canvas-night}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-cap}"
    rounded: "{rounded.pill}"
    padding: 18px 24px
  button-ghost-on-light:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.button-cap}"
    rounded: "{rounded.pill}"
    padding: 18px 24px
  button-filled-cool:
    backgroundColor: "{colors.canvas-cool}"
    textColor: "{colors.ink}"
    typography: "{typography.button-cap}"
    rounded: "{rounded.pill}"
    padding: 18px 24px
  text-input:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: 12px 16px
  card-photo-band:
    backgroundColor: "{colors.canvas-night}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: 0px
  card-shop-product:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 16px
  nav-bar-overlay:
    backgroundColor: "{colors.canvas-night}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-cap}"
    rounded: "{rounded.xs}"
    padding: 24px 32px
  link-on-dark:
    backgroundColor: "{colors.canvas-night}"
    textColor: "{colors.link-on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: 0px
  link-on-light:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: 0px
  footer-dark:
    backgroundColor: "{colors.canvas-night}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
    padding: 32px 24px
---
```
