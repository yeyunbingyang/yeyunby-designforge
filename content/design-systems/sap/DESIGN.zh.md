# SAP · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　白色工作台使用企业蓝区分主操作和导航，审批状态与单据名称保持对齐。

SAP 的网页界面设计如同应用程序框架，而非营销站点。顶部设置一个 60px 条在 `{colors.chrome}` 中，而在任何产品或服务页面下方又延伸出第二栏，包含面包屑导航和一排标签页。这种双层铬色结构是设计的首要承诺：在用户阅读标题之前，他们已明确知晓自己处于庞大目录的哪个位置，页面下方的内容则如同该目录的展示内容区。

首屏主要由 `{colors.canvas}` 填充。白色覆盖每页 57 到 69 百分比的区域，设计通过插入 **宽泛的平直条带** 来划分内容，而非通过边框或抬升元素。共有四个条带，各自承担不同功能：`{colors.chrome}` 用于中性区域，`{colors.band}` 用于页脚，`{colors.band-blue}` 用于突出显示条带，`{colors.band-lavender}` 用于柔和区域。它们从边缘到边缘延伸，具有方形角，使页面呈现为一组完整的全宽水平区域。

蓝色是唯一具有视觉作用的颜色。`{colors.primary}` 填充所有按钮和所有内联链接；`{colors.primary-deep}` 填充内部页面的实心首屏条带，同时也是轮廓按钮内部的标签颜色。首页首屏区域则与之不同，采用深海军绿渐变，背景锚定在 `{colors.navy}` 产品标识之后，使其成为网站上唯一具有氛围感而非平面感的表面。所有角落始终保持紧致：`{rounded.md}` 用于所有控件，`{rounded.lg}` 用于媒体元素，其他位置均无更圆润的圆角。

**关键特性：**
- 一个两层铬色设计——一个位于产品标签栏上方的 `{colors.chrome}` 全局栏——使页面如同应用程序一般被框住。
- 白色画布被四个全宽平直条带（`{colors.chrome}`、`{colors.band}`、`{colors.band-blue}`、`{colors.band-lavender}`）分割，具有方形边缘。
- 一种主作用色：`{colors.primary}` 用于控件和链接，`{colors.primary-deep}` 用于内部首屏区域。
- 五级文本层级（`{colors.ink}` → `{colors.ink-lead}` → `{colors.ink-body}` → `{colors.ink-list}` → `{colors.ink-meta}`），随着层级下降色调渐变，从纯黑过渡到暖灰，再进入灰蓝。
- 品牌自研的可变字体，在 350 到 700 字重范围内使用，因此一个 15px 列表项和一个 15px 导航链接在相同尺寸下呈现不同的类名。
- 深度通过带状区域和渐变实现，而非阴影；控件平铺于其背景之上。
- 角落最大值为 `{rounded.md}` 用于控件，`{rounded.lg}` 用于媒体内容——网站上没有任何元素为胶囊形。

## 配色

> **中文导读**　先看主色 `#0057d2`，再对照以下色值在背景、文字和操作中的分工。`primary`（#0057d2）、`primary-deep`（#0040b0）、`on-primary`（#ffffff）、`navy`（#022879）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#0057d2` | `主要操作` |
| `primary-deep` | `#0040b0` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `navy` | `#022879` | `专用色，参照下文` |
| `sky` | `#6bc0ff` | `专用色，参照下文` |
| `canvas` | `#ffffff` | `画布` |
| `chrome` | `#f5f6f7` | `专用色，参照下文` |
| `band` | `#eaecee` | `专用色，参照下文` |
| `band-blue` | `#ebf8ff` | `专用色，参照下文` |
| `band-lavender` | `#f7f4ff` | `专用色，参照下文` |
| `ink` | `#000000` | `文字与图形` |
| `ink-lead` | `#3c3c3c` | `文字与图形` |
| `ink-body` | `#223548` | `文字与图形` |
| `ink-list` | `#354a5f` | `文字与图形` |
| `ink-meta` | `#475e75` | `文字与图形` |
| `ink-nav` | `#545454` | `文字与图形` |
| `hairline` | `#475e75` | `细边线` |

### 品牌与强调色
- **SAP蓝**（`{colors.primary}` — #0057d2）：主作用色。每个填充按钮、每个内联文本链接，以及激活的产品标签页。
- **深蓝**（`{colors.primary-deep}` — #0040b0）：内部页面中固态首屏带色，以及放置在白色背景上的轮廓按钮内的标签色。
- **主色上色**（`{colors.on-primary}` — #ffffff）：每个蓝色填充元素的标签，以及首屏带内所有文本内容。
- **海军蓝**（`{colors.navy}` — #022879）：首页首屏渐变的基准色，系统中唯一的氛围感表面。
- **天空蓝**（`{colors.sky}` — #6bc0ff）：用于服务布局内部的浅蓝色面板。

### 界面底色
- **画布** (`{colors.canvas}` — #ffffff): 工作基础。内容面板、卡片和大多数区域都置于其上，保持不变。
- **Chrome** (`{colors.chrome}` — #f5f6f7): 全局导航栏，以及用于区分区域的中性条带。
- **Band** (`{colors.band}` — #eaecee): 页脚基础，主页上最大的单一非白色表面。
- **Band Blue** (`{colors.band-blue}` — #ebf8ff): 一条浅蓝色条带，用于从白色背景中突出某个区域。
- **Band Lavender** (`{colors.band-lavender}` — #f7f4ff): 更柔和的色调，用于产品页面中起到相同作用，上边缘呈曲线而非方形。

### 文字
- **Ink** (`{colors.ink}` — #000000): 所有层级的标题。SAP 使用真正的黑色，而非浅化后的近黑色。
- **Ink Lead** (`{colors.ink-lead}` — #3c3c3c): 随着展示标题出现的 28px 首段段落。
- **Ink Body** (`{colors.ink-body}` — #223548): 正文内容。使用 slate 而非灰色，这使得段落层级与首段层级得以区分。
- **Ink List** (`{colors.ink-list}` — #354a5f): 列表项，比正文轻一级。
- **Ink Meta** (`{colors.ink-meta}` — #475e75): 标题说明和脚注，最安静且可读的层级。
- **Ink Nav** (`{colors.ink-nav}` — #545454): 导航链接、面包屑和标签页标签。唯一使用中性灰而非灰调的颜色，以确保 Chrome 在视觉上与内容区分开来。

### 语义色
- **Hairline** (`{colors.hairline}` — #475e75): 框架按钮上的分隔线。值与 `{colors.ink-meta}` 相同，作为边框使用，而非作为文本样式。

## 字体排版

> **中文导读**　标题样张使用 `72 Brand Variable`，字号 `57px`，字重 `700`，行高 `62.7px`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display` | `72 Brand Variable` | `57px` | `700` | `62.7px` | `0` |
| `hero-title` | `72 Brand Variable` | `36px` | `500` | `39.6px` | `0` |
| `section-title` | `72 Brand Variable` | `32px` | `500` | `35.2px` | `0` |
| `lead` | `72 Brand Variable` | `28px` | `400` | `30.8px` | `0` |
| `subhead` | `72 Brand Variable` | `20px` | `500` | `22px` | `0` |
| `body-lg` | `72 Brand Variable` | `20px` | `400` | `30px` | `0` |
| `body` | `72 Brand Variable` | `18px` | `400` | `27px` | `0` |
| `button` | `72 Brand Variable` | `16px` | `500` | `17.6px` | `0` |
| `link` | `72 Brand Variable` | `16px` | `400` | `24px` | `0` |
| `nav-link` | `72 Brand Variable` | `15px` | `400` | `21px` | `0` |
| `list-item` | `72 Brand Variable` | `15px` | `350` | `21px` | `0` |
| `caption` | `72 Brand Variable` | `14px` | `400` | `21px` | `0` |

### 字体族
整个系统采用 SAP 自有的可变字体 72 Brand Variable。没有第二个字体族，也没有等宽字体。可变轴带来的优势是，其字重范围比大多数企业系统更宽 —— 350、400、500 和 700 均有体现 —— 而设计在小字号端尤为依赖这一点，其中三个角色共享 14 到 16px 的字重范围，仅通过字重差异进行区分。

最清晰的例子出现在 15px。`{typography.nav-link}` 为 400，使用 `{colors.ink-nav}` 灰色；`{typography.list-item}` 为 350，使用 `{colors.ink-list}` 灰调。字号相同，字体族相同，但读者会将前者识别为 Chrome，后者识别为内容。一个没有子 400 字重的系统，若不改变字号或颜色，就无法实现这种区分。

行高根据角色清晰划分。标题设置紧凑，约为 1.1 — `{typography.display}` 在 57px 上运行 62.7px，`{typography.section-title}` 在 32px 上运行 35.2px；正文角色则扩展至 1.5，其中 `{typography.body-lg}` 在 20px 上运行 30px。`{typography.button}` 设置为固定值 16px 在 17.6px 上，这使得 44px 按钮能保持标签不发生垂直偏移。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display}` | 57px | 700 | 62.7px | 0 | 首页展示标题 |
| `{typography.hero-title}` | 36px | 500 | 39.6px | 0 | 内页首屏标题 |
| `{typography.section-title}` | 32px | 500 | 35.2px | 0 | 小节标题 |
| `{typography.lead}` | 28px | 400 | 30.8px | 0 | 引言段落 |
| `{typography.subhead}` | 20px | 500 | 22px | 0 | 特性标题、激活标签页 |
| `{typography.body-lg}` | 20px | 400 | 30px | 0 | 大段正文内容 |
| `{typography.body}` | 18px | 400 | 27px | 0 | 正文内容 |
| `{typography.button}` | 16px | 500 | 17.6px | 0 | 按钮标签 |
| `{typography.link}` | 16px | 400 | 24px | 0 | 行内文本链接 |
| `{typography.nav-link}` | 15px | 400 | 21px | 0 | 导航、面包屑 |
| `{typography.list-item}` | 15px | 350 | 21px | 0 | 列表项 |
| `{typography.caption}` | 14px | 400 | 21px | 0 | 标题说明、标签页标签、脚注 |

### 排版原则
标题为黑色且紧凑；其下方所有内容均为灰 slate 且宽松。这种单一对比度完成了大部分层级结构工作，也正是系统仅需少数尺寸——十二个角色覆盖了三种页面模板。

字距在所有地方保持为零。对于一款由公司内部设计的字体，这体现了一种自信：其度量值已经针对系统使用的尺寸进行了优化，因此无需调整。

### 关于字体替代方案
72 品牌可变字体为专有产权。替代字体必须具备真正延伸至 400 的可变字重轴，因为 350 列表项的字重具有承重作用——将其缩小至 400 会抹除列表项与导航链接在 15px 处的区分。在开源字体中，Inter 可变字体或 Source Sans 3 可变字体在宽度和 x 高度上最为接近；无论选用哪一种，都必须在表格中逐字逐句地保留行高，而非采用替代字体的默认值，因为紧凑的标题字间距才是维持显示尺寸不松散的关键。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（2px）、`xs`（3px）、`sm`（8px）、`md`（9px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `2px` |
| `xs` | `3px` |
| `sm` | `8px` |
| `md` | `9px` |
| `lg` | `10px` |
| `xl` | `12px` |
| `xxl` | `15px` |
| `wide` | `16px` |
| `section` | `20px` |
| `giant` | `24px` |
| `max` | `32px` |
| `huge` | `40px` |
| `hero` | `48px` |
| `band` | `56px` |
| `page` | `72px` |

### 间距系统
- **基础单位**：8px，在小尺寸端设置精细的子步以实现控制间距。
- **变量**：`{spacing.xxs}` 2px · `{spacing.xs}` 3px · `{spacing.sm}` 8px · `{spacing.md}` 9px · `{spacing.lg}` 10px · `{spacing.xl}` 12px · `{spacing.xxl}` 15px · `{spacing.wide}` 16px · `{spacing.section}` 20px · `{spacing.giant}` 24px · `{spacing.max}` 32px · `{spacing.huge}` 40px · `{spacing.hero}` 48px · `{spacing.band}` 56px · `{spacing.page}` 72px
- 控件位于紧凑端：`{component.button-primary}` 对 `12px 14px` 和 `{component.button-outline}` `8px 9px` 进行填充。从 `{spacing.max}` 开始向上的大步长保留用于各区块之间的垂直节奏。

### 网格与容器
内容列居中并对齐，上方的 chrome 全屏延伸。产品页的首屏主视觉将标题、副文本和一个按钮沿轴线堆叠居中；服务页的首屏主视觉则采用左文右图的布局。功能内容分为两列；服务页采用 2×2 网格，以细线分隔而非卡片边框。页脚分为链接列，下方为法律条文条带。

首屏主视觉是各模板间最明显的差异。首页采用全屏深蓝渐变，服务页为平铺的 `{colors.primary-deep}` 色块，位于 450px 处，产品页则完全无色块，仅在 `{colors.canvas}` 上居中排版文字，搭配一张插图。三个模板，三种首屏策略，统一 chrome。

### 空白空间设计哲学
因为没有任何边框和层级，区块之间的间距决定了它们的分组关系。各部分通过较大的垂直间隔分隔，当需要更强的断开效果时，会切换带色。这些带是页面的标点：一段白色，一段灰色间隔，再一段白色，接着是一条浅蓝色条带。在带内，间距显著收紧，这使得密集的特征网格能够清晰可读，直接位于开放首屏之下。

### 响应式策略

#### 断点
| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 小尺寸手机 | < 480px | 单列布局；标签栏横向滚动；首屏文字层级降至 36px 级 |
| 手机 | 480–767px | 单列布局；导航折叠为菜单；两列特性内容堆叠 |
| 平板 | 768–1023px | 两列特性内容保持不变；面包屑截断；首屏图片移至其文字下方 |
| 台式机 | 1024–1279px | 完整网格布局；标签栏显示所有标签；首屏恢复为并列布局 |
| 桌面端 | 1280–1439px | 全宽居中内容列 |
| 宽屏 | ≥ 1440px | 间距吸收额外宽度；带保持全屏覆盖 |

系统声明了一组异常密集的媒体查询——在三个模板中超过三十个——这是如此庞大的目录所必需的，因为相同的界面需要承载截然不同的页面内容。

#### 触摸目标
`{component.button-floating}` 在 44×44 的 WCAG-AAA 标准下表现优异，达到 58px，而 `{component.button-primary}` 正好满足 44px。`{component.product-tab-active}` 达到 44px，而未激活的 `{component.product-tab}` 保持在 32px，`{component.breadcrumb}` 在 17px 处为引导标签而非主要目标。在触摸宽度上，未激活的标签应是首先扩展的部分。

#### 压缩策略
全局栏在折叠其链接至菜单的同时，始终保持 logo、搜索和账户功能在所有宽度下可见。产品标签栏变为横向滚动而非换行，因此激活标签保持锚定。双列特性区块堆叠，2×2 网格变为单列并保留其细线间距，首屏主图移至其文本下方而非缩小并并列。各区块在所有尺寸下保持全宽，仅其内边距压缩。

#### 图片行为
产品图像采用合成方式而非纯摄影：一张照片置于 `{rounded.lg}` 框架内，周围环绕着浮动的 UI 卡片和虚线连接线，以示意图解释工作流程而非单纯装饰该部分。视频缩略图中央设有圆形播放提示。合作伙伴和客户Logo以小尺寸单色徽标形式嵌入图像内部。没有任何画面被裁剪至统一比例；每个框架均根据其构图进行尺寸设定。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 | 画布，无边框 | 内容面板，大多数部分 |
| 1 | 平面条带 — `{colors.chrome}`、`{colors.band}`、`{colors.band-blue}` 或 `{colors.band-lavender}` | 部分分隔，页脚 |
| 2 | 实心色条带 — `{colors.primary-deep}` | 页面内部首屏区 |
| 3 | 渐变 — 以 `{colors.navy}` 为锚点的深蓝色，或紫色到蓝色的促销条带 | 首页首屏区，活动条带 |
| 4 | 轻柔的外阴影 | 产品示意图中的浮动 UI 卡片 |

系统默认为扁平化。按钮没有层级，卡片没有边框，区块没有分隔线。设计中唯一的真正阴影存在于产品插图内部，其中小块白色卡片浮于照片之上——而这正是要点：阴影仅用于表现界面，而非构建界面本身。

### 装饰性深度
两个渐变负责营造氛围感。首页首屏采用深海军蓝底色，以`{colors.navy}`为锚点，左侧偏暗，向产品标识后方渐变为蓝色。活动推广条则在一条短而全宽的条带上由紫色过渡至蓝色。除此之外，产品页面中的`{colors.band-lavender}`区域采用弧形上边缘，而非直线，这是系统整体方形带状结构中唯一一处柔和的例外。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`sm`（4px）、`md`（8px）、`lg`（12px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `sm` | `4px` |
| `md` | `8px` |
| `lg` | `12px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 每个带状区域、金属色元素、标签栏、页脚 |
| `{rounded.sm}` | 4px | 行内锚点表面 |
| `{rounded.md}` | 8px | 每个按钮和控件 |
| `{rounded.lg}` | 12px | 媒体框和插图表面 |

尺寸较短且提前结束。本网站没有任何元素是胶囊形，除了视频缩略图上的播放交互。控件使用 8px，媒体内容使用 12px，全宽区域则完全不设置——这正是赋予页面横向带状结构的规则。圆形带会显得像卡片；方形带则被视为区域，而这种布局正是由区域构成的。

### 摄影几何
相片被放置在 `{rounded.lg}` 框内，从不全屏铺满，也从不裁剪成固定比例。标志性处理方式是用细点连接线将相片周围包裹上小型白色UI卡片，使图像与界面元素共同表达一个任务。标志以小型单色图标形式置于框内，而非单独置于一条条带中。

## 组件与状态

> **中文导读**　以 `nav-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“分配采购审批”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `nav-bar` | `背景色 {colors.chrome} · 文字色 {colors.ink-nav} · 排版 {typography.nav-link} · 圆角 {rounded.none} · 高度 60` |
| `nav-link` | `背景色 {colors.chrome} · 文字色 {colors.ink-nav} · 排版 {typography.nav-link} · 圆角 {rounded.none}` |
| `product-tab` | `背景色 {colors.canvas} · 文字色 {colors.ink-nav} · 排版 {typography.caption} · 圆角 {rounded.none} · 高度 32` |
| `product-tab-active` | `背景色 {colors.canvas} · 文字色 {colors.primary} · 排版 {typography.subhead} · 圆角 {rounded.none} · 高度 44` |
| `breadcrumb` | `背景色 {colors.canvas} · 文字色 {colors.ink-nav} · 排版 {typography.nav-link} · 圆角 {rounded.none} · 高度 17` |
| `hero-band` | `背景色 {colors.primary-deep} · 文字色 {colors.on-primary} · 排版 {typography.body} · 圆角 {rounded.none} · 高度 450` |
| `hero-title` | `背景色 {colors.primary-deep} · 文字色 {colors.on-primary} · 排版 {typography.hero-title} · 圆角 {rounded.none} · 高度 40` |
| `hero-display` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display} · 圆角 {rounded.none} · 高度 188` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 12px 14px · 高度 44` |
| `button-outline` | `背景色 {colors.canvas} · 文字色 {colors.primary-deep} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 8px 9px` |
| `button-floating` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.caption} · 圆角 {rounded.md} · 内边距 16px 20px · 高度 58` |
| `section-heading` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.section-title} · 圆角 {rounded.none} · 高度 35` |
| `lead-paragraph` | `背景色 {colors.canvas} · 文字色 {colors.ink-lead} · 排版 {typography.lead} · 圆角 {rounded.none}` |
| `body-copy` | `背景色 {colors.canvas} · 文字色 {colors.ink-body} · 排版 {typography.body} · 圆角 {rounded.none}` |
| `feature-title` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.subhead} · 圆角 {rounded.none} · 高度 22` |
| `list-item` | `背景色 {colors.canvas} · 文字色 {colors.ink-list} · 排版 {typography.list-item} · 圆角 {rounded.none} · 高度 38` |
| `meta-note` | `背景色 {colors.canvas} · 文字色 {colors.ink-meta} · 排版 {typography.caption} · 圆角 {rounded.none}` |
| `text-link` | `背景色 {colors.canvas} · 文字色 {colors.primary} · 排版 {typography.link} · 圆角 {rounded.none}` |
| `media-frame` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.caption} · 圆角 {rounded.lg}` |
| `inline-anchor` | `背景色 {colors.canvas} · 文字色 {colors.primary} · 排版 {typography.caption} · 圆角 {rounded.sm}` |
| `band-neutral` | `背景色 {colors.chrome} · 文字色 {colors.ink-body} · 排版 {typography.body} · 圆角 {rounded.none}` |
| `band-blue` | `背景色 {colors.band-blue} · 文字色 {colors.ink-body} · 排版 {typography.body} · 圆角 {rounded.none}` |
| `band-lavender` | `背景色 {colors.band-lavender} · 文字色 {colors.ink-body} · 排版 {typography.body} · 圆角 {rounded.none}` |
| `footer` | `背景色 {colors.band} · 文字色 {colors.ink-nav} · 排版 {typography.nav-link} · 圆角 {rounded.none}` |
| `sky-panel` | `背景色 {colors.sky} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none}` |
| `navy-hero` | `背景色 {colors.navy} · 文字色 {colors.on-primary} · 排版 {typography.body} · 圆角 {rounded.none}` |
| `ex-pricing-tier` | `description Tier card on the canvas ground with a hairline rule and an 8px corner. · 背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.md} · 内边距 {spacing.giant}` |
| `ex-pricing-tier-featured` | `description Promoted tier, polarity-flipped onto the ink fill. · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.md} · 内边距 {spacing.giant}` |
| `ex-product-selector` | `description What's-included summary card, since the brand sells enterprise software rather than configurable goods. · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.giant}` |
| `ex-cart-drawer` | `description Subscription summary with hairline-ruled line items, echoing the services feature grid. · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.giant} · item-divider {colors.hairline}` |
| `ex-app-shell-row` | `description Sidebar nav row; the active state is marked by the same blue the active product tab uses. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.md} · 内边距 {spacing.xl} {spacing.wide}` |
| `ex-data-table-cell` | `description Table chrome with subhead headers over caption cells and hairline row rules. · headerBackground {colors.canvas} · 表头排版 {typography.caption} · 正文排版 {typography.body} · cellPadding {spacing.xl} {spacing.wide} · rowBorder {colors.hairline}` |
| `ex-auth-form-card` | `description Sign-in card on the canvas ground with the brand's control chrome inside. · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.giant}` |
| `ex-modal-card` | `description Modal dialog surface at the media frame's 12px corner. · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.max}` |
| `ex-empty-state-card` | `description Empty-state frame on the canvas ground. · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.huge} · 图注排版 {typography.body}` |
| `ex-toast` | `description Toast surface close to the primary button's own proportions. · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.xl} {spacing.wide} · 排版 {typography.body}` |

> **未记录悬停状态。** 所有下方组件仅描述其默认状态。变体作为 `components:` 前置内容中的独立条目存在，并在各自的子区块中进行描述。

### 界面框架

**`nav-bar`** — 全局栏。
- 背景 `{colors.chrome}`，文字 `{colors.ink-nav}`，字体 `{typography.nav-link}`，圆角 `{rounded.none}`，高度 60。全屏铺满，方形，且在所有模板中保持一致。

**`nav-link`** — 其中的一个项目。
- 背景 `{colors.chrome}`，文字 `{colors.ink-nav}`，类型 `{typography.nav-link}`，圆角 `{rounded.none}`。

**`breadcrumb`** — 产品标签栏上方的轨迹。
- 背景 `{colors.canvas}`，文字 `{colors.ink-nav}`，类型 `{typography.nav-link}`，圆角 `{rounded.none}`，高度 17。

**`product-tab`** — 产品标签栏中的非激活标签。
- 背景 `{colors.canvas}`，文字 `{colors.ink-nav}`，类型 `{typography.caption}`，圆角 `{rounded.none}`，高度 32。

**`product-tab-active`** — 当前选中的标签。
- 背景 `{colors.canvas}`，文字 `{colors.primary}`，类型 `{typography.subhead}`，圆角 `{rounded.none}`，高度 44。带有蓝色下划线以及尺寸和字重的提升，因此无需填充即可读作选中状态。

### 首屏主视觉

**`hero-band`** — 实心内部的首屏主视觉。
- 背景 `{colors.primary-deep}`，文字 `{colors.on-primary}`，类型 `{typography.body}`，圆角 `{rounded.none}`，高度 450。全屏展示且为方形。

**`hero-title`** — 其标题。
- 背景 `{colors.primary-deep}`，文字 `{colors.on-primary}`，类型 `{typography.hero-title}`，圆角 `{rounded.none}`，高度 40。

**`hero-display`** — 首页标题，置于白色背景而非带状区域中。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，类型 `{typography.display}`，圆角 `{rounded.none}`，高度 188。系统中最大的文字类型，且是唯一使用字重 700 的角色。

**`navy-hero`** — 首页主视觉区域。
- 背景 `{colors.navy}`，文字 `{colors.on-primary}`，类型 `{typography.body}`，圆角 `{rounded.none}`。以深海军蓝为锚点的渐变，而非纯色填充，并在右侧包含产品标识。

### 按钮

**`button-primary`** — 标准的填充型操作按钮。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，类型 `{typography.button}`，圆角 `{rounded.md}`，内边距 `12px 14px`，高度 44。

**`button-outline`** — 它安静的搭档，用于在首屏主视觉中与填充按钮并列出现。
- 背景 `{colors.canvas}`，文字 `{colors.primary-deep}`，类型 `{typography.button}`，圆角 `{rounded.md}`，内边距 `8px 9px`。由一条 `{colors.hairline}` 线框包围；标签使用更深的蓝色，而非标准色。

**`button-floating`** — 持续存在的联系操作，固定在右下角。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，类型 `{typography.caption}`，圆角 `{rounded.md}`，内边距 `16px 20px`，高度 58。系统中最高的控件，且是唯一一个跟随页面布局的控件。

### 内容

**`section-heading`** — 一个板块标题。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，类型 `{typography.section-title}`，圆角 `{rounded.none}`，高度 35。

**`lead-paragraph`** — 随着展示标题出现的段落。
- 背景 `{colors.canvas}`，文字 `{colors.ink-lead}`，类型 `{typography.lead}`，圆角 `{rounded.none}`。设置在 28px 这种灰色，且该灰色在其他地方均不出现。

**`body-copy`** — 标准的正文内容。
- 背景 `{colors.canvas}`，文字 `{colors.ink-body}`，类型 `{typography.body}`，圆角 `{rounded.none}`。

**`feature-title`** — 特色区块内的标题。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，类型 `{typography.subhead}`，圆角 `{rounded.none}`，高度 22。

**`list-item`** — 链接列表中的一个条目。
- 背景 `{colors.canvas}`，文字 `{colors.ink-list}`，字体 `{typography.list-item}`，圆角 `{rounded.none}`，高度 38。字重 350，系统中最轻的设置。

**`meta-note`** — 标题和脚注。
- 背景 `{colors.canvas}`，文字 `{colors.ink-meta}`，字体 `{typography.caption}`，圆角 `{rounded.none}`。

**`text-link`** — 一个内联链接。
- 背景 `{colors.canvas}`，文字 `{colors.primary}`，类型 `{typography.link}`，圆角 `{rounded.none}`。通常后接一个箭头。

**`inline-anchor`** — 在连续内容中嵌入的一个小型固定区域。
- 背景 `{colors.canvas}`，文字 `{colors.primary}`，类型 `{typography.caption}`，圆角 `{rounded.sm}`。唯一使用 4px 角的情况。

**`media-frame`** — 包裹一张照片或插图的容器。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，类型 `{typography.caption}`，圆角 `{rounded.lg}`。

### 区域

**`band-neutral`** — 在铬灰色背景上独立设置的一栏。
- 背景 `{colors.chrome}`，文字 `{colors.ink-body}`，类型 `{typography.body}`，圆角 `{rounded.none}`。

**`band-blue`** — 浅蓝色变体。
- 背景 `{colors.band-blue}`，文字 `{colors.ink-body}`，类型 `{typography.body}`，圆角 `{rounded.none}`。

**`band-lavender`** — 最柔和的变体，用于产品页面。
- 背景 `{colors.band-lavender}`，文字 `{colors.ink-body}`，类型 `{typography.body}`，圆角 `{rounded.none}`。唯一一条上边缘呈曲线的带状区域。

**`sky-panel`** — 服务布局内的一个浅蓝色面板。
- 背景 `{colors.sky}`，文字 `{colors.ink}`，字体 `{typography.body}`，圆角 `{rounded.none}`。

**`footer`** — 链接列和法律条文区域。
- 背景 `{colors.band}`，文字 `{colors.ink-nav}`，字体 `{typography.nav-link}`，圆角 `{rounded.none}`。首页上最大的单一非白色界面区域。

### 示例（示意性）

> 套件镜像演示界面。这些不是品牌原生组件——它们是下游消费者重新包装的十种 SaaS UI 模式，此处使用该品牌的原生组件进行标注，以确保每个示例界面都符合文档规范，而非模板默认值。

**`ex-pricing-tier`** — 画布底图上的一个层级卡片，带有 `{colors.hairline}` 边框，`{rounded.md}` 角度和 `{spacing.giant}` 内部样式。

**`ex-pricing-tier-featured`** — 推广层级，极性反转至 `{colors.ink}`，文字为 `{colors.on-primary}`。

**`ex-product-selector`** — 产品包含内容摘要卡片，因为该品牌销售的是企业级软件而非可配置商品。`{rounded.md}` 在 `{spacing.giant}`。

**`ex-cart-drawer`** — 一个订阅摘要，行项目之间使用 `{colors.hairline}` 边框，呼应服务页面中以细线分隔的特性网格。

**`ex-app-shell-row`** — 侧边栏导航行位于 `{rounded.md}`，通过 `{colors.primary}` 标记为激活状态——与激活产品标签使用的同一种蓝色。

**`ex-data-table-cell`** — 表格边框，带有 `{typography.subhead}` 表头覆盖 `{typography.caption}` 单元格，以及 `{colors.hairline}` 行边框，内边距为 `{spacing.xl} {spacing.wide}`。

**`ex-auth-form-card`** — 画布地面上的一个登录卡片，位于 `{rounded.md}`，房间内部为 `{spacing.giant}`。

**`ex-modal-card`** — 位于 `{rounded.lg}` 处的模态界面底面，处于媒体框的角落，内部为 `{spacing.max}`。

**`ex-empty-state-card`** — 位于 `{rounded.lg}` 的空状态框架，房间内部为 `{spacing.huge}`。

**`ex-toast`** — 位于 `{rounded.md}` 处的提示条，内边距为 `{spacing.xl} {spacing.wide}`，接近主按钮本身的尺寸比例。

## 设计建议与禁忌

> **中文导读**　应用到企业门户时，保持“白底企业蓝区块”的视觉层次。用于个人影展前，先复核信息密度与主操作的可见性。

### 做
- 保留 `{colors.primary}` 用于具有交互行为的元素 —— 按钮、内联链接、当前激活的标签页 —— 其余元素保持中性。
- 使用全宽条带分隔区域，而非边框或阴影。这些条带是该布局的标点。
- 所有条带必须保持正方形。`{rounded.none}` 在全宽下才构成一个区域的视觉完整性。
- 在小尺寸下使用字重轴。`{typography.list-item}` 在 350 处，`{typography.nav-link}` 在 400 处，两者尺寸相同是刻意设计。
- 标题使用真正的 `{colors.ink}` 黑色，正文内容下移至 `{colors.ink-body}` 蓝灰色。色调变化体现层级关系。
- 保持 chrome 为 `{colors.ink-nav}` 灰色，使导航文本在视觉上与内容文本区分开来。
- 控件上限为 `{rounded.md}`，媒体内容上限为 `{rounded.lg}`。
- 让产品插图承担阴影效果。图像内部浮动的 UI 卡片是在表现界面，而非装饰某个区域。

### 不做
- 不对按钮或卡片进行层级提升。该系统中的深度由条带和渐变构成，而非阴影。
- 不要对全宽度区域进行圆角处理。它会变成卡片，带状节奏将被破坏。
- 不要引入第二种强调色。`{colors.sky}` 和 `{colors.navy}` 仅适用于特定界面，不具备通用性。
- 不要把正文内容设置为 `{colors.ink-nav}`。那种灰色属于铬色系；内容文本使用 slate 级别。
- 不要把字重范围简化为 400 和 700。丢失 350 和 500 会削弱 14 到 16px 带状区域中三个独立的角色。
- 不要添加字距。该字体在这些尺寸下已按计量标准进行优化，无需调整。
- 不要将产品插图裁剪到统一的宽高比。每个构图都根据其表达内容进行尺寸调整。
- 不要让首屏主视觉和内容区域相邻而无白色间隔。节奏依赖于彩色区域之间返回的白色空间。

## 设计词元原值

```yaml
---
version: alpha
name: SAP Analysis
description: An analysis of SAP's design language — an enterprise system that keeps almost everything on white and spends its structure on two greys and one blue. The chrome is deliberately quiet, a 60px light-grey bar over a product tab rail, so the page reads as an application frame rather than a marketing surface. Depth comes from broad flat bands rather than shadow, corners stay at 8px on controls and 12px on media, and the brand's own variable typeface carries a 350-to-700 weight range that lets a 15px list item and a 15px nav link read as different classes of text at the same size.

colors:
  primary: "#0057d2"
  primary-deep: "#0040b0"
  on-primary: "#ffffff"
  navy: "#022879"
  sky: "#6bc0ff"
  canvas: "#ffffff"
  chrome: "#f5f6f7"
  band: "#eaecee"
  band-blue: "#ebf8ff"
  band-lavender: "#f7f4ff"
  ink: "#000000"
  ink-lead: "#3c3c3c"
  ink-body: "#223548"
  ink-list: "#354a5f"
  ink-meta: "#475e75"
  ink-nav: "#545454"
  hairline: "#475e75"

typography:
  display:
    fontFamily: 72 Brand Variable
    fontSize: 57px
    fontWeight: 700
    lineHeight: 62.7px
    letterSpacing: 0
  hero-title:
    fontFamily: 72 Brand Variable
    fontSize: 36px
    fontWeight: 500
    lineHeight: 39.6px
    letterSpacing: 0
  section-title:
    fontFamily: 72 Brand Variable
    fontSize: 32px
    fontWeight: 500
    lineHeight: 35.2px
    letterSpacing: 0
  lead:
    fontFamily: 72 Brand Variable
    fontSize: 28px
    fontWeight: 400
    lineHeight: 30.8px
    letterSpacing: 0
  subhead:
    fontFamily: 72 Brand Variable
    fontSize: 20px
    fontWeight: 500
    lineHeight: 22px
    letterSpacing: 0
  body-lg:
    fontFamily: 72 Brand Variable
    fontSize: 20px
    fontWeight: 400
    lineHeight: 30px
    letterSpacing: 0
  body:
    fontFamily: 72 Brand Variable
    fontSize: 18px
    fontWeight: 400
    lineHeight: 27px
    letterSpacing: 0
  button:
    fontFamily: 72 Brand Variable
    fontSize: 16px
    fontWeight: 500
    lineHeight: 17.6px
    letterSpacing: 0
  link:
    fontFamily: 72 Brand Variable
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0
  nav-link:
    fontFamily: 72 Brand Variable
    fontSize: 15px
    fontWeight: 400
    lineHeight: 21px
    letterSpacing: 0
  list-item:
    fontFamily: 72 Brand Variable
    fontSize: 15px
    fontWeight: 350
    lineHeight: 21px
    letterSpacing: 0
  caption:
    fontFamily: 72 Brand Variable
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
    letterSpacing: 0

rounded:
  none: 0px
  sm: 4px
  md: 8px
  lg: 12px

spacing:
  xxs: 2px
  xs: 3px
  sm: 8px
  md: 9px
  lg: 10px
  xl: 12px
  xxl: 15px
  wide: 16px
  section: 20px
  giant: 24px
  max: 32px
  huge: 40px
  hero: 48px
  band: 56px
  page: 72px

components:
  nav-bar:
    backgroundColor: "{colors.chrome}"
    textColor: "{colors.ink-nav}"
    typography: "{typography.nav-link}"
    rounded: "{rounded.none}"
    height: 60

  nav-link:
    backgroundColor: "{colors.chrome}"
    textColor: "{colors.ink-nav}"
    typography: "{typography.nav-link}"
    rounded: "{rounded.none}"

  product-tab:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-nav}"
    typography: "{typography.caption}"
    rounded: "{rounded.none}"
    height: 32

  product-tab-active:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.subhead}"
    rounded: "{rounded.none}"
    height: 44

  breadcrumb:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-nav}"
    typography: "{typography.nav-link}"
    rounded: "{rounded.none}"
    height: 17

  hero-band:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    height: 450

  hero-title:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.on-primary}"
    typography: "{typography.hero-title}"
    rounded: "{rounded.none}"
    height: 40

  hero-display:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display}"
    rounded: "{rounded.none}"
    height: 188

  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 12px 14px
    height: 44

  button-outline:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary-deep}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 8px 9px

  button-floating:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption}"
    rounded: "{rounded.md}"
    padding: 16px 20px
    height: 58

  section-heading:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.section-title}"
    rounded: "{rounded.none}"
    height: 35

  lead-paragraph:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-lead}"
    typography: "{typography.lead}"
    rounded: "{rounded.none}"

  body-copy:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-body}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"

  feature-title:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.subhead}"
    rounded: "{rounded.none}"
    height: 22

  list-item:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-list}"
    typography: "{typography.list-item}"
    rounded: "{rounded.none}"
    height: 38

  meta-note:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-meta}"
    typography: "{typography.caption}"
    rounded: "{rounded.none}"

  text-link:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.link}"
    rounded: "{rounded.none}"

  media-frame:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    rounded: "{rounded.lg}"

  inline-anchor:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.caption}"
    rounded: "{rounded.sm}"

  band-neutral:
    backgroundColor: "{colors.chrome}"
    textColor: "{colors.ink-body}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"

  band-blue:
    backgroundColor: "{colors.band-blue}"
    textColor: "{colors.ink-body}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"

  band-lavender:
    backgroundColor: "{colors.band-lavender}"
    textColor: "{colors.ink-body}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"

  footer:
    backgroundColor: "{colors.band}"
    textColor: "{colors.ink-nav}"
    typography: "{typography.nav-link}"
    rounded: "{rounded.none}"

  sky-panel:
    backgroundColor: "{colors.sky}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"

  navy-hero:
    backgroundColor: "{colors.navy}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"

  # ─── Examples (illustrative) ───
  ex-pricing-tier:
    description: "Tier card on the canvas ground with a hairline rule and an 8px corner."
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.md}"
    padding: "{spacing.giant}"
  ex-pricing-tier-featured:
    description: "Promoted tier, polarity-flipped onto the ink fill."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
    padding: "{spacing.giant}"
  ex-product-selector:
    description: "What's-included summary card, since the brand sells enterprise software rather than configurable goods."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.giant}"
  ex-cart-drawer:
    description: "Subscription summary with hairline-ruled line items, echoing the services feature grid."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.giant}"
    item-divider: "{colors.hairline}"
  ex-app-shell-row:
    description: "Sidebar nav row; the active state is marked by the same blue the active product tab uses."
    backgroundColor: "{colors.canvas}"
    activeIndicator: "{colors.primary}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl} {spacing.wide}"
  ex-data-table-cell:
    description: "Table chrome with subhead headers over caption cells and hairline row rules."
    headerBackground: "{colors.canvas}"
    headerTypography: "{typography.caption}"
    bodyTypography: "{typography.body}"
    cellPadding: "{spacing.xl} {spacing.wide}"
    rowBorder: "{colors.hairline}"
  ex-auth-form-card:
    description: "Sign-in card on the canvas ground with the brand's control chrome inside."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.giant}"
  ex-modal-card:
    description: "Modal dialog surface at the media frame's 12px corner."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.max}"
  ex-empty-state-card:
    description: "Empty-state frame on the canvas ground."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.huge}"
    captionTypography: "{typography.body}"
  ex-toast:
    description: "Toast surface close to the primary button's own proportions."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl} {spacing.wide}"
    typography: "{typography.body}"

---
```
