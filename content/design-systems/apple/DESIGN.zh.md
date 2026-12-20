# Apple · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　产品照片是页面的主角。标题居中，说明压缩到一行，蓝色胶囊按钮只保留两个主要动作。

Apple 的网页存在是 **对产品摄影的典范，由几乎不可见的 UI 所框住**。每一页都是边缘到边缘的产品“图块”堆叠 —— 交替使用浅色和深色画布，每个画布中央都有一条主标题、一句标语、两个微小的蓝色胶囊型 CTA，以及一个极其清晰的产品渲染图。没有任何元素与产品竞争。字体自信却低调；颜色要么是纯白色，要么是浅米色的纸张色，要么是接近黑色的图块；交互元素仅是单一、安静的蓝色。

密度即使在当代 SaaS 标准下也异常稀疏。每个图块占据大约一个视口大小，且没有装饰性金属元素 —— 没有边框，没有渐变，没有装饰性边框，也没有标题上的阴影。层级效果仅在产品图片置于底面时出现（仅一个柔和的 `rgba(0, 0, 0, 0.22) 3px 5px 30px` 下沉以增强视觉重量）。结果是一个更像博物馆展厅的目录：墙面消失，展品取而代之。

商店与购物界面保持相同的框架，但切换模式。产品配置器（iPhone 17 Pro，配件网格）采用紧密排列的白色功能卡片，圆角为 `{rounded.lg}` (18px)，搭配细边框，同时保留一个持续存在的细副导航条。环境页面色调更暗，更具编辑性。在所有五个界面中，字体系统、间距节奏以及单一蓝色强调色保持一致——这是同一设计语言在不同强度下的表达。

**关键特性：**
- 以摄影为主导的呈现方式；UI退居背景，让产品本身发声。
- 交替的全屏瓷砖区块：白色/羊皮纸 ↔ 近黑色，颜色变化本身即作为区块分隔。
- 单一蓝色强调色（`{colors.primary}` — #0066cc）贯穿所有交互元素。不存在第二套品牌色。
- 两种按钮语义：极小的蓝色胶囊型CTA（`{rounded.pill}`）和紧凑的功能矩形（`{rounded.sm}`）。
- SF Pro Display + SF Pro Text — 在显示尺寸下采用负字间距，以形成标志性的“苹果紧致”标题质感。
- 仅在产品图片需要呼吸空间时使用极轻的层级效果——整个系统中仅存在一个阴影。
- 紧凑的双行导航：纤薄 `{component.global-nav}` + 产品专属 `{component.sub-nav-frosted}`，右侧对齐的主操作按钮始终可见。
- 多页间的节律结构：浅色首屏 → 深色产品卡片 → 浅色功能卡片 → 深色卡片 → 纸质感页脚 —— 一种可预测的节奏脉动。

## 配色

> **中文导读**　先看主色 `#0066cc`，再对照以下色值在背景、文字和操作中的分工。`primary`（#0066cc）、`primary-focus`（#0071e3）、`primary-on-dark`（#2997ff）、`ink`（#1d1d1f）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#0066cc` | `主要操作` |
| `primary-focus` | `#0071e3` | `主要操作` |
| `primary-on-dark` | `#2997ff` | `主要操作` |
| `ink` | `#1d1d1f` | `文字与图形` |
| `body` | `#1d1d1f` | `正文` |
| `body-on-dark` | `#ffffff` | `正文` |
| `body-muted` | `#cccccc` | `正文` |
| `ink-muted-80` | `#333333` | `文字与图形` |
| `ink-muted-48` | `#7a7a7a` | `文字与图形` |
| `divider-soft` | `#f0f0f0` | `专用色，参照下文` |
| `hairline` | `#e0e0e0` | `细边线` |
| `canvas` | `#ffffff` | `画布` |
| `canvas-parchment` | `#f5f5f7` | `画布` |
| `surface-pearl` | `#fafafc` | `界面表面` |
| `surface-tile-1` | `#272729` | `界面表面` |
| `surface-tile-2` | `#2a2a2c` | `界面表面` |
| `surface-tile-3` | `#252527` | `界面表面` |
| `surface-black` | `#000000` | `界面表面` |
| `surface-chip-translucent` | `#d2d2d7` | `界面表面` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |

> **分析页面如下：** 首页、环境页、商店页、iPhone 17 Pro 购买页、配件索引页。色彩系统在所有五个界面中完全一致；仅界面模式的配色组合不同。

### 品牌与强调色
- **操作蓝** (`{colors.primary}` — #0066cc)：唯一的品牌级交互色。所有文本链接、所有蓝色胶囊型CTA（“了解更多”、“购买”）以及聚焦环的基础色。这是苹果低调却普遍存在的“点击我”信号。按下状态通过激活缩放变换变为稍深的变体，而非直接更改十六进制值。
- **聚焦蓝** (`{colors.primary-focus}` — #0071e3)：操作蓝的稍亮版本，专用于按钮上的键盘聚焦环 (`outline: 2px solid`)。
- **天空链接蓝** (`{colors.primary-on-dark}` — #2997ff)：用于深色背景上的文本链接和内嵌提示，避免操作蓝在卡片背景上消失。

### 界面底色
- **纯白** (`{colors.canvas}` — #ffffff)：主导的画布。内容区域、功能卡片、商店卡片、配置器网格均使用此色。
- **羊皮纸** (`{colors.canvas-parchment}` — #f5f5f7): 苹果标志性的浅米色。用于交替的浅色方块、页脚区域，以及商店工具区的默认页面画布。与白色略有不同，以形成节奏感。
- **珍珠按钮** (`{colors.surface-pearl}` — #fafafc): 一种接近白色的填充色，用于次要的“透明”按钮——比羊皮纸画布浅，因此在 `{colors.canvas-parchment}` 背景上仍能清晰识别为按钮。
- **近黑色方块 1** (`{colors.surface-tile-1}` — #272729): 首页产品网格中的主要深色方块背景。
- **近黑色方块 2** (`{colors.surface-tile-2}` — #2a2a2c): 略微更浅的版本——用于在方块 1 上方或下方直接相邻的深色方块，以实现最细微的分隔。
- **近黑色方块 3** (`{colors.surface-tile-3}` — #252527): 略微更深的版本——用于方块堆叠的底部以及嵌入式视频/播放器框内。
- **纯黑色** (`{colors.surface-black}` — #000000): 仅用于真正的空白区域——视频播放器背景、全屏照片叠加层、全局导航栏背景。
- **半透明芯片灰** (`{colors.surface-chip-translucent}` — #d2d2d7): 用于摄影画面圆形控件的半透明灰色基础色。在实际生产中，以约 64% 的透明度应用为 `rgba(210, 210, 215, 0.64)`。

### 文字
- **近黑墨色** (`{colors.ink}` — #1d1d1f): 每个标题、每段正文以及深色功能按钮填充色的发声体。选用近黑而非纯黑，以保持页面具有摄影质感，而非印刷质感。
- **正文** (`{colors.body}` — #1d1d1f): 与墨色相同十六进制值 —— 苹果在浅色背景上统一使用一种近黑色调作为所有文本颜色。
- **深色背景上的正文** (`{colors.body-on-dark}` — #ffffff): 深色卡片和全局导航栏上的所有文本。
- **弱化正文** (`{colors.body-muted}` — #cccccc): 在深色卡片上作为次要内容显示，避免纯白色过于刺眼。
- **墨色弱化 80** (`{colors.ink-muted-80}` — #333333): 白色珍珠按钮背景上的正文文本 —— 比纯黑略柔和。
- **墨色弱化 48** (`{colors.ink-muted-48}` — #7a7a7a): 禁用按钮上的文本和法律小字说明。

### 边线与边框
- **分隔线软色** (`{colors.divider-soft}` — #f0f0f0): 次级按钮上的“边框”色调 —— 作为环形阴影使用，而非硬边线。在实际生产中常应用为 `rgba(0, 0, 0, 0.04)`。
- **细线边框** (`{colors.hairline}` — #e0e0e0): 店铺功能卡片和配置器芯片上的 1px 细线边框。

### 品牌渐变
**无装饰性渐变。** 产品摄影中的氛围深度（如 iPhone 17 Pro 相机背板、Apple Watch 表带、AirPods 反射）是图像本身固有的，而非 CSS 渐变层叠加。环境页面的首屏使用摄影氛围（黎明时分的山景），但未定义任何渐变设计令牌。Apple 是少数完全不使用基于渐变的设计令牌的奢侈品牌网站。

## 字体排版

> **中文导读**　标题样张使用 `SF Pro Display, system-ui, -apple-system, sans-serif`，字号 `56px`，字重 `600`，行高 `1.07`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `hero-display` | `SF Pro Display, system-ui, -apple-system, sans-serif` | `56px` | `600` | `1.07` | `-0.28px` |
| `display-lg` | `SF Pro Display, system-ui, -apple-system, sans-serif` | `40px` | `600` | `1.1` | `0` |
| `display-md` | `SF Pro Text, system-ui, -apple-system, sans-serif` | `34px` | `600` | `1.47` | `-0.374px` |
| `lead` | `SF Pro Display, system-ui, -apple-system, sans-serif` | `28px` | `400` | `1.14` | `0.196px` |
| `lead-airy` | `SF Pro Text, system-ui, -apple-system, sans-serif` | `24px` | `300` | `1.5` | `0` |
| `tagline` | `SF Pro Display, system-ui, -apple-system, sans-serif` | `21px` | `600` | `1.19` | `0.231px` |
| `body-strong` | `SF Pro Text, system-ui, -apple-system, sans-serif` | `17px` | `600` | `1.24` | `-0.374px` |
| `body` | `SF Pro Text, system-ui, -apple-system, sans-serif` | `17px` | `400` | `1.47` | `-0.374px` |
| `dense-link` | `SF Pro Text, system-ui, -apple-system, sans-serif` | `17px` | `400` | `2.41` | `0` |
| `caption` | `SF Pro Text, system-ui, -apple-system, sans-serif` | `14px` | `400` | `1.43` | `-0.224px` |
| `caption-strong` | `SF Pro Text, system-ui, -apple-system, sans-serif` | `14px` | `600` | `1.29` | `-0.224px` |
| `button-large` | `SF Pro Text, system-ui, -apple-system, sans-serif` | `18px` | `300` | `1.0` | `0` |
| `button-utility` | `SF Pro Text, system-ui, -apple-system, sans-serif` | `14px` | `400` | `1.29` | `-0.224px` |
| `fine-print` | `SF Pro Text, system-ui, -apple-system, sans-serif` | `12px` | `400` | `1.0` | `-0.12px` |
| `micro-legal` | `SF Pro Text, system-ui, -apple-system, sans-serif` | `10px` | `400` | `1.3` | `-0.08px` |
| `nav-link` | `SF Pro Text, system-ui, -apple-system, sans-serif` | `12px` | `400` | `1.0` | `-0.12px` |

### 字体族
- **显示**：`SF Pro Display, system-ui, -apple-system, sans-serif` — Apple 自研的显示字体，专为尺寸 ≥ 19px 的屏幕优化，定义了所有标题的语气。
- **正文/界面**：`SF Pro Text, system-ui, -apple-system, sans-serif` — 用于正文、图注、按钮及链接的文本优化变体，适用于 20px 以下内容。
- **OpenType 特性**：`font-variant-numeric: numerator` 在数字链接（价格表、规格表）中启用。显示尺寸依赖紧密字距，而非上下文连字。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.hero-display}` | 56px | 600 | 1.07 | -0.28px | 首屏标题；标志性的“Apple tight”字距 |
| `{typography.display-lg}` | 40px | 600 | 1.10 | 0 | 每个产品卡片顶部的标题 |
| `{typography.display-md}` | 34px | 600 | 1.47 | -0.374px | 小节标题（SF Pro Text 在显示比例下） |
| `{typography.lead}` | 28px | 400 | 1.14 | 0.196px | 产品卡片的副文本 |
| `{typography.lead-airy}` | 24px | 300 | 1.5 | 0 | 首页主视觉段落（罕见字重 300）|
| `{typography.tagline}` | 21px | 600 | 1.19 | 0.231px | 子标题标语；子导航分类名称|
| `{typography.body-strong}` | 17px | 600 | 1.24 | -0.374px | 行内强强调|
| `{typography.body}` | 17px | 400 | 1.47 | -0.374px | 默认段落|
| `{typography.dense-link}` | 17px | 400 | 2.41 | 0 | 页脚/店铺工具链接列表（宽松行高）|
| `{typography.caption}` | 14px | 400 | 1.43 | -0.224px | 次要副标题、按钮文字|
| `{typography.caption-strong}` | 14px | 600 | 1.29 | -0.224px | 加强副标题|
| `{typography.button-large}` | 18px | 300 | 1.0 | 0 | 店铺主操作按钮（罕见字重 300）|
| `{typography.button-utility}` | 14px | 400 | 1.29 | -0.224px | 工具/导航按钮标签|
| `{typography.fine-print}` | 12px | 400 | 1.0 | -0.12px | 细则说明，页脚正文|
| `{typography.micro-legal}` | 10px | 400 | 1.3 | -0.08px | 微型法律免责声明|
| `{typography.nav-link}` | 12px | 400 | 1.0 | -0.12px | 全局导航菜单项|

### 排版原则

- **显示尺寸下采用负字间距。** 所有 17px 及以上尺寸的标题均带有轻微字距收紧（`-0.12 → -0.374px`）。这形成了标志性的“苹果紧致”标题节奏。从不用于 12px 及以下尺寸。
- **正文在 17px，而非 16px。** Apple 打破了 SaaS 传统，将段落文字设置在 17px。额外的一像素让页面呈现出 unmistakable 的“阅读，而非浏览”节奏。
- **字重 300 真实且稀有。** 仅在少数大字号文本中刻意使用（`{typography.button-large}` 在 18px/300 和 `{typography.lead-airy}` 在 24px/300）。这不是偶然——这是一种轻氛围提示，用于内容应显得轻盈的时刻。
- **头标使用字重 600，而非 700。** Apple 的头标字重为 600。字重 700 仅在 `{typography.tagline}`（21px）中少量使用，以增强语气。
- **行高具有上下文特性。** 大尺寸显示使用 1.07–1.19（紧凑）。正文使用 1.47。页脚/商店中的功能链接堆叠采用异常宽松的 2.41（`{typography.dense-link}`）。2.41 并非错误——这是页脚密集链接列呼吸空间的体现。
- **字重 500 被刻意省略。** 字体阶梯为 300 / 400 / 600 / 700。中等字重始终使用 600。

### 关于字体替代方案
SF Pro 是 Apple 的专有系统字体。在脱离 Apple 系统构建时：

- 首个层级堆叠使用 `system-ui, -apple-system, BlinkMacSystemFont` —— 在 macOS/iOS/Safari 中会解析为真实的 SF Pro。
- 非 Apple 平台使用 **Inter**（Google Fonts，可变字体）作为最接近的开源替代方案。字重 600 的 Inter 与 `font-feature-settings: "ss03"` 接近 SF Pro 的圆润 “a” 字形。
- 将 `letter-spacing` 在显示尺寸上向下微调 `-0.01em` 以重现苹果的紧凑视觉效果；Inter 的默认字距略宽于 SF Pro。
- 对于正文文本，替换为 Inter 时，将行高收紧 `0.03`（从 1.47 → 1.44）；Inter 更高的 x 高度需要更少的行间距。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（4px）、`xs`（8px）、`sm`（12px）、`md`（17px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `4px` |
| `xs` | `8px` |
| `sm` | `12px` |
| `md` | `17px` |
| `lg` | `24px` |
| `xl` | `32px` |
| `xxl` | `48px` |
| `section` | `80px` |

### 间距系统
- **基值单位：** 8px。次基值（2、4、5、6、7）用于精细的排版调整；结构布局对齐至 8/12/16/20/24。
- **变量值：** `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 17px · `{spacing.lg}` 24px · `{spacing.xl}` 32px · `{spacing.xxl}` 48px · `{spacing.section}` 80px。
- **节区垂直内边距：** `{spacing.section}`（80px）位于产品卡片内部；卡片边缘对齐堆叠，间距为 0（颜色变化提供视觉断点）。
- **卡片内边距：** `{spacing.lg}`（24px）位于功能网格卡片内部。
- **按钮内边距：** 垂直方向 8–11px，水平方向 15–22px。
- **通用节奏常量：** 每页分析中，17px 正文行高倍数（约 25px 行）和 21px 标语字号均出现。

### 网格与容器
- **最大内容宽度：** 在文本密集区域（环境）约为 ~980px，在产品网格中（商店、配件）约为 ~1440px，产品卡片在首页为全屏铺满。
- **列模式：** 在商店/配饰页面使用 3 到 5 列的实用卡片网格；在首页偶尔出现的区域使用 2 列并列瓷砖；在产品卡片主视觉中采用单列居中堆叠。
- **栏间距：** 在实用网格中的卡片之间为 20 到 24px。

### 空白空间设计哲学
Apple 的留白是产品的基座。每个卡片至少在标题上方留出 64px 的空间，在下方留出 48 到 64px 的空间。产品渲染内容从不拥挤；产品图片最近的相邻内容距离至少为 40px。仅在页脚区域打破这一规则——在那里，Apple 故意采用密集布局，以让完整的信息架构一眼可见。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 平面 | 无阴影，无边框 | 全屏覆盖的卡片、全局导航、页脚、正文区域 |
| 软细线 | 1px `rgba(0, 0, 0, 0.08)` 边框 | 实用卡片、次导航使用磨砂玻璃分隔线 |
| 背景模糊 | `backdrop-filter: blur(N)` 在羊皮纸 80% 上 | 次导航和 iPhone 购买浮动固定栏 |
| 产品阴影 | `rgba(0, 0, 0, 0.22) 3px 5px 30px 0` | 产品渲染置于一个表面上（系统中唯一的真正“阴影”） |

**影子哲学。** Apple 仅使用**一个**阴影效果，且仅应用于摄影产品图片——从不应用于卡片、从不应用于按钮、从不应用于文字。UI 中的层级感来自（a）表面颜色变化（浅色区块 ↔ 深色区块）和（b）粘性栏的背景模糊效果。这个单一的阴影是赋予产品质感，而非用于 UI 层级划分。

### 装饰性深度
- 环境页面上的**氛围性图片**（摄影风景）营造情绪氛围，不涉及任何 CSS 渐变。
- **边缘到边缘区块交替**在无边框和阴影的情况下形成节奏——颜色变化本身即为分隔线。
- 对 `{component.sub-nav-frosted}` 和 `{component.floating-sticky-bar}` 应用**背景滤镜模糊**，产生“悬浮于内容之上”的效果，该效果具有功能性，而非装饰性。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（5px）、`sm`（8px）、`md`（11px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `5px` |
| `sm` | `8px` |
| `md` | `11px` |
| `lg` | `18px` |
| `pill` | `9999px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 全屏覆盖的产品区块（无圆角） |
| `{rounded.xs}` | 5px | 以微妙芯片样式呈现的内联链接（罕见） |
| `{rounded.sm}` | 8px | 深色功能按钮（登录、购物车），内联卡片图片 |
| `{rounded.md}` | 11px | 白珍珠按钮胶囊 |
| `{rounded.lg}` | 18px | 店铺功能卡片、配件网格卡片 |
| `{rounded.pill}` | 9999px | 主色蓝色胶囊型 CTA、子导航购买按钮、配置器选项芯片、搜索输入框——标志性的 Apple 胶囊按钮 |
| `{rounded.full}` | 9999px / 50% | 浮在摄影画面之上的圆形控制芯片 |

### 摄影几何
- **首屏视觉**：首页全屏展示，高度为 21:9 或更高；环境页和店铺页为 16:9。产品渲染采用摄影级真实感，常在 tinted 表面拍摄，该表面成为瓷砖背景。
- **产品渲染**：PNG/WebP 格式带透明度；置于表面瓷砖上，并继承系统阴影。
- **配件网格**：正方形 1:1 截取，圆角 `{rounded.lg}`（18px），浅中性背景，产品居中，内部内边距为 20–40px。
- **首屏卡片中不使用圆角图片** — 图片为满屏矩形。圆角（`{rounded.sm}`，`{rounded.lg}`）仅出现在行内卡片图片中。
- 所有断点下通过响应式 `srcset` 和 `sizes` 实现懒加载；使用 CDN 优化的 WebP 格式。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“比较机型与容量”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.body} · 圆角 {rounded.pill} · 内边距 11px 22px` |
| `button-primary-focus` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 圆角 {rounded.pill}` |
| `button-primary-active` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 圆角 {rounded.pill}` |
| `button-secondary-pill` | `背景色 {colors.canvas} · 文字色 {colors.primary} · 排版 {typography.body} · 圆角 {rounded.pill} · 内边距 11px 22px` |
| `button-dark-utility` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 排版 {typography.button-utility} · 圆角 {rounded.sm} · 内边距 8px 15px` |
| `button-pearl-capsule` | `背景色 {colors.surface-pearl} · 文字色 {colors.ink-muted-80} · 排版 {typography.caption} · 圆角 {rounded.md} · 内边距 8px 14px` |
| `button-store-hero` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-large} · 圆角 {rounded.pill} · 内边距 14px 28px` |
| `button-icon-circular` | `背景色 {colors.surface-chip-translucent} · 文字色 {colors.ink} · 圆角 {rounded.full} · size 44px` |
| `text-link` | `背景色 transparent · 文字色 {colors.primary} · 排版 {typography.body}` |
| `text-link-on-dark` | `背景色 transparent · 文字色 {colors.primary-on-dark} · 排版 {typography.body}` |
| `global-nav` | `背景色 {colors.surface-black} · 文字色 {colors.on-dark} · 排版 {typography.nav-link} · 高度 44px` |
| `sub-nav-frosted` | `背景色 {colors.canvas-parchment} · 文字色 {colors.ink} · 排版 {typography.tagline} · 高度 52px` |
| `product-tile-light` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-lg} · 圆角 {rounded.none} · 内边距 80px` |
| `product-tile-parchment` | `背景色 {colors.canvas-parchment} · 文字色 {colors.ink} · 排版 {typography.display-lg} · 圆角 {rounded.none} · 内边距 80px` |
| `product-tile-dark` | `背景色 {colors.surface-tile-1} · 文字色 {colors.on-dark} · 排版 {typography.display-lg} · 圆角 {rounded.none} · 内边距 80px` |
| `product-tile-dark-2` | `背景色 {colors.surface-tile-2} · 文字色 {colors.on-dark} · 圆角 {rounded.none}` |
| `product-tile-dark-3` | `背景色 {colors.surface-tile-3} · 文字色 {colors.on-dark} · 圆角 {rounded.none}` |
| `store-utility-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-strong} · 圆角 {rounded.lg} · 内边距 24px` |
| `configurator-option-chip` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.caption} · 圆角 {rounded.pill} · 内边距 12px 16px` |
| `configurator-option-chip-selected` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.pill}` |
| `search-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.pill} · 内边距 12px 20px · 高度 44px` |
| `floating-sticky-bar` | `背景色 {colors.canvas-parchment} · 文字色 {colors.ink} · 排版 {typography.body} · 高度 64px · 内边距 12px 32px` |
| `environment-quote-card` | `背景色 {colors.surface-tile-1} · 文字色 {colors.on-dark} · 排版 {typography.display-lg} · 圆角 {rounded.none} · 内边距 80px` |
| `footer` | `背景色 {colors.canvas-parchment} · 文字色 {colors.ink-muted-80} · 排版 {typography.fine-print} · 内边距 64px` |

### 顶部导航

**`global-nav`** — 持续存在、超细的黑色导航栏，固定在每页顶部。背景色 `{colors.surface-black}`，高度 44px，文字 `{colors.on-dark}` 使用 `{typography.nav-link}`（12px / 400 / -0.12px 字距）。链接低调，间距约 ~20px，横跨顶部边缘。右对齐图标组：搜索、购物车图标——始终可见。在移动端，当屏幕宽度达到 ~834px 时折叠为汉堡菜单，Apple 图标居中。

**`sub-nav-frosted`** — 针对界面的导航栏，固定在全局导航之下。背景为 `{colors.canvas-parchment}`，透明度 80%，配合 backdrop-filter 模糊效果，形成磨砂玻璃效果。高度 52px。左侧内容：产品分类名称（“iPhone”、“Store”、“Accessories”）使用 `{typography.tagline}`（21px / 600）。右侧内容：内联导航链接使用 `{typography.button-utility}`（14px），以持久的 `{component.button-primary}`（“购买”）或功能链接结尾。

### 按钮

**`button-primary`** — 苹果标志性操作。背景 `{colors.primary}`（行动蓝色 #0066cc），文字 `{colors.on-primary}` 使用 `{typography.body}`（SF Pro Text 17px / 400），圆角 `{rounded.pill}`（完整胶囊形），内边距 11px × 22px。完整的胶囊圆角即为品牌操作信号。
- 激活状态：`{component.button-primary-active}` — `transform: scale(0.95)`（系统级微交互）。
- 聚焦状态：`{component.button-primary-focus}` — 2px 实线 `{colors.primary-focus}` 边框。

**`button-secondary-pill`** — 当两个蓝色胶囊并列出现时（“Learn more” / “Buy”）作为第二CTA使用。背景透明，文字 `{colors.primary}`，1px 实线 `{colors.primary}` 边框，圆角 `{rounded.pill}`，内边距 11px × 22px。呈现为“幽灵胶囊”。

**`button-dark-utility`** — 全局导航操作（登录、购物车、语言选择器）。背景 `{colors.ink}`（#1d1d1f），文字 `{colors.on-dark}` 使用 `{typography.button-utility}`（14px / 400 / -0.224px 字距），圆角 `{rounded.sm}`（8px），内边距 8px × 15px。激活状态通过 `transform: scale(0.95)` 缩小。

**`button-pearl-capsule`** — 产品卡片的次要按钮。背景 `{colors.surface-pearl}` (#fafafc)，文字 `{colors.ink-muted-80}`，字体 `{typography.caption}` (14px)，3px 实线 `{colors.divider-soft}` 边框（作为柔和的环形效果而非可见线条），圆角 `{rounded.md}` (11px)，内边距 8px × 14px。

**`button-store-hero`** — 用于商店首屏视觉的较大主操作按钮。与 `{component.button-primary}` 一致，使用 Action Blue + Paper White 配色，但采用 `{typography.button-large}`（18px / 300 — 注意罕见字重 300），并略微增加内边距（14px × 28px）。仅在商店首页稀少使用。

**`button-icon-circular`** — 浮于摄影画面之上。44 × 44px，背景 `{colors.surface-chip-translucent}`，透明度约 64%，图标使用 `{colors.ink}`，圆角 `{rounded.full}`。用于轮播控件、关闭按钮以及画面内的控件（iPhone 购买页的产品图片缩略图）。

**`text-link`** — 正文中链接，使用 `{colors.primary}`（Action Blue）。根据上下文，可加下划线或不加下划线。

**`text-link-on-dark`** — 深色背景瓷砖上的正文中链接，使用 `{colors.primary-on-dark}`（Sky Link Blue #2997ff）—— 若使用 Action Blue 会与 `{colors.surface-tile-1}` 背景融合消失。

### 卡片与容器

**`product-tile-light`** — 全屏轻色块。背景 `{colors.canvas}`（白色），文字 `{colors.ink}`，圆角 `{rounded.none}`（0 — 色块贴边），垂直内边距 `{spacing.section}`（80px）。居中堆叠：产品名称用 `{typography.display-lg}`（40px / 600）→ 一行标语用 `{typography.lead}`（28px / 400）→ 两个 `{component.button-primary}` 的主操作按钮（“了解更多” / “购买”）→ 产品渲染置于表面并带有系统阴影。

**`product-tile-parchment`** — 与 `{component.product-tile-light}` 相同，但背景为 `{colors.canvas-parchment}`（#f5f5f7）。用于分隔两个连续的白色色块。

**`product-tile-dark`** — 全屏深色块。背景 `{colors.surface-tile-1}`（#272729），文字 `{colors.on-dark}`，圆角 `{rounded.none}`，垂直内边距 `{spacing.section}`（80px）。与轻色块相同的内容堆叠，但使用 `{component.text-link-on-dark}` 作为行内文案，`{component.button-primary}`（行动蓝色在深色背景上依然有效）。用于首页产品网格中的交替深色带。

**`product-tile-dark-2`** — `{colors.surface-tile-2}`（#2a2a2c）的变体。用于深色色块直接位于 `{component.product-tile-dark}` 上下时，通过微小的明暗变化实现最细微的分隔。

**`product-tile-dark-3`** — `{colors.surface-tile-3}`（#252527）的变体。用于堆叠底部及嵌入式视频/播放器框内。

**`store-utility-card`** — 用于商店网格和配件网格。背景 `{colors.canvas}`（白色），1px 实线 `{colors.hairline}` 边框，圆角 `{rounded.lg}`（18px），内边距 `{spacing.lg}`（24px）。顶部：产品图片（1:1 截取，内图圆角 `{rounded.sm}`（8px））。下方：产品名称用 `{typography.body-strong}`（17px / 600），价格用 `{typography.body}`（17px / 400），以及一个 `{component.text-link}`（“购买”或“了解更多”）。默认无阴影；产品渲染自身携带系统产品阴影。

**`configurator-option-chip`** — 胶囊形可点击单元格，用于 iPhone 17 Pro 购买页面。背景 `{colors.canvas}`，文字 `{colors.ink}` 用 `{typography.caption}`，圆角 `{rounded.pill}`，内边距 12px × 16px。包含一个小的产品缩略图 + 标签 + 价格变动。以每行 4–5 个选项的网格排列。

**`configurator-option-chip-selected`** — 选中状态。边框升级为 2px 实线 `{colors.primary-focus}`。相同形状，相同内容。

**`environment-quote-card`** — 专为环境页面设计的摄影画布首屏主视觉。深色摄影背景（黎明时分的山景），`{colors.surface-tile-1}` 作为备用颜色，居中白色文字标题用 `{typography.display-lg}`（40px），标题上方有一个小绿色“Apple 2030”图示标志，下方为单个 `{component.button-primary}`。内边距 `{spacing.section}`（80px）。

**`floating-sticky-bar`** — 在 iPhone 17 Pro 购买页滚动时位于视口底部。背景 `{colors.canvas-parchment}`，透明度 80%，`backdrop-filter: blur(N)`，高度 64px，内边距 12px × 32px。左侧：显示当前价格总额，字体为 `{typography.body}`。右侧：`{component.button-primary}`（“加入购物车”）。

### 输入与表单

**`search-input`** — 配件搜索输入框。背景 `{colors.canvas}`，文字 `{colors.ink}`，字体为 `{typography.body}`（17px），1px 实线 `rgba(0, 0, 0, 0.08)` 边框，圆角 `{rounded.pill}`（完整胶囊形 — 搜索框也是胶囊形状，与 CTA 语义一致），内边距 12px × 20px，高度 44px。前置图标：搜索图标位于 14px，灰度色调。

分析页面中未展示错误和验证状态。

### 页脚

**`footer`** — 背景 `{colors.canvas-parchment}`（#f5f5f7），文字 `{colors.ink-muted-80}`。链接列使用 `{typography.dense-link}`（17px / 400 / 2.41 行高 — 松散的行高使密集列更易阅读）。列标题使用 `{typography.caption-strong}`（14px / 600）。底部法律条款行使用 `{typography.fine-print}`（12px / 400），文字为 `{colors.ink-muted-48}`。垂直内边距 64px。

## 设计建议与禁忌

> **中文导读**　应用到硬件展示时，保持“白场留白产品画廊”的视觉层次。用于数据监控前，先复核信息密度与主操作的可见性。

### 做
- 所有交互元素（链接、胶囊型 CTA、聚焦提示）均使用 `{colors.primary}`（行动蓝 #0066cc），仅此一种强调色，不可更改。
- 标题使用 `{typography.hero-display}` 或 `{typography.display-lg}` 字体，负字间距（`-0.28 → -0.374px`）以获得标志性的“苹果紧凑”节奏。
- 正文使用 `{typography.body}`（17px / 400 / 1.47 / -0.374px）—— 不使用 16px。额外的像素定义了品牌的阅读节奏。
- 交替使用 `{component.product-tile-light}`（或羊皮纸）和 `{component.product-tile-dark}` 来形成全屏区域的节奏。颜色变化就是分隔线。
- 将 `{rounded.pill}` 保留用于主要蓝色 CTA 及任何应被视为“操作”的元素（配置器芯片、搜索输入框、固定栏 CTA）。
- 仅将单个产品阴影（`rgba(0, 0, 0, 0.22) 3px 5px 30px`）应用于放置在表面的产品渲染图——绝不应用于卡片、按钮或文本。
- 所有按钮的激活/按下状态均使用 `transform: scale(0.95)` —— 这是系统级的微交互。
- 保持全局导航栏使用 `{colors.surface-black}`（纯黑色）—— 它是大多数页面中唯一出现纯黑色的地方。

### 不做
- 不引入第二种强调色；所有“点击我”的信号均为 `{colors.primary}`（行动蓝）。
- 不为卡片、按钮或文本添加阴影——阴影仅用于产品图像。
- 不使用渐变作为装饰背景；氛围来自摄影。
- 不将正文设置为 500 字重——苹果的字重阶梯为 300 / 400 / 600 / 700，其中 500 故意缺失。正文始终为 400；强行内文本为 600；标题显示为 600。
- 不对满屏瓷砖进行圆角处理 — 瓷砖是矩形且边到边的；颜色变化是分隔线。
- 不要将正文行高收紧到 1.47 以下 — 编辑行高是品牌的一部分。
- 不要混合圆角语法规则 — 使用 `{rounded.sm}` 表示紧凑型工具，`{rounded.lg}` 表示工具卡片，`{rounded.pill}` 表示胶囊形按钮，中间不设任何过渡（除非极少数情况下的 `{rounded.md}` 珍珠按钮）。
- 不要在浅色背景上使用 `{colors.primary-on-dark}`（天空链接蓝）—— 这是仅用于深色瓷砖的变体。行动蓝用于浅色背景。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 小手机 | ≤ 419px | 单列瓷砖；次导航折叠为分类名称 + 主操作按钮；首屏字体降为 28px |
| 手机 | 420–640px | 单列堆叠；产品渲染缩放至瓷砖宽度的 80%；首屏 h1 降为 34px |
| 大手机 | 641–735px | 瓷砖过渡到更紧凑的内边距（垂直 48px 对比 80px）；细小文字换行 |
| 平板横屏 | 736–833px | 全局导航折叠为汉堡菜单；次导航隐藏分类标签，保留主操作按钮 |
| 平板竖屏 | 834–1023px | 全局导航完全展开；3 列工具网格变为 2 列 |
| 小桌面 | 1024–1068px | 产品瓷砖使用 2/3 宽度并带有栏间距；首屏 h1 保持在 40px |
| 台式机 | 1069–1440px | 完整布局；4–5 列网格；1440px 内容最大宽度 |
| 宽屏台式机 | ≥ 1441px | 内容在 1440px 处锁定，边距吸收多余宽度 |

代理场景中重要的结构断点：1440px（内容锁定）、1068px（小台式机）、833px（平板横屏切换）、734px（平板竖屏）、640px（手机）、480px（小手机）。

### 触摸目标
- 最小尺寸为 44 × 44px。`{component.button-primary}` 处尺寸约为 ~44 × 100px（全胶囊圆角使可见点击区域比标签所示更宽敞）。
- `{component.button-icon-circular}` 恰好为 44 × 44px。
- 全局导航工具链接更小（~32 × 80px）——它们刻意设置为更紧凑的目标，因为是精准的台式机操作，且在 ≤ 833px 时被移动端汉堡菜单替代。

### 压缩策略
- **全局导航**：台式机上为完整横向链接行 → 在 834px 及以下收缩为苹果标志 + 汉堡菜单 + 购物袋图标。
- **子导航**：类别名称 + 内联链接 + 主操作按钮 → 移动端仅保留类别名称 + 主操作按钮；内联链接移入汉堡菜单中。
- **产品卡片**：从 2 列堆叠到 1 列在 834px 处切换；在小手机端垂直间距从 80px 缩减至 48px。
- **实用网格**（商品、配件）：5列 → 4列（1440px）→ 3列（1068px）→ 2列（834px）→ 1列（640px）。
- **首屏字体**：`{typography.hero-display}`（56px）→ `{typography.display-lg}`（40px）在 1068px → 34px 在 640px → 28px 在 419px。

### 图片行为
- 所有产品图片使用响应式 `srcset`，并匹配断点的裁剪。
- 首屏摄影在移动端可能切换艺术方向（例如，环境页在移动端将远景裁剪为更长的宽高比，以不同方式构图主体）。
- 产品渲染在断点之间保持其 1:1 或 4:3 的宽高比，仅尺寸变化。
- 延迟加载为默认；首屏内容优先加载。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。直接引用其 YAML 键名（`{component.product-tile-dark}`, `{component.search-input}`）。
2. 已有组件的变体（`-active`、`-focus`、`-2`、`-3`）在 `components:` 中作为独立条目存在。
3. 统一使用 `{token.refs}`，不直接写入十六进制色值。
4. 只记录默认和激活或按下状态，省略悬停状态。
5. 标题展示保持 SF Pro Display 600，负字距。正文保持 SF Pro Text 400，字号为 17px。边界不可打破。
6. 唯一的外阴影（`rgba(0, 0, 0, 0.22) 3px 5px 30px`）仅用于产品摄影。
7. 在不确定如何强调时：先交替使用表面（浅色 → 深色背景）再添加铬色。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- 分析页面中未体现表单验证和错误状态；仅记录了中性搜索输入。
- 首页嵌入的视频/播放器框使用 `{colors.surface-black}`；内部播放控件未被记录（它们是平台组件，而非网页设计令牌）。
- 部分组件图像为动态内容（旋转产品主视觉），其具体文案会随表面不同而变化——组件规格仅描述结构，不包含旋转内容。
- 分析页面中未提供商店和配件工具卡片的深色模式版本；系统记录的是白天/浅色主导的版本，苹果默认提供。
- 环境页面的氛围摄影（山脉远景）属于内容资产，而非设计令牌；记录的 `{component.environment-quote-card}` 仅描述表面结构。
- `{component.sub-nav-frosted}` 和 `{component.floating-sticky-bar}` 上的背景滤镜模糊半径具体值依赖平台；生产 CSS 使用 `saturate(180%) blur(20px)` 作为典型基准值，但该数值未被正式化为设计令牌。

## 设计词元原值

```yaml
---
version: alpha
name: Apple-design-analysis
description: A photography-first interface that turns marketing into a museum gallery. Edge-to-edge product tiles alternate light and dark canvases, framed by SF Pro Display headlines with negative letter-spacing and a single Action Blue (#0066cc) interactive color. UI chrome recedes so the product can speak — no decorative gradients, no shadows on chrome, only the one signature drop-shadow under product imagery resting on a surface.

colors:
  primary: "#0066cc"
  primary-focus: "#0071e3"
  primary-on-dark: "#2997ff"
  ink: "#1d1d1f"
  body: "#1d1d1f"
  body-on-dark: "#ffffff"
  body-muted: "#cccccc"
  ink-muted-80: "#333333"
  ink-muted-48: "#7a7a7a"
  divider-soft: "#f0f0f0"
  hairline: "#e0e0e0"
  canvas: "#ffffff"
  canvas-parchment: "#f5f5f7"
  surface-pearl: "#fafafc"
  surface-tile-1: "#272729"
  surface-tile-2: "#2a2a2c"
  surface-tile-3: "#252527"
  surface-black: "#000000"
  surface-chip-translucent: "#d2d2d7"
  on-primary: "#ffffff"
  on-dark: "#ffffff"

typography:
  hero-display:
    fontFamily: "SF Pro Display, system-ui, -apple-system, sans-serif"
    fontSize: 56px
    fontWeight: 600
    lineHeight: 1.07
    letterSpacing: -0.28px
  display-lg:
    fontFamily: "SF Pro Display, system-ui, -apple-system, sans-serif"
    fontSize: 40px
    fontWeight: 600
    lineHeight: 1.1
    letterSpacing: 0
  display-md:
    fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif"
    fontSize: 34px
    fontWeight: 600
    lineHeight: 1.47
    letterSpacing: -0.374px
  lead:
    fontFamily: "SF Pro Display, system-ui, -apple-system, sans-serif"
    fontSize: 28px
    fontWeight: 400
    lineHeight: 1.14
    letterSpacing: 0.196px
  lead-airy:
    fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif"
    fontSize: 24px
    fontWeight: 300
    lineHeight: 1.5
    letterSpacing: 0
  tagline:
    fontFamily: "SF Pro Display, system-ui, -apple-system, sans-serif"
    fontSize: 21px
    fontWeight: 600
    lineHeight: 1.19
    letterSpacing: 0.231px
  body-strong:
    fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif"
    fontSize: 17px
    fontWeight: 600
    lineHeight: 1.24
    letterSpacing: -0.374px
  body:
    fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif"
    fontSize: 17px
    fontWeight: 400
    lineHeight: 1.47
    letterSpacing: -0.374px
  dense-link:
    fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif"
    fontSize: 17px
    fontWeight: 400
    lineHeight: 2.41
    letterSpacing: 0
  caption:
    fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
    letterSpacing: -0.224px
  caption-strong:
    fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.29
    letterSpacing: -0.224px
  button-large:
    fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif"
    fontSize: 18px
    fontWeight: 300
    lineHeight: 1.0
    letterSpacing: 0
  button-utility:
    fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.29
    letterSpacing: -0.224px
  fine-print:
    fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.0
    letterSpacing: -0.12px
  micro-legal:
    fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif"
    fontSize: 10px
    fontWeight: 400
    lineHeight: 1.3
    letterSpacing: -0.08px
  nav-link:
    fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.0
    letterSpacing: -0.12px

rounded:
  none: 0px
  xs: 5px
  sm: 8px
  md: 11px
  lg: 18px
  pill: 9999px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 17px
  lg: 24px
  xl: 32px
  xxl: 48px
  section: 80px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body}"
    rounded: "{rounded.pill}"
    padding: 11px 22px
  button-primary-focus:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.pill}"
  button-primary-active:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.pill}"
  button-secondary-pill:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.body}"
    rounded: "{rounded.pill}"
    padding: 11px 22px
  button-dark-utility:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-utility}"
    rounded: "{rounded.sm}"
    padding: 8px 15px
  button-pearl-capsule:
    backgroundColor: "{colors.surface-pearl}"
    textColor: "{colors.ink-muted-80}"
    typography: "{typography.caption}"
    rounded: "{rounded.md}"
    padding: 8px 14px
  button-store-hero:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-large}"
    rounded: "{rounded.pill}"
    padding: 14px 28px
  button-icon-circular:
    backgroundColor: "{colors.surface-chip-translucent}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    size: 44px
  text-link:
    backgroundColor: transparent
    textColor: "{colors.primary}"
    typography: "{typography.body}"
  text-link-on-dark:
    backgroundColor: transparent
    textColor: "{colors.primary-on-dark}"
    typography: "{typography.body}"
  global-nav:
    backgroundColor: "{colors.surface-black}"
    textColor: "{colors.on-dark}"
    typography: "{typography.nav-link}"
    height: 44px
  sub-nav-frosted:
    backgroundColor: "{colors.canvas-parchment}"
    textColor: "{colors.ink}"
    typography: "{typography.tagline}"
    height: 52px
  product-tile-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-lg}"
    rounded: "{rounded.none}"
    padding: 80px
  product-tile-parchment:
    backgroundColor: "{colors.canvas-parchment}"
    textColor: "{colors.ink}"
    typography: "{typography.display-lg}"
    rounded: "{rounded.none}"
    padding: 80px
  product-tile-dark:
    backgroundColor: "{colors.surface-tile-1}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-lg}"
    rounded: "{rounded.none}"
    padding: 80px
  product-tile-dark-2:
    backgroundColor: "{colors.surface-tile-2}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.none}"
  product-tile-dark-3:
    backgroundColor: "{colors.surface-tile-3}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.none}"
  store-utility-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-strong}"
    rounded: "{rounded.lg}"
    padding: 24px
  configurator-option-chip:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    rounded: "{rounded.pill}"
    padding: 12px 16px
  configurator-option-chip-selected:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
  search-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.pill}"
    padding: 12px 20px
    height: 44px
  floating-sticky-bar:
    backgroundColor: "{colors.canvas-parchment}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    height: 64px
    padding: 12px 32px
  environment-quote-card:
    backgroundColor: "{colors.surface-tile-1}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-lg}"
    rounded: "{rounded.none}"
    padding: 80px
  footer:
    backgroundColor: "{colors.canvas-parchment}"
    textColor: "{colors.ink-muted-80}"
    typography: "{typography.fine-print}"
    padding: 64px
---
```
