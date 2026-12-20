# Pinterest · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　错落图片列保持自然比例。红色操作键叠在图片上，保存时明确显示目标画板。

Pinterest 的营销系统围绕一个核心原则构建：让画面本身脱颖而出。chrome 采用低调的暖奶油中性色调（`{colors.surface-soft}`、`{colors.surface-card}`、`{colors.canvas}`），搭配 Pinterest 自研的 Pin Sans 字体，Pinterest 红色（`{colors.primary}` — `#e60023`）仅用于“注册”主操作按钮、当前标签页指示器以及固定顶部导航锚点。其他所有界面底色均退居画面之后——包括贴片、分类贴片、内容缩略图、个人头像——这些才是实际产品本身。

设计系统在首页采用两种不同的界面模式交替呈现：**首屏主视觉/CTA 配色**（奶油色背景，大号 70px Pin Sans 显示标题，左右交替的图文插画式功能卡片）和**内容拼图布局**（基于列的网格，16px 半径的 Pin 卡片，`{colors.surface-card}` 背景下无内部边距——卡片即为 Pin 本身）。搜索结果页几乎完全是拼图布局：紧凑的列网格，混合比例的 Pin 图片，顶部配有小型筛选标签条，右上角固定显示红色的“注册”CTA。`create.pinterest.com` 业务界面将网格结构恢复为更传统的编辑布局，但保留了系统中的所有其他规则：Pin Sans 字体、奶油色背景、红色 CTA、16px 半径的胶囊形按钮。

系统的标志性交互是**形状几何**：几乎所有界面元素（按钮、输入框、Pin 卡片、功能卡片）均采用 16px 半径（`{rounded.md}`），而 32px 半径（`{rounded.lg}`）仅用于 Pin 卡片大尺寸和模态卡片。系统中仅使用三种半径值：16px、32px 和胶囊形（9999px）。系统从不采用平面（锐角）设计，也从不使用中等半径——这两个值是整个形状语言的全部构成。

**关键特性：**
- 单一主色调 CTA：Pinterest 红色 (`{colors.primary}`) 负责所有主要操作；其余部分均为单色
- 全文所有文本角色均采用 Pin Sans 字体，从 `{typography.display-xl}` (70px) 到 `{typography.caption-sm}` (12px) —— 无衬线字体，无等宽字体
- 两圆角形状系统：`{rounded.md}` (16px) 用于大多数组件，`{rounded.lg}` (32px) 用于大卡片和模态框，`{rounded.full}` 用于圆形元素
- 采用马赛克式图钉网格作为主要视觉承载元素 —— 基于列的布局，每个图钉保持其自然的宽高比
- 温暖奶油色中性铬色 (`{colors.surface-card}` — #f6f6f3)，在图像背后柔和退后，不产生视觉竞争
- 固定在顶部的导航栏，每个断点位置均以始终为红色的注册 CTA 固定在右上角
- 登录/注册模态框采用页面内容上的软遮罩，而非跳转导航

## 配色

> **中文导读**　先看主色 `#e60023`，再对照以下色值在背景、文字和操作中的分工。`primary`（#e60023）、`on-primary`（#ffffff）、`primary-pressed`（#cc001f）、`ink`（#000000）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#e60023` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `primary-pressed` | `#cc001f` | `主要操作` |
| `ink` | `#000000` | `文字与图形` |
| `ink-soft` | `#211922` | `文字与图形` |
| `body` | `#33332e` | `正文` |
| `charcoal` | `#262622` | `专用色，参照下文` |
| `mute` | `#62625b` | `专用色，参照下文` |
| `ash` | `#91918c` | `专用色，参照下文` |
| `stone` | `#c8c8c1` | `专用色，参照下文` |
| `hairline` | `#dadad3` | `细边线` |
| `hairline-soft` | `#e5e5e0` | `细边线` |
| `on-secondary` | `#000000` | `对应背景上的前景色` |
| `secondary-bg` | `#e5e5e0` | `专用色，参照下文` |
| `secondary-pressed` | `#c8c8c1` | `专用色，参照下文` |
| `canvas` | `#ffffff` | `画布` |
| `surface-soft` | `#fbfbf9` | `界面表面` |
| `surface-card` | `#f6f6f3` | `界面表面` |
| `surface-elevated` | `#ffffff` | `界面表面` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-dark-mute` | `rgba(255,255,255,0.7)` | `对应背景上的前景色` |
| `surface-dark` | `#262622` | `界面表面` |
| `focus-outer` | `#435ee5` | `专用色，参照下文` |
| `focus-inner` | `#ffffff` | `专用色，参照下文` |
| `accent-pressed-blue` | `#617bff` | `强调` |
| `accent-purple` | `#7e238b` | `强调` |
| `accent-purple-deep` | `#6845ab` | `强调` |
| `success-deep` | `#103c25` | `成功` |
| `success-pale` | `#c7f0da` | `成功` |
| `error` | `#9e0a0a` | `错误` |
| `error-deep` | `#cc001f` | `错误` |

> **源页面：** `/`（首页），`/search/pins/?q=bold lip`（搜索结果），`create.pinterest.com/`（创作者营销），`create.pinterest.com/product-features/how-to-create-boards/`（创作者文章）。铬色调色板在所有四个页面中完全一致

### 品牌与强调色
- **Pinterest 红色** (`{colors.primary}` — `#e60023`)：品牌的唯一高饱和度颜色。注册 CTA、固定顶部导航锚点、标签栏的激活状态以及品牌标识均使用该颜色
- **Pinterest 红色压印** (`{colors.primary-pressed}` — `#cc001f`): 主按钮的压印状态 — 比品牌红色深一个凹槽。

### 界面底色
- **画布** (`{colors.canvas}` — `#ffffff`): 纯白色。用于主导航、弹窗、功能卡片和内容正文的基础背景色。
- **柔和背景** (`{colors.surface-soft}` — `#fbfbf9`): 微带奶油色调的浅灰白色，用于首页首屏背景的铺陈。
- **表面卡片** (`{colors.surface-card}` — `#f6f6f3`): 温暖奶油色的卡片与贴纸背景。承载分类标签、搜索栏默认填充、次级按钮默认样式以及贴纸卡片背景。
- **次级背景** (`{colors.secondary-bg}` — `#e5e5e0`): 用于 `{component.button-secondary}` ("我已有账户") 的填充色 — 比 `{colors.surface-card}` 深一个凹槽。
- **次级压印** (`{colors.secondary-pressed}` — `#c8c8c1`): 次级按钮的压印状态。
- **深色背景** (`{colors.surface-dark}` — `#262622`): 温暖的近黑色，用于 `create.pinterest.com` 中罕见的深色 CTA 条。
- **细线** (`{colors.hairline}` — `#dadad3`): 1px 行分隔线、页脚列规则。
- **柔和细线** (`{colors.hairline-soft}` — `#e5e5e0`): 更浅的内联分隔线；同时作为次级按钮的背景色。

### 文字
- **墨色** (`{colors.ink}` — `#000000`): 主标题、按钮文字、主导航链接。
- **Ink Soft** (`{colors.ink-soft}` — `#211922`): 正文中的内链颜色。品牌在 Chrome 中使用的唯一一种“颜色”之外的 Pinterest Red —— 一种接近黑色且略带暖调的深色。
- **Body** (`{colors.body}` — `#33332e`): `{colors.canvas}` 上的默认段落文本。
- **Charcoal** (`{colors.charcoal}` — `#262622`): 比纯黑更柔和的正文，避免纯黑显得过于沉重。
- **Mute** (`{colors.mute}` — `#62625b`): 元数据文本、页脚链接、次要字幕。
- **Ash** (`{colors.ash}` — `#91918c`): 禁用按钮文本、输入框中的占位符文本。
- **Stone** (`{colors.stone}` — `#c8c8c1`): 最弱的辅助文本、禁用状态的边框。
- **On Dark** (`{colors.on-dark}` — `#ffffff`): 在 `{colors.surface-dark}` 上的主文本。

### 语义色
- **Error** (`{colors.error}` — `#9e0a0a`): 验证消息、破坏性确认文案。
- **Error Deep** (`{colors.error-deep}` — `#cc001f`): 在常规错误色调基础上加深的错误背景，以提供更强对比度。注意：此颜色与主按钮按下色一致，但在错误语境下代表语义上的破坏性。
- **Success Deep** (`{colors.success-deep}` — `#103c25`): 产品内的成功提示信息。
- **Success Pale** (`{colors.success-pale}` — `#c7f0da`): 浅色成功胶囊背景。
- **Focus Outer** (`{colors.focus-outer}` — `#435ee5`): 系统的聚焦环蓝色 —— 出现在聚焦输入框和按钮周围的 2px 外轮廓。
- **Focus Inner** (`{colors.focus-inner}` — `#ffffff`): 聚焦环堆叠内的白色内边距。

### 编辑性强调色（仅在内容图像和分类徽章中少量使用）
- **强调蓝色（按下状态）** (`{colors.accent-pressed-blue}` — `#617bff`)：蓝色信息徽章和编辑推荐标签的按下状态。
- **强调紫色** (`{colors.accent-purple}` — `#7e238b`)：编辑推荐徽章，产品内的“Pinterest预测”提示。
- **深紫色强调色** (`{colors.accent-purple-deep}` — `#6845ab`)：紫色锁屏和“性能+”图标配色的深色搭配。

## 字体排版

> **中文导读**　标题样张使用 `Pin Sans`，字号 `70px`，字重 `600`，行高 `1.1`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `Pin Sans` | `70px` | `600` | `1.1` | `-1.2px` |
| `display-lg` | `Pin Sans` | `44px` | `700` | `1.15` | `-0.8px` |
| `heading-xl` | `Pin Sans` | `28px` | `700` | `1.2` | `-1.2px` |
| `heading-lg` | `Pin Sans` | `22px` | `600` | `1.25` | `0` |
| `heading-md` | `Pin Sans` | `18px` | `600` | `1.3` | `0` |
| `body-md` | `Pin Sans` | `16px` | `400` | `1.4` | `0` |
| `body-strong` | `Pin Sans` | `16px` | `600` | `1.4` | `0` |
| `body-sm` | `Pin Sans` | `14px` | `400` | `1.4` | `0` |
| `body-sm-strong` | `Pin Sans` | `14px` | `700` | `1.4` | `0` |
| `caption-md` | `Pin Sans` | `12px` | `500` | `1.5` | `0` |
| `caption-sm` | `Pin Sans` | `12px` | `400` | `1.4` | `0` |
| `link-md` | `Pin Sans` | `16px` | `600` | `1.4` | `0` |
| `button-md` | `Pin Sans` | `14px` | `700` | `1` | `0` |
| `button-sm` | `Pin Sans` | `12px` | `700` | `1` | `0` |

### 字体族
**Pin Sans** 是 Pinterest 自研的几何无衬线字体，应用于页面上所有文本角色。该字体包含字重 400（常规）、500（中等）、600（半粗）、700（粗体），并依次回退至长级栈 — `-apple-system` → `system-ui` → `Segoe UI` → `Roboto` → `Helvetica Neue` → `Arial`，并支持 emoji 回退。该字体的独特特征是其在显示尺寸下（-1.2px 在 `{typography.display-xl}` 和 `{typography.heading-xl}`）的紧密字间距，使 70px 标题呈现出自信且友好的密度，而非传统几何无衬线字体常见的松散排版。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 70px | 600 | 1.1 | -1.2px | 市场营销首屏标题（“在 Pinterest 上创造你热爱的生活”） |
| `{typography.display-lg}` | 44px | 700 | 1.15 | -0.8px | “内容可以茁壮成长”的创作者首屏标题 |
| `{typography.heading-xl}` | 28px | 700 | 1.2 | -1.2px | 首屏主视觉标题（“将你最喜欢的创意变为现实”，“为你的品牌打造 Pinterest”）|
| `{typography.heading-lg}` | 22px | 600 | 1.25 | 0 | 子标题，模态框标题（“欢迎来到 Pinterest”）|
| `{typography.heading-md}` | 18px | 600 | 1.3 | 0 | 卡片标题，网格中的贴纸标签|
| `{typography.body-md}` | 16px | 400 | 1.4 | 0 | 正文内容，模态框正文，默认段落|
| `{typography.body-strong}` | 16px | 600 | 1.4 | 0 | 行内强调，主导航链接，表单标签|
| `{typography.body-sm}` | 14px | 400 | 1.4 | 0 | 页脚内容，网格贴纸元数据，辅助文本|
| `{typography.body-sm-strong}` | 14px | 700 | 1.4 | 0 | 搜索结果数量标签，表格表头文本|
| `{typography.caption-md}` | 12px | 500 | 1.5 | 0 | 标注文本，链接元数据|
| `{typography.caption-sm}` | 12px | 400 | 1.4 | 0 | 最小的辅助文本，版权信息|
| `{typography.link-md}` | 16px | 600 | 1.4 | 0 | 正文段落中的行内锚链接|
| `{typography.button-md}` | 14px | 700 | 1 | 0 | 标准主按钮/次按钮标签|
| `{typography.button-sm}` | 12px | 700 | 1 | 0 | 紧凑型胶囊按钮，卡片内的按钮|

### 排版原则
系统在显示文本与正文之间存在异常陡峭的尺寸跳跃——`{typography.display-xl}` (70px) 在首屏主视觉首页直接降至 `{typography.body-md}` (16px)，中间无任何过渡层级。最大层级（-1.2px / -0.8px）的负字距创造出比默认几何无衬线字体更紧凑、更有自信的标题，正文部分采用充裕的 1.4 行高，以确保多行描述内容有充足呼吸空间。

### 关于字体替代方案
Pin Sans 为自有字体。最接近的开源替代方案是 **Inter**（字重 400 / 500 / 600 / 700）——其字形、x高度及度量平衡在正文尺寸下与 Pin Sans 差异控制在约 3% 内。**Manrope** 是显示层级的优质替代方案，稍紧的字距有助于让 70px 标题更具重量感。无论选择何种替代方案，在显示尺寸下均需应用 -1.2px 字距。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（4px）、`xs`（6px）、`sm`（8px）、`md`（12px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `4px` |
| `xs` | `6px` |
| `sm` | `8px` |
| `md` | `12px` |
| `lg` | `16px` |
| `xl` | `24px` |
| `xxl` | `32px` |
| `section` | `64px` |

### 间距系统
- **基线单位：** 8px（支持更细的 4/6/7px 步长，用于胶囊按钮和标签等紧凑行内间距场景）。
- **令牌（前置内容）：** `{spacing.xxs}` (4px) · `{spacing.xs}` (6px) · `{spacing.sm}` (8px) · `{spacing.md}` (12px) · `{spacing.lg}` (16px) · `{spacing.xl}` (24px) · `{spacing.xxl}` (32px) · `{spacing.section}` (64px)。
- **通用板块节奏：** 该系列中的每一页均使用 `{spacing.section}` (64px) 作为主要内容区块之间的垂直间距。固定网格在方块之间使用 `{spacing.sm}` (8px) 栏间距——系统中最紧凑的网格栏间距，设计使图像在列间有效相接。
- **模态框内边距：** `{component.modal-card}` 在所有方向使用 32px 内边距 (`{spacing.xxl}`)。

### 网格与容器
- **最大宽度：** 桌面端内容区域约为 1280px，栏间距为 24px（超宽屏下约为 48px）。
- **固定砖块网格布局：** 基于列的自适应布局——超宽屏下为 5–6 列，桌面端为 4 列，平板端为 3 列，横屏移动端为 2 列，竖屏移动端为 1 列。每个方块保持其自然宽高比（正方形 / 2:3 / 3:4 / 4:5 景观——永不采用横屏，因为标签是垂直方向的）。栏间距为 `{spacing.sm}` (8px) 水平和垂直。
- **首页主视觉功能行：** 非对称的 2 列分割，文本与图像在页面上左右交替（文本左 + 图像右，然后图像左 + 文本右，以此类推）。
- **页脚：** 桌面端为 4 列链接网格，平板端收缩为 2 列，移动端收缩为 1 列。

### 空白空间设计哲学
空白在营销界面中较为宽松，在发现界面中则较为紧凑。首页各板块间距为 64px，采用图文结合的特色卡片，内部填充为 32px；搜索结果页则压缩为 8px-间距的砖墙网格，图片边缘对齐铺满整个页面。系统呈现出两种工具共享同一界面风格：杂志（首屏/特色内容/主操作按钮/页脚）和搜索引擎（顶部导航/筛选行/固定网格/加载更多）。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 — 实心 | 无边框，无阴影 | 适用于固定卡片、特色卡片、页脚——为主要设计风格 |
| 1 — 轻边框 | 1px 实线 `{colors.hairline}` | 输入框、页脚列分隔线、列表中的行项 |
| 2 — 模态层遮罩 + 轻柔阴影 | 模态层位于页面内容之上，覆盖一层深色遮罩，并带有轻柔的 16px 环境阴影 | 登录/注册模态框、图片预览模态框 |
| 3 — 固定卡片悬停抬升 | （根据系统政策，故意未记录） | 无 |

Pinterest 的系统在内容界面中几乎不使用阴影层级。固定卡片平铺在画布上；唯一的“层级感”出现在模态层，其通过 16px 环境阴影与 50% 不透明度的遮罩，使模态层从页面内容中抬升出来。

### 装饰性深度
深度完全来自图像本身，而非 CSS 效果：
- **拼图摄影** 通过构图实现电影感的深度（食物摄影、时尚特写、室内场景）——设计让每个卡片的图像自行表达，而非为其添加装饰元素。
- **首页特征行中的分类卡片缩略图** 使用 Pinterest 自身的拼图图像作为构图元素，通常在图像角落叠加一个 `{component.pin-overlay-pill}`（“樱桃红”、“预ppy 风格”、“大地色空间灵感”）。
- **模态遮罩** — 登录模态打开时，整个页面内容上覆盖一层 50% 透明度的深色遮罩，模态卡片下方带有 16px 的环境阴影，使卡片在视觉上浮起至顶部。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`sm`（8px）、`md`（16px）、`lg`（32px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `sm` | `8px` |
| `md` | `16px` |
| `lg` | `32px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 底部、主要导航、页面区块 — 所有平面结构表面 |
| `{rounded.sm}` | 8px | 罕见的中等圆角表面（例如，编辑类提示框） |
| `{rounded.md}` | 16px | 按钮、输入框、拼图卡片、特性卡片、分类卡片 — 主要组件的圆角 |
| `{rounded.lg}` | 32px | 大型拼图卡片、模态卡片 — 极少使用，用于“大”内容表面 |
| `{rounded.full}` | 9999px | 搜索栏、筛选标签、拼图叠加胶囊、图标圆形按钮、头像 |

圆角的词汇本质上是三个值：16px 适用于大多数元素，32px 适用于大卡片和弹窗，pill 用于圆形元素。系统中没有尖角按钮或尖角的标签卡片。

### 摄影几何
- **标签图片：** 混合纵横比——正方形（1:1）、竖向（3:4、2:3、4:5）以及罕见的横向——在小标签中保持其自然比例，位于 `{rounded.md}`（16px）角落，在大特色标签中位于 `{rounded.lg}`（32px）角落。
- **分类标签缩略图：** 正方形（1:1），带有 `{rounded.md}` 圆角。
- **头像圆圈：** 32–48px 在 `{rounded.full}` 处，用于标签内的归属标识和头像标签。
- **特色卡片图片：** 通常在首页分类卡片中为 4:5 竖向，图片占据卡片约 ~60%，标题与 CTA 堆叠在下方。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“将灵感存入画板”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 6px 14px · 高度 40px` |
| `button-primary-pressed` | `背景色 {colors.primary-pressed} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.md}` |
| `button-secondary` | `背景色 {colors.secondary-bg} · 文字色 {colors.on-secondary} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 6px 14px · 高度 40px` |
| `button-secondary-pressed` | `背景色 {colors.secondary-pressed} · 文字色 {colors.on-secondary} · 排版 {typography.button-md} · 圆角 {rounded.md}` |
| `button-tertiary` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.md}` |
| `button-icon-circular` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 圆角 {rounded.full} · size 40px` |
| `button-pill-on-image` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 8px 14px` |
| `button-disabled` | `背景色 {colors.surface-card} · 文字色 {colors.ash} · 圆角 {rounded.md}` |
| `search-bar` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.full} · 内边距 11px 15px · 高度 48px` |
| `search-bar-focused` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.full}` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 11px 15px · 高度 44px` |
| `text-input-focused` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.md}` |
| `pin-card` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 圆角 {rounded.md} · 内边距 0px` |
| `pin-card-large` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 圆角 {rounded.lg} · 内边距 0px` |
| `pin-overlay-pill` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-sm} · 圆角 {rounded.full} · 内边距 6px 12px` |
| `filter-chip` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 8px 16px` |
| `filter-chip-active` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 排版 {typography.button-md} · 圆角 {rounded.full}` |
| `category-tile` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-strong} · 圆角 {rounded.md} · 内边距 16px` |
| `feature-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.heading-xl} · 圆角 {rounded.md} · 内边距 32px` |
| `feature-card-soft` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.heading-xl} · 圆角 {rounded.md} · 内边距 32px` |
| `modal-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `hero-cta-strip` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.heading-xl} · 圆角 {rounded.none} · 内边距 48px 32px` |
| `primary-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-strong} · 圆角 {rounded.none} · 高度 64px` |
| `footer-section` | `背景色 {colors.canvas} · 文字色 {colors.mute} · 排版 {typography.body-sm} · 圆角 {rounded.none} · 内边距 32px 24px` |
| `link-inline` | `文字色 {colors.ink-soft} · 排版 {typography.link-md}` |

> **根据系统政策，未记录悬停状态**。每个设计规范仅包含默认状态和激活/按下状态。

### 按钮

**`button-primary`** — Pinterest 的通用行动号召
- 背景 `{colors.primary}`（Pinterest 红色），文字 `{colors.on-primary}`，字体 `{typography.button-md}`，内边距 `6px 14px`，高度 ~40px，圆角 `{rounded.md}`（16px）。
- 用于“注册”、“免费加入 Pinterest”、“开始使用”——系统中每个界面的每一个主要操作。
- 按下状态在 `button-primary-pressed` 中体现——背景变为 `{colors.primary-pressed}`（`#cc001f`）。

**`button-secondary`** — 灰奶油色替代方案
- 背景 `{colors.secondary-bg}` (`#e5e5e0`)，文字 `{colors.on-secondary}`，字体 `{typography.button-md}`，内边距 `6px 14px`，高度 ~40px，圆角 `{rounded.md}`。
- "我已有账户"，"继续"，"取消" — 与红色主色配对的二级操作。
- 按下状态存在于 `button-secondary-pressed` — 背景变为 `{colors.secondary-pressed}`。

**`button-tertiary`** — 鬼魂链接
- 背景透明，文字 `{colors.ink}`，字体 `{typography.button-md}`，圆角 `{rounded.md}`。
- 用于对话框内的低强调操作（"阅读文档"，"了解更多 →" 带小箭头）。

**`button-icon-circular`** — 圆形图标按钮
- 背景 `{colors.surface-card}`，图标 `{colors.ink}`，圆角 `{rounded.full}`，尺寸 40px。
- 轮播指示器、模态关闭按钮以及在固定场景中的小型浮行动作按钮。

**`button-pill-on-image`** — 在摄影场景中的小叠加胶囊
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.button-md}`，圆角 `{rounded.full}`，内边距 `8px 14px`。
- 标志性“樱桃红” / “预ppy风格” / “大地色系太空灵感”叠加胶囊，固定在分类卡片图片的角落。

**`button-disabled`**
- 背景 `{colors.surface-card}`，文字 `{colors.ash}` — 平面柔和米白。

### 过滤与标签芯片

**`filter-chip`** + **`filter-chip-active`**
- 默认状态：背景 `{colors.surface-card}`，文字 `{colors.ink}`，字体 `{typography.button-md}`，圆角 `{rounded.full}`，内边距 `8px 16px`。
- 激活状态：背景 `{colors.ink}`，文字 `{colors.on-dark}` — 选择时芯片完全翻转。
- 广泛应用于搜索结果页的筛选条（“美妆化妆”、“口红”、“编辑部美妆”……）。

### 输入与表单

**`text-input`** + **`text-input-focused`**
- 默认：背景 `{colors.canvas}`，文字 `{colors.ink}`，1px 实线 `{colors.ash}`，字体 `{typography.body-md}`，内边距 `11px 15px`，高度 ~44px，圆角 `{rounded.md}`。
- 聚焦状态：2px `{colors.ink}` 内边框 + 4px `{colors.focus-outer}` 外轮廓 —— 标志性的双环聚焦信号。
- 广泛应用于登录/注册弹窗中的邮箱、密码、出生日期、国家字段。

**`search-bar`** + **`search-bar-focused`**
- 默认：背景 `{colors.surface-card}`，文字 `{colors.ink}`，字体 `{typography.body-md}`，内边距 `11px 15px`，高度 ~48px，圆角 `{rounded.full}`。
- 聚焦状态：尺寸相同，背景变为 `{colors.canvas}`，并带有 1px `{colors.ash}` 边框。
- 固定在主导航栏中央，左侧带有放大镜图标，以及“搜索灵感、时尚……”的占位文本。

### 卡片与容器

**`pin-card`** — 标准的拼图式标签卡片
- 容器：背景 `{colors.surface-card}`，圆角 `{rounded.md}` (16px)，内边距 0。
- 布局：以卡片自然宽高比全屏展示图片，无内部内边距。可选 `{component.pin-overlay-pill}` 固定在图片一角，可选 32px 圆形头像，头像下方叠加显示姓名，字体为 `{typography.body-sm-strong}`。

**`pin-card-large`** — 首页特色标签
- 与 `pin-card` 相同，但圆角为 `{rounded.lg}` (32px) —— 用于固定首页特色行中的大型编辑标签。

**`pin-overlay-pill`** — 固定在图标上的芯片视觉
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.button-sm}`，圆角 `{rounded.full}`，内边距 `6px 12px`。
- 浮现在图标左下角或左上角，若图标匹配搜索项则显示搜索关键词标签（“樱桃红”、“复古风格”、“大地色太空灵感”）。

**`category-tile`**
- 背景 `{colors.surface-card}`，圆角 `{rounded.md}`，内边距 16px。
- 在首页“将你喜爱的想法变为现实”区域，采用 3 或 4 列的网格布局，包含小型分类缩略图。每个卡片包含一个分类图标或构图照片 + 一个 `{typography.body-strong}` 字体的短标签。

**`feature-card`** + **`feature-card-soft`**
- 标准版：背景 `{colors.canvas}`，圆角 `{rounded.md}`，内边距 32px。搭配一个 4:5 的人物图标（左或右）与一个 `{typography.heading-xl}` 标题 + 正文内容 + `{component.button-primary}` 红色 CTA。
- 软性版：在交替行变体中，背景为 `{colors.surface-card}`，以奶油色背景打破内容的视觉密度。

**`modal-card`** — 登录/注册覆盖层
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`（32px），内边距 32px。
- 布局：标题用 `{typography.heading-lg}`（“欢迎来到 Pinterest”），副标题用 `{typography.body-md}`，堆叠排列 `{component.text-input}` 字段（邮箱、密码、出生日期、国家），主按钮用 `{component.button-primary}` “继续”，下方小链接“已有账号？登录”。
- 浮现在一个覆盖全页面内容的 50% 透明度遮罩层之上，带有 16px 的环境阴影。

**`hero-cta-strip`** — 深色 CTA 条在 `create.pinterest.com`
- 背景 `{colors.surface-dark}`，文字 `{colors.on-dark}`，字体 `{typography.heading-xl}`，内边距 `48px 32px`，圆角 `{rounded.none}`。
- 位于创作者营销页面顶部，右侧有一个单一的 `{component.button-primary}` 红色 CTA。

### 导航

**`primary-nav`**
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，高度 ~64px，字体 `{typography.body-strong}`，圆角 `{rounded.none}`，在内部页面带有 1px `{colors.hairline}` 底部分隔线（首页 hero 无分隔线）。
- 布局（桌面首页）：左侧 Pinterest 红色字标 + “探索”链接，居中 `{component.search-bar}`，右侧集群（“关于 / 企业 / 创建 / 登录” + 始终为红色的 `{component.button-primary}` “注册” CTA）。
- 布局（搜索结果页）：左侧 Pinterest 红色 P 标志，居中搜索栏并显示当前查询词，右侧集群（“登录” + 红色注册按钮）。

**顶部导航（移动端）**
- 左侧为汉堡菜单图标，中央为 P 标志，右侧为搜索图标 + 注册 CTA。搜索栏点击后缩进至放大镜图标，再次点击展开为全宽。

### 页脚

**`footer-section`**
- 背景 `{colors.canvas}`，文字 `{colors.mute}` 用 `{typography.body-sm}`，内边距 `32px 24px`，圆角 `{rounded.none}`，带有 1px `{colors.hairline}` 顶部分隔线。
- 布局：4 列链接网格（获取应用 — iOS / Android · 快捷链接 — 探索 / 购物 / 用户 / 收藏 / 购物 · Pinterest for · 关于 — 隐私 / 条款 / 帮助中心），列标题用 `{typography.body-sm-strong}`，链接列表用 `{typography.body-sm}` `{colors.mute}`。
- 底行：Pinterest 红色字标 + "© 2026 Pinterest" 使用 `{typography.caption-sm}` `{colors.mute}`。

### 行内

**`link-inline`** — 正文段落中的锚点链接
- `{colors.ink-soft}` 文字默认无下划线。Pinterest 在 Chrome 中除品牌红之外的唯一“颜色”——一种接近黑色的暖色调，用于内联区分链接与正文，而无需颜色对比。

## 设计建议与禁忌

> **中文导读**　应用到灵感图库时，保持“红色操作图片瀑布流”的视觉层次。用于逐列数据比较前，先复核信息密度与主操作的可见性。

### 做
- 仅将 `{colors.primary}`（Pinterest 红）用于主操作按钮、当前标签页指示器以及品牌字标，绝不用于装饰。
- 所有交互元素和标准卡片使用 `{rounded.md}`（16px）；大型贴片卡片和弹窗保留 `{rounded.lg}`（32px）；圆形元素（搜索框、标签、头像）保留 `{rounded.full}`。
- 每张贴片图片均置于 `{component.pin-card}` 内，且无内部内边距——照片本身即为卡片。
- 内容区块按 `{spacing.section}`（64px）的节奏堆叠；将贴片网格间距收紧至 `{spacing.sm}`（8px）以实现图像有效接触。
- 在分类标签贴片照片的角落使用 `{component.pin-overlay-pill}` 固定搜索关键词标签——这是系统的标志性装饰动作。
- 通过字重（400 → 600 → 700）和尺寸构建层级，而非通过颜色调性。正文始终为 `{colors.body}`，无论所在部分。
- 对 `{typography.display-xl}` 和 `{typography.heading-xl}` 应用 -1.2px 字间距。负字距是品牌语调的一部分。

### 不做
- 不使用尖角的按钮或卡片。系统中没有 `{rounded.none}` 交互元素。
- 不在卡片上添加阴影。系统中唯一的阴影是 16px 环境光下的 `{component.modal-card}`。
- 不在 `{component.pin-card}` 内部添加内边距。图片为全屏填充；元数据以叠加式胶囊形元素呈现于图片之上，而非置于其下方。
- 不用其他红色替代 `{colors.primary}`。品牌红色是精确的 —— `#e60023`。
- 不在行内正文锚链接之外使用 `{colors.ink-soft}`（正文段落链接色调）。它不是 Chrome 颜色。
- 不引入 16px 与 32px 之间的第三个圆角值。系统直接从 md 跳转到 lg，中间无任何过渡值。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| ultrawide | 1920px+ |  pin 网格扩展至 5–6 列；内容最大宽度保持在 ~1280px |
| desktop-large | 1440px | 默认 — 4-列 pin 网格，完整主导航 |
| desktop | 1280px | 与桌面大屏相同布局，但外边距更窄 |
| desktop-small | 1024px | pin 网格收缩至 3 列；次导航保持横向 |
| tablet | 768px | pin 网格收缩至 2 列；主导航变为汉堡菜单抽屉；搜索栏变为仅图标形式 |
| mobile | 480px | 单列 pin 网格；首屏 `{typography.display-xl}` 缩放 70px → ~44px |
| 移动端窄屏 | 320px | 首屏主视觉进一步扩展至 ~36px；板块内边距收紧至 32px |

### 触摸目标
所有交互元素符合 WCAG AA 标准（≥ 44×44px）。`{component.button-primary}` 和 `{component.button-secondary}` 高度约为 ~40px，水平内边距为 14px（实际可点击区域约为 ~40×80px）。`{component.search-bar}` 位于 48px。`{component.text-input}` 位于 44px。`{component.filter-chip}` 高度约为 ~36–40px，内边距为 16px —— 通过内联边距扩展至 44px 可点击区域。`{component.button-icon-circular}` 正好为 40×40，在父容器内扩展可点击区域至 48×48。

### 压缩策略
- **主导航栏：** 桌面端水平集群 → 平板端转为汉堡菜单抽屉，位于 768px。红色“注册”CTA 在所有断点均保持可见。
- **搜索栏：** 桌面端居中（~480px 宽）→ 平板端压缩（~320px）→ 移动端收缩为放大镜图标，点击后展开为全宽覆盖层。
- **标签页网格布局：** 5/6 列 → 4 列 → 3 列 → 2 列 → 1 列，分别在 1920、1024、768 和 480px 处调整。移动端栏间距从 8px 缩减至 6px。
- **首页功能行：** 桌面端左右交替 2 列 → 平板端图文垂直堆叠，文字位于图片上方 → 移动端单列布局，图片全屏覆盖。
- **弹窗：** 桌面端居中，宽度约为 ~480px 的卡片 → 移动端全宽面板，顶部仅圆角 `{rounded.lg}`，底部固定 CTA。
- **板块内边距：** 桌面端 `{spacing.section}`（64px）→ 平板端 48px → 移动端 32px。
- **首屏标题：** `{typography.display-xl}` (70px) 在桌面端，按断点层级缩放 56px / 44px / 36px。
- **页脚：** 4及以上链接列 → 2及以上在平板端 → 移动端全展开accordion（每个标题变为点击展开行）。

### 图片行为
- 固定图片保持自然宽高比在所有断点下；列数变化，宽高比不变。
- 分类卡片缩略图在所有尺寸下保持 1:1。
- 首屏功能图片在移动端采用艺术化裁剪（4:5 横向 → 正方形），以便布局坍缩为单列时主体居中。
- 所有非关键图片在用户滚动进入下一行网格时延迟加载。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。提取其 YAML 配置并验证每个属性均能正确解析。
2. 直接引用组件名称和令牌（`{colors.primary}`, `{component.button-primary-pressed}`, `{rounded.md}`）—— 不作同义改写。
3. 编辑后运行 `npx @google/design.md lint DESIGN.md` — `broken-ref`、`contrast-ratio` 和 `orphaned-tokens` 警告自动标记问题。
4. 新增变体作为独立组件条目（`-pressed`, `-disabled`, `-focused`）—— 不将其嵌入正文内容中。
5. 正文默认使用 `{typography.body-md}`；强调时使用 `{typography.body-strong}`；`{typography.display-xl}` 严格保留用于首页首屏标题。
6. 保持 `{colors.primary}` 的稀缺性——每个折叠区域最多一个 Pinterest 红色 CTA（包含导航、首屏和功能卡片 CTA 一起计数）。
7. 在引入新组件时，需先确认是否能使用现有的 pin-card + 16px-radius + cream-surface 语义组合来表达，再考虑添加新 token。系统的强大之处在于几乎无需新增词汇。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- **移动端截图未捕获** — 响应式行为基于桌面证据和已知的断点堆栈，合成 Pinterest 的移动端已知模式（汉堡菜单、单列网格、首屏缩放）。
- **悬停状态未按系统政策记录**。
- **Pin 详情特写（单个 Pin 叠加）** 未包含在捕获集合中 — 产品内的 Pin 详情视图（含评论、相关 Pin、保存画板选择器）可能引入此处未记录的组件。
- **已认证界面**（登录后主页、画板页面、个人主页）未包含在捕获页面中 — 捕获的界面仅包含未登录状态下的营销与搜索体验。
- **Pinterest 移动端应用界面** 未在本系统中记录 — 这是仅限网页端的界面。
- **表单验证状态**（成功/错误提示信息）未被记录；仅捕获了聚焦状态的字段。

## 设计词元原值

```yaml
---
version: alpha
name: Pinterest-design-analysis
description: |
  A photography-first discovery system organized around the Pinterest Red CTA, the masonry pin grid, and a soft warm-cream chrome that gets out of the imagery's way. The home page is a content-discovery tool wearing the chrome of a magazine publisher: 70px display headlines, friendly Pin Sans typography, fully-rounded pill buttons (16px) on a cream-tinted neutral palette, and a sticky red "Sign up" CTA that anchors every viewport. Pin imagery is the system's load-bearing visual element — square, portrait, and landscape pins tile in a column-based masonry grid where each tile is a fully-rounded 16px-radius card, separated by tight 8px gutters. The chrome is otherwise quiet: warm grays, true whites, and a single saturated red — no decorative gradients, no atmospheric backgrounds, no shadows beyond a soft modal scrim.

colors:
  primary: "#e60023"
  on-primary: "#ffffff"
  primary-pressed: "#cc001f"
  ink: "#000000"
  ink-soft: "#211922"
  body: "#33332e"
  charcoal: "#262622"
  mute: "#62625b"
  ash: "#91918c"
  stone: "#c8c8c1"
  hairline: "#dadad3"
  hairline-soft: "#e5e5e0"
  on-secondary: "#000000"
  secondary-bg: "#e5e5e0"
  secondary-pressed: "#c8c8c1"
  canvas: "#ffffff"
  surface-soft: "#fbfbf9"
  surface-card: "#f6f6f3"
  surface-elevated: "#ffffff"
  on-dark: "#ffffff"
  on-dark-mute: "rgba(255,255,255,0.7)"
  surface-dark: "#262622"
  focus-outer: "#435ee5"
  focus-inner: "#ffffff"
  accent-pressed-blue: "#617bff"
  accent-purple: "#7e238b"
  accent-purple-deep: "#6845ab"
  success-deep: "#103c25"
  success-pale: "#c7f0da"
  error: "#9e0a0a"
  error-deep: "#cc001f"

typography:
  display-xl:
    fontFamily: Pin Sans
    fontSize: 70px
    fontWeight: 600
    lineHeight: 1.1
    letterSpacing: -1.2px
  display-lg:
    fontFamily: Pin Sans
    fontSize: 44px
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: -0.8px
  heading-xl:
    fontFamily: Pin Sans
    fontSize: 28px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: -1.2px
  heading-lg:
    fontFamily: Pin Sans
    fontSize: 22px
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: 0
  heading-md:
    fontFamily: Pin Sans
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: 0
  body-md:
    fontFamily: Pin Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  body-strong:
    fontFamily: Pin Sans
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  body-sm:
    fontFamily: Pin Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  body-sm-strong:
    fontFamily: Pin Sans
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.4
    letterSpacing: 0
  caption-md:
    fontFamily: Pin Sans
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0
  caption-sm:
    fontFamily: Pin Sans
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  link-md:
    fontFamily: Pin Sans
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  button-md:
    fontFamily: Pin Sans
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1
    letterSpacing: 0
  button-sm:
    fontFamily: Pin Sans
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1
    letterSpacing: 0

rounded:
  none: 0px
  sm: 8px
  md: 16px
  lg: 32px
  full: 9999px

spacing:
  xxs: 4px
  xs: 6px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  xxl: 32px
  section: 64px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 6px 14px
    height: 40px
  button-primary-pressed:
    backgroundColor: "{colors.primary-pressed}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
  button-secondary:
    backgroundColor: "{colors.secondary-bg}"
    textColor: "{colors.on-secondary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 6px 14px
    height: 40px
  button-secondary-pressed:
    backgroundColor: "{colors.secondary-pressed}"
    textColor: "{colors.on-secondary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
  button-tertiary:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
  button-icon-circular:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    size: 40px
  button-pill-on-image:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 8px 14px
  button-disabled:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ash}"
    rounded: "{rounded.md}"
  search-bar:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.full}"
    padding: 11px 15px
    height: 48px
  search-bar-focused:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 11px 15px
    height: 44px
  text-input-focused:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
  pin-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: 0px
  pin-card-large:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
    padding: 0px
  pin-overlay-pill:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-sm}"
    rounded: "{rounded.full}"
    padding: 6px 12px
  filter-chip:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 8px 16px
  filter-chip-active:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
  category-tile:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-strong}"
    rounded: "{rounded.md}"
    padding: 16px
  feature-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.heading-xl}"
    rounded: "{rounded.md}"
    padding: 32px
  feature-card-soft:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.heading-xl}"
    rounded: "{rounded.md}"
    padding: 32px
  modal-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  hero-cta-strip:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.heading-xl}"
    rounded: "{rounded.none}"
    padding: 48px 32px
  primary-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-strong}"
    rounded: "{rounded.none}"
    height: 64px
  footer-section:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.mute}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"
    padding: 32px 24px
  link-inline:
    textColor: "{colors.ink-soft}"
    typography: "{typography.link-md}"
---
```
