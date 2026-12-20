# Resend · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　纯黑留白配衬线大字。邮件正文回到清晰的阅读字号，代码预览使用单独的等宽区。

Resend 看起来像一个开发者工具，但字体风格却像编辑类内容。
每个页面均在 `{colors.canvas}` (`#000000`) 上打开，且最突出的元素为
古体字体标题（“开发者邮件”、“邮件的重新想象”），并启用了 96px 的风格变体。这一单个字体决策确立了品牌调性：自信、深思熟虑、略带文学气息，并以质量而非新颖性为定价依据。
无衬线标题（"开发者邮件"，"重新构想的邮件"）并启用
`ss01 / ss04 / ss11` 风格变体。这一单个排版决策确立了品牌调性：自信、深思熟虑、略带文学气息，且
决策设定品牌调性：自信、审慎、略带文学气息，和
以品质而非新颖性定价。

配角是技术性的。正文切换为 **ABC Favorit** 字体以用于
市场文案和**Inter**用于UI标签，而代码块渲染在
**Geist Mono** 字体置于 `{component.code-window}` 容器内，采用极细笔画的交通线
浅色光点。界面深度几乎完全由半透明白色构成——
6% 边框，14% 强边框，4% 分隔线 — 覆盖在深色 `{colors.surface-deep}` 上
位于画布黑色背景之下的一层。没有绘制任何渐变
跨越完整带宽，仅 **柔和的氛围光晕**（橙色、蓝色、绿色、红色，
黄色）锚定在部分区段的顶部，所有状态均为低透明度。

页面节奏在单一深色基调中循环：首屏条带 → 氛围区段 → 代码窗口区段 → 邮件示意图区段 → 价格或功能区段
部分 → 代码窗口部分 → 邮件草图部分 → 价格或功能部分
网格 → 黑色页脚。品牌从未接受浅色背景；即使在次要的邮件预览中，内容也以紧凑的白色卡片形式呈现于深色画布中，如同印刷插图般被框在黑色边框的杂志页面内。
次要邮箱的示意图以紧凑的白色卡片形式呈现于深色背景中，如同印刷插图般嵌入在黑色边框的杂志页面内。
画布，如同印刷插图被框在黑色边框的杂志页面中

**关键特性：**
- 每个公开页面均采用纯黑色画布 (`{colors.canvas}` — `#000000`)；米白色文字 (`{colors.ink}` — `#fcfdff`) 载入完整内容。
- 一种无衬线字体主导的排版系统：首屏标题使用 **Domaine Display** 字体，字号范围为 76–96px，营销正文使用 **ABC Favorit**，UI界面使用 **Inter**，代码部分使用 **Geist Mono**。
- 使用六种强调色仅作为低透明度的氛围渲染（`{colors.accent-orange}`、`{colors.accent-blue}`、`{colors.accent-green}`、`{colors.accent-red}`、`{colors.accent-yellow}`）——绝不作为按钮或实心表面使用。
- 严格容器词汇：`{rounded.lg}` (12px) 用于功能卡片、代码区域和邮件示意图；`{rounded.md}` (8px) 用于按钮；`{rounded.full}` 用于胶囊形按钮和头像。
- 透明白色边框 (`{colors.hairline}` 6% / `{colors.hairline-strong}` 14%) 完全替代阴影 —— 该系统没有传统的阴影层级语言。
- `{component.button-primary}` 是一个小型白色矩形，带有黑色文字 —— 逆直觉的对比度，成为页面最亮的像素点，作为单一视觉锚点。

## 配色

> **中文导读**　先看主色 `#fcfdff`，再对照以下色值在背景、文字和操作中的分工。`primary`（#fcfdff）、`primary-on`（#000000）、`ink`（#fcfdff）、`body`（rgba(252,253,255,0.86)）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#fcfdff` | `主要操作` |
| `primary-on` | `#000000` | `主要操作` |
| `ink` | `#fcfdff` | `文字与图形` |
| `body` | `rgba(252,253,255,0.86)` | `正文` |
| `charcoal` | `rgba(252,253,255,0.7)` | `专用色，参照下文` |
| `mute` | `#a1a4a5` | `专用色，参照下文` |
| `ash` | `#888e90` | `专用色，参照下文` |
| `stone` | `#464a4d` | `专用色，参照下文` |
| `on-light` | `#000000` | `对应背景上的前景色` |
| `on-light-mute` | `rgba(0,0,51,0.7)` | `对应背景上的前景色` |
| `canvas` | `#000000` | `画布` |
| `surface-card` | `#0a0a0c` | `界面表面` |
| `surface-elevated` | `#101012` | `界面表面` |
| `surface-deep` | `#06060a` | `界面表面` |
| `hairline` | `rgba(255,255,255,0.06)` | `细边线` |
| `hairline-strong` | `rgba(255,255,255,0.14)` | `细边线` |
| `divider-soft` | `rgba(255,255,255,0.04)` | `专用色，参照下文` |
| `accent-orange` | `#ff801f` | `强调` |
| `accent-orange-glow` | `rgba(255,89,0,0.22)` | `强调` |
| `accent-yellow` | `#ffc53d` | `强调` |
| `accent-blue` | `#3b9eff` | `强调` |
| `accent-blue-glow` | `rgba(0,117,255,0.34)` | `强调` |
| `accent-green` | `#11ff99` | `强调` |
| `accent-green-glow` | `rgba(34,255,153,0.18)` | `强调` |
| `accent-red` | `#ff2047` | `强调` |
| `accent-red-glow` | `rgba(255,32,71,0.34)` | `强调` |
| `link` | `#3b9eff` | `链接` |
| `surface-light` | `#f1f7fe` | `界面表面` |

### 品牌与强调色
- **主白** (`{colors.primary}` — `#fcfdff`)：品牌的实际强调色。专用于 `{component.button-primary}`（黑色背景上的白色胶囊）、Domaine 展示标题以及激活文本颜色。白色是该背景上最强烈的颜色 —— 这是标志性的设计。
- **主色** (`{colors.primary-on}` — `#000000`)：在 `{colors.primary}` 表面之上作为标签的颜色。黑色文字在白色胶囊上是品牌的 CTA 模式。
- **表面浅色** (`{colors.surface-light}` — `#f1f7fe`)：一种微妙的蓝色调浅白色，用于 `{component.button-primary}` 的激活/按下状态。

### 界面底色
- **画布** (`{colors.canvas}` — `#000000`)：页面的默认背景色。真正的黑色，绝不接近黑色。
- **卡片表面** (`{colors.surface-card}` — `#0a0a0c`)：标准内嵌卡片的表面，仅比画布稍浅，以体现层级上的提升。
- **界面抬升** (`{colors.surface-elevated}` — `#101012`): 用于突出价格层级和透明按钮背景的第二级抬升。
- **界面深色** (`{colors.surface-deep}` — `#06060a`): 代码窗口背景——比画布本身稍冷且更暗，通过温度暗示深度。
- **细线** (`{colors.hairline}` — `rgba(255,255,255,0.06)`): 用于行间及特征卡片周围的柔和 1px 透明白色分隔线。
- **细线强** (`{colors.hairline-strong}` — `rgba(255,255,255,0.14)`): 卡片、代码区域和表单输入项上的结构化 1px 边框。
- **分隔线软** (`{colors.divider-soft}` — `rgba(255,255,255,0.04)`): 页脚列之间的低对比度分隔线。

### 文字
- **墨色** (`{colors.ink}` — `#fcfdff`): 深色画布上的主要文字颜色。略带蓝色冷调，以模拟打印纸质感而非纯白突显。
- **正文** (`{colors.body}` — `rgba(252,253,255,0.86)`): 长段落正文文本，避免纯墨色带来的生硬感。
- **炭黑** (`{colors.charcoal}` — `rgba(252,253,255,0.7)`): 标题、次要导航标签。
- **弱色** (`{colors.mute}` — `#a1a4a5`): 辅助文本和非激活标签。
- **灰白** (`{colors.ash}` — `#888e90`): 三级文本、页脚内容。
- **石色** (`{colors.stone}` — `#464a4d`): 禁用状态下的前景色。
- **浅色背景上色** (`{colors.on-light}` — `#000000`): 罕见邮件预览白卡片内的标签颜色。
- **浅色背景弱色** (`{colors.on-light-mute}` — `rgba(0,0,51,0.7)`): 邮件预览中的二级文本。

### 语义色
- **Accent Orange**（`{colors.accent-orange}` — `#ff801f`）和光晕（`{colors.accent-orange-glow}` — `rgba(255,89,0,0.22)`）：为“Email reimagined”和客户故事区域铺设暖色氛围。只使用光晕，不用纯橙色填充按钮或界面背景。
- **Accent Yellow** (`{colors.accent-yellow}` — `#ffc53d`): 用于行内高亮描边和“首级开发者体验”关键提示。
- **Accent Blue** (`{colors.accent-blue}` — `#3b9eff`) + glow (`{colors.accent-blue-glow}` — `rgba(0,117,255,0.34)`): 行内链接颜色，以及“本周即可集成”部分的冷氛围色调。
- **Accent Green** (`{colors.accent-green}` — `#11ff99`) + glow (`{colors.accent-green-glow}` — `rgba(34,255,153,0.18)`): 成功状态点，以及“配送确认”功能的描边光晕。
- **Accent Red** (`{colors.accent-red}` — `#ff2047`) + glow (`{colors.accent-red-glow}` — `rgba(255,32,71,0.34)`): 行内错误红色，以及“直达人类，而非垃圾邮件文件夹”的注意力光晕。
- **Link** (`{colors.link}` — `#3b9eff`): 行内链接颜色 —— 与 accent blue 相同。

## 字体排版

> **中文导读**　标题样张使用 `Domaine Display`，字号 `96px`，字重 `400`，行高 `1.0`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xxl` | `Domaine Display` | `96px` | `400` | `1.0` | `-0.96px` |
| `display-xl` | `Domaine Display` | `76.8px` | `400` | `1.0` | `-0.768px` |
| `display-lg` | `ABC Favorit` | `56px` | `400` | `1.2` | `-2.8px` |
| `heading-md` | `Inter` | `24px` | `500` | `1.5` | `-0.4px` |
| `heading-sm` | `Inter` | `20px` | `500` | `1.3` | `-0.3px` |
| `subtitle` | `ABC Favorit` | `20px` | `400` | `1.3` | `未指定` |
| `body-lg` | `Inter` | `18px` | `400` | `1.5` | `未指定` |
| `body-md` | `ABC Favorit` | `16px` | `400` | `1.5` | `-0.8px` |
| `body-sm` | `Inter` | `14px` | `400` | `1.43` | `未指定` |
| `button-md` | `Inter` | `14px` | `500` | `1.43` | `未指定` |
| `button-sm` | `ABC Favorit` | `14px` | `500` | `1.43` | `0.35px` |
| `caption` | `Inter` | `12px` | `400` | `1.5` | `未指定` |
| `caption-emph` | `Helvetica` | `14px` | `600` | `1.0` | `未指定` |
| `code-md` | `Geist Mono` | `13px` | `400` | `1.6` | `未指定` |

### 字体族

Resend 提供四组字体堆叠：

- **Domaine Display** — 专有编辑体衬线字体，仅用于首屏标题，字号 76px+，启用 `ss01 / ss04 / ss11` 风格集，以获得更紧凑、更接近印刷杂志的视觉效果。
- **ABC Favorit** — 专有人文无衬线字体，用于营销正文、首屏副标题和胶囊按钮标签。支持 `ss01 / ss03 / ss04` 特性，用于表格数字和替代字形。
- **Inter** — 开源无衬线字体，用于 UI：按钮标签、副标题、卡片正文、导航链接。
- **Geist Mono** — 开源等宽字体，用于代码区域。

当无法获得专有字体授权时，**Söhne** 或 **Tiempos Headline** 代替 Domaine Display，**Geist** 或 **Inter Tight** 可替代 ABC Favorit。Inter 和 Geist Mono 为开源字体，应直接使用。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xxl}` | 96px | 400 | 1.0 | -0.96px | 首屏主视觉（“开发者专用邮件”）。每页一个。 |
| `{typography.display-xl}` | 76.8px | 400 | 1.0 | -0.768px | 段落标题（“邮件重新定义”、“今日上线”）。 |
| `{typography.display-lg}` | 56px | 400 | 1.2 | -2.8px | ABC Favorit 显示副标题。 |
| `{typography.heading-md}` | 24px | 500 | 1.5 | -0.4px | 卡片标题、段落副标题。 |
| `{typography.heading-sm}` | 20px | 500 | 1.3 | -0.3px | 列表标题。 |
| `{typography.subtitle}` | 20px | 400 | 1.3 | 0 | 首屏副标题。 |
| `{typography.body-lg}` | 18px | 400 | 1.5 | 0 | 广告文案。 |
| `{typography.body-md}` | 16px | 400 | 1.5 | -0.8px | ABC Favorit 正文。 |
| `{typography.body-sm}` | 14px | 400 | 1.43 | 0 | 图注、元数据。|
| `{typography.button-md}` | 14px | 500 | 1.43 | 0 | 默认按钮标签。 |
| `{typography.button-sm}` | 14px | 500 | 1.43 | 0.35px | 胶囊形标签、内联链接。 |
| `{typography.caption}` | 12px | 400 | 1.5 | 0 | 页脚说明、版权信息。 |
| `{typography.caption-emph}` | 14px | 600 | 1.0 | 0 | 强调型小字说明 — Helvetica 降级使用。 |
| `{typography.code-md}` | 13px | 400 | 1.6 | 0 | 代码块、行内代码。|

### 排版原则
- 显示尺寸始终使用 `lineHeight: 1.0` 字重，并带有负字距——Domaine Display 的标题系列会紧凑地形成坚实的排版块，而非开放的段落行。
- 正文字重在 `{typography.body-lg}` 和 `{typography.body-md}` 中始终保持 400。衬线体/无衬线体家族的切换体现层级，而非字重的增加。
- ABC Favorit 始终启用 `ss01 / ss04 / ss11`；Inter 不支持 OpenType 特性。Geist Mono 中的代码不会包含连字。
- 行内链接使用 `{typography.button-sm}` 字重，正字距 (`0.35px`) 和 ABC Favorit——微小的字距调整为交互性文本赋予精确感。

### 关于字体替代方案

当 Domaine Display 不可用时，明确将 `lineHeight` 限制为 1.0，并在替代的衬线字体上应用 `font-feature-settings: "ss01", "liga"` 以模拟替代字形。Söhne 或 Tiempos Headline 的可读性最接近。ABC Favorit 的替代字体（Geist、Inter Tight）通常默认字距较松，需在正文尺寸上应用 -0.5% 字距以进行补偿。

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
| `xxxl` | `48px` |
| `section` | `96px` |
| `band` | `128px` |

### 间距系统
- **基础单位**：4px，工作比例为 4 / 8 / 16 的倍数。
- **令牌**：`{spacing.xxs}` 2px · `{spacing.xs}` 4px · `{spacing.sm}` 8px · `{spacing.md}` 12px · `{spacing.lg}` 16px · `{spacing.xl}` 24px · `{spacing.xxl}` 32px · `{spacing.xxxl}` 48px · `{spacing.section}` 96px · `{spacing.band}` 128px。
- 段落间距：`{spacing.section}`（96px）在各区块之间垂直；`{spacing.band}`（128px）在首屏条带与结尾页脚之间过渡。
- 卡片内部内边距：`{spacing.xxl}` (32px) 在 `{component.feature-card}`、`{component.pricing-tier}` 和 `{component.code-window}` 上。

### 网格与容器
- **最大内容宽度** ≈ 1200px 在正文区域。
- **功能网格**：桌面端 3 列，平板端 2 列，移动端 1 列。
- **定价方案**：桌面端以 3 级别网格居中；中心级别提升至 `{component.pricing-tier-featured}`（表面提升一层）。
- **代码故事分栏**：一个 2 比例分栏 —— 叙事文案在左，`{component.code-window}` 在右 —— 在 < 1024px 时坍缩为堆叠布局。
- **邮件预览带**：一个白色卡片（最大宽度 640px），居中置于深色画布中，垂直内边距充足，呈现如印刷杂志内页的效果。

### 空白空间设计哲学
- 空白区域具有编辑性且充足 —— 全屏区域在 96 至 128px 之间留白，使 Domaine Display 头部标题有足够空间在大尺寸下清晰呈现。
- 卡片内部内边距保持为 32px，使功能文案与代码区域与外部网格保持一致的节奏。
- 细线 `{colors.hairline}` 和 `{colors.hairline-strong}` 承担了明亮系统中阴影效果的角色；深色画布完全抑制了传统阴影深度。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 — 平面 | 无阴影，无边框 | 默认画布，全屏带区域。 |
| 1 — 表面卡片 | `{colors.surface-card}` (`#0a0a0c`) + 1px `{colors.hairline-strong}` | 功能卡片、定价层级、表单输入项。 |
| 2 — 升级态 | `{colors.surface-elevated}` (`#101012`) + 1px `{colors.hairline-strong}` | 特色定价层级，透明按钮。|
| 3 — 代码良好 | `{colors.surface-deep}` (`#06060a`) + 1px `{colors.hairline-strong}` | 代码窗口，终端壳体。|
| 4 — 氛围光晕 | 低透明度径向渐变 (`{colors.accent-*-glow}`)，锚定在区域顶部 | 区域开启语句（“本周集成”、“邮件重新想象”）。|

该系统**没有传统阴影语言**。每个界面元素要么拥有半透明白色细边框，要么被置于氛围光晕之中。深色画布自然吸收阴影；界面的深度感通过温度和亮度变化体现，而非模糊效果。

### 装饰性深度
- **区域氛围光晕** — 六种强调色，每种配对一个光晕令牌（橙色、黄色、蓝色、绿色、红色，以及深灰用于“你所处的全部场景”）。每个区域开启时，均以单个径向渲染锚定在区域顶部边缘，向画布黑色渐变，垂直距离约 600px。同一区域永不出现两个光晕。
- **邮件卡片内边距** — “超越体验”概念图带将一个白色邮件卡片从黑色背景中抬起，形成系统中唯一的深色背景上的亮色对比。卡片不使用阴影；对比本身即构成层级。
- **代码窗口交通灯** — `{component.code-window}` 包含顶部一行三个彩色圆点（红色 `{colors.accent-red}`，黄色 `{colors.accent-yellow}`，绿色 `{colors.accent-green}`）——这是三种语义颜色唯一共同以实心表面呈现的位置。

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
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 首屏主视觉条，全屏填充带，底部栏。|
| `{rounded.xs}` | 4px | 代码区域内的行内标签。|
| `{rounded.sm}` | 6px | 代码标签，中等尺寸芯片。|
| `{rounded.md}` | 8px | 按钮，表单输入框。|
| `{rounded.lg}` | 12px | 功能卡片，定价层级，代码区域，邮件概念图。|
| `{rounded.xl}` | 16px | 更大的功能面板。|
| `{rounded.full}` | 9999px | 胶囊形元素，状态圆点，贡献者头像。|

### 摄影几何
- 系统几乎不使用摄影。视觉吸引力来自排版 + 环境光晕 + 代码区域 + 白色邮件卡片内边距。
- 当出现头像（用户证言头像）时，它们是圆形的（`{rounded.full}`），在 32px 处，与正文内容并列排列。
- 邮件概念图卡片采用 4:5 的人像比例，带有 `{rounded.lg}` 圆角。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“预览邮件与主题”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.primary-on} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 8px 16px · 高度 36px` |
| `button-primary-pressed` | `背景色 {colors.surface-light} · 文字色 {colors.primary-on} · 排版 {typography.button-md} · 圆角 {rounded.md}` |
| `button-ghost` | `背景色 {colors.surface-elevated} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 8px 16px · 高度 36px` |
| `button-outline` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 7px 15px · 高度 36px` |
| `text-input` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.md} · 内边距 10px 14px · 高度 40px` |
| `hero-stripe` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-xxl} · 圆角 {rounded.none} · 内边距 96px 32px` |
| `feature-card` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `feature-card-bordered` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `pricing-tier` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `pricing-tier-featured` | `背景色 {colors.surface-elevated} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `code-window` | `背景色 {colors.surface-deep} · 文字色 {colors.body} · 排版 {typography.code-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `code-tab` | `背景色 {colors.surface-card} · 文字色 {colors.charcoal} · 排版 {typography.code-md} · 圆角 {rounded.sm} · 内边距 6px 12px` |
| `email-mockup` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 0` |
| `badge-pill` | `背景色 {colors.surface-elevated} · 文字色 {colors.body} · 排版 {typography.caption} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `status-dot` | `背景色 {colors.accent-green} · 圆角 {rounded.full} · size 8px` |
| `nav-bar` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.button-sm} · 圆角 {rounded.none} · 高度 64px` |
| `sub-nav-pill` | `背景色 {colors.surface-elevated} · 文字色 {colors.body} · 排版 {typography.button-sm} · 圆角 {rounded.full} · 内边距 6px 14px` |
| `contributor-avatar` | `背景色 {colors.surface-card} · 圆角 {rounded.full} · size 32px` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.charcoal} · 排版 {typography.body-sm} · 圆角 {rounded.none} · 内边距 64px 32px` |

### 按钮

**`button-primary`** — 白色 CTA
- 背景 `{colors.primary}`，标签 `{colors.primary-on}`，类型 `{typography.button-md}`，内边距 `8px 16px`，`rounded: {rounded.md}`，高度 36px。
- 画布上最亮的像素。用于“开始使用”、“注册”、“重新发送尝试”。
- 按下状态存在于 `button-primary-pressed`（背景 `{colors.surface-light}`）。

**`button-ghost`** — 透明 CTA
- 背景 `{colors.surface-elevated}`，标签 `{colors.ink}`，1px `{colors.hairline-strong}`，类型 `{typography.button-md}`，`rounded: {rounded.md}`，高度 36px。
- 与 `{component.button-primary}` 配对的等字重次级操作。

**`button-outline`** — 轮廓线按钮
- 背景 `{colors.canvas}`，标签 `{colors.ink}`，1px `{colors.hairline-strong}`，类型 `{typography.button-md}`，`rounded: {rounded.md}`，高度 36px。
- 三级操作；单独出现在内联链接旁边。

### 卡片与容器

**`hero-stripe`** — 全屏首屏主视觉
- 背景 `{colors.canvas}`，文本 `{colors.ink}`，类型 `{typography.display-xxl}` 用于标题，内边距 `96px 32px`，`rounded: {rounded.none}`。
- 仅用于首页首屏带；承载 96px 域名显示标题和一个 `{component.button-primary}` CTA。无摄影，首屏内部无氛围光效——光效出现在其后的内容区块中。

**`feature-card`** — 特性高亮卡片
- 背景 `{colors.surface-card}`，文字 `{colors.ink}`，类型 `{typography.body-md}`，`rounded: {rounded.lg}`，内边距 `{spacing.xxl}`（32px）。
- 用于首页网格：“尽管邮件使用 React”、“因此超越编辑”等。默认无边框——依赖画布黑色对比。

**`feature-card-bordered`** — 带边框的特性卡片
- 背景 `{colors.surface-card}`，文本 `{colors.ink}`，1px `{colors.hairline-strong}`，类型 `{typography.body-md}`，`rounded: {rounded.lg}`，内边距 `{spacing.xxl}`。
- 用于特性卡片紧密排列且需要明确分隔时。

**`pricing-tier`** — 价格层级卡片
- 背景 `{colors.surface-card}`，文字 `{colors.ink}`，1px `{colors.hairline-strong}`，类型 `{typography.body-md}`，`rounded: {rounded.lg}`，内边距 `{spacing.xxl}`（32px）。
- 等级名称用 `{typography.heading-md}`，价格用 `{typography.display-lg}`（ABC Favorit，56px）。

**`pricing-tier-featured`** — 推荐等级
- 背景 `{colors.surface-elevated}`，文字 `{colors.ink}`，1px `{colors.hairline-strong}`，类型 `{typography.body-md}`，`rounded: {rounded.lg}`，内边距 `{spacing.xxl}`。
- 中心等级通过界面亮度提升，而非颜色变化。

**`code-window`** — 代码良好
- 背景 `{colors.surface-deep}`，文字 `{colors.body}`，类型 `{typography.code-md}`，1px `{colors.hairline-strong}`，`rounded: {rounded.lg}`，内边距 `{spacing.xl}`（24px）。
- 包含顶部一个 3 点的交通灯行，使用 `{colors.accent-red}` / `{colors.accent-yellow}` / `{colors.accent-green}` 作为Chrome颜色，下方还配有标签条。

**`code-tab`** — 代码语言标签
- 背景 `{colors.surface-card}`，文字 `{colors.charcoal}`，类型 `{typography.code-md}`，`rounded: {rounded.sm}`，内边距 `6px 12px`。
- 激活标签文字变 `{colors.ink}`，并添加细微的 `{colors.hairline-strong}` 下划线。

**`email-mockup`** — 邮件卡片内嵌
- 背景 `{colors.surface-card}`（或在作为浅岛内嵌时为罕见的 `#ffffff`），文字 `{colors.ink}`（或白色内嵌时为 `{colors.on-light}`），类型 `{typography.body-md}`，`rounded: {rounded.lg}`，内边距 0。
- 用于“超越体验”区域以展示渲染后的邮件输出。

### 输入与表单

**`text-input`** — 默认输入框
- 背景 `{colors.surface-card}`，文字 `{colors.ink}`，类型 `{typography.body-sm}`，1px `{colors.hairline-strong}`，`rounded: {rounded.md}`，内边距 `10px 14px`，高度 40px。
- 注册和等待列表邮件字段。聚焦状态时边框加粗为 `{colors.ink}`（无独立环色）。

### 导航

**`nav-bar`** — 顶部导航（桌面端）
- 背景 `{colors.canvas}`，文字 `{colors.body}`，字体 `{typography.button-sm}`，高度 64px，单线 `{colors.hairline}` 底部边框。
- 左侧：单词标志 logo。中央：一级导航（“功能”、“定价”、“文档”、“客户”）。右侧：“登录”链接 + `{component.button-primary}`。

**`nav-bar`**（移动端）
- 相同高度 64px，中心导航折叠为汉堡图标。logo 保持在左侧，登录 CTA 保持在右侧。

**`sub-nav-pill`** — 胶囊式子导航
- 水平排列的胶囊标签置于内容上方（例如在客户列表页），`{component.sub-nav-pill}` 样式。

### 标志性组件

**`badge-pill`** — 中性胶囊
- 背景 `{colors.surface-elevated}`，文字 `{colors.body}`，字体 `{typography.caption}`，`rounded: {rounded.full}`，内边距 `4px 10px`。
- “新”、“Beta”、“v3.0”等标签直接嵌入首屏文案和客户故事标题中。

**`status-dot`** — 状态指示器
- 背景 `{colors.accent-green}`，`rounded: {rounded.full}`，8px 方形。
- 位于“状态：运行中”旁的 inline 指示器，出现在页脚或系统状态引用处。

**`contributor-avatar`** — 客户评价头像
- 背景 `{colors.surface-card}` 占位符，`rounded: {rounded.full}`，32×32px。
- 与客户评价内容并列使用。

**`footer`** — 全局页脚
- 背景 `{colors.canvas}`，文字 `{colors.charcoal}`，字体 `{typography.body-sm}`，`rounded: {rounded.none}`，内边距 `64px 32px`。
- 多列快捷链接网格位于单行版权行之上，列间间距为 `{colors.divider-soft}`。

## 设计建议与禁忌

> **中文导读**　应用到邮件服务时，保持“纯黑留白衬线大字”的视觉层次。用于密集操作台前，先复核信息密度与主操作的可见性。

### 做
- 使用 `{colors.canvas}`（纯黑）作为默认页面背景色。所有公开页面均在此处呈现。
- 保留 `{component.button-primary}`（白色胶囊形）作为唯一实心明亮表面。每个视口最多一个。
- 首屏标题使用 **Domaine Display** 字体，字号 76–96px，启用 `lineHeight: 1.0` 和 `ss01 / ss04 / ss11` 特性。
- 市场正文使用 **ABC Favorit**，UI 标签使用 **Inter**，代码使用 **Geist Mono**。保持通道严格。
- 通过半透明白色细线构建层级，而非使用阴影。
- 使用 `{colors.accent-*-glow}` 令牌作为低透明度的径向大气晕染——绝不能作为实心表面。
- 按钮和输入框使用 `{rounded.md}`（8px）；卡片和代码区域使用 `{rounded.lg}`（12px）；胶囊形和头像使用 `{rounded.full}`。
- 白色邮件示意图内嵌部分应谨慎使用——它是唯一刻意采用浅色的表面，应感觉像印刷的引文。

### 不做
- 不要使用接近黑色的画布。品牌位于 `#000000`，而非 `#0a0a0a`。
- 不要把大气强调色令牌填充为实色。`{colors.accent-orange}` 仅用于行内高亮——其发光形式仅用于背景。
- 不要在功能卡片或代码区域添加阴影。本画布上，半透明白色边框承载深度。
- 不要将正文字重提升至 600 以强调。改用字体切换（Inter → ABC Favorit → Domaine Display）代替。
- 不在 `{component.code-window}` 外渲染代码 — 即使是小尺寸内联代码也使用 Geist Mono 和 `{colors.surface-card}` 背景。
- 不要放宽 Domaine Display `lineHeight` 超过 1.0。紧密堆叠是品牌结构的一部分。
- 不要引入次要品牌强调色。白色是黑底上的品牌色 — 强调色仅用于氛围效果。
- 不要将摄影置于中心位置。品牌呈现为字型与代码，而非以摄影为主导。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 桌面 XL | ≥ 1440px | 全宽最大 1200 正文，3 列以上特性网格，左右并列的代码叙事分块。|
| 桌面 | 1280–1439px | 容器缩小；xl 侧边间距。|
| 平板大屏 | 1024–1279px | 特性网格保持 3 列以上，代码叙事仍为 2 列以上。|
| 平板 | 768–1023px | 特性网格 2 列以上，代码叙事堆叠（叙事在上），价格项垂直堆叠。|
| 大手机 | 426–767px | 特性网格 1 列以上；导航折叠为汉堡菜单；首屏 `{typography.display-xxl}` 紧贴 56px。|
| 手机 | ≤ 425px | 所有网格 1 列以上，首屏紧贴 44px，节段间距 `{spacing.section}` 缩减至 64px。|

### 触摸目标
- 所有按钮在桌面端默认最小高度为 36px，通过内边距调整在移动端扩展至 44px。移动端满足 WCAG AAA 标准。
- `{component.text-input}` 高度为 40px — 舒适但不夸张。移动端通过内边距扩展至 48px。
- `{component.sub-nav-pill}` 在桌面端保持为 36px，在移动端为 40px。

### 压缩策略
- 一级导航在小于 1024px 时折叠为汉堡菜单；品牌标识和 `{component.button-primary}` 保持固定位置。
- 首屏主视觉 `{typography.display-xxl}` 字重：96px → 76px → 56px → 44px 在断点阶梯中逐步变化。
- 价格组件 3 字重叠加垂直排列在 < 1024px 时，主打层级保持居中对齐。
- 代码故事切换从并列变为堆叠在 < 1024px>，代码区域始终位于第二位。
- 环境氛围光效随区域宽度缩放，但保持相同透明度——在小视口下自然渐弱。

### 图片行为
- 邮箱示意图卡片在移动端重新布局为 1:1 的宽高比，以确保可读性。
- 环境氛围光效为 CSS 渐变——无资产成本，无断点差异。
- 客户评价头像在所有断点下始终为 32px 圆形。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。大多数界面元素共享 `{colors.surface-card}` 或 `{colors.surface-elevated}` 与 `{rounded.lg}` —— 只有角色特定的配色令牌（`{colors.primary}`，`{component.code-window}`）在不同变体间发生变化。
2. 直接引用组件名称和令牌（`{colors.primary}`, `{component.button-primary-pressed}`, `{rounded.lg}`）—— 不进行同义替换。
3. 编辑后运行 `npx @google/design.md lint DESIGN.md`；孤立令牌警告将捕获未使用的条目。
4. 新增变体作为独立条目 (`-pressed`, `-featured`, `-disabled`) — 不要埋藏在正文之中。
5. 默认正文类型为 `{typography.body-md}`；仅在首屏副标题处使用 `{typography.subtitle}`。
6. 保持 `{colors.primary}`（白色）稀有 — 若每个视口内出现多个实心白色表面，需确认是否应改为 `{component.button-ghost}`。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- 压缩/激活状态仅对 `button-primary-pressed` 进行文档记录；其他组件依赖默认聚焦环（浏览器默认）提供交互反馈。
- 登录后的仪表盘界面（API密钥、发送日志、受众管理）不在范围之内；仅公开的营销画布被记录。
- 邮件模板编辑器界面（一个核心产品功能）未被提取——该功能需经过身份验证才能访问。
- 大气光效渲染采用CSS径向渐变；具体停点和角度因部分而异，并未标准化为设计令牌——需根据各部分的设计判断单独渲染。

## 设计词元原值

```yaml
---
version: alpha
name: Resend-design-analysis
description: |
  Resend's marketing surfaces sit on a near-pure black canvas with off-white
  text and a single signature color — the deep editorial-serif Domaine
  Display headline mark — that gives an otherwise utilitarian developer-tool
  brand its print-magazine confidence. The system pairs Domaine Display
  (oversized 76px–96px serif, ss01/ss04/ss11 features on) with ABC Favorit
  for body and Inter for UI. Surfaces rely on subtle 6–9% opacity gradient
  glows, hairline 1px borders made from translucent white, and a strict
  rounded-12px container vocabulary. There is no decorative chrome — just
  type, code, and atmospheric depth.

colors:
  primary: "#fcfdff"
  primary-on: "#000000"
  ink: "#fcfdff"
  body: "rgba(252,253,255,0.86)"
  charcoal: "rgba(252,253,255,0.7)"
  mute: "#a1a4a5"
  ash: "#888e90"
  stone: "#464a4d"
  on-light: "#000000"
  on-light-mute: "rgba(0,0,51,0.7)"
  canvas: "#000000"
  surface-card: "#0a0a0c"
  surface-elevated: "#101012"
  surface-deep: "#06060a"
  hairline: "rgba(255,255,255,0.06)"
  hairline-strong: "rgba(255,255,255,0.14)"
  divider-soft: "rgba(255,255,255,0.04)"
  accent-orange: "#ff801f"
  accent-orange-glow: "rgba(255,89,0,0.22)"
  accent-yellow: "#ffc53d"
  accent-blue: "#3b9eff"
  accent-blue-glow: "rgba(0,117,255,0.34)"
  accent-green: "#11ff99"
  accent-green-glow: "rgba(34,255,153,0.18)"
  accent-red: "#ff2047"
  accent-red-glow: "rgba(255,32,71,0.34)"
  link: "#3b9eff"
  surface-light: "#f1f7fe"

typography:
  display-xxl:
    fontFamily: Domaine Display
    fontSize: 96px
    fontWeight: 400
    lineHeight: 1.0
    letterSpacing: -0.96px
    fontFeature: "ss01, ss04, ss11"
  display-xl:
    fontFamily: Domaine Display
    fontSize: 76.8px
    fontWeight: 400
    lineHeight: 1.0
    letterSpacing: -0.768px
    fontFeature: "ss01, ss04, ss11"
  display-lg:
    fontFamily: ABC Favorit
    fontSize: 56px
    fontWeight: 400
    lineHeight: 1.2
    letterSpacing: -2.8px
    fontFeature: "ss01, ss04, ss11"
  heading-md:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: -0.4px
  heading-sm:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: 500
    lineHeight: 1.3
    letterSpacing: -0.3px
  subtitle:
    fontFamily: ABC Favorit
    fontSize: 20px
    fontWeight: 400
    lineHeight: 1.3
    fontFeature: "ss01, ss04, ss11"
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.5
  body-md:
    fontFamily: ABC Favorit
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: -0.8px
    fontFeature: "ss01, ss04, ss11"
  body-sm:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
  button-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.43
  button-sm:
    fontFamily: ABC Favorit
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.43
    letterSpacing: 0.35px
    fontFeature: "ss01, ss03, ss04"
  caption:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.5
  caption-emph:
    fontFamily: Helvetica
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.0
  code-md:
    fontFamily: Geist Mono
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.6

rounded:
  none: 0px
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
  xxxl: 48px
  section: 96px
  band: 128px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.primary-on}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 8px 16px
    height: 36px
  button-primary-pressed:
    backgroundColor: "{colors.surface-light}"
    textColor: "{colors.primary-on}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
  button-ghost:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 8px 16px
    height: 36px
  button-outline:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 7px 15px
    height: 36px
  text-input:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
    padding: 10px 14px
    height: 40px
  hero-stripe:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-xxl}"
    rounded: "{rounded.none}"
    padding: 96px 32px
  feature-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  feature-card-bordered:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  pricing-tier:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  pricing-tier-featured:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  code-window:
    backgroundColor: "{colors.surface-deep}"
    textColor: "{colors.body}"
    typography: "{typography.code-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  code-tab:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.charcoal}"
    typography: "{typography.code-md}"
    rounded: "{rounded.sm}"
    padding: 6px 12px
  email-mockup:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 0
  badge-pill:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.body}"
    typography: "{typography.caption}"
    rounded: "{rounded.full}"
    padding: 4px 10px
  status-dot:
    backgroundColor: "{colors.accent-green}"
    rounded: "{rounded.full}"
    size: 8px
  nav-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.button-sm}"
    rounded: "{rounded.none}"
    height: 64px
  sub-nav-pill:
    backgroundColor: "{colors.surface-elevated}"
    textColor: "{colors.body}"
    typography: "{typography.button-sm}"
    rounded: "{rounded.full}"
    padding: 6px 14px
  contributor-avatar:
    backgroundColor: "{colors.surface-card}"
    rounded: "{rounded.full}"
    size: 32px
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.charcoal}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"
    padding: 64px 32px
---
```
