# Renault · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　黑白车型图录使用一条明黄强调线提示当前选项，续航信息按对齐的数字列显示。

Renault 在土耳其市场的营销界面采用毫不妥协的高对比度设计：一个
浏览场景使用白色画布，产品故事场景使用黑色画布，且
仅保留一个阳光黄色强调色（`{colors.primary}` — `#ffed00`）用于
最具决定性的行动。品牌的现代化扁平菱形标志定下基调——几何感、自信、略带工业风——整个系统也相应遵循。方形角占主导，细线边框罕见，层级通过色彩块表达而非阴影。
风格 — 几何感、自信、略带工业风 — 且系统设计遵循这一风格
无次级衬线字体，无装饰斜体，无手写体——这种纪律性正是其标志。
通过色彩区块表达，而非阴影

字体设计具有整体性。网站上的所有文字均使用 **NouvelR**
Renault 的定制显示家族，强烈偏好字重 700 在
文字尺寸（搭配紧密的 `lineHeight: 0.95`）和字重 400 用于正文。There
无次要衬线，无装饰斜体，无手写体——设计的纪律是签名。
标志性元素。

页面节奏在三种表面模式之间循环：一种是**白色目录模式**用于
列表和配置器 (`{colors.canvas}` 采用极细线宽
`{colors.hairline}` 分割线)，首屏主视觉的**黑色叙事模式**
生活方式图片，以及活动页面下半部分的黑色叙事模式，以及点缀在整体中性配色中的短暂黄色涂鸦)
**黄色强调时刻**（`{colors.primary}` 图片块、"NEW" 标签、R5编码的黄色画面截图）点缀在整体中性配色中。
黄色油漆斑点）点缀在整体中性色系之中。

**关键特性：**
- 两色画布系统 — `{colors.canvas}`（白色）用于浏览，`{colors.surface-dark}`（黑色）用于叙事 — 以全屏条带形式切换，而非渐变过渡。
- 一种单一品牌强调色 — `{colors.primary}` Sunlight Yellow — 仅用于主要CTA、"NEW"徽章、R5首屏摄影以及配置器点状指示器。
- **NouvelR无处不在**，`{typography.display-xl}` 标题采用 56px 字重 700 / `lineHeight: 0.95`，使多行标题紧凑排列且整齐堆叠。
- 方形几何结构：`{rounded.xs}` (2px) 用于按钮，`{rounded.none}` 用于卡片和产品卡片，`{rounded.pill}` 专用于次导航芯片和装饰性徽章。
- 以摄影为核心的卡片设计 — 车辆照片完整填充在原本中性的卡片内，文案堆叠在下方而非覆盖其上。
- 页面级节奏循环为白色 → 黑色 → 黄色强调色 → 黑色，品牌标识和页脚始终以 `{colors.surface-dark}` 结尾。

## 配色

> **中文导读**　先看主色 `#ffed00`，再对照以下色值在背景、文字和操作中的分工。`primary`（#ffed00）、`primary-deep`（#e6d200）、`on-primary`（#000000）、`ink`（#000000）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#ffed00` | `主要操作` |
| `primary-deep` | `#e6d200` | `主要操作` |
| `on-primary` | `#000000` | `对应背景上的前景色` |
| `ink` | `#000000` | `文字与图形` |
| `body` | `#222222` | `正文` |
| `charcoal` | `#333333` | `专用色，参照下文` |
| `mute` | `#666666` | `专用色，参照下文` |
| `ash` | `#8a8a8a` | `专用色，参照下文` |
| `stone` | `#c4c4c4` | `专用色，参照下文` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-dark-mute` | `rgba(255,255,255,0.72)` | `对应背景上的前景色` |
| `canvas` | `#ffffff` | `画布` |
| `surface-soft` | `#f7f7f7` | `界面表面` |
| `surface-card` | `#ffffff` | `界面表面` |
| `surface-dark` | `#000000` | `界面表面` |
| `surface-deep` | `#111111` | `界面表面` |
| `hairline` | `#f2f2f2` | `细边线` |
| `hairline-strong` | `#000000` | `细边线` |
| `divider-dark` | `rgba(255,255,255,0.16)` | `专用色，参照下文` |
| `badge-new` | `#ffed00` | `专用色，参照下文` |
| `link` | `#0000ee` | `链接` |
| `error` | `#be6464` | `错误` |
| `warning` | `#f0ad4e` | `警告` |
| `success` | `#8dc572` | `成功` |
| `info` | `#337ab7` | `专用色，参照下文` |

### 品牌与强调色
- **Sunlight Yellow** (`{colors.primary}` — `#ffed00`)：品牌强调色。专用于主要CTA、"NEW" / "yeni"徽章、配置器点状指示器以及全屏覆盖的促销卡片。绝不用于装饰。
- **Sunlight Yellow Pressed** (`{colors.primary-deep}` — `#e6d200`)：`{colors.primary}` 按钮和卡片的激活/按下状态。
- **On-Primary** (`{colors.on-primary}` — `#000000`)：在 `{colors.primary}` 背景上显示的标签颜色。黄色始终搭配黑色文字 —— 从不使用白色。

### 界面底色
- **Canvas** (`{colors.canvas}` — `#ffffff`)：页面默认背景和卡片背景。
- **界面底色浅** (`{colors.surface-soft}` — `#f7f7f7`): 用于分组配置项行和非激活表单字段的轻微层级提升。
- **界面底色深** (`{colors.surface-dark}` — `#000000`): 替代画布，用于首屏带状区域、页脚和全屏叙事区域。
- **界面底色深** (`{colors.surface-deep}` — `#111111`): 在 `{colors.surface-dark}` 区域内，为嵌套卡片和表单面板提供一级层级提升。
- **细线** (`{colors.hairline}` — `#f2f2f2`): 白色背景上行之间的柔和 1px 分隔线。
- **细线强** (`{colors.hairline-strong}` — `#000000`): 白色背景上的完整强度分隔线，以及所有卡片和按钮的轮廓线。
- **分隔线深** (`{colors.divider-dark}` — `rgba(255,255,255,0.16)`): 在 `{colors.surface-dark}` 区域内使用的对应低对比度分隔线。

### 文字
- **墨色** (`{colors.ink}` — `#000000`): 白色背景上的主文本颜色。该值也用于logo、图标和轮廓边框——黑色为结构色，非装饰色。
- **正文** (`{colors.body}` — `#222222`): 次级正文文本，避免在长段落中使用纯黑色显得过于沉重。
- **灰黑色** (`{colors.charcoal}` — `#333333`): 标题、元数据和小标签。
- **中性色** (`{colors.mute}` — `#666666`): 辅助文本和非激活导航标签。
- **灰白** (`{colors.ash}` — `#8a8a8a`): 占位文本和禁用标签。
- **石色** (`{colors.stone}` — `#c4c4c4`): 禁用状态下的前景色。
- **深色背景** (`{colors.on-dark}` — `#ffffff`): 主文本在 `{colors.surface-dark}` 背景表面上的显示。
- **深色弱色** (`{colors.on-dark-mute}` — `rgba(255,255,255,0.72)`): 在深色区域中的次要文本；保持品牌高对比度风格，而不使用中灰。

### 语义色
- **错误** (`{colors.error}` — `#be6464`): 用于表单内联错误的淡化去饱和红色。明显比典型纯红色错误状态更温暖。
- **警告** (`{colors.warning}` — `#f0ad4e`): 橙色警示。
- **成功** (`{colors.success}` — `#8dc572`): 淡化绿色确认。
- **信息** (`{colors.info}` — `#337ab7`): 用于信息标签的去饱和中蓝色。
- **链接** (`{colors.link}` — `#0000ee`): 保留未加样式锚点的默认值，用于备用内联文本链接——生产环境中的链接继承 `{colors.ink}`，依赖下划线和字重而非颜色。

## 字体排版

> **中文导读**　标题样张使用 `NouvelR`，字号 `56px`，字重 `700`，行高 `0.95`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `NouvelR` | `56px` | `700` | `0.95` | `0` |
| `display-lg` | `NouvelR` | `40px` | `700` | `0.95` | `0` |
| `display-md` | `NouvelR` | `32px` | `700` | `0.95` | `0` |
| `heading-lg` | `NouvelR` | `24px` | `700` | `0.95` | `0` |
| `heading-md` | `NouvelR` | `20px` | `700` | `0.95` | `0` |
| `heading-sm` | `NouvelR` | `18px` | `700` | `1.0` | `0` |
| `subtitle` | `NouvelR` | `19.2px` | `600` | `1.3` | `0` |
| `body-lg` | `NouvelR` | `18px` | `400` | `1.5` | `0` |
| `body-md` | `NouvelR` | `16px` | `400` | `1.4` | `0` |
| `body-sm` | `NouvelR` | `14px` | `400` | `1.57` | `0` |
| `button-lg` | `NouvelR` | `16px` | `700` | `1.0` | `0` |
| `button-md` | `NouvelR` | `14.4px` | `700` | `1.0` | `0.144px` |
| `button-sm` | `NouvelR` | `13px` | `600` | `1.2` | `0.13px` |
| `caption` | `NouvelR` | `12px` | `400` | `1.4` | `0` |
| `overline` | `NouvelR` | `10px` | `700` | `1.45` | `0` |

### 字体族

整个系统采用 **NouvelR**，雷诺的专有显示字体族，应用于导航、标题、正文、图注及按钮标签。
该字体族具有略微几何化、半紧凑的个性，拥有较高的 x 高度和方形顶端，与菱形标志自然搭配。
标签。该系列具有略微几何化、半紧凑的个性
采用高x轴高度和方形顶端，与菱形标志自然搭配
当无法获得NouvelR授权时，合适的开源替代字体包括

当无法获得 NouvelR 授权时，合适的开源替代方案包括
**Inter Tight**，**Manrope**，或 **HK Grotesk Semi Condensed** — 所有字体均
几何感中带有温暖的质感，能干净适配字重 400 / 600 / 700。
在显示尺寸上将 `lineHeight` 紧凑至 ~0.95，以匹配原始设计；不要
放松它。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 56px | 700 | 0.95 | 0 | 首屏主视觉标题、活动标题（"E-TECH ELEKTRİKLİ", "REVOLUTION"）。 |
| `{typography.display-lg}` | 40px | 700 | 0.95 | 0 | 次级部分标题。 |
| `{typography.display-md}` | 32px | 700 | 0.95 | 0 | 子页面及配置面板中的页面级 H1。 |
| `{typography.heading-lg}` | 24px | 700 | 0.95 | 0 | 部分标题、卡片标题。 |
| `{typography.heading-md}` | 20px | 700 | 0.95 | 0 | 子部分标题、显著标签。 |
| `{typography.heading-sm}` | 18px | 700 | 1.0 | 0 | 卡片标题、列表组标题。 |
| `{typography.subtitle}` | 19.2px | 600 | 1.3 | 0 | 引言段落、首屏副标题。 |
| `{typography.body-lg}` | 18px | 400 | 1.5 | 0 | 长段落正文。 |
| `{typography.body-md}` | 16px | 400 | 1.4 | 0 | 默认正文和表单字段。 |
| `{typography.body-sm}` | 14px | 400 | 1.57 | 0 | 图注、元数据。 |
| `{typography.button-lg}` | 16px | 700 | 1.0 | 0 | 首屏带中的大型 CTA。 |
| `{typography.button-md}` | 14.4px | 700 | 1.0 | 0.144px | 系统中默认按钮标签。 |
| `{typography.button-sm}` | 13px | 600 | 1.2 | 0.13px | 二级导航胶囊、卡片内的小型操作。 |
| `{typography.caption}` | 12px | 400 | 1.4 | 0 | 首页底部披露信息，法规文本。|
| `{typography.overline}` | 10px | 700 | 1.45 | 0 | 标题上方的短大写标签。|

### 排版原则
- 显示字号始终为 700，始终为 `lineHeight: 0.95`。紧凑的字形让品牌显得自信而非刻板。
- 正文保持 400 字重——从不使用 500。正文与显示文字之间的对比是系统的一部分。
- 按钮文字采用微小的正字距（`0.144px`在`{typography.button-md}`上）——几乎不可察觉，但为品牌在号召性用语（CTAs）上所追求的细微机械精确性提供了补充。
- 不斜体，不手写体，不使用装饰性连字。

### 关于字体替代方案

NouvelR 已授权；替代字体（Inter Tight / Manrope / HK Grotesk Semi
压缩版）保留了几何特征，但通常呈现为
在显示尺寸下略微放宽行高——限制显示
`lineHeight` 到 0.95 明确设定，以匹配源文件。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（4px）、`xs`（8px）、`sm`（12px）、`md`（16px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `4px` |
| `xs` | `8px` |
| `sm` | `12px` |
| `md` | `16px` |
| `lg` | `20px` |
| `xl` | `24px` |
| `xxl` | `32px` |
| `xxxl` | `40px` |
| `section` | `80px` |

### 间距系统
- **基础单位**：4px，工作尺度基于 4 和 8 的倍数构建。
- **令牌**：`{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 20px · `{spacing.xl}` 24px · `{spacing.xxl}` 32px · `{spacing.xxxl}` 40px · `{spacing.section}` 80px。
- 段落内边距（全 bleed 区域 → 下一区域）：`{spacing.section}` (80px) 在桌面端，移动端收缩为 `{spacing.xxxl}` (40px)。
- 首屏促销卡片内部间距：`{spacing.xxl}` (32px) 在桌面端所有方向。
- 配置器行垂直间距：`{spacing.xl}` (24px) 顶部/底部，行之间以细线分隔。

### 网格与容器
- **最大内容宽度** ≈ 1440px。超出该范围后，内容保持居中，深色/浅色条带延伸至全屏。
- **首页促销网格**：在桌面端为 2 列的卡片网格，移动设备上缩进至 1 列及以上。每个卡片为方形圆角 (`{rounded.none}`)，背景为摄影图或纯色。
- **车辆范围网格**：在桌面端每行 3 至 4 辆车，平板设备上缩进至 2 列及以上，小移动设备上缩进至 1 列及以上。
- **配置器** 在桌面端使用固定左侧可视化面板（~60% 宽度），右侧为可滚动的选项列表（~40% 宽度）。

### 空白空间设计哲学
- 空白空间是结构性的，而非装饰性的。各部分通过色彩阻隔（白色 → 黑色）分隔，而非软性间距渐变。
- 在卡片和配置器行内部，间距充足但绝不空旷——品牌定位为大众市场，因此密度是可接受的。
- 在白色背景上使用细线 `{colors.hairline}` 分隔线，营造目录的精准感；在深色背景上，`{colors.divider-dark}` 扮演相同角色。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 — 平面 | 无阴影，无边框 | 默认页面底色，全开幅带状区域。|
| 1 — 轮廓线 | 1px 实线 `{colors.hairline-strong}` 或 `{colors.hairline}` | 促销卡片在浅色背景上，车辆卡片，配置面板。|
| 2 — 颜色块层级 | 底色变化（例如 `{colors.canvas}` 卡片置于 `{colors.surface-soft}` 带状区域内部）| 配置详情卡片，相关内容行。|
| 3 — 深色反转 | 卡片切换为 `{colors.surface-dark}`，背景为 `{colors.canvas}` 带状区域 | “Ticari araç” 首屏促销卡片，生活方式叙事卡片。|

虽然能从设计系统中提取投影参数，但在营销页面上
很少看到投影。即使出现也非常轻微（不透明度约 10%，模糊半径 2–4px），
用于配置器中吸附的摘要栏等浮层元素。

### 装饰性深度
- R5 首屏用网格渐变营造纵深，车身剪影后方的光晕由紫转粉再转黄。只有这里依靠光影表现空间，其他区域均用色块和轮廓线区分层次。
- E-TECH 电动动力系统页面在剖面图后方使用明亮的粉到紫渐变，专用于电动子品牌。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（2px）、`sm`（3px）、`md`（4px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `2px` |
| `sm` | `3px` |
| `md` | `4px` |
| `pill` | `46px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 图片瓷砖、车辆卡片、分隔线、横幅带、全屏图片。|
| `{rounded.xs}` | 2px | 默认按钮（主色黄色、次色黑色、轮廓按钮）。|
| `{rounded.sm}` | 3px | 选项卡面板、小型标签。|
| `{rounded.md}` | 4px | 表单标签、内联标签。|
| `{rounded.pill}` | 46px | 二级导航胶囊按钮、"yeni" / "NEW" 标记、装饰性轮播标签。|
| `{rounded.full}` | 9999px | 配置器颜色色块、头像圆点。|

### 摄影几何
- 车辆摄影始终为**方角**（`{rounded.none}`）。不允许使用圆角车辆首屏图片，不允许使用软边车卡。
- 长宽比围绕 **16:9**（首屏带），**1:1**（正方形推广卡片），以及 **4:3**（车辆续航卡片）集中分布。生活方式图片有时为 **2:1** 宽度，用于全屏带。
- 头像和小型头像提示——当存在时——使用 `{rounded.full}` 圆形，以对比整体的方形几何结构。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“规划电动车补能”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.xs} · 内边距 14px 24px · 高度 48px` |
| `button-primary-pressed` | `背景色 {colors.primary-deep} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.xs}` |
| `button-secondary-dark` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.button-md} · 圆角 {rounded.xs} · 内边距 14px 24px` |
| `button-outline-dark` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.xs} · 内边距 13px 23px` |
| `button-outline-light` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.button-md} · 圆角 {rounded.xs} · 内边距 13px 23px` |
| `button-pill` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-sm} · 圆角 {rounded.pill} · 内边距 8px 16px · 高度 36px` |
| `button-icon-square` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.xs} · size 40px` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.none} · 内边距 12px 16px · 高度 48px` |
| `hero-banner` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 圆角 {rounded.none} · 内边距 0` |
| `promo-tile-light` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.heading-lg} · 圆角 {rounded.none} · 内边距 32px` |
| `promo-tile-dark` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.heading-lg} · 圆角 {rounded.none} · 内边距 32px` |
| `promo-tile-yellow` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.heading-lg} · 圆角 {rounded.none} · 内边距 32px` |
| `vehicle-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.none} · 内边距 0` |
| `configurator-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.none} · 内边距 24px 0` |
| `configurator-swatch` | `背景色 {colors.surface-soft} · 圆角 {rounded.full} · size 56px` |
| `badge-new` | `背景色 {colors.badge-new} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 6px 14px` |
| `nav-bar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.none} · 高度 60px` |
| `sub-nav-pill` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-sm} · 圆角 {rounded.pill} · 内边距 8px 16px` |
| `footer` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.body-sm} · 圆角 {rounded.none} · 内边距 64px 24px` |

### 按钮

**`button-primary`** — 黄色 CTA
- 背景 `{colors.primary}`，标签 `{colors.on-primary}`，类型 `{typography.button-md}`，内边距 `14px 24px`，`rounded: {rounded.xs}`。
- 页面上最重要的单个操作（例如：“立即预约”，“计算”，“启动配置器”）。
- 按下状态存在于 `button-primary-pressed`（背景 `{colors.primary-deep}`）。

**`button-secondary-dark`** — 实体黑色 CTA
- 背景 `{colors.surface-dark}`，标签 `{colors.on-dark}`，字体 `{typography.button-md}`，`rounded: {rounded.xs}`。
- 等字重的次级操作按钮搭配 `{component.button-primary}`，或在黄色背景卡片上使用时作为主操作按钮

**`button-outline-dark`** — 在浅色背景上的轮廓型 CTA
- 背景 `{colors.canvas}`，标签 `{colors.ink}`，1px 实线 `{colors.hairline-strong}`，类型 `{typography.button-md}`，`rounded: {rounded.xs}`
- 次级操作；与主操作/次级操作并列出现，用于“Detayları gör”、“Modeller”等场景

**`button-outline-light`** — 在深色背景上的轮廓型 CTA
- 背景 `{colors.surface-dark}`，标签 `{colors.on-dark}`，1px 实线 `{colors.on-dark}`，类型 `{typography.button-md}`，`rounded: {rounded.xs}`
- `{component.button-outline-dark}` 的深色画布对应版本

**`button-pill`** — 二级导航标签
- 背景 `{colors.canvas}`，标签 `{colors.ink}`，1px 实线 `{colors.hairline-strong}`，类型 `{typography.button-sm}`，`rounded: {rounded.pill}`，高度 36px
- 系统中唯一使用胶囊形的场景 — 用于顶级筛选标签（“Servis & randevu”、“Sahiplik dönemi geçişi”、“Kampanyalar”）和配置器标签切换

**`button-icon-square`** — 小型图标按钮
- 背景 `{colors.canvas}`，1px 实线 `{colors.hairline-strong}`，`rounded: {rounded.xs}`，40×40px 正方形
- 轮播图箭头、分享按钮、语言切换器

### 卡片与容器

**`promo-tile-light`** — 白色推广卡片
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，类型 `{typography.heading-lg}`，内边距 `{spacing.xxl}`，`rounded: {rounded.none}`
- 用于首页 2 及以上网格中的“Hybrid araç modelleri”、“binek araç satış kampanyaları”卡片

**`promo-tile-dark`** — 黑色促销卡片
- 背景 `{colors.surface-dark}`，文字 `{colors.on-dark}`，类型 `{typography.heading-lg}`，内边距 `{spacing.xxl}`，`rounded: {rounded.none}`。
- 生活方式/商用车辆叙事卡片（"ticari araç satış kampanyaları"）。

**`promo-tile-yellow`** — 强调色促销卡片
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，类型 `{typography.heading-lg}`，内边距 `{spacing.xxl}`，`rounded: {rounded.none}`。
- 唯一的“PARLAK SARI”/“阳光黄”注意力卡片，用于锚定活动带。预留 — 通常每页最多一个。

**`vehicle-card`** — 车辆列表卡片
- 背景 `{colors.canvas}`，顶部为全屏产品摄影，下方为文字，`rounded: {rounded.none}`，无外边框。
- 包含车辆名称（`{typography.heading-md}`），变体副标题（`{typography.body-sm}`），以及一个尾部箭头图标。

**`hero-banner`** — 全屏主视觉
- 背景 `{colors.surface-dark}`，包含全屏图片或氛围渐变，内容左对齐堆叠，标题使用 `{typography.display-xl}` 字体。
- 首页的“SCENIC E-TECH ELEKTRİKLİ”主视觉。

### 输入与表单

**`text-input`** — 默认输入框
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，类型 `{typography.body-md}`，1px 底部边框 `{colors.hairline-strong}`，`rounded: {rounded.none}`，内边距 `{spacing.sm} {spacing.md}`，高度 48px。
- 输入框刻意保持极简 — 顶部和侧面无边框，底部仅有一条细线 — 保持目录感。

### 配置器

**`configurator-row`** — 选项列表行
- 背景 `{colors.canvas}`，行间分隔线为 `{colors.hairline}`，上下内边距 `{spacing.xl}`，字体 `{typography.body-md}`。
- 配置器中的右侧滚动列表：“kasa tipi”，“motor seçimi”，“versiyon seçimi”，“renk seçenekleri” 等。

**`configurator-swatch`** — 圆形颜色选择器
- 背景 `{colors.surface-soft}`（或实际车辆颜色），`rounded: {rounded.full}`，56×56px。
- 用于油漆颜色选择。激活状态添加一个 1px 的实心 `{colors.hairline-strong}` 圆环。

### 导航

**`nav-bar`** — 顶部导航（桌面端）
- 背景 `{colors.canvas}`，字体 `{typography.button-md}`，高度 60px，底部为 `{colors.hairline}` 的细线边框。
- 左侧：菱形Logo。中央：一级导航（“Modeller”，“Hizmetler”，“Renault Yaşamı”，“MyRenault”）。右侧：语言切换器 + 登录图标。

**`nav-bar`**（移动端）
- 高度相同 60px，中心导航折叠为汉堡图标。Logo 保持在左侧，登录按钮保持在右侧。

**`sub-nav-pill`** — 胶囊式子导航
- 胶囊芯片水平排列在首屏主视觉与正文内容之间（例如：“Servis & randevu”，“Sahiplik dönemi geçişi”，“Kampanyalar”），采用 `{component.button-pill}` 样式。

### 标志性组件

**`badge-new`** — “yeni” 标签
- 背景 `{colors.primary}`，标签内容 `{colors.on-primary}`，字体 `{typography.button-md}`，`rounded: {rounded.full}`，内边距 `6px 14px`。
- 固定在新车卡片左下角。

**`footer`** — 全局页脚
- 背景 `{colors.surface-dark}`，文字 `{colors.on-dark}`，字体 `{typography.body-sm}`，内边距 `64px 24px`。
- 三列法律/快捷链接/语言区域，上方以 `{colors.divider-dark}` 分隔，下方为单行版权行。

## 设计建议与禁忌

> **中文导读**　应用到汽车选购时，保持“黑白亮黄汽车图录”的视觉层次。用于低刺激阅读前，先复核信息密度与主操作的可见性。

### 做
- 保留 `{colors.primary}` 专用于主操作按钮、"yeni"/"NEW" 标签，以及每个区块最多一个强调促销卡片 — `{component.promo-tile-yellow}` 故意罕见。
- 仅将 `{colors.primary}` 与 `{colors.on-primary}` 文字搭配使用。黄色加白色组合被禁止。
- 所有内容使用 **NouvelR** 字体 — 不使用次级衬线体，不使用手写体，不使用装饰性斜体。
- 大标题保持 `{typography.display-xl}` 字重 700，字距 `lineHeight: 0.95`，以确保多行换行时紧密堆叠。
- 所有标准按钮使用 `{rounded.xs}`（2px） — 近乎扁平的圆角是品牌特征的一部分。
- 在 `{colors.canvas}` 与 `{colors.surface-dark}` 之间切换完整区块，以形成叙事节奏。避免使用中灰作为板块背景。
- 车辆摄影以全屏形式展示于 `{component.vehicle-card}` 内，文字内容堆叠在下方，绝不叠加。
- 仅将 `{component.sub-nav-pill}`（`{rounded.pill}`）用于次级导航和小型筛选行 — 绝不允许用于主操作按钮。

### 不做
- 不引入次级强调色。黄色是唯一品牌强调色；语义色（`{colors.error}`，`{colors.success}`，`{colors.warning}`）仅具功能性，不具装饰性。
- 不对车辆卡片或促销卡片做圆角处理。方形边角是品牌表达的核心。
- 不将正文字重软化至 500 或 600 — 系统依赖于 400 / 700 的对比度。
- 不将 `{colors.primary}` 应用于正文文本或超出单个强调卡片的大型表面。
- 不在除专用 R5 / E-TECH 首屏场景外添加氛围渐变效果。
- 不将浅灰色文本置于白色背景上。正文文本逐步过渡于 `{colors.body}`、`{colors.charcoal}`、`{colors.mute}` — `{colors.ash}` 和 `{colors.stone}` 仅用于占位符及禁用状态。
- 不为车辆卡片或促销卡片添加阴影 — 系统在目录层级上无阴影。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 桌面 XL | ≥ 1440px | 全宽容器，3–4 列车辆网格，2 及以上促销卡片网格。 |
| 桌面 | 1280–1439px | 相同布局，容器缩小至视口，左右各保留 `{spacing.xl}` 侧边间距。 |
| 大平板 | 1024–1279px | 车辆网格降至 3 列以上，配置器左右面板调整为 55/45。 |
| 平板 | 768–1023px | 促销卡片网格收缩至 2 列以上，子导航胶囊变为水平滚动。 |
| 大手机 | 426–767px | 车辆网格降至 2 列以上，配置器切换为堆叠面板（可视化在上，选项在下），导航折叠为汉堡菜单。 |
| 移动端 | ≤ 425px | 所有网格 1 列及以上，首屏主视觉 `{typography.display-xl}` 被限制至 ~40px，节区内边距 `{spacing.section}` 缩小至 `{spacing.xxxl}`。|

### 触摸目标
- 所有按钮在移动端的最小尺寸为 44×44px；默认尺寸 `{component.button-primary}` 为 48px 高，舒适地满足 WCAG AAA 标准。
- `{component.sub-nav-pill}` (36px) 在移动端通过增加垂直内边距被提升至 40px 高。
- `{component.button-icon-square}` (40px) 保持在 WCAG AA 最低标准且仍可点击，但当作为主要导航控件使用时应扩展至 44px。

### 压缩策略
- 一级导航在小于 1024px 时折叠为汉堡菜单；logo 和登录图标保持固定位置。
- 促销网格在小于 768px 时从 2 列缩减为 1 列；卡片内边距从 `{spacing.xxl}` 缩减至 `{spacing.lg}`。
- 配置器在 < 1024px 时从并排切换为堆叠布局，视觉化内容在滚动时始终固定在视口顶部。
- 标题显示截断：`{typography.display-xl}` 56px → 40px → 32px 在断点层级中依次变化。
- 二级导航胶囊按钮在 < 768px 时从包裹行转换为水平滚动轨道。

### 图片行为
- 车辆摄影以 1.5× 和 2× 的 DPR 加载；在 768px 以下，系统切换为竖向构图，由艺术指导决定。
- 首屏氛围渐变（R5，E-TECH）在主内容加载后延迟加载；不会造成阻塞。
- 生活方式/商业摄影在 `{component.promo-tile-dark}` 中保持各断点下的相同 16:9 构图，向内裁剪而非加黑边。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。大多数组件共享 `{rounded.xs}`、`{colors.canvas}` / `{colors.surface-dark}`，以及 NouvelR —— 只有角色特定的令牌（`{colors.primary}`、`{component.promo-tile-yellow}`）在变体之间发生变化。
2. 直接引用组件名称和令牌 (`{colors.primary}`, `{component.button-primary-pressed}`, `{rounded.pill}`) — 不得改写。
3. 编辑后运行`npx @google/design.md lint DESIGN.md`；孤儿令牌警告将在内容发布前捕获未使用的条目。
4. 新增变体作为独立条目 (`-pressed`, `-disabled`, `-outline`) — 不要埋藏在正文之中。
5. 默认正文类型为 `{typography.body-md}`；仅在首屏副标题和首段段落中使用 `{typography.subtitle}`。
6. 保持 `{colors.primary}` 的稀有性 — 如果每个视口出现超过一个黄色元素，需确认是否其中一个应降级为 `{colors.surface-dark}` 或 `{colors.canvas}`。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- 活跃/按下状态在静态界面中无法一致观察到；`button-primary-pressed` 记录了提取出的深黄色值，但其他组件未将按下变体提升至 YAML。
- 投影值存在于提取的令牌中，但很少在视觉上呈现；仅配置器的固定摘要栏在捕获页面中使用它们。
- MyRenault 应用程序的登录产品界面（已登录状态）不包含在本次提取范围内——仅对公开营销视图进行记录。
- 表单字段聚焦样式未被提取；系统可能依赖于底部更粗的边框在 `{colors.ink}`，但该视觉效果在捕获页面中未得到确认。

## 设计词元原值

```yaml
---
version: alpha
name: Renault-design-analysis
description: |
  Renault's web presence pairs the freshly-modernised Renault diamond
  (the 2021 flat-line rhombus mark) with a stark black-and-white canvas, a
  signature Sunlight Yellow accent, and the proprietary NouvelR display
  typeface. The system reads as confident, photography-first automotive — large
  hero cars on neutral or atmospheric backdrops, square-edged or barely-rounded
  containers, and a small disciplined palette where every coloured element is
  intentional. Tile grids, full-bleed banners, and a recurring "configurator"
  surface (white card, yellow accent dots, neutral product chrome) carry the
  mass-market dealership tone without crossing into luxury.

colors:
  primary: "#ffed00"
  primary-deep: "#e6d200"
  on-primary: "#000000"
  ink: "#000000"
  body: "#222222"
  charcoal: "#333333"
  mute: "#666666"
  ash: "#8a8a8a"
  stone: "#c4c4c4"
  on-dark: "#ffffff"
  on-dark-mute: "rgba(255,255,255,0.72)"
  canvas: "#ffffff"
  surface-soft: "#f7f7f7"
  surface-card: "#ffffff"
  surface-dark: "#000000"
  surface-deep: "#111111"
  hairline: "#f2f2f2"
  hairline-strong: "#000000"
  divider-dark: "rgba(255,255,255,0.16)"
  badge-new: "#ffed00"
  link: "#0000ee"
  error: "#be6464"
  warning: "#f0ad4e"
  success: "#8dc572"
  info: "#337ab7"

typography:
  display-xl:
    fontFamily: NouvelR
    fontSize: 56px
    fontWeight: 700
    lineHeight: 0.95
    letterSpacing: 0
  display-lg:
    fontFamily: NouvelR
    fontSize: 40px
    fontWeight: 700
    lineHeight: 0.95
    letterSpacing: 0
  display-md:
    fontFamily: NouvelR
    fontSize: 32px
    fontWeight: 700
    lineHeight: 0.95
    letterSpacing: 0
  heading-lg:
    fontFamily: NouvelR
    fontSize: 24px
    fontWeight: 700
    lineHeight: 0.95
    letterSpacing: 0
  heading-md:
    fontFamily: NouvelR
    fontSize: 20px
    fontWeight: 700
    lineHeight: 0.95
    letterSpacing: 0
  heading-sm:
    fontFamily: NouvelR
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: 0
  subtitle:
    fontFamily: NouvelR
    fontSize: 19.2px
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: 0
  body-lg:
    fontFamily: NouvelR
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-md:
    fontFamily: NouvelR
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  body-sm:
    fontFamily: NouvelR
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.57
    letterSpacing: 0
  button-lg:
    fontFamily: NouvelR
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: 0
  button-md:
    fontFamily: NouvelR
    fontSize: 14.4px
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: 0.144px
  button-sm:
    fontFamily: NouvelR
    fontSize: 13px
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: 0.13px
  caption:
    fontFamily: NouvelR
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  overline:
    fontFamily: NouvelR
    fontSize: 10px
    fontWeight: 700
    lineHeight: 1.45
    letterSpacing: 0

rounded:
  none: 0px
  xs: 2px
  sm: 3px
  md: 4px
  pill: 46px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 20px
  xl: 24px
  xxl: 32px
  xxxl: 40px
  section: 80px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.xs}"
    padding: 14px 24px
    height: 48px
  button-primary-pressed:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.xs}"
  button-secondary-dark:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-md}"
    rounded: "{rounded.xs}"
    padding: 14px 24px
  button-outline-dark:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.xs}"
    padding: 13px 23px
  button-outline-light:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-md}"
    rounded: "{rounded.xs}"
    padding: 13px 23px
  button-pill:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-sm}"
    rounded: "{rounded.pill}"
    padding: 8px 16px
    height: 36px
  button-icon-square:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xs}"
    size: 40px
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"
    padding: 12px 16px
    height: 48px
  hero-banner:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.none}"
    padding: 0
  promo-tile-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.heading-lg}"
    rounded: "{rounded.none}"
    padding: 32px
  promo-tile-dark:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.heading-lg}"
    rounded: "{rounded.none}"
    padding: 32px
  promo-tile-yellow:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.heading-lg}"
    rounded: "{rounded.none}"
    padding: 32px
  vehicle-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: 0
  configurator-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"
    padding: 24px 0
  configurator-swatch:
    backgroundColor: "{colors.surface-soft}"
    rounded: "{rounded.full}"
    size: 56px
  badge-new:
    backgroundColor: "{colors.badge-new}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 6px 14px
  nav-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.none}"
    height: 60px
  sub-nav-pill:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-sm}"
    rounded: "{rounded.pill}"
    padding: 8px 16px
  footer:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"
    padding: 64px 24px
---
```
