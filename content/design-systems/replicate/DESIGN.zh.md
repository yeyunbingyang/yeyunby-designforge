# Replicate · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　暖白底给模型输出预留空间，橙色标明运行状态。输入与结果使用可比的尺寸标签。

Replicate 是一个开发者工具平台，其灵魂源自艺术杂志。
公共营销界面置于暖奶油底色（`{colors.canvas}` —
`#f9f7f3`）之上，而非典型AI基础设施页面默认的白色或近黑色背景，这一单一决策影响了整体设计：
摄影呈现为编辑风格，代码区块呈现为印刷式引文，且
摄影呈现为专题风格，代码文本呈现为印刷式引文，且
品牌橙色（`{colors.primary}` — `#ea2804`）更像一个印章而非通知。
比一条通知更甚。

字体是承载视觉重点的装饰。**rb-freigeist-neue** — 一种
粗体，略微紧凑的 grotesque — 在首屏主视觉中字号不超过 128px 时使用
条带状，具有紧密的 `lineHeight: 1.0` 和负字距，使
多行标题整合为几何块。配套字体族，
**basier-square**，负责正文、按钮标签及元数据在的
14–18px 范围。**JetBrains Mono** 清晰承载每一行代码、每一条命令，
示例。三个家庭，三份工作，无重叠。

页面节奏在默认奶油底色、醒目全屏橙色
首屏主视觉带，以及一个 `{colors.surface-dark}` (`#202020`) 区域，用于承载
code stories — “如何运作”的流程演示。曲线是刻意设计的且
软：每一个交互表面（按钮、输入框、标签、头像）使用
`{rounded.full}`，而内容卡片和代码区域提升至 `{rounded.md}`
或 `{rounded.lg}`。Replicate 上没有尖角；系统呈现出友好而精准的质感。
如友好的精准度。

**关键特性：**
- 一个温暖的米色底板（`{colors.canvas}` — `#f9f7f3`）取代了常见的白色背景，搭配 `{colors.surface-bone}` 用于内嵌卡片。
- 热橙色（`{colors.primary}` — `#ea2804`）专用于主操作按钮、首屏主视觉区域以及内联链接颜色。绝不能用于装饰。
- 展示标题字号很大，首屏横幅为 `{typography.display-xxl}` 搭配 128px，分区开头为 `{typography.display-xl}` 搭配 72px，并采用紧凑的 `lineHeight: 1.0` 和负字距。
- 三字体层级系统：`rb-freigeist-neue` 用于展示，`basier-square` 用于界面/正文，`jetbrains-mono` 用于代码。
- 每个交互元素均采用完整圆角（`{rounded.full}` 9999px）——按钮、输入框、徽章、头像等；而内容卡片则采用 `{rounded.md}` 10px 的圆角。
- 深色代码区域（`{colors.surface-dark}` 背景）嵌入奶油色背景中，作为全屏阅读区域，模拟印刷品的引语效果。
- 段落节奏：米白 → 橙色首屏主视觉 → 米白 → 深色代码故事带 → 米白 → 黑色页脚。

## 配色

> **中文导读**　先看主色 `#ea2804`，再对照以下色值在背景、文字和操作中的分工。`primary`（#ea2804）、`primary-deep`（#c01f00）、`on-primary`（#ffffff）、`ink`（#202020）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#ea2804` | `主要操作` |
| `primary-deep` | `#c01f00` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `ink` | `#202020` | `文字与图形` |
| `body` | `#3a3a3a` | `正文` |
| `charcoal` | `#575757` | `专用色，参照下文` |
| `mute` | `#646464` | `专用色，参照下文` |
| `ash` | `#8d8d8d` | `专用色，参照下文` |
| `stone` | `#bbbbbb` | `专用色，参照下文` |
| `on-dark` | `#fcfcfc` | `对应背景上的前景色` |
| `on-dark-mute` | `rgba(252,252,252,0.72)` | `对应背景上的前景色` |
| `canvas` | `#f9f7f3` | `画布` |
| `surface-bone` | `#f3f0e8` | `界面表面` |
| `surface-card` | `#ffffff` | `界面表面` |
| `surface-dark` | `#202020` | `界面表面` |
| `surface-deep` | `#000000` | `界面表面` |
| `hairline` | `rgba(32,32,32,0.12)` | `细边线` |
| `hairline-strong` | `#202020` | `细边线` |
| `divider-dark` | `rgba(255,255,255,0.2)` | `专用色，参照下文` |
| `hero-warm` | `#ea2804` | `专用色，参照下文` |
| `hero-glow` | `#ff6a3d` | `专用色，参照下文` |
| `hero-pink` | `#f4a8a0` | `专用色，参照下文` |
| `badge-success` | `#2b9a66` | `专用色，参照下文` |
| `link` | `#ea2804` | `链接` |
| `ring-focus` | `rgba(59,130,246,0.5)` | `专用色，参照下文` |
| `github-dark` | `#24292e` | `专用色，参照下文` |

### 品牌与强调色
- **复制橙色** (`{colors.primary}` — `#ea2804`)：品牌强调色。专用于主操作按钮、首屏主视觉背景以及行内链接颜色。视为印章——每个视口最多一个橙色元素。
- **橙色按下态** (`{colors.primary-deep}` — `#c01f00`)：`{colors.primary}` 的激活/按下状态——用于 `{component.button-primary-pressed}`。
- **首屏发光** (`{colors.hero-glow}` — `#ff6a3d`)：出现在首屏文案后方径向大气网格中的更浅橙色。
- **首屏粉** (`{colors.hero-pink}` — `#f4a8a0`)：一种暖粉色调，用于软化首屏主视觉底部边缘，在过渡到米白之前。
- **在主色上** (`{colors.on-primary}` — `#ffffff`)：在 `{colors.primary}` 表面之上显示的标签颜色。

### 界面底色
- **画布** (`{colors.canvas}` — `#f9f7f3`)：默认页面背景。暖米白，永不为纯白色。
- **表面骨** (`{colors.surface-bone}` — `#f3f0e8`)：比米白深半步的暖米白，用于嵌套卡片组和功能带。
- **表面卡片** (`{colors.surface-card}` — `#ffffff`)：单个模型卡片、搜索输入框和定价层级使用纯白色——白色仅在此处出现。
- **表面深色** (`{colors.surface-dark}` — `#202020`)：用于代码区域、特色定价层级以及“如何使用”流程带。
- **深底色** (`{colors.surface-deep}` — `#000000`): 首页底部画布以及 `{component.code-block}` 内部的嵌入式代码标签条。
- **细线** (`{colors.hairline}` — `rgba(32,32,32,0.12)`): 在奶油底色上使用低对比度的 1px 分隔线。
- **强细线** (`{colors.hairline-strong}` — `#202020`): 按钮轮廓、聚焦输入框和结构分隔线。

### 文字
- **墨色** (`{colors.ink}` — `#202020`): 主要文本颜色。明显比 `#000000` 更暖，与奶油背景相匹配。
- **正文** (`{colors.body}` — `#3a3a3a`): 长段落正文内容，因为在 18px+ 行长度下墨色会显得过重。
- **炭色** (`{colors.charcoal}` — `#575757`): 标题、元数据、次要导航。
- **灰度** (`{colors.mute}` — `#646464`): 辅助文本和非激活标签。
- **灰白** (`{colors.ash}` — `#8d8d8d`): 三级文本、占位文本。
- **石色** (`{colors.stone}` — `#bbbbbb`): 禁用状态的前景色、中性图标轮廓。
- **深色背景上文字** (`{colors.on-dark}` — `#fcfcfc`): 在 `{colors.surface-dark}` 和 `{colors.surface-deep}` 上的主文本。
- **深色背景上灰度文字** (`{colors.on-dark-mute}` — `rgba(252,252,252,0.72)`): 深色区域中的次级文本；保持偏米白的视觉感受，避免纯白色突兀。

### 语义色
- **成功色** (`{colors.badge-success}` — `#2b9a66`): 内联成功徽章和模型卡片上的“运行中”状态胶囊。
- **链接色** (`{colors.link}` — `#ea2804`): 内联链接颜色 —— 与主橙色相同，有意将链接融入品牌强调色。
- **聚焦环** (`{colors.ring-focus}` — `rgba(59,130,246,0.5)`): 交互元素上的默认聚焦环。
- **GitHub 深色** (`{colors.github-dark}` — `#24292e`): GitHub 品牌按钮的界面底色（有意不使用品牌色以匹配 GitHub 自身的配色规范）。

## 字体排版

> **中文导读**　标题样张使用 `rb-freigeist-neue`，字号 `128px`，字重 `700`，行高 `1.0`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xxl` | `rb-freigeist-neue` | `128px` | `700` | `1.0` | `-3px` |
| `display-xl` | `rb-freigeist-neue` | `72px` | `700` | `1.0` | `-1.8px` |
| `display-lg` | `rb-freigeist-neue` | `48px` | `700` | `1.0` | `-1px` |
| `display-md` | `rb-freigeist-neue` | `30px` | `600` | `1.2` | `-0.5px` |
| `heading-lg` | `basier-square` | `38.4px` | `600` | `0.83` | `-0.5px` |
| `heading-md` | `basier-square` | `24px` | `600` | `1.33` | `-0.35px` |
| `heading-sm` | `basier-square` | `20px` | `600` | `1.4` | `-0.3px` |
| `subtitle` | `rb-freigeist-neue` | `18px` | `600` | `1.56` | `0` |
| `body-lg` | `basier-square` | `18px` | `400` | `1.56` | `0` |
| `body-md` | `basier-square` | `16px` | `400` | `1.5` | `0` |
| `body-sm` | `basier-square` | `14px` | `400` | `1.43` | `0` |
| `button-md` | `basier-square` | `16px` | `600` | `1.0` | `0` |
| `button-sm` | `basier-square` | `14px` | `600` | `1.0` | `0` |
| `caption` | `basier-square` | `12px` | `400` | `1.33` | `0` |
| `caption-tight` | `basier-square` | `14px` | `600` | `1.43` | `-0.35px` |
| `code-md` | `jetbrains-mono` | `14px` | `400` | `1.43` | `0` |
| `code-sm` | `jetbrains-mono` | `11px` | `400` | `1.5` | `0` |

### 字体族

Replicate 提供了一种刻意的三家族字体堆叠：

- **rb-freigeist-neue** — 专有重型哥特体，用于所有展示尺寸 (30px+)。在紧凑的 `lineHeight: 1.0` 和负字间距下保持杂志编辑风格。
- **basier-square** — 专有人文无衬线体，用于正文、按钮标签、副标题和元数据。
- **jetbrains-mono** — 开源等宽字体，用于所有代码区域和内联命令。

当无法获得专有字体族时，**Bricolage Grotesque** 或 **Migra** 可作为 rb-freigeist-neue 的可信替代，**Geist** 或 **Inter** 可替代 basier-square。JetBrains Mono 是开源字体，应始终直接使用。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xxl}` | 128px | 700 | 1.0 | -3px | 首屏主视觉“Run AI” / “想象你能构建什么”的标题。每页一个。 |
| `{typography.display-xl}` | 72px | 700 | 1.0 | -1.8px | 小节开头语（“如何工作”、“在 Replicate 上扩展”）。 |
| `{typography.display-lg}` | 48px | 700 | 1.0 | -1px | 子小节标题、定价层级名称。 |
| `{typography.display-md}` | 30px | 600 | 1.2 | -0.5px | 功能卡片标题。 |
| `{typography.heading-lg}` | 38.4px | 600 | 0.83 | -0.5px | 紧密堆叠的基底方形标题，用于定价页和企业首屏主视觉。|
| `{typography.heading-md}` | 24px | 600 | 1.33 | -0.35px | 卡片标题，型号详情栏标题。|
| `{typography.heading-sm}` | 20px | 600 | 1.4 | -0.3px | 列表区域标题。|
| `{typography.subtitle}` | 18px | 600 | 1.56 | 0 | 展示区域的引导段落。|
| `{typography.body-lg}` | 18px | 400 | 1.56 | 0 | 营销文案。|
| `{typography.body-md}` | 16px | 400 | 1.5 | 0 | 默认正文。|
| `{typography.body-sm}` | 14px | 400 | 1.43 | 0 | 图注、元数据。|
| `{typography.button-md}` | 16px | 600 | 1.0 | 0 | 默认按钮标签。|
| `{typography.button-sm}` | 14px | 600 | 1.0 | 0 | 紧凑按钮标签，次导航胶囊按钮。|
| `{typography.caption}` | 12px | 400 | 1.33 | 0 | 页脚披露信息，版权信息。|
| `{typography.caption-tight}` | 14px | 600 | 1.43 | -0.35px | 用于定价层级行中的强调小图注。|
| `{typography.code-md}` | 14px | 400 | 1.43 | 0 | 代码块和内联代码。|
| `{typography.code-sm}` | 11px | 400 | 1.5 | 0 | 代码标签和小型内联标记。|

### 排版原则
- 屏幕显示尺寸保持 `lineHeight: 1.0`（或 0.83 在 `{typography.heading-lg}` 上），使多行堆叠呈现为单一的排版单元。
- 负字距随尺寸变化而缩放——更大字号的字距更紧（-3px 在 128px 缩小至 -0.3px 在 20px）。正文字型保持 0。
- 正文字重在 `{typography.body-lg}` 和 `{typography.body-md}` 上保持 400 —— 从不提升至 500 以强调。强调来自字体族的变更（basier-square → rb-freigeist-neue），而非字重。
- 代码从不使用 basier-square，即使在小尺寸下 —— JetBrains Mono 包含每一个字面命令、每一个模型 slug、每一个 API 调用。

### 关于字体替代方案

当专有字体族不可用时，显式将显示 `lineHeight` 限制为 1.0，并在 display-xxl / display-xl 上应用 -3% 字距以匹配原始紧凑程度。默认情况下，替代字体通常会呈现更松散的字距。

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
| `band` | `160px` |

### 间距系统
- **基础单位**：4px，工作比例为 4 / 8 / 16 的倍数。
- **变量**：`{spacing.xxs}` 2px · `{spacing.xs}` 4px · `{spacing.sm}` 8px · `{spacing.md}` 12px · `{spacing.lg}` 16px · `{spacing.xl}` 24px · `{spacing.xxl}` 32px · `{spacing.xxxl}` 48px · `{spacing.section}` 96px · `{spacing.band}` 160px。
- 段落内边距：`{spacing.section}`（96px）在全宽区块之间垂直方向；`{spacing.band}`（160px）当区块需要额外的编辑空间时（如首屏、结尾“想象你能构建什么”的条带）。
- 卡片内部边距：`{spacing.lg}`（16px）在 `{component.model-card}` 上，`{spacing.xxl}`（32px）在 `{component.pricing-tier}` 上。

### 网格与容器
- **最大内容宽度** ≈ 1280px 在正文部分，1440px 在贯穿全屏的首屏区块中。
- **商品网格**在分类页：桌面端为 4 列，大平板端为 3 列，平板端为 2 列，移动端为 1 列。
- **定价**：3 级别网格以桌面视口为中心，低于 1024px 时垂直堆叠；中心层级切换为 `{component.pricing-tier-featured}`（深色反转）作为推荐选项。
- **代码故事部分**：2 比例分割——左侧为叙事文案，右侧为代码区域——在小于 1024px 时折叠为堆叠布局。

### 空白空间设计哲学
- 奶白色背景的留白充足且具有编辑性——各区块在 96px 处舒展，关键区域在 160px 处打开，使文字层级可扩展而不显拥挤。
- 卡片内部结构收紧至 16–32px，使模型缩略图、状态和元数据以紧凑的卡片列表节奏排列。
- 奶白色表面使用细线 `{colors.hairline}` 分隔条替代阴影；在深色表面则由 `{colors.divider-dark}` 承担同等作用。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 — 平面 | 无阴影，无边框 | 默认奶油色画布，全填充带状区域。 |
| 1 — 轮廓 | 1px 实线 `{colors.hairline}` 或 `{colors.hairline-strong}` | 模型卡片、价格层级、集合标签。 |
| 2 — 骨性内嵌 | 表面颜色在 `{colors.canvas}` 带内变为 `{colors.surface-bone}` | 特性组容器、“如何使用”引导流程。 |
| 3 — 深色反转 | 卡片切换为 `{colors.surface-dark}` 对比米色 | 代码区域、推荐定价层级、"在复制中扩展" 首屏主视觉卡片。|
| 4 — 轻柔下坠 | `0 8px 24px rgba(32,32,32,0.08)` | 悬停锚定的模型缩略图（仅视觉呈现 — 未记录交互状态）。|

提取的令牌中存在阴影效果，但使用受限——仅用于将摄影缩略图从奶油底色中略微抬升一步。主导的层级语言是色彩分块。

### 装饰性深度
- **首屏氛围网格**——首页首屏背景的橙到粉渐变采用分层径向网格：`{colors.primary}` 核心 → `{colors.hero-glow}` 中间过渡 → `{colors.hero-pink}` 外层晕染。仅用于首页首屏区域。
- **代码故事深色带**——“如何使用”部分采用 `{colors.surface-dark}` 全屏填充，以单条细线 `{colors.divider-dark}` 分隔叙事文案与代码区域。
- **贡献者拼图** — 首页展示一条横向滚动的圆形头像带（`{component.contributor-avatar}`），背景为纹理奶油色；这是头像在品牌层级唯一出现的位置。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（4px）、`sm`（6px）、`md`（10px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `4px` |
| `sm` | `6px` |
| `md` | `10px` |
| `lg` | `16px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 首屏带、全屏区域、页脚。|
| `{rounded.xs}` | 4px | 代码标签、代码区域内的内联标签。|
| `{rounded.sm}` | 6px | 中等圆角提示、小型内嵌标签。|
| `{rounded.md}` | 10px | 模型卡片、收藏卡片、代码区域。|
| `{rounded.lg}` | 16px | 价格层级、较大的功能卡片。|
| `{rounded.full}` | 9999px | 按钮、输入框、徽章、头像、胶囊形元素。|

### 摄影几何
- 模型缩略图：方形（1:1），`{rounded.md}` 角，图片完全填充卡片边缘。
- 首屏示例输出：4:3 或 16:9，`{rounded.md}` 角。
- 贡献者头像：圆形（`{rounded.full}`），首页为 40px，卡片元数据中为 32px。
- 首屏带使用一种风格化的黑色墨水插画（“工作台上的工匠”）作为摄影替代品——保留在橙色带内，而非叠加在奶油色背景上。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“比较图像处理倍率”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 12px 24px · 高度 44px` |
| `button-primary-pressed` | `背景色 {colors.primary-deep} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.full}` |
| `button-dark` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 12px 24px · 高度 44px` |
| `button-outline` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 11px 23px · 高度 44px` |
| `button-ghost` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 8px 16px · 高度 36px` |
| `button-icon` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 圆角 {rounded.full} · size 36px` |
| `text-input` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.full} · 内边距 12px 20px · 高度 44px` |
| `hero-band` | `背景色 {colors.hero-warm} · 文字色 {colors.on-dark} · 排版 {typography.display-xl} · 圆角 {rounded.none} · 内边距 96px 32px` |
| `model-card` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 16px` |
| `collection-tile` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.heading-md} · 圆角 {rounded.md} · 内边距 24px` |
| `pricing-tier` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `pricing-tier-featured` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `code-block` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.code-md} · 圆角 {rounded.md} · 内边距 24px` |
| `code-tab` | `背景色 {colors.surface-deep} · 文字色 {colors.on-dark-mute} · 排版 {typography.code-sm} · 圆角 {rounded.xs} · 内边距 6px 12px` |
| `badge-status` | `背景色 {colors.badge-success} · 文字色 {colors.on-dark} · 排版 {typography.caption} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `badge-tag` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.caption} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `nav-bar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-sm} · 圆角 {rounded.none} · 高度 60px` |
| `sub-nav-pill` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.button-sm} · 圆角 {rounded.full} · 内边距 6px 14px` |
| `contributor-avatar` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 圆角 {rounded.full} · size 40px` |
| `footer` | `背景色 {colors.surface-deep} · 文字色 {colors.on-dark} · 排版 {typography.body-sm} · 圆角 {rounded.none} · 内边距 64px 32px` |

### 按钮

**`button-primary`** — 橙色主操作按钮
- 背景 `{colors.primary}`，标签 `{colors.on-primary}`，类型 `{typography.button-md}`，内边距 `12px 24px`，`rounded: {rounded.full}`，高度 44px。
- 页面上最重要的单个操作（例如：“使用 GitHub 登录”、“试用模型”）。
- 按下状态存在于 `button-primary-pressed`（背景 `{colors.primary-deep}`）。

**`button-dark`** — 深色主操作按钮
- 背景 `{colors.surface-dark}`，标签 `{colors.on-dark}`，类型 `{typography.button-md}`，`rounded: {rounded.full}`。
- 等字重的次级操作按钮与 `{component.button-primary}` 配对，或在奶油色背景上使用主操作按钮，以免橙色过于刺眼

**`button-outline`** — 轮廓线按钮
- 背景 `{colors.surface-card}`，标签 `{colors.ink}`，1px 实心 `{colors.hairline-strong}`，字体 `{typography.button-md}`，`rounded: {rounded.full}`
- 次级操作按钮；与主操作按钮或深色按钮并列显示，用于“查看文档”、“阅读更多”

**`button-ghost`** — 内联按钮
- 背景 `{colors.canvas}`，标签 `{colors.ink}`，无边框，类型 `{typography.button-md}`，`rounded: {rounded.full}`，内边距 `8px 16px`。
- 卡片内的子操作与正文内容对齐。

**`button-icon`** — 图标按钮
- 背景 `{colors.surface-card}`，标签 `{colors.ink}`，1px 实线 `{colors.hairline}`，`rounded: {rounded.full}`，36×36px 圆形。
- 卡片箭头、复制到剪贴板、GitHub 链接图标。

### 卡片与容器

**`model-card`** — 模型列表卡片
- 背景 `{colors.surface-card}`，文字 `{colors.ink}`，类型 `{typography.body-md}`，`rounded: {rounded.md}`，内边距 `{spacing.lg}`（16px）。
- 顶部为方形缩略图，模型所有者 + 名称位于下方，文字颜色为 `{typography.body-sm}`，单行描述使用 `{colors.charcoal}`，状态胶囊在左下角 `{component.badge-status}`。

**`collection-tile`** — 模型集合板块
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，类型 `{typography.heading-md}`，`rounded: {rounded.md}`，内边距 `{spacing.xl}`（24px）。
- 一个 `{colors.surface-bone}` 带内嵌的奶油色板块，用于浏览模型分类。

**`pricing-tier`** — 价格层级卡片
- 背景 `{colors.surface-card}`，文字 `{colors.ink}`，类型 `{typography.body-md}`，`rounded: {rounded.lg}`，内边距 `{spacing.xxl}`（32px）。
- 3 级别网格；层级名称使用 `{typography.display-lg}`（"免费"、"专业"、"企业"），价格使用 `{typography.display-md}`。

**`pricing-tier-featured`** — 精选价格层级
- 背景 `{colors.surface-dark}`，文字 `{colors.on-dark}`，类型 `{typography.body-md}`，`rounded: {rounded.lg}`，内边距 `{spacing.xxl}`。
- 中间层级翻转为深色反色以标记“推荐”。

**`code-block`** — 代码良好
- 背景 `{colors.surface-dark}`，文字 `{colors.on-dark}`，类型 `{typography.code-md}`，`rounded: {rounded.md}`，内边距 `{spacing.xl}`（24px）。
- 顶部使用 `{component.code-tab}` 实现语言切换（Python、Node.js、cURL、HTTP）。

**`code-tab`** — 代码标签芯片
- 背景 `{colors.surface-deep}`，文字 `{colors.on-dark-mute}`，类型 `{typography.code-sm}`，`rounded: {rounded.xs}`，内边距 `6px 12px`。
- 激活标签切换文字颜色为 `{colors.on-dark}`，并添加 2px 底部下划线，颜色为 `{colors.primary}`。

**`hero-band`** — 全屏主视觉
- 背景 `{colors.hero-warm}`，包含 Elevation 中描述的氛围网格，文字 `{colors.on-dark}`，标题使用类型 `{typography.display-xxl}`。
- 仅用于首页；次页以奶油色 + `{typography.display-xl}` 为背景。

### 输入与表单

**`text-input`** — 默认输入框
- 背景 `{colors.surface-card}`，文字 `{colors.ink}`，类型 `{typography.body-md}`，1px 实心 `{colors.hairline}`，`rounded: {rounded.full}`，内边距 `12px 20px`，高度 44px。
- 胶囊形搜索和邮箱输入框。聚焦状态添加 `{colors.ring-focus}` 3px 环。

### 导航

**`nav-bar`** — 顶部导航（桌面端）
- 背景 `{colors.canvas}`，类型 `{typography.button-sm}`，高度 60px，单条细线 `{colors.hairline}` 底部边框。
- 左侧：单词标志 Logo。中间：一级导航（“探索”、“定价”、“文档”、“博客”）。右侧：GitHub 图标 + “登录”链接 + `{component.button-primary}`。

**`nav-bar`**（移动端）
- 高度相同 60px，中间导航折叠为汉堡图标。Logo 保持在左侧，登录 CTA 保持在右侧。

**`sub-nav-pill`** — 二级导航标签
- 水平排列于内容上方的胶囊标签组（例如：“全部”、“精选”、“图像生成”、“音频”），采用 `{component.sub-nav-pill}` 风格。

### 标志性组件

**`badge-status`** — 模型状态徽章
- 背景 `{colors.badge-success}`，标签 `{colors.on-dark}`，类型 `{typography.caption}`，`rounded: {rounded.full}`，内边距 `4px 10px`。
- 固定在模型卡片左下角，表示“运行中”或“已部署”。

**`badge-tag`** — 中性标签
- 背景 `{colors.canvas}`，标签 `{colors.ink}`，1px 实线 `{colors.hairline}`，类型 `{typography.caption}`，`rounded: {rounded.full}`，内边距 `4px 10px`。
- 模型卡片上的能力标签（“文本到图像”、“视频”、“音频”）。

**`contributor-avatar`** — 社区贡献者
- 背景 `{colors.surface-card}` 占位符位于 1:1 摄影，`rounded: {rounded.full}`，40×40px（在元数据场景中为 32px）。
- 用于首页贡献者拼图布局。

**`footer`** — 全局页脚
- 背景 `{colors.surface-deep}`，文字 `{colors.on-dark}`，类型 `{typography.body-sm}`，`rounded: {rounded.none}`，内边距 `64px 32px`。
- 多列快捷链接网格位于版权行上方，列间间距为 `{colors.divider-dark}`。

## 设计建议与禁忌

> **中文导读**　应用到模型试用时，保持“暖白橙标模型目录”的视觉层次。用于奢华展厅前，先复核信息密度与主操作的可见性。

### 做
- 使用 `{colors.canvas}`（米色）作为默认页面背景色。白色（`{colors.surface-card}`）仅出现在单个卡片、输入框及首屏插图背景上。
- 仅保留 `{colors.primary}` 用于主操作按钮、首页首屏带、内联链接 —— 仅此三项用途，无其他。
- 所有交互元素统一使用 `{rounded.full}` —— 按钮、输入框、徽章、头像、胶囊标签。
- 首屏主视觉卡片向上提升至 `{rounded.md}` (10px) 或 `{rounded.lg}` (16px) — 从未使用尖角。
- 开放首屏主视觉带，使用 `{typography.display-xxl}` (128px) 和 `{typography.display-xl}` (72px) 在 `lineHeight: 1.0` 处，采用负字距。
- 所有展示文本使用 `rb-freigeist-neue`，UI/正文使用 `basier-square`，代码使用 `jetbrains-mono`。保持各通道严格。
- 代码使用 `{component.code-block}` 字体，搭配 `{colors.surface-dark}` 背景 — 代码是印刷体，而非内联灰框。
- 将摄影与 `{rounded.md}` 圆角结合，卡片内实现全 bleed 剪裁。

### 不做
- 不在页面层级将米色替换为纯白色。品牌温度源自 `{colors.canvas}`。
- 不引入次级品牌色。橙色是唯一强调色；语义绿色和聚焦蓝色为功能色，非装饰色。
- 不将展示字体 `lineHeight` 放松至 1.0 以上。紧凑堆叠具有结构性。
- 不将正文字重提升至 500 以强调 — 应更换字体族（`basier-square` → `rb-freigeist-neue`）。
- 不将 `{rounded.full}` 应用于内容卡片。胶囊形卡片破坏节奏。
- 不将代码置于浅灰色框中。代码区域始终为 `{colors.surface-dark}` 或 `{colors.surface-deep}`。
- 不在正文或大面积区域使用橙色 — 会立即丧失其质感。
- 不在米色背景上添加阴影。层级通过色彩遮挡实现；阴影仅用于浮动缩略图。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 桌面 XL | ≥ 1440px | 全宽 1280 正文，首屏主视觉满屏展示，4 列模型网格。|
| 桌面 | 1280–1439px | 容器缩小；左右两侧内边距 `{spacing.xl}` (24px)。|
| 平板大屏 | 1024–1279px | 模型网格 3 列，代码故事分栏仍保持 2 列。|
| 平板 | 768–1023px | 模型网格 2 列，代码故事堆叠（叙事在上，代码在下），价格信息垂直堆叠。|
| 大手机 | 426–767px | 模型网格 1 列（480px 及以上），导航折叠为汉堡菜单，首屏 `{typography.display-xxl}` 固定至 64px。|
| 手机 | ≤ 425px | 所有网格 1 列，首屏固定至 48px，节区内边距 `{spacing.section}` 折叠至 64px。|

### 触摸目标
- 所有按钮在移动端默认至少 44px 高；默认 `{component.button-primary}` 为 44px 高 —— 舒适满足 WCAG AAA 标准
- `{component.button-icon}` (36px) 在移动端通过增加内边距被提升至 44px。
- `{component.sub-nav-pill}` 在桌面端保持在 36px，在移动端通过垂直内边距调整增长至 40px。

### 压缩策略
- 一级导航在小于 1024px 时折叠为汉堡菜单；品牌标识和 `{component.button-primary}` 保持固定位置。
- 首屏主视觉 `{typography.display-xxl}` 限制：128px → 96px → 64px → 48px 在断点阶梯中依次变化。
- 价格 3-up 网格在小于 1024px 时垂直堆叠，主打层级保持居中堆叠。
- 代码故事切换从并列变为堆叠在 < 1024px>，代码区域始终位于第二位。
- 二级导航胶囊按钮在 < 768px 时从包裹行转换为水平滚动轨道。

### 图片行为
- 模型缩略图在 1.5× 和 2× 的 DPR 下显示；当小于 768px 时，系统会切换为 600×600 导出，而非 1200×1200。
- 首屏大气网格以 CSS 渐变渲染 —— 无资产成本，无断点变化。
- 代码块内容在 < 1024px 时柔和换行（无水平滚动）；长行以延续标记断开。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。大多数交互元素共享 `{rounded.full}` 和 `{colors.canvas}` / `{colors.surface-card}` 这对值 —— 仅角色特定的令牌（`{colors.primary}`, `{component.code-block}`）在变体间变化。
2. 直接引用组件名称和令牌（`{colors.primary}`, `{component.button-primary-pressed}`, `{rounded.lg}`）—— 不进行同义替换。
3. 编辑后运行 `npx @google/design.md lint DESIGN.md`；孤立令牌警告将捕获未使用的条目。
4. 新增变体作为独立条目添加（`-pressed`, `-disabled`, `-featured`）—— 不要将其埋入正文。
5. 默认正文类型为 `{typography.body-md}`；仅在首屏副标题处使用 `{typography.subtitle}`。
6. 保持 `{colors.primary}` 稀有 —— 若每个视口出现超过一个橙色元素，需确认是否应改为 `{colors.surface-dark}`。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- 仅对 `button-primary-pressed` 记录激活/按下视觉状态；其他组件依赖聚焦环（`{colors.ring-focus}`）提供交互反馈，该反馈不作为独立组件变体提取。
- 模型游乐场 / 尝试该模型的交互界面（需登录功能）超出范围；仅对公开营销画布进行文档记录。
- 仪表盘 / 账单 / API 密钥管理界面未被提取——这些功能位于身份验证之后。
- 首屏主视觉（“工作台上的 tinkering 人物”）被视为装饰性插画，而非系统组件；复现它需要定制插画，而非使用图标。

## 设计词元原值

```yaml
---
version: alpha
name: Replicate-design-analysis
description: |
  Replicate's marketing surfaces pair the warm-cream developer-tools aesthetic
  of an indie ML playground with a confident hot-orange brand accent and a
  signature display typeface (rb-freigeist-neue) sized aggressively large at
  72px+. The system reads as "AI lab notebook crossed with print magazine":
  cream and bone surfaces, dark ink type, monospace code wells, irregular
  hand-drawn-feeling diagrams, and a rich orange used scarcely on the most
  consequential CTA. Photography of contributors and example outputs is
  square-ish with mid-radius corners; everything else is borderless or hairline.

colors:
  primary: "#ea2804"
  primary-deep: "#c01f00"
  on-primary: "#ffffff"
  ink: "#202020"
  body: "#3a3a3a"
  charcoal: "#575757"
  mute: "#646464"
  ash: "#8d8d8d"
  stone: "#bbbbbb"
  on-dark: "#fcfcfc"
  on-dark-mute: "rgba(252,252,252,0.72)"
  canvas: "#f9f7f3"
  surface-bone: "#f3f0e8"
  surface-card: "#ffffff"
  surface-dark: "#202020"
  surface-deep: "#000000"
  hairline: "rgba(32,32,32,0.12)"
  hairline-strong: "#202020"
  divider-dark: "rgba(255,255,255,0.2)"
  hero-warm: "#ea2804"
  hero-glow: "#ff6a3d"
  hero-pink: "#f4a8a0"
  badge-success: "#2b9a66"
  link: "#ea2804"
  ring-focus: "rgba(59,130,246,0.5)"
  github-dark: "#24292e"

typography:
  display-xxl:
    fontFamily: rb-freigeist-neue
    fontSize: 128px
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: -3px
  display-xl:
    fontFamily: rb-freigeist-neue
    fontSize: 72px
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: -1.8px
  display-lg:
    fontFamily: rb-freigeist-neue
    fontSize: 48px
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: -1px
  display-md:
    fontFamily: rb-freigeist-neue
    fontSize: 30px
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: -0.5px
  heading-lg:
    fontFamily: basier-square
    fontSize: 38.4px
    fontWeight: 600
    lineHeight: 0.83
    letterSpacing: -0.5px
  heading-md:
    fontFamily: basier-square
    fontSize: 24px
    fontWeight: 600
    lineHeight: 1.33
    letterSpacing: -0.35px
  heading-sm:
    fontFamily: basier-square
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: -0.3px
  subtitle:
    fontFamily: rb-freigeist-neue
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.56
    letterSpacing: 0
  body-lg:
    fontFamily: basier-square
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.56
    letterSpacing: 0
  body-md:
    fontFamily: basier-square
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-sm:
    fontFamily: basier-square
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
    letterSpacing: 0
  button-md:
    fontFamily: basier-square
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.0
    letterSpacing: 0
  button-sm:
    fontFamily: basier-square
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.0
    letterSpacing: 0
  caption:
    fontFamily: basier-square
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.33
    letterSpacing: 0
  caption-tight:
    fontFamily: basier-square
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.43
    letterSpacing: -0.35px
  code-md:
    fontFamily: jetbrains-mono
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
    letterSpacing: 0
  code-sm:
    fontFamily: jetbrains-mono
    fontSize: 11px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0

rounded:
  none: 0px
  xs: 4px
  sm: 6px
  md: 10px
  lg: 16px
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
  band: 160px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 12px 24px
    height: 44px
  button-primary-pressed:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
  button-dark:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 12px 24px
    height: 44px
  button-outline:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 11px 23px
    height: 44px
  button-ghost:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 8px 16px
    height: 36px
  button-icon:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    size: 36px
  text-input:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.full}"
    padding: 12px 20px
    height: 44px
  hero-band:
    backgroundColor: "{colors.hero-warm}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-xl}"
    rounded: "{rounded.none}"
    padding: 96px 32px
  model-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 16px
  collection-tile:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.heading-md}"
    rounded: "{rounded.md}"
    padding: 24px
  pricing-tier:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  pricing-tier-featured:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  code-block:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.code-md}"
    rounded: "{rounded.md}"
    padding: 24px
  code-tab:
    backgroundColor: "{colors.surface-deep}"
    textColor: "{colors.on-dark-mute}"
    typography: "{typography.code-sm}"
    rounded: "{rounded.xs}"
    padding: 6px 12px
  badge-status:
    backgroundColor: "{colors.badge-success}"
    textColor: "{colors.on-dark}"
    typography: "{typography.caption}"
    rounded: "{rounded.full}"
    padding: 4px 10px
  badge-tag:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    rounded: "{rounded.full}"
    padding: 4px 10px
  nav-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-sm}"
    rounded: "{rounded.none}"
    height: 60px
  sub-nav-pill:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.button-sm}"
    rounded: "{rounded.full}"
    padding: 6px 14px
  contributor-avatar:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    size: 40px
  footer:
    backgroundColor: "{colors.surface-deep}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"
    padding: 64px 32px
---
```
