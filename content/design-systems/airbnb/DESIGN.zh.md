# Airbnb · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

Airbnb 是以大幅摄影和宽松留白为特色的消费交易平台。页面底色为 **纯白色**（`{colors.canvas}` — #ffffff），标题和正文使用深近黑色墨水（`{colors.ink}` — #222222），所有主要的 CTA（如搜索按钮、心形收藏状态、行内品牌链接）均采用单一的 **Rausch**（`{colors.primary}` — #ff385c）色。主营销中没有次级品牌色——**Luxe 紫色**（`{colors.luxe}` — #460479）和 **Plus 玫瑰红**（`{colors.plus}` — #92174d）仅作为子品牌点缀，仅在 Airbnb Luxe / Plus 的特定场景中出现。

主字体为 **Airbnb Cereal VF**，这是 Airbnb 获授权使用的定制可变字体。备用字体为早期使用的 **Circular**，最后回退到系统字体栈。展示标题字号为 22–28px，字重 500–600，不采用金融或企业界面常用的 700+ 粗体。首页首屏的 h1“未来度假灵感”仅为 28px / 700。放在常见的 SaaS 页面中，这个标题会显得偏小。这里的视觉重心由城市拼贴和房源照片承担，无须加重标题。

形状语言是**柔和**的。按钮为 8px 圆角 (`{rounded.sm}`)，房源卡片为 ~14px (`{rounded.md}`)，搜索栏为完全胶囊形 (`{rounded.full}`)，心形收藏按钮和圆形搜索按钮为圆形 (`{rounded.full}`)，分类条的圆角为 32px (`{rounded.xl}`)。除正文网格本身外，几乎没有任何硬角——所有交互元素都是圆角的。

**关键特性：**
- 单一强调色：`{colors.primary}` (#ff385c — "Rausch") 负责所有主操作按钮、圆形搜索按钮、收藏状态和品牌标志。使用极为克制——大多数页面为 90% 白色 + 墨色，仅包含一到两个 Rausch 高光。
- 定制可变字体：`Airbnb Cereal VF`。显示字重为 500–700，正文为 400。这里有意控制字重——系统信任摄影来提供视觉重量。
- 顶部三项产品导航：房源、体验、服务——每个项目配有手绘 32px 图标，两个较新的产品带有 "NEW" 标签 (`{component.new-tag}`)。当前激活的标签使用下划线规则 (`{component.product-tab-active}`)。
- 胶囊形全局搜索栏：白色底色，完全圆角 (`{rounded.full}`)，用 1px 细线分割为 Where / When / Who 三个区域，末端为Rausch 色圆形搜索按钮 (`{component.search-orb}`)。
- 房源卡片以图片为主：采用宽高比矩形，四角采用 `{rounded.md}`，支持滑动的图片轮播，左上角显示“客人最爱”浮动徽章，右上角显示心形图标，下方依次为 4–5 行元数据。
- 专题下拉菜单（底部、语言选择器）为简洁的纯文本列，覆盖白色画布——无卡片背景，无阴影。
- 设计系统将层级阴影限制在一级（`box-shadow: rgba(0,0,0,0.02) 0 0 0 1px, rgba(0,0,0,0.04) 0 2px 6px, rgba(0,0,0,0.1) 0 4px 8px`）——用于悬停浮起的卡片和搜索/账户下拉菜单。
- 8px 基础间距系统，主要区块间距为 `{spacing.section}`（64px）——宽松但不空旷，避免呈现杂志式编辑风格；市场区内容密度要求每滚动显示更多卡片。

## 配色

### 品牌与强调色
- **Rausch**（`{colors.primary}` — #ff385c）：单一品牌色。用于主操作按钮背景（预订、继续）、搜索圆球、房源卡片的心形收藏按钮形状态，以及内联品牌链接。是消费者旅行中最易识别的颜色。
- **Rausch Active**（`{colors.primary-active}` — #e00b41）：点击/按下状态变体——饱和度稍高。用于 `{component.button-primary-active}`。
- **Rausch Disabled**（`{colors.primary-disabled}` — #ffd1da）：用于禁用操作按钮的浅色变体。
- **Luxe Purple** (`{colors.luxe}` — #460479): Airbnb Luxe 品牌的辅助色。仅出现在 Luxe 品牌界面中 —— 从不用于主营销内容。
- **Plus Magenta** (`{colors.plus}` — #92174d): Airbnb Plus 品牌的辅助色。范围与 Luxe 相同 —— 仅用于子产品场景。

### 界面底色
- **Canvas** (`{colors.canvas}` — #ffffff): 所有公开页面的默认背景。Airbnb 公共网页不提供深色模式。
- **Surface Soft** (`{colors.surface-soft}` — #f7f7f7): 最浅的填充色 —— 用于禁用字段、子导航悬停背景以及内联搜索过滤条。
- **Surface Strong** (`{colors.surface-strong}` — #f2f2f2): 稍重的填充色 —— 用于圆形图标按钮背景（例如面包屑返回箭头和房源工具栏按钮）。

### 边线与边框
- **Hairline** (`{colors.hairline}` — #dddddd): 默认的 1px 边框色调 —— 用于搜索栏分隔线、表格分隔线、页脚列分隔线、卡片 1px 边框。
- **Hairline Soft** (`{colors.hairline-soft}` — #ebebeb): 用于长滚动编辑内容分隔线的更浅分隔线。
- **Border Strong** (`{colors.border-strong}` — #c1c1c1): 用于禁用的轮廓按钮和表单输入框获得焦点后的边框，较重的描边。

### 文字
- **墨色** (`{colors.ink}` — #222222): 在浅色背景上的主文本颜色。用于显示标题、正文段落、主要导航链接以及大多数内联链接文本。绝不使用纯黑色。
- **正文** (`{colors.body}` — #3f3f3f): 一种次要的行文本颜色，用于长篇评论和设施说明内容中，以避免“墨色”显得过于沉重。
- **中性色** (`{colors.muted}` — #6a6a6a): 城市链接区块内的副标题（如“民宿租赁”、“别墅租赁”）、非激活的产品标签、页脚分类副标签、“查看全部”链接。
- **中性柔和色** (`{colors.muted-soft}` — #929292): 禁用链接文本。使用非常有限。
- **星级评分** (`{colors.star-rating}` — #222222): 与“墨色”色值相同——Airbnb的星标图标和“4.81”评分数字均使用墨色而非黄色/金色，这是明确的品牌选择（在旅行场景中，黄色星星显得廉价）。
- **在主色上** (`{colors.on-primary}` — #ffffff): Rausch 主操作按钮上的白色文本。

### 语义色
- **错误色** (`{colors.primary-error-text}` — #c13515): 表单验证时的内联错误文本。区别于 Rausch——略深、更饱和的红色。
- **错误悬停色** (`{colors.primary-error-text-hover}` — #b32505): 链接悬停时变深。
- **法律链接蓝** (`{colors.legal-link}` — #428bff): 法律文本（隐私政策、条款）中的内联链接。仅在法律子区域中使用。

### 屏蔽层
- **遮罩层** (`{colors.scrim}` — #000000 在 50% 透明度): 全局模态背景色调 — 日期选择器、登录对话框、语言选择器。以基础十六进制存储；透明度在渲染时应用。

## 字体排版

### 字体族
系统对所有内容均使用 **Airbnb Cereal VF** —— 用于显示、正文、导航、字幕、细小文字。备用字体按顺序走 `Circular, -apple-system, system-ui, Roboto, "Helvetica Neue", sans-serif`。**Circular** 是历史上的内部字体，仍作为首个非变量备用字体保留；系统会将其置于栈顶。

不存在独立的显示字体族。变量字体承载整个字重层级。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.rating-display}` | 64px | 700 | 1.1 | -1px | 列表详情页评分显示 ("4.81") |
| `{typography.display-xl}` | 28px | 700 | 1.43 | 0 | 首页 h1 ("为未来旅行提供灵感") |
| `{typography.display-lg}` | 22px | 500 | 1.18 | -0.44px | 列表详情页 h1 ("靠近费特希耶阿里亚海滩") |
| `{typography.display-md}` | 21px | 700 | 1.43 | 0 | 列表详情页内部的章节标题 ("此地提供什么") |
| `{typography.display-sm}` | 20px | 600 | 1.20 | -0.18px | 子章节标题 ("需知事项") |
| `{typography.title-md}` | 16px | 600 | 1.25 | 0 | 城市链接区块标题 ("威尔明顿", "雅典") |
| `{typography.title-sm}` | 16px | 500 | 1.25 | 0 | 尾栏列标题（"支持", "托管", "Airbnb"）|
| `{typography.body-md}` | 16px | 400 | 1.5 | 0 | 列表内容中的默认动态文本 |
| `{typography.body-sm}` | 14px | 400 | 1.43 | 0 | 卡片元信息行，日期、价格、距离文本 |
| `{typography.caption}` | 14px | 500 | 1.29 | 0 | 搜索框分段标签（"位置", "时间", "人员"）|
| `{typography.caption-sm}` | 13px | 400 | 1.23 | 0 | 尾栏法律条款行（"© 2026 Airbnb, Inc."）|
| `{typography.badge}` | 11px | 600 | 1.18 | 0 | “客人最爱”浮动徽章文本 |
| `{typography.micro-label}` | 12px | 700 | 1.33 | 0 | 房源卡片设施小标签（如“Inline 6”） |
| `{typography.uppercase-tag}` | 8px | 700 | 1.25 | 0.32px | 主操作按钮标签 |
| `{typography.button-md}` | 16px | 500 | 1.25 | 0 | 胶囊形按钮标签（分类条）|
| `{typography.button-sm}` | 14px | 500 | 1.29 | 0 | 行内正文链接 |
| `{typography.link}` | 14px | 400 | 1.43 | 0 | 顶部产品导航标签（房源、体验、服务）|
| `{typography.nav-link}` | 16px | 600 | 1.25 | 0 | 顶部产品导航标签（房源、体验、服务） |

### 排版原则
字重保持克制。首页 h1 在 28px / 700 处刻意较小——它被置于搜索栏之下，从而让摄影图片和城市链接网格承担视觉层级。列表详情页的 h1 在 22px / 500 处更显低调；列表图片横幅在其上方完成视觉主导作用。

整个系统中唯一在类型上突出的时刻是列表页的**评分显示**（`{typography.rating-display}` — 64px / 700）。这是系统唯一信任文字本身承载层级的地方——评分数字是信任信号的峰值，因此获得最强烈的处理。

### 关于字体替代方案
如果 Airbnb Cereal VF 和 Circular 无法使用，**Inter** 是最接近的开源替代字体。将显示标题的行高下调约 ~2%，以匹配 Cereal 稍微更紧凑的顶部高度；否则比例可直接传递。

## 布局

### 间距系统
- **基础单位：** 4px（带 2px 微步进）。
- **间距单元：** `{spacing.xxs}` 2px · `{spacing.xs}` 4px · `{spacing.sm}` 8px · `{spacing.md}` 12px · `{spacing.base}` 16px · `{spacing.lg}` 24px · `{spacing.xl}` 32px · `{spacing.xxl}` 48px · `{spacing.section}` 64px。
- **区块内边距（垂直）：** `{spacing.section}`（64px）用于主要页面区域；比典型 SaaS 营销设计（80–96px）更紧凑，因为市场页需要更高的卡片密度以适应滚动。
- **卡片内部内边距：** `{spacing.lg}` (24px) 用于 `{component.host-card}` 和 `{component.reservation-card}`；`{spacing.base}` (16px) 用于房源卡片元信息区块；`{spacing.sm}` (8px) 用于标题/日期行的栏间距。
- **栏间距：** `{spacing.base}` (16px) 用于首页城市网格中的卡片之间；`{spacing.lg}` (24px) 用于页脚列内的栏间距；`{spacing.xs}` (4px) 用于密集类别条的分隔线。

### 网格与容器
- **最大内容宽度：** 在首页和编辑页中居中约为 ~1280px。列表详情页则限制更接近 1080px，以确保图片横幅和预订栏可读。
- **首页页脚城市链接网格：** 在桌面端为 6 列网格，每个单元格包含一个城市名称（`{typography.title-md}`）和一个类别子标签（`{typography.body-sm}`），子标签为淡化处理。
- **列表详情页：** 2 列布局，左侧为图片/设施正文（约 ~64% 宽度），右侧为固定预订卡片（`{component.reservation-card}`）（约 ~32%）。
- **页脚：** 在桌面端为 3 列链接列表（支持 / 主机 / Airbnb），在移动端折叠为 1 列。

### 空白空间设计哲学
系统为首屏主视觉提供了 64px 的垂直留白空间，但压缩了卡片网格——产权与城市链接卡片仅相距 16px。这种对比是刻意设计的：页面呈现为“开放的首屏，下方密集的市场空间”，强化了市场属性，又不会在页面折返处给访客造成视觉负担。

## 视觉层级与阴影

系统本质上只有 **一层阴影层级** 加上基础的平面层。

- **平面（无阴影）：** 正文、首屏、页脚，以及所有编辑性区块——95% 的底色。
- **卡片悬停浮起效果：** `box-shadow: rgba(0, 0, 0, 0.02) 0 0 0 1px, rgba(0, 0, 0, 0.04) 0 2px 6px 0, rgba(0, 0, 0, 0.1) 0 4px 8px 0` —— 应用于鼠标悬停时的产权卡片、搜索栏静止状态以及下拉菜单（账户菜单、语言选择器、日期选择器）。这是系统中唯一的阴影定义。
- **模态层遮罩：** `{colors.scrim}` 在 50% 透明度下渲染——全局模态背景层。用于日期选择器、登录弹窗、语言选择器。

不存在渐进式层级阴影——系统要么有这一层阴影，要么完全无阴影。深度来源于摄影、白色背景之间的对比以及圆角裁剪，而非多层阴影叠加。

## 组件

### 按钮

**`button-primary`** — Rausch 背景，白色文字，8px 圆角，14×24px 内边距，48px 高度，字重 500。系统中最常见的主操作按钮：“预订”、“继续”、“搜索”，账户流程中的主操作按钮。

**`button-primary-active`** — 按下状态。背景变为 `{colors.primary-active}`。无变换，无阴影变化。

**`button-primary-disabled`** — 浅色 Rausch 色调 #ffd1da，白色文字。光标不可用。

**`button-secondary`** — 白色填充，墨色文字，1px 墨色描边。8px 圆角。用于“保存”、“取消”以及在 Rausch 背景上反色的主操作按钮。

**`button-tertiary-text`** — 纯墨色文字，无背景，无边框。悬停时加下划线。用于“显示更多”类链接和模态框关闭标签。

**`button-pill-rausch`** — 胶囊形 Rausch 主操作按钮，用于特色单元格（例如：“成为主持人”的次级操作按钮）——9999px 圆角，10×20px 内边距，14px 标签。

### 搜索界面

**`search-bar-pill`** — 系统标志性全局搜索栏。白色填充，9999px 圆角，64px 高度，1px 虚线 1px-阴影边框。内部由垂直虚线分隔为 `{component.search-field-segment}` 个单元格（何时 / 何处 / 谁）。每个单元格上方有一个大写标题标签，位于 `{typography.caption}` 的占位线之上。

**`search-orb`** — 首屏主视觉，圆形的 Rausch 图标终止搜索栏右侧边缘。48×48px，完全圆润，白色放大镜图标居中。首页最突出的单色时刻。

### 顶部导航

**`top-nav`** — 白色背景，80px 高度，1px 底部边线。Airbnb 品牌标识紧贴左侧，三个产品标签（房源 / 体验 / 服务）居中对齐，账户功能（主机链接、语言地球仪、账户菜单）紧贴右侧。

**`product-tab-active`** — 标签用墨色，字体采用 `{typography.nav-link}`，搭配 32px 手绘图标。在图标和标签组合下方绘制 2px 墨色下划线。

**`product-tab-inactive`** — 淡化标签，手绘图标，无下划线。点击时变为激活状态。

**`new-tag`** — 一个微小的胶囊形徽章（`{rounded.full}`），锚定在图标右上角，显示大写“NEW”标签，`{typography.uppercase-tag}`（8px / 700 带 0.32px 字距，大写）。用于体验和服务页面，提示新近性。

### 列表卡片

**`property-card`** — 一张以图片为主的卡片。1:1 比例的图片，带有 `{rounded.md}` 角度裁剪，图片轮播点叠加，左上角浮动的“Guest favorite”徽章（`{component.guest-favorite-badge}`），以及右上角的心形图标（`{component.icon-button-circle}` 在默认空心状态下，保存后变为 Rausch 填充状态）。图片下方：4–5 行元数据——标题（`{typography.title-md}`），距离/日期（`{typography.body-sm}` 颜色变暗），价格（“$X 夜”）右对齐。

**`property-card-photo`** — 图片主体本身，单独拆分出来作为一个组件，因为某些界面（如收藏列表、搜索结果）仅复用图片而无需元数据区块。

**`experience-card`** — 一种更高宽比的卡片（4:5），用于体验类列表。相同 `{rounded.md}` 裁剪，左上角浮动的“NEW”徽章，右上角心形图标，下方为单行标题。

**`guest-favorite-badge`** — 白色圆角胶囊形（`{rounded.full}`），字重为 11px / 600。置于图片之上，仅应用系统唯一的阴影层级以体现层级感。

### 列表详情

**`rating-display-card`** — 标志性的列表详情时刻。一个 64px / 700 星级评分数字（“4.81”），左右两侧分别由微小的 laurel-wreath SVG 图标装饰。评分下方：标语“Guest favorite”以及一排墨色数据柱。整个系统中字重最大的文本。

**`amenity-row`** — 一个 1 列的便利设施图标加墨色标签，采用 `{typography.body-md}`。12px 行内边距，行间无边框；部分由上方和下方的 1px 虚线分隔线封闭。

**`reviews-card`** — 一个 2 列的评论摘录网格。每列包含一个作者行（头像、姓名、日期），其下方是一个 3 行的摘录内容，并带有“显示更多”的次级链接。

**`host-card`** — 一个白色卡片，具有 `{rounded.md}` 圆角和 24px 内边距，包含房东头像、姓名、“超级房东”徽章、回复率统计数据，以及一个“联系房东”`{component.button-secondary}`。

**`reservation-card`** — 列表详情页中固定在右侧的卡片。白色背景，`{rounded.md}` 圆角，1px 虚线边框，1px 阴影层级，24px 内边距。包含：每晚价格（`{typography.display-md}` 墨色），日期范围选择器，房客人数步进器，“预订”主操作按钮全宽，以及下方以 `{typography.body-sm}` 显示的费用明细堆叠。

### 日期选择器

**`date-picker-day`** — 一个 40×40px 的圆形单元格，显示日期数字（`{typography.body-sm}`）。默认状态为透明填充，墨色文字。

**`date-picker-day-selected`** — 墨色填充，白色文字，完整圆形（`{rounded.full}`）。两个选定日期之间的范围状态带有 `{colors.surface-soft}` 菱形背景，连接这两个日期。

### 表单

**`text-input`** — 白色底色，1px 线宽轮廓，`{rounded.sm}` 8px 圆角，56px 高度，14×12px 内边距。标签堆叠在上方（使用 `{typography.caption}` 淡色），占位文本使用 `{typography.body-md}` 淡色。聚焦时，边框加粗为 2px 墨色，边框颜色翻转为 `{colors.ink}` —— 无光晕，无环形边。

### 页脚

**`footer-light`** — 白色底色（与页面画布一致——Airbnb 无对比度页脚），48×80px 内边距。三个链接区块列（支持 / 服务 / 住宿 / Airbnb），之间以充足的 24px 栏间距分隔。每列以 `{typography.title-sm}` 墨色标签开头，并堆叠 `{component.footer-link}` 行，使用 `{typography.body-sm}` 墨色。

**`legal-band`** — 位于页脚列下方的一条底条，包含版权信息、语言选择器（地球图标 + “英语（美国）”链接）、货币选择器以及社交图标（Facebook、X、Instagram）。所有文字使用 `{colors.muted}` 淡色，`{typography.caption-sm}` 字体大小。

## 响应式布局

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 744px | 顶部导航折叠为 logo + 汉堡菜单；产品标签页隐藏在弹出层后；搜索栏收缩为单个可点击的胶囊按钮；房源卡片 1 列堆叠；城市网格为 1 列；房源详情页将预订卡片折叠为固定底部栏。 |
| 平板 | 744–1128px | 顶部导航保留产品标签页，搜索栏变窄；房源卡片 2-列以上；城市网格 2–3 列；预订卡片保持在右侧栏的固定位置，宽度变窄。|
| 台式机 | 1128–1440px | 顶部导航完整显示，三个产品标签页居中对齐；搜索栏宽度为完整胶囊形，所有 3 分段可见；房源卡片 4-列以上；城市网格 6 列；房源详情页 2 列，包含预订栏。|
| 宽屏 | > 1440px | 在房源/搜索页面内容宽度上限为 1440px，在内容页上限约为 1280px；边距吸收剩余空间。|

### 触摸目标
- 主操作按钮最小尺寸为 48×48px（高于 WCAG AAA 标准）。
- 圆形搜索按钮为 48×48px 的圆形——页面上点击最频繁的元素。
- 心形收藏按钮为 32×32px 的圆形——勉强达到 AAA 标准，但通过照片卡片内 generous 12px 内边距得到补偿。
- 日期选择器的日期单元格为 40×40px 的圆形。

### 压缩策略
- 顶部产品标签页在 744px 以下折叠为汉堡菜单。
- 搜索栏的 3 分段折叠为单次点击进入，打开全屏搜索弹窗（移动端）。
- 房源和城市链接网格在每个断点处清晰减少列数——从不重新排列行；始终减少列数。
- 移动端的房源详情页将右侧吸附的预订卡片改为底部固定栏，仅保留“预订”按钮和每晚价格摘要。

## 已知缺口

- **悬停颜色：** 根据统一约定，不记录悬停色值。Airbnb 的房源卡片在 `:hover` 时会略微浮起，但无法可靠提取精确参数。
- **加载状态与骨架屏：** 采集的页面未展示这些状态。
- **地图视图样式：** 搜索结果地图采用经调色的 Mapbox 瓦片和 Rausch 色自定义标记，本次未采集。
- **表单输入错误状态：** 已记录错误文字颜色（`{colors.primary-error-text}`），采集的页面未展示校验失败时输入框描边与辅助文字的完整组合。
- **子品牌配色：** 已记录 Luxe（`{colors.luxe}`）和 Plus（`{colors.plus}`）的颜色词元。完整子系统位于各自的子域名下，本次未采集其字体覆盖规则与界面底色处理。

## 设计词元原值

```yaml
---
version: alpha
name: Airbnb-design-analysis
description: A warm, generous consumer marketplace anchored on a clean white canvas and Airbnb Rausch (#ff385c), the single brand voltage that carries every primary CTA, search-button orb, and rating dot. Type runs Airbnb Cereal VF at modest weights — display sits at 22–28px in weight 500/600 rather than the heavy 700+ that fintech and enterprise systems use; the brand trusts photography and generous whitespace over typographic muscle. Three product entries (Homes, Experiences, Services) sit in the top nav with hand-illustrated 32-icon glyphs and "NEW" badges, signaling a marketplace expansion rather than a feature dump. Pill-shaped search bars (`{rounded.full}`), softly rounded property cards (`{rounded.md}` ~14px), and 32px button radii read as friendly and human — there is no hard corner anywhere except the body grid.

colors:
  primary: "#ff385c"
  primary-active: "#e00b41"
  primary-disabled: "#ffd1da"
  primary-error-text: "#c13515"
  primary-error-text-hover: "#b32505"
  luxe: "#460479"
  plus: "#92174d"
  ink: "#222222"
  body: "#3f3f3f"
  muted: "#6a6a6a"
  muted-soft: "#929292"
  hairline: "#dddddd"
  hairline-soft: "#ebebeb"
  border-strong: "#c1c1c1"
  canvas: "#ffffff"
  surface-soft: "#f7f7f7"
  surface-card: "#ffffff"
  surface-strong: "#f2f2f2"
  on-primary: "#ffffff"
  on-dark: "#ffffff"
  legal-link: "#428bff"
  star-rating: "#222222"
  scrim: "#000000"

typography:
  display-xl:
    fontFamily: "'Airbnb Cereal VF', Circular, -apple-system, system-ui, Roboto, 'Helvetica Neue', sans-serif"
    fontSize: 28px
    fontWeight: 700
    lineHeight: 1.43
    letterSpacing: 0
  display-lg:
    fontFamily: "'Airbnb Cereal VF', Circular, sans-serif"
    fontSize: 22px
    fontWeight: 500
    lineHeight: 1.18
    letterSpacing: -0.44px
  display-md:
    fontFamily: "'Airbnb Cereal VF', Circular, sans-serif"
    fontSize: 21px
    fontWeight: 700
    lineHeight: 1.43
    letterSpacing: 0
  display-sm:
    fontFamily: "'Airbnb Cereal VF', Circular, sans-serif"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.20
    letterSpacing: -0.18px
  title-md:
    fontFamily: "'Airbnb Cereal VF', Circular, sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: 0
  title-sm:
    fontFamily: "'Airbnb Cereal VF', Circular, sans-serif"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.25
    letterSpacing: 0
  rating-display:
    fontFamily: "'Airbnb Cereal VF', Circular, sans-serif"
    fontSize: 64px
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: -1px
  body-md:
    fontFamily: "'Airbnb Cereal VF', Circular, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-sm:
    fontFamily: "'Airbnb Cereal VF', Circular, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
    letterSpacing: 0
  caption:
    fontFamily: "'Airbnb Cereal VF', Circular, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.29
    letterSpacing: 0
  caption-sm:
    fontFamily: "'Airbnb Cereal VF', Circular, sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.23
    letterSpacing: 0
  badge:
    fontFamily: "'Airbnb Cereal VF', Circular, sans-serif"
    fontSize: 11px
    fontWeight: 600
    lineHeight: 1.18
    letterSpacing: 0
  micro-label:
    fontFamily: "'Airbnb Cereal VF', Circular, sans-serif"
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1.33
    letterSpacing: 0
  uppercase-tag:
    fontFamily: "'Airbnb Cereal VF', Circular, sans-serif"
    fontSize: 8px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: 0.32px
    textTransform: uppercase
  button-md:
    fontFamily: "'Airbnb Cereal VF', Circular, sans-serif"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.25
    letterSpacing: 0
  button-sm:
    fontFamily: "'Airbnb Cereal VF', Circular, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.29
    letterSpacing: 0
  link:
    fontFamily: "'Airbnb Cereal VF', Circular, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
    letterSpacing: 0
  nav-link:
    fontFamily: "'Airbnb Cereal VF', Circular, sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: 0

rounded:
  none: 0px
  xs: 4px
  sm: 8px
  md: 14px
  lg: 20px
  xl: 32px
  full: 9999px

spacing:
  xxs: 2px
  xs: 4px
  sm: 8px
  md: 12px
  base: 16px
  lg: 24px
  xl: 32px
  xxl: 48px
  section: 64px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.sm}"
    padding: 14px 24px
    height: 48px
  button-primary-active:
    backgroundColor: "{colors.primary-active}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.sm}"
  button-primary-disabled:
    backgroundColor: "{colors.primary-disabled}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.sm}"
  button-secondary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.sm}"
    padding: 13px 23px
    height: 48px
  button-tertiary-text:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
  button-pill-rausch:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-sm}"
    rounded: "{rounded.full}"
    padding: 10px 20px
  search-orb:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.full}"
    height: 48px
  icon-button-circle:
    backgroundColor: "{colors.surface-strong}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    height: 32px
  icon-button-outline:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    height: 40px
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.nav-link}"
    height: 80px
  product-tab-active:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.nav-link}"
    rounded: "{rounded.none}"
  product-tab-inactive:
    backgroundColor: transparent
    textColor: "{colors.muted}"
    typography: "{typography.nav-link}"
  search-bar-pill:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.full}"
    padding: 14px 24px
    height: 64px
  search-field-segment:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    padding: 8px 24px
  category-strip:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.muted}"
    typography: "{typography.button-sm}"
  category-tab-active:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.button-sm}"
    rounded: "{rounded.none}"
  property-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
  property-card-photo:
    rounded: "{rounded.md}"
  experience-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.title-md}"
    rounded: "{rounded.md}"
  city-link-block:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.title-sm}"
  rating-display-card:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.rating-display}"
  guest-favorite-badge:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.badge}"
    rounded: "{rounded.full}"
    padding: 4px 10px
  new-tag:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.uppercase-tag}"
    rounded: "{rounded.full}"
    padding: 2px 6px
  amenity-row:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    padding: 12px 0
  reviews-card:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
  host-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
    padding: 24px
  reservation-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 24px
  date-picker-day:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.full}"
  date-picker-day-selected:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.full}"
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 14px 12px
    height: 56px
  footer-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    padding: 48px 80px
  footer-link:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
  legal-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.muted}"
    typography: "{typography.caption-sm}"
---
```
