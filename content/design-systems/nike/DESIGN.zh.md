# Nike · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　让通栏运动照片承接重黑标题。选择尺码时保持白底、清晰边框和大点击区域。

Nike 的商业系统基于一个单一、近乎暴力简单的理念：摄影说话，金属质感不发声。每一页都像体育专题杂志——巨大的全大写 Futura 字体标题 (`{typography.display-campaign}`) 被直接烧入全屏广告图像中，其余所有元素（导航栏、筛选器、按钮、卡片、页脚）均简化为中性字体与胶囊形几何结构，置于 `{colors.canvas}` 和 `{colors.soft-cloud}` 上。没有装饰性渐变，没有柔和阴影的怀旧感，也没有用于“氛围”的强调色——系统将所有色彩能量都保留给产品摄影，以及那些真正需要传递信号的少数时刻（促销价 `{colors.sale}`、成功状态 `{colors.success}`、色样点）。

所得布局呈现出实体感——广告主视觉、产品网格、运动板块、页脚——如同印刷目录般层层堆叠，而非像典型的 SaaS 登录页那样动态呈现。密度很高但从未拥挤，因为系统依赖三种坚定不移的设计手段：在 `{colors.soft-cloud}` 上采用正方形或近正方形 1:1 的产品图像，每个可操作区域都以胶囊形黑色 CTA (`{rounded.full}`) 固定锚点，以及严格的 8px 基础间距系统，确保卡片与筛选器在 PLP、PDP 和专题页面中始终保持数学对齐。

在`/men`的越野跑商品页、Zegama 详情页`/membership`、乔丹高尔夫页面中，相同的铬色以完全一致的比例呈现——仅摄影与文案发生变化。这是系统的核心特征：影像中拥有最大程度的编辑表达，其余所有部分则保持最大程度的机械克制。

**关键特性：**
- 新闻专题活动首屏主视觉，`{typography.display-campaign}`（Nike Futura ND，96px，行高 0.9，大写）直接烧入全屏摄影画面
- 纯黑/白/单灰色 UI 色板：`{colors.ink}`、`{colors.canvas}` 和 `{colors.soft-cloud}` 占 chrome 表面面积的约 95%
- 全场景采用胶囊形几何结构：所有 CTA、搜索框、筛选标签和徽章均使用`{rounded.lg}`（30px）或`{rounded.md}`（24px）——系统中不存在任何尖角按钮
- 产品卡片无圆角、无阴影，直接置于`{colors.soft-cloud}`色块背景上——照片本身即为卡片
- 双色调 CTA 层级：`{component.button-primary}`（黑色置于任何浅色背景）对比`{component.button-secondary}`（`{colors.soft-cloud}`置于任何亮色背景）——同一界面中绝不同时出现两种状态
- 8px间距系统，以`{spacing.section}`（48px）为节律单元，在 PLP、PDP 以及编辑页中实现垂直空间的统一呼吸感
- 销售信号是零售 chrome 中唯一出现非中性色的地方：`{colors.sale}` 价格 + 原价划掉，无徽章背景

## 配色

> **中文导读**　先看主色 `#111111`，再对照以下色值在背景、文字和操作中的分工。`primary`（#111111）、`on-primary`（#ffffff）、`canvas`（#ffffff）、`soft-cloud`（#f5f5f5）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#111111` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `canvas` | `#ffffff` | `画布` |
| `soft-cloud` | `#f5f5f5` | `专用色，参照下文` |
| `ink` | `#111111` | `文字与图形` |
| `charcoal` | `#39393b` | `专用色，参照下文` |
| `ash` | `#4b4b4d` | `专用色，参照下文` |
| `mute` | `#707072` | `专用色，参照下文` |
| `stone` | `#9e9ea0` | `专用色，参照下文` |
| `hairline` | `#cacacb` | `细边线` |
| `hairline-soft` | `#e5e5e5` | `细边线` |
| `sale` | `#d30005` | `专用色，参照下文` |
| `sale-deep` | `#780700` | `专用色，参照下文` |
| `success` | `#007d48` | `成功` |
| `success-bright` | `#1eaa52` | `成功` |
| `info` | `#1151ff` | `专用色，参照下文` |
| `info-deep` | `#0034e3` | `专用色，参照下文` |
| `accent-pink` | `#ed1aa0` | `强调` |
| `accent-pink-soft` | `#ffb0dd` | `强调` |
| `accent-purple-soft` | `#beaffd` | `强调` |
| `accent-purple-pale` | `#d6d1ff` | `强调` |
| `accent-teal` | `#0a7281` | `强调` |
| `accent-pink-deep` | `#4c012d` | `强调` |

> **来源页面：** `/men`（主），`/w/mens-acg-trail-running-shoes-…`，`/t/acg-zegama-…`，`/membership`，`/w/jordan-golf-…`。铬色调在所有五个页面中完全一致——仅摄影部分有差异。

### 品牌与强调色
- **耐克黑**（`{colors.ink}` — `#111111`）：品牌的唯一“颜色”。它是主操作按钮、色样圆点、活动过滤器芯片、活动叠加层、标题颜色以及正文文字。当耐克想要表达任何立场时，都会选择黑色。
- **纯白**（`{colors.on-primary}`，`{colors.canvas}` — `#ffffff`）：与黑色同等重要。承载所有页面背景、页面内的主操作按钮，以及在 `{colors.ink}` 表面的反色文字。

### 界面底色
- **软云**（`{colors.soft-cloud}` — `#f5f5f5`）：整个系统中使用频率最高的非白色表面。产品卡片图像背景、搜索胶囊、次级操作按钮、工具栏、运动类别的色样方块。它是每张产品照片场景中的“颜色”。
- **细线**（`{colors.hairline}` — `#cacacb`）：1px 用于过滤行之间、页脚列之间以及产品详情页披露行之间的分隔线。
- **细线软**（`{colors.hairline-soft}` — `#e5e5e5`）：在固定栏和标签条内嵌的 1px 阴影，是系统中唯一使用的“阴影”。

### 文字
- **墨色** (`{colors.ink}` — `#111111`): 在浅色背景上的主要文字 — 标题、产品名称、价格、导航。
- **炭黑** (`{colors.charcoal}` — `#39393b`): 在墨色过重时稍作柔和的正文文字。
- **灰** (`{colors.ash}` — `#4b4b4d`): 在深色背景上禁用的次要边框及极低优先级的辅助文本。
- **中性** (`{colors.mute}` — `#707072`): 产品类别副标题（“男款越野跑鞋”）、页脚链接文字、次要元数据。
- **石色** (`{colors.stone}` — `#9e9ea0`): 在深色背景上的反色次要文字及最低优先级的辅助文本。

### 语义色
- **促销** (`{colors.sale}` — `#d30005`): 促销价格颜色及“% off”文案 — 整个零售界面中唯一的红色。
- **促销深色** (`{colors.sale-deep}` — `#780700`): 促销价格悬停/点击状态及深色模式下的促销锚点。
- **成功** (`{colors.success}` — `#007d48`): 确认消息、有货标识、资格勾选。
- **成功亮色** (`{colors.success-bright}` — `#1eaa52`): 在深色背景上的反色成功状态。
- **信息** (`{colors.info}` — `#1151ff`): 成员体验提示中信息类链接/徽章的强调色。
- **信息深色** (`{colors.info-deep}` — `#0034e3`): 信息强调色的按下状态。

### 类别强调色（运动 / 收藏标签）
这些颜色仅偶尔出现——几乎 出现在小芯片背景、色块点或编辑类模块的分类插图中。它们从不用于文字或主操作按钮的颜色。
- **强调粉** (`{colors.accent-pink}` — `#ed1aa0`): SKIMS / 女装系列的场景时刻。
- **柔和强调粉** (`{colors.accent-pink-soft}` — `#ffb0dd`): 会员体验模块中的柔色填充。
- **柔和紫** (`{colors.accent-purple-soft}` — `#beaffd`): 编辑类色块点，柔和的分类芯片。
- **浅紫** (`{colors.accent-purple-pale}` — `#d6d1ff`): 最浅的柔色模块填充。
- **青色强调** (`{colors.accent-teal}` — `#0a7281`): 户外 / ACG 编辑类内容中的标题配色。
- **深粉强调** (`{colors.accent-pink-deep}` — `#4c012d`): 最深的编辑类叠加色，用于 heritage / Jordan 模块的晕染效果。

## 字体排版

> **中文导读**　标题样张使用 `Nike Futura ND`，字号 `96px`，字重 `500`，行高 `0.9`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-campaign` | `Nike Futura ND` | `96px` | `500` | `0.9` | `0` |
| `heading-xl` | `Helvetica Now Display Medium` | `32px` | `500` | `1.2` | `0` |
| `heading-lg` | `Helvetica Now Display Medium` | `24px` | `500` | `1.2` | `0` |
| `heading-md` | `Helvetica Now Display Medium` | `16px` | `500` | `1.75` | `0` |
| `body-md` | `Helvetica Now Text` | `16px` | `400` | `1.5` | `0` |
| `body-strong` | `Helvetica Now Text Medium` | `16px` | `500` | `1.5` | `0` |
| `button-lg` | `Helvetica Now Display Medium` | `24px` | `500` | `1.2` | `0` |
| `button-md` | `Helvetica Now Text Medium` | `16px` | `500` | `1.5` | `0` |
| `button-sm` | `Helvetica Now Text Medium` | `14px` | `500` | `1.5` | `0` |
| `link-md` | `Helvetica Now Text` | `16px` | `500` | `1.75` | `0` |
| `caption-md` | `Helvetica Now Text Medium` | `14px` | `500` | `1.5` | `0` |
| `caption-sm` | `Helvetica Now Text Medium` | `12px` | `500` | `1.5` | `0` |
| `utility-xs` | `Helvetica Neue` | `9px` | `500` | `1.75` | `0` |

### 字体族
- **Nike Futura ND**（仅限宣传活动）——专有几何无衬线字体，用于将大型大写标题直接烧入宣传主视觉摄影中。降级为 Helvetica Now Text Medium → Helvetica → Arial。
- **Helvetica Now Display Medium**（标题 16–32px）——针对显示尺寸优化的现代 Helvetica 字体切片，承载所有章节标题、产品详情页产品名称及对话标题。
- **Helvetica Now Text Medium**（UI 12–16px）——按钮、副标题、色块标签、徽章文字。系统的 UI 核心组件。
- **Helvetica Now Text**（正文和链接）—— 长段落正文及带下划线的内联链接。
- **Neue Frutiger Arabic** — 阿拉伯语地区在 `{typography.heading-lg}` 和标题字号下的 RTL 配对。
- **Helvetica Neue 9px** — 法律免责声明行仅使用 (`{typography.utility-xs}`)。

当系统中无专有 Nike 字体时：搭配 **Inter**（正文 chrome 使用 Display 700，按钮使用 Display 500）与 **Bebas Neue** 或 **Anton** 在 96px/0.9 行高处用于活动主标题层级。在替代字体上略微收紧字间距 (-0.5%)，以模拟 Futura ND 的视觉字重。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-campaign}` | 96px | 500 | 0.9 | 0 | 主视觉摄影中嵌入的编辑活动主标题（大写） |
| `{typography.heading-xl}` | 32px | 500 | 1.2 | 0 | 标题行 — “FEATURED FOOTWEAR”，“LATEST IN CLOTHING”，产品详情页产品标题块 |
| `{typography.heading-lg}` | 24px | 500 | 1.2 | 0 | 子栏目/会员权益卡片标题，大型 CTA 标签，产品详情页价格 |
| `{typography.heading-md}` | 16px | 500 | 1.75 | 0 | 卡片标题，FAQ 行标签，筛选组标题 |
| `{typography.body-md}` | 16px | 400 | 1.5 | 0 | 正文内容，搜索胶囊占位符，产品描述 |
| `{typography.body-strong}` | 16px | 500 | 1.5 | 0 | 产品卡片名称，筛选行标签，主导航链接 |
| `{typography.button-lg}` | 24px | 500 | 1.2 | 0 | 首屏主视觉区块内的按压字母活动 CTA |
| `{typography.button-md}` | 16px | 500 | 1.5 | 0 | 系统中标准的胶囊形 CTA |
| `{typography.button-sm}` | 14px | 500 | 1.5 | 0 | 紧凑型胶囊 CTA，徽章标签，地理选择器按钮 |
| `{typography.link-md}` | 16px | 500 | 1.75 | 0 | 下划线内联链接，“查看产品详情” |
| `{typography.caption-md}` | 14px | 500 | 1.5 | 0 | 产品副标题（“男款越野跑鞋”），筛选数量，页脚链接 |
| `{typography.caption-sm}` | 12px | 500 | 1.5 | 0 | 筛选标签文字，徽章文本，颜色数量 |
| `{typography.utility-xs}` | 9px | 500 | 1.75 | 0 | 最底部的法律版权/细小印刷行 |

### 排版原则
系统采用极端的字型对比：专为编辑活动时刻保留一个 96px 大写显示层级，其余内容则由安静的 12–16px Helvetica Now Text/Medium 层级承载。几乎没有中间过渡——从 `{typography.heading-xl}` (32px) 直接跳转到 `{typography.body-strong}` (16px) 是有意为之，从而在每一页都形成“上方是广告牌，下方是目录”的视觉效果。字间距保持在 0（Futura ND 和 Helvetica Now 在大尺寸下均经过紧致光学匹配处理）。

### 关于字体替代方案
距离 Nike 显示层级最近的开源字体是 **Bebas Neue**（免费，几何风格紧凑）96px / 0.9 / 大写 / 500。对于 UI 文字，**Inter** 是最稳妥的替代方案——匹配字重 400/500，在按钮和标题尺寸下系统读感几乎完全一致。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（2px）、`xs`（4px）、`sm`（8px）、`md`（12px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `2px` |
| `xs` | `4px` |
| `sm` | `8px` |
| `md` | `12px` |
| `lg` | `18px` |
| `xl` | `24px` |
| `xxl` | `30px` |
| `section` | `48px` |

### 间距系统
- **基础单位：** 8px
- **令牌（前置内容）：** `{spacing.xxs}` (2px) · `{spacing.xs}` (4px) · `{spacing.sm}` (8px) · `{spacing.md}` (12px) · `{spacing.lg}` (18px) · `{spacing.xl}` (24px) · `{spacing.xxl}` (30px) · `{spacing.section}` (48px+)
- **通用节奏：** 集合中每一页内容区块之间的垂直间距均使用 `{spacing.section}` (48px)，即从活动主视觉 → 趋势行 → 推荐行 → 按运动分类 → 最新服饰 → 底部栏。PLP 卡片网格使用 `{spacing.sm}` (8px) 的栏间距。PDP 的披露行垂直间距为 `{spacing.xl}` (24px)。
- **卡片内部间距：** 产品卡片使用 0px 的内部间距——图片为全屏填充；元数据行位于其下方，名称、副标题与价格之间间距为 `{spacing.sm}` (8px)。

### 网格与容器
- **最大宽度：** ~1440px 的内容区域，边缘栏间距随视口扩展至 ~80px 在 1920px 时（系统允许超宽视口自然扩展，而非强行拉伸）。
- **列式布局：** PLP 列表在桌面端使用 3 列，缩放到 2 列在 1023px，再缩放到 1 列在 599px。男装家居 `/men` 混合了 2 列的活动主视觉行、3 或 4 列的“现在热卖”行、一个横向滚动的“按运动类型浏览”栏，以及 4 列的“最新服饰”缩略图网格。
- **筛选侧边栏：** 在桌面端 PLP 页面使用固定宽度的左侧栏 220px，在窄屏下收缩为一个 `Hide Filters` 切换按钮。

### 空白空间设计哲学
空白空间是用于分隔，而非用于呼吸。各部分在垂直方向上直接相邻，以 `{spacing.section}` 的节奏排列，产品图片在网格内边缘对齐排列——产品图片本身没有额外的内边距。图片的“空间感”来自 `{colors.soft-cloud}` 背景，而非布局边距。标题不会在上方留有装饰性空白；它们直接位于板块分隔线之下。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 — 平面 | 无阴影，无边框 | 适用于卡片、按钮、板块的默认样式——为主流设计 |
| 1 — 薄边线 | 1px 实线 `{colors.hairline}` | 过滤行分隔线、页脚列边框、产品详情页披露行分隔线 |
| 2 — 内嵌底边线 | `box-shadow: inset 0 -1px 0 {colors.hairline-soft}` | 固定工具栏或子导航栏底部边缘、标签栏底边线 |

系统在零售铬合金材质中完全没有深度阴影层级。卡片不会在页面上产生抬升效果。唯一的深度提示是粘性条上的 1px 内嵌细线，以及全幅摄影与 `{colors.soft-cloud}` 产品背景之间的对比。

### 装饰性深度
Nike 系统中的深度完全来自摄影，而非 CSS 效果：
- **专题活动卡片** 通过电影级视角营造深度——例如 trail 上的跑者、庭院中的模特——并在图像上叠加白色或 `{colors.ink}` 的 Futura 字体标题。
- **产品卡片摄影** 采用平铺 `{colors.soft-cloud}` 拍摄，以消除任何背景深度，因此页面上唯一具有形态的是产品本身。
- **首页运动类别卡片** 采用全幅电影级摄影，底部左角设置一个小型 `{component.button-outline-on-image}` 胶囊按钮，形成画面氛围中一个清晰的白色胶囊对比。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`sm`（18px）、`md`（24px）、`lg`（30px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `sm` | `18px` |
| `md` | `24px` |
| `lg` | `30px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 卡片、专题活动卡片、产品图像、导航、页脚——系统中的每一个容器 |
| `{rounded.sm}` | 18px | 成员权益组合中头像/图标容器 |
| `{rounded.md}` | 24px | 搜索胶囊、搜索提交按钮、筛选输入框 |
| `{rounded.lg}` | 30px | 每个 CTA 胶囊按钮——主按钮、次级按钮、图片上的按钮、筛选标签、地理选择器、“通知我” |
| `{rounded.full}` | 9999px | 颜色样本圆点和圆形图标按钮（返回、分享、收藏、轮播滑块） |

### 摄影几何
- **产品卡片：** 一致的 1:1 正方形或近正方形（~4:5 横向产品裁剪），在卡片内全屏显示，无内边距，置于 `{colors.soft-cloud}` 背景上。
- **专题活动首屏：** ~16:9 或更宽的电影式裁剪，内容最大宽度全屏覆盖，Futura 显示标题烧入左下角或左上角三分之一处。
- **运动类目栏：** 4:5 横向全屏缩略图，底部左角固定一个小型 CTA 胶囊按钮。
- **产品详情页主图：** 正方形主图，左侧配垂直缩略图栏（~5–7 缩略图堆叠在小尺寸下），实现无需离开页面即可快速浏览颜色与角度。
- **头像/分类图标卡片：** 中心位置的插画图标，尺寸为 ~80–96px，置于 `{colors.canvas}` 上，下方带有 `{typography.caption-md}` 标签。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“搭配鞋码与配色”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 16px 32px · 高度 48px` |
| `button-primary-active` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.full}` |
| `button-secondary` | `背景色 {colors.soft-cloud} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 16px 32px · 高度 48px` |
| `button-outline-on-image` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 12px 24px` |
| `button-icon-circular` | `背景色 {colors.soft-cloud} · 文字色 {colors.ink} · 圆角 {rounded.full} · size 40px` |
| `search-pill` | `背景色 {colors.soft-cloud} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 8px 16px · 高度 40px` |
| `search-pill-focused` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.md}` |
| `filter-chip` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 8px 16px` |
| `filter-chip-active` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.full}` |
| `badge-promo` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.caption-sm} · 圆角 {rounded.full} · 内边距 4px 12px` |
| `badge-sale-text` | `文字色 {colors.sale} · 排版 {typography.caption-md}` |
| `product-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-strong} · 圆角 {rounded.none} · 内边距 0px` |
| `product-card-image` | `背景色 {colors.soft-cloud} · 圆角 {rounded.none}` |
| `swatch-dot` | `背景色 {colors.ink} · 圆角 {rounded.full} · size 12px` |
| `swatch-dot-active` | `背景色 {colors.ink} · 圆角 {rounded.full} · size 12px` |
| `campaign-tile` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.display-campaign} · 圆角 {rounded.none}` |
| `category-icon-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.caption-md} · 圆角 {rounded.none}` |
| `member-benefit-card` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.heading-lg} · 圆角 {rounded.none}` |
| `faq-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.heading-md} · 圆角 {rounded.none} · 内边距 24px 0px` |
| `pdp-disclosure-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-strong} · 圆角 {rounded.none} · 内边距 24px 0px` |
| `utility-bar` | `背景色 {colors.soft-cloud} · 文字色 {colors.ink} · 排版 {typography.caption-sm} · 圆角 {rounded.none} · 高度 36px` |
| `primary-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-strong} · 圆角 {rounded.none} · 高度 56px` |
| `filter-sidebar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-strong} · 圆角 {rounded.none}` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.mute} · 排版 {typography.caption-md} · 圆角 {rounded.none}` |

> **根据系统政策，未记录悬停状态。** 每个规范仅包含默认态和激活/按下态；变体以独立的 `components:` 条目存在于前言部分。

### 按钮

**`button-primary`** — Nike 的通用 CTA
- 背景 `{colors.ink}`，文字 `{colors.on-primary}`，字体 `{typography.button-md}`，内边距 `16px 32px`，高度 `{spacing.section}`（48px），圆角 `{rounded.lg}`（30px 胶囊形）。
- 用于系统中的每一个主要操作：「注册」、「通知我」、「购买」、「土耳其」地理确认、「购物」在运动板块上的覆盖层、「继续」。
- 被点击状态存在于 `button-primary-active` — 背景保持 `{colors.ink}`，而界面底色收缩至 `scale(0.5)`，间距为 `opacity: 0.5`（Nike 的标志性「点击坍缩」反馈，已跨所有五页统一提取）。

**`button-secondary`** — 在浅色背景上的柔和替代方案
- 背景 `{colors.soft-cloud}`，文字 `{colors.ink}`，字体 `{typography.button-md}`，内边距 `16px 32px`，圆角 `{rounded.lg}`。
- 当已有主要 CTA 时，作为低强调的替代方案使用，例如「美国」地理拒绝与黑色「土耳其」确认并列；轻色卡片上的「取消」或「了解更多」。

**`button-outline-on-image`** — 在摄影内容上的覆盖层 CTA
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.button-md}`，内边距 `12px 24px`，圆角 `{rounded.lg}`。
- 每个全屏运动分类和专题活动卡片底部左角的清晰白色胶囊形按钮。

**`button-icon-circular`** — 铬色图标控制
- 背景 `{colors.soft-cloud}` 或透明，图标 `{colors.ink}`，圆角 `{rounded.full}`，尺寸 40px。
- 用于返回箭头、轮播滑块（左/右）、收藏心形、分享，以及「隐藏筛选器」切换按钮。

**`filter-chip`** + **`filter-chip-active`**
- 默认：背景 `{colors.canvas}`，文字 `{colors.ink}`，1px 线宽 `{colors.hairline}`，字体 `{typography.button-md}`，圆角 `{rounded.lg}`，内边距 `8px 16px`。
- 激活状态：背景 `{colors.ink}`，文字 `{colors.on-primary}` —— 选择时芯片完全翻转。无中间状态。

### 输入与表单

**`search-pill`** + **`search-pill-focused`**
- 默认：背景 `{colors.soft-cloud}`，文字 `{colors.ink}`，字体 `{typography.body-md}`，圆角 `{rounded.md}`（24px），内边距 `8px 16px`，高度 `40px`。固定在主导航右侧，带有小放大镜图标。
- 聚焦状态：背景 `{colors.canvas}`，2px 实心边框 `{colors.ink}`，带有 12px 外层光环 `{colors.soft-cloud}`（系统唯一的“聚焦环”效果）。胶囊形状保持 `{rounded.md}`，使光环呈现柔和手套状，而非硬边轮廓。

### 卡片与容器

**`product-card`**
- 容器：背景 `{colors.canvas}`，圆角 `{rounded.none}`，内边距 0，无阴影。
- 图片区域：`{component.product-card-image}` —— 在 `{colors.soft-cloud}` 方形区域上全铺产品照片。
- 图片下方（按此顺序，`{spacing.sm}` 位于中间）：色样点行（3–6 个点，12px 圆形），如有促销标签则显示（`{component.badge-promo}` “新品上市”、“即将推出”、“回收材料”），产品名称 `{typography.body-strong}` `{colors.ink}`，类别副标题 `{typography.caption-md}` `{colors.mute}`，价格行。
- 价格行：原价 `{typography.body-strong}` `{colors.ink}`。若促销：折扣价 `{colors.sale}`，后跟划掉的原价 `{colors.mute}`，再跟“折扣”`{colors.sale}`。

**`campaign-tile`** —— 品牌标志性编辑单元
- 全屏摄影配 `{typography.display-campaign}` 标题烧入（大写，96px，行高 0.9）
- 标题颜色为 `{colors.canvas}` 或 `{colors.ink}` 中能与底层图像形成对比的那一种——非参数化；根据具体资产选择
- 一个位于瓷砖底部左角的`{component.button-outline-on-image}`胶囊形按钮承载行动号召。

**`category-icon-card`**
- 容器：背景`{colors.canvas}`，圆角`{rounded.none}`。
- 中心对齐的类别示意图（~80px）+ 标签`{typography.caption-md}` `{colors.ink}`，位于其正下方。用于“最新服饰”4–8-up图标条在`/men`中的展示。

**`member-benefit-card`**
- 一张全屏照片卡片置于深色背景上；底部左侧的文案区域包含`{typography.heading-lg}`标题`{colors.on-primary}`，下方是一个`{component.button-outline-on-image}`“探索”胶囊形按钮。
- 用于`/membership`“会员权益”3-up网格布局。

**`swatch-dot`** + **`swatch-dot-active`**
- 12px 圆形，圆角 `{rounded.full}`，默认状态下无边框。在每个产品卡片和PDP配色选择器中展示配色选项。
- 默认：填充产品配色的实际颜色（在运行时从产品图片中提取），1px 轻微的外环在 `{colors.hairline}`，白色/浅色配色以确保在 `{colors.canvas}` 上仍可辨识。
- 激活状态：填充与激活状态相同，带有 2px `{colors.ink}` 外环和 2px 白色内部间隙，形成耐克标志性的同心环“已选择”状态。默认与激活状态尺寸无变化。

**`badge-promo`**
- 背景 `{colors.canvas}`，带有 1px 发丝线 `{colors.hairline}`，文字 `{colors.ink}`，字体 `{typography.caption-sm}`，圆角 `{rounded.lg}`，内边距 `4px 12px`。
- 位于产品图片上方左上角，文案如“刚刚到货”、“即将上线”、“回收材料”、“会员专属”。

**`badge-sale-text`**
- 行内价格行文字使用 `{colors.sale}`，无背景——系统中唯一没有容器的“标签”。

### 导航

**`utility-bar`** — 主工具条
- 背景 `{colors.soft-cloud}`，文字 `{colors.ink}`，字体 `{typography.caption-sm}`，高度约 36px，圆角 `{rounded.none}`。
- 右对齐组： “查找门店 · 帮助 · 加入我们 · 登录”。始终存在，永不折叠。

**`primary-nav`** — 主导航
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，导航链接字体 `{typography.body-strong}`，高度 56–64px，圆角 `{rounded.none}`。
- 布局：左侧 Nike 标志（32×32），居中导航行（“新品推荐 · 男装 · 女装 · 儿童 · Jordan · Nike SKIMS · 运动”），右侧组（搜索胶囊按钮、收藏心形图标、购物袋图标）。
- 当前选中部分获得 2px 底部下划线，颜色为 `{colors.ink}` —— 无背景填充。

**子导航条**（产品列表页）——位于主导航下方，包含面包屑 + 排序 + 隐藏筛选控件。
- 同样的 `{colors.canvas}` 背景，底部添加 1px 内嵌边线，柔和过渡。
- 左侧：面包屑以 `{typography.caption-md}` `{colors.mute}` 显示，用“ / ”分隔。
- 右侧：“隐藏筛选器”切换按钮 + “按：…排序”下拉菜单 — 两者均在 `{typography.button-md}` 中，并带有箭头图标。

**顶部导航（移动端）**
- 左侧为汉堡菜单图标，中央为 Nike 标志，右侧为搜索和购物袋图标。
- 在窄宽度下，搜索胶囊组件收缩为仅图标按钮；点击后展开一个全宽的覆盖层搜索胶囊，使用 `{rounded.md}`。
- 主导航折叠为一个全高度抽屉，从左侧滑入，导航行自上而下排列，每行之间使用 `{spacing.xl}` 垂直间距。

### 标志性组件

**`pdp-disclosure-row`** — 产品详情信息折叠面板行
- “查看产品详情”、“配送与退货”、“评论（n）”等行堆叠排列，每行之间使用 `{spacing.xl}` 垂直间距，并在每项下方添加 1px `{colors.hairline}` 分隔线。
- 标签 `{typography.body-strong}` `{colors.ink}` 左对齐；箭头图标 `{colors.ink}` 右对齐。

**`faq-row`** — `/membership` 常见问题（FAQ）折叠面板
- 与 `pdp-disclosure-row` 相同的模式，但标签字重为 `{typography.heading-md}`；每项下方使用 1px `{colors.hairline}` 分隔线。

**`filter-sidebar`** — 搜索结果页左侧栏
- 容器使用 `{colors.canvas}`，圆角为 `{rounded.none}`。
- 小节标题使用 `{typography.body-strong}` `{colors.ink}`，各组之间垂直间距为 `{spacing.lg}`（18px）。
- 激活的筛选器带有 1px 墨色下划线；括号内的计数使用 `{colors.mute}`。

**`footer`**
- 背景使用 `{colors.canvas}`，顶部添加一条单条 1px `{colors.hairline}` 分隔线。
- 四列：资源 / 帮助 / 公司 / 促销与折扣，每列包含列标题 `{typography.body-strong}` `{colors.ink}` 和链接列表 `{typography.caption-md}` `{colors.mute}`。
- 列下方：一条水平线，然后是一行细字体行，包含 `{typography.utility-xs}` `{colors.mute}`（版权信息、区域切换器、条款、隐私政策、供应链法案）。

## 设计建议与禁忌

> **中文导读**　应用到运动新品时，保持“重黑字通栏运动摄影”的视觉层次。用于研究文献前，先复核信息密度与主操作的可见性。

### 做
- 仅将 `{typography.display-campaign}` 用于编辑专题活动首屏视觉锁定 —— 严禁将 96px Futura 用于板块标题或产品标题。
- 每个视口仅使用 `{component.button-primary}`（`{colors.ink}` 胶囊形）作为唯一主操作按钮。最多搭配 `{component.button-secondary}`（`{colors.soft-cloud}` 胶囊形）作为柔和替代。
- 每个产品照片均需置于 `{colors.soft-cloud}` 上 —— 浅灰色是系统的“摄影棚”。
- 所有 CTA 均保持为胶囊形 `{rounded.lg}`（30px）。严禁引入方形或 `{rounded.sm}` 按钮。
- 仅在价格行使用 `{colors.sale}` —— 严禁用于背景、徽章或边框。
- 内容板块以 `{spacing.section}`（48px）的节奏堆叠，其间不得添加装饰性分隔线；摄影画面的溢出边缘即为分隔线。
- 将图像内 CTA 固定于左下角的 `{component.button-outline-on-image}`（白色胶囊形）—— 这是系统的通用“查看此图片”位置。

### 不做
- 不引入阴影或卡片层级。卡片平铺在页面上；唯一深度提示是粘性栏上的 1px 内嵌细线。
- 不得将任何类别强调色（`{colors.accent-pink}`、`{colors.accent-purple-soft}`、`{colors.accent-teal}`）用于主边框 —— 它们仅适用于色块点、柔和的瓷砖填充和编辑内容瞬间。
- 不要将 `{colors.ink}` 替换为类似 `{colors.charcoal}` 的近黑色灰色作为 CTA —— Nike 的主按钮是真正的 `#111111`。
- 不要在产品卡片内添加内边距。图片为全屏填充；元数据直接位于其下方，行间以 `{spacing.sm}`（8px）分隔。
- 不要在同一行中使用相同尺度的两个活动宣传图块 —— Nike 会交替使用一个全屏填充的编辑图块，以及一个 2-列或 4-列的产品/分类网格。
- 不要为除 `{typography.link-md}` 内联链接和当前主导航指示器外的任何元素添加下划线。按钮、标题和价格保持无下划线。
- 不要引入第三种按钮形状。仅限胶囊形或图标圆形 —— 这是按钮形状的全部词汇。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| ultrawide | 1920px+ | 内容最大宽度保持在约 1440px；两侧外边距扩展至约 80px |
| desktop-large | 1440px | 默认桌面布局 —— 3-列产品网格，4-列服装条，全主导航 |
| desktop | 1200px | 与大型布局相同，但外边距稍窄 |
| desktop-small | 1024px | 过滤侧边栏开始压缩；运动轨道显示约 3 个可见图块 |
| tablet | 1023–961px | 3-列 PLP 压缩为 2-列；“隐藏筛选”变为默认切换项 |
| 表板窄屏 | 960–640px | 主导航中心集群折叠为汉堡菜单；搜索胶囊变为仅图标 |
| 横向移动设备 | 639–600px | 2 及以上PLP收缩至 1 及以上；产品卡片变为全宽，图片与元数据堆叠显示 |
| 移动端 | 599–320px | 单列布局；活动卡片以全屏宽度呈现，使用较小的 Futura 字体大小（约 64px）|

### 触摸目标
所有交互元素符合 WCAG AAA 标准（44×44px 最低要求）。胶囊按钮（`{component.button-primary}`、`{component.button-secondary}`）高度为 48px，水平内边距为 32px。图标圆形按钮（`{component.button-icon-circular}`）高度为 40px —— Nike 的产品详情页轮播滑块和心愿单心形图标略低于 AAA 但高于 AA，位于 40×40，并配有触点区域扩展的内边距，使其可点击区域达到 48px 及以上。筛选标签胶囊按钮高度为 40px，内边距为 16px。

### 压缩策略
- **主导航：** 桌面中心集群 → 移动端通过左侧swoosh处的汉堡菜单触发折叠为抽屉
- **产品列表网格：** 3 列及以上 → 2 列及以上 → 1 列及以上，分别在 1023、599 及以下布局；移动端栏间距从 `{spacing.sm}` 缩减至 `{spacing.xs}`。
- **筛选侧边栏：** 220px固定显示 → “隐藏筛选”切换按钮 → 移动端弹出全屏筛选抽屉
- **运动轨道：** 桌面端水平滚动，显示约 5 个 → 移动端水平滚动，显示约 1.5 个（peek-next-card 模式）。
- **板块间距：** `{spacing.section}` 48px 桌面端 → 32px 平板端 → 24px 移动端，以保持小屏幕上的编排节奏紧凑。
- **编排活动标题：** 桌面端 96px → 平板端 64px → 移动端 48px，行高始终为 0.9，所有尺寸下保持一致。

### 图片行为
- 产品图片在所有断点处保持相同的 1:1 比例 — 图片缩放，比例不变。
- 编排活动卡片采用艺术构图裁剪：桌面端使用 16:9 宽的首屏主图，切换到移动端的 4:5 纵向图，以确保人物居中，标题仍保留足够的突出空间。
- 所有非关键产品图片在用户滚动进入下一行网格时延迟加载。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。从前端元数据中提取其 YAML 配置，验证每个属性均能正确解析。
2. 直接引用组件名称和变量（`{colors.ink}`, `{component.button-primary-active}`, `{rounded.lg}`）—— 不用用文字描述颜色或圆角。
3. 编辑后运行 `npx @google/design.md lint DESIGN.md` — `broken-ref`、`contrast-ratio` 和 `orphaned-tokens` 警告自动标记问题。
4. 添加新变体作为独立组件条目 (`-active`, `-disabled`, `-focused`) — 不要将其嵌套在正文内容中。Nike 的按压状态 (`scale(0.5) opacity 0.5`) 是有意设计的，必须作为独立条目存在，不能用悬停状态替代。
5. 正文默认使用 `{typography.body-md}`；产品名称和一级导航链接使用 `{typography.body-strong}`；`{typography.display-campaign}` 严格保留用于首屏活动视觉。
6. 每视口保持`{colors.ink}`个稀有性 — 若同一折叠区域内出现超过一个实心黑色胶囊或区块，则需中和其中一个至`{component.button-secondary}`或`{component.button-outline-on-image}`。
7. 在引入新组件时，需先确认是否能用现有的胶囊形 + 平面卡片 +  photography-on-`{colors.soft-cloud}` 词汇体系来表达，再添加新token。系统的强大之处在于几乎不需要新增词汇。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- **移动端截图未捕获** — 上述响应式行为基于桌面证据及从token中提取的断点列表，推导出Nike已知的移动端模式（汉堡菜单、1向上网格、标题缩小）。
- **悬停状态未由系统政策记录** — Nike的CSS使用`--pds-color-element-hover`和`--pds-color-text-hover` token，但这些内容未包含在此处。
- **对话框/模态框样式** 超出地理选择器和国家确认胶囊对的部分无法从捕获的界面中确认；购物车、愿望清单和登录弹窗未被记录。
- **表单字段样式** 用于结账、注册和地址表单的部分未出现在捕获的界面中——仅搜索胶囊被记录。
- **购物车和愿望清单** 图标状态变体（带填充数量徽章）在捕获页面中不可见。

## 设计词元原值

```yaml
---
version: alpha
name: Nike-design-analysis
description: |
  A photography-first commerce system built on extreme typographic contrast — towering uppercase Futura display lockups burned into editorial campaign imagery, sitting above a dense, neutral, near-monochrome retail chrome of pill-shaped black CTAs, gray search and tag pills, and tight 8px-grid product cards. The brand's voice is athletic, kinetic, and absolute: pure black, pure white, a single soft surface gray, and a deliberately small set of semantic accents (sale red, success green, restrained category tints) — every chromatic moment is reserved for editorial photography or pricing signal, never decorative chrome.

colors:
  primary: "#111111"
  on-primary: "#ffffff"
  canvas: "#ffffff"
  soft-cloud: "#f5f5f5"
  ink: "#111111"
  charcoal: "#39393b"
  ash: "#4b4b4d"
  mute: "#707072"
  stone: "#9e9ea0"
  hairline: "#cacacb"
  hairline-soft: "#e5e5e5"
  sale: "#d30005"
  sale-deep: "#780700"
  success: "#007d48"
  success-bright: "#1eaa52"
  info: "#1151ff"
  info-deep: "#0034e3"
  accent-pink: "#ed1aa0"
  accent-pink-soft: "#ffb0dd"
  accent-purple-soft: "#beaffd"
  accent-purple-pale: "#d6d1ff"
  accent-teal: "#0a7281"
  accent-pink-deep: "#4c012d"

typography:
  display-campaign:
    fontFamily: Nike Futura ND
    fontSize: 96px
    fontWeight: 500
    lineHeight: 0.9
    letterSpacing: 0
    textTransform: uppercase
  heading-xl:
    fontFamily: Helvetica Now Display Medium
    fontSize: 32px
    fontWeight: 500
    lineHeight: 1.2
    letterSpacing: 0
  heading-lg:
    fontFamily: Helvetica Now Display Medium
    fontSize: 24px
    fontWeight: 500
    lineHeight: 1.2
    letterSpacing: 0
  heading-md:
    fontFamily: Helvetica Now Display Medium
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.75
    letterSpacing: 0
  body-md:
    fontFamily: Helvetica Now Text
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-strong:
    fontFamily: Helvetica Now Text Medium
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0
  button-lg:
    fontFamily: Helvetica Now Display Medium
    fontSize: 24px
    fontWeight: 500
    lineHeight: 1.2
    letterSpacing: 0
  button-md:
    fontFamily: Helvetica Now Text Medium
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0
  button-sm:
    fontFamily: Helvetica Now Text Medium
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0
  link-md:
    fontFamily: Helvetica Now Text
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.75
    letterSpacing: 0
    textDecoration: underline
  caption-md:
    fontFamily: Helvetica Now Text Medium
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0
  caption-sm:
    fontFamily: Helvetica Now Text Medium
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0
  utility-xs:
    fontFamily: Helvetica Neue
    fontSize: 9px
    fontWeight: 500
    lineHeight: 1.75
    letterSpacing: 0

rounded:
  none: 0px
  sm: 18px
  md: 24px
  lg: 30px
  full: 9999px

spacing:
  xxs: 2px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 18px
  xl: 24px
  xxl: 30px
  section: 48px

components:
  button-primary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 16px 32px
    height: 48px
  button-primary-active:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
  button-secondary:
    backgroundColor: "{colors.soft-cloud}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 16px 32px
    height: 48px
  button-outline-on-image:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 12px 24px
  button-icon-circular:
    backgroundColor: "{colors.soft-cloud}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    size: 40px
  search-pill:
    backgroundColor: "{colors.soft-cloud}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 8px 16px
    height: 40px
  search-pill-focused:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
  filter-chip:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 8px 16px
  filter-chip-active:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
  badge-promo:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.caption-sm}"
    rounded: "{rounded.full}"
    padding: 4px 12px
  badge-sale-text:
    textColor: "{colors.sale}"
    typography: "{typography.caption-md}"
  product-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-strong}"
    rounded: "{rounded.none}"
    padding: 0px
  product-card-image:
    backgroundColor: "{colors.soft-cloud}"
    rounded: "{rounded.none}"
  swatch-dot:
    backgroundColor: "{colors.ink}"
    rounded: "{rounded.full}"
    size: 12px
  swatch-dot-active:
    backgroundColor: "{colors.ink}"
    rounded: "{rounded.full}"
    size: 12px
  campaign-tile:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.display-campaign}"
    rounded: "{rounded.none}"
  category-icon-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.caption-md}"
    rounded: "{rounded.none}"
  member-benefit-card:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.heading-lg}"
    rounded: "{rounded.none}"
  faq-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.heading-md}"
    rounded: "{rounded.none}"
    padding: 24px 0px
  pdp-disclosure-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-strong}"
    rounded: "{rounded.none}"
    padding: 24px 0px
  utility-bar:
    backgroundColor: "{colors.soft-cloud}"
    textColor: "{colors.ink}"
    typography: "{typography.caption-sm}"
    rounded: "{rounded.none}"
    height: 36px
  primary-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-strong}"
    rounded: "{rounded.none}"
    height: 56px
  filter-sidebar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-strong}"
    rounded: "{rounded.none}"
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.mute}"
    typography: "{typography.caption-md}"
    rounded: "{rounded.none}"
---
```
