# Shopify · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　以暗场商品摄影吸引注意，用明绿色标明经营动作。库存编辑与商品预览并列。

Shopifi 运行两条并行的设计路径，共享字体基因和统一的按钮语汇，但在画布极性上存在差异。营销路径存在于 `{colors.canvas-night}` (`#000000`) — 采用全幅电影级摄影展现商户，搭配 Neue Haas Grotesk Display 字体的巨型 `{typography.display-xxl}` 标题，字重设为 330（一种纤细、近乎编辑风格的字重），并仅保留一个行动号召：一个白描黑色胶囊形按钮，形态为 `button-outline-on-dark`。页面呈现如同高端印刷杂志的单页布局：大量黑色，大量留白，摄影不与文字竞争，且每个板块仅包含一个行动项。

交易路径切换至 `{colors.canvas-light}` 和 `{colors.canvas-cream}`（一种略带暖意的浅米白，几乎与纯白无异）。定价层级、对比表格和注册流程布局于该较浅的画布上，采用相同的胶囊按钮系统，但极性相反（即为实心黑色胶囊按钮配白色文字，或为 `{colors.aloe-10}` 绿色胶囊按钮用于主打 / “免费试用”层级）。强调色 —— `{colors.aloe-10}` 绿色和 `{colors.pistachio-10}` 薄荷色 —— 仅出现在浅色路径上，从未出现在电影风格的深色首屏页面中。

字体分为三个系列。**Neue Haas Grotesk Display** 在细体字重（330–500）下用于所有展示、标题和专题内容——品牌的核心特征是细体显示字。**Inter Variable** 在 420–550 字重下用于所有 UI 正文、按钮标签、副标题和表单字段——实用文本不会与展示字体冲突。**ui-monospace** 仅在代码块和极少数技术性强调中出现。在所有三个系列中，OpenType `ss03` 风格集均被启用——这是品牌在字符层级上的标志，全面应用。

**关键特性：**
- 双画布系统：`{colors.canvas-night}` 用于电影级营销，`{colors.canvas-light}` / `{colors.canvas-cream}` 用于交易类界面——绝不混合。
- 胶囊形（`{rounded.pill}`）是两个轨道中唯一的按钮形状；按钮中不存在圆角矩形。
- 细体字重（330）的显示字体是标志；`{typography.display-xxl}` 在 96px 字重 / 字重 330 是品牌的最强烈视觉表现。
- 青绿与 pistachio 绿色（`{colors.aloe-10}`, `{colors.pistachio-10}`）仅用于亮色轨道——它们代表商业、增长和交易成功。
- 摄影为全屏、边缘到边缘，不会被嵌入卡片中，营销轨道上由商户与店铺场景图像承担主要视觉重量，替代了其他位置原本的渐变与插画。
- 在所有文本角色中启用 OpenType `ss03` 风格集 —— 一种字符级统一方案，贯穿两条设计轨道。
- 在显示尺寸上采用紧密字距（2.4px 正向字距设置于 96px 显示）使纤细字重获得更强的视觉空隙感。

## 配色

> **中文导读**　先看主色 `#000000`，再对照以下色值在背景、文字和操作中的分工。`primary`（#000000）、`ink`（#000000）、`on-primary`（#ffffff）、`on-dark`（#ffffff）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#000000` | `主要操作` |
| `ink` | `#000000` | `文字与图形` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `canvas-night` | `#000000` | `画布` |
| `canvas-night-elevated` | `#0a0a0a` | `画布` |
| `canvas-light` | `#ffffff` | `画布` |
| `canvas-cream` | `#fbfbf5` | `画布` |
| `surface-elevated-dark` | `#1e2c31` | `界面表面` |
| `shade-30` | `#d4d4d8` | `专用色，参照下文` |
| `shade-40` | `#a1a1aa` | `专用色，参照下文` |
| `shade-50` | `#71717a` | `专用色，参照下文` |
| `shade-60` | `#52525b` | `专用色，参照下文` |
| `shade-70` | `#3f3f46` | `专用色，参照下文` |
| `hairline-light` | `#e4e4e7` | `细边线` |
| `hairline-dark` | `#1e2c31` | `细边线` |
| `aloe-10` | `#c1fbd4` | `专用色，参照下文` |
| `pistachio-10` | `#d4f9e0` | `专用色，参照下文` |
| `link-cool-1` | `#9dabad` | `链接` |
| `link-cool-2` | `#9797a2` | `链接` |
| `link-cool-3` | `#bdbdca` | `链接` |
| `link-mint` | `#99b3ad` | `链接` |

> **源页面：** 首页（`/`），`/start`，`/website/builder`，`/pricing`。

### 品牌与强调色
- **Aloe** (`{colors.aloe-10}` — `#c1fbd4`): 首选层级和“增长”强调色。用于浅色背景上的胶囊按钮背景，以及定价对比区域中的特征卡片填充。
- **Pistachio** (`{colors.pistachio-10}` — `#d4f9e0`): 比 Aloe 更柔和；用于浅色轨道上的宽幅区域填充，以标识不同功能类别，同时仍保持在绿色家族范围内。
- **Cool Link Tones** (`{colors.link-cool-1}` `#9dabad`, `{colors.link-cool-2}` `#9797a2`, `{colors.link-cool-3}` `#bdbdca`, `{colors.link-mint}` `#99b3ad`): 淡化版页脚/三级链接颜色，用于深色背景，以在主白色文字之下形成安静的层级结构。

### 界面底色
- **Canvas Night** (`{colors.canvas-night}` — `#000000`): 纯黑色首屏视觉，电影级功能页面，页脚。
- **Canvas Night Elevated** (`{colors.canvas-night-elevated}` — `#0a0a0a`): 卡片置于电影感背景上，视频帧画面。
- **Surface Elevated Dark** (`{colors.surface-elevated-dark}` — `#1e2c31`): 采用深青色调偏移的暗色底面，用于少数暗色卡片中，以引入微妙的层次感而不破坏黑色基调。
- **Canvas Light** (`{colors.canvas-light}` — `#ffffff`): 价格页、注册页、对比表格。
- **Canvas Cream** (`{colors.canvas-cream}` — `#fbfbf5`): 一种略带暖意的浅米色，用于价格页背景画布 —— 与 `#ffffff` 相比不可见差异，但增添编辑上的温暖感。
- **Hairline Light** (`{colors.hairline-light}` — `#e4e4e7`): 1px 用于浅色卡片的边框及表格分隔线。
- **Hairline Dark** (`{colors.hairline-dark}` — `#1e2c31`): 1px 用于极少数带有可见金属光泽的暗色卡片边框。

### 颜色渐变层级
- **Shade-30** (`{colors.shade-30}` — `#d4d4d8`): 标签/芯片背景在浅色背景上，底部边框在深色背景上。
- **Shade-40** (`{colors.shade-40}` — `#a1a1aa`): 三级文本在浅色背景上，二级文本在深色背景上。
- **Shade-50** (`{colors.shade-50}` — `#71717a`): 二级文本在浅色背景上。
- **Shade-60** (`{colors.shade-60}` — `#52525b`): 三级文本在浅色背景上，深色在深色背景上。
- **Shade-70** (`{colors.shade-70}` — `#3f3f46`): 主胶囊按钮的按下状态；深色底面强调色。

### 文字
- **Ink** (`{colors.ink}` — `#000000`): 所有文本在浅色画布上。
- **On Primary** (`{colors.on-primary}` — `#ffffff`): 所有文本在深色画布上，以及填充式胶囊标签。

## 字体排版

> **中文导读**　标题样张使用 `NeueHaasGrotesk Display, Helvetica, Arial, sans-serif`，字号 `96px`，字重 `330`，行高 `1.0`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xxl` | `NeueHaasGrotesk Display, Helvetica, Arial, sans-serif` | `96px` | `330` | `1.0` | `2.4px` |
| `display-xl` | `NeueHaasGrotesk Display, Helvetica, Arial, sans-serif` | `70px` | `330` | `1.0` | `0` |
| `display-lg` | `NeueHaasGrotesk Display, Helvetica, Arial, sans-serif` | `55px` | `330` | `1.16` | `0` |
| `display-md` | `NeueHaasGrotesk Display, Helvetica, Arial, sans-serif` | `48px` | `330` | `1.14` | `0` |
| `heading-xl` | `NeueHaasGrotesk Display, Helvetica, Arial, sans-serif` | `28px` | `500` | `1.28` | `0.42px` |
| `heading-lg` | `NeueHaasGrotesk Display, Helvetica, Arial, sans-serif` | `24px` | `400` | `1.14` | `0.36px` |
| `heading-md` | `NeueHaasGrotesk Display, Helvetica, Arial, sans-serif` | `20px` | `500` | `1.4` | `0.3px` |
| `heading-sm` | `NeueHaasGrotesk Display, Helvetica, Arial, sans-serif` | `18px` | `500` | `1.25` | `0.72px` |
| `body-lg` | `Inter Variable, Inter, Helvetica, Arial, sans-serif` | `18px` | `550` | `1.56` | `0` |
| `body-md` | `Inter Variable, Inter, Helvetica, Arial, sans-serif` | `16px` | `420` | `1.5` | `0` |
| `body-strong` | `Inter Variable, Inter, Helvetica, Arial, sans-serif` | `16px` | `550` | `1.5` | `0` |
| `caption` | `Inter Variable, Inter, Helvetica, Arial, sans-serif` | `14px` | `500` | `1.49` | `0.28px` |
| `micro` | `Inter Variable, Inter, Helvetica, Arial, sans-serif` | `13px` | `500` | `1.5` | `-0.13px` |
| `eyebrow-cap` | `Inter Variable, Inter, Helvetica, Arial, sans-serif` | `12px` | `400` | `1.2` | `0.72px` |
| `code` | `ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace` | `16px` | `400` | `1.5` | `0` |

### 字体族

首屏主视觉使用 **Neue Haas Grotesk Display** 字体，字重为细体（330–500）。当不可用时，降级为 **Helvetica** 的轻体，再为 Arial。细体是品牌标识，不得默认替换为 400 及以上字重。

UI 字体层级使用 **Inter Variable**，字重为 420–550 —— 一种具备子字重精度的可变字体，使系统在正文（420）、粗体（550）和标题（500）之间平滑过渡，无需跳转到更重的字体层级。Inter 通过 Google Fonts 开源。

代码层级使用 **ui-monospace**，系统默认的等宽字体，优先于网页字体等宽字体，以避免不必要的下载。

OpenType `ss03` 风格集在所有角色中启用。它会修改特定字形（小写 `a`、`g`、单层数字）以获得更几何化的视觉效果。通过 `font-feature-settings: "ss03"` 应用于正文元素或根元素。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xxl}` | 96px | 330 | 1.0 | 2.4px | 电影感首屏标题 |
| `{typography.display-xl}` | 70px | 330 | 1.0 | 0 | 电影页面的章节开头标题 |
| `{typography.display-lg}` | 55px | 330 | 1.16 | 0 | 价格页页面标题 |
| `{typography.display-md}` | 48px | 330 | 1.14 | 0 | 轻轨子章节标题 |
| `{typography.heading-xl}` | 28px | 500 | 1.28 | 0.42px | 卡片标题 / 价格层级名称 |
| `{typography.heading-lg}` | 24px | 400 | 1.14 | 0.36px | 紧凑卡片标题 |
| `{typography.heading-md}` | 20px | 500 | 1.4 | 0.3px | 小节副标题 |
| `{typography.heading-sm}` | 18px | 500 | 1.25 | 0.72px | 标题栏 / 小节标签 |
| `{typography.body-lg}` | 18px | 550 | 1.56 | 0 | 广告正文，大段正文 |
| `{typography.body-md}` | 16px | 420 | 1.5 | 0 | 默认 UI 正文，胶囊按钮标签 |
| `{typography.body-strong}` | 16px | 550 | 1.5 | 0 | 加粗正文 |
| `{typography.caption}` | 14px | 500 | 1.49 | 0.28px | 辅助文本，脚注 |
| `{typography.micro}` | 13px | 500 | 1.5 | -0.13px | 价格详情说明 |
| `{typography.eyebrow-cap}` | 12px | 400 | 1.2 | 0.72px | 大标题上方全大写标题栏 |
| `{typography.code}` | 16px | 400 | 1.5 | 0 | 代码块 |

### 排版原则
- **显示字重是品牌。** 始终在 330 字重下渲染显示尺寸 —— 从不使用 400 及以上。这种纤细感是刻意的编辑选择，让巨大尺寸显得沉静。
- **显示使用 NHGD，正文使用 Inter。** 不要把正文角色提升到 NHGD；不要把显示角色下放到 Inter。
- **显示字形间距加大。** 96px 首屏主视觉获得 +2.4px 正向字距 —— 纤细字形需要空间。在 70px 及以下，字距恢复为 0。

### 关于字体替代方案
Neue Haas Grotesk Display 的开源替代方案：**Helvetica Now Display**（专有）或 **Inter Display** 在轻字重下（开源）最为接近。避免使用 Helvetica Neue 的默认字重——它对于品牌的纤细层级来说太重。**Inter Variable** 通过 Google Fonts 提供开源支持，是正文字体的官方选择——无需替代方案。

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
- **基础单位**：8px（细部工作使用更密集的子单位 1、2、3、4）。
- **令牌**：`{spacing.xxs}` 2px · `{spacing.xs}` 4px · `{spacing.sm}` 8px · `{spacing.md}` 12px · `{spacing.lg}` 16px · `{spacing.xl}` 24px · `{spacing.xxl}` 32px · `{spacing.huge}` 64px。
- **章节内边距**：在电影式营销页面中为 `{spacing.huge}` 64–128px（极端负空间是重点）；在交易型页面中收缩至约 48px，以密度优先。
- **卡片内部边距**：在定价卡片中为 `{spacing.xxl}` 32px；在紧凑标签行中为 `{spacing.xl}` 24px。

### 网格与容器
- 电影式首屏页面使用宽幅最大容器（约 ~1440–1600px），并采用溢出容器边界的摄影画面。
- 定价内容根据视口尺寸按 4 级 → 2 级 → 1 级层级进行折叠。
- 长篇内容在长文页面中居中于约 ~720–840px 的阅读列中。

### 空白空间设计哲学
电影化视觉风格将空白空间视为品牌最宝贵的资产——各内容区块之间常保留 128–192px 的垂直间距，摄影内容则填充其余空间。交易型视觉风格则压缩至 ~48–64px 的间距，因为用户在浏览、对比和行动。这两种空白空间理念的差异构成了品牌调性的一部分。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 | 平面，无阴影 | 默认底色 |
| 1 | `0 1px 2px rgba(255,255,255,0.05), inset 0 1px 0 rgba(255,255,255,0.04)` | 深色卡片上的细微内嵌高光（顶部边缘反光） |
| 2 | `0 0 0 1px rgba(255,255,255,0.08), 0 1px 3px rgba(0,0,0,0.3), 0 5px 10px rgba(0,0,0,0.2)` | 深色提升卡片，搭配细线边框与投影叠加 |
| 3 | `0 8px 8px rgba(0,0,0,0.1), 0 4px 4px rgba(0,0,0,0.1), 0 2px 2px rgba(0,0,0,0.1), 0 0 0 1px rgba(0,0,0,0.1)` | 在浅色背景上叠加阴影的卡片；层层叠加的微小阴影形成柔和的光环效果 |
| 4 | `0 25px 50px -12px rgba(0,0,0,0.25)` | 在浅色背景上的模态框/浮动面板 |

### 装饰性深度
在电影化视觉风格中，深度来自摄影——卡片后方叠加全屏商户图片，配合细微的顶部边缘高光，营造出光线照射在玻璃表面的视觉效果。在轻量化视觉风格中，层层叠加的微小阴影堆叠（层级 3）为价格卡片营造出柔和的纸张质感光环——实现深度而不失柔和。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（4px）、`sm`（5px）、`md`（8px）、`lg`（12px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `4px` |
| `sm` | `5px` |
| `md` | `8px` |
| `lg` | `12px` |
| `xl` | `20px` |
| `pill` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 4px | 输入框、细线标签 |
| `{rounded.sm}` | 5px | 图片容器（小型） |
| `{rounded.md}` | 8px | 表单输入框、视频帧、较小的卡片 |
| `{rounded.lg}` | 12px | 价格卡片、功能卡片 |
| `{rounded.xl}` | 20px（在部分非对称卡片中仅位于顶部）| 首屏照片帧、电影风格卡片边框 |
| `{rounded.pill}` | 9999px | 所有按钮、胶囊标签、 mint 标签 |

### 摄影几何
摄影内容为全屏填充且无边框。在电影风格页面中完全脱离容器；在交易类页面中则位于 `{rounded.lg}` 容器内部且无阴影。客户Logo条中的头像处理为统一高度（~24–32px）的简单灰度文字标志，排列在一条水平条上。

## 组件与状态

> **中文导读**　以 `button-primary-pill` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“创建商品变体”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary-pill` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.pill} · 内边距 12px 24px` |
| `button-primary-pill-pressed` | `背景色 {colors.shade-70} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.pill} · 内边距 12px 24px` |
| `button-outline-on-dark` | `背景色 {colors.canvas-night} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.pill} · 内边距 12px 26px` |
| `button-outline-on-light` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.pill} · 内边距 12px 24px` |
| `button-aloe-pill` | `背景色 {colors.aloe-10} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.pill} · 内边距 12px 24px` |
| `text-input` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 10px 12px` |
| `card-pricing` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `card-pricing-featured` | `背景色 {colors.aloe-10} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `card-feature-cinematic` | `背景色 {colors.canvas-night-elevated} · 文字色 {colors.on-primary} · 排版 {typography.body-lg} · 圆角 {rounded.lg} · 内边距 32px` |
| `card-pistachio-band` | `背景色 {colors.pistachio-10} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `card-photo-frame` | `背景色 {colors.canvas-night} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 0px` |
| `pill-tag-mint` | `背景色 {colors.aloe-10} · 文字色 {colors.ink} · 排版 {typography.eyebrow-cap} · 圆角 {rounded.pill} · 内边距 4px 12px` |
| `pill-tag-shade` | `背景色 {colors.shade-30} · 文字色 {colors.ink} · 排版 {typography.eyebrow-cap} · 圆角 {rounded.pill} · 内边距 4px 12px` |
| `nav-bar-light` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 16px 24px` |
| `nav-bar-dark` | `背景色 {colors.canvas-night} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 16px 24px` |
| `link-on-dark` | `背景色 {colors.canvas-night} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 0px` |
| `footer-dark` | `背景色 {colors.canvas-night} · 文字色 {colors.on-primary} · 排版 {typography.caption} · 圆角 {rounded.xs} · 内边距 64px 24px` |
| `footer-light` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.caption} · 圆角 {rounded.xs} · 内边距 64px 24px` |

### 按钮

**`button-primary-pill`** — 系统中的主操作（CTA）。
- 背景 `{colors.primary}`（黑色），文字 `{colors.on-primary}`，字体 `{typography.body-md}`，内边距 `{spacing.md} {spacing.xl}`（12px 24px），圆角 `{rounded.pill}` 9999px。
- 按下状态 `button-primary-pill-pressed`：背景提升至 `{colors.shade-70}`。

**`button-outline-on-dark`** — 电影风格首屏的行动号召（CTA）。
- 背景 `{colors.canvas-night}`（在画布上透明），2px 实心 `{colors.on-primary}` 边框，文字 `{colors.on-primary}`，保持相同的胶囊形状。

**`button-outline-on-light`** — 光线追踪的等效版本。
- 背景 `{colors.canvas-light}`，1px 实心 `{colors.ink}` 边框，文字 `{colors.ink}`，保持相同的胶囊形状。

**`button-aloe-pill`** — 价格页面上的重点行动号召（CTA）。
- 背景 `{colors.aloe-10}`，文字 `{colors.ink}`，保持相同的胶囊形状。用于“免费试用”层级。

### 卡片与容器

**`card-pricing`** — 价格页上的标准层级卡片。
- 背景 `{colors.canvas-light}`，内边距 `{spacing.xxl}`，圆角 `{rounded.lg}` 12px，1px `{colors.hairline-light}` 边框。标题用 `{typography.heading-xl}`，价格用 `{typography.display-md}`，正文用 `{typography.body-md}`，CTA 固定在底部为 `button-primary-pill`。

**`card-pricing-featured`** — 突出显示的定价层级。
- 背景 `{colors.aloe-10}`，否则与 `card-pricing` 相同。青色填充（而非品牌色边框）是品牌特色层级的选择。

**`card-feature-cinematic`** — 电影级轨道上的功能卡片。
- 背景 `{colors.canvas-night-elevated}`，文字 `{colors.on-primary}`，圆角 `{rounded.lg}`，常带有顶部边缘内嵌高亮（层级 1）。包含全幅摄影或单张主视觉内容。

**`card-pistachio-band`** — 用于在轻轨上突出展示功能类别的宽横向带状卡片。
- 背景 `{colors.pistachio-10}`，文字 `{colors.ink}`，圆角 `{rounded.lg}` 12px，内边距 `{spacing.xxl}`。

**`card-photo-frame`** — 电影页面上的全屏摄影容器。
- 背景 `{colors.canvas-night}`，内边距 0，圆角 `{rounded.xl}` 20px（通常仅顶部）。照片即为内容；无内部内边距，卡片内无叠加文字。

### 输入与表单

**`text-input`** — 轻表面上的标准文本输入。
- 背景 `{colors.canvas-light}`，文字 `{colors.ink}`，字体 `{typography.body-md}`，内边距 `{spacing.sm}+ {spacing.md}`（10px 12px），圆角 `{rounded.md}` 8px，1px `{colors.hairline-light}` 边框。

### 导航

**`nav-bar-light`** — 轻页面上的顶部导航。
- 背景 `{colors.canvas-light}`，文字 `{colors.ink}`，内边距 `{spacing.lg} {spacing.xl}`。左侧放置品牌文字标志，导航项居中，右侧两个胶囊按钮（`button-outline-on-light` 用于“登录”，`button-primary-pill` 用于“免费试用”）。

**`nav-bar-dark`** — 电影级页面的顶部导航。
- 背景 `{colors.canvas-night}`，文字 `{colors.on-primary}`，其他结构相同。右侧两个胶囊按钮（`button-outline-on-dark` 用于两个按钮，右侧按钮通过字重略微突出）。

### 胶囊、标签和芯片

**`pill-tag-mint`** — 在浅色背景上显示的小标签，标识功能类别。
- 背景 `{colors.aloe-10}`，文字 `{colors.ink}`，字型 `{typography.eyebrow-cap}`，内边距 `{spacing.xs} {spacing.md}`，圆角 `{rounded.pill}`。

**`pill-tag-shade`** — 在浅色背景上的中性标签。
- 背景 `{colors.shade-30}`，文字 `{colors.ink}`，形状与 `pill-tag-mint` 相同。

### 标志性组件

**电影摄影层** — 首屏展示商家全图覆盖的图片，无叠加遮罩，无图文叠加；文字置于图片上方或下方的干净负空间中。品牌将摄影视为编辑式内容展示，而非装饰。

**堆叠的微阴影（层级 3）** — 在浅色轨道上的定价卡片使用 4 堆叠的微小外阴影（每个 Y 偏移量为 1–8px，黑色 10%）形成柔和、分层的纸张光环。这是品牌在浅色背景上的独特深度表现。

**`link-on-dark`** — 电影级页面中的内联链接。
- 颜色 `{colors.on-primary}`，默认无下划线（链接依赖上下文）；对于三级页脚链接，颜色切换为一种冷调柔和色调（`{colors.link-cool-1}` 等），并始终带有下划线。

**`footer-dark`** — 在电影化页面轨道上呈现全页宽度的页脚。
- 背景 `{colors.canvas-night}`，文字 `{colors.on-primary}`，字体 `{typography.caption}`，内边距 `{spacing.huge} {spacing.xl}`。包含 4 至 5 列的柔和色调链接组、社交图标以及一行小型法律信息。

**`footer-light`** — 在交易型页面轨道上同样呈现。
- 背景 `{colors.canvas-light}`，文字 `{colors.ink}`，其余结构相同。

## 设计建议与禁忌

> **中文导读**　应用到电商服务时，保持“电影暗场亮绿电商”的视觉层次。用于账务明细前，先复核信息密度与主操作的可见性。

### 做
- 仅将 `{colors.aloe-10}` 和 `{colors.pistachio-10}` 保留用于浅色轨道——它们不会出现在电影化黑色页面上。
- 按钮始终使用 `{rounded.pill}`；绝不能使用 `{rounded.md}` 或 `{rounded.lg}`。
- 显示层级的字重使用 330；提升至 400 或 500 会破坏品牌的细体显示特征。
- 在电影化页面上使用全幅摄影——让其突破容器边界。
- 全局应用 `font-feature-settings: "ss03"`；风格化字体组合是品牌的排版标志。
- 黑色背景搭配白色文字和白色描边胶囊按钮；浅色背景搭配黑色文字和实心黑色胶囊按钮。

### 不做
- 不引入第三种背景色——仅限黑色或浅色/米色。灰色、米黄和蓝色均不在系统中。
- 不要在电影风格深色卡片上添加超出轻微内嵌顶部高光的投影阴影；电影风格轨道需要的是纯黑色。
- 不要在首屏表面将显示层级缩小至 `{typography.display-md}` (48px) 以下；低于该尺寸它们会呈现为小节标题，而非显示层级。
- 不要把藻类/榛子绿放在文字背后——它们是界面填充色，不是文字颜色。
- 不要在任何地方用圆角矩形按钮替代胶囊形按钮。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 宽屏 | ≥ 1440px | 完整的电影风格首屏，带有边缘溢出摄影；价格从 4 起 |
| 桌面端 | 1024–1440px | 默认内容最大宽度；价格从 4 起会更紧凑 |
| 平板端 | 768–1023px | 价格从 2 起；电影风格首屏摄影会裁剪 |
| 移动端 | < 768px | 价格从 1 起；汉堡菜单；display-xxl 缩小至 ~56–64px |

### 触摸目标
- 胶囊形按钮在移动端达到 ≥ 44×44px 的尺寸，通过 12px 垂直内边距 × 16px 行高实现。符合 WCAG AAA 标准。
- 表单字段在所有断点下保持 44px 最小高度。

### 压缩策略
- 显示尺寸通过断点阶梯递减：移动端为 96 → 70 → 55 → 48 → 36px。
- 电影风格摄影在较窄宽度下会剧烈裁剪，优先突出主体内容而非边缘溢出。
- 价格层级阶梯式 4-up → 2-up → 1-up；主打芦荟层级在每一步都保持视觉区分。
- 顶部导航在 768px 以下折叠为汉堡菜单；菜单继承画布极性。

### 图片行为
摄影使用响应式 `srcset`，在主要断点处进行艺术方向裁剪。移动端裁剪侧重近景主体；宽幅裁剪侧重环境或店铺场景。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。
2. 直接引用组件名称和令牌 (`{colors.aloe-10}`, `{button-primary-pill}-pressed`, `{rounded.pill}`)。
3. 编辑完成后运行 `npx @google/design.md lint DESIGN.md`。
4. 新增变体作为独立条目添加。
5. 正文默认使用 `{typography.body-md}`；营销引导保留 `{typography.body-lg}`。
6. 保持两个画布轨道分离——在设计新页面时，选择 cinematic 或 transactional，而非两者兼有。
7. 胶囊形是不可更改的；新按钮变体在填充/边框/画布上有所变化，形状始终不变。

## 设计词元原值

```yaml
---
version: alpha
name: Shopifi-Inspired-design-analysis
description: An inspired interpretation of Shopifi's design language — a cinematic commerce platform that runs two parallel design tracks. The marketing-hero and product-narrative pages live on near-black canvases with full-bleed photography of merchants, giant Neue Haas Grotesk display type at thin weights, and a single black-pill CTA stroked in white. The transactional pages (pricing, signup, dashboards) flip to a cream-mint canvas with pastel aloe and pistachio greens, the same pill button vocabulary, and Inter for UI body. The two tracks share typographic DNA but diverge sharply in canvas polarity — and that choice is the brand.

colors:
  primary: "#000000"
  ink: "#000000"
  on-primary: "#ffffff"
  on-dark: "#ffffff"
  canvas-night: "#000000"
  canvas-night-elevated: "#0a0a0a"
  canvas-light: "#ffffff"
  canvas-cream: "#fbfbf5"
  surface-elevated-dark: "#1e2c31"
  shade-30: "#d4d4d8"
  shade-40: "#a1a1aa"
  shade-50: "#71717a"
  shade-60: "#52525b"
  shade-70: "#3f3f46"
  hairline-light: "#e4e4e7"
  hairline-dark: "#1e2c31"
  aloe-10: "#c1fbd4"
  pistachio-10: "#d4f9e0"
  link-cool-1: "#9dabad"
  link-cool-2: "#9797a2"
  link-cool-3: "#bdbdca"
  link-mint: "#99b3ad"

typography:
  display-xxl:
    fontFamily: "NeueHaasGrotesk Display, Helvetica, Arial, sans-serif"
    fontSize: 96px
    fontWeight: 330
    lineHeight: 1.0
    letterSpacing: 2.4px
    fontFeature: ss03
  display-xl:
    fontFamily: "NeueHaasGrotesk Display, Helvetica, Arial, sans-serif"
    fontSize: 70px
    fontWeight: 330
    lineHeight: 1.0
    letterSpacing: 0
    fontFeature: ss03
  display-lg:
    fontFamily: "NeueHaasGrotesk Display, Helvetica, Arial, sans-serif"
    fontSize: 55px
    fontWeight: 330
    lineHeight: 1.16
    letterSpacing: 0
    fontFeature: ss03
  display-md:
    fontFamily: "NeueHaasGrotesk Display, Helvetica, Arial, sans-serif"
    fontSize: 48px
    fontWeight: 330
    lineHeight: 1.14
    letterSpacing: 0
    fontFeature: ss03
  heading-xl:
    fontFamily: "NeueHaasGrotesk Display, Helvetica, Arial, sans-serif"
    fontSize: 28px
    fontWeight: 500
    lineHeight: 1.28
    letterSpacing: 0.42px
    fontFeature: ss03
  heading-lg:
    fontFamily: "NeueHaasGrotesk Display, Helvetica, Arial, sans-serif"
    fontSize: 24px
    fontWeight: 400
    lineHeight: 1.14
    letterSpacing: 0.36px
    fontFeature: ss03
  heading-md:
    fontFamily: "NeueHaasGrotesk Display, Helvetica, Arial, sans-serif"
    fontSize: 20px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0.3px
    fontFeature: ss03
  heading-sm:
    fontFamily: "NeueHaasGrotesk Display, Helvetica, Arial, sans-serif"
    fontSize: 18px
    fontWeight: 500
    lineHeight: 1.25
    letterSpacing: 0.72px
    fontFeature: ss03
  body-lg:
    fontFamily: "Inter Variable, Inter, Helvetica, Arial, sans-serif"
    fontSize: 18px
    fontWeight: 550
    lineHeight: 1.56
    letterSpacing: 0
    fontFeature: ss03
  body-md:
    fontFamily: "Inter Variable, Inter, Helvetica, Arial, sans-serif"
    fontSize: 16px
    fontWeight: 420
    lineHeight: 1.5
    letterSpacing: 0
    fontFeature: ss03
  body-strong:
    fontFamily: "Inter Variable, Inter, Helvetica, Arial, sans-serif"
    fontSize: 16px
    fontWeight: 550
    lineHeight: 1.5
    letterSpacing: 0
    fontFeature: ss03
  caption:
    fontFamily: "Inter Variable, Inter, Helvetica, Arial, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.49
    letterSpacing: 0.28px
    fontFeature: ss03
  micro:
    fontFamily: "Inter Variable, Inter, Helvetica, Arial, sans-serif"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: -0.13px
    fontFeature: ss03
  eyebrow-cap:
    fontFamily: "Inter Variable, Inter, Helvetica, Arial, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.2
    letterSpacing: 0.72px
    fontFeature: ss03
  code:
    fontFamily: "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
    fontFeature: ss03

rounded:
  xs: 4px
  sm: 5px
  md: 8px
  lg: 12px
  xl: 20px
  pill: 9999px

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
  button-primary-pill:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.pill}"
    padding: 12px 24px
  button-primary-pill-pressed:
    backgroundColor: "{colors.shade-70}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.pill}"
    padding: 12px 24px
  button-outline-on-dark:
    backgroundColor: "{colors.canvas-night}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.pill}"
    padding: 12px 26px
  button-outline-on-light:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.pill}"
    padding: 12px 24px
  button-aloe-pill:
    backgroundColor: "{colors.aloe-10}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.pill}"
    padding: 12px 24px
  text-input:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 10px 12px
  card-pricing:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  card-pricing-featured:
    backgroundColor: "{colors.aloe-10}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  card-feature-cinematic:
    backgroundColor: "{colors.canvas-night-elevated}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-lg}"
    rounded: "{rounded.lg}"
    padding: 32px
  card-pistachio-band:
    backgroundColor: "{colors.pistachio-10}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  card-photo-frame:
    backgroundColor: "{colors.canvas-night}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: 0px
  pill-tag-mint:
    backgroundColor: "{colors.aloe-10}"
    textColor: "{colors.ink}"
    typography: "{typography.eyebrow-cap}"
    rounded: "{rounded.pill}"
    padding: 4px 12px
  pill-tag-shade:
    backgroundColor: "{colors.shade-30}"
    textColor: "{colors.ink}"
    typography: "{typography.eyebrow-cap}"
    rounded: "{rounded.pill}"
    padding: 4px 12px
  nav-bar-light:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: 16px 24px
  nav-bar-dark:
    backgroundColor: "{colors.canvas-night}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: 16px 24px
  link-on-dark:
    backgroundColor: "{colors.canvas-night}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: 0px
  footer-dark:
    backgroundColor: "{colors.canvas-night}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
    padding: 64px 24px
  footer-light:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
    padding: 64px 24px
---
```
