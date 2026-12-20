# Oura · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　暖纸色配合衬线标题，指环轮廓与圆形进度相互呼应。解释性文字保持克制。

Oura 的网页呈现如同一本印刷的野外日记学会了呼吸。默认界面底色为温暖的纸本米色（`{colors.canvas}` — #f7f1e8），而非白色，所有元素都以此为基底，留出充足的留白：大标题采用轻盈高对比度的衬线字体，你实际阅读的内容则使用沉稳的粗黑无衬线字体，搭配全幅生活方式摄影，承担了大部分情感表达。与普通健康科技网站追求渐变和玻璃态设计不同，Oura 选择克制——采用平面填充、极细的线条规则，以及各部分之间漫长的垂直留白。

系统运行三个 surface“世界”。**奶油世界**（`{colors.canvas}`）是营销与编辑内容的主基地。**墨色世界**（`{colors.ink-band}` / `{colors.ink-band-soft}`）是一个接近黑色的舞台，专用于页脚和“新闻动态”区域，其中奶油色卡片如同剪报般漂浮在暗色背景上。**银色世界**（`{colors.surface-grey}` → `{colors.silver}`）是一种冷调的金属灰色渐变，仅用于产品展示页面，其中环形元素如同珠宝般被拍摄呈现。

色彩纪律是核心特征。整个配色以大地色系为主——芥末色与金色（`{colors.gold}`，`{colors.ochre}`）、黏土色与浓缩咖啡（`{colors.clay}`，`{colors.espresso}`）、橄榄色与鼠尾草色（`{colors.forest}`，`{colors.sage}`），这些仅作为强调色带、插画和数据可视化呈现，绝不会用于按钮。按钮则有一个明确的例外：**行动蓝**（`{colors.primary}` — #2a72de），仅用于关键转化时刻（“探索”、“查看全部产品”）。温暖的品牌中性色 `{colors.stone}`（#4a4741）承担着低调的角色——品牌标识、编辑型胶囊按钮、表单字段、轮廓线和链接，从而让蓝色无需与其他颜色竞争。

**关键特性：**
- 温暖纸张画布（`{colors.canvas}`）作为默认界面底色，而非白色——奶油色是品牌的静止状态。
- 两种字体的语气：`{typography.display}`（Editorial New，一种轻量高对比度衬线字体）用于标题，`{typography.body}`（AkkuratLL，一种中性粗体无衬线字体）用于正文阅读
- 一种明确的**行动蓝色**（`{colors.primary}`），严格仅用于主操作按钮；所有其他按钮采用暖中性色 `{colors.stone}` 或米色
- 一组大地色系强调色——芥末黄、红土色、橄榄绿——用于分组、插画和数据可视化，刻意不用于按钮
- 完全圆角的胶囊形按钮（`{rounded.full}`）与柔和圆角的卡片（`{rounded.lg}`）以及大圆角的产品图片（`{rounded.xl}`）形成对比
- 三个表面世界以可预测的节奏循环：奶油色编辑区 → 黑色新闻/页脚区域 → 银色产品展示区。
- 以摄影为优先的层级结构：全幅图像先行，UI元素退居至极细的边框与静默标签。

## 配色

> **中文导读**　先看主色 `#2a72de`，再对照以下色值在背景、文字和操作中的分工。`primary`（#2a72de）、`on-primary`（#ffffff）、`stone`（#4a4741）、`on-stone`（#ffffff）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#2a72de` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `stone` | `#4a4741` | `专用色，参照下文` |
| `on-stone` | `#ffffff` | `对应背景上的前景色` |
| `clay` | `#6b443d` | `专用色，参照下文` |
| `espresso` | `#39221e` | `专用色，参照下文` |
| `gold` | `#af751b` | `专用色，参照下文` |
| `ochre` | `#bc924c` | `专用色，参照下文` |
| `gold-soft` | `#ddaa61` | `专用色，参照下文` |
| `gold-pale` | `#ddbe78` | `专用色，参照下文` |
| `gold-deep` | `#684d07` | `专用色，参照下文` |
| `forest` | `#224228` | `专用色，参照下文` |
| `olive` | `#5c6f5d` | `专用色，参照下文` |
| `sage` | `#849671` | `专用色，参照下文` |
| `sage-mute` | `#7b886d` | `专用色，参照下文` |
| `sage-pale` | `#ced4b8` | `专用色，参照下文` |
| `canvas` | `#f7f1e8` | `画布` |
| `surface` | `#ffffff` | `界面表面` |
| `surface-grey` | `#ececec` | `界面表面` |
| `silver` | `#cccac7` | `专用色，参照下文` |
| `ink-band` | `#000000` | `文字与图形` |
| `ink-band-soft` | `#19191c` | `文字与图形` |
| `ink` | `#1c1b1a` | `文字与图形` |
| `ash` | `#838280` | `专用色，参照下文` |
| `mute` | `#a8a5a0` | `专用色，参照下文` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `hairline` | `#e1dcd3` | `细边线` |
| `error` | `#e33a22` | `错误` |

> 分析的源页面：首页、Oura手环 5 产品页、活动与运动页面，以及临床与科学专家页面。以下配色方案将这四个页面统一为一个系统。

### 品牌与强调色
- **行动蓝** (`{colors.primary}` — #2a72de)：唯一的转化色。填充主操作按钮（“探索”、“查看全部产品”）的胶囊形按钮，使用 `{colors.on-primary}` 字体。仅用于此场景，不用于链接，也不用于强调色。
- **石色** (`{colors.stone}` — #4a4741): 温暖的棕褐色品牌中性色。承载品牌标志、次要/编辑型胶囊按钮、表单字段填充、圆形图标轮廓以及默认链接颜色。这种颜色让 Oura 体现出“Oura”的感觉。
- **黏土色** (`{colors.clay}` — #6b443d): 暖调的红褐色，用于强调带和内容卡片（例如活动页面的“你的 Oura 活动得分”带）。
- **浓缩咖啡色** (`{colors.espresso}` — #39221e): 最深的棕色，用于深色强调填充和在金色背景上的丰富文字。
- **金色** (`{colors.gold}` — #af751b) / **赭石色** (`{colors.ochre}` — #bc924c) / **浅金色** (`{colors.gold-soft}` — #ddaa61) / **淡金色** (`{colors.gold-pale}` — #ddbe78) / **深金色** (`{colors.gold-deep}` — #684d07): 橄榄色渐变系列。用于温暖插画、活动环仪表卡片以及得分数据可视化。
- **森林色** (`{colors.forest}` — #224228) / **橄榄色** (`{colors.olive}` — #5c6f5d) / **鼠尾草绿** (`{colors.sage}` — #849671) / **哑光鼠尾草绿** (`{colors.sage-mute}` — #7b886d) / **浅鼠尾草绿** (`{colors.sage-pale}` — #ced4b8): 橄榄色渐变系列，用于平静的强调带、插画以及次要数据可视化。

### 界面底色
- **画布色** (`{colors.canvas}` — #f7f1e8): 所有编辑类和营销界面的标志性温暖纸张背景色。
- **界面底色** (`{colors.surface}` — #ffffff): 纯白色，用于提升层级的卡片、奶油色背景上的输入框，以及人物卡片上的圆形“+”叠加按钮。
- **浅灰** (`{colors.surface-grey}` — #ececec): 产品页渐变的浅色端，以及轻量级功能区域的填充色。
- **银色** (`{colors.silver}` — #cccac7): 用于产品展示页的冷灰色，以及选中标签边框。
- **墨线带** (`{colors.ink-band}` — #000000): 底部栏/新闻带的真正黑色背景。
- **墨线带柔和** (`{colors.ink-band-soft}` — #19191c): 用于底部区域背景的近黑色，比纯黑略浅一些。
- **边框线** (`{colors.hairline}` — #e1dcd3)：在奶油色背景上呈现的暖色调 1px 分割线（低透明度墨色晕染在画布上）。

### 文字
- **墨色** (`{colors.ink}` — #1c1b1a): 奶油色背景上的主要标题和正文文本。
- **石色** (`{colors.stone}` — #4a4741): 奶油色背景上的次要文本和编辑性强调内容。
- **灰调** (`{colors.ash}` — #838280): 用于元信息文本、名字下的标题以及功能说明的低调灰色。
- **中性灰** (`{colors.mute}` — #a8a5a0): 用于最安静的说明文字，以及深色区域上的次要文本。
- **深色背景文字** (`{colors.on-dark}` — #ffffff): 在墨色和银色背景上显示的文本和图标。

### 语义色
- **错误状态** (`{colors.error}` — #e33a22): 表单字段的验证和聚焦错误状态（例如聚焦邮箱字段的边框）。

## 字体排版

> **中文导读**　标题样张使用 `Editorial New`，字号 `110px`，字重 `300`，行高 `1.05`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display` | `Editorial New` | `110px` | `300` | `1.05` | `0` |
| `display-2` | `Editorial New` | `80px` | `300` | `1.1` | `0` |
| `heading-1` | `Editorial New` | `68px` | `300` | `1.1` | `0` |
| `heading-2` | `Editorial New` | `40px` | `300` | `1.15` | `0` |
| `heading-3` | `AkkuratLL` | `40px` | `400` | `1.25` | `0` |
| `title` | `AkkuratLL` | `32px` | `400` | `1.25` | `0` |
| `lead` | `Editorial New` | `24px` | `100` | `1.25` | `0` |
| `body-lg` | `AkkuratLL` | `20px` | `400` | `1.5` | `0` |
| `body` | `AkkuratLL` | `18px` | `400` | `1.5` | `0` |
| `body-sm` | `AkkuratLL` | `16px` | `400` | `1.5` | `0` |
| `button` | `AkkuratLL` | `16px` | `600` | `1` | `0` |
| `ui` | `AkkuratLL` | `14px` | `400` | `1.4` | `0` |
| `caption` | `AkkuratLL` | `13px` | `400` | `1.4` | `0` |
| `eyebrow` | `AkkuratLL` | `12px` | `700` | `1.2` | `1px` |

### 字体族
两大家族承载整个系统，它们之间的张力就是关键。

- **Editorial New** (`{typography.display}`, `{typography.heading-1}`, `{typography.heading-2}`, `{typography.lead}`): 一种轻盈、高对比度的过渡衬线字体，用于显示标题、栏目标题以及偶尔的轻衬线引言段落。字重为 100 和 300，因此在大尺寸下显得优雅而非沉重。活动页面中以斜体形式展示（"move *count*"）以呈现手写编辑的风格。
- **AkkuratLL** (`{typography.heading-3}` 到 `{typography.caption}`): 一种中性瑞士哥特体，承担所有实际的阅读工作——副标题、正文、UI标签、按钮、图注。字重为 300 / 400 / 600 / 700。

### 层级

| Token | 家族 | 尺寸 | 字重 | 行高 | 用途 |
|---|---|---|---|---|---|
| `{typography.display}` | Editorial New | 110px | 300 | 1.05 | 首屏主视觉标题（"Subtle. Power."） |
| `{typography.display-2}` | Editorial New | 80px | 300 | 1.1 | 次页显示标题 |
| `{typography.heading-1}` | Editorial New | 68px | 300 | 1.1 | 大页面标题 |
| `{typography.heading-2}` | Editorial New | 40px | 300 | 1.15 | 栏目标题 |
| `{typography.heading-3}` | AkkuratLL | 40px | 400 | 1.25 | 非栏目标题 / 大型数据 |
| `{typography.title}` | AkkuratLL | 32px | 400 | 1.25 | 卡片标题、小节标题 |
| `{typography.lead}` | Editorial New | 24px | 100 | 1.25 | 轻衬线引言 / 引言段落 |
| `{typography.body-lg}` | AkkuratLL | 20px | 400 | 1.5 | 加粗正文内容 |
| `{typography.body}` | AkkuratLL | 18px | 400 | 1.5 | 默认正文文字 |
| `{typography.body-sm}` | AkkuratLL | 16px | 400 | 1.5 | 密集型正文、链接、表单文字 |
| `{typography.button}` | AkkuratLL | 16px | 600 | 1 | 按钮标签 |
| `{typography.ui}` | AkkuratLL | 14px | 400 | 1.4 | 导航链接、标签页、辅助 UI |
| `{typography.caption}` | AkkuratLL | 13px | 400 | 1.4 | 标题、脚注 |
| `{typography.eyebrow}` | AkkuratLL | 12px | 700 | 1.2 | 小写大写过线（“新闻动态”、“精选文章”） |

### 排版原则
- 用于营造氛围的衬线字体，用于呈现事实的无衬线字体。`{typography.display}` 及其同类仅在大字号下出现，此时高描边对比度可读且具表现力；在阅读尺寸下全部使用 `{typography.body}`。
- 薄体展示字重。大型衬线标题依赖于字重 100–300，因此层级关系由尺寸而非粗细决定。
- 沉静的过线。部分章节语境通过 `{typography.eyebrow}`（大写、轻字距）设定，而非使用过于强烈的强调。

### 关于字体替代方案
两个字体均为自有版权。在开源版本中，将 **Editorial New** 替换为 **Fraunces** 或 **Newsreader**（均为高对比度衬线字体——设置光学尺寸较高、字重较低，以匹配细体显示效果），并将 **AkkuratLL** 替换为 **Inter** 或 **Hanken Grotesk**（中性无衬线字体，具有相似的x高度）。替换时，略微提高显示行高（Fraunces 比 Editorial New 略高），正文字距保持在 0。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（4px）、`xs`（8px）、`sm`（12px）、`md`（16px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `4px` |
| `xs` | `8px` |
| `sm` | `12px` |
| `md` | `16px` |
| `lg` | `24px` |
| `xl` | `32px` |

### 间距系统
- **基础单位**：8px。
- **字体单元**：`{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 24px · `{spacing.xl}` 32px。
- 卡片内部间距为 `{spacing.lg}`；紧凑的实用组件组（表单内边距、芯片内边距）为 `{spacing.sm}`–`{spacing.md}`。各板块之间的节奏刻意保持较大——长条空白奶油色间距分隔内容区块，让图片和标题得以呼吸。

### 网格与容器
- 内容在宽幅最大宽度内居中对齐，全屏图片延伸至视口边缘。
- 卡片网格为 3 列（人物卡片、优势三联）和 4 列（新闻/专家轮播），在窄屏上向 1 列收缩。
- 产品页面交替呈现居中单列展示与边缘到边缘的媒体内容。

### 空白空间设计哲学
空白奶油是一种设计元素，而非剩余空间。各部分之间的大空白将相关内容分组，并像章节一样引导滚动。UI 边框保持极简，使视线聚焦在图像和标题上。

### 响应式策略

#### 断点
| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 台式机 | ≥ 1280px | 全多列网格布局，水平导航，大字号文本 |
| 笔记本 | 1024–1279px | 栏间距略微收紧，结构相同 |
| 平板 | 768–1023px | 4列网格 → 2列，导航开始压缩 |
| 手机 | ≤ 767px | 单列堆叠，汉堡菜单导航，字号缩小 (110px → ~48px)，胶囊型CTA扩展至全宽 |

(在提取的媒体查询数据中观察到断点阶梯为 1280 → 1024 → 896 → 768 → 600 → 480 → 320px。)

#### 触摸目标
胶囊按钮 (`button-primary`, `button-secondary`) 和圆形图标按钮 (`button-icon-circular`) 的尺寸便于触控操作；触控场景下交互控件保持最小 44×44px。轮播箭头和“+”人卡片按钮均为圆形且手指大小。

#### 压缩策略
- 水平导航在平板断点以下折叠为汉堡菜单；购物车和品牌标识保持不变。
- 多列卡片网格从 4列 → 2列 → 1列折叠。
- 银色产品展示在所有尺寸下保持居中单列媒体，仅调整图像尺寸。
- 底部链接列从 4 列行重新排列为堆叠组。

#### 图片行为
摄影为全屏覆盖且具有艺术指导，常在移动端实现边缘到边缘。产品图片使用大圆角边框 (`{rounded.xl}`)；编辑类图片通常为无圆角全屏覆盖。图片在内容进入视口时懒加载。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 — 平面 | 无阴影；通过色彩世界转换或 `{colors.hairline}` 规则实现分离 | 默认为米色；大多数页面部分 |
| 1 — 静止卡片 | 非常柔和、低透明度的投影阴影 | 黑色带上的新闻卡片、技术规格卡片 |
| 2 — 浮动 | 稍深、更扩散的柔和阴影 | 产品展示媒体卡片、提升内容卡片 |
| 3 — 覆盖层 | 强烈扩散阴影 + 半透明遮罩 | 弹窗 / 对话框（罕见） |

深度表现克制。在米色背景下，各部分通过表面世界转换（米色 → 黑色 → 银色）及细线分隔实现区分，而非使用强烈层级。出现阴影时均为柔和、温暖且低透明度——绝不会出现硬边或高对比度。

### 装饰性深度
深度主要来自**摄影**（全屏生活方式图像、银色舞台上的加工产品渲染）以及**温暖的强调色带**（`{colors.clay}`、`{colors.gold}`系列），这些色带会推远或拉近某个区域。在商品页面的产品图像后方，会呈现细微的径向光晕，使环形图案脱离灰色背景。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（4px）、`sm`（8px）、`md`（12px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `4px` |
| `sm` | `8px` |
| `md` | `12px` |
| `lg` | `24px` |
| `xl` | `40px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 全屏图像、色带、导航栏 |
| `{rounded.xs}` | 4px | 小型功能芯片、紧凑控件 |
| `{rounded.sm}` | 8px | 小型卡片、徽章、列表项 |
| `{rounded.md}` | 12px | 表单字段（邮箱输入） |
| `{rounded.lg}` | 24px | 内容卡片、人物卡片、新闻卡片 |
| `{rounded.xl}` | 40px | 商品页面上的大尺寸产品图像卡片 |
| `{rounded.full}` | 9999px | 胶囊按钮、标签页、圆形图标按钮、状态徽章 |

### 摄影几何
产品与生活方式图像采用宽裕且圆角柔和的设计：产品卡片使用`{rounded.xl}`，编辑类与人物图像使用`{rounded.lg}`，或全屏展示且无圆角。人物卡片为近人像矩形，角落设有小型圆形“+”操作提示。状态数值（"99%"、"95%"、"90%"）呈完美圆形（`{rounded.full}`）显示。

## 组件与状态

> **中文导读**　以 `nav-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“查看一周活动环”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `nav-bar` | `背景色 {colors.canvas} · 文字色 {colors.stone} · 排版 {typography.ui} · 圆角 {rounded.none}` |
| `announcement-bar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.eyebrow} · 圆角 {rounded.none}` |
| `hero` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display} · 圆角 {rounded.none}` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.full}` |
| `button-secondary` | `背景色 {colors.stone} · 文字色 {colors.on-stone} · 排版 {typography.button} · 圆角 {rounded.full}` |
| `button-on-dark` | `背景色 {colors.canvas} · 文字色 {colors.stone} · 排版 {typography.button} · 圆角 {rounded.full}` |
| `button-outline` | `背景色 {colors.ink-band} · 文字色 {colors.on-dark} · 边框色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.full}` |
| `button-outline-stone` | `背景色 {colors.canvas} · 文字色 {colors.stone} · 边框色 {colors.stone} · 排版 {typography.button} · 圆角 {rounded.full}` |
| `button-icon-circular` | `背景色 {colors.surface} · 文字色 {colors.stone} · 边框色 {colors.hairline} · 圆角 {rounded.full}` |
| `text-input` | `背景色 {colors.stone} · 文字色 {colors.on-stone} · 排版 {typography.body-sm} · 圆角 {rounded.md}` |
| `text-input-focused` | `背景色 {colors.surface} · 文字色 {colors.ink} · 边框色 {colors.error} · 排版 {typography.body-sm} · 圆角 {rounded.md}` |
| `feature-card` | `背景色 {colors.surface} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `feature-card-elevated` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `product-card` | `背景色 {colors.surface-grey} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.xl}` |
| `person-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.lg}` |
| `stat-badge` | `背景色 {colors.canvas} · 文字色 {colors.stone} · 排版 {typography.title} · 圆角 {rounded.full}` |
| `pill-tab` | `背景色 {colors.canvas} · 文字色 {colors.stone} · 边框色 {colors.silver} · 排版 {typography.ui} · 圆角 {rounded.full}` |
| `eyebrow-label` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.eyebrow} · 圆角 {rounded.none}` |
| `news-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `footer` | `背景色 {colors.ink-band-soft} · 文字色 {colors.on-dark} · 排版 {typography.body-sm} · 圆角 {rounded.none}` |
| `ex-pricing-tier` | `description Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface. · 背景色 {colors.surface} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `ex-pricing-tier-featured` | `description Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode). · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `ex-product-selector` | `description Color/size picker chrome — fashion / DTC variant selector. · 背景色 {colors.surface} · 圆角 {rounded.lg} · 内边距 {spacing.md}` |
| `ex-cart-drawer` | `description Shopping cart drawer — DTC / fashion brand actual cart chrome. · 背景色 {colors.surface} · 圆角 {rounded.lg} · 内边距 {spacing.lg} · item-divider {colors.hairline}` |
| `ex-app-shell-row` | `description Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.sm} · 内边距 {spacing.sm} {spacing.md}` |
| `ex-data-table-cell` | `description Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm. · headerBackground {colors.surface} · 表头排版 {typography.eyebrow} · 正文排版 {typography.body-sm} · cellPadding {spacing.sm} {spacing.md} · rowBorder {colors.hairline}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside. · 背景色 {colors.surface} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as feature-card with elevated shadow. · 背景色 {colors.surface} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `ex-empty-state-card` | `description Empty-state illustration frame. · 背景色 {colors.surface} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · 图注排版 {typography.body}` |
| `ex-toast` | `description Toast notification surface — feature-card shape + medium shadow. · 背景色 {colors.surface} · 圆角 {rounded.lg} · 内边距 {spacing.sm} {spacing.md} · 排版 {typography.body-sm}` |

> 仅记录默认状态和（真正提取的）激活/按下状态。变体以独立的`components:`条目存在于前文部分。

### 导航

**`nav-bar`** — 顶部导航，背景为米色
- 背景 `{colors.canvas}`，链接使用 `{colors.stone}` 字体，字重 `{typography.ui}`，无圆角。插槽：OURA 标识（左侧，`{colors.stone}`），中间下拉菜单链接（商店、你的健康、为何选择 Oura、面向组织），购物车图标（右侧）。紧贴米色画布，无分隔线，直到滚动才出现分隔。

**`announcement-bar`** — 顶部促销条
- 全宽米色条位于导航上方，居中显示 `{typography.eyebrow}` 字体，颜色为 `{colors.ink}`（例如：免费试用优惠文案）。无圆角，无背景渐变——视觉上呈现为纸张的顶部边缘。

### 首屏主视觉

**`hero`** — 页面开场语句
- 米色背景，`{typography.display}` 无衬线标题，字体 `{colors.ink}`（首页：“低调。强大。”），上方有一个小型无衬线副标题，下方是一个单个 `button-primary` 蓝色胶囊按钮 CTA。常与占据全屏的产品/生活方式摄影图片叠加在标题下方。

### 按钮

**`button-primary`** — 主要转化 CTA
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，字重 `{typography.button}`，完全圆角（`{rounded.full}`）。界面中唯一的蓝色。用于“探索”和“查看全部产品”。

**`button-secondary`** — 编辑内容/次要操作
- 背景 `{colors.stone}`，文字 `{colors.on-stone}`，字重 `{typography.button}`，圆角 `{rounded.full}`。温暖中性色的胶囊按钮，用于内容类操作（“为何选择 Oura”、“使用方式”）。

**`button-on-dark`** — 深色背景上的米色胶囊
- 背景 `{colors.canvas}`，文字 `{colors.stone}`，`{typography.button}`，`{rounded.full}`。用于“阅读更多”及悬浮在黑色新闻带上的卡片操作。 （提取按钮变体：奶油填充，石色文字，全圆角。）

**`button-outline`** — 暗色/照片背景上的轮廓胶囊按钮
- 透明覆盖 `{colors.ink-band}`，1px `{colors.on-dark}` 边框，白色文字，`{rounded.full}`。用于在暗色图像上低强调的操作。

**`button-outline-stone`** — 奶油背景上的轮廓胶囊按钮
- 奶油背景，1px `{colors.stone}` 边框，`{colors.stone}` 文字，`{rounded.full}`。在纸面画布上的低强调操作。

**`button-icon-circular`** — 圆形图标控件
- 圆形（`{rounded.full}`）控件，用于轮播箭头和人物卡片“+”操作。两种风格：一个白色背景圆形（`{colors.surface}`），带有细边线用于“+”叠加，以及一个石色边框的圆形用于轮播箭头。

### 输入与表单

**`text-input`** — 新闻简报/邮箱输入框
- 背景 `{colors.stone}`，文字 `{colors.on-stone}`，`{typography.body-sm}`，圆角 `{rounded.md}`（12px），垂直方向约 8px，左侧 20px 的内边距，右侧带有提交操作提示。深棕填充使输入框看起来像是属于页脚的一部分，而非一个明亮的表单框。

**`text-input-focused`** — 聚焦/错误输入框
- 聚焦时输入框提升至浅色背景（`{colors.surface}`），文字 `{colors.ink}`，错误验证状态边框 `{colors.error}`。圆角保持为 `{rounded.md}`。

### 卡片与容器

**`feature-card`** — 内容/优势卡片
- 白色底面 (`{colors.surface}`)，`{colors.hairline}` 边框，`{colors.ink}` 文字，`{typography.body}`，圆角 `{rounded.lg}`，内边距 `{spacing.lg}`。奶油色背景上的默认柔和圆角内容容器。

**`feature-card-elevated`** — 浮动内容卡片
- 奶油色底面 (`{colors.canvas}`)，带有柔和的 Level-1/2 阴影，`{rounded.lg}`，内边距 `{spacing.lg}`。用于卡片浮于图像或黑色条带之上（如新闻剪辑、规格卡片）。

**`product-card`** — 产品展示媒体卡片
- 冷灰色底面 (`{colors.surface-grey}`)，大圆角 `{rounded.xl}` (40px)，包含一个银色台面上的机加工产品渲染图，通常在环形后方带有微妙的径向光晕。

**`person-card`** — 专家/领导力卡片
- 奶油色背景，头像带圆角 `{rounded.lg}`，角落处一个白色圆形 `button-icon-circular` "+"，姓名用 `{typography.body}`/`{typography.title}`，职位用 `{colors.ash}` `{typography.caption}`。出现在横向轮播中。

**`news-card`** — 黑色条带上的新闻剪辑
- 奶油色卡片 (`{colors.canvas}`) 浮于 `{colors.ink-band}` 上，`{colors.ink}` 文字，`{typography.body}`，`{rounded.lg}`，内边距 `{spacing.lg}`。包含一条出版物引述及一个圆形箭头链接。

### 标志性组件

**`stat-badge`** — 圆形数据读数
- 完美圆形 (`{rounded.full}`) 在奶油色背景上，大 `{typography.title}`/`{typography.heading-3}` 数字用 `{colors.stone}`，下方配有小说明（例如产品页面上的 "99% / 95% / 90%" 准确率数据）。

**`pill-tab`** — 产品选择标签页
- 全圆角 (`{rounded.full}`) 的水平选择器行中的标签；选中状态获得 `{colors.silver}`（2px）边框，标签文字为 `{typography.ui}`，`{colors.stone}` 文字在奶油色背景上。用于“日常健康监测”分类切换器。

**`eyebrow-label`** — 模块顶部标题
- 大写 `{typography.eyebrow}` 标签，使用 `{colors.ink}` 字体在米色背景上显示，无背景，标明模块上下文（“活动与移动”、“脉搏博客”、“精选文章”以小胶囊形式出现在图像旁）。

**`footer`** — 网站页脚
- 几乎为黑色的界面底色 (`{colors.ink-band-soft}`)，`{colors.on-dark}` 文字和 `{colors.mute}` 次要文字，`{typography.body-sm}`。包含 OURA 字标、一个新闻订阅 `text-input`、支付方式图标、一个 4 列的链接网格，以及语言胶囊。

### 示例（示意性）

> 自动推导的套件镜像演示界面 (`scripts/derive-examples-block.mjs`)。每个 `ex-*` 条目引用品牌原生组件，以便下游使用者 (`/preview-design`, `/generate-kit`) 一致地重新包装相同的 10 界面。

**`ex-pricing-tier`** — 默认定价层级卡片。复用功能卡片的边框样式，搭配品牌 canvas-soft 界面底色。
- 属性：`backgroundColor`, `textColor`, `borderColor`, `rounded`, `padding`

**`ex-pricing-tier-featured`** — 精选/突出层级 —— 极性反转的界面（浅色模式下为深色填充+浅色文字，深色模式下为浅色填充+深色文字）。
- 属性：`backgroundColor`, `textColor`, `rounded`, `padding`

**`ex-product-selector`** — 颜色/尺寸选择器外壳 — 时尚/直接面向消费者（DTC）变体选择器。
- 属性：`backgroundColor`, `rounded`, `padding`

**`ex-cart-drawer`** — 购物车抽屉 — DTC/时尚品牌实际购物车外壳。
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

> **中文导读**　应用到健康生活时，保持“暖纸衬线健康杂志”的视觉层次。用于高频交易前，先复核信息密度与主操作的可见性。

### 做
- 严格保留 `{colors.primary}` 用于主转化操作按钮——每个页面仅出现一个蓝色时刻，最多一次。
- 所有界面底色默认使用 `{colors.canvas}`（暖纸色），而非白色。白色 (`{colors.surface}`) 仅用于提升层级的卡片和输入框，不用于背景。
- 使用 `{colors.stone}` 作为字标、次要胶囊、轮廓线、表单填充和链接的字体——它是通用中性色。
- 大尺寸下，搭配 `{typography.display}`（细衬线体）与 `{typography.body}`（无衬线体）用于阅读；通过字号差异建立层级关系。
- 胶囊保持完全圆角 (`{rounded.full}`)，卡片采用柔和圆角 (`{rounded.lg}`)；仅在大产品图片中使用 `{rounded.xl}`。
- 让大地色渐变（金色、粘土色、橄榄色）出现在条带、插图和数据可视化中——以色块分段的形式随滚动节奏呈现。
- 为各部分留出充足的垂直空间；将空白奶油色视为结构元素。

### 不做
- 不要将 `{colors.primary}` 用于链接、强调色、图标或装饰填充——它必须仅用于主操作按钮。
- 不要把芥末/橄榄强调色用于按钮——它们属于界面底色和插画，绝不是操作动作。
- 不要把正文内容设置为 `{typography.display}`；这种细衬线字体仅用于展示，小字号时会变得难以阅读。
- 不要默认将背景设为白色——这会破坏温暖纸张的视觉身份。
- 不要添加厚重或棱角分明的阴影；此处的层级效果是柔和、温暖且透明度较低的。
- 不要让板块过于拥挤——压缩垂直节奏会破坏品牌所定义的宁静、编辑式节奏。

## 设计词元原值

```yaml
---
version: alpha
name: Oura Analysis
description: An analysis of Oura's design language — a warm-paper wellness system that pairs a high-contrast Editorial serif with a quiet grotesque sans, wraps every surface in a cream-and-earth palette drawn from mustard, clay and olive, and drives conversion with a single decisive action blue against otherwise calm, photography-led layouts.

colors:
  primary: "#2a72de"
  on-primary: "#ffffff"
  stone: "#4a4741"
  on-stone: "#ffffff"
  clay: "#6b443d"
  espresso: "#39221e"
  gold: "#af751b"
  ochre: "#bc924c"
  gold-soft: "#ddaa61"
  gold-pale: "#ddbe78"
  gold-deep: "#684d07"
  forest: "#224228"
  olive: "#5c6f5d"
  sage: "#849671"
  sage-mute: "#7b886d"
  sage-pale: "#ced4b8"
  canvas: "#f7f1e8"
  surface: "#ffffff"
  surface-grey: "#ececec"
  silver: "#cccac7"
  ink-band: "#000000"
  ink-band-soft: "#19191c"
  ink: "#1c1b1a"
  ash: "#838280"
  mute: "#a8a5a0"
  on-dark: "#ffffff"
  hairline: "#e1dcd3"
  error: "#e33a22"

typography:
  display:
    fontFamily: Editorial New
    fontSize: 110px
    fontWeight: 300
    lineHeight: 1.05
    letterSpacing: 0
  display-2:
    fontFamily: Editorial New
    fontSize: 80px
    fontWeight: 300
    lineHeight: 1.1
    letterSpacing: 0
  heading-1:
    fontFamily: Editorial New
    fontSize: 68px
    fontWeight: 300
    lineHeight: 1.1
    letterSpacing: 0
  heading-2:
    fontFamily: Editorial New
    fontSize: 40px
    fontWeight: 300
    lineHeight: 1.15
    letterSpacing: 0
  heading-3:
    fontFamily: AkkuratLL
    fontSize: 40px
    fontWeight: 400
    lineHeight: 1.25
    letterSpacing: 0
  title:
    fontFamily: AkkuratLL
    fontSize: 32px
    fontWeight: 400
    lineHeight: 1.25
    letterSpacing: 0
  lead:
    fontFamily: Editorial New
    fontSize: 24px
    fontWeight: 100
    lineHeight: 1.25
    letterSpacing: 0
  body-lg:
    fontFamily: AkkuratLL
    fontSize: 20px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body:
    fontFamily: AkkuratLL
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-sm:
    fontFamily: AkkuratLL
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  button:
    fontFamily: AkkuratLL
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1
    letterSpacing: 0
  ui:
    fontFamily: AkkuratLL
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  caption:
    fontFamily: AkkuratLL
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  eyebrow:
    fontFamily: AkkuratLL
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: 1px

rounded:
  none: 0px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 24px
  xl: 40px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px

components:
  # ─── Brand-native components (extracted) ───
  nav-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.stone}"
    typography: "{typography.ui}"
    rounded: "{rounded.none}"

  announcement-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.eyebrow}"
    rounded: "{rounded.none}"

  hero:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display}"
    rounded: "{rounded.none}"

  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"

  button-secondary:
    backgroundColor: "{colors.stone}"
    textColor: "{colors.on-stone}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"

  button-on-dark:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.stone}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"

  button-outline:
    backgroundColor: "{colors.ink-band}"
    textColor: "{colors.on-dark}"
    borderColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"

  button-outline-stone:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.stone}"
    borderColor: "{colors.stone}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"

  button-icon-circular:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.stone}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.full}"

  text-input:
    backgroundColor: "{colors.stone}"
    textColor: "{colors.on-stone}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"

  text-input-focused:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    borderColor: "{colors.error}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"

  feature-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"

  feature-card-elevated:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"

  product-card:
    backgroundColor: "{colors.surface-grey}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.xl}"

  person-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.lg}"

  stat-badge:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.stone}"
    typography: "{typography.title}"
    rounded: "{rounded.full}"

  pill-tab:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.stone}"
    borderColor: "{colors.silver}"
    typography: "{typography.ui}"
    rounded: "{rounded.full}"

  eyebrow-label:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.eyebrow}"
    rounded: "{rounded.none}"

  news-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"

  footer:
    backgroundColor: "{colors.ink-band-soft}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"

  # ─── Examples (illustrative, kit-mirror) ───
  # (derived in Step 7.5 by scripts/derive-examples-block.mjs)

  ex-pricing-tier:
    description: "Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface."
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  ex-pricing-tier-featured:
    description: "Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode)."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  ex-product-selector:
    description: "Color/size picker chrome — fashion / DTC variant selector."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.md}"
  ex-cart-drawer:
    description: "Shopping cart drawer — DTC / fashion brand actual cart chrome."
    backgroundColor: "{colors.surface}"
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
    headerBackground: "{colors.surface}"
    headerTypography: "{typography.eyebrow}"
    bodyTypography: "{typography.body-sm}"
    cellPadding: "{spacing.sm} {spacing.md}"
    rowBorder: "{colors.hairline}"
  ex-auth-form-card:
    description: "Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as feature-card with elevated shadow."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  ex-empty-state-card:
    description: "Empty-state illustration frame."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
    captionTypography: "{typography.body}"
  ex-toast:
    description: "Toast notification surface — feature-card shape + medium shadow."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.sm} {spacing.md}"
    typography: "{typography.body-sm}"

---
```
