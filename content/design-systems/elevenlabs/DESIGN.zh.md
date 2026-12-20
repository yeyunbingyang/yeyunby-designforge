# ElevenLabs · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　浅灰背景包住柔和渐变波形，播放位置用深色竖线标记。试听与编辑共用一条时间轴。

ElevenLabs 读起来像一本安静的印刷类杂志，恰好是一款语音AI产品。页面底色为浅米白 `{colors.canvas}` (#f5f5f5)，搭配温暖的近黑色墨迹 `{colors.ink}` (#0c0a09)。品牌调性是 **摄影感，而非色彩感**：柔和的粉彩大气渐变球体（薄荷绿、桃色、薰衣草、天空蓝、玫瑰色）在页面中漂浮，成为唯一的“色彩”时刻。没有霓虹强调色，没有饱和的主操作按钮颜色，也没有深色画布的工具类氛围。

字体搭配使用 **Waldenburg Light**（自定义衬线字体，字重 300）用于展示，**Inter** 用于正文、导航和字幕。展示字重 300 是编辑风格的标志——从不加粗，从不厚重。

主操作按钮设计克制：近黑色墨迹的胶囊形按钮（`{component.button-primary}`）为主，透明轮廓（`{component.button-outline}`）为次。品牌信任摄影氛围与适度的字重来承载品牌表达。

**关键特性：**
- 浅米白画布，温暖的近黑色墨迹。没有饱和的主操作按钮颜色。
- 唯一主操作：近黑色墨迹的胶囊形按钮 `{rounded.pill}`。大气渐变传递视觉品牌张力。
- 展示部分使用 Waldenburg Light 字重 300 —— 像杂志编辑的语气。
- 正文使用 Inter 字重 400，字间距适度（+0.15-0.18px）。
- 水彩渐变球体 (5 tokens: mint, peach, lavender, sky, rose) 仅用于营造氛围的品牌装饰。
- 软胶囊形状 (`{rounded.pill}` 用于主操作按钮，`{rounded.xl}` 用于卡片)。
- 96px 段落节奏。

## 配色

> **中文导读**　先看主色 `#292524`，再对照以下色值在背景、文字和操作中的分工。`primary`（#292524）、`primary-active`（#0c0a09）、`ink`（#0c0a09）、`body`（#4e4e4e）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#292524` | `主要操作` |
| `primary-active` | `#0c0a09` | `主要操作` |
| `ink` | `#0c0a09` | `文字与图形` |
| `body` | `#4e4e4e` | `正文` |
| `body-strong` | `#292524` | `正文` |
| `muted` | `#777169` | `次要信息` |
| `muted-soft` | `#a8a29e` | `次要信息` |
| `hairline` | `#e7e5e4` | `细边线` |
| `hairline-soft` | `#f0efed` | `细边线` |
| `hairline-strong` | `#d6d3d1` | `细边线` |
| `canvas` | `#f5f5f5` | `画布` |
| `canvas-soft` | `#fafafa` | `画布` |
| `canvas-deep` | `#0c0a09` | `画布` |
| `surface-card` | `#ffffff` | `界面表面` |
| `surface-strong` | `#f0efed` | `界面表面` |
| `surface-dark` | `#0c0a09` | `界面表面` |
| `surface-dark-elevated` | `#1c1917` | `界面表面` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-dark-soft` | `#a8a29e` | `对应背景上的前景色` |
| `gradient-mint` | `#a7e5d3` | `渐变` |
| `gradient-peach` | `#f4c5a8` | `渐变` |
| `gradient-lavender` | `#c8b8e0` | `渐变` |
| `gradient-sky` | `#a8c8e8` | `渐变` |
| `gradient-rose` | `#e8b8c4` | `渐变` |
| `semantic-error` | `#dc2626` | `语义状态` |
| `semantic-success` | `#16a34a` | `语义状态` |

### 品牌与强调色
- **Ink Primary** (`{colors.primary}` — #292524): 主操作色 — 温暖的近黑色胶囊。使用极少。
- **Ink Primary Active** (`{colors.primary-active}` — #0c0a09): 按下状态。

### 界面底色
- **Canvas** (`{colors.canvas}` — #f5f5f5): 浅米色页面底色。
- **Canvas Soft** (`{colors.canvas-soft}` — #fafafa): 更浅的带状区域，用于微妙的交替部分。
- **Canvas Deep** (`{colors.canvas-deep}` — #0c0a09): 与 Ink 相同，用于罕见的深色模式首屏（Agents 页面）。
- **Surface Card** (`{colors.surface-card}` — #ffffff): 纯白色卡片。
- **Surface Strong** (`{colors.surface-strong}` — #f0efed): 标签、语音图标面板。
- **Surface Dark** (`{colors.surface-dark}` — #0c0a09): 深色首屏/主操作按钮背景。
- **Surface Dark Elevated** (`{colors.surface-dark-elevated}` — #1c1917): 深色背景上的卡片。

### 轻线
- **Hairline** (`{colors.hairline}` — #e7e5e4): 默认 1px 分隔线。
- **Hairline Soft** (`{colors.hairline-soft}` — #f0efed): 更浅的分隔线。
- **Hairline Strong** (`{colors.hairline-strong}` — #d6d3d1): 更明显的面板边框。

### 文字
- **Ink** (`{colors.ink}` — #0c0a09): 显示文本、主要正文。
- **Body** (`{colors.body}` — #4e4e4e): 默认运行文本。
- **Body Strong** (`{colors.body-strong}` — #292524): 与主色相同 — 强调。
- **Muted** (`{colors.muted}` — #777169): 副标题。
- **Muted Soft** (`{colors.muted-soft}` — #a8a29e): 禁用文本。
- **On Primary** (`{colors.on-primary}` — #ffffff): 白色文本在墨色胶囊上。
- **On Dark** (`{colors.on-dark}` — #ffffff): 白色文本在深色首屏上。
- **On Dark Soft** (`{colors.on-dark-soft}` — #a8a29e): 淡灰白色在深色背景上。

### 大气渐变停点（签名设计）
- **Gradient Mint** (`{colors.gradient-mint}` — #a7e5d3): 绿色气球。
- **Gradient Peach** (`{colors.gradient-peach}` — #f4c5a8): 桃色气球。
- **Gradient Lavender** (`{colors.gradient-lavender}` — #c8b8e0): 紫罗兰色气球。
- **Gradient Sky** (`{colors.gradient-sky}` — #a8c8e8): 天蓝色气球。
- **Gradient Rose** (`{colors.gradient-rose}` — #e8b8c4): 玫瑰色气球。

这些仅作为软径向渐变大气气球出现在 `{component.gradient-orb-card}` 内部，以及作为首屏文案背后的氛围绽放效果。绝不作为按钮填充，也不作为文本颜色。

### 语义色
- **Success** (`{colors.semantic-success}` — #16a34a): 确认状态。
- **Error** (`{colors.semantic-error}` — #dc2626): 验证错误。

## 字体排版

> **中文导读**　标题样张使用 `'Waldenburg', 'Times New Roman', serif`，字号 `64px`，字重 `300`，行高 `1.05`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-mega` | `'Waldenburg', 'Times New Roman', serif` | `64px` | `300` | `1.05` | `-1.92px` |
| `display-xl` | `'Waldenburg', serif` | `48px` | `300` | `1.08` | `-0.96px` |
| `display-lg` | `'Waldenburg', serif` | `36px` | `300` | `1.17` | `-0.36px` |
| `display-md` | `'Waldenburg', serif` | `32px` | `300` | `1.13` | `-0.32px` |
| `display-sm` | `'Waldenburg', serif` | `24px` | `300` | `1.2` | `0` |
| `title-md` | `'Inter', sans-serif` | `20px` | `500` | `1.35` | `0` |
| `title-sm` | `'Inter', sans-serif` | `18px` | `500` | `1.44` | `0.18px` |
| `body-md` | `'Inter', sans-serif` | `16px` | `400` | `1.5` | `0.16px` |
| `body-strong` | `'Inter', sans-serif` | `16px` | `500` | `1.5` | `0.16px` |
| `body-sm` | `'Inter', sans-serif` | `15px` | `400` | `1.47` | `0.15px` |
| `caption` | `'Inter', sans-serif` | `14px` | `400` | `1.5` | `0` |
| `caption-uppercase` | `'Inter', sans-serif` | `12px` | `600` | `1.4` | `0.96px` |
| `button` | `'Inter', sans-serif` | `15px` | `500` | `1.0` | `0` |
| `nav-link` | `'Inter', sans-serif` | `15px` | `500` | `1.4` | `0` |

### 字体族
**Waldenburg Light** 是授权的显示衬线字体，字重 300。**Inter** 用于正文、导航、字幕和按钮。备用字体：Waldenburg 用 `'Times New Roman', serif`，Inter 用 `sans-serif`。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-mega}` | 64px | 300 | 1.05 | -1.92px | 首屏主视觉 h1 |
| `{typography.display-xl}` | 48px | 300 | 1.08 | -0.96px | 附属主视觉 |
| `{typography.display-lg}` | 36px | 300 | 1.17 | -0.36px | 段落标题 |
| `{typography.display-md}` | 32px | 300 | 1.13 | -0.32px | 子段落标题 |
| `{typography.display-sm}` | 24px | 300 | 1.2 | 0 | 卡片组标题 |
| `{typography.title-md}` | 20px | 500 | 1.35 | 0 | 组件标题 — Inter |
| `{typography.title-sm}` | 18px | 500 | 1.44 | 0.18px | 列表标签 |
| `{typography.body-md}` | 16px | 400 | 1.5 | 0.16px | 默认正文 — Inter |
| `{typography.body-strong}` | 16px | 500 | 1.5 | 0.16px | 加粗正文 |
| `{typography.body-sm}` | 15px | 400 | 1.47 | 0.15px | 底部正文 |
| `{typography.caption}` | 14px | 400 | 1.5 | 0 | 图片说明 |
| `{typography.caption-uppercase}` | 12px | 600 | 1.4 | 0.96px | 段落标签、徽章 |
| `{typography.button}` | 15px | 500 | 1.0 | 0 | CTA 胶囊按钮 |
| `{typography.nav-link}` | 15px | 500 | 1.4 | 0 | 顶部导航菜单 |

### 排版原则
- **显示字重保持为 300。** Waldenburg Light 是编辑风格签名。绝不使用粗体显示文本。
- **正文采用轻微字距。** Inter 字体 +0.15 到 0.18px 字距 — 相比默认 Inter 略宽松，以营造更符合编辑风格的视觉效果。
- **显示区域负字距。** Waldenburg 在显示尺寸下将 -0.32px 缩进至 -1.92px。

### 关于字体替代方案
Waldenburg 有授权。开源替代方案：**EB Garamond** 字重 300（更具人文主义风格）或 **GT Sectra**（更接近 Waldenburg 的现代感）。正文直接使用 Inter —— 这是 ElevenLabs 所使用的同一字体族。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（4px）、`xs`（8px）、`sm`（12px）、`base`（16px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `4px` |
| `xs` | `8px` |
| `sm` | `12px` |
| `base` | `16px` |
| `md` | `20px` |
| `lg` | `24px` |
| `xl` | `32px` |
| `xxl` | `48px` |
| `section` | `96px` |

### 间距系统
- **基线单位：** 4px。
- **代币：** `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.base}` 16px · `{spacing.md}` 20px · `{spacing.lg}` 24px · `{spacing.xl}` 32px · `{spacing.xxl}` 48px · `{spacing.section}` 96px。
- **段落间距：** 96px。

### 网格与容器
- 最大内容宽度：约 1200px。
- 编辑正文：12 列网格。
- 特性卡片网格：桌面端首屏分屏为 2 列以上，优势网格为 3 列以上。
- 页脚：桌面端为 5 列。

### 空白空间设计哲学
丰富的编辑节奏 —— 像印刷杂志的感觉。各板块之间间距为 96px；板块内的卡片间距较近（16 到 24px 间距）。大气渐变球占据充足的呼吸空间，且不与文字内容产生竞争。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

系统采用 **极细线 + 软阴影**。卡片通过 1px 极细线和单层微妙阴影悬浮于浅米色背景之上。大气纵深感来自渐变球。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 平面（背景） | `{colors.canvas}` (#f5f5f5) | 正文板块、页脚 |
| 卡片 | `{colors.surface-card}` (#ffffff) | 内容卡片 |
| 极细线边框 | 1px `{colors.hairline}` | 卡片轮廓 |
| 软阴影 | `0 4px 16px rgba(0, 0, 0, 0.04)` | 悬停卡片（单层阴影） |
| 渐变球 | 径向渐变，使用其中一种 `{colors.gradient-*}` | 大气纵深感 —— 卡片表面永不出现 |

### 装饰性深度
- **柔和渐变气泡** 是品牌的最强氛围图案。在青绿、桃粉、薰衣草、天蓝或玫瑰色中呈现柔和的径向扩散，贯穿首屏带和功能区域，不包含任何内容 —— 它们纯粹是氛围。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（4px）、`sm`（6px）、`md`（8px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `4px` |
| `sm` | `6px` |
| `md` | `8px` |
| `lg` | `12px` |
| `xl` | `16px` |
| `xxl` | `24px` |
| `pill` | `9999px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 保留 |
| `{rounded.xs}` | 4px | 行内标签 |
| `{rounded.sm}` | 6px | 紧凑行 |
| `{rounded.md}` | 8px | 输入表单 |
| `{rounded.lg}` | 12px | 紧凑卡片 |
| `{rounded.xl}` | 16px | 功能卡片、定价层级 |
| `{rounded.xxl}` | 24px | 渐变气泡卡片（超软） |
| `{rounded.pill}` | 9999px | 所有操作按钮、徽章 |
| `{rounded.full}` | 9999px | 语音图标圆圈、头像 |

## 组件与状态

> **中文导读**　以 `top-nav` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“旁白节奏试听”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `top-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.nav-link} · 高度 64px` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 10px 20px · 高度 40px` |
| `button-primary-active` | `背景色 {colors.primary-active} · 文字色 {colors.on-primary} · 圆角 {rounded.pill}` |
| `button-outline` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 9px 19px · 高度 40px` |
| `button-tertiary-text` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button}` |
| `hero-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-mega} · 内边距 96px` |
| `gradient-orb-card` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 圆角 {rounded.xxl} · 内边距 32px` |
| `feature-card` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.title-md} · 圆角 {rounded.xl} · 内边距 24px` |
| `product-card-stack` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 0` |
| `voice-row` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.body-md} · 内边距 12px 0` |
| `voice-icon-circular` | `背景色 {colors.surface-strong} · 圆角 {rounded.full} · size 32px` |
| `pricing-tier-card` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 32px` |
| `pricing-tier-featured` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 32px` |
| `text-input` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 12px 16px · 高度 44px` |
| `badge-pill` | `背景色 {colors.surface-strong} · 文字色 {colors.ink} · 排版 {typography.caption-uppercase} · 圆角 {rounded.pill} · 内边距 4px 10px` |
| `cta-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-lg} · 内边距 96px` |
| `testimonial-card` | `背景色 {colors.surface-card} · 文字色 {colors.body} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 32px` |
| `audio-waveform-card` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 圆角 {rounded.xl} · 内边距 24px` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-sm} · 内边距 64px 48px` |
| `footer-link` | `背景色 transparent · 文字色 {colors.body} · 排版 {typography.body-sm}` |

### 顶部导航

**`top-nav`** — 背景 `{colors.canvas}`，文字 `{colors.ink}`，高度 64px。布局：ElevenLabs 品牌标识居左，主水平菜单（创意 / 代理 / 视频 / 定价 / 企业 / 文档），登录 + “免费试用” 主操作按钮居右。

### 按钮

**`button-primary`** — 接近黑色的墨色胶囊。背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体 `{typography.button}`（15px / 500），内边距 10px × 20px，高度 40px，圆角 `{rounded.pill}`。

**`button-primary-active`** — 点击状态。背景 `{colors.primary-active}`。

**`button-outline`** — 透明胶囊，带有 1px 墨色边框。背景透明，文字 `{colors.ink}`，1px `{colors.hairline-strong}` 边框。

**`button-tertiary-text`** — 行内墨色文字链接。

### 首屏与氛围设计

**`hero-band`** — 背景 `{colors.canvas}`，全宽展示标题使用 `{typography.display-mega}`（64px / 300 / -1.92px），副标题使用 `{typography.body-md}`，两个操作按钮，以及居中标题后方的氛围渐变气泡。

**`gradient-orb-card`** — 一个大型卡片，中央显示文案，背后带有柔和的径向渐变球形。背景 `{colors.canvas-soft}`，圆角 `{rounded.xxl}`（24px），内边距 32px。每个变体使用五个渐变色标之一（`gradient-mint`、`gradient-peach`、`gradient-lavender`、`gradient-sky`、`gradient-rose`）。

**`audio-waveform-card`** — 一个波形可视化卡片。背景 `{colors.surface-card}`，圆角 `{rounded.xl}`，内边距 24px。包含播放按钮 + 波形图标 + 语音元数据。

### 卡片

**`feature-card`** — 2 列或 3 列网格。背景 `{colors.surface-card}`，文字 `{colors.ink}`，圆角 `{rounded.xl}`，内边距 24px，1px 线条边框。

**`product-card-stack`** — 堆叠的产品预览卡片。背景 `{colors.surface-card}`，圆角 `{rounded.xl}`，无内边距（子元素填充卡片边缘至边缘）。

**`testimonial-card`** — 引用卡片。背景 `{colors.surface-card}`，文字 `{colors.body}`，圆角 `{rounded.xl}`，内边距 32px。

### 语音库

**`voice-row`** — 语音列表中的横向行。背景透明，1px细线分隔线。布局：左侧 32px 圆形语音图标（`{component.voice-icon-circular}`），语音名称 + 强调色堆叠，右侧可选的预览按钮。

**`voice-icon-circular`** — 背景 `{colors.surface-strong}`，圆角 `{rounded.full}`，直径 32px。包含首字母或语音图标。

### 价格

**`pricing-tier-card`** — 背景 `{colors.surface-card}`，圆角 `{rounded.xl}`，内边距 32px，1px细线边框。

**`pricing-tier-featured`** — 特色层级反转。背景 `{colors.surface-dark}`，文字 `{colors.on-dark}`。相同形状，深色反转。

### 表单与标签

**`text-input`** — 背景 `{colors.surface-card}`，文字 `{colors.ink}`，圆角 `{rounded.md}`（8px），内边距 12px × 16px，高度 44px，1px `{colors.hairline-strong}` 边框。聚焦时，边框变粗为 2px 墨色。

**`badge-pill`** — 背景 `{colors.surface-strong}`，文字 `{colors.ink}`，字型 `{typography.caption-uppercase}`，圆角 `{rounded.pill}`，内边距 4px × 10px。

### CTA / 页脚

**`cta-band`** — 页脚前部分。背景 `{colors.canvas}`，居中显示标题于 `{typography.display-lg}`，单个墨色胶囊型 CTA。96px 内边距。

**`footer`** — 闭合页脚。背景 `{colors.canvas}`，文字 `{colors.body}`。5 列链接列表。64×48px 内边距。

**`footer-link`** — 背景透明，文字 `{colors.body}`，字体 `{typography.body-sm}`。

## 设计建议与禁忌

> **中文导读**　应用到音频工具时，保持“浅灰柔光渐变球体”的视觉层次。用于密集表格前，先复核信息密度与主操作的可见性。

### 做
- 保留 `{colors.primary}`（墨色胶囊）用于主要 CTA。
- 所有展示标题使用 Waldenburg Light 字重 300，绝不加粗。
- 正文使用 Inter 字体，+0.15-0.18px 字距 —— 编辑语体。
- 仅作为装饰使用大气渐变球体（薄荷/桃色/薰衣草/天空/玫瑰）。
- 所有 CTA 和徽章均使用胶囊形状。

### 不做
- 不引入饱和的品牌行动色。仅墨色胶囊为 CTA 颜色。
- 不对展示文案加粗。展示文本保持字重 300 —— 加粗会使品牌语调从编辑型转向消费者营销型。
- 不将渐变球体用于按钮填充、文字颜色或组件背景。它们仅为氛围装饰。
- 不在 CTA 上使用锐利的 `{rounded.none}`（0px）。胶囊几何形状是品牌按钮。
- 不将正文 Inter 字重降至 300 以匹配 Waldenburg —— 正文保持 400/500 以确保可读性。
- 不从第三方组件（Cookie 同意、OneTrust）中提取 CTA 颜色。品牌 CTA 颜色应是实际产品 CTA 中显示的颜色。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 640px | 首屏 h1 64→32px；功能卡片 1行以上；导航汉堡菜单；渐变气泡缩小。|
| 平板端 | 640–1024px | 首屏 h1 48px；功能卡片 2行以上。|
| 台式机端 | 1024–1280px | 全屏首屏 h1 64px；功能卡片 3行以上。|
| 宽屏 | > 1280px | 内容高度限制在 1200px。|

### 触摸目标
- 主操作胶囊按钮高度为 40px — 符合 WCAG AA 标准，为 AAA 标准预留内边距。
- 语音图标圆圈 32px — 带内边距的行创建有效的 48px 点击区域。

### 压缩策略
- 视口宽度低于 768px 时，顶部导航收起为汉堡菜单。
- 功能网格：3-up → 2-up → 1-up。
- 渐变气泡在每个断点处直径减小，但永不消失。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 每次只调整一个组件。
2. 行动按钮默认为`{rounded.pill}`。卡片使用`{rounded.xl}`（16px）。
3. 变体作为独立条目存在。
4. 统一使用 `{token.refs}`，不直接写入十六进制色值。
5. 不记录悬停状态。
6. Waldenburg 300 用于显示，Inter 400/500 用于正文。
7. 渐变圆球用于大气装饰。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- Waldenburg 是授权字体；EB Garamond / GT Sectra 是已记录的替代字体。
- 动画时长（气泡漂移、波形脉动、首屏入场）超出范围。
- 产品内界面（语音库编辑器、代理游乐场）仅部分通过营销草图体现。
- 超出聚焦范围的表单验证状态在捕获界面中不可见。

## 设计词元原值

```yaml
---
version: alpha
name: ElevenLabs-design-analysis
description: "A voice-AI brand whose marketing surfaces read like a quietly editorial print magazine. The base canvas is off-white (`#f5f5f5`) holding warm near-black ink (`#292524`); the brand voltage is photographic, not chromatic — soft pastel atmospheric gradient orbs (mint → peach → lavender → sky) drift through the page as the only \"color\" moments. Display runs Waldenburg Light at weight 300 — the editorial signature. Inter carries body, navigation, captions. CTAs are subtle: a near-black ink pill is the primary, a transparent outline is the secondary. The brand trusts atmospheric photography and modest type weights to do all of the brand work; there is no neon accent, no saturated CTA color, no developer-tools dark canvas."

colors:
  primary: "#292524"
  primary-active: "#0c0a09"
  ink: "#0c0a09"
  body: "#4e4e4e"
  body-strong: "#292524"
  muted: "#777169"
  muted-soft: "#a8a29e"
  hairline: "#e7e5e4"
  hairline-soft: "#f0efed"
  hairline-strong: "#d6d3d1"
  canvas: "#f5f5f5"
  canvas-soft: "#fafafa"
  canvas-deep: "#0c0a09"
  surface-card: "#ffffff"
  surface-strong: "#f0efed"
  surface-dark: "#0c0a09"
  surface-dark-elevated: "#1c1917"
  on-primary: "#ffffff"
  on-dark: "#ffffff"
  on-dark-soft: "#a8a29e"
  gradient-mint: "#a7e5d3"
  gradient-peach: "#f4c5a8"
  gradient-lavender: "#c8b8e0"
  gradient-sky: "#a8c8e8"
  gradient-rose: "#e8b8c4"
  semantic-error: "#dc2626"
  semantic-success: "#16a34a"

typography:
  display-mega:
    fontFamily: "'Waldenburg', 'Times New Roman', serif"
    fontSize: 64px
    fontWeight: 300
    lineHeight: 1.05
    letterSpacing: -1.92px
  display-xl:
    fontFamily: "'Waldenburg', serif"
    fontSize: 48px
    fontWeight: 300
    lineHeight: 1.08
    letterSpacing: -0.96px
  display-lg:
    fontFamily: "'Waldenburg', serif"
    fontSize: 36px
    fontWeight: 300
    lineHeight: 1.17
    letterSpacing: -0.36px
  display-md:
    fontFamily: "'Waldenburg', serif"
    fontSize: 32px
    fontWeight: 300
    lineHeight: 1.13
    letterSpacing: -0.32px
  display-sm:
    fontFamily: "'Waldenburg', serif"
    fontSize: 24px
    fontWeight: 300
    lineHeight: 1.2
    letterSpacing: 0
  title-md:
    fontFamily: "'Inter', sans-serif"
    fontSize: 20px
    fontWeight: 500
    lineHeight: 1.35
    letterSpacing: 0
  title-sm:
    fontFamily: "'Inter', sans-serif"
    fontSize: 18px
    fontWeight: 500
    lineHeight: 1.44
    letterSpacing: 0.18px
  body-md:
    fontFamily: "'Inter', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0.16px
  body-strong:
    fontFamily: "'Inter', sans-serif"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0.16px
  body-sm:
    fontFamily: "'Inter', sans-serif"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.47
    letterSpacing: 0.15px
  caption:
    fontFamily: "'Inter', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  caption-uppercase:
    fontFamily: "'Inter', sans-serif"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0.96px
    textTransform: uppercase
  button:
    fontFamily: "'Inter', sans-serif"
    fontSize: 15px
    fontWeight: 500
    lineHeight: 1.0
    letterSpacing: 0
  nav-link:
    fontFamily: "'Inter', sans-serif"
    fontSize: 15px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0

rounded:
  none: 0px
  xs: 4px
  sm: 6px
  md: 8px
  lg: 12px
  xl: 16px
  xxl: 24px
  pill: 9999px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  base: 16px
  md: 20px
  lg: 24px
  xl: 32px
  xxl: 48px
  section: 96px

components:
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.nav-link}"
    height: 64px
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 10px 20px
    height: 40px
  button-primary-active:
    backgroundColor: "{colors.primary-active}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.pill}"
  button-outline:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 9px 19px
    height: 40px
  button-tertiary-text:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.button}"
  hero-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-mega}"
    padding: 96px
  gradient-orb-card:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xxl}"
    padding: 32px
  feature-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.title-md}"
    rounded: "{rounded.xl}"
    padding: 24px
  product-card-stack:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: 0
  voice-row:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    padding: 12px 0
  voice-icon-circular:
    backgroundColor: "{colors.surface-strong}"
    rounded: "{rounded.full}"
    size: 32px
  pricing-tier-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: 32px
  pricing-tier-featured:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: 32px
  text-input:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 12px 16px
    height: 44px
  badge-pill:
    backgroundColor: "{colors.surface-strong}"
    textColor: "{colors.ink}"
    typography: "{typography.caption-uppercase}"
    rounded: "{rounded.pill}"
    padding: 4px 10px
  cta-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-lg}"
    padding: 96px
  testimonial-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.body}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: 32px
  audio-waveform-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    padding: 24px
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
    padding: 64px 48px
  footer-link:
    backgroundColor: transparent
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
---
```
