# Figma · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　黑色边框和粉彩几何块交替出现。选框、间距与深色文字共同解释对象之间的关系。

Figma 的营销画布在系统层面是一个编辑器清理后的黑白框架。Chrome（顶部导航、主体类型、底部栏、主操作按钮）为单色。标题采用 `{typography.display-xl}` 字体，`figmaSans` 字重，负字距强烈，正文文本在相同变体家族的 320 到 340 字重之间浮动，小号等宽字体 `{typography.eyebrow}` 和 `{typography.caption}`（figmaMono，全大写，正字距）作为章节标记。每个操作按钮都是胶囊形 `{rounded.pill}`，整个网站的主要操作均为相同的黑色 `{components.button-primary}` 配同色白色 `{components.button-secondary}`。

设计的独特之处在于单色首尾**之间**的内容。页面反复穿插大幅**色块分区**，以青柠、淡紫、奶油、薄荷、粉红、珊瑚等柔和色调搭配深藏蓝。色块横跨内容区，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`。每块都承载一段故事，占据接近一屏的高度，像贴在干净墙面上的巨幅便签。FigJam 最常用浅彩色，首页轮换整个色系，定价页则用青柠色常见问题区收尾。各页沿用同一套视觉语言，节奏各有侧重。

这是一个建立在对比基础上的系统：单色金属感让色块显得有目的性而非装饰性，而色块则让单色金属感看起来像编辑用纸而非企业级 SaaS 产品。密度充足，显示尺寸下的行高紧凑，界面从不依赖阴影或渐变来完成色块和自信的排版已经实现的功能。

**关键特性：**
- 单色系统核心：`{colors.primary}`（黑色）和`{colors.canvas}`（白色）承载每一个CTA、每一行正文、每一个页脚链接。
- oversized pastel **色块区域**（`{colors.block-lime}`、`{colors.block-lilac}`、`{colors.block-cream}`、`{colors.block-mint}`、`{colors.block-pink}`、`{colors.block-coral}`、`{colors.block-navy}`）定义了每一页长篇内容的叙事节奏。
- 按钮仅采用胶囊形 — `{rounded.pill}` 用于文字型CTA，`{rounded.full}` 用于图标按钮。全系统无方形按钮。
- 使用`figmaSans`可变字体，在异常精细的字重层级（320，330，340，450，480，540）中呈现 — 字体系统呈现为统一语调，具有弹性变化，而非多字重家族。
- 在展示尺寸上采用紧密的负字间距（-1.72px 在 86px，-0.96px 在 64px）形成自信的编辑节奏。
- `figmaMono` 专用于分类标签、标题栏和图注 — 始终为大写，正向字距 — 用于标识分类结构，而不与展示字体竞争。
- 色块页面节奏（首页）：白色首屏 → 滚动条区块 → 白色功能区块 → 绿色系统区块 → 深蓝船产品区块 → 橙色开发者区块 → 白色模板网格 → 白色页脚。

## 配色

> **中文导读**　先看主色 `#000000`，再对照以下色值在背景、文字和操作中的分工。`primary`（#000000）、`on-primary`（#ffffff）、`ink`（#000000）、`canvas`（#ffffff）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#000000` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `ink` | `#000000` | `文字与图形` |
| `canvas` | `#ffffff` | `画布` |
| `inverse-canvas` | `#000000` | `反色` |
| `inverse-ink` | `#ffffff` | `反色` |
| `on-inverse-soft` | `#ffffff` | `对应背景上的前景色` |
| `hairline` | `#e6e6e6` | `细边线` |
| `hairline-soft` | `#f1f1f1` | `细边线` |
| `surface-soft` | `#f7f7f5` | `界面表面` |
| `block-lime` | `#dceeb1` | `专用色，参照下文` |
| `block-lilac` | `#c5b0f4` | `专用色，参照下文` |
| `block-cream` | `#f4ecd6` | `专用色，参照下文` |
| `block-pink` | `#efd4d4` | `专用色，参照下文` |
| `block-mint` | `#c8e6cd` | `专用色，参照下文` |
| `block-coral` | `#f3c9b6` | `专用色，参照下文` |
| `block-navy` | `#1f1d3d` | `专用色，参照下文` |
| `accent-magenta` | `#ff3d8b` | `强调` |
| `semantic-success` | `#1ea64a` | `语义状态` |
| `overlay-scrim` | `#000000` | `专用色，参照下文` |

> 来源页面：figma.com（首页），/design/，/figjam/brainstorming-tool/，/pricing/，/contact/。

### 品牌与强调色
- **黑色** ({colors.primary}): 系统主色。每一个主操作按钮、每一个标题、每一行正文、横幅条、深色区域的反色背景。
- **白色** ({colors.on-primary}): 在黑色背景上显示的反色文字；同时也是次级胶囊按钮的前景色 (`{components.button-secondary}`)。
- **品红促销色** ({colors.accent-magenta}): 一种饱和的促销型粉红色，专用于促销类内联按钮——例如在薰衣草色“保留席位”发布说明横幅中出现。使用需极为克制；它不是某个区域的主色。

### 界面底色
- **底图色** ({colors.canvas}): 页面默认背景色，以及每个白色卡片的主体背景。
- **反底图色** ({colors.inverse-canvas}): 页脚、横幅条，以及部分“商品上新”风格故事区域。
- **浅白底色** ({colors.surface-soft}): 用于图标按钮、模板卡片和功能图示卡片的浅米色背景，当它们置于白色背景上时。
- **细线** ({colors.hairline}): 表单输入框、价格卡片和表格分隔线的边框 (1px)。
- **细线浅色** ({colors.hairline-soft}): 更细微的分隔线——比较表格的行分隔线和页脚列线。
- **块状黄绿** ({colors.block-lime}): **系统 / 常见问题 / 联系表单** 的标志性颜色区块。贯穿首页、定价页、联系页等场景。
- **块薰衣草** ({colors.block-lilac}): 首屏主视觉区块在 `/design/` 上；同时也是行内版发布说明推广横幅。
- **块奶油** ({colors.block-cream}): 温和温暖的背景色 — FigJam 首屏条、模板网格区。
- **块薄荷** ({colors.block-mint}): FigJam 轻柔色系区域。
- **块粉红** ({colors.block-pink}): FigJam 轻柔色系区域。
- **块珊瑚** ({colors.block-coral}): 首页“发布产品”珊瑚故事区块。
- **块海军蓝** ({colors.block-navy}): 深靛色故事区块 — 唯一出现在页脚之下的深色背景区域。

### 文字
- **墨色** ({colors.ink}): 所有标题、正文和副标题文字在浅色背景上。营销场景中无更柔和的中灰文字角色 — 正文始终为黑色，字重 320 至 340，字重（而非透明度）决定层级。
- **反墨色** ({colors.inverse-ink}): 在反色背景上（页脚、滚动条条、海军蓝色区块）的文字。
- **在反色浅色** ({colors.on-inverse-soft}): 白色在约 16% 透明度下用于与深色区域对比的圆形图标按钮表面（配色取自基础色；透明度在渲染时应用）。

### 语义色
- **成功绿色** ({colors.semantic-success}): 价格对比表中的勾选标记。作为图形填充使用，而非背景色。
- **遮罩层**（{colors.overlay-scrim}）：弹窗和视频浮层后方使用黑色，不透明度约 60%。词元只记录底色，不透明度在渲染时设置。

## 字体排版

> **中文导读**　标题样张使用 `figmaSans`，字号 `86px`，字重 `340`，行高 `1.0`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `figmaSans` | `86px` | `340` | `1.0` | `-1.72px` |
| `display-lg` | `figmaSans` | `64px` | `340` | `1.1` | `-0.96px` |
| `headline` | `figmaSans` | `26px` | `540` | `1.35` | `-0.26px` |
| `subhead` | `figmaSans` | `26px` | `340` | `1.35` | `-0.26px` |
| `card-title` | `figmaSans` | `24px` | `700` | `1.45` | `0` |
| `body-lg` | `figmaSans` | `20px` | `330` | `1.4` | `-0.14px` |
| `body` | `figmaSans` | `18px` | `320` | `1.45` | `-0.26px` |
| `body-sm` | `figmaSans` | `16px` | `330` | `1.45` | `-0.14px` |
| `link` | `figmaSans` | `20px` | `480` | `1.4` | `-0.10px` |
| `button` | `figmaSans` | `20px` | `480` | `1.4` | `-0.10px` |
| `eyebrow` | `figmaMono` | `18px` | `400` | `1.3` | `0.54px` |
| `caption` | `figmaMono` | `12px` | `400` | `1.0` | `0.60px` |

### 字体族

- **figmaSans** — Figma的专有可变字体；备用堆栈`figmaSans Fallback, SF Pro Display, system-ui, helvetica`。可变字重轴以异常精细的步长（320, 330, 340, 450, 480, 540, 700）使用——设计系统呈现为单一声音的渐变变化，而非阶梯式字重家族
- **figmaMono** — 专有等宽字体；备用`figmaMono Fallback, SF Mono, menlo`。仅用于眉标标签和字幕，始终为大写并带有正向字间距

OpenType `kern` 在所有角色中启用

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 86px | 340 | 1.00 | -1.72px | 首屏标题（首页、FigJam）|
| `{typography.display-lg}` | 64px | 340 | 1.10 | -0.96px | 小节开头标题 |
| `{typography.headline}` | 26px | 540 | 1.35 | -0.26px | 颜色区块内的故事块标题 |
| `{typography.subhead}` | 26px | 340 | 1.35 | -0.26px | 长段落引言，尺寸接近标题层级 |
| `{typography.card-title}` | 24px | 700 | 1.45 | 0 | 价格层级标题、功能卡片标题 |
| `{typography.body-lg}` | 20px | 330 | 1.40 | -0.14px | 首屏和联系表单中的引导正文内容、表单标签 |
| `{typography.body}` | 18px | 320 | 1.45 | -0.26px | 默认正文 |
| `{typography.body-sm}` | 16px | 330 | 1.45 | -0.14px | 卡片正文、页脚链接列表 |
| `{typography.link}` | 20px | 480 | 1.40 | -0.10px | 直接链接强调 |
| `{typography.button}` | 20px | 480 | 1.40 | -0.10px | 所有胶囊按钮，主按钮和次按钮 |
| `{typography.eyebrow}` | 18px | 400 | 1.30 | 0.54px | figmaMono 大写部分标题眉线 |
| `{typography.caption}` | 12px | 400 | 1.00 | 0.60px | figmaMono 大写副标题、页脚列标题 |

### 排版原则

- **字重，而非字号，决定正文的层级。** 一段 20px 字重为 330 的正文，与一个 20px 字重为 480 的链接并列——眼睛无需改变字号即可识别重点。
- **负字距随字号变化。** display-xl 拉伸 -1.72px；subhead 仅拉伸 -0.26px。正文保持接近零。结果是具有编辑感的显示字体，同时不牺牲正文阅读的可读性。
- **等宽字体是分类，而非正文。** figmaMono 仅用于眉线和副标题——绝不能用于设置段落。
- **显示类采用紧凑行高，正文类采用宽松行高。** 显示字号范围为 1.00–1.10；正文行高范围为 1.40–1.45。这种对比强化了标题是视觉图形、正文是供阅读的定位。

### 关于字体替代方案

若无法获取 figmaSans / figmaMono，可使用 **Inter**（或 **Geist**）作为无衬线字体，以及 **JetBrains Mono**（或 **Geist Mono**）作为等宽字体。Inter 在可变字重下与 figmaSans 使用的精细字重轴高度匹配；需手动将行高降低约 0.02，以补偿 Inter 稍高的 x 高度。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `hair`（1px）、`xxs`（4px）、`xs`（8px）、`sm`（12px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `hair` | `1px` |
| `xxs` | `4px` |
| `xs` | `8px` |
| `sm` | `12px` |
| `md` | `16px` |
| `lg` | `24px` |
| `xl` | `32px` |
| `xxl` | `48px` |
| `section` | `96px` |

### 间距系统

- **基础单位**：8px。
- **Tokens（前言部分）**：`{spacing.hair}` 1px · `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 24px · `{spacing.xl}` 32px · `{spacing.xxl}` 48px · `{spacing.section}` 96px。
- 段落内部间距：`{spacing.xxl}`（48px）在颜色块区域。
- 卡片内部间距：`{spacing.lg}`（24px）在定价卡片和模板卡片中。
- 表单输入框间距：`{spacing.sm}` 12px 垂直 · 14px 水平。
- 按钮间距：`{spacing.xs}` 8px 垂直 · `{spacing.lg}` 24px 水平（胶囊形按钮），其中不对称的 `8px 18px 10px` 在 `button-secondary` 处提取，使按钮类型在视觉上向内偏移。
- 全局节奏常量：`{spacing.section}`（96px）——主页、定价页和 FigJam 页面中主要内容区块之间的垂直间距保持一致。

### 网格与容器

- 最大内容宽度约为 1280px（其中一个明确的断点），两侧栏间距在桌面端从 `{spacing.xxl}` 缩放至移动端的 `{spacing.lg}`。
- 桌面端价格对比页和FigJam模板画廊采用三列和四列网格布局
- 色块区域打破列网格——内容宽度全铺，内部在圆角`{rounded.lg}`处完全延伸，然后放置一个独立的编辑内容列，包含标题与正文

### 空白空间设计哲学

留白被用来让色块显得有意识。每两个色块之间，页面回归白色背景，并留出 `{spacing.section}` 的呼吸空间。在色块内部，文字本身拥有充足的侧边边距（通常每侧超过 1/4 的色块宽度），使色块看起来像海报，而非一整面文字墙。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0（平实） | 无阴影，无边框 | 用于色块区域、反色背景页脚、首屏主视觉的默认样式 |
| 1（细线） | 1px `{colors.hairline}` 边框在 `{colors.canvas}` 上 | 价格卡片、表单输入框、对比表格单元格 |
| 2（柔和层次） | 轻微投影阴影，约 0 4px 16px rgba(0,0,0,0.06) | 浮动模板卡片、下拉菜单 |
| 3（模态） | 更强的阴影 + `{colors.overlay-scrim}` 在后方 | 视频/图片弹窗覆盖层 |

Figma 的营销系统是影-光设计——颜色块取代了传统层级。大多数 SaaS 网站使用带有阴影的白色卡片来吸引注意力，而 Figma 使用饱和的背景面板。这种设计让真实的阴影（例如，一个悬浮在奶油色区域上的模板卡片）显得格外突出，成为值得留意的例外。

### 装饰性深度

- **颜色块区域** 是主要的深度表现手段。从白色画布变为青色 / 紫罗兰色 / 奶油色的转变，即为区域分隔。
- **类似便签风格的组件缩略图** 在 FigJam 中——略微偏轴的柔和矩形，排列如板上的便签——被解读为拼贴，而非卡片堆叠。
- **嵌入式产品 UI 原型**（Figma 设计面板、FigJam 画布片段）以平面组合形式呈现于颜色块上；其内部阴影细微，并保留在原型内部。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（2px）、`sm`（6px）、`md`（8px）、`lg`（24px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `2px` |
| `sm` | `6px` |
| `md` | `8px` |
| `lg` | `24px` |
| `xl` | `32px` |
| `pill` | `50px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 2px | 锚点/链接装饰角 |
| `{rounded.sm}` | 6px | 小型标签，子导航标签页 |
| `{rounded.md}` | 8px | 表单输入框，列表项，图像框 |
| `{rounded.lg}` | 24px | 价格卡片，颜色块区域，大图容器 |
| `{rounded.xl}` | 32px | 首屏功能面板，超大提示框 |
| `{rounded.pill}` | 50px | 所有文本型 CTA（主要、次要、标签切换） |
| `{rounded.full}` | 9999px | 圆形图标按钮，对比表格的勾选图形 |

### 摄影与插图的几何规则

- 图片框使用 `{rounded.md}` (8px) — 足够宽敞以显得亲切，又足够保守以呈现编辑风格。
- 首页网格中的模板缩略图置于 `{rounded.md}` 格式方块中，嵌入预览周围保留 `{spacing.md}` 内部间距。
- FigJam 浅色便签组件缩略图保留一个微小的 `{rounded.sm}` 圆角，以模仿真实的便利贴纸张。
- 市场宣传界面中不出现头像圆圈 — Figma 的市场宣传避免人物拟人化。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“编辑自动布局组件”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 10px 20px` |
| `button-primary-pressed` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.pill}` |
| `button-secondary` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 8px 18px 10px` |
| `button-tertiary-text` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.link} · 圆角 {rounded.full} · 内边距 8px 12px` |
| `button-icon-circular` | `背景色 {colors.surface-soft} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.full} · size 40px` |
| `button-icon-circular-inverse` | `背景色 {colors.on-inverse-soft} · 文字色 {colors.inverse-ink} · 排版 {typography.button} · 圆角 {rounded.full} · size 40px` |
| `button-magenta-promo` | `背景色 {colors.accent-magenta} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 10px 18px` |
| `pricing-tab-default` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 8px 18px` |
| `pricing-tab-selected` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 8px 18px` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.md} · 内边距 12px 14px` |
| `text-input-focused` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.md} · 内边距 12px 14px` |
| `pricing-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 24px` |
| `pricing-card-feature-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.xs}` |
| `color-block-section` | `背景色 {colors.block-lime} · 文字色 {colors.ink} · 排版 {typography.subhead} · 圆角 {rounded.lg} · 内边距 48px` |
| `color-block-section-lilac` | `背景色 {colors.block-lilac} · 文字色 {colors.ink} · 排版 {typography.subhead} · 圆角 {rounded.lg} · 内边距 48px` |
| `color-block-section-navy` | `背景色 {colors.block-navy} · 文字色 {colors.inverse-ink} · 排版 {typography.subhead} · 圆角 {rounded.lg} · 内边距 48px` |
| `promo-banner-lilac` | `背景色 {colors.block-lilac} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.md} · 内边距 16px 24px` |
| `template-card` | `背景色 {colors.surface-soft} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.md} · 内边距 16px` |
| `feature-illustration-tile` | `背景色 {colors.surface-soft} · 文字色 {colors.ink} · 排版 {typography.eyebrow} · 圆角 {rounded.md} · 内边距 24px` |
| `top-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.xs} · 高度 56px` |
| `marquee-strip` | `背景色 {colors.inverse-canvas} · 文字色 {colors.inverse-ink} · 排版 {typography.body-sm} · 圆角 {rounded.xs} · 高度 36px` |
| `comparison-checkmark` | `背景色 {colors.canvas} · 文字色 {colors.semantic-success} · 排版 {typography.body-sm} · 圆角 {rounded.full} · size 16px` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.caption} · 圆角 {rounded.xs} · 内边距 64px 32px` |

### 按钮

**`button-primary`** — 顶部导航、每个首屏主视觉以及每个结束 CTA 中出现的黑色“免费开始使用”胶囊按钮。
- 背景 `{colors.primary}`，文字颜色 `{colors.on-primary}`，排版 `{typography.button}`，内边距 10px 20px，圆角 `{rounded.pill}`。
- 按下状态存在于 `button-primary-pressed`（同一界面底色；实际网站依赖微尺度变化而非深色填充）。

**`button-secondary`** — 白色胶囊按钮，黑色文字。用于三级导航操作（“联系销售”）以及作为主操作按钮的视觉对应项。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.button}`，内边距 8px 18px 10px（垂直不对称以实现文字视觉居中），圆角 `{rounded.pill}`。无边框。

**`button-tertiary-text`** — 纯文本链接，样式为顶部导航和页脚中的按钮点击区域。
- 背景`{colors.canvas}`，文字`{colors.ink}`，字体`{typography.link}`，圆角`{rounded.full}`（仅命中目标），内边距`{spacing.xs}` `{spacing.sm}`

**`button-icon-circular`** — 用于轮播控件、社交链接以及轻色背景上内联操作的圆形图标按钮，文字 40px。
- 背景 `{colors.surface-soft}`，文字 `{colors.ink}`，圆角 `{rounded.full}`，尺寸 40px。

**`button-icon-circular-inverse`** — 相同形状，用于反色画布/深色区块上。
- 背景 `{colors.on-inverse-soft}`（半透明白色），文字 `{colors.inverse-ink}`，圆角 `{rounded.full}`，尺寸 40px。

**`button-magenta-promo`** — 仅用于促销场景（如薰衣草色“保留席位”发布说明横幅）的饱和粉胶囊按钮。专为Figma产品团队希望CTA在已有着色面板上突出时使用。
- 背景 `{colors.accent-magenta}`，文字颜色 `{colors.on-primary}`，排版 `{typography.button}`，圆角 `{rounded.pill}`，内边距 10px 18px。

### 价格标签切换卡

**`pricing-tab-default`** + **`pricing-tab-selected`** — 用于在 `/pricing/` 上切换“入门版/专业版/组织版/企业版”的胶囊切换按钮。
- 默认：背景 `{colors.canvas}`，文字 `{colors.ink}`，圆角 `{rounded.pill}`。
- 选中状态：背景 `{colors.primary}`，文字 `{colors.on-primary}` —— 与 `button-primary` 完全相同，使选中标签看起来像一个主动的CTA，而非被动状态。

### 输入与表单

**`text-input`** + **`text-input-focused`** — `/contact/` 上的表单字段及定价座位数步进器。
- 背景 `{colors.canvas}`，文字颜色 `{colors.ink}`，排版 `{typography.body}`，圆角 `{rounded.md}`，内边距 12px 14px。
- 聚焦状态保持相同底色——通过环形反馈传达聚焦状态，而非文字填充变化

### 卡片与容器

**`pricing-card`** — 每个层级在 `/pricing/` 中。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body}`，圆角 `{rounded.lg}`，内边距 `{spacing.lg}`。采用 `{colors.hairline}` 描边，而非阴影。

**`pricing-card-feature-row`** — 比较表格中的一行。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-sm}`。行分隔线为 `{colors.hairline-soft}`。

**`template-card`** — 首页“人们正在创作什么”网格及 FigJam 模板画廊中的缩略图卡片。
- 背景 `{colors.surface-soft}`，文字颜色 `{colors.ink}`，排版 `{typography.body-sm}`，圆角 `{rounded.md}`，内边距 `{spacing.md}`。

**`feature-illustration-tile`** — 更大的组成卡片，用于展示产品 UI 原型或柔和插画。
- 背景 `{colors.surface-soft}`，文字颜色 `{colors.ink}`，排版 `{typography.eyebrow}`，圆角 `{rounded.md}`，内边距 `{spacing.lg}`。

### 颜色块区域（标志性设计）

Figma 市场营销的核心界面。每个区域均为全宽度内容面板，圆角 `{rounded.lg}`，内部内边距 `{spacing.xxl}`。变体：

**`color-block-section`** — 绿色底色用于“系统”类故事（首页）、定价 FAQ 以及联系表单。
- 背景 `{colors.block-lime}`，文字颜色 `{colors.ink}`，排版 `{typography.subhead}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`。

**`color-block-section-lilac`** — 紫罗兰底色用于 `/design/` 首屏主视觉和 FigJam 突出展示区域。
- 背景 `{colors.block-lilac}`，其余结构完全相同。

**`color-block-section-navy`** — 深靛色背景用于首页“Ship products”故事区块。是唯一位于页脚之上的逆色块界面底色。
- 背景 `{colors.block-navy}`，文字 `{colors.inverse-ink}`，其余结构完全相同。

（奶油色、薄荷色、粉红色和珊瑚色区块变体遵循相同形状，其对应的 `{colors.block-*}` 背景底色一致。）

### 促销横幅

**`promo-banner-lilac`** — 发布说明 / “预留席位”内嵌横幅，悬浮在联系表单上方。
- 背景 `{colors.block-lilac}`，文字 `{colors.ink}`，字体 `{typography.body-sm}`，圆角 `{rounded.md}`，内边距 `{spacing.md}` `{spacing.lg}`。右侧带有 `button-magenta-promo`。

### 导航

**`top-nav`** — 固定的白色条带，包含品牌Logo、主要导航链接、登录链接，以及右对齐的 `button-secondary`（“联系销售”）和 `button-primary`（“免费开始”）配对按钮。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-sm}`，高度 56px。
- 移动端：主要导航链接折叠为汉堡菜单，打开全屏覆盖层；两个胶囊型CTA按钮始终可见于条带中。

**`marquee-strip`** — 位于导航下方的细黑条带，内容为滚动显示的白色客户Logo。
- 背景 `{colors.inverse-canvas}`，文字 `{colors.inverse-ink}`，字体 `{typography.body-sm}`，高度 36px。

### 对比图标

**`comparison-checkmark`** — 用于定价对比矩阵中的绿色勾选图标。
- 背景 `{colors.canvas}`，图标颜色 `{colors.semantic-success}`，圆角 `{rounded.full}`，尺寸 16px。

### 页脚

**`footer`** — 白色画布上密集的链接网格，左上角放置“Figma”标志，采用显示字重。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.caption}` 用于列标题和小链接，上下内边距 `{spacing.section}`，左右边距 `{spacing.xl}`。

## 设计建议与禁忌

> **中文导读**　应用到创意协作时，保持“黑框浅彩拼贴风”的视觉层次。用于财务对账前，先复核信息密度与主操作的可见性。

### 做

- 保留 `{colors.primary}` 用于真正的主操作按钮和选定状态（例如 `pricing-tab-selected`）。不要将其用作装饰性强调色。
- 新增叙事区时，从 `{colors.block-*}` 色系中只选**一种**色块铺满内容宽度，圆角用 `{rounded.lg}`，内边距用 `{spacing.xxl}`。
- 保持 `figmaSans` 字体的可变字重——从 320、330、340、480、540、700 中选择，以表达层级结构。避免使用该集合之外的中间字重。
- 仅将 `figmaMono` 用于标题栏和副标题，始终使用大写，且遵循文档中规定的正向字符间距。
- 将每个 CTA 设计为胶囊形（`{rounded.pill}`），每个图标按钮设计为圆形（`{rounded.full}`）。
- 允许页面在每两个颜色块之间**返回白色画布**，使每个颜色块显得有意识、有目的。
- 当一个区块需要主操作和销售/次要操作时，始终搭配 `button-primary` 和 `button-secondary` —— 黑白配色是品牌标志。

### 不做

- 不引入中灰色文字。正文层级来自 `figmaSans` 字重，而非透明度。
- 不要在颜色块区域添加阴影效果——颜色本身即是深度表达。
- 不要在文档未定义的 `{colors.block-*}` 色彩调色板和 `{colors.accent-magenta}` 之外引入新的强调色。例如添加饱和度高的品牌橙色会破坏系统一致性。
- 不要在单个视口内同时显示多个颜色块——Figma 的节奏设计始终通过白色画布将它们分隔开。
- 不要将主操作按钮设计为方形。方形按钮会传递出不同的品牌调性。
- 不要把 `figmaMono` 用于正文内容——它是分类工具，而非阅读类字体。
- 不要将 `pricing-tab-selected` 的黑色填充替换为彩色标签；品牌模式是“选中 = 主界面底色”。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 4k | 1920px | 最大内容宽度保持在 1280px；栏间距扩展 |
| 桌面-XL | 1440px | 默认桌面布局 |
| 桌面端 | 1400px | 对比表格的列宽标准化 |
| 桌面-小屏 | 1280px | 价格 4 级及以上层级的网格结构保持不变 |
| 平板端 | 960px | 价格从 4 级合并至 2 级；导航变为汉堡菜单 |
| 移动端-小屏 | 768px | 颜色块区域变为全屏覆盖（边缘不再有圆角） |
| 移动端 | 560px | display-xl 尺寸从 86px 缩减至约 48px；胶囊型主操作按钮变为全宽 |
| 移动端-极小屏 | 559px | 两栏底部菜单合并为单栏 |

### 触摸目标

- 胶囊形按钮 (`button-primary`, `button-secondary`) 在所有视口尺寸下保持最小 44px 的点击高度 — 通过结合 `{typography.button}` 20px 行高与文档中规定的垂直内边距实现。
- 圆形图标按钮 (`button-icon-circular`) 在桌面端为 40px，在触控视口端扩展为 44px。
- 表单输入项的最小点击目标高度在 `/contact/` 为 48px。

### 压缩策略

- **导航栏**：桌面端的水平导航栏，包含两个右对齐的胶囊按钮，会折叠为一个汉堡菜单叠加在 960px 之下。两个胶囊按钮 (`Contact sales`, `Get started for free`) 保留在 560px 之上的栏中，并在下方叠加区域堆叠。
- **定价层级网格**：4 级及以上 → 2 级及以上在 960px 处 → 1 级及以上位于 768px 之下。胶囊切换按钮保持水平方向，若需要则在 560px 之下水平滚动。
- **色块区域**：在 768px 之上，区域保留其周围的 `{spacing.xxl}` 画布边距，以确保圆角视觉效果；在 768px 之下，圆角被移除，色块延伸至视口边缘，形成海报效果。
- **对比表格**：在 960px 之下，矩阵会折叠为每个层级的折叠面板，以避免水平滚动。

### 图片行为

- 颜色区块内的产品 UI 原型按比例缩放且永不裁剪。在 768px 之下，它们缩小而非重新布局。
- 首页网格中的模板缩略图采用懒加载，并在滚动时动态出现。
- 类便签风格的 FigJam 缩略图在不同断点下始终保持轻微的偏轴旋转——这种旋转是品牌信号，而非仅限于桌面端的装饰效果。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件，并以其 `components:` token 名称引用（例如：`{components.button-primary}`，`{components.color-block-section}`）。
2. 新增分区时，**首先**决定采用哪个 `{colors.block-*}` 词元。底色的选择对最终效果影响最大。
3. 默认正文类型为`{typography.body}`；仅在颜色区块内使用`{typography.subhead}`或`{typography.headline}`。
4. 编辑后运行 `npx @google/design.md lint DESIGN.md` — `broken-ref`、`contrast-ratio` 和 `orphaned-tokens` 警告会自动标记问题。
5. 新增变体作为独立组件条目 (`-pressed`, `-selected`) — 不要埋在正文内容中。
6. 保持 `{colors.primary}` 的稀缺性。若同一视口内出现两个 `button-primary` 实例，说明该部分功能过多 — 将其中一个中立化为 `button-secondary`。
7. 将 `{colors.accent-magenta}` 视为单一色值：每页仅一个促销 CTA，绝不能有两个。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- `{colors.block-*}` 的精确柔和色值源自截图像素；生产环境可能使用未通过 CSS 变量暴露的命名令牌。将文档中的十六进制值视为忠实近似，而非精确的品牌规范。
- 深色模式未被文档化，因为营销站点不提供深色主题 — 最接近的类比是海军蓝色块 (`color-block-section-navy`) 以及反色背景的页脚。
- 表单字段的错误与验证样式在 `/contact/` 上不可见，因为静态截图中未渲染任何错误状态。输入框具有细线边框和圆角 `{rounded.md}`；错误处理未被文档化。
- 动画滚动条和色块揭示动画未被文档化（根据无交互政策）

## 设计词元原值

```yaml
---
version: alpha
name: Figma-design-analysis
description: "A confident black-and-white editorial frame interrupted by oversized, hand-cut pastel color blocks. The marketing canvas is rigorously monochrome — figmaSans variable type, pure white surfaces, pure black ink, pill-shaped CTAs — while each story section drops the page into a saturated lime, lavender, cream, mint, or pink panel that reads like a sticky note placed on a clean desk. The result is a design system that feels both technical and joyful — a tool for serious work, made by people who like color."

colors:
  primary: "#000000"
  on-primary: "#ffffff"
  ink: "#000000"
  canvas: "#ffffff"
  inverse-canvas: "#000000"
  inverse-ink: "#ffffff"
  on-inverse-soft: "#ffffff"
  hairline: "#e6e6e6"
  hairline-soft: "#f1f1f1"
  surface-soft: "#f7f7f5"
  block-lime: "#dceeb1"
  block-lilac: "#c5b0f4"
  block-cream: "#f4ecd6"
  block-pink: "#efd4d4"
  block-mint: "#c8e6cd"
  block-coral: "#f3c9b6"
  block-navy: "#1f1d3d"
  accent-magenta: "#ff3d8b"
  semantic-success: "#1ea64a"
  overlay-scrim: "#000000"

typography:
  display-xl:
    fontFamily: figmaSans
    fontSize: 86px
    fontWeight: 340
    lineHeight: 1.00
    letterSpacing: -1.72px
    fontFeature: kern
  display-lg:
    fontFamily: figmaSans
    fontSize: 64px
    fontWeight: 340
    lineHeight: 1.10
    letterSpacing: -0.96px
    fontFeature: kern
  headline:
    fontFamily: figmaSans
    fontSize: 26px
    fontWeight: 540
    lineHeight: 1.35
    letterSpacing: -0.26px
    fontFeature: kern
  subhead:
    fontFamily: figmaSans
    fontSize: 26px
    fontWeight: 340
    lineHeight: 1.35
    letterSpacing: -0.26px
    fontFeature: kern
  card-title:
    fontFamily: figmaSans
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.45
    letterSpacing: 0
    fontFeature: kern
  body-lg:
    fontFamily: figmaSans
    fontSize: 20px
    fontWeight: 330
    lineHeight: 1.40
    letterSpacing: -0.14px
    fontFeature: kern
  body:
    fontFamily: figmaSans
    fontSize: 18px
    fontWeight: 320
    lineHeight: 1.45
    letterSpacing: -0.26px
    fontFeature: kern
  body-sm:
    fontFamily: figmaSans
    fontSize: 16px
    fontWeight: 330
    lineHeight: 1.45
    letterSpacing: -0.14px
    fontFeature: kern
  link:
    fontFamily: figmaSans
    fontSize: 20px
    fontWeight: 480
    lineHeight: 1.40
    letterSpacing: -0.10px
    fontFeature: kern
  button:
    fontFamily: figmaSans
    fontSize: 20px
    fontWeight: 480
    lineHeight: 1.40
    letterSpacing: -0.10px
    fontFeature: kern
  eyebrow:
    fontFamily: figmaMono
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.30
    letterSpacing: 0.54px
    fontFeature: kern
  caption:
    fontFamily: figmaMono
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.00
    letterSpacing: 0.60px
    fontFeature: kern

rounded:
  xs: 2px
  sm: 6px
  md: 8px
  lg: 24px
  xl: 32px
  pill: 50px
  full: 9999px

spacing:
  hair: 1px
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  xxl: 48px
  section: 96px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 10px 20px
  button-primary-pressed:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
  button-secondary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 8px 18px 10px
  button-tertiary-text:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.link}"
    rounded: "{rounded.full}"
    padding: 8px 12px
  button-icon-circular:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    size: 40px
  button-icon-circular-inverse:
    backgroundColor: "{colors.on-inverse-soft}"
    textColor: "{colors.inverse-ink}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    size: 40px
  button-magenta-promo:
    backgroundColor: "{colors.accent-magenta}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 10px 18px
  pricing-tab-default:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 8px 18px
  pricing-tab-selected:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 8px 18px
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: 12px 14px
  text-input-focused:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: 12px 14px
  pricing-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: 24px
  pricing-card-feature-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.xs}"
  color-block-section:
    backgroundColor: "{colors.block-lime}"
    textColor: "{colors.ink}"
    typography: "{typography.subhead}"
    rounded: "{rounded.lg}"
    padding: 48px
  color-block-section-lilac:
    backgroundColor: "{colors.block-lilac}"
    textColor: "{colors.ink}"
    typography: "{typography.subhead}"
    rounded: "{rounded.lg}"
    padding: 48px
  color-block-section-navy:
    backgroundColor: "{colors.block-navy}"
    textColor: "{colors.inverse-ink}"
    typography: "{typography.subhead}"
    rounded: "{rounded.lg}"
    padding: 48px
  promo-banner-lilac:
    backgroundColor: "{colors.block-lilac}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
    padding: 16px 24px
  template-card:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
    padding: 16px
  feature-illustration-tile:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.eyebrow}"
    rounded: "{rounded.md}"
    padding: 24px
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.xs}"
    height: 56px
  marquee-strip:
    backgroundColor: "{colors.inverse-canvas}"
    textColor: "{colors.inverse-ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.xs}"
    height: 36px
  comparison-checkmark:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.semantic-success}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.full}"
    size: 16px
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
    padding: 64px 32px
---
```
