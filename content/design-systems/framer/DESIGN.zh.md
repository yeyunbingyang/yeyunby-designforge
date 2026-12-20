# Framer · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　深色舞台让蓝色高光集中在运动主体上。不同过渡共用同一基线，便于比较。

Framer 的营销画布是一个近乎纯黑的画板。主要背景色为 `{colors.canvas}`——几乎为纯黑，略带微暖——其上叠加了超大尺寸的白色展示文字，采用 **GT Walsheim Medium** 字体，字间距被拉至极端负值（-5.5px 在 110px 显示区，-4.25px 在 85px 首屏）。页面看起来像一张海报：每段文字仅表达一个明确主张，上下留有充足的留白空间。

单一强调色是 `{colors.accent-blue}` — 使用极少，主要用在超链接、选中高光以及聚焦输入框的微妙蓝色阴影环上。品牌铬色本身是单色的：白色胶囊按钮、炭黑色卡片、灰色次要文字。Framer 的独特之处在于节奏的打破 — 每隔几节，页面会插入一个 **鲜艳渐变氛围卡片**：洋紫罗兰色的聚光灯、日落橙色的渲染、珊瑚粉面板。这些不是节背景，而是以卡片网格排列的独立卡片，每一张都像一个小型动态海报，展示 Framer 能够创造的内容。

正文字体是 **Inter Variable**，Framer 大力采用 Inter 的字符变体（`cv01`、`cv05`、`cv09`、`cv11`、`ss03`、`ss07`、`dlig`）—— 最终形成一种量身定制的正文语感，具有单层“a”、直腿“l”以及表格数字。营销网站上没有浅色模式；品牌本身就是深色。

**关键特性：**
- 黑色画布营销系统：`{colors.canvas}` 是首屏、正文、定价、常见问题和页脚的底色 — 没有浅色过渡。
- 在展示尺寸上采用巨大的负字间距（-5.5px / -4.25px / -3.1px），形成海报级标题节奏。
- 白色胶囊形按钮（`{components.button-primary}`）是网站中唯一的主操作按钮形态；次要操作以灰黑色胶囊形按钮（`{components.button-secondary}`）或文本链接形式存在
- 大尺寸的**渐变光斑卡片**（紫色、洋红、橙色、珊瑚色）作为暗色网格内的展示模块；它们是独立的卡片，而非区域背景
- 使用定制的 OpenType 字形变体（`cv01/05/09/11`、`ss03/ss07`、`dlig`）于正文出现的每个位置——字体风格具有鲜明辨识度
- 边界圆角尺度从 4px 工具类芯片延伸至 100px 胶囊形按钮及完整圆形，其中 15 至 20px 为卡片的默认值，30px 用于氛围渐变卡片
- 一个单一的色相强调色 `{colors.accent-blue}`，专用于超链接、聚焦状态和选中状态——绝不会用于装饰。

## 配色

> **中文导读**　先看主色 `#ffffff`，再对照以下色值在背景、文字和操作中的分工。`primary`（#ffffff）、`on-primary`（#000000）、`accent-blue`（#0099ff）、`ink`（#ffffff）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#ffffff` | `主要操作` |
| `on-primary` | `#000000` | `对应背景上的前景色` |
| `accent-blue` | `#0099ff` | `强调` |
| `ink` | `#ffffff` | `文字与图形` |
| `ink-muted` | `#999999` | `文字与图形` |
| `canvas` | `#090909` | `画布` |
| `surface-1` | `#141414` | `界面表面` |
| `surface-2` | `#1c1c1c` | `界面表面` |
| `hairline` | `#262626` | `细边线` |
| `hairline-soft` | `#1a1a1a` | `细边线` |
| `inverse-canvas` | `#ffffff` | `反色` |
| `inverse-ink` | `#000000` | `反色` |
| `gradient-magenta` | `#d44df0` | `渐变` |
| `gradient-violet` | `#6a4cf5` | `渐变` |
| `gradient-orange` | `#ff7a3d` | `渐变` |
| `gradient-coral` | `#ff5577` | `渐变` |
| `semantic-success` | `#22c55e` | `语义状态` |

> 来源页面：framer.com（首页）、/ai/、/startups/、/marketplace/templates/nudge/、/gallery/a16z-speedrun-×-tonik、/pricing。

### 品牌与强调色
- **纯白** ({colors.primary})：品牌主界面底色。每一个主操作按钮胶囊形、每一个展示标题、每一个画布正文行。
- **天空蓝** ({colors.accent-blue})：唯一的色相强调色。用于超链接、聚焦输入框的环形边框以及少数选中状态。绝不用于背景或作为品牌填充色。

### 界面底色
- **画布** ({colors.canvas}): 默认页面背景 — 深黑色带微暖色调。页脚、定价信息、首屏主视觉和常见问题解答均置于其上。
- **表面 1** ({colors.surface-1}): 比画布高一级 — 定价卡片、次级按钮、样片方块。
- **表面 2** ({colors.surface-2}): 再高一级 — 精选定价卡片、首屏胶囊背景、已选定价标签。
- **极细线** ({colors.hairline})：1px 用于输入组的边框、对比表格的分隔线。
- **细线柔和** ({colors.hairline-soft}): 更细微的分隔线 — 位于常见问题解答行之间、页脚列规则之间。
- **反画布** ({colors.inverse-canvas}): 纯白色 — 用于“浅色背景在深色背景上”的胶囊式CTA表面，以及少量浅色模式模板缩略图嵌入展示网格中。

### 文字
- **墨色** ({colors.ink}): 所有标题及强调正文字体 — 纯白色。
- **墨色淡化** ({colors.ink-muted}): 次级字体 — 使用灰色 (#999999) 用于元信息、页脚列、对比行标签、未选中的定价标签。深色画布上的层级关系由墨色 → 墨色淡化对比构成，而非通过字重变化实现。

### 语义色
- **成功绿色** ({colors.semantic-success}): 定价对比表中的勾选标记。使用图形填充，而非表面填充。

### 品牌渐变（标志性设计）
- **渐变洋红** ({colors.gradient-magenta}): 焦点卡片变体。
- **渐变紫** ({colors.gradient-violet}): 聚焦卡片变体——最常见。
- **渐变橙** ({colors.gradient-orange}): 聚焦卡片变体——日落色调。
- **渐变珊瑚** ({colors.gradient-coral}): 聚焦卡片变体——珊瑚/粉红。

这四个作为超大尺寸的氛围卡片，嵌入其他单色卡片网格中——一个深色画布上包含一个或两个发光的聚焦卡片，是页面的常见设计特征。

## 字体排版

> **中文导读**　标题样张使用 `GT Walsheim Framer Medium`，字号 `110px`，字重 `500`，行高 `0.85`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xxl` | `GT Walsheim Framer Medium` | `110px` | `500` | `0.85` | `-5.5px` |
| `display-xl` | `GT Walsheim Medium` | `85px` | `500` | `0.95` | `-4.25px` |
| `display-lg` | `GT Walsheim Medium` | `62px` | `500` | `1.0` | `-3.1px` |
| `display-md` | `GT Walsheim Medium` | `32px` | `500` | `1.13` | `-1.0px` |
| `headline` | `Inter` | `22px` | `700` | `1.2` | `-0.8px` |
| `subhead` | `Inter Variable` | `24px` | `400` | `1.3` | `-0.01px` |
| `body-lg` | `Inter Variable` | `18px` | `400` | `1.3` | `-0.18px` |
| `body` | `Inter Variable` | `15px` | `400` | `1.3` | `-0.15px` |
| `body-sm` | `Inter Variable` | `14px` | `500` | `1.4` | `-0.14px` |
| `caption` | `Inter Variable` | `13px` | `500` | `1.2` | `-0.13px` |
| `micro` | `Inter Variable` | `12px` | `400` | `1.2` | `-0.12px` |
| `button` | `Inter Variable` | `14px` | `500` | `1.0` | `-0.14px` |

### 字体族

- **GT Walsheim Framer Medium** / **GT Walsheim Medium** — Framer 的显示字体。几何风格，略带人文主义，大尺寸下自信十足，负字距极强。备用字体：`GT Walsheim Medium Placeholder` 系统字体。
- **Inter Variable** — 系统正文字体。配合广泛使用 OpenType 字符变体：`cv01`（替代 "1"），`cv05`（替代 "g"），`cv09`（替代 "i" / "l"），`cv11`（替代 "0"），`ss03` / `ss07` 风格集，`dlig` 可选连字，以及 `tnum` 用于表格场景中的数字。最终形成一种独特而专属的正文语感，无需定制专属字体。
- **Inter** — 选择性用于 `{typography.headline}`（22px / 20px 级别）。非可变版本能捕捉可变文件无法精确匹配的小字距目标。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xxl}` | 110px | 500 | 0.85 | -5.5px | 最大首屏标题（首页、AI 页面） |
| `{typography.display-xl}` | 85px | 500 | 0.95 | -4.25px | 首屏主视觉标题 |
| `{typography.display-lg}` | 62px | 500 | 1.00 | -3.1px | 子章节开启标题 |
| `{typography.display-md}` | 32px | 500 | 1.13 | -1.0px | 卡片标题，较小显示 |
| `{typography.headline}` | 22px | 700 | 1.20 | -0.8px | 价格层级标题，常见问题分类标题 |
| `{typography.subhead}` | 24px | 400 | 1.30 | -0.01px | 主视觉标题旁的引导正文 |
| `{typography.body-lg}` | 18px | 400 | 1.30 | -0.18px | 首屏副标题，引导段落 |
| `{typography.body}` | 15px | 400 | 1.30 | -0.15px | 默认正文，卡片描述 |
| `{typography.body-sm}` | 14px | 500 | 1.40 | -0.14px | 价格对比行，密集数据 |
| `{typography.caption}` | 13px | 500 | 1.20 | -0.13px | 修饰标题，页脚列，元数据 |
| `{typography.micro}` | 12px | 400 | 1.20 | -0.12px | 免责声明，脚注 |
| `{typography.button}` | 14px | 500 | 1.0 | -0.14px | 胶囊按钮 |

### 排版原则

- **字距随尺寸变化，且为硬性规则。** 显示-xxl 采用 -5.5px (5% 的尺寸)；正文保持约 -1% (-0.15px 在 15px 上)。结果：顶部海报效果突出，正文阅读舒适。
- **OpenType 字符变体是品牌声音。** 关闭 `cv11`、`ss03` 等会明显改变正文语气——品牌依赖它们。
- **字重保持在狭窄范围内。** 显示文本为 500，正文为 400，正文小/标题为 500。层级由大小和字距决定，而非 700/900 的渐变。
- **字间距处处紧凑。** 即使正文也采用 1.30 — Framer 的编辑语气比典型的 SaaS 营销内容更为密集。

### 关于字体替代方案

若未使用 GT Walsheim Medium，合适的开源替代方案包括 **Mona Sans**、**Geist** 或 **Inter**，字重为 600–700，并需手动收紧字距。Mona Sans 的超细线字重 100–300 特别接近 Framer 更简洁的栏目开头。Inter Variable 是开源字体 — 保持原样，并保留文档中记录的 OpenType 变体。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `hair`（1px）、`xxs`（4px）、`xs`（8px）、`sm`（12px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `hair` | `1px` |
| `xxs` | `4px` |
| `xs` | `8px` |
| `sm` | `12px` |
| `md` | `15px` |
| `lg` | `20px` |
| `xl` | `30px` |
| `xxl` | `40px` |
| `section` | `96px` |

### 间距系统

- **基础单位**：5px（Framer 使用非标准的 5/10/15/20/30 进阶值，而非更常见的 4/8/16/24）
- **令牌（前端元数据）**: `{spacing.hair}` 1px · `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 15px · `{spacing.lg}` 20px · `{spacing.xl}` 30px · `{spacing.xxl}` 40px · `{spacing.section}` 96px.
- 卡片内部内边距：定价卡片为 `{spacing.lg}` 20px；渐变高亮卡片为 `{spacing.xl}` 30px。
- 胶囊按钮内边距：垂直方向 10px，水平方向 15px — `{components.button-primary}`。
- 段落垂直间距：首页约为 `{spacing.section}` 96px；定价对比页更紧凑（约 64px）。

### 网格与容器

- 最大内容宽度位于 1199px 断点附近，桌面端侧边栏间距向 `{spacing.xl}` 缩放。
- 首页画廊的卡片网格在桌面端使用 2 列及以上，低于 810px 时收缩为 1 列及以上。
- 价格层级网格在所有记录的断点上均使用 4 列及以上；其下方的对比表格采用固定宽度的左侧列，窄宽度下层级列水平滚动。

### 空白空间设计哲学

深色画布就是空白区域。相较于轻量化品牌依赖白色空间来分隔区块，Framer 依靠长段黑色区域，中间仅悬浮一个超大陈述性元素。区块通过模式切换分隔：一排炭灰色卡片，接着一排黑色区域配以渐变光束，再回到炭灰色——如同黑暗电影中的切片。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0（平实） | 无阴影，无边框 | 适用于画布展示类型、FAQ 行、页脚 |
| 1（炭灰） | `{colors.surface-1}` 抬升于画布 | 价格卡片、样片卡片、次级按钮 |
| 2（轻边） | `rgba(255,255,255,0.10)` 0.5px 上边缘 + `rgba(0,0,0,0.25)` 0px 10px 30px 下落 | 浮动产品卡片、弹窗卡片 |
| 3（选中） | `rgba(0,153,255,0.15)` 0px 0px 0px 1px 环形 | 聚焦输入框、选中选项 |

首屏出现四种阴影签名：一个 1px 轻微下坠，一个半透明蓝色环，一个接近黑色的厚实 2px 边框（用于子导航中的激活元素标记），以及用于浮动卡片的分层光边加阴影效果。

### 装饰性深度

- **渐变聚光卡片** 是主要的深度表现手段——在黑色背景上通过色彩饱和度替代阴影驱动的层级感。
- **分层产品示意图**（包含实时构建的 Framer 网站的浏览器框架）置于 `{colors.surface-1}` 卡片内，并采用层级 2 光边处理。
- **微妙的蓝色环（聚焦 / 选中）** 是唯一的色彩深度信号——用于标记输入组和价格层级切换的激活状态，而底层界面不变。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（4px）、`sm`（6px）、`md`（10px）、`lg`（15px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `4px` |
| `sm` | `6px` |
| `md` | `10px` |
| `lg` | `15px` |
| `xl` | `20px` |
| `xxl` | `30px` |
| `pill` | `100px` |
| `full` | `9999px` |

### 圆角尺寸层级

Framer 提取的圆角集合异常细致（1px、4px、5px、6px、8px、10px、12px、15px、20px、30px、40px、100px）。以下命名的尺度选取了营销界面实际使用的层级。

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 4px | 小型芯片 / 工具类圆角 |
| `{rounded.sm}` | 6px | 行内标签、徽章 |
| `{rounded.md}` | 10px | 表单输入框、列表项 |
| `{rounded.lg}` | 15px | 模板卡片缩略图 |
| `{rounded.xl}` | 20px | 价格卡片、示意图方块 |
| `{rounded.xxl}` | 30px | 渐变光斑卡片，大尺寸面板 |
| `{rounded.pill}` | 100px | 所有主文本CTA |
| `{rounded.full}` | 9999px | 圆形图标按钮，头像圆圈 |

### 摄影与插图的几何规则

- 嵌入式网站预览（Framer构建的网站在浏览器中带边框的预览）置于 `{rounded.xl}` 20px 卡片中，内部间距为 `{spacing.md}` 15px。
- 渐变光斑卡片采用 `{rounded.xxl}` 30px 圆角——相较于 20px 内容卡片更柔和，旨在使其看起来像氛围感面板而非紧凑的UI。
- 图标矢量和次导航图标以 `{rounded.full}` 圆圈呈现，尺寸为 32–40px。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“调试入场过渡”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 10px 15px` |
| `button-primary-pressed` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.pill}` |
| `button-secondary` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 10px 15px` |
| `button-translucent` | `背景色 {colors.surface-2} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.xxl} · 内边距 8px 14px` |
| `button-icon-circular` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.full} · size 40px` |
| `pricing-tab-default` | `背景色 {colors.canvas} · 文字色 {colors.ink-muted} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 8px 14px` |
| `pricing-tab-selected` | `背景色 {colors.surface-2} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 8px 14px` |
| `text-input` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.md} · 内边距 10px 14px` |
| `text-input-focused` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.md} · 内边距 10px 14px` |
| `pricing-card` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.xl} · 内边距 24px` |
| `pricing-card-featured` | `背景色 {colors.surface-2} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.xl} · 内边距 24px` |
| `template-card` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.lg} · 内边距 12px` |
| `gradient-spotlight-card` | `背景色 {colors.gradient-violet} · 文字色 {colors.ink} · 排版 {typography.subhead} · 圆角 {rounded.xl} · 内边距 32px` |
| `gradient-spotlight-card-magenta` | `背景色 {colors.gradient-magenta} · 文字色 {colors.ink} · 排版 {typography.subhead} · 圆角 {rounded.xl} · 内边距 32px` |
| `gradient-spotlight-card-orange` | `背景色 {colors.gradient-orange} · 文字色 {colors.ink} · 排版 {typography.subhead} · 圆角 {rounded.xl} · 内边距 32px` |
| `product-mockup-tile` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.xl} · 内边距 16px` |
| `feature-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.xs}` |
| `comparison-row` | `背景色 {colors.canvas} · 文字色 {colors.ink-muted} · 排版 {typography.body-sm} · 圆角 {rounded.xs}` |
| `top-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.xs} · 高度 56px` |
| `faq-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.md} · 内边距 24px` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.ink-muted} · 排版 {typography.caption} · 圆角 {rounded.xs} · 内边距 64px 32px` |

### 按钮

**`button-primary`** — 白色胶囊在深色画布上。在首页、定价页、AI页和画廊页中的主操作CTA。
- 背景 `{colors.primary}`，文字颜色 `{colors.on-primary}`，排版 `{typography.button}`，内边距 10px 15px，圆角 `{rounded.pill}`。
- 按下状态位于 `button-primary-pressed`（实际网站使用 transform-scale 缩小而非深色填充）。

**`button-secondary`** — 深灰胶囊。用于次要导航操作（“登录”、“联系销售”），作为主胶囊的视觉对应。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.button}`，内边距 10px 15px，圆角 `{rounded.pill}`。

**`button-translucent`** — 透明/抬升的次要元素，用于在背景繁忙的区域（画廊首屏、渐变卡片）上。
- 背景 `{colors.surface-2}`，文字颜色 `{colors.ink}`，排版 `{typography.button}`，圆角 `{rounded.xxl}`，内边距 8px 14px。

**`button-icon-circular`** — 40px 圆形用于内联图标操作（轮播箭头、社交链接）。
- 背景 `{colors.surface-1}`，文字 `{colors.ink}`，圆角 `{rounded.full}`，大小 40px。

### 价格标签切换卡

**`pricing-tab-default`** + **`pricing-tab-selected`** — 在 `/pricing` 上切换基本版 / 专业版 / 企业版 / 企业版的胶囊开关。
- 默认：背景 `{colors.canvas}`，文字 `{colors.ink-muted}`，圆角 `{rounded.pill}`。
- 选中状态：背景 `{colors.surface-2}`，文字 `{colors.ink}` —— 选中为抬升效果，而非颜色变化。界面层级传达“激活”状态，无需使用色块填充。

### 输入与表单

**`text-input`** + **`text-input-focused`** — 在 `/pricing`（座位数、货币切换器）上的表单字段以及产品内预览界面。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.body}`，圆角 `{rounded.md}`，内边距 10px 14px。
- 聚焦状态保持相同底色；聚焦环为层级 3 的蓝色调阴影 `rgba(0,153,255,0.15)` 0 0 0 1px。

### 卡片与容器

**`pricing-card`** — 每个层级在 `/pricing` 上。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.body}`，圆角 `{rounded.xl}`，内边距 24px。

**`pricing-card-featured`** — 专业版（视觉上突出强调）。
- 背景 `{colors.surface-2}`，其余结构完全一致。抬升为一个界面层级提升 —— 无色边轮廓。

**`template-card`** — 家页“使用 Framer 构建”图库中的缩略图卡片以及 `/marketplace`。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.body-sm}`，圆角 `{rounded.lg}`，内边距 12px。

**`product-mockup-tile`** — 更大的卡片，用于框住实时产品 UI 模拟（Framer 画布、Workshop 视频、AI 翻译面板）。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.body-sm}`，圆角 `{rounded.xl}`，内边距 16px。

### 渐变光斑卡片（标志性设计）

Framer 品牌营销的标志性装饰表面——将超大尺寸的氛围感瓷砖嵌入原本单色的卡片网格中。变体：

**`gradient-spotlight-card`** — 紫色底色（最常见）。
- 背景 `{colors.gradient-violet}`，文字 `{colors.ink}`，字体 `{typography.subhead}`，圆角 `{rounded.xl}`，内边距 32px。（当卡片横跨更宽瓷砖时，页面上的卡片通常扩展至 `{rounded.xxl}` 30px。）

**`gradient-spotlight-card-magenta`** — 玫红色底色。
- 背景 `{colors.gradient-magenta}`，其余完全相同。

**`gradient-spotlight-card-orange`** — 日落橙色渐变。
- 背景 `{colors.gradient-orange}`，其余完全相同。

（珊瑚粉采用相同形状，底色为 `{colors.gradient-coral}`。）

### 对比与常见问题

**`feature-row`** + **`comparison-row`** — 价格对比表内的单行。
- `feature-row`：背景 `{colors.canvas}`，文字 `{colors.ink}`。表头行。
- `comparison-row`：背景 `{colors.canvas}`，文字 `{colors.ink-muted}`。数据行，带有 `{typography.body-sm}` 和 1px `{colors.hairline-soft}` 下划线。

**`faq-row`** — 价格页常见问题中的每个折叠条目。
- 背景 `{colors.canvas}`，文字颜色 `{colors.ink}`，排版 `{typography.body}`，圆角 `{rounded.md}`，内边距 24px。

### 导航

**`top-nav`** — 固定栏位于 `{colors.canvas}`，Framer 标识靠左，主要导航链接居中，右侧配对显示 `button-secondary`（“登录”）和 `button-primary`（“免费开始”）。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-sm}`，高度 56px。
- 移动端：将主要链接折叠为汉堡菜单；两个胶囊型CTA按钮合并为一个主胶囊按钮。

### 页脚

**`footer`** — 在 `{colors.canvas}` 上采用密集的链接网格，左侧为 Framer 标识，右侧包含 5–6 列的标题字号链接。
- 背景 `{colors.canvas}`，文字 `{colors.ink-muted}`，字体 `{typography.caption}`，内边距 64px 32px。

## 设计建议与禁忌

> **中文导读**　应用到建站工具时，保持“蓝黑舞台式动效风”的视觉层次。用于静态法条前，先复核信息密度与主操作的可见性。

### 做

- 保留 `{colors.primary}`（白色）和 `{colors.canvas}`（近黑色）作为系统的两个基础界面底色。页面的每个区块均选择其一。
- 强烈压缩显示尺寸的字间距 — `{typography.display-xxl}` 在 -5.5px 处是品牌标志性设计，而非风格性偶然。
- 仅将 `{colors.accent-blue}` 用于超链接、聚焦环和选中指示器。绝不用于背景或按钮填充。
- 在卡片网格中使用一个或两个 `gradient-spotlight-card` 变体；它们是品牌的氛围表达元素。不要过度使用 — 同一视口内三个或以上会显得像情绪板，而非系统设计。
- 所有CTA均设计为胶囊形（`{rounded.pill}`）；次要操作以炭黑色胶囊呈现，绝不使用带边框的透明按钮。
- 正文字体始终使用 Inter Variable，启用字符变体 `cv01`、`cv05`、`cv09`、`cv11`、`ss03`、`ss07` — 品牌语调依赖于这些变体。
- 使用表面抬升（canvas → surface-1 → surface-2）在深色背景下标记层级，而非在白色文字上改变透明度。

### 不做

- 不发布轻模式营销页面。Framer 的身份是深色。
- 不在 `{colors.ink-muted}` 外部引入中灰文字。层级是二元的：`ink` 或 `ink-muted`。
- 不将 `{colors.accent-blue}` 用作品牌填充色（例如蓝色 CTA 胶囊）。蓝色是信号色，而非表面色。
- 不将 CTA 设计成方形。胶囊形（`{rounded.pill}`）或完整圆形是品牌语汇。
- 不减少显示尺寸的负字距“以提升可访问性”。这种压缩是品牌语调的内在特征；若需调整，应减小尺寸，但保持百分比不变。
- 不将整个区域使用渐变背景。渐变属于卡片，而非区域底色。
- 不同时使用多种色相的强调色。配色方案是单色加一种蓝色加上渐变家族——不是“蓝色、绿色和红色”。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 桌面端 | 1199px | 默认桌面布局 |
| 平板端 | 810px | 卡片网格在 4 列以上合并为 2 列；导航变为汉堡菜单 |
| 大屏移动端 | 809px | 价格对比表变为按层级展开的折叠面板 |
| 小屏移动端 | 98px | 最小文档断点——所有内容为单列布局 |

### 触摸目标

- 胶囊形按钮 (`button-primary`, `button-secondary`) 在所有视口下保持最小 44px 的点击高度 —— 结合文档中的 `{typography.button}` 14px 行高与规定的 10px 垂直内边距。
- 圆形图标按钮 (`button-icon-circular`) 在桌面端为 40px，在触控视口端扩展为 44px。
- 价格标签胶囊按钮保持 ≥40px 的点击高度；低于 810px 时可能折叠为水平滚动行而非堆叠。

### 压缩策略

- **导航栏**：水平导航包含居中的链接组 + 右对齐的胶囊按钮对，会在低于 810px 时折叠为汉堡菜单覆盖层。`button-primary` 保持在栏内可见。
- **卡片网格**：画廊和模板卡片网格在桌面端为 2 列布局 → 移动端为 1 列布局。渐变高亮卡片在所有视口下保留 `{rounded.xxl}` 圆角 —— 不会溢出。
- **价格对比表**：在低于 810px 时折叠为每层级的折叠面板，以避免水平滚动。
- **显示类型**：`{typography.display-xxl}` 110px 在平板端向 `{typography.display-lg}` 62px 缩小，在移动端向 `{typography.display-md}` 32px 缩小，保持负百分比字间距。

### 图片行为

- 嵌入式产品预览（包含实时 Framer 构建网站的浏览器框架）保持其宽高比且不会裁剪。
- 渐变高亮卡片在断点之间保持其渐变方向 —— 渐变方向属于品牌规范。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件，并以其 `components:` token 名称引用（例如：`{components.button-primary}`，`{components.gradient-spotlight-card}`）。
2. 在暗色背景上引入新板块时，首先需确定该板块所依附的表面层级——`{colors.canvas}`用于首屏/常见问题，`{colors.surface-1}`用于卡片，`{colors.surface-2}`用于重点卡片。深度选择是最重要的决策。
3. 正文默认使用 `{typography.body}`，包含所有已文档化的 OpenType 变体；仅在 spotlight 卡片内部使用 `{typography.subhead}`。
4. 编辑后运行 `npx @google/design.md lint DESIGN.md` — `broken-ref`、`contrast-ratio` 和 `orphaned-tokens` 警告会自动标记问题。
5. 新增变体作为独立组件条目 (`-pressed`, `-featured`, `-selected`) — 不要埋藏在正文内容中。
6. 将 `{colors.accent-blue}` 视为单一信号色：链接、聚焦和选中状态 — 就这些。如果你发现自己需要第二个蓝色，品牌就偏离了方向。
7. 渐变光斑卡片是按设计稀少的。长页面中一个或两个为规范；三个属于 moodboard。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- spotlight 卡片的精确渐变停点源自截图像素，而非 CSS 变量——实际的渐变很可能被定义为单个元素上的 `linear-gradient` 字符串，而非设计令牌。将文档中的 `{colors.gradient-*}` 十六进制值视为基础锚点，而非精确的渐变规范。
- 表单字段验证/错误样式在检查页面上不可见，因为静态截图中没有渲染错误状态。
- 深色模式是唯一模式——未记录光照模式适配，因为营销网站不提供该模式。
- 市场场模板详情页返回的 CSS 变量数据比其他页面更稀疏；该页面的 surface tokens 是从匹配的首页 / 图集处理中推断出来的，而不是直接提取的。

## 设计词元原值

```yaml
---
version: alpha
name: Framer-design-analysis
description: "A confident dark-canvas builder marketing site that treats the page like a working artboard — pure black surfaces, white display type set in GT Walsheim Medium with aggressive negative tracking, and a single confident blue (#0099ff) reserved for hyperlinks and selection states. The page rhythm is broken by oversized vibrant gradient atmosphere panels — magenta, violet, orange spotlights — that act as living showcase tiles, not decoration. Every CTA is a white pill on dark; every card is a translucent or charcoal surface; every section title pulls letter-spacing tight enough to feel like a poster."

colors:
  primary: "#ffffff"
  on-primary: "#000000"
  accent-blue: "#0099ff"
  ink: "#ffffff"
  ink-muted: "#999999"
  canvas: "#090909"
  surface-1: "#141414"
  surface-2: "#1c1c1c"
  hairline: "#262626"
  hairline-soft: "#1a1a1a"
  inverse-canvas: "#ffffff"
  inverse-ink: "#000000"
  gradient-magenta: "#d44df0"
  gradient-violet: "#6a4cf5"
  gradient-orange: "#ff7a3d"
  gradient-coral: "#ff5577"
  semantic-success: "#22c55e"

typography:
  display-xxl:
    fontFamily: GT Walsheim Framer Medium
    fontSize: 110px
    fontWeight: 500
    lineHeight: 0.85
    letterSpacing: -5.5px
  display-xl:
    fontFamily: GT Walsheim Medium
    fontSize: 85px
    fontWeight: 500
    lineHeight: 0.95
    letterSpacing: -4.25px
    fontFeature: ss02
  display-lg:
    fontFamily: GT Walsheim Medium
    fontSize: 62px
    fontWeight: 500
    lineHeight: 1.00
    letterSpacing: -3.1px
    fontFeature: ss02
  display-md:
    fontFamily: GT Walsheim Medium
    fontSize: 32px
    fontWeight: 500
    lineHeight: 1.13
    letterSpacing: -1.0px
  headline:
    fontFamily: Inter
    fontSize: 22px
    fontWeight: 700
    lineHeight: 1.20
    letterSpacing: -0.8px
    fontFeature: cv05
  subhead:
    fontFamily: Inter Variable
    fontSize: 24px
    fontWeight: 400
    lineHeight: 1.30
    letterSpacing: -0.01px
    fontFeature: cv11
  body-lg:
    fontFamily: Inter Variable
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.30
    letterSpacing: -0.18px
    fontFeature: cv11
  body:
    fontFamily: Inter Variable
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.30
    letterSpacing: -0.15px
    fontFeature: cv11
  body-sm:
    fontFamily: Inter Variable
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.40
    letterSpacing: -0.14px
    fontFeature: cv11
  caption:
    fontFamily: Inter Variable
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.20
    letterSpacing: -0.13px
    fontFeature: cv11
  micro:
    fontFamily: Inter Variable
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.20
    letterSpacing: -0.12px
    fontFeature: cv11
  button:
    fontFamily: Inter Variable
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.0
    letterSpacing: -0.14px
    fontFeature: cv11

rounded:
  xs: 4px
  sm: 6px
  md: 10px
  lg: 15px
  xl: 20px
  xxl: 30px
  pill: 100px
  full: 9999px

spacing:
  hair: 1px
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 15px
  lg: 20px
  xl: 30px
  xxl: 40px
  section: 96px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 10px 15px
  button-primary-pressed:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
  button-secondary:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 10px 15px
  button-translucent:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.xxl}"
    padding: 8px 14px
  button-icon-circular:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    size: 40px
  pricing-tab-default:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-muted}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 8px 14px
  pricing-tab-selected:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 8px 14px
  text-input:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: 10px 14px
  text-input-focused:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: 10px 14px
  pricing-card:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.xl}"
    padding: 24px
  pricing-card-featured:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.xl}"
    padding: 24px
  template-card:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.lg}"
    padding: 12px
  gradient-spotlight-card:
    backgroundColor: "{colors.gradient-violet}"
    textColor: "{colors.ink}"
    typography: "{typography.subhead}"
    rounded: "{rounded.xl}"
    padding: 32px
  gradient-spotlight-card-magenta:
    backgroundColor: "{colors.gradient-magenta}"
    textColor: "{colors.ink}"
    typography: "{typography.subhead}"
    rounded: "{rounded.xl}"
    padding: 32px
  gradient-spotlight-card-orange:
    backgroundColor: "{colors.gradient-orange}"
    textColor: "{colors.ink}"
    typography: "{typography.subhead}"
    rounded: "{rounded.xl}"
    padding: 32px
  product-mockup-tile:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.xl}"
    padding: 16px
  feature-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.xs}"
  comparison-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-muted}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.xs}"
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.xs}"
    height: 56px
  faq-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: 24px
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-muted}"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
    padding: 64px 32px
---
```
