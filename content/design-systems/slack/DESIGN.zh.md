# Slack · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　茄紫色侧栏与浅色消息面板划分空间，线程回复缩进以维持上下文。

Slacc 的设计语言以深紫色为主色（`{colors.primary}`）——品牌最持久的视觉元素——作为主导按钮颜色、页脚条带、主打定价层级以及品牌标志。围绕这一深紫色，系统构建了一个异常精巧的生态体系：奶油薰衣草色的首屏背景搭配柔和的粉彩网状渐变（桃橙色、薰衣草色、尘土绿），在悬浮的产品 UI 模拟图后方脉动，实际界面元素以 3:2 的比例精细呈现。

字体设计采用两套专有的人体主义无衬线字体。展示层级在 32–64px 大小下使用 700 字重，并采用负字距以实现首屏标题的紧凑视觉密度。UI 层级使用第二套字体，在 400–700 字重下略微放宽行高（1.55）——品牌正文内容安静呈现，不与深紫色的视觉焦点产生竞争。

按钮为胶囊形，圆角为 90px，拥有异常丰富的水平内边距（28–30px），带来一种明显舒适、近乎过度填充的触感。大多数场景中，主色深紫色的胶囊按钮是唯一填充的按钮；次要操作使用柔和的薰衣草色胶囊（`{colors.canvas-lavender}`），作为主表面的更温和呼应。内联链接转为饱和蓝色（`{colors.link-blue}`）——品牌在深紫色与米色世界中唯一的色彩偏离。

**关键特性：**
- 单一深紫色主色（`{colors.primary}`）在各种 CTA、主打定价层级、页脚区域和品牌标识中重复使用——品牌色彩的“一神论”。
- 米色薰衣草色首屏画布（`{colors.canvas-cream}` / `{colors.canvas-lavender}`），带有扩散的柔和网状大气渐变，上方叠加浮动的 UI 原型。
- 圆角为 `{rounded.pill}`（90px 半径）的胶囊按钮，拥有充裕的 28–30px 水平内边距——超出 SaaS 默认标准，刻意为之。
- 在展示尺寸（-0.768px 在 64px 首屏）上采用紧密的负字符间距，以增强编辑密度的标题。
- 蓝色内联链接（`{colors.link-blue}`）——正文类型中唯一非深紫色的色彩强调。
- 轻柔网状渐变氛围：每个首屏主视觉区块背后都带有微妙的桃粉-薰衣草-尘绿渐变；产品 UI 位于其上，从不嵌入其中，渐变本身不参与层级。
- 数据卡片采用巨大茄子色显示字体（90% / 43 / 87%）呈现于白色背景上——仅通过尺寸实现量化强调。

## 配色

> **中文导读**　先看主色 `#4a154b`，再对照以下色值在背景、文字和操作中的分工。`primary`（#4a154b）、`primary-deep`（#481a54）、`primary-press`（#611f69）、`primary-tint`（#592466）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#4a154b` | `主要操作` |
| `primary-deep` | `#481a54` | `主要操作` |
| `primary-press` | `#611f69` | `主要操作` |
| `primary-tint` | `#592466` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `ink` | `#1d1d1d` | `文字与图形` |
| `ink-mute` | `#696969` | `文字与图形` |
| `link-blue` | `#1264a3` | `链接` |
| `link-hover` | `#3860be` | `链接` |
| `canvas` | `#ffffff` | `画布` |
| `canvas-cream` | `#f4ede4` | `画布` |
| `canvas-lavender` | `#f9f0ff` | `画布` |
| `surface-elev` | `#ffffff` | `界面表面` |
| `surface-aubergine` | `#4a154b` | `界面表面` |
| `hairline` | `#e6e6e6` | `细边线` |
| `hairline-strong` | `#000000` | `细边线` |
| `semantic-error` | `#cc4117` | `语义状态` |
| `semantic-success` | `#007a5a` | `语义状态` |
| `on-aubergine-mute` | `#d9bdde` | `对应背景上的前景色` |

> **源页面：** 首页（`/`），`/features/channels`，`/pricing`，`/contact-sales`。

### 品牌与强调色
- **茄子色**（`{colors.primary}` — `#4a154b`）：品牌的主界面底色和主操作按钮颜色。深沉温暖的紫色带一丝红调，用于填充按钮、主打定价层级、页脚区块以及品牌标识。
- **茄子色深**（`{colors.primary-deep}` — `#481a54`）：与 `{colors.primary}` 几乎完全相同，但从不同背景中提取出的兄弟色；功能上等同。
- **茄子色压印**（`{colors.primary-press}` — `#611f69`）：主色在被按下状态下的抬升效果，略轻且更温暖。
- **茄子色 tint**（`{colors.primary-tint}` — `#592466`）：在茄子色背景上的茄子色边框强调色。
- **链接蓝**（`{colors.link-blue}` — `#1264a3`）：行内链接颜色——饱和、略带暖调的蓝色。正文字体中唯一与茄子色形成色彩差异的选项。
- **链接悬停**（`{colors.link-hover}` — `#3860be`）：链接悬停状态使用的更饱和蓝色。

### 界面底色
- **画布白色**（`{colors.canvas}` — `#ffffff`）：默认内容界面底色。
- **Canvas Cream** (`{colors.canvas-cream}` — `#f4ede4`): 暖色调的浅米色，用于首屏渐变和功能条。增添编辑风格的温暖感。
- **Canvas Lavender** (`{colors.canvas-lavender}` — `#f9f0ff`): 浅薰衣草色调，用作次级按钮底色和柔和的分区条。
- **Surface Aubergine** (`{colors.surface-aubergine}` — `#4a154b`): 主要的薰衣草色再次用作底色 —— 用于定价层级、页脚、深色功能条。
- **Hairline** (`{colors.hairline}` — `#e6e6e6`): 1px 用于卡片和表格分隔线的边框。

### 文字
- **Ink** (`{colors.ink}` — `#1d1d1d`): 在浅色背景上的正文文本。接近纯黑。
- **Ink Mute** (`{colors.ink-mute}` — `#696969`): 次级文本、图注、辅助说明文字。
- **On Primary** (`{colors.on-primary}` — `#ffffff`): 在薰衣草色背景或填充式CTA上的文本。
- **On Aubergine Mute** (`{colors.on-aubergine-mute}` — `#d9bdde`): 在薰衣草色背景上的次级文本 —— 一种去饱和的紫罗兰色，呈现为柔和浅色。

### 语义色
- **Error** (`{colors.semantic-error}` — `#cc4117`): 表单错误和破坏性操作的颜色。
- **Success** (`{colors.semantic-success}` — `#007a5a`): 行内成功提示。

## 字体排版

> **中文导读**　标题样张使用 `Salesforce-Avant-Garde, system-ui, -apple-system, BlinkMacSystemFont, sans-serif`，字号 `64px`，字重 `700`，行高 `1.12`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xxl` | `Salesforce-Avant-Garde, system-ui, -apple-system, BlinkMacSystemFont, sans-serif` | `64px` | `700` | `1.12` | `-0.768px` |
| `display-xl` | `Salesforce-Avant-Garde, system-ui, -apple-system, BlinkMacSystemFont, sans-serif` | `58px` | `600` | `1.25` | `-0.464px` |
| `display-lg` | `Salesforce-Avant-Garde, system-ui, -apple-system, BlinkMacSystemFont, sans-serif` | `50px` | `700` | `1.12` | `-0.6px` |
| `display-md` | `Salesforce-Avant-Garde, system-ui, -apple-system, BlinkMacSystemFont, sans-serif` | `32px` | `700` | `1.25` | `-0.256px` |
| `heading-lg` | `Salesforce-Avant-Garde, system-ui, -apple-system, BlinkMacSystemFont, sans-serif` | `24px` | `700` | `1.33` | `-0.096px` |
| `heading-md` | `Salesforce-Avant-Garde, system-ui, -apple-system, BlinkMacSystemFont, sans-serif` | `22px` | `600` | `1.4` | `0` |
| `heading-sm` | `Salesforce-Avant-Garde, system-ui, -apple-system, BlinkMacSystemFont, sans-serif` | `18px` | `600` | `1.56` | `-0.0216px` |
| `body-lg` | `Salesforce-Sans, system-ui, -apple-system, sans-serif` | `18px` | `400` | `1.55` | `-0.0216px` |
| `body-md` | `Salesforce-Sans, system-ui, -apple-system, sans-serif` | `16px` | `400` | `1.55` | `0` |
| `body-strong` | `Salesforce-Sans, system-ui, -apple-system, sans-serif` | `16px` | `700` | `1.5` | `0.16px` |
| `button-lg` | `Salesforce-Sans, system-ui, -apple-system, sans-serif` | `18px` | `700` | `1.0` | `0` |
| `button-md` | `Salesforce-Sans, system-ui, -apple-system, sans-serif` | `16px` | `700` | `1.38` | `0.2px` |
| `button-cap` | `Salesforce-Sans, system-ui, -apple-system, sans-serif` | `14.4px` | `700` | `1.0` | `0.144px` |
| `caption` | `Salesforce-Sans, system-ui, -apple-system, sans-serif` | `14px` | `400` | `1.43` | `0.1px` |
| `micro-cap` | `Salesforce-Sans, system-ui, -apple-system, sans-serif` | `12px` | `700` | `1.0` | `0.96px` |

### 字体族

显示层级为 **Salesforce Avant Garde** —— 一种专有的人体主义无衬线字体，具有宽开口和略微几何化的特征。当不可用时，回退至系统字体堆栈 (`system-ui, -apple-system, BlinkMacSystemFont`)。

UI 层采用 **Salesforce Sans** —— 一种专有字体，用于正文、标题和按钮标签。 fallback 链路相同。

两种字体均为专有字体，不可自由获取。在显示和正文层级均使用 **Inter**（通过 Google Fonts 开源）对应字重进行替代 —— Inter 是两个层级中最为接近的开源替代方案。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xxl}` | 64px | 700 | 1.12 | -0.768px | 市场主视觉标题 |
| `{typography.display-xl}` | 58px | 600 | 1.25 | -0.464px | 小节开头标题 |
| `{typography.display-lg}` | 50px | 700 | 1.12 | -0.6px | 数据提示说明 |
| `{typography.display-md}` | 32px | 700 | 1.25 | -0.256px | 卡片/功能标题 |
| `{typography.heading-lg}` | 24px | 700 | 1.33 | -0.096px | 价格层级名称 |
| `{typography.heading-md}` | 22px | 600 | 1.4 | 0 | 子小节标题 |
| `{typography.heading-sm}` | 18px | 600 | 1.56 | -0.0216px | 精简卡片标题 |
| `{typography.body-lg}` | 18px | 400 | 1.55 | -0.0216px | 市场正文引导语 |
| `{typography.body-md}` | 16px | 400 | 1.55 | 0 | 默认 UI 正文 |
| `{typography.body-strong}` | 16px | 700 | 1.5 | 0.16px | 加粗正文 |
| `{typography.button-lg}` | 18px | 700 | 1.0 | 0 | 主视觉胶囊按钮标签 |
| `{typography.button-md}` | 16px | 700 | 1.38 | 0.2px | 标准胶囊按钮标签 |
| `{typography.button-cap}` | 14.4px | 700 | 1.0 | 0.144px | 精简胶囊标签 |
| `{typography.caption}` | 14px | 400 | 1.43 | 0.1px | 辅助文本、脚注 |
| `{typography.micro-cap}` | 12px | 700 | 1.0 | 0.96px | 所有大写标题 |

### 排版原则
- **显示区域字距紧凑。** 32 到 64px 尺寸之间采用负字距；该专有字体默认较宽，负字距使其呈现编辑性密度。
- **正文采用 1.55 行高。** 适度放松以提升营销可读性，但不会进入松散 / 1.7+ 的区域。
- **标题使用大写。** 所有标题均以大写呈现，字距根据尺寸采用正 0.96 到 0.144px 字距。

### 关于字体替代方案
使用 **Inter**（开源 Google 字体）用于显示和 UI 层级——700 字重、`-0.768px` 字距能很好地模拟品牌显示行为。为获得最佳品牌一致性，**Lato** 是一种更柔和的人文风格替代方案，适合用于正文尺寸。避免在正文使用系统 UI 字体——品牌微妙的温暖感在默认字重下会消失。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xs`（4px）、`sm`（8px）、`md`（12px）、`lg`（16px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xs` | `4px` |
| `sm` | `8px` |
| `md` | `12px` |
| `lg` | `16px` |
| `xl` | `20px` |
| `xxl` | `24px` |
| `huge` | `28px` |

### 间距系统
- **基础单位**：8px（含 4 / 12 / 16 / 20 / 24 / 28 子令牌，用于精细的垂直节奏）。
- **令牌**：`{spacing.xs}` 4px · `{spacing.sm}` 8px · `{spacing.md}` 12px · `{spacing.lg}` 16px · `{spacing.xl}` 20px · `{spacing.xxl}` 24px · `{spacing.huge}` 28px。
- **节区内边距**：在营销界面中为 64 到 96px；在交易页面中收紧至 48px。
- **卡片内部边距**：价格卡片为 32px；紫罗兰色带卡片为 48px。

### 网格与容器
- 首页页面中心位于一个 ~1240px 容器内，边缘溢出的粉质网格渐变从容器中逸出。
- 价格模块在 992 / 768 断点处按 4-up → 2-up → 1-up 缩放。
- 统计行：3 列网格，搭配巨大的 50px 藤蔓色数字显示。

### 空白空间设计哲学
粉质网格渐变填充营销页面大部分负空间——各区域显得开阔，却并非真正空白。在交易类页面中，渐变减弱，空白区域回归传统 48px-段的呼吸空间。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 | 平面 | 默认界面底色 |
| 1 | `box-shadow: rgba(0,0,0,0.1) 0 5px 20px 0` | 首屏中的浮动按钮 |
| 2 | `box-shadow: rgba(0,0,0,0.1) 0 0 32px 0` | 产品 UI 模拟组合图 |
| 3 | `box-shadow: rgba(0,0,0,0.2) 0 1px 10px 0` | 提示/通知组件边框 |
| 4 | `box-shadow: rgb(97,31,105) 0 0 0 1px inset` | 藤蔓色内嵌边框（按钮聚焦、特殊组件状态） |

### 装饰性深度
品牌的深度语言是 **粉质网格渐变**——以桃色、薰衣草、尘绿等色阶在大圆角下模糊融合，形成产品 UI 截图后方柔和的氛围背景。该渐变是品牌“无阴影的深度”表达：用户视觉上感知产品模拟图悬浮于发光背景之上，却无任何真实立体感。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（2px）、`sm`（4px）、`md`（8px）、`lg`（12px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `2px` |
| `sm` | `4px` |
| `md` | `8px` |
| `lg` | `12px` |
| `xl` | `16px` |
| `xxl` | `48px` |
| `pill` | `90px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 2px | 细线标签，状态胶囊（罕见） |
| `{rounded.sm}` | 4px | 表单输入项 |
| `{rounded.md}` | 8px | 紧凑型卡片铬色，视频帧 |
| `{rounded.lg}` | 12px | 中等尺寸卡片，次要底色 |
| `{rounded.xl}` | 16px | 价格卡片，功能卡片 |
| `{rounded.xxl}` | 48px | 数据标签背景 |
| `{rounded.pill}` | 90px | 所有按钮 |

### 摄影几何
品牌使用 **产品 UI 截图** 而非摄影。UI 模拟图置于浅网状渐变之上，比例约为 4:3，无阴影，但渐变提供用户预期的“抬升”效果。真实摄影仅出现在客户Logo条和偶尔的案例研究卡片中，且在 `{rounded.xl}` 容器内以全屏形式呈现。

## 组件与状态

> **中文导读**　以 `button-primary-pill` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“在线程中回复消息”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary-pill` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.pill} · 内边距 14px 28px` |
| `button-primary-pill-pressed` | `背景色 {colors.primary-press} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.pill} · 内边距 14px 28px` |
| `button-secondary-pill` | `背景色 {colors.canvas-lavender} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.pill} · 内边距 10px 30px` |
| `button-outline-aubergine` | `背景色 {colors.canvas} · 文字色 {colors.primary} · 排版 {typography.button-md} · 圆角 {rounded.pill} · 内边距 14px 28px` |
| `button-outline-on-aubergine` | `背景色 {colors.surface-aubergine} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.pill} · 内边距 14px 28px` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 10px 12px` |
| `pill-cap-shade` | `背景色 {colors.canvas-cream} · 文字色 {colors.ink} · 排版 {typography.micro-cap} · 圆角 {rounded.pill} · 内边距 4px 12px` |
| `card-pricing` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 32px` |
| `card-pricing-featured` | `背景色 {colors.surface-aubergine} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 32px` |
| `card-feature-cream` | `背景色 {colors.canvas-cream} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 32px` |
| `card-aubergine-band` | `背景色 {colors.surface-aubergine} · 文字色 {colors.on-primary} · 排版 {typography.body-lg} · 圆角 {rounded.xl} · 内边距 48px` |
| `card-stat` | `背景色 {colors.canvas} · 文字色 {colors.primary} · 排版 {typography.display-lg} · 圆角 {rounded.xl} · 内边距 32px` |
| `nav-bar-light` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 16px 24px` |
| `link-on-light` | `背景色 {colors.canvas} · 文字色 {colors.link-blue} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 0px` |
| `link-on-aubergine` | `背景色 {colors.surface-aubergine} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 0px` |
| `footer-aubergine` | `背景色 {colors.surface-aubergine} · 文字色 {colors.on-primary} · 排版 {typography.caption} · 圆角 {rounded.xs} · 内边距 32px 24px` |

### 按钮

**`button-primary-pill`** — 全局主导的 CTA 系统。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体 `{typography.button-md}`，内边距 `14px 28px`，圆角 `{rounded.pill}` 90px。
- 按下状态 `button-primary-pill-pressed` 将背景变为 `{colors.primary-press}`。

**`button-secondary-pill`** — 柔和的薰衣草色替代方案。
- 背景 `{colors.canvas-lavender}`，文字 `{colors.ink}`，内边距 `10px 30px`，保持胶囊形状。作为主操作深紫色胶囊的第二个操作使用。

**`button-outline-aubergine`** — 白色底面上的轮廓变体。
- 背景 `{colors.canvas}`，文字 `{colors.primary}`，2px 实线 `{colors.primary}` 边框，保持胶囊形状。

**`button-outline-on-aubergine`** — 深紫色底面上的轮廓变体。
- 背景 `{colors.surface-aubergine}`（表面透明叠加），文字 `{colors.on-primary}`，2px 实线 `{colors.on-primary}` 边框，保持胶囊形状。

### 卡片与容器

**`card-pricing`** — 标准定价层级卡片。
- 背景 `{colors.canvas}`，内边距 `{spacing.xxl}+`（32px），圆角 `{rounded.xl}` 16px，1px `{colors.hairline}` 边框。标题用 `{typography.heading-lg}`，价格用 `{typography.display-md}`，正文用 `{typography.body-md}`，CTA 固定在底部为 `button-primary-pill`。

**`card-pricing-featured`** — 反向茄子色的特色层级。
- 背景 `{colors.surface-aubergine}`，文字 `{colors.on-primary}`，其余与 `card-pricing` 相同。紫罗兰色填充是品牌的标志性高级层级选择。

**`card-feature-cream`** — 奶油色轨道上的特色说明卡片。
- 背景 `{colors.canvas-cream}`，文字 `{colors.ink}`，圆角 `{rounded.xl}`，内边距 32px。

**`card-aubergine-band`** — 大型横向带状卡片，填充为茄子色，常包含营销页面的结束 CTA。
- 背景 `{colors.surface-aubergine}`，文字 `{colors.on-primary}`，内边距 48px，圆角 `{rounded.xl}` 16px。

**`card-stat`** — 数据提示卡片。
- 背景 `{colors.canvas}`，文字 `{colors.primary}` 以 `{typography.display-lg}`（50px 深紫数字字体）呈现。包含一个百分比/数字，下方配有小副标题。

### 输入与表单

**`text-input`** — 标准表单字段。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-md}`，内边距 `10px 12px`，圆角 `{rounded.sm}` 4px，1px `{colors.hairline}` 边框。

### 导航

**`nav-bar-light`** — 所有营销页面顶部导航。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.lg} {spacing.xxl}`。左侧为标志文字，中间为导航项，右侧有两个胶囊按钮（`button-secondary-pill` 用于“登录”，`button-primary-pill` 用于“免费试用”）。

### 胶囊、标签和芯片

**`pill-cap-shade`** — 用于定价层级标题上方的细小全大写胶囊按钮。
- 背景 `{colors.canvas-cream}`，文字 `{colors.ink}`，字体 `{typography.micro-cap}`，内边距 `4px 12px`，圆角 `{rounded.pill}`。

### 标志性组件

**浅色网状渐变背景** — 粉色（`#fff0e6` 风格）+ 薰衣草色（`#e9d8ff`）+ 沙色绿色渐变模糊融合，置于首屏主视觉条之后。以 CSS 径向渐变堆叠实现，非单一图片。提供品牌深度与亮度，但不使用真实阴影。

**悬浮产品 UI 模拟图** — 产品截图置于 `{rounded.lg}`（12px）容器内，位于浅色网状渐变之上，无边框或阴影。渐变负责“悬浮”效果。

**紫罗兰色页脚条** — 每个营销页面均以全屏填充的 `card-aubergine-band` 结尾，包含白色文字的收尾 CTA。该条高度充足（桌面端约 480–600px），成为页面的标志性元素。

**`link-on-light`** — 正文中的行内链接，在浅色背景上。
- 文字 `{colors.link-blue}` 使用 `{typography.body-md}` 渲染。默认无下划线；悬停时通过链接悬停行为出现下划线。

**`link-on-aubergine`** — 位于aubergine背景内的链接。
- 文字 `{colors.on-primary}` 带有持续性下划线。

**`footer-aubergine`** — 全站页脚。
- 背景 `{colors.surface-aubergine}`，文字 `{colors.on-primary}` 使用 `{typography.caption}` 渲染，内边距 `{spacing.huge}+ {spacing.xxl}`（32px 24px）。包含 4–5 列的 `{colors.on-aubergine-mute}` 链接组、社交图标，以及底部一小行法律/版权信息。

## 设计建议与禁忌

> **中文导读**　应用到团队沟通时，保持“茄紫暖彩协作风”的视觉层次。用于单色终端前，先复核信息密度与主操作的可见性。

### 做
- 预留 `{colors.primary}` 深紫用于填充主操作按钮、主打定价层级以及结尾深紫条带——这是品牌的色彩一神论。
- 系统中所有按钮均使用 `{rounded.pill}` (90px) —— 严禁使用圆角矩形按钮。
- 将展示层级与负字距（`-0.768px` 为 64px）搭配；该专有字体需要字距拉伸。
- 首屏主视觉条带采用柔和网格渐变背景 + 浮动产品 UI 模拟图；渐变构成深度。
- 内联链接使用 `{colors.link-blue}` —— 这是唯一偏离深紫的色彩，也是品牌语调的一部分。

### 不做
- 不添加第三个强调色到系统中——深紫 + 蓝色链接组合已足够。
- 不将按钮内边距缩小至低于 `14px 28px` —— 过大的内边距胶囊形是品牌风格的一部分。
- 不将展示层级设置为默认字距（0）——缺少负字距时，标题会显得松散且未经雕琢。
- 不将产品 UI 截图置于卡片内——它们位于柔和网格渐变之上，绝不能嵌入 chrome 中。
- 不将深紫用于正文文本——它是界面底色和 CTA 颜色，而非正文字号下的字体颜色。
- 任何地方都不用方形按钮替代胶囊形。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 宽屏 | ≥ 1440px | 全屏覆盖的柔和网格首屏视觉；价格 4 级以上 |
| 台式机 | 1024–1440px | 默认内容最大宽度；价格 4 级以上 |
| 平板 | 768–1023px | 价格 2 级以上；产品 UI 模板裁剪至焦点面板 |
| 移动端 | < 768px | 价格 1 级以上；汉堡菜单；display-xxl 从 64 跳转至 40px |

### 触摸目标
- 圆角按钮因过度填充的几何结构，触达 ≥ 48×48px。符合 WCAG AAA 标准。
- 表单字段保持 44px 最小高度。

### 压缩策略
- 在断点间，层级显示阶梯式 64 → 50 → 32 → 28 → 24。
- 移动端过去尔网格渐变重新铺贴，防止渐变完全消失。
- 移动端浮动产品 UI 模板裁剪至最易操作的内层面板。
- 价格层级阶梯式 4 → 2 → 1；薰衣草色主打层级保持突出。
- 顶部导航在低于 768px 时折叠为汉堡菜单；菜单继承画布颜色。

### 图片行为
产品 UI 模板在桌面/平板/移动端均使用 `srcset` 进行裁剪；移动端裁剪聚焦于最易操作的内层面板，而非整体复合图缩小。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。
2. 直接引用组件名称和令牌（`{colors.primary}`，`{button-primary-pill}-pressed`，`{rounded.pill}`）。
3. 编辑完成后运行 `npx @google/design.md lint DESIGN.md`。
4. 新增变体作为独立条目添加。
5. 正文默认使用 `{typography.body-md}`；营销引导保留 `{typography.body-lg}`。
6. 保持茄子色按钮稀有——每个视口仅显示一个填充茄子色的按钮。
7. 将每个首屏元素与浅色网状渐变背景搭配；裸画布的首屏元素会显得品牌不一致。

## 设计词元原值

```yaml
---
version: alpha
name: Slacc-Inspired-design-analysis
description: An inspired interpretation of Slacc's design language — a workplace messaging brand built on a deep aubergine primary, with cream-lavender hero gradients, blue inline links, and pill CTAs. The system pairs a proprietary humanist sans for display with a separate utility sans for body, and stages product UI mockups inside soft pastel-mesh hero composites that act as both decoration and feature explanation.

colors:
  primary: "#4a154b"
  primary-deep: "#481a54"
  primary-press: "#611f69"
  primary-tint: "#592466"
  on-primary: "#ffffff"
  ink: "#1d1d1d"
  ink-mute: "#696969"
  link-blue: "#1264a3"
  link-hover: "#3860be"
  canvas: "#ffffff"
  canvas-cream: "#f4ede4"
  canvas-lavender: "#f9f0ff"
  surface-elev: "#ffffff"
  surface-aubergine: "#4a154b"
  hairline: "#e6e6e6"
  hairline-strong: "#000000"
  semantic-error: "#cc4117"
  semantic-success: "#007a5a"
  on-aubergine-mute: "#d9bdde"

typography:
  display-xxl:
    fontFamily: "Salesforce-Avant-Garde, system-ui, -apple-system, BlinkMacSystemFont, sans-serif"
    fontSize: 64px
    fontWeight: 700
    lineHeight: 1.12
    letterSpacing: -0.768px
  display-xl:
    fontFamily: "Salesforce-Avant-Garde, system-ui, -apple-system, BlinkMacSystemFont, sans-serif"
    fontSize: 58px
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: -0.464px
  display-lg:
    fontFamily: "Salesforce-Avant-Garde, system-ui, -apple-system, BlinkMacSystemFont, sans-serif"
    fontSize: 50px
    fontWeight: 700
    lineHeight: 1.12
    letterSpacing: -0.6px
  display-md:
    fontFamily: "Salesforce-Avant-Garde, system-ui, -apple-system, BlinkMacSystemFont, sans-serif"
    fontSize: 32px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: -0.256px
  heading-lg:
    fontFamily: "Salesforce-Avant-Garde, system-ui, -apple-system, BlinkMacSystemFont, sans-serif"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.33
    letterSpacing: -0.096px
  heading-md:
    fontFamily: "Salesforce-Avant-Garde, system-ui, -apple-system, BlinkMacSystemFont, sans-serif"
    fontSize: 22px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  heading-sm:
    fontFamily: "Salesforce-Avant-Garde, system-ui, -apple-system, BlinkMacSystemFont, sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.56
    letterSpacing: -0.0216px
  body-lg:
    fontFamily: "Salesforce-Sans, system-ui, -apple-system, sans-serif"
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: -0.0216px
  body-md:
    fontFamily: "Salesforce-Sans, system-ui, -apple-system, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: 0
  body-strong:
    fontFamily: "Salesforce-Sans, system-ui, -apple-system, sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.5
    letterSpacing: 0.16px
  button-lg:
    fontFamily: "Salesforce-Sans, system-ui, -apple-system, sans-serif"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: 0
  button-md:
    fontFamily: "Salesforce-Sans, system-ui, -apple-system, sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.38
    letterSpacing: 0.2px
  button-cap:
    fontFamily: "Salesforce-Sans, system-ui, -apple-system, sans-serif"
    fontSize: 14.4px
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: 0.144px
  caption:
    fontFamily: "Salesforce-Sans, system-ui, -apple-system, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
    letterSpacing: 0.1px
  micro-cap:
    fontFamily: "Salesforce-Sans, system-ui, -apple-system, sans-serif"
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: 0.96px

rounded:
  xs: 2px
  sm: 4px
  md: 8px
  lg: 12px
  xl: 16px
  xxl: 48px
  pill: 90px

spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 20px
  xxl: 24px
  huge: 28px

components:
  button-primary-pill:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.pill}"
    padding: 14px 28px
  button-primary-pill-pressed:
    backgroundColor: "{colors.primary-press}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.pill}"
    padding: 14px 28px
  button-secondary-pill:
    backgroundColor: "{colors.canvas-lavender}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.pill}"
    padding: 10px 30px
  button-outline-aubergine:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.pill}"
    padding: 14px 28px
  button-outline-on-aubergine:
    backgroundColor: "{colors.surface-aubergine}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.pill}"
    padding: 14px 28px
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 10px 12px
  pill-cap-shade:
    backgroundColor: "{colors.canvas-cream}"
    textColor: "{colors.ink}"
    typography: "{typography.micro-cap}"
    rounded: "{rounded.pill}"
    padding: 4px 12px
  card-pricing:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: 32px
  card-pricing-featured:
    backgroundColor: "{colors.surface-aubergine}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: 32px
  card-feature-cream:
    backgroundColor: "{colors.canvas-cream}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: 32px
  card-aubergine-band:
    backgroundColor: "{colors.surface-aubergine}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-lg}"
    rounded: "{rounded.xl}"
    padding: 48px
  card-stat:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.display-lg}"
    rounded: "{rounded.xl}"
    padding: 32px
  nav-bar-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: 16px 24px
  link-on-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.link-blue}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: 0px
  link-on-aubergine:
    backgroundColor: "{colors.surface-aubergine}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: 0px
  footer-aubergine:
    backgroundColor: "{colors.surface-aubergine}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
    padding: 32px 24px
---
```
