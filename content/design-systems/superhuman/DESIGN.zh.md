# Superhuman · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　紫色光晕集中在暗色快捷操作区，发件人和标题采用清晰的双层信息结构。

超人类的营销页面采用一种编辑性深色基调：深靛蓝色背景 `{colors.primary}` (`#1b1938`) 上叠加一层柔和的紫罗兰与天空氛围背景，以及一个半溢出的肖像主体（通常为人物望向画面外，于黄昏时分拍摄）。标题使用 `{typography.display-xxl}`（Super Sans VF 字体，64px / 字重 540），负字距，白色文字置于靛蓝色背景上。每个板块均设置一个圆形矩形主操作按钮——仅一个，绝不出现两个或三个。

每页正文切换为白色。`{colors.canvas}` (`#ffffff`) 位于首屏下方，正文采用 `{colors.ink}`（`#292827` — 一种略带暖调的深灰，绝不用纯黑色），功能行交替使用白色与 `{colors.canvas-soft}`（几乎无色的浅灰）。价格层级置于该白色背景上；其中主打层级翻转为深靛蓝色，完成品牌二元对立的视觉结构。

每页以一个**深青色 CTA 板块**结尾 (`{colors.surface-teal-deep}` — `#0e3030`)。青色是唯一的色彩点缀：浓郁、近乎纯黑的绿蓝色，打破了本应仅为靛蓝与白色构成的单调页面。该青色板块始终包含一个结尾 CTA 按钮，使用 `{typography.display-lg}` 字体，搭配一个白色胶囊形按钮。

字体采用 **Super Sans VF** — 一款专有可变显示无衬线字体 — 在不寻常的中等字重下使用（460、540、600）。可变轴让品牌能够选择精确的子默认字重，使其读起来比典型的 400/500/700 SaaS 字体更温暖、更有人情味。显示尺寸采用负字间距（-1.32px 至 -0.315px），根据尺寸变化；行高异常紧凑（0.96 在 48px 显示尺寸上）。

**关键特性：**
- 三画布系统：首屏使用靛蓝海军（`{colors.primary}`），正文使用白色（`{colors.canvas}`），结尾CTA使用深青绿（`{colors.surface-teal-deep}`）。
- 首屏中采用半溢出的竖版人物主体，搭配紫天背景 — 品牌反复使用人物偏离画面的视觉元素。
- 每个板块仅设置一个CTA；营销页面从不堆叠操作。
- Super Sans VF 在子默认字重下使用（460、540、600）—— 品牌的字体温暖风格标志。
- 显示尺寸上行高异常紧凑（0.96）—— 垂直压缩作为编辑密度的体现。
- 正文墨色采用偏暖灰色（`#292827`）—— 从不使用纯黑色；品牌体现的低调温暖。
- 首屏CTA采用浅紫的胶囊形（`{colors.surface-violet-soft}`）；其余位置均采用圆角矩形CTA。

## 配色

> **中文导读**　先看主色 `#1b1938`，再对照以下色值在背景、文字和操作中的分工。`primary`（#1b1938）、`primary-deep`（#0e0c1f）、`on-primary`（#ffffff）、`ink`（#292827）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#1b1938` | `主要操作` |
| `primary-deep` | `#0e0c1f` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `ink` | `#292827` | `文字与图形` |
| `ink-mute` | `#73706d` | `文字与图形` |
| `ink-faint` | `#9a9794` | `文字与图形` |
| `canvas` | `#ffffff` | `画布` |
| `canvas-soft` | `#fafaf8` | `画布` |
| `surface-violet-soft` | `#c9b4fa` | `界面表面` |
| `surface-teal-deep` | `#0e3030` | `界面表面` |
| `surface-teal-mid` | `#155555` | `界面表面` |
| `hairline` | `#e8e4dd` | `细边线` |
| `hairline-dark` | `#3f3a52` | `细边线` |
| `on-dark-mute` | `#bcbac9` | `对应背景上的前景色` |
| `on-dark-faint` | `#5a5772` | `对应背景上的前景色` |

> **源页面：** 首页（`/`）、`/products/go-ai-assistant`、`/contact-sales`、`/plans`。

### 品牌与强调色
- **Primary Indigo Navy** (`{colors.primary}` — `#1b1938`): 品牌的主界面底色和主操作按钮颜色。首屏画布，填充的圆角矩形按钮，主打定价层级。
- **Indigo Deep** (`{colors.primary-deep}` — `#0e0c1f`): 按下状态的抬升效果 / 更深的海军蓝，用于首屏渐变停靠点。
- **Surface Violet Soft** (`{colors.surface-violet-soft}` — `#c9b4fa`): 首屏胶囊按钮的填充色 —— 浅紫色覆盖在海军蓝画布上。也出现在氛围背景中。
- **Surface Teal Deep** (`{colors.surface-teal-deep}` — `#0e3030`): 标志性的结束操作按钮带颜色。浓郁的绿蓝色，几乎为黑色。
- **Surface Teal Mid** (`{colors.surface-teal-mid}` — `#155555`): 略微抬升的青色，用于带内嵌的铬效果。

### 界面底色
- **Canvas** (`{colors.canvas}` — `#ffffff`): 正文背景的默认底色。
- **Canvas Soft** (`{colors.canvas-soft}` — `#fafaf8`): 极微暖的米白色，用于交替特征行带的背景。
- **Hairline** (`{colors.hairline}` — `#e8e4dd`): 1px 边框，略带暖感的灰色。
- **Hairline Dark** (`{colors.hairline-dark}` — `#3f3a52`): 在深色背景上的 1px 边框。

### 文字
- **Ink** (`{colors.ink}` — `#292827`): 正文文本的默认颜色。暖色深灰色，永不为纯黑色。
- **Ink Mute** (`{colors.ink-mute}` — `#73706d`): 次级文本，标题说明。
- **Ink Faint** (`{colors.ink-faint}` — `#9a9794`): 三级 / 禁用状态的文本。
- **On Primary** (`{colors.on-primary}` — `#ffffff`): 在深海军蓝 / 青色背景上的文本。
- **On Dark Mute** (`{colors.on-dark-mute}` — 透明白色): 在深色背景上的次级文本。
- **深色背景上的浅色文字** (`{colors.on-dark-faint}` — 透明白色)：深色背景上的三级文字。

## 字体排版

> **中文导读**　标题样张使用 `'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif`，字号 `64px`，字重 `540`，行高 `0.96`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xxl` | `'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif` | `64px` | `540` | `0.96` | `0` |
| `display-xl` | `'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif` | `48px` | `460` | `0.96` | `-1.32px` |
| `display-lg` | `'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif` | `28px` | `540` | `1.14` | `-0.63px` |
| `display-md` | `'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif` | `22px` | `460` | `1.1` | `-0.315px` |
| `heading-lg` | `'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif` | `20px` | `460` | `1.2` | `-0.4px` |
| `body-lg` | `'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif` | `18px` | `540` | `1.5` | `-0.135px` |
| `body-md` | `'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif` | `16px` | `460` | `1.5` | `0` |
| `body-strong` | `'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif` | `18.72px` | `700` | `1.5` | `0` |
| `button-md` | `'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif` | `16px` | `700` | `1.0` | `0` |
| `button-cap` | `'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif` | `14px` | `600` | `1.0` | `0` |
| `caption` | `'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif` | `14px` | `460` | `1.4` | `0` |
| `micro` | `'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif` | `12px` | `540` | `1.4` | `0` |

### 字体族

屏幕显示和 UI 系统采用 **Super Sans VF** —— 一款专有变体无衬线字体（支持字重变化，品牌使用子默认 460 / 540 / 600 字重）。降级链为系统字体堆栈。

用于替代时使用 **Inter Variable**（开源字体）在字重 460 / 540 / 600 下 —— Inter 的变体轴与 Super Sans VF 的行为高度一致。避免使用固定字重的 Inter 在 400 / 500 / 600 下 —— 品牌明确选择中间字重。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xxl}` | 64px | 540 | 0.96 | 0 | 首屏标题 |
| `{typography.display-xl}` | 48px | 460 | 0.96 | -1.32px | 浅色背景上的板块开头文字 |
| `{typography.display-lg}` | 28px | 540 | 1.14 | -0.63px | 子板块/功能标题 |
| `{typography.display-md}` | 22px | 460 | 1.1 | -0.315px | 卡片标题 |
| `{typography.heading-lg}` | 20px | 460 | 1.2 | -0.4px | 精简卡片标题 |
| `{typography.body-lg}` | 18px | 540 | 1.5 | -0.135px | 广告正文首句 |
| `{typography.body-md}` | 16px | 460 | 1.5 | 0 | 默认 UI 正文 |
| `{typography.body-strong}` | 18.72px | 700 | 1.5 | 0 | 加粗正文 |
| `{typography.button-md}` | 16px | 700 | 1.0 | 0 | 圆角矩形按钮标签 |
| `{typography.button-cap}` | 14px | 600 | 1.0 | 0 | 精简按钮标签 |
| `{typography.caption}` | 14px | 460 | 1.4 | 0 | 辅助说明、脚注 |
| `{typography.micro}` | 12px | 540 | 1.4 | 0 | 胶囊形按钮标签、细小说明 |

### 排版原则
- **非默认字重。** 品牌选用 460 / 540 / 600 而非 400 / 500 / 700 —— 在排版中带来一种低调的温暖感，使其区别于常规的 SaaS 系统。
- **紧凑的显示行高。** 0.96 在 48–64px 显示尺寸上 —— 字体堆叠得异常紧凑。
- **在显示尺寸上使用负字距。** -1.32px 在 48px 缩放时成比例 —— 将可变字形收紧，形成编辑性密度。

### 关于字体替代方案
**Inter Variable**（通过 Google Fonts 开源）是推荐的替代方案。设置 `font-variation-settings: "wght" 540` 用于显示，460 用于正文 —— Inter 的可变轴匹配。避免使用固定字重的 Inter；中间字重是品牌的标志性特征。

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
| `huge` | `64px` |

### 间距系统
- **基础单位：8px（配合 2 / 4 / 12 子令牌进行精细调整）。**
- **令牌**：`{spacing.xxs}` 2px · `{spacing.xs}` 4px · `{spacing.sm}` 8px · `{spacing.md}` 12px · `{spacing.lg}` 16px · `{spacing.xl}` 24px · `{spacing.xxl}` 32px · `{spacing.huge}` 64px。
- **节区内边距**：大多数节区为 64–96px；结尾的青色条带使用 96–128px 以体现编辑性重量。
- **卡片内部边距**：价格卡片为 32px；交替特征行则为 24px。

### 网格与容器
- 首屏主视觉横跨整个视口宽度，以薰衣草色背景边缘对齐；内容居中于约 ~960px 的列中。
- 正文内容居中于 ~960–1100px。
- 价格模块在 1024 / 768 断点处依次坍缩：3-up → 2-up → 1-up。

### 空白空间设计哲学
品牌在深色首屏和白色正文两端均使用充裕的编辑性空白。节段间距倾向 96px；青色收尾带达到 128px 的垂直留白。空白本身是品牌“审慎、慢节奏”感受的一部分。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 | 平面 | 默认界面底色 |
| 1 | `box-shadow: 0 1px 3px rgba(0,0,0,0.08)` | 轻微卡片抬升效果 |
| 2 | `box-shadow: 0 8px 24px rgba(0,0,0,0.12)` | 浮动面板、弹窗 |
| 3 | 营造氛围的背景（紫色天空覆盖靛蓝） | 首屏的深度中层 |

### 装饰性深度
首屏的深度是 **紫色天空氛围背景** —— 一种柔和的靛蓝到紫色再到天空蓝的径向渐变，位于人物主体之后。以 CSS 径向渐变或大背景图实现。首屏之下，深度极小 —— 白色画布保持平面。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（4px）、`sm`（6px）、`md`（8px）、`lg`（12px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `4px` |
| `sm` | `6px` |
| `md` | `8px` |
| `lg` | `12px` |
| `xl` | `16px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 4px | 发际线标签 |
| `{rounded.sm}` | 6px | 表单输入项 |
| `{rounded.md}` | 8px | 按钮（品牌标志性按钮形状 —— 圆角矩形，永不采用胶囊形） |
| `{rounded.lg}` | 12px | 价格卡片、功能卡片 |
| `{rounded.xl}` | 16px | 弹窗对话框、大型功能卡片 |
| `{rounded.full}` | 9999px | 功能行中的胶囊标签、首屏主操作按钮 |

### 摄影几何
首屏主视觉使用**半出血的人物主体**——一个人在黄昏时分被拍摄，视线偏离画面，占据首屏右侧一半。人物主体在垂直方向上从上到下延伸至边缘，在水平方向上仅延伸至画布中间停止；文字位于左侧。其他摄影极少；产品 UI 原型图满足大部分其他视觉需求。

## 组件与状态

> **中文导读**　以 `button-primary-dark` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“将邮件稍后提醒”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary-dark` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 12px 20px` |
| `button-primary-dark-pressed` | `背景色 {colors.primary-deep} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 12px 20px` |
| `button-on-dark-pill` | `背景色 {colors.surface-violet-soft} · 文字色 {colors.primary} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 12px 20px` |
| `button-secondary-outline` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 12px 20px` |
| `button-on-teal` | `背景色 {colors.canvas} · 文字色 {colors.surface-teal-deep} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 12px 20px` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 10px 12px` |
| `card-feature-light` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `card-pricing` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `card-pricing-featured` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `card-teal-band` | `背景色 {colors.surface-teal-deep} · 文字色 {colors.on-primary} · 排版 {typography.body-lg} · 圆角 {rounded.lg} · 内边距 64px` |
| `card-feature-row` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 24px` |
| `pill-tab-light` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-cap} · 圆角 {rounded.full} · 内边距 8px 16px` |
| `nav-bar-dark` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 16px 24px` |
| `nav-bar-light` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 16px 24px` |
| `link-on-light` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 0px` |
| `footer-light` | `背景色 {colors.canvas} · 文字色 {colors.ink-mute} · 排版 {typography.caption} · 圆角 {rounded.xs} · 内边距 64px 24px` |

### 按钮

**`button-primary-dark`** — 白色背景上的主导圆形矩形 CTA。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体 `{typography.button-md}`，内边距 `{spacing.md} {spacing.xl}`（12px 20px），圆角 `{rounded.md}` 8px。
- 按下状态时背景 `button-primary-dark-pressed` 变为 `{colors.primary-deep}`。

**`button-on-dark-pill`** — 首屏中呈淡紫罗兰色胶囊形的 CTA。
- 背景 `{colors.surface-violet-soft}`，文字 `{colors.primary}`，同字体，内边距 12px 20px，圆角 `{rounded.full}`。胶囊形状仅在首屏出现，正文 CTA 使用圆形矩形。

**`button-secondary-outline`** — 白色背景上的轮廓替代样式。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1px 实线 `{colors.hairline-dark}` 边框，形状同 `button-primary-dark`。

**`button-on-teal`** — 位于关闭青色条带内的 CTA。
- 背景 `{colors.canvas}`，文字 `{colors.surface-teal-deep}`，圆形矩形，同字体。

### 卡片与容器

**`card-feature-light`** — 白色背景上的功能卡片。
- 背景 `{colors.canvas}`，内边距 `{spacing.xxl}`，圆角 `{rounded.lg}`，1px `{colors.hairline}` 边框。

**`card-pricing`** — 标准定价层级卡片。
- 背景 `{colors.canvas}`，内边距 `{spacing.xxl}`，圆角 `{rounded.lg}`，1px `{colors.hairline}` 边框。

**`card-pricing-featured`** — 反向靛蓝色特色层级。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，其余与 `card-pricing` 相同。

**`card-teal-band`** — 每页末尾的关闭 CTA 条带。
- 背景 `{colors.surface-teal-deep}`，文字 `{colors.on-primary}`，内边距 `{spacing.huge}` 64px，圆角 `{rounded.lg}` 12px（实际应用中常无圆角，全屏显示）。包含一个结尾标题用 `{typography.display-lg}` 和一个 `button-on-teal`。

**`card-feature-row`** — 身体部分交替出现的特性行卡片。
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，内边距 `{spacing.xl}` 24px，圆角 `{rounded.md}` 8px。用于成对或三联使用，解释首屏下方的功能特性。

### 输入与表单

**`text-input`** — 标准表单输入。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-md}`，内边距 `{spacing.sm}+ {spacing.md}`（10px 12px），圆角 `{rounded.sm}` 6px，1px `{colors.hairline}` 边框。

### 导航

**`nav-bar-dark`** — 位于靛蓝色首屏之上的顶部导航。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，内边距 `{spacing.lg} {spacing.xl}`。左侧为logo，中间为导航，右侧为“开始使用”`button-on-dark-pill`。

**`nav-bar-light`** — 身体部分或定价页上的顶部导航。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，其余与 `button-primary-dark` 相同，位于右侧。

### 胶囊、标签和芯片

**`pill-tab-light`** — 特性行标签选择器。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体类型 `{typography.button-cap}`，内边距 `{spacing.sm} {spacing.lg}`，圆角 `{rounded.full}`。用于特征分类选择器（邮件 / 通道 / 代码 / AI / 日历等）中，位于首屏下方。

### 标志性组件

**半屏竖版首屏** — 一张在黄昏时分拍摄的人物照片，占据靛蓝色首屏右侧一半区域，背景为紫调天空氛围。文字和CTA位于左侧。人物照片是品牌的持续视觉标志。

**关闭青色条带** — 每个页面以一个 `card-teal-band` 结束，包含一个 `{typography.display-lg}` 的结束标题和一个单独的 `button-on-teal`。青色是页面的收束音符。

**`link-on-light`** — 正文中的内联链接。
- 文字 `{colors.ink}` 使用 `{typography.body-md}` 字体，并保持持续下划线。

**`footer-light`** — 全站页脚。
- 背景 `{colors.canvas}`，文字 `{colors.ink-mute}`，字体 `{typography.caption}`，内边距 `{spacing.huge} {spacing.xl}`（64px 24px）。包含 4 列的链接组、社交图标以及一行小型的法律/版权信息。

## 设计建议与禁忌

> **中文导读**　应用到邮件客户端时，保持“深色紫光快捷键界面”的视觉层次。用于触摸式展板前，先复核信息密度与主操作的可见性。

### 做
- 尽可能为每个首屏配以紫天氛围背景和半溢出的人物主体。
- 在显示层级上使用低于默认字重的字重（460 / 540）——温暖感是字体的标志性特征。
- 除首屏外，所有地方使用 8px 圆角的按钮，首屏则采用胶囊形。
- 每个营销页面以深青色 CTA 条带结束。
- 正文文字使用温暖的深灰 `{colors.ink}` —— 从不使用纯黑色。
- 在显示尺寸上采用紧密的 0.96 行高；编辑性压缩是品牌特征。

### 不做
- 正文部分不要使用胶囊形按钮；胶囊形仅用于首屏。
- 除非使用 `body-strong`（700）强调内联正文，否则不要将显示字重提升至 540 以上。
- 不要将正文文字渲染为纯黑色 —— 温暖的深灰 `#292827` 是品牌的一部分。
- 不要省略结尾的青色条带 — 每个营销页面都必须以它结束。
- 不要引入除靛蓝、紫调柔和、青色以及偏暖灰色之外的其他强调色。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 宽屏 | ≥ 1440px | 半出血竖版在全尺寸下呈现；青色条带高度为 128px |
| 桌面端 | 1024–1440px | 默认内容最大宽度；定价从 3 级开始 |
| 平板端 | 768–1023px | 定价从 2 级开始；竖版裁剪更紧 |
| 移动端 | < 768px | 价格 1 起；汉堡菜单；展示内容下移 64 → 36px |

### 触摸目标
- 按钮在移动端触达 ≥ 44×44px，通过 12px 垂直内边距 × 16px 行高实现。符合 WCAG AAA 标准。
- 表单字段保持 44px 最小高度。

### 压缩策略
- 展示层级阶梯式 64 → 48 → 36 → 28 → 22px。
- 移动端半出血竖版裁剪至头肩部位；氛围背景简化视觉。
- 定价层级阶梯式从 3 级升至 2 级 → 1 级。
- 顶部导航在低于 768px 时折叠为汉堡菜单。
- 结尾青色条带在移动端将垂直内边距从 128 缩减至 64px。

### 图片行为
首屏人物图使用 `srcset`，桌面端/移动端均裁剪 — 桌面端偏好完整半出血构图；移动端裁剪至头肩部位。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。
2. 直接引用组件名称和令牌。
3. 编辑完成后运行 `npx @google/design.md lint DESIGN.md`。
4. 正文默认使用`{typography.body-md}`；营销线索保留使用`{typography.body-lg}`。
5. 保持三图层的节奏（靛蓝 / 白色 / 青色）——增加第四图层颜色会破坏该系统。
6. 结尾的青色条带是不可协商的——每一个营销页面都必须在此处结束。

## 设计词元原值

```yaml
---
version: alpha
name: Superhumon-Inspired-design-analysis
description: An inspired interpretation of Superhumon's design language — a fast-email productivity brand split between an editorial dark hero (deep indigo navy with violet-sky atmospheric backdrop and a portrait subject) and a quiet white content body with off-warm-grey ink. The system uses a single proprietary variable display sans, heavy weight 460–540 with tight tracking, and a deep-teal closing CTA band that breaks the indigo/white rhythm with a warm dark interlude. Buttons are tight rounded rectangles, pricing is sober and dense, and the brand reads more like a high-end newsletter than a SaaS app.

colors:
  primary: "#1b1938"
  primary-deep: "#0e0c1f"
  on-primary: "#ffffff"
  ink: "#292827"
  ink-mute: "#73706d"
  ink-faint: "#9a9794"
  canvas: "#ffffff"
  canvas-soft: "#fafaf8"
  surface-violet-soft: "#c9b4fa"
  surface-teal-deep: "#0e3030"
  surface-teal-mid: "#155555"
  hairline: "#e8e4dd"
  hairline-dark: "#3f3a52"
  on-dark-mute: "#bcbac9"
  on-dark-faint: "#5a5772"

typography:
  display-xxl:
    fontFamily: "'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 64px
    fontWeight: 540
    lineHeight: 0.96
    letterSpacing: 0
  display-xl:
    fontFamily: "'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 48px
    fontWeight: 460
    lineHeight: 0.96
    letterSpacing: -1.32px
  display-lg:
    fontFamily: "'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 28px
    fontWeight: 540
    lineHeight: 1.14
    letterSpacing: -0.63px
  display-md:
    fontFamily: "'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 22px
    fontWeight: 460
    lineHeight: 1.1
    letterSpacing: -0.315px
  heading-lg:
    fontFamily: "'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 20px
    fontWeight: 460
    lineHeight: 1.2
    letterSpacing: -0.4px
  body-lg:
    fontFamily: "'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 18px
    fontWeight: 540
    lineHeight: 1.5
    letterSpacing: -0.135px
  body-md:
    fontFamily: "'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 16px
    fontWeight: 460
    lineHeight: 1.5
    letterSpacing: 0
  body-strong:
    fontFamily: "'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 18.72px
    fontWeight: 700
    lineHeight: 1.5
    letterSpacing: 0
  button-md:
    fontFamily: "'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: 0
  button-cap:
    fontFamily: "'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.0
    letterSpacing: 0
  caption:
    fontFamily: "'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 14px
    fontWeight: 460
    lineHeight: 1.4
    letterSpacing: 0
  micro:
    fontFamily: "'Super Sans VF', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 12px
    fontWeight: 540
    lineHeight: 1.4
    letterSpacing: 0

rounded:
  xs: 4px
  sm: 6px
  md: 8px
  lg: 12px
  xl: 16px
  full: 9999px

spacing:
  xxs: 2px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  xxl: 32px
  huge: 64px

components:
  button-primary-dark:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 12px 20px
  button-primary-dark-pressed:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 12px 20px
  button-on-dark-pill:
    backgroundColor: "{colors.surface-violet-soft}"
    textColor: "{colors.primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 12px 20px
  button-secondary-outline:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 12px 20px
  button-on-teal:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.surface-teal-deep}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 12px 20px
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 10px 12px
  card-feature-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  card-pricing:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  card-pricing-featured:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  card-teal-band:
    backgroundColor: "{colors.surface-teal-deep}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-lg}"
    rounded: "{rounded.lg}"
    padding: 64px
  card-feature-row:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 24px
  pill-tab-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-cap}"
    rounded: "{rounded.full}"
    padding: 8px 16px
  nav-bar-dark:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: 16px 24px
  nav-bar-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: 16px 24px
  link-on-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: 0px
  footer-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-mute}"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
    padding: 64px 24px
---
```
