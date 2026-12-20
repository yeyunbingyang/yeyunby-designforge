# NerdWallet · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　云杉绿区分标题与关键数值。用水平对照条呈现预算比例，避免只凭颜色判断。

NerdWallet 是一个比较引擎披着编辑风格的外衣，设计体现了两者的结合。文章页面以宽幅 `{colors.primary}` 渐变带开启，包含白色标题、署名行以及一组信任徽标——这是品牌唯一发声的地方。该带以下部分降至 `{colors.canvas}` 和 `{colors.canvas-soft}`，其中密集的评分表格和产品卡片承担实际内容工作。这种过渡是刻意设计的：一个饱和的绿色矩形，接着是一份非常长且非常安静的文档。

色彩调性几乎为单色调。`{colors.primary}` 是一种深松绿，填满每一个按钮、每一个激活的标签和每一个评分星，其下方是一整套青色阶梯——`{colors.mint-50}`、`{colors.mint-100}`、`{colors.mint-200}`——用于填充区域面板、图标卡片和照片框。这些青色拥有巨大的表面积，远超任何强调色，正是这种设计让金融表格页面不会显得像普通表格。唯一超出绿色家族的色彩是 `{colors.link}` 用于内联链接，以及用于强调的青色系。

形状语言是惊喜。对于如此图文密集的消费类产品，边角几乎为方形：主按钮位于 `{rounded.xs}` —— 两个像素 —— 卡片的圆角也极少超过 `{rounded.lg}`。整体几乎无层级感；系统中唯一的阴影是一层非常宽且极淡的双层叠加。间距通过 `{colors.hairline}` 的线和青色填充来实现。整体视觉显得可靠且实用，而非柔软。

**关键特性：**
- 一种深绿色 `{colors.primary}` 填充所有页面类型中的所有操作和所有激活状态。
- 一个三阶青色阶梯（`{colors.mint-50}` → `{colors.mint-100}` → `{colors.mint-200}`）承载系统中最大的表面积。
- 按钮几乎为正方形，`{rounded.xs}`；即使在插画风格活泼的场景中，形状语言依然保持严谨。
- 几乎无阴影 — `{colors.hairline}` 规则与薄 mint 色调取代了层级效果。
- 新闻页遵循固定节奏：绿色渐变带 → 白色正文 → mint 强调内容 → 白色对比表格。
- 柠檬色系（`{colors.lime-hero}`、`{colors.lime-panel}`、`{colors.lime-accent}`）提供了绿色无法实现的强调效果，因为绿色已被用于控件。
- 标题使用纯 `{colors.ink}` 黑色，而非柔和的近黑色。

## 配色

> **中文导读**　先看主色 `#008254`，再对照以下色值在背景、文字和操作中的分工。`primary`（#008254）、`primary-deep`（#006642）、`forest`（#00482f）、`on-primary`（#ffffff）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#008254` | `主要操作` |
| `primary-deep` | `#006642` | `主要操作` |
| `forest` | `#00482f` | `专用色，参照下文` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `lime-hero` | `#9ae600` | `专用色，参照下文` |
| `lime-panel` | `#e8fdac` | `专用色，参照下文` |
| `lime-accent` | `#ddfa88` | `专用色，参照下文` |
| `lime-ribbon` | `#a8ea4c` | `专用色，参照下文` |
| `logo-lime` | `#8dc63f` | `专用色，参照下文` |
| `canvas` | `#ffffff` | `画布` |
| `canvas-soft` | `#f7f7f7` | `画布` |
| `mint-50` | `#effcf8` | `专用色，参照下文` |
| `mint-100` | `#e3faf2` | `专用色，参照下文` |
| `mint-200` | `#b7ecda` | `专用色，参照下文` |
| `hairline` | `#ebebec` | `细边线` |
| `hairline-strong` | `#d8d9da` | `细边线` |
| `ink` | `#000000` | `文字与图形` |
| `body` | `#3d4045` | `正文` |
| `muted` | `#64666a` | `次要信息` |
| `faint` | `#b1b3b5` | `专用色，参照下文` |
| `link` | `#005fb9` | `链接` |
| `info` | `#4b99e6` | `专用色，参照下文` |
| `error` | `#de2828` | `错误` |

来源页面：首页、高收益储蓄对比页、最佳信用卡页面。

### 品牌与强调色

- **松树**（`{colors.primary}` — #008254）：品牌色。它填充 `{button-primary}`、`{icon-circle-active}`、评分星标以及正文中的每一个绿色链接，并作为新闻首屏渐变的基础色。按像素体积计算，它是系统中使用最频繁的非中性色。
- **深松色** (`{colors.primary-deep}` — #006642): `{stat-block-dark}` 的填充色，位于青色专家提示框内的深色统计数据面板。
- **森林绿** (`{colors.forest}` — #00482f): 最深的绿色，用于首屏渐变最暗处以及密集的编辑内容铬色区域。
- **标志黄绿** (`{colors.logo-lime}` — #8dc63f): 字标中领饰部分的黄绿色，以小尺寸出现在每页，且仅此一处。
- **首屏青柠** (`{colors.lime-hero}` — #9ae600): 品牌名称在首屏主视觉标题中的鲜明青柠色 — 每页仅出现一次，一个词。
- **面板青柠** (`{colors.lime-panel}` — #e8fdac): `{expert-tip-panel}` 的填充色，以及 `{editorial-badge}` 文字在绿色条带上的颜色。
- **强调青柠** (`{colors.lime-accent}` — #ddfa88): 用于比较页面高亮标记的更明亮青柠色。
- **条形青柠** (`{colors.lime-ribbon}` — #a8ea4c): `{marquee-ribbon}` 渐变的青柠端 — 青柠系列唯一覆盖大面积的区域。

### 界面底色

- **画布** (`{colors.canvas}` — #ffffff): 页面、导航栏以及每个卡片的背景。
- **浅画布** (`{colors.canvas-soft}` — #f7f7f7): 长比较页面背后的页面色调，以及 `{button-secondary}` 的填充色。在储蓄页面中，其覆盖面积超过其他任何界面底色。
- **薄荷 50** (`{colors.mint-50}` — #effcf8): 最浅的色调，用于 `{section-panel-mint}` 和 `{icon-circle-inactive}`。
- **薄荷 100** (`{colors.mint-100}` — #e3faf2): 一级加深，用于 `{media-frame-mint}` 和 `{award-ribbon-pill}`。
- **薄荷 200** (`{colors.mint-200}` — #b7ecda): 最饱和的薄荷色，专用于小范围强调填充。
- **细线** (`{colors.hairline}` — #ebebec): 表格行之间及卡片内部的分隔线。
- **粗细线** (`{colors.hairline-strong}` — #d8d9da): `{product-card}` 和 `{button-outline}` 上可见的边框。

### 文字

- **墨色** (`{colors.ink}` — #000000): 所有标题和产品名称。纯黑色，不进行柔化。
- **正文** (`{colors.body}` — #3d4045): 正文内容和 `{spec-cell}` 标签。
- **灰度** (`{colors.muted}` — #64666a): 标题、披露线条和 `{eyebrow-label}`。
- **浅色** (`{colors.faint}` — #b1b3b5): 最安静的层级，用于弱化的重要元数据。

### 语义色

- **链接** (`{colors.link}` — #005fb9): 表格和卡片内的内联链接，始终加下划线。
- **信息** (`{colors.info}` — #4b99e6): 一种较浅的蓝色，用于辅助性信息标记。
- **错误** (`{colors.error}` — #de2828): 系统的验证与破坏性红色，专用于表单错误和删除操作。

## 字体排版

> **中文导读**　标题样张使用 `Gotham`，字号 `52px`，字重 `700`，行高 `1.15`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `Gotham` | `52px` | `700` | `1.15` | `0` |
| `display-lg` | `GothamDisplay` | `40px` | `700` | `1.2` | `0` |
| `heading-1` | `GothamDisplay` | `36px` | `700` | `1.2` | `0` |
| `heading-2` | `Gotham` | `28px` | `700` | `1.25` | `0` |
| `heading-3` | `GothamDisplay` | `20px` | `700` | `1.3` | `0` |
| `heading-4` | `Gotham` | `20px` | `500` | `1.3` | `0` |
| `stat-value` | `Gotham` | `24px` | `700` | `1.2` | `0` |
| `body-lg` | `Gotham` | `18px` | `300` | `1.5` | `0` |
| `body-md` | `Gotham` | `16px` | `300` | `1.5` | `0` |
| `body-sm` | `Gotham` | `14px` | `300` | `1.5` | `0` |
| `ui-label` | `Gotham` | `14px` | `700` | `1.2` | `0` |
| `ui-sm` | `Gotham` | `13px` | `500` | `1.3` | `0` |
| `caption` | `Gotham` | `12px` | `500` | `1.4` | `0` |
| `eyebrow` | `Gotham` | `12px` | `700` | `1.2` | `0` |
| `micro` | `Gotham` | `11px` | `500` | `1.4` | `0` |

### 字体族

**Gotham** 和 **GothamDisplay** 负责整个系统。Gotham 用于正文、UI标签、标题和最大的首页主标题；GothamDisplay —— 更紧凑的显示字体 —— 用于大多数编辑性标题，范围在 14 到 40px 之间。这种搭配是不寻常的，因为显示字体的使用尺寸小于文本字体的最大尺寸，因此两者在尺寸尺度的中间部分重叠，而非在某个尺寸边界处清晰分离。

字重范围广泛且实际使用：300 用于正文，500 和 600 用于界面文本，700 用于标题和标签，900 位于顶部可用。正文采用 300 字重对比 700 字重的标题，即使圆角非常紧凑，也赋予长篇评论页面轻盈的视觉感受。在长篇评论页面中，采用衬线字体 **Chronicle Display** 作为次要字体。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 52px | 700 | 1.15 | 0 | 首页主视觉标题 |
| `{typography.display-lg}` | 40px | 700 | 1.2 | 0 | 评论页面标题 |
| `{typography.heading-1}` | 36px | 700 | 1.2 | 0 | 栏目标题 |
| `{typography.heading-2}` | 28px | 700 | 1.25 | 0 | 子栏目标题 |
| `{typography.stat-value}` | 24px | 700 | 1.2 | 0 | 数据统计数值 |
| `{typography.heading-3}` | 20px | 700 | 1.3 | 0 | 卡片标题 |
| `{typography.heading-4}` | 20px | 500 | 1.3 | 0 | 浅色副标题 |
| `{typography.body-lg}` | 18px | 300 | 1.5 | 0 | 导语段落 |
| `{typography.body-md}` | 16px | 300 | 1.5 | 0 | 正文 |
| `{typography.body-sm}` | 14px | 300 | 1.5 | 0 | 表格内容、表头说明 |
| `{typography.ui-label}` | 14px | 700 | 1.2 | 0 | 按钮和导航标签 |
| `{typography.ui-sm}` | 13px | 500 | 1.3 | 0 | 密集界面文本 |
| `{typography.caption}` | 12px | 500 | 1.4 | 0 | 表单标签、披露信息 |
| `{typography.eyebrow}` | 12px | 700 | 1.2 | 0 | 大写栏目标签 |
| `{typography.micro}` | 11px | 500 | 1.4 | 0 | 信任徽章，细小字体说明 |

### 排版原则

字重对比是区分层级的主要手段。正文字重 300 与标题字重 700 差距明显，即使标题 20px 和导语 18px 字号相近，仍能看出层次。仅 `{typography.eyebrow}` 分区标签和按钮文字使用全大写，标题不用。

### 关于字体替代方案

Gotham 和 GothamDisplay 为授权字面。**Montserrat** 是 Gotham 最接近的广泛可用几何替代字体，尽管其宽度略大，在显示尺寸下需采用轻微负字距；**Proxima Nova** 或 **Jost** 在比例上更接近，若可用。正文文本保持 300 字重——降至 400 会削弱层级所依赖的字重对比。将编辑性衬线字体替换为 **Playfair Display** 或 **Source Serif 4**。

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
| `section` | `40px` |

### 间距系统

- **基础单位**：8px。
- **令牌**：`{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 20px · `{spacing.xl}` 24px · `{spacing.xxl}` 32px · `{spacing.section}` 40px。
- `{spacing.md}` 是通用控件内边距——`{button-primary}` 和 `{button-secondary}` 在所有方向上均采用平边 16px，这赋予按钮方形、粗壮的比例。
- `{button-outline}` 打破了这一模式，以 `8px 16px` 形式使其明显短于旁边填充的按钮。

### 网格与容器

内容在大致为 1200px 的容器内，位于 1280px 视口之中。首页采用 5 列的分类卡片网格，逐步减少为 4 列和 2 列。专题页面在首屏使用单列宽区域，随后是一个全宽的对比表格，包含五个语义列——机构、评分、头条评分、奖励和操作。信用卡页面的产品卡片为全宽块，垂直堆叠排列，每个卡片内部细分为三到四格的规格网格。

### 空白空间设计哲学

组件内部的空白空间紧凑，组件之间则较为宽松。表格行彼此紧密排列，仅以极细的间距分隔，但一个对比区块与下一个区块之间的间距则较大。mint 区域作为呼吸空间，仍承载内容——系统并未留空，而是插入浅色 `{colors.mint-50}` 条带，让内容密度自然降低。

### 响应式策略

#### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 小型移动设备 | < 425px | 单列；对比表格变为堆叠卡片；导航简化为Logo加菜单 |
| 移动设备 | 425–599px | 单列；规格网格合并为每行一格 |
| 大型移动设备 | 600–767px | 两列分类卡片；表格列开始减少 |
| 平板 | 768–1023px | 分类栏水平滚动；产品卡片保持其操作列 |
| 笔记本 | 1024–1279px | 全表格布局，栏间距收紧 |
| 台式机 | ≥ 1280px | 在容器宽度下实现全布局 |

#### 触摸目标

`{button-primary}` 和 `{button-secondary}` 在其扁平 `{spacing.md}` 内边距下能舒适地显示 44×44。`{button-outline}` 在 `8px 16px` 处接近最小值，需在触控宽度下扩展其点击区域。`{icon-circle-active}` 和 `{icon-circle-inactive}` 在分类栏中靠近 44px 显示。

#### 压缩策略

导航栏保留品牌标志、搜索框以及两个账户控件，尽可能延长其显示长度，优先移除分类链接。在对比页上的水平分类栏变为滚动条而非换行。对比表格是主要的响应式事件：在平板断点以下，每行重新排版为堆叠卡片，其中机构标志、评分和利率变为垂直字段，操作按钮变为全宽。`{expert-tip-panel}` 保持其青绿色填充，但将 `{stat-block-dark}` 移至文本下方而非并列显示。

#### 图片行为

机构标志以固定高度的灰度友好标志形式提供，且永不裁剪。编辑插图位于 `{media-frame-mint}` 中的 `{rounded.xxxl}` 处。产品艺术——信用卡正面——以固定的小长宽比在 `{product-card}` 内呈现，且永不全屏铺满。作者头像为圆形，尺寸为 `{rounded.full}`，以小重叠堆叠形式呈现。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 | 在 `{colors.canvas}` 上为平面 | 正文、表格行、标题 |
| 1 | 1px `{colors.hairline}` 线条 | 行分隔线、规格单元格分隔线 |
| 2 | 1px `{colors.hairline-strong}` 边框 | `{product-card}`、`{button-outline}`、`{accordion-row}` |
| 3 | `rgba(100,102,106,0.05) 0 4px 16px` 加上 `rgba(100,102,104,0.05) 0 16px 40px` | `{button-primary}` 以及少数浮动表面 |
| 4 | `oklab(0 0 0 / 0.04) 0 20px 25px -5px` 加上 `0 8px 10px -6px` | 叠加表面 |

该系统刻意保持平面化。所有阴影定义均位于 4–5% 透明度，且扩散范围非常宽广，因此呈现为一种微弱的沉淀感，而非抬升感。在金融数据页面上，这种效果表现为精准：没有浮动元素，一切皆被规则所界定。

### 装饰性深度

深度来自色彩块和插画，而非阴影。绿色首屏带是唯一饱和的平面；其下方的薄荷色阶梯在各部分之间形成浅层台阶。插画为扁平矢量——硬币堆叠、存钱罐、房屋——直接置于白色或薄荷色背景上，无投影阴影。唯一真正具有立体感的元素是 `{stat-block-dark}` 内部的箭头图案，其视觉效果如同一条折线从容器中延伸而出。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xxs`（1px）、`xs`（2px）、`sm`（4px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xxs` | `1px` |
| `xs` | `2px` |
| `sm` | `4px` |
| `md` | `6px` |
| `lg` | `8px` |
| `xl` | `10px` |
| `xxl` | `12px` |
| `xxxl` | `16px` |
| `tooltip` | `20px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | `{text-input}`, `{award-ribbon-pill}`, 表格边框 |
| `{rounded.xxs}` | 1px | 行内标记 |
| `{rounded.xs}` | 2px | `{button-primary}`, `{button-secondary}`, 搜索框 |
| `{rounded.sm}` | 4px | 小容器和行内块 |
| `{rounded.md}` | 6px | 应用商店徽章 |
| `{rounded.lg}` | 8px | `{product-card}`, `{button-outline}`, `{accordion-row}`, `{expert-tip-panel}`, `{stat-block-dark}` |
| `{rounded.xl}` | 10px | 标签和小文本段落 |
| `{rounded.xxl}` | 12px | `{category-tile}` |
| `{rounded.xxxl}` | 16px | `{section-panel-mint}`, `{media-frame-mint}` |
| `{rounded.tooltip}` | 20px | 提示框背景 |
| `{rounded.full}` | 9999px | 头像，`{icon-circle-active}`，`{icon-circle-inactive}` |

尺寸范围广泛，但使用频率集中在小型元素。控件位于 `{rounded.xs}`，卡片位于 `{rounded.lg}`，仅有装饰性表面——薄荷色面板和照片框——达到 `{rounded.xxxl}`。多个组件采用非对称圆角，仅在与相邻区块相接处对顶部或前角进行圆角处理。

### 摄影几何

编辑配图置于 `{media-frame-mint}` 内，采用 `{rounded.xxxl}`，通常裁成竖幅或正方形。作者头像用 `{rounded.full}`，尺寸约 32px，三个一组交叠。机构标识在白底上保持原比例，周围留出充足空间，避免彼此相接。插图放在 `{category-tile}` 内，通常为边长约 64px 的正方形。

## 组件与状态

> **中文导读**　以 `nav-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“拆分月度预算”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `nav-bar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.ui-label}` |
| `logo-wordmark` | `文字色 {colors.primary} · 排版 {typography.heading-4}` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.ui-label} · 圆角 {rounded.xs} · 内边距 {spacing.md}` |
| `button-secondary` | `背景色 {colors.canvas-soft} · 文字色 {colors.primary} · 排版 {typography.ui-label} · 圆角 {rounded.xs} · 内边距 {spacing.md}` |
| `button-outline` | `文字色 {colors.primary} · 排版 {typography.ui-label} · 圆角 {rounded.lg} · 内边距 8px 16px · 边框色 {colors.hairline-strong}` |
| `text-input` | `文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.none}` |
| `hero-band` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.body-md}` |
| `breadcrumb` | `文字色 {colors.on-primary} · 排版 {typography.caption}` |
| `editorial-badge` | `文字色 {colors.lime-panel} · 排版 {typography.micro}` |
| `expert-tip-panel` | `背景色 {colors.lime-panel} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg}` |
| `stat-block-dark` | `背景色 {colors.primary-deep} · 文字色 {colors.on-primary} · 排版 {typography.stat-value} · 圆角 {rounded.lg}` |
| `stat-chip-light` | `背景色 {colors.canvas} · 文字色 {colors.muted} · 排版 {typography.caption} · 圆角 {rounded.lg}` |
| `product-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 边框色 {colors.hairline-strong}` |
| `category-tile` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.xxl}` |
| `section-panel-mint` | `背景色 {colors.mint-50} · 文字色 {colors.ink} · 圆角 {rounded.xxxl}` |
| `media-frame-mint` | `背景色 {colors.mint-100} · 圆角 {rounded.xxxl}` |
| `award-ribbon-pill` | `背景色 {colors.mint-100} · 文字色 {colors.primary} · 排版 {typography.eyebrow} · 圆角 {rounded.none}` |
| `icon-circle-active` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 圆角 {rounded.full}` |
| `icon-circle-inactive` | `背景色 {colors.mint-50} · 文字色 {colors.primary} · 圆角 {rounded.full}` |
| `comparison-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm}` |
| `spec-cell` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.caption}` |
| `accordion-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.ui-label} · 圆角 {rounded.lg}` |
| `link-inline` | `文字色 {colors.link} · 排版 {typography.body-sm}` |
| `link-green` | `文字色 {colors.primary} · 排版 {typography.body-sm}` |
| `eyebrow-label` | `文字色 {colors.muted} · 排版 {typography.eyebrow}` |
| `footer` | `背景色 {colors.canvas-soft} · 文字色 {colors.body} · 排版 {typography.body-sm}` |
| `rate-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.xxl}` |
| `badge-compare` | `背景色 {colors.lime-panel} · 文字色 {colors.primary} · 排版 {typography.eyebrow} · 圆角 {rounded.xl}` |
| `carousel-control` | `背景色 {colors.mint-50} · 文字色 {colors.primary} · 圆角 {rounded.full}` |
| `marquee-ribbon` | `背景色 {colors.lime-ribbon} · 文字色 {colors.primary} · 排版 {typography.ui-label}` |
| `ex-pricing-tier` | `description Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface. · 背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-pricing-tier-featured` | `description Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode). · 背景色 {colors.primary} · 文字色 {colors.on-primary} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-product-selector` | `description What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery). · 背景色 {colors.canvas-soft} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `ex-cart-drawer` | `description Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart). · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.lg} · item-divider {colors.hairline}` |
| `ex-app-shell-row` | `description Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.sm} · 内边距 {spacing.sm} {spacing.md}` |
| `ex-data-table-cell` | `description Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm. · headerBackground {colors.canvas-soft} · 表头排版 {typography.eyebrow} · 正文排版 {typography.body-sm} · cellPadding {spacing.sm} {spacing.md} · rowBorder {colors.hairline}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside. · 背景色 {colors.canvas-soft} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as feature-card with elevated shadow. · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-empty-state-card` | `description Empty-state illustration frame. · 背景色 {colors.canvas-soft} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 图注排版 {typography.body-md}` |
| `ex-toast` | `description Toast notification surface — feature-card shape + medium shadow. · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.sm} {spacing.lg} · 排版 {typography.body-sm}` |

> 下面的每项规范仅记录默认状态和，若被提取，则仅记录激活状态。

### 按钮

**`button-primary`** — 绿色操作按钮（“注册”、“立即申请”、“了解更多”）
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体 `{typography.ui-label}`，圆角 `{rounded.xs}`，内边距 `{spacing.md}`，层级 3。
- 大写标签。四边均匀的 16px 内边距赋予其方正的比例，而 2px 的圆角使其看起来仍为矩形而非胶囊形。

**`button-secondary`** — 沉静的配角（“登录”）
- 背景 `{colors.canvas-soft}`，文字 `{colors.primary}`，字体 `{typography.ui-label}`，圆角 `{rounded.xs}`，内边距 `{spacing.md}`。
- 几何结构与 `{button-primary}` 相同，但填充和文字角色互换，因此二者共同构成一个控件，具有两种权重。

**`button-outline`** — 紧凑型实用控件
- 文字 `{colors.primary}`，字体 `{typography.ui-label}`，圆角 `{rounded.lg}`，内边距 `8px 16px`，1px `{colors.hairline-strong}` 边框，无填充。
- 唯一一个偏离方形圆角和扁平内边距的按钮 — 明显比填充型按钮更短、更柔和。

### 卡片与容器

**`product-card`**
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-md}`，圆角 `{rounded.lg}`，1px `{colors.hairline-strong}` 边框，层级 2。
- 比较页面的核心组件：产品名称、星级评分，右侧一个 `{button-primary}` 操作列，然后是包含 `{spec-cell}` 块的规格网格和 `{accordion-row}` 项披露堆叠。

**`category-tile`**
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-sm}`，圆角 `{rounded.xxl}`。
- 顶部为平铺插画，粗体标题，两行 `{colors.muted}` 描述，右上角固定一个小型斜向箭头。

**`section-panel-mint`**
- 背景 `{colors.mint-50}`，文字 `{colors.ink}`，圆角 `{rounded.xxxl}`。
- 用于首页分类网格的浅色背景，提供分隔效果但不使用边框或阴影。

**`media-frame-mint`**
- 背景 `{colors.mint-100}`，圆角 `{rounded.xxxl}`。承载编辑摄影，青绿色作为类似边框的图像边缘。

**`expert-tip-panel`**
- 背景 `{colors.lime-panel}`，文字 `{colors.ink}`，字体 `{typography.body-md}`，圆角 `{rounded.lg}`。
- 一个标志性的编辑组件：一个宽阔的浅青色带，由一个粗体箭头前缀标签开启，承载提示性文案，并容纳 `{stat-block-dark}` 和 `{stat-chip-light}`。

**`stat-block-dark`**
- 背景 `{colors.primary-deep}`，文字 `{colors.on-primary}`，字体 `{typography.stat-value}`，圆角 `{rounded.lg}`。
- 置于 `{expert-tip-panel}` 内，叠加倍数与比率，并在每个下方添加小尺寸 `{typography.caption}` 标签，上方为轮廓箭头图案。

**`stat-chip-light`**
- 背景 `{colors.canvas}`，标签 `{colors.muted}` 位于 `{typography.caption}`，圆角为 `{rounded.lg}`。
- 与 `{stat-block-dark}` 相对的白色元素，用于承载对比数值。

**`accordion-row`**
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.ui-label}`，圆角为 `{rounded.lg}`。
- 一个引导字符，一个标签和一个尾部箭头，与邻近元素之间由一条 `{colors.hairline}` 线隔开。

### 输入与表单

**`text-input`**
- 文字 `{colors.ink}`，字体 `{typography.body-md}`，圆角 `{rounded.none}`。
- 方角设计。系统未为输入框本身提供填充或边框——它们嵌入一个带有边框容器中，该容器提供边框样式，因此输入框本身几乎不带任何样式。

### 导航

**`nav-bar`**（桌面端）
- 背景`{colors.canvas}`，文字`{colors.ink}`，字体`{typography.ui-label}`。
- 左侧为标志文字，中间为八个分类链接，然后是搜索框、`{button-secondary}` 和 `{button-primary}` 在右侧。无论页面下方的背景如何，所有页面均使用白色。

**`nav-bar`**（移动端）
- 保留字标、搜索功能及两个账户控制；分类链接移至菜单之后。

**`icon-circle-active`** / **`icon-circle-inactive`**
- 活跃状态时，`{colors.primary}` 以 `{colors.on-primary}` 字形填充；非活跃状态时，`{colors.mint-50}` 以 `{colors.primary}` 字形填充。两者均 `{rounded.full}`。
- 在对比页面上方形成水平分类轨道，每个类别配有下方标签，并通过底线标记当前激活的项目。

**`breadcrumb`**
- 文字 `{colors.on-primary}` 在 `{typography.caption}`，置于绿色首屏主视觉带中，使用箭头分隔符。

**`footer`**
- 背景 `{colors.canvas-soft}`，文字 `{colors.body}`，字体 `{typography.body-sm}`。

### 标志性组件

**`hero-band`**
- 背景 `{colors.primary}` 以水平渐变方式向更浅的绿色过渡，文字 `{colors.on-primary}`，字体 `{typography.body-md}`。
- 打开每一页编辑内容。包含 `{breadcrumb}`，标题 `{typography.display-lg}`，带有圆形头像的署名行，`{editorial-badge}` 信任标识和导语段落。全屏覆盖，方形圆角，是页面中唯一饱和的色块。

**`editorial-badge`**
- 文字 `{colors.lime-panel}` 为 `{typography.micro}`，大写，带有行距验证图标。位于绿色条带之上，是存在青色层级的原因——绿色对绿色会消失。

**`award-ribbon-pill`**
- 背景 `{colors.mint-100}`，文字 `{colors.primary}`，字体 `{typography.eyebrow}`，圆角 `{rounded.none}`。
- 一个方形末端的薄荷色横幅，由折叠的绿色旗帜标识引入，固定在获胜 `{product-card}` 的左上角。

**`comparison-row`**
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-sm}`。
- 五列 — 机构、评级、利率、奖金、操作 — 相邻行之间以 `{colors.hairline}` 分隔线分隔，无垂直分隔线。

**`spec-cell`**
- 背景 `{colors.canvas}`，标签 `{colors.body}` 位于 `{typography.caption}`，数值 `{colors.ink}`。
- 标签在上、数值在下的模块嵌入 `{product-card}` 中，前缘以 `{colors.hairline}` 为分隔线。

**`link-inline`** / **`link-green`**
- `{link-inline}` 使用 `{colors.link}` 加下划线作为支持性引用；`{link-green}` 使用 `{colors.primary}` 加更粗的下划线用于正文内的导航。两者在同一卡片中并存，承载不同的意图。

**`eyebrow-label`**
- 文字 `{colors.muted}` 在 `{typography.eyebrow}` 处，大写，用于开启合作伙伴和资源部分。

**`logo-wordmark`**
- 文字 `{colors.primary}` 在 `{typography.heading-4}` 处，前面带有携带 `{colors.logo-lime}` 的标记。

**`rate-card`**
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-sm}`，圆角 `{rounded.xxl}`。
- 在利率面板内嵌入一个可点击的对比卡片：产品名称，右侧固定一个 `{colors.primary}` 圆形箭头，然后是两行利率数据，每行配一个 `{colors.muted}` 标签和一个大尺寸的 `{colors.primary}` 数字，以及趋势图标。

**`badge-compare`**
- 背景 `{colors.lime-panel}`，文字 `{colors.primary}`，字体 `{typography.eyebrow}`，圆角 `{rounded.xl}`。
- 一个浅青色胶囊形标记固定在主视觉 `{rate-card}` 左上角，标示推荐对比。

**`carousel-control`**
- 背景 `{colors.mint-50}`，图标 `{colors.primary}`，圆角 `{rounded.full}`。
- 一对上一/下一圆圈位于点状分页条两侧，当前点填充 `{colors.primary}`。

**`marquee-ribbon`**
- 背景 `{colors.lime-ribbon}` 从上至下渐变至 `{colors.primary}`，文字 `{colors.primary}`，字体 `{typography.ui-label}`。
- 一条贯穿全屏的斜向带，由重复的全大写标语组成，之间以小星芒图标分隔，倾斜几度偏离水平方向，并延伸至视口两侧之外。它是系统中最响亮的元素，也是唯一一处青色系列填充大面积表面的地方。

### 示例（示意性）

> 镜像演示界面。这些内容并非来自 NerdWallet，而是将标准 SaaS UI 模式以 NerdWallet 的原生组件重新设计，因此本文件的每个使用者都将基于品牌风格统一塑造相同的十个界面，而非基于模板默认值。

**`ex-pricing-tier`** — 默认定价层级卡片。复用功能卡片的边框样式，搭配品牌 canvas-soft 界面底色。
- 属性：`backgroundColor`, `textColor`, `borderColor`, `rounded`, `padding`

**`ex-pricing-tier-featured`** — 精选/突出层级 —— 极性反转的界面（浅色模式下为深色填充+浅色文字，深色模式下为浅色填充+深色文字）。
- 属性：`backgroundColor`, `textColor`, `rounded`, `padding`

**`ex-product-selector`** — 包含内容摘要卡片 —— 针对 SaaS / B2B 领域重新使用（并非实际的产品图集）。
- 属性：`backgroundColor`, `rounded`, `padding`

**`ex-cart-drawer`** — 订阅摘要 —— 针对 SaaS / B2B 领域重新使用（按附加项列出行项，非实际购物车）。
- 属性：`backgroundColor`, `rounded`, `padding`, `item-divider`

**`ex-app-shell-row`** — 应用外壳示例中的侧边栏导航行。激活状态使用品牌主色作为指示。
- 属性：`backgroundColor`, `activeIndicator`, `rounded`, `padding`

**`ex-data-table-cell`** — 默认数据表格的表头与表体边框样式。表头使用等宽大写标题字体；正文使用 body-sm 字体。
- 属性：`headerBackground`, `headerTypography`, `bodyTypography`, `cellPadding`, `rowBorder`

**`ex-auth-form-card`** — 登录/注册卡片。复用功能卡片的边框样式，内部嵌入文本输入组件。
- 属性：`backgroundColor`, `rounded`, `padding`

**`ex-modal-card`** — 模态对话框界面 — 与功能卡片相同的边框样式，带有提升的阴影。
- 属性：`backgroundColor`, `rounded`, `padding`

**`ex-empty-state-card`** — 空状态插图框架。
- 属性：`backgroundColor`, `rounded`, `padding`, `captionTypography`

**`ex-toast`** — 提示通知界面 — 功能卡片形状 + 中等阴影。
- 属性：`backgroundColor`, `rounded`, `padding`, `typography`

## 设计建议与禁忌

> **中文导读**　应用到理财比较时，保持“云杉绿金融对照版”的视觉层次。用于音乐播放器前，先复核信息密度与主操作的可见性。

### 做

- 仅在操作与激活状态上使用 `{colors.primary}`，例如按钮、评分星标、激活标签、页面内的链接。
- 当某部分需要分隔时，采用阶梯式结构（`{colors.mint-50}` → `{colors.mint-200}`）；这是系统对层级的替代方案。
- 控件使用 `{rounded.xs}`，卡片使用 `{rounded.lg}`；将 `{rounded.xxxl}` 保留用于装饰面板和图片框。
- 表格行之间仅用一条 `{colors.hairline}` 边线，不添加垂直分隔线。
- 使用青色系列进行强调，该强调需在绿色背景上保持可见，而 `{colors.primary}` 在此背景下会消失。
- 标题使用 `{colors.ink}` 纯黑色，正文使用 300 字重——字重差异即构成层级。
- 每个对比数值上方均需添加一个 `{typography.caption}` 标签，且使用 `{colors.body}` 字体，绝不内联显示。
- 编辑页打开时使用 `{hero-band}`，随即立即切换至浅色画布；不要将绿色延续到下方内容。

### 不做

- 不对填充按钮进行圆角处理。`{rounded.xs}` 是有意与插画风格的柔和性形成对比的设计选择。
- 不要在卡片上添加阴影效果 — 请使用 `{colors.hairline-strong}` 边框代替。系统中唯一的阴影位于 4–5% 不透明度范围内。
- 不要随意交替使用 `{colors.link}` 蓝色和 `{colors.primary}` 绿色；蓝色是辅助参考色，绿色是读者应跟随的导航色。
- 不要将 `{hero-band}` 绿色延伸至正文区域，或用其作为卡片填充色。
- 不要引入暖色调强调色。配色方案以绿色到薄荷绿为主，仅蓝色为外部色系。
- 不要将正文文字设置为 300 字重以上，或将标题设置为 700 以下 — 压缩间距会削弱层级结构。
- 不要把 `{colors.lime-panel}` 用作白色背景上的文字颜色；lime 系列仅适用于白色背景上的填充或绿色背景上的文字。
- 不要为 `{text-input}` 添加圆角或独立边框；容器的边框组件已提供这些样式。

## 设计词元原值

```yaml
---
version: alpha
name: NerdWallet Analysis
description: An analysis of NerdWallet's design language — a personal-finance comparison platform built almost entirely from one deep green and a ladder of mints beneath it. Editorial pages open on a green gradient band, then drop to near-white where dense comparison tables do the real work. Corners are almost square, shadows are nearly absent, and the whole system separates content with hairlines and pale mint washes rather than elevation.

colors:
  primary: "#008254"
  primary-deep: "#006642"
  forest: "#00482f"
  on-primary: "#ffffff"
  lime-hero: "#9ae600"
  lime-panel: "#e8fdac"
  lime-accent: "#ddfa88"
  lime-ribbon: "#a8ea4c"
  logo-lime: "#8dc63f"
  canvas: "#ffffff"
  canvas-soft: "#f7f7f7"
  mint-50: "#effcf8"
  mint-100: "#e3faf2"
  mint-200: "#b7ecda"
  hairline: "#ebebec"
  hairline-strong: "#d8d9da"
  ink: "#000000"
  body: "#3d4045"
  muted: "#64666a"
  faint: "#b1b3b5"
  link: "#005fb9"
  info: "#4b99e6"
  error: "#de2828"

typography:
  display-xl:
    fontFamily: Gotham
    fontSize: 52px
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: 0
  display-lg:
    fontFamily: GothamDisplay
    fontSize: 40px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: 0
  heading-1:
    fontFamily: GothamDisplay
    fontSize: 36px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: 0
  heading-2:
    fontFamily: Gotham
    fontSize: 28px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: 0
  heading-3:
    fontFamily: GothamDisplay
    fontSize: 20px
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: 0
  heading-4:
    fontFamily: Gotham
    fontSize: 20px
    fontWeight: 500
    lineHeight: 1.3
    letterSpacing: 0
  stat-value:
    fontFamily: Gotham
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: 0
  body-lg:
    fontFamily: Gotham
    fontSize: 18px
    fontWeight: 300
    lineHeight: 1.5
    letterSpacing: 0
  body-md:
    fontFamily: Gotham
    fontSize: 16px
    fontWeight: 300
    lineHeight: 1.5
    letterSpacing: 0
  body-sm:
    fontFamily: Gotham
    fontSize: 14px
    fontWeight: 300
    lineHeight: 1.5
    letterSpacing: 0
  ui-label:
    fontFamily: Gotham
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: 0
  ui-sm:
    fontFamily: Gotham
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.3
    letterSpacing: 0
  caption:
    fontFamily: Gotham
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  eyebrow:
    fontFamily: Gotham
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: 0
  micro:
    fontFamily: Gotham
    fontSize: 11px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0

rounded:
  none: 0px
  xxs: 1px
  xs: 2px
  sm: 4px
  md: 6px
  lg: 8px
  xl: 10px
  xxl: 12px
  xxxl: 16px
  tooltip: 20px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 20px
  xl: 24px
  xxl: 32px
  section: 40px

components:
  nav-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.ui-label}"

  logo-wordmark:
    textColor: "{colors.primary}"
    typography: "{typography.heading-4}"

  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.ui-label}"
    rounded: "{rounded.xs}"
    padding: "{spacing.md}"

  button-secondary:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.primary}"
    typography: "{typography.ui-label}"
    rounded: "{rounded.xs}"
    padding: "{spacing.md}"

  button-outline:
    textColor: "{colors.primary}"
    typography: "{typography.ui-label}"
    rounded: "{rounded.lg}"
    padding: "8px 16px"
    borderColor: "{colors.hairline-strong}"

  text-input:
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"

  hero-band:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"

  breadcrumb:
    textColor: "{colors.on-primary}"
    typography: "{typography.caption}"

  editorial-badge:
    textColor: "{colors.lime-panel}"
    typography: "{typography.micro}"

  expert-tip-panel:
    backgroundColor: "{colors.lime-panel}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"

  stat-block-dark:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.on-primary}"
    typography: "{typography.stat-value}"
    rounded: "{rounded.lg}"

  stat-chip-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.muted}"
    typography: "{typography.caption}"
    rounded: "{rounded.lg}"

  product-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    borderColor: "{colors.hairline-strong}"

  category-tile:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.xxl}"

  section-panel-mint:
    backgroundColor: "{colors.mint-50}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xxxl}"

  media-frame-mint:
    backgroundColor: "{colors.mint-100}"
    rounded: "{rounded.xxxl}"

  award-ribbon-pill:
    backgroundColor: "{colors.mint-100}"
    textColor: "{colors.primary}"
    typography: "{typography.eyebrow}"
    rounded: "{rounded.none}"

  icon-circle-active:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.full}"

  icon-circle-inactive:
    backgroundColor: "{colors.mint-50}"
    textColor: "{colors.primary}"
    rounded: "{rounded.full}"

  comparison-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"

  spec-cell:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.caption}"

  accordion-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.ui-label}"
    rounded: "{rounded.lg}"

  link-inline:
    textColor: "{colors.link}"
    typography: "{typography.body-sm}"

  link-green:
    textColor: "{colors.primary}"
    typography: "{typography.body-sm}"

  eyebrow-label:
    textColor: "{colors.muted}"
    typography: "{typography.eyebrow}"

  footer:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"

  rate-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.xxl}"

  badge-compare:
    backgroundColor: "{colors.lime-panel}"
    textColor: "{colors.primary}"
    typography: "{typography.eyebrow}"
    rounded: "{rounded.xl}"

  carousel-control:
    backgroundColor: "{colors.mint-50}"
    textColor: "{colors.primary}"
    rounded: "{rounded.full}"

  marquee-ribbon:
    backgroundColor: "{colors.lime-ribbon}"
    textColor: "{colors.primary}"
    typography: "{typography.ui-label}"

  # ─── Examples (illustrative) ───
  ex-pricing-tier:
    description: "Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface."
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-pricing-tier-featured:
    description: "Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode)."
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-product-selector:
    description: "What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery)."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  ex-cart-drawer:
    description: "Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart)."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
    item-divider: "{colors.hairline}"
  ex-app-shell-row:
    description: "Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator."
    backgroundColor: "{colors.canvas}"
    activeIndicator: "{colors.primary}"
    rounded: "{rounded.sm}"
    padding: "{spacing.sm} {spacing.md}"
  ex-data-table-cell:
    description: "Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm."
    headerBackground: "{colors.canvas-soft}"
    headerTypography: "{typography.eyebrow}"
    bodyTypography: "{typography.body-sm}"
    cellPadding: "{spacing.sm} {spacing.md}"
    rowBorder: "{colors.hairline}"
  ex-auth-form-card:
    description: "Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as feature-card with elevated shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-empty-state-card:
    description: "Empty-state illustration frame."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    captionTypography: "{typography.body-md}"
  ex-toast:
    description: "Toast notification surface — feature-card shape + medium shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.sm} {spacing.lg}"
    typography: "{typography.body-sm}"

---
```
