# Bugatti · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　从暗场里显露车身曲线。疏排字母和大块空白营造展厅感，装饰线保持纤细。

法拉利的营销界面是奢侈品汽车领域中最简洁的界面：近乎纯黑的背景（`{colors.canvas}` — #000000），搭配白色大写字母**字距扩展**的显示字体和全开幅的汽车摄影。该系统没有强调色，没有界面卡片装饰，没有阴影，没有渐变，没有金属光泽——只有**摄影、排版和品牌标识**。该类别中其他所有豪华汽车网站（宝马M、阿斯顿·马丁、兰博基尼）均采用某种强调色或标志性元素；法拉利则完全不使用。空白空间、照片以及精准字距的法拉利显示标题，即是品牌本身。

该系统采用**三种定制的法拉利字体**：**法拉利显示体**（用于显示标题、"BUGATTI"品牌标识，全大写，字距宽大），**法拉利正文字体**（用于正文段落，衬线字体），以及**法拉利等宽字体**（用于按钮标签、导航、图注、日期——任何需要精确性和机械质感的场景）。这种划分是刻意且不可打破的：绝不将法拉利正文字体用于按钮，绝不将法拉利等宽字体用于正文段落。

屏幕尺寸使用 400（常规）字重——永远不要使用粗体。视觉强调来自 **字大小和字间距**，而非字重。标志文字的字间距为 6px；显示标题的字间距为 2-4px；大写标签的字间距为 2-2.5px。过紧的字间距是品牌违规。宽大的字间距营造出“精心设计的精准感”，这是其他任何奢侈品牌都无法匹配的。

**关键特性：**
- 纯黑色画布（`{colors.canvas}` — #000000），文字为白色。系统不提供浅色模式。
- 三种定制的Bugatti字体：**Display**（大写标题 + 标志），**Text Regular**（正文衬线体），**Monospace**（按钮、副标题、导航）。
- 所有显示标题均为大写，且字间距较宽（2-4px）。正文保持句子式大小写，采用标准字间距。
- 无强调色。网站中唯一的非单色配色是 `{colors.link}`（#c3d9f3）——一种去饱和的冰蓝色，仅用于内联锚链接，且该配色出现频率极低。
- 按钮采用胶囊形（`{rounded.pill}`），背景为**透明**，并带有 1px 的白色描边。Bugatti是唯一一家将主操作按钮完全透明化的豪华汽车品牌。
- 摄影是唯一的深度元素。没有阴影。没有渐变。没有卡片底面。界面底色卡片最多为 `{colors.surface-card}` (#141414) —— 一种几乎与黑色无差的色调。
- 段落节奏宽松 —— 主要区块之间间距为 `{spacing.section}` (120px)，比大多数营销网站更长，因为 Bugatti 的页面以摄影为主，文本密度极低。

## 配色

> **中文导读**　先看主色 `#ffffff`，再对照以下色值在背景、文字和操作中的分工。`primary`（#ffffff）、`ink`（#ffffff）、`body`（#cccccc）、`body-strong`（#e6e6e6）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#ffffff` | `主要操作` |
| `ink` | `#ffffff` | `文字与图形` |
| `body` | `#cccccc` | `正文` |
| `body-strong` | `#e6e6e6` | `正文` |
| `muted` | `#999999` | `次要信息` |
| `muted-soft` | `#666666` | `次要信息` |
| `hairline` | `#262626` | `细边线` |
| `hairline-strong` | `#3a3a3a` | `细边线` |
| `canvas` | `#000000` | `画布` |
| `surface-soft` | `#0d0d0d` | `界面表面` |
| `surface-card` | `#141414` | `界面表面` |
| `surface-elevated` | `#1f1f1f` | `界面表面` |
| `on-primary` | `#000000` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-photo` | `#ffffff` | `对应背景上的前景色` |
| `link` | `#c3d9f3` | `链接` |
| `warning` | `#d4a017` | `警告` |
| `success` | `#5fa657` | `成功` |

### 品牌与强调色
- **主色** (`{colors.primary}` — #ffffff)：唯一的品牌色。白色文字和白色 CTA 边框在黑色背景上呈现。
- **链接色** (`{colors.link}` — #c3d9f3)：系统中唯一的非单色色值 —— 一种去饱和的冰蓝色，仅用于内联锚点链接，极少用于聚焦状态。Bugatti 的品牌纪律极为严格，此单一色值实际上构成了除黑白之外的全部色彩体系。

### 界面底色
- **画布色** (`{colors.canvas}` — #000000)：所有界面的默认底色。纯黑色。
- **界面柔和色** (`{colors.surface-soft}` — #0d0d0d)：一种几乎与黑色无差的色调，用于规格表行和密集数据区域。
- **界面卡片** (`{colors.surface-card}` — #141414)：卡片（职业宣传、新闻室文章容器、偶尔的内容卡片）。即使卡片底面也保持近乎黑色 —— 无明显对比度跳跃。
- **界面底色抬升** (`{colors.surface-elevated}` — #1f1f1f): 比黑色更进一步，用于在稀疏密集页面中嵌套的卡片。
- **细线** (`{colors.hairline}` — #262626): 1px 分割线色调。可见但不喧宾夺主。用于表格行、正文部分之间、卡片轮廓周围。
- **细线加粗** (`{colors.hairline-strong}` — #3a3a3a): 用于输入框底部的更重分割线（输入框无边框，仅有一条底边细线）。

### 文字
- **墨色 / 深色背景上文字** (`{colors.on-dark}` — #ffffff): 所有标题和主要文本在深色画布上的显示颜色。
- **正文** (`{colors.body}` — #cccccc): 默认正文文字颜色（略偏冷于纯白）。用于正文段落。
- **强正文** (`{colors.body-strong}` — #e6e6e6): 强调的正文 / 首段段落。
- **弱化色** (`{colors.muted}` — #999999): 页脚链接、日期、图注、次要元数据。Dembrandt 的频率分析确认此为调色板-2（出现次数 6，中等置信度）。
- **弱化色柔和** (`{colors.muted-soft}` — #666666): 用于极次要文本的第二层级弱化色（如法律免责声明、版权行）。

### 语义色
- **警告** (`{colors.warning}` — #d4a017): 专用于技术警告提示（规格说明、召回通知）。几乎不会出现在营销页面上。
- **成功** (`{colors.success}` — #5fa657): 订单确认状态（在营销页面中极为罕见）。

## 字体排版

> **中文导读**　标题样张使用 `Bugatti Display, sans-serif`，字号 `64px`，字重 `400`，行高 `1.1`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `Bugatti Display, sans-serif` | `64px` | `400` | `1.1` | `4px` |
| `display-lg` | `Bugatti Display, sans-serif` | `48px` | `400` | `1.15` | `3px` |
| `display-md` | `Bugatti Display, sans-serif` | `32px` | `400` | `1.2` | `2px` |
| `display-sm` | `Bugatti Display, sans-serif` | `24px` | `400` | `1.3` | `1.5px` |
| `wordmark` | `Bugatti Display, serif` | `14px` | `400` | `1` | `6px` |
| `title-md` | `Bugatti Display, sans-serif` | `20px` | `400` | `1.3` | `1px` |
| `title-sm` | `Bugatti Display, sans-serif` | `16px` | `400` | `1.3` | `1.5px` |
| `caption-uppercase` | `Bugatti Monospace, ui-monospace, monospace` | `11px` | `400` | `1.4` | `2px` |
| `body-md` | `Bugatti Text Regular, serif` | `16px` | `400` | `1.5` | `0` |
| `body-sm` | `Bugatti Text Regular, serif` | `14px` | `400` | `1.5` | `0` |
| `button` | `Bugatti Monospace, ui-monospace, monospace` | `14px` | `400` | `1` | `2.5px` |
| `nav-link` | `Bugatti Monospace, ui-monospace, monospace` | `12px` | `400` | `1.4` | `2px` |

### 字体族
该系统采用 **三种定制的 Bugatti 字体** 作为刚性三元组：
1. **Bugatti Display** — 所有展示标题（h1、h2、h3），以及“BUGATTI”标志、车型名称牌。大写，字距宽松。用于任何视觉强调的默认字体。
2. **Bugatti Text Regular** — 专用于正文段落、首段段落、车型描述的衬线字体。标准句子大小写，无字距调整。
3. **Bugatti Monospace** — 按钮标签、导航、图注、需要等宽精度的场景。始终大写，字距为 2-2.5px。

分割是功能性和绝对性的。按钮中使用 Bugatti Display 会破坏“机械精度”的语调；段落中使用 Bugatti Monospace 会破坏“工程优雅”的语调；按钮中使用 Bugatti Text 是不可想象的。

备用字体层级依次使用 `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif` 作为 Bugatti Display，`Garamond, "Times New Roman", serif` 作为 Bugatti Text Regular，`ui-monospace, "SF Mono", "Cascadia Mono", monospace` 作为 Bugatti Monospace。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 64px | 400 | 1.1 | 4px | 首屏 h1（“THE BUGATTI F.K.P. HOMMAGE”，“TOURBILLON”）—— Bugatti Display，大写，字距宽松 |
| `{typography.display-lg}` | 48px | 400 | 1.15 | 3px | 小节标题—— Bugatti Display，大写 |
| `{typography.display-md}` | 32px | 400 | 1.2 | 2px | 子小节标题、车型名称—— Bugatti Display |
| `{typography.display-sm}` | 24px | 400 | 1.3 | 1.5px | 卡片标题—— Bugatti Display |
| `{typography.wordmark}` | 14px | 400 | 1.0 | 6px | 首屏主视觉中的“BUGATTI”品牌标识 — Bugatti Display，系统中字距最宽的字体 |
| `{typography.title-md}` | 20px | 400 | 1.3 | 1px | 职位列表的标题与简介段落 — Bugatti Display |
| `{typography.title-sm}` | 16px | 400 | 1.3 | 1.5px | 中层级标题、突出卡片 |
| `{typography.caption-uppercase}` | 11px | 400 | 1.4 | 2px | 图片说明、元数据、“探索我们的机会” — Bugatti Monospace，大写 |
| `{typography.body-md}` | 16px | 400 | 1.5 | 0 | 默认正文 — Bugatti Text Regular（衬线字体），句子大小写，无字距 |
| `{typography.body-sm}` | 14px | 400 | 1.5 | 0 | 页脚正文、细小印刷条款 — Bugatti Text Regular |
| `{typography.button}` | 14px | 400 | 1.0 | 2.5px | 所有按钮标签 — Bugatti Monospace，大写，2.5px 字距 |
| `{typography.nav-link}` | 12px | 400 | 1.4 | 2px | 顶部导航菜单项（“MENU”、“STORE”）— Bugatti Monospace |

### 排版原则
系统从不使用粗体字重。所有 Bugatti 字体均设置为 400（常规字重）。视觉强调来源于：
1. **字大小** — 64px 首屏主视觉 vs 16px 正文，为 4× 的层级关系
2. **字距** — 6px 品牌标识 vs 0px 正文
3. **大小写** — 大写显示 vs 句子大小写正文
4. **字体族对比** — 显示字体 vs Text Regular vs Monospace

在任何地方使用 700 字重都会破坏“简约工程感”的氛围，让 Bugatti 看起来像一个通用的豪华模板。

带衬线的 Bugatti Text Regular 让品牌区别于所有无衬线豪华品牌（如宝马、阿斯顿·马丁、兰博基尼均采用无衬线正文字体）。Bugatti 的衬线正文风格传达出文学性、深思熟虑、慢速阅读的文本特质——这正是品牌的内容理念。

### 关于字体替代方案
如果 Bugatti Display、Bugatti Text Regular 和 Bugatti Monospace 无法使用，最接近的开源替代方案是：
- **Bugatti Display** → **Saira Condensed**（可变字体，字重 400）在 +0.05em 字间距下
- **Bugatti Text Regular** → **Cormorant Garamond**（常规字重）或 **EB Garamond**
- **Bugatti Monospace** → **JetBrains Mono** 或 **IBM Plex Mono**（常规字重）

这种替换保留了三类字体的划分，这一点比字体完全一致更重要。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（4px）、`xs`（8px）、`sm`（12px）、`md`（16px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `4px` |
| `xs` | `8px` |
| `sm` | `12px` |
| `md` | `16px` |
| `lg` | `24px` |
| `xl` | `40px` |
| `xxl` | `64px` |
| `section` | `120px` |

### 间距系统
- **基线单位：** 4px。
- **配色令牌：** `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 24px · `{spacing.xl}` 40px · `{spacing.xxl}` 64px · `{spacing.section}` 120px。
- **节区内边距：** `{spacing.section}` (120px) — 比大多数营销网站更长，因为 Bugatti 的视觉带主要由摄影构成，文本极少。留白将汽车自然地框在其中。
- **卡片内部内边距：** `{spacing.lg}` (24px) 用于新闻室和内容卡片；`{spacing.md}` (16px) 用于职业推荐卡片；`{spacing.xxl}` (64px) 用于首屏图片带内部。
- **栏间距：** `{spacing.xl}` (40px) 用于 2 列网格中的卡片之间——比常规更宽，因为 Bugatti 的网格布局较为稀疏。

### 网格与容器
- **最大内容宽度：** 约 1280px，居中显示。首屏图片带横向扩展至全宽，无最大限制。
- **编辑正文：** 单列 12 网格；图片带全宽扩展。
- **新闻室布局：** 桌面端为 2 列文章网格，平板及移动设备端为 1 列。
- **职位列表：** 单列，行间距为 80px。

### 空白空间设计哲学
Bugatti 对空白空间的使用比任何豪华汽车品牌都更激进。首页首屏主要由摄影图像、大量空白空间、一句话和一个按钮构成。照片下方的黑色空白区域是刻意设计的——它让汽车“呼吸”。将空白空间压缩以“容纳更多内容”破坏了品牌的核心契约：少即是多。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 平面 | 无阴影，无边框 | 正文、顶部导航、底部栏、图片带 |
| 软发线 | 1px `{colors.hairline}` 边框 | 小节分隔线、表格行 |
| 卡片底色 | `{colors.surface-card}` 背景——无阴影 | 职业推荐卡片、新闻室文章容器 |
| 摄影纵深 | 全屏摄影，边缘到边缘裁剪 | 首屏主视觉、车型展示 —— 深度来自主体与镜头，而非金属感 |

系统不使用阴影，不采用玻璃态设计，不使用渐变。纵深完全来自摄影（光照、镜头、主体构图）以及黑底与极低层级的 `{colors.surface-card}` 之间的对比。

### 装饰性深度
- 无。宾利是唯一一个没有单一装饰元素的豪华汽车品牌。营销页面上除品牌标志外，没有任何条纹、徽章或传承标志。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`pill`（9999px）、`full`（9999px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `pill` | `9999px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 所有卡片、图片容器、输入框、规格单元 —— 主导圆角 |
| `{rounded.pill}` | 9999px | 所有按钮（系统中唯一的圆角元素） |
| `{rounded.full}` | 9999px / 50% | 圆形图标按钮，头像表面 |

圆角层级是二元的：除按钮外，其余均为矩形，按钮为胶囊形。无 4px，无 8px，无 12px 之间的过渡 —— 那些会显得“设计感”而非“工程感”。

### 摄影几何
首屏摄影采用全宽布局，无圆角。网格内的照片卡片保留 `{rounded.none}` (0px) 圆角，图片实现边到边展示。模特特写使用 16:9 或更宽的电影比例。新闻室缩略图使用 16:9 比例，带有 0px 圆角。营销网站任何位置均不使用头像或圆角裁剪照片。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“定制车身与缝线”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 14px 32px · 高度 44px` |
| `button-icon` | `背景色 transparent · 文字色 {colors.on-dark} · 圆角 {rounded.full} · size 40px` |
| `text-link` | `背景色 transparent · 文字色 {colors.link} · 排版 {typography.button}` |
| `top-nav` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.nav-link} · 高度 56px` |
| `wordmark-display` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.wordmark}` |
| `hero-photo-band` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.display-xl} · 内边距 96px` |
| `caption-overlay` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.caption-uppercase}` |
| `career-callout-card` | `背景色 {colors.surface-card} · 文字色 {colors.on-dark} · 排版 {typography.body-sm} · 圆角 {rounded.none} · 内边距 16px · 宽度 320px` |
| `model-photo-card` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.display-md} · 圆角 {rounded.none}` |
| `newsroom-article-card` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.title-md} · 圆角 {rounded.none} · 内边距 24px` |
| `career-listing-row` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.title-md} · 内边距 24px 0` |
| `text-input` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.none} · 内边距 12px 0 · 高度 44px` |
| `spec-cell` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.title-md} · 内边距 24px 0` |
| `date-pill` | `背景色 transparent · 文字色 {colors.muted} · 排版 {typography.caption-uppercase}` |
| `category-tag` | `背景色 transparent · 文字色 {colors.muted} · 排版 {typography.caption-uppercase}` |
| `cta-band-photo` | `背景色 {colors.canvas} · 文字色 {colors.on-dark} · 排版 {typography.display-md} · 内边距 80px` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.muted} · 排版 {typography.body-sm} · 内边距 64px` |

### 顶部导航

**`top-nav`** — 每页顶部叠加在首屏图片上的一个 56px 高透明导航栏，无填充，无边框。左侧显示“MENU”，居中显示**字标展示**（“BUGATTI”使用 14px Bugatti Display 字体，6px 字距），右侧显示“STORE”并配以一个小购物袋图标。所有标签均使用 `{typography.nav-link}`（Bugatti Monospace，12px，2px 字距，大写）。

**`wordmark-display`** — “BUGATTI” 字标本身。使用 14px 的 Bugatti Display 字体，字重 400，6px 字间距。系统中字距最宽。在所有断点下均居中显示于导航栏中。

### 按钮

**`button-primary`** — 首屏主视觉的标志性主操作按钮。背景 **透明**，文字 `{colors.on-dark}`（白色），1px 白色描边，圆角 `{rounded.pill}`（9999px），内边距 14px × 32px，高度 44px。字体 `{typography.button}` — Bugatti Monospace，大写，14px，2.5px 字距。透明填充是 Bugatti 的独有设计——其他所有豪华汽车品牌均采用填充或带文字偏移的描边按钮。Bugatti 的透明胶囊形按钮就是按钮本身。

**`button-icon`** — 圆形图标按钮（轮播箭头、分享、语言切换器）。40 × 40px，透明背景，白色描边 1px，圆角 `{rounded.full}`。与主按钮相同，仅使用描边处理。

**`text-link`** — 正文中 inline 链接，使用 `{colors.link}`（#c3d9f3，系统中唯一的非单色配色）。默认带下划线。字体继承 `{typography.body-md}`（Bugatti Text Regular，衬线字体）。

### 卡片与容器

**`hero-photo-band`** — 全宽黑色条带，全图幅汽车摄影。`{typography.display-xl}` 中的 h1 文字位于照片上方居中对齐，常搭配位于标题下方的 Bugatti Monospace 小字说明 (`{typography.caption-uppercase}`)，以及一个单独的 `{component.button-primary}` 放在更下方。垂直内边距 96px 到 200px，根据照片高度动态调整。

**`career-callout-card`** — 一个小型右对齐的卡片，悬浮在首页主视觉图片上方，包含招募提示（“你准备好开启全新冒险了吗？”）。背景 `{colors.surface-card}`，圆角 `{rounded.none}`（0px），内边距 `{spacing.md}`（16px），宽度 320px。顶部带有小缩略图，正文一行，以及一个 `{typography.caption-uppercase}` 链接（“探索我们的机会”）。

**`model-photo-card`** — 用于模特展示（Tourbillon 页面、模特阵容网格）。背景 `{colors.canvas}`（无卡片底色——仅黑色背景上的照片），圆角 `{rounded.none}`。顶部：16:9 或 21:9 的模特主图。下方：模特姓名用 `{typography.display-md}`（32px Bugatti Display，2px 字距），简要规格行用 `{typography.caption-uppercase}`（11px Bugatti Monospace），一个 `{component.text-link}`（“探索”）。

**`newsroom-article-card`** — 用于新闻室页面（newsroom.bugatti.com）。背景 `{colors.canvas}`，带有细线边框，圆角 `{rounded.none}`，内边距 `{spacing.lg}`（24px）。包含一个 16:9 的缩略图，一个 `{component.date-pill}`（“12. NOVEMBER 2025”），一个 `{typography.title-md}` 标题，以及正文摘要，使用 `{typography.body-md}`（Bugatti Text Regular serif）。

**`career-listing-row`** — 职业机会页面中每行职位列表。透明背景，垂直内边距 24px，行间带有细线分隔线。左侧职位名称用 `{typography.title-md}`（Bugatti Display 20px），右侧为地点 + 部门，用 `{typography.caption-uppercase}` 表示；最右侧为箭头（→）。

**`spec-cell`** — 车辆技术参数在车型详情页的展示（Tourbillon 发动机参数）。透明背景，单元格之间使用细线分隔（不包含卡片内部的单元格之间）。每个参数在顶部以 `{typography.title-md}` 显示数值，下方以 `{typography.caption-uppercase}` 显示标签。垂直内边距 24px。

### 输入与表单

**`text-input`** — 在深色背景上的标准文本输入框。背景 **透明**，文字 `{colors.on-dark}`，1px 的细线粗边底边仅（无顶边、左边、右边边框），内边距 12px × 0px，高度 44px。字体类型 `{typography.body-md}`（Bugatti Text Regular）。占位符为 `{colors.muted}`。获得焦点时，底边变粗为白色。

### 标签与标题

**`caption-overlay`** — 图片叠加的标题（例如：“致敬 Oeyron 及其 visionary 创造者”）。在 `{typography.caption-uppercase}`（Bugatti Monospace，11px，2px 字距）的摄影画面中居中或左对齐，白色显示。

**`category-tag`** + **`date-pill`** — 两者均以透明的内联标签形式在 `{typography.caption-uppercase}` 中显示，颜色为 `{colors.muted}`。无背景填充，无边框。“标签”即指该字体类型本身。

### CTA / 页脚

**`cta-band-photo`** — 位于页脚之前的“探索 Bugatti”区域，包含全屏展示的 Bugatti 车辆高速行驶的摄影画面，以及居中的标题 `{typography.display-md}` 和其下方的 `{component.button-primary}`。垂直内边距 80px。通过全屏摄影继承首屏的编辑性视觉重量。

**`footer`** — 黑色页脚，贯穿所有页面。背景 `{colors.canvas}`，文字 `{colors.muted}`。桌面端采用 4 列链接列表，涵盖 Bugatti / Models / Heritage / Connect。垂直内边距 64px。底部行显示版权信息，字体为 `{typography.body-sm}`（Bugatti Text Regular）。品牌标识位于最底部居中对齐。页脚永不反转。

## 设计建议与禁忌

> **中文导读**　应用到奢侈品展陈时，保持“纯黑疏字奢华展厅”的视觉层次。用于多品比价前，先复核信息密度与主操作的可见性。

### 做
- 每页以全屏汽车摄影作为锚点。车辆是品牌的核心；铬色元素完全消失。
- 所有展示标题均使用大写 Bugatti Display，字间距为 2-4px。品牌标识采用 6px。
- 头部标题使用 Bugatti Display，正文使用 Bugatti Text Regular（衬线字体！），按钮、图注和导航使用 Bugatti Monospace。三者不可分割。
- 保持 `{component.button-primary}` 透明，搭配 1px 白色描边。透明胶囊形按钮即为品牌按钮。
- 全系统统一使用 400 字重。加粗违背品牌调性——系统中不存在加粗字重角色。
- 在主要内容板块之间使用 `{spacing.section}`（120px）作为分隔。留白是品牌的一部分。
- 仅将 `{colors.link}`（#c3d9f3）用于行内锚点链接。这是系统中唯一的非单色配色。

### 不做
- 不要在 `{colors.link}` 之外引入任何强调色。Bugatti 的品牌纪律是全单色 + 摄影。加入品牌蓝色或品牌红色会破坏契约。
- 不要加粗任何文字。系统没有加粗字重——所有字体均保持在 400。
- 不要填充主操作按钮。仅透明 + 轮廓线。实心白色按钮会显得偏离品牌调性。
- 不要压缩板块之间的空白空间。120px 的节奏是编辑节奏的一部分。
- 不要在按钮之外使用圆角。卡片、图片、输入框均保持在 0px。圆角卡片会显得像消费科技，而非奢侈品工程。
- 不要收紧显示标题的字间距。Bugatti Display 的 2-4px 字距是不可协商的。
- 不要在按钮中使用 Bugatti Display（应使用 Bugatti Monospace），或在段落中使用 Bugatti Monospace（应使用 Bugatti Text Regular）。三者划分是品牌语调。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 768px | 悬挂菜单；首屏 h1 64→32px；职业推荐卡片隐藏；图片带保持全屏；页脚 4 列 → 1 |
| 平板端 | 768–1024px | 顶部导航保持极简（MENU + 品牌标识 + STORE）；2 行以上新闻网格；职业行全宽 |
| 台式机 | 1024–1440px | 全局极简顶部导航；2及以上屏幕显示新闻室网格；规格表格 4及以上屏幕显示 |
| 宽屏 | > 1440px | 与台式机相同，但留有更多空间；最大内容 1280px |

### 触摸目标
- `{component.button-primary}` 在最小 44 × 44px 下渲染（符合 WCAG AAA 标准）。
- `{component.button-icon}` 恰好为 40 × 40px。
- `{component.text-input}` 的高度是 44px。
- 职业列表行具有 24px 垂直内边距；有效触控区域满足 44px+，并包含周围间距。

### 压缩策略
- 顶部导航在所有断点下保持极简（MENU 标签 + 品牌标识 + STORE 标签）。在移动端，标签隐藏在汉堡菜单后，但品牌标识保持居中。
- 首屏主视觉图片始终全屏显示，所有断点下均保持。图片裁剪根据屏幕调整——台式机为横向裁剪，移动端为纵向裁剪。
- 首页职业宣传卡片在 < 768px 时隐藏（该元素仅在台式机上作为浮动元素存在）。
- 2 及以上屏幕的新闻室网格在 < 768px 时收缩为 1 及以上屏幕显示。
- 规格单元格从 4 及以上屏幕重新布局至 2 及以上，再到 1 及以上；数值显示大小保持不变，不受列数影响。

### 图片行为
- 首屏主视觉图片裁剪响应式调整——台式机为横向裁剪，移动端为纵向裁剪。布加迪汽车始终以动态或斜角展示（从不展示平视轮廓）。
- 新闻室缩略图保持 16:9 的比例和 0px 的圆角。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。参考其 YAML 键名（`{component.hero-photo-band}`, `{component.career-callout-card}`）。
2. 新组件默认为 `{rounded.none}` (0px)。仅 `{component.button-primary}` 和 `{component.button-icon}` 使用胶囊形 / 全圆角。
3. 变体作为 `components:` 中独立的条目存在。
4. 统一使用 `{token.refs}`，不直接写入十六进制色值。
5. 只记录默认和激活或按下状态，省略悬停状态。
6. 标题显示保持全大写，使用 Bugatti Display 400 字体，字距为 2 到 4px。正文保持句子格式，使用 Bugatti Text Regular（衬线字体）。按钮标签保持 Bugatti Monospace 字体，字距为 2.5px。三者不会模糊。
7. 当不确定强调重点时：先使用更大的图片，再使用更大的文字。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- dembrandt 频率分析器仅在根层级捕获了 3 种颜色（`#000000`，`#999999`，`#c3d9f3`）。白色文本（#ffffff）和深色界面色调（`#0d0d0d`，`#141414`，`#1f1f1f`）是从截图中推断得出的——Bugatti 的页面过于单色，基于频率的分析器未能将正文内容或界面色调识别为独立的配色条目。
- 三种 Bugatti 字体（Display、Text Regular、Monospace）由 Bugatti 授权使用，无法作为网络字体公开获取。替代方案已在字体部分中记录。
- 动画与过渡时长（照片轮播过渡、菜单悬停揭示、配置器动画）不在范围内。
- 表单验证状态超出仅下划线 `{component.text-input}` 的情况未被提取——错误/成功状态依据通用标准推断，而非来自分析的界面表面。
- 配置器界面（带有自定义涂装/内饰选择的车辆配置页面）未包含在分析的URL集合中；其色样网格、定制化控件以及价格摘要卡片未在此文档中记录。
- 德语新闻室（newsroom.bugatti.com/de）与英文 Bugatti.com 界面共享系统——未观察到设计系统层面的差异，仅存在语言本地化。
- 实际的 Tourbillon 页面在截图中呈现为稀疏的极简页面，表明内容可能是懒加载或采用交互式配置器风格UI，在静态截图中未完全渲染；发动机规格布局依据通用豪华汽车设计模式，并结合截图中的规格单元标记进行记录。

## 设计词元原值

```yaml
---
version: alpha
name: Bugatti-design-analysis
description: An austere luxury-automotive interface that uses near-pure black canvas, white uppercase letterspaced display, and full-bleed automotive photography as the only voltage. The system runs three custom Bugatti typefaces — Bugatti Display, Bugatti Text Regular, and Bugatti Monospace — and combines them at modest weights with wide tracking to feel European-engineered, hyper-minimal, and quietly expensive. There is no accent color, no decorative element, no chrome — only photography, typography, and the brand wordmark.

colors:
  primary: "#ffffff"
  ink: "#ffffff"
  body: "#cccccc"
  body-strong: "#e6e6e6"
  muted: "#999999"
  muted-soft: "#666666"
  hairline: "#262626"
  hairline-strong: "#3a3a3a"
  canvas: "#000000"
  surface-soft: "#0d0d0d"
  surface-card: "#141414"
  surface-elevated: "#1f1f1f"
  on-primary: "#000000"
  on-dark: "#ffffff"
  on-photo: "#ffffff"
  link: "#c3d9f3"
  warning: "#d4a017"
  success: "#5fa657"

typography:
  display-xl:
    fontFamily: "Bugatti Display, sans-serif"
    fontSize: 64px
    fontWeight: 400
    lineHeight: 1.1
    letterSpacing: 4px
  display-lg:
    fontFamily: "Bugatti Display, sans-serif"
    fontSize: 48px
    fontWeight: 400
    lineHeight: 1.15
    letterSpacing: 3px
  display-md:
    fontFamily: "Bugatti Display, sans-serif"
    fontSize: 32px
    fontWeight: 400
    lineHeight: 1.2
    letterSpacing: 2px
  display-sm:
    fontFamily: "Bugatti Display, sans-serif"
    fontSize: 24px
    fontWeight: 400
    lineHeight: 1.3
    letterSpacing: 1.5px
  wordmark:
    fontFamily: "Bugatti Display, serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1
    letterSpacing: 6px
  title-md:
    fontFamily: "Bugatti Display, sans-serif"
    fontSize: 20px
    fontWeight: 400
    lineHeight: 1.3
    letterSpacing: 1px
  title-sm:
    fontFamily: "Bugatti Display, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.3
    letterSpacing: 1.5px
  caption-uppercase:
    fontFamily: "Bugatti Monospace, ui-monospace, monospace"
    fontSize: 11px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 2px
  body-md:
    fontFamily: "Bugatti Text Regular, serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-sm:
    fontFamily: "Bugatti Text Regular, serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  button:
    fontFamily: "Bugatti Monospace, ui-monospace, monospace"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1
    letterSpacing: 2.5px
  nav-link:
    fontFamily: "Bugatti Monospace, ui-monospace, monospace"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 2px

rounded:
  none: 0px
  pill: 9999px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 40px
  xxl: 64px
  section: 120px

components:
  button-primary:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 14px 32px
    height: 44px
  button-icon:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    rounded: "{rounded.full}"
    size: 40px
  text-link:
    backgroundColor: transparent
    textColor: "{colors.link}"
    typography: "{typography.button}"
  top-nav:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.nav-link}"
    height: 56px
  wordmark-display:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.wordmark}"
  hero-photo-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-xl}"
    padding: 96px
  caption-overlay:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.caption-uppercase}"
  career-callout-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"
    padding: 16px
    width: 320px
  model-photo-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-md}"
    rounded: "{rounded.none}"
  newsroom-article-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-md}"
    rounded: "{rounded.none}"
    padding: 24px
  career-listing-row:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.title-md}"
    padding: 24px 0
  text-input:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"
    padding: 12px 0
    height: 44px
  spec-cell:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.title-md}"
    padding: 24px 0
  date-pill:
    backgroundColor: transparent
    textColor: "{colors.muted}"
    typography: "{typography.caption-uppercase}"
  category-tag:
    backgroundColor: transparent
    textColor: "{colors.muted}"
    typography: "{typography.caption-uppercase}"
  cta-band-photo:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-md}"
    padding: 80px
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.muted}"
    typography: "{typography.body-sm}"
    padding: 64px
---
```
