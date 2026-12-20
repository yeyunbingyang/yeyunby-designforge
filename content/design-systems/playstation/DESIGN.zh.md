# PlayStation · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　以层叠蓝色曲面包围白色主机轮廓。配件选择和确认动作分别使用明暗两层。

保时捷的营销系统如同一部游戏主机发布预告片在观众眼前逐章滚动。每个部分都是一个全屏色带——纯黑色 `{colors.canvas-dark}`、真实白色 `{colors.canvas-light}` 或保时捷蓝色 `{colors.primary}`——每个章节拥有一个编辑时刻：主机主视觉摄影、即将发售的游戏条带、PlayStation Plus 会员等级横幅、"30 年的 PlayStation" 周年色带、来自 PlayStation 博客的新闻条带。章节之间没有装饰性的铬色分隔；色带背景的更替即是分隔。各部分以 `{spacing.section}` (96px) 的节奏堆叠，下一色带的色彩会完整覆盖页面边缘。

系统有两种不同的界面模式，沿页面交替呈现：用于编辑内容关键节点（首屏主视觉、"ON PLAYSTATION" 区域、马拉松游戏页面）的**深色画布模式**，以及用于功能界面（PS5 游戏列表、支持页面、新闻索引）的**浅色画布模式**。两种模式均采用相同的 chrome 词汇——完全圆角的 `{rounded.full}` 胶囊按钮，8px-半径的 `{rounded.md}` 卡片，专有 PlayStation SST 面板——仅界面底色及表面颜色发生变化。第三种界面模式是**PlayStation 蓝色条带**（`{colors.primary}` — `#0070d1`），专用于最高优先级的关键节点：马拉松发布主操作条、页脚，以及任何“需立即行动”的提示栏。

字体设计是该系统最鲜明的特征。PlayStation SST 在显示标题上采用 **字重 300**（细体）——对于一个游戏品牌而言，这并不常见，通常会倾向使用粗体的几何字体。细体赋予了金属质感一种轻盈、近乎编辑类媒体的特质，使视觉内容得以自然表达；文字本身是信息而非装饰。标题尺寸以紧密递减的方式递进（54 → 44 → 35 → 28 → 22 → 18），正文则定位于 18px，行高为 1.5，在支持页和游戏页面上实现了舒适的长段阅读体验。

**关键特性：**
- 三画布章节系统：`{colors.canvas-dark}`（黑色）、`{colors.canvas-light}`（白色）、`{colors.primary}`（PlayStation 蓝色）交替排列于页面下行
- PlayStation 蓝色（`{colors.primary}` — `#0070d1`）是通用的主操作按钮（CTA）——完全圆润的胶囊形按钮，半径为 `{rounded.full}`（9999px）
- 商业橙色（`{colors.commerce}` — `#d53b00`）为次级 CTA，专用于“立即购买”/“预购”/“前往商店”等操作
- PlayStation SST 显示层级采用 **字重 300**，字距为 -0.1px 至 +0.4px —— 这是品牌标志性的轻盈编辑类语调
- 产品卡片和功能面板采用 8px-半径（`{rounded.md}`）；输入框采用 4px-半径（`{rounded.sm}`）；所有 CTA 均为胶囊形（`{rounded.full}`）
- 游戏方块、主机渲染图以及 PS Plus 等级示意图占据每个部分的 60-90% — 图像承担叙事功能
- 色块页面节奏（观察到的一组带状序列）：深色首屏主视觉 → 浅色主机展示区 → 深色“热门 PS4 与 PS5 游戏”栏 → 浅色“探索 PlayStation Plus”等级带 → 浅色“30 年的 PlayStation”提示 → 深色“在 PlayStation 上”带 → 浅色新闻条 → 蓝色页脚

## 配色

> **中文导读**　先看主色 `#0070d1`，再对照以下色值在背景、文字和操作中的分工。`primary`（#0070d1）、`primary-pressed`（#0064b7）、`primary-active`（#004d8d）、`on-primary`（#ffffff）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#0070d1` | `主要操作` |
| `primary-pressed` | `#0064b7` | `主要操作` |
| `primary-active` | `#004d8d` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `link-light` | `#0064b7` | `链接` |
| `link-dark` | `#53b1ff` | `链接` |
| `commerce` | `#d53b00` | `专用色，参照下文` |
| `commerce-pressed` | `#aa2f00` | `专用色，参照下文` |
| `commerce-link-base` | `#d63d00` | `专用色，参照下文` |
| `on-commerce` | `#ffffff` | `对应背景上的前景色` |
| `ink` | `#000000` | `文字与图形` |
| `ink-deep` | `#121314` | `文字与图形` |
| `ink-elevated` | `#181818` | `文字与图形` |
| `charcoal` | `#1f2024` | `专用色，参照下文` |
| `body-light` | `rgba(0,0,0,0.6)` | `正文` |
| `mute-light` | `#6b6b6b` | `专用色，参照下文` |
| `ash-light` | `#cccccc` | `专用色，参照下文` |
| `body-dark` | `rgba(255,255,255,0.7)` | `正文` |
| `mute-dark` | `rgba(229,229,229,0.55)` | `专用色，参照下文` |
| `ash-dark` | `rgba(229,229,229,0.2)` | `专用色，参照下文` |
| `canvas-light` | `#ffffff` | `画布` |
| `surface-soft` | `#f3f3f3` | `界面表面` |
| `surface-card` | `#f5f7fa` | `界面表面` |
| `surface-filter` | `rgba(245,247,250,0.3)` | `界面表面` |
| `canvas-dark` | `#000000` | `画布` |
| `surface-dark-elevated` | `#121314` | `界面表面` |
| `surface-dark-card` | `#181818` | `界面表面` |
| `hairline-light` | `#f3f3f3` | `细边线` |
| `hairline-dark` | `rgba(229,229,229,0.2)` | `细边线` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-dark-mute` | `#cccccc` | `对应背景上的前景色` |
| `warning` | `#c81b3a` | `警告` |
| `ps-plus-gold-start` | `#ffce21` | `专用色，参照下文` |
| `ps-plus-gold-mid` | `#f5a623` | `专用色，参照下文` |
| `ps-plus-gold-end` | `#ee8e00` | `专用色，参照下文` |
| `marathon-yellow` | `#deff20` | `专用色，参照下文` |

> **来源页面：** `/en-tr/`（首页），`/en-tr/ps5/games/`（PS5 游戏列表页），`/en-tr/games/marathon/`（单个游戏页面），`/tr-tr/support/account/`（支持中心页）。Chrome 色彩方案在四个页面中完全一致；支持中心页仅使用浅色画布模式，营销页面则交替使用。

### 品牌与强调色
- **PlayStation 蓝色**（`{colors.primary}` — `#0070d1`）：品牌的通用主色。所有主操作按钮胶囊形按钮、当前筛选标签芯片、页脚底色、徽章填充色以及深色背景上的内联链接颜色。
- **PlayStation 蓝色（按下态）**（`{colors.primary-pressed}` — `#0064b7`）：主按钮的按下状态 — 同时也作为浅色背景上的内联链接颜色。
- **PlayStation 蓝色（激活态）**（`{colors.primary-active}` — `#004d8d`）：主按钮的深度按下状态。
- **Commerce Orange** (`{colors.commerce}` — `#d53b00`): 用于商店/购买/预购操作的次要 CTA。系统中唯一的暖色。
- **Commerce Orange Pressed** (`{colors.commerce-pressed}` — `#aa2f00`): 商业按钮的按下状态。
- **Marathon Yellow** (`{colors.marathon-yellow}` — `#deff20`): 从马拉松产品配色中提取的单一高饱和度游戏页强调色——仅用于专用 `/marathon/` 游戏页界面，不属于系统通用强调色词汇。

### 界面底色
- **Canvas Dark** (`{colors.canvas-dark}` — `#000000`): 纯黑色首屏带、主导航背景、页脚基底。编辑类产品时刻的主导底色。
- **Surface Dark Elevated** (`{colors.surface-dark-elevated}` — `#121314`): 内嵌深色面板、PS Plus 等级横幅背景、“ON PLAYSTATION”渐变末端。
- **Surface Dark Card** (`{colors.surface-dark-card}` — `#181818`): 游戏卡片填充、深色产品卡片背景。
- **Canvas Light** (`{colors.canvas-light}` — `#ffffff`): 真正的白色主机展示带、支持页正文、新闻条背景。
- **Soft Surface** (`{colors.surface-soft}` — `#f3f3f3`): 在浅色页面上的极细柔和带填充、浅色界面中的分隔线。
- **Surface Card** (`{colors.surface-card}` — `#f5f7fa`): 在浅色 Canvas 上的冷蓝色调产品卡片和等级卡片背景。
- **界面底色滤镜** (`{colors.surface-filter}` — `rgba(245,247,250,0.3)`): 透明填充，用于浅色背景上的滤镜胶囊默认状态。
- **细线浅色** (`{colors.hairline-light}` — `#f3f3f3`): 1px 分割线规则，用于浅色页面。
- **细线深色** (`{colors.hairline-dark}` — `rgba(229,229,229,0.2)`): 透明 1px 分割线，用于深色背景。

### 文字
- **墨色** (`{colors.ink}` — `#000000`): 主要文本在 `{colors.canvas-light}` 上显示，用于标题、按钮文字及正文支持内容。
- **深墨色** (`{colors.ink-deep}` — `#121314`): 更暖的深黑色，用于深色背景上的卡片标题及深阴影渐变区域。
- **抬升墨色** (`{colors.ink-elevated}` — `#181818`): 深色背景墨色中最浅的一种，用于抬升卡片的背景。
- **正文浅色** (`{colors.body-light}` — `rgba(0,0,0,0.6)`): 透明正文文字，用于浅色背景——系统默认段落颜色。
- **中性浅色** (`{colors.mute-light}` — `#6b6b6b`): 元数据文字和页脚链接标题，用于浅色背景。
- **灰白浅色** (`{colors.ash-light}` — `#cccccc`): 禁用状态文字及最低优先级的辅助信息，用于浅色背景。
- **在深色背景上** (`{colors.on-dark}` — `#ffffff`): 主要文本在 `{colors.canvas-dark}` 上显示——标题、深色首屏带上的按钮文字。
- **正文深色** (`{colors.body-dark}` — `rgba(255,255,255,0.7)`): 透明正文文字，用于深色背景。
- **在深色背景上的中性色** (`{colors.on-dark-mute}` — `#cccccc`): 次要文本和禁用状态，用于深色背景。
- **中性深色** (`{colors.mute-dark}` — `rgba(229,229,229,0.55)`): 标题和元数据，用于深色背景。

### 语义色
- **警告** (`{colors.warning}` — `#c81b3a`): 验证错误和具有破坏性的确认文案。
- **浅色链接** (`{colors.link-light}` — `#0064b7`): 在浅色画布上的内联正文段落锚点链接 —— 六位数颜色值与 `{colors.primary-pressed}` 相同。
- **深色链接** (`{colors.link-dark}` — `#53b1ff`): 在深色画布上的内联正文段落锚点链接 —— 为深色模式可读性而调整的亮蓝色。

### 品牌渐变
- **PlayStation Plus 金色渐变** —— 一个水平三段式金色渐变 `{colors.ps-plus-gold-start}` (`#ffce21`) → `{colors.ps-plus-gold-mid}` (`#f5a623`) → `{colors.ps-plus-gold-end}` (`#ee8e00`)，用于固定首页 PS Plus 横幅。系统中唯一的渐变；专为 PS Plus 界面设计保留。

## 字体排版

> **中文导读**　标题样张使用 `PlayStation SST`，字号 `54px`，字重 `300`，行高 `1.25`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `PlayStation SST` | `54px` | `300` | `1.25` | `-0.1px` |
| `display-lg` | `PlayStation SST` | `44px` | `300` | `1.25` | `0.1px` |
| `display-md` | `PlayStation SST` | `35px` | `300` | `1.25` | `0` |
| `heading-xl` | `PlayStation SST` | `28px` | `300` | `1.25` | `0.1px` |
| `heading-lg` | `PlayStation SST` | `22px` | `300` | `1.25` | `0.1px` |
| `heading-md` | `PlayStation SST` | `18px` | `600` | `1` | `0` |
| `body-md` | `PlayStation SST` | `18px` | `400` | `1.5` | `0.1px` |
| `body-strong` | `PlayStation SST` | `18px` | `500` | `1.25` | `0.4px` |
| `body-sm` | `PlayStation SST` | `16px` | `400` | `1.5` | `0` |
| `caption-md` | `PlayStation SST` | `14px` | `400` | `1.5` | `0` |
| `caption-sm` | `PlayStation SST` | `12px` | `500` | `1.5` | `0` |
| `link-md` | `PlayStation SST` | `18px` | `400` | `1.5` | `0` |
| `button-lg` | `PlayStation SST` | `18px` | `700` | `1.25` | `0.45px` |
| `button-md` | `PlayStation SST` | `14px` | `700` | `1.25` | `0.324px` |

### 字体族
- **PlayStation SST** 是网站上所有文本角色使用的专有无衬线字体。它包含字重 300（细）、400（常规）、500（中等）、600（粗体半重）、700（粗），并依次回退至 `sst` → `Arial` → `Helvetica`。品牌独特的选择是使用 **字重 300（细）用于展示标题** —— 对于游戏品牌而言较为罕见，也是系统整体风格呈现轻盈、编辑性特征的来源。
- **SST** 作为次要字体用于产品内界面元素，回退至 Helvetica → Arial。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 54px | 300 | 1.25 | -0.1px | 首屏标题（“探索所有 PS5 主机与配件”） |
| `{typography.display-lg}` | 44px | 300 | 1.25 | 0.1px | 首屏主视觉 ("现在或即将上线的优秀 PS4 与 PS5 游戏") |
| `{typography.display-md}` | 35px | 300 | 1.25 | 0 | 中段标题，游戏页子主视觉 |
| `{typography.heading-xl}` | 28px | 300 | 1.25 | 0.1px | "30 年的 PlayStation" 弹出提示，嵌入式副标题 |
| `{typography.heading-lg}` | 22px | 300 | 1.25 | 0.1px | 新闻卡片标题，支持分类标题 |
| `{typography.heading-md}` | 18px | 600 | 1 | 0 | 卡片标签，导航菜单标题，产品内强标题 |
| `{typography.body-md}` | 18px | 400 | 1.5 | 0.1px | 正文内容，段落文本，支持文章正文 |
| `{typography.body-strong}` | 18px | 500 | 1.25 | 0.4px | 行内强调，主导航链接，按钮标签（大） |
| `{typography.body-sm}` | 16px | 400 | 1.5 | 0 | 卡片描述，次要正文 |
| `{typography.caption-md}` | 14px | 400 | 1.5 | 0 | 页脚链接，元数据，次导航文本 |
| `{typography.caption-sm}` | 12px | 500 | 1.5 | 0 | 最小的辅助文本，徽章标签 |
| `{typography.link-md}` | 18px | 400 | 1.5 | 0 | 行内正文段落锚链接 |
| `{typography.button-lg}` | 18px | 700 | 1.25 | 0.45px | 主操作按钮胶囊形 |
| `{typography.button-md}` | 14px | 700 | 1.25 | 0.324px | 紧凑胶囊形，筛选标签，次操作按钮 |

### 排版原则
层级主要基于 1.25 行高阶梯构建，几乎完全如此——即使正文也采用 1.5 而非通常的 1.6 —— 这使得长篇支持页面紧凑，控制台展示内容高效。显示文字（300）与按钮（700）之间的字重对比极为显著：一个 18px 的铬边线可能同时容纳一个厚重的主操作按钮与一个极轻的 22px 标题，赋予系统类似编辑类游戏杂志的质感。

### 关于字体替代方案
PlayStation SST 为专有系统。最接近的开源替代方案：
- **Roboto Light (300)** 用于显示层级——其稍宽松的字间距与 SST 显示部分的光学匹配相契合。
- **Inter** 在 400/500/600 字重下用于正文和铬边——这是 SST 正文切割最接近的几何无衬线字体。
- **Source Sans Pro Light (300)** 作为显示层级的替代方案，当 Roboto 读感过于实用时使用。

在替换时，需保持显示层级和按钮层级的 +0.1px 至 +0.45px 字距——这种间距是 PlayStation SST 在轻量级下感觉高端的关键因素。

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
| `xxl` | `48px` |
| `section` | `96px` |

### 间距系统
- **基单位：** 8px（配合更细的 4/12px 步长以适应紧凑的行内间距）。
- **Tokens（前言部分）：** `{spacing.xxs}` (4px) · `{spacing.xs}` (8px) · `{spacing.sm}` (12px) · `{spacing.md}` (16px) · `{spacing.lg}` (24px) · `{spacing.xl}` (32px) · `{spacing.xxl}` (48px) · `{spacing.section}` (96px)。
- **通用板块节奏：** 集合中的每一页都使用 `{spacing.section}` (96px) 作为主要内容区块之间的垂直间距。卡片网格使用 `{spacing.lg}` (24px) 的栏间距；卡片内部的内边距根据密度设定为 `{spacing.lg}` 到 `{spacing.xl}`。
- **首屏带间距：** 96px 垂直 / 48px 水平 —— 系统中最大的间距，专用于全屏底色章节。

### 网格与容器
- **最大宽度：** 桌面端正文内容区域约为 ~1280px，栏间距为 24px，在超宽屏下扩展至 ~48px。首屏带和游戏卡片轨道均采用全屏填充，图像部分无最大宽度限制。
- **游戏卡片轮播：** 桌面端为 4 列以上，同一行横向滚动，缩放到 1024px 屏幕下为 3 列，768px 屏幕下为 2 列。每个卡片使用 16:9 尺寸的封面图，尺寸为 `{rounded.md}`。
- **控制台展示网格：** 桌面端在主首屏渲染下方设置 5 列缩略图条，平板端缩放为 3 列并启用横向滚动。
- **支持页面：** 桌面端为 2 列 30/70 分栏（侧边栏导航 + 文章正文），在移动端收缩为单列，侧边栏提升为顶部折叠面板。
- **新闻条带：** 在桌面端为 3 列卡片网格，平板端为 2 列，移动端为 1 列。

### 空白空间设计哲学
留白具有结构性且由版面定义。章节之间的 96px `{spacing.section}` 读作预告片剪辑之间的静默——没有装饰性渐变，没有过渡色阶，也没有中间分隔线。在每个板块内，内容左对齐，以紧凑的列形式呈现，图像则在版面右侧的 60-70% 处自然呼吸。段落文字在 1.5 行高下舒适，但列宽保持狭窄（桌面端约 520px），以确保长文本可读。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 — 平面 | 无边框，无阴影 | 用于首屏主视觉、页脚、全屏区块的默认样式——为主导处理方式 |
| 1 — 薄边线分隔 | 1px 实线 `{colors.hairline-light}` 或 `{colors.hairline-dark}` | 卡片边框、辅助行分隔线、页脚列线 |
| 2 — 软性激活阴影 | `0 4px 12px rgba(0,0,0,0.16)` | 激活/按下型 CTA、抬升的产品卡片 |
| 3 — 板块渐变 | 从 `{colors.surface-dark-elevated}` 到 `{colors.canvas-dark}` 的柔和自上而下变暗 | “在 PS 上”版块——仅此一处在 chrome 上出现渐变 |

该系统在卡片上几乎不存在静止阴影；深度通过各版面章节间表面色的对比构建。卡片仅在按下时抬升。

### 装饰性深度
深度来源于交替条带的节奏以及图像本身：
- **主机产品摄影** — 双模控制器与 PS5 主机在中性白色背景上拍摄，采用清晰边缘照明，画面在光画布条带内完全填充。
- **游戏关键艺术** — 在深色画布条带内完全填充的电影级静态画面（《马拉松》，最新大片发布），左下角叠加标题锁定。
- **PS Plus 会员等级横幅** — 一个微妙的水平金色渐变（`{colors.ps-plus-gold-start}` → `{colors.ps-plus-gold-end}`）是系统中唯一的铬色渐变，锚定“探索 PlayStation Plus”主操作按钮。
- **“在 PlayStation 上”渐变条带** — 从上到下由 `{colors.surface-dark-elevated}`（`#121314`）渐变为 `{colors.canvas-dark}`（`#000000`），在周年庆提示下方营造电影级渐暗效果。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`sm`（4px）、`md`（8px）、`lg`（16px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `sm` | `4px` |
| `md` | `8px` |
| `lg` | `16px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 首屏主视觉、一级导航、页脚、二级导航、支持文章正文 — 所有完全填充的结构化界面底色 |
| `{rounded.sm}` | 4px | 文本输入框、支持搜索字段组件 |
| `{rounded.md}` | 8px | 游戏卡片、产品卡片、功能卡片、PS Plus 横幅 |
| `{rounded.lg}` | 16px | 极其稀有的大容器，带有额外柔和的圆角（例如对话卡片） |
| `{rounded.full}` | 9999px | 每个 CTA 胶囊按钮（主色 / 商业 / 次要）、筛选标签、分页圆点、轮播控制杆 |

圆角术语在 chrome 上遵循 4 / 8 / 胶囊的节奏，结构表面保持平坦，层级为 0px

### 摄影几何
- **首屏主视觉渲染：** 大尺寸居中控制台 + 白色背景上的 DualSense 组合，带宽约 ~70%，左侧留有文案插槽
- **游戏卡片：** 16:9 主视觉图 `{rounded.md}`（8px），桌面端采用 4 以上的轨道，搭配横向轮播
- **马拉松游戏页首屏：** 全屏沉浸式 16:9 静态图，左下角嵌入 "MARATHON" 字样，轻字重，品牌黄色 `{colors.marathon-yellow}` 强调色用于少数 UI 标签
- **新闻卡片缩略图：** 16:9 视觉内容 `{rounded.md}`，下方配小文本块
- **头像 / 品牌图标：** 32–40px 圆形，用于次导航社交行

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“组装主机套装”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-lg} · 圆角 {rounded.full} · 内边距 12px 28px · 高度 48px` |
| `button-primary-pressed` | `背景色 {colors.primary-pressed} · 文字色 {colors.on-primary} · 排版 {typography.button-lg} · 圆角 {rounded.full}` |
| `button-commerce` | `背景色 {colors.commerce} · 文字色 {colors.on-commerce} · 排版 {typography.button-lg} · 圆角 {rounded.full} · 内边距 12px 28px · 高度 48px` |
| `button-commerce-pressed` | `背景色 {colors.commerce-pressed} · 文字色 {colors.on-commerce} · 排版 {typography.button-lg} · 圆角 {rounded.full}` |
| `button-secondary-light` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button-lg} · 圆角 {rounded.full} · 内边距 12px 28px · 高度 48px` |
| `button-secondary-dark` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.button-lg} · 圆角 {rounded.full} · 内边距 12px 28px · 高度 48px` |
| `button-disabled` | `背景色 {colors.surface-soft} · 文字色 {colors.ash-light} · 圆角 {rounded.full}` |
| `text-input` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 12px 16px · 高度 48px` |
| `text-input-focused` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 圆角 {rounded.sm}` |
| `filter-pill` | `背景色 {colors.surface-filter} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 8px 16px` |
| `filter-pill-active` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.full}` |
| `product-card` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 24px` |
| `product-card-dark` | `背景色 {colors.surface-dark-card} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 24px` |
| `game-tile` | `背景色 {colors.surface-dark-elevated} · 文字色 {colors.on-dark} · 排版 {typography.body-sm} · 圆角 {rounded.md} · 内边距 0px` |
| `feature-card` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 32px` |
| `hero-band-blue` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.display-md} · 圆角 {rounded.none} · 内边距 96px 48px` |
| `hero-band-dark` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 排版 {typography.display-xl} · 圆角 {rounded.none} · 内边距 96px 48px` |
| `hero-band-light` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.display-xl} · 圆角 {rounded.none} · 内边距 96px 48px` |
| `ps-plus-banner` | `背景色 {colors.surface-dark-elevated} · 文字色 {colors.on-dark} · 排版 {typography.heading-xl} · 圆角 {rounded.md} · 内边距 48px 32px` |
| `carousel-paddle` | `背景色 rgba(255,255,255,0.16) · 文字色 {colors.on-dark} · 圆角 {rounded.full} · size 48px` |
| `pagination-dot` | `背景色 {colors.ash-dark} · 圆角 {rounded.full} · size 8px` |
| `pagination-dot-active` | `背景色 {colors.on-dark} · 圆角 {rounded.full} · size 8px` |
| `badge-info` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.caption-sm} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `primary-nav` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 排版 {typography.body-strong} · 圆角 {rounded.none} · 高度 48px` |
| `sub-nav` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 排版 {typography.caption-md} · 圆角 {rounded.none} · 高度 40px` |
| `footer-section` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.caption-md} · 圆角 {rounded.none} · 内边距 48px 32px` |
| `support-search-bar` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.full} · 内边距 12px 24px · 高度 56px` |
| `support-row` | `背景色 {colors.canvas-light} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.none} · 内边距 16px 0px` |
| `link-inline` | `文字色 {colors.link-light} · 排版 {typography.link-md}` |

> **根据系统政策，未记录悬停状态**。每个设计规范仅包含默认状态和激活/按下状态。

### 按钮

**`button-primary`** — 通用的 PlayStation CTA
- 背景 `{colors.primary}`（PlayStation 蓝色），文字 `{colors.on-primary}`，字体 `{typography.button-lg}`，内边距 `12px 28px`，高度 ~48px，圆角 `{rounded.full}`
- 用于“加入购物车”、“注册”、“了解更多”、“订阅”等所有主操作，在亮色和暗色背景上均适用
- 按下状态为 `button-primary-pressed` — 背景变为 `{colors.primary-pressed}`（`#0064b7`）

**`button-commerce`** — 橙色商店 CTA
- 背景 `{colors.commerce}` (`#d53b00`)，文字 `{colors.on-commerce}`，字体 `{typography.button-lg}`，内边距 `12px 28px`，高度 ~48px，圆角 `{rounded.full}`。
- 专用于“立即购买”、“预售”、“加入购物车”——仅限店铺操作。系统中唯一的暖色。
- 按下状态存在于 `button-commerce-pressed` — 背景变为 `{colors.commerce-pressed}`。

**`button-secondary-light`** — 在浅色画布上的轮廓变体
- 背景透明，文字 `{colors.ink}`，1px 实线 `{colors.ash-light}` 边框，字体 `{typography.button-lg}`，内边距 `12px 28px`，高度 ~48px，圆角 `{rounded.full}`。
- 在白色背景上显示的低优先级 CTA（“了解更多 →”、“观看预告片”）。

**`button-secondary-dark`** — 在深色画布上的轮廓变体
- 背景透明，文字 `{colors.on-dark}`，1px 实线 `{colors.hairline-dark}`，字体 `{typography.button-lg}`，内边距 `12px 28px`，高度 ~48px，圆角 `{rounded.full}`。
- 与浅色变体角色相同，但用于 `{colors.canvas-dark}` 首屏带状区域时取反。

**`button-disabled`**
- 背景 `{colors.surface-soft}`，文字 `{colors.ash-light}`，圆角 `{rounded.full}` — 平面柔和灰。

### 过滤与标签芯片

**`filter-pill`** + **`filter-pill-active`**
- 默认：背景 `{colors.surface-filter}`（半透明），文字 `{colors.ink}`，字体 `{typography.button-md}`，内边距 `8px 16px`，圆角 `{rounded.full}`。
- 激活状态：背景变为 `{colors.canvas-light}`（不透明白色）——芯片从半透明默认状态“抬起”。
- 用于 PS5 游戏筛选条（“全部”、“即将推出”、“PlayStation VR2”、“最近发布”）。

### 输入与表单

**`text-input`** + **`text-input-focused`**
- 默认：背景 `{colors.canvas-light}`，文字 `{colors.ink}`，1px 实线 `{colors.ash-light}`，字体 `{typography.body-md}`，内边距 `12px 16px`，高度 ~48px，圆角 `{rounded.sm}` (4px)。
- 聚焦状态：2px 实线 `{colors.primary}` 边框，无光晕（依赖边框加粗作为聚焦信号）

**`support-search-bar`** — 支持页面的搜索字段
- 背景 `{colors.canvas-light}`，文字 `{colors.ink}`，字体 `{typography.body-md}`，内边距 `12px 24px`，高度 ~56px，圆角 `{rounded.full}`
- 位于支持页面首屏主视觉顶部，左侧有放大镜图标，"在支持中心搜索" 作为占位文本

### 卡片与容器

**`product-card`** — 浅色画布产品/功能卡片
- 容器：背景 `{colors.surface-card}`（`#f5f7fa` 冷蓝色调），1px 实线 `{colors.hairline-light}`（罕见；通常无边框），内边距 `{spacing.lg}`（24px），圆角 `{rounded.md}`（8px）
- 用于“PlayStation Store”促销提示、新闻卡片以及 PS Plus 计费对比卡片在浅色画布上的场景

**`product-card-dark`** — 深色画布产品卡片
- 容器：背景 `{colors.surface-dark-card}`（`#181818`），内边距 `{spacing.lg}`，圆角 `{rounded.md}`
- 用于游戏详情卡片和深色画布功能面板

**`game-tile`** — 游戏/主机缩略图卡片
- 容器：背景 `{colors.surface-dark-elevated}`，内边距 0，圆角 `{rounded.md}`
- 布局：16:9 全覆盖的封面图在圆角区域内，标题 + 平台标签以 `{typography.body-sm}` 显示于左下角
- 用于“优秀的 PS4 与 PS5 游戏”滚动条以及 PS5 游戏列表网格

**`feature-card`** — 浅色画布营销卡片
- 容器：背景 `{colors.canvas-light}`，内边距 `{spacing.xl}`（32px），圆角 `{rounded.md}`。
- 用于“PlayStation Store”首屏主视觉卡片及类似功能面板，包含小型产品图标、标题、正文和主操作按钮。

**`hero-band-blue`** — PlayStation 蓝色全屏条带
- 背景 `{colors.primary}`，文字 `{colors.on-primary}` 使用 `{typography.display-md}`，内边距 `96px 48px`，圆角 `{rounded.none}`。
- 马拉松上线主操作条带和页脚背景使用此条带。该条带的核心定位是“这是页面的关键行动时刻”。

**`hero-band-dark`** — 全屏深色主视觉
- 背景 `{colors.canvas-dark}`（可选渐变结束于 `{colors.surface-dark-elevated}`），文字 `{colors.on-dark}` 使用 `{typography.display-xl}`，内边距 `96px 48px`，圆角 `{rounded.none}`。
- 首页主视觉、游戏详情页主视觉以及“ON PLAYSTATION”周年纪念条带。

**`hero-band-light`** — 全屏白色主视觉
- 背景 `{colors.canvas-light}`，文字 `{colors.ink}` 使用 `{typography.display-xl}`，内边距 `96px 48px`，圆角 `{rounded.none}`。
- 游戏主机展示条带（“探索所有 PS5 主机与配件”）和支持页面顶部。

**`ps-plus-banner`** — PlayStation Plus 等级提示
- 背景 `{colors.surface-dark-elevated}`，顶部添加 `{colors.ps-plus-gold-start}` → `{colors.ps-plus-gold-end}` 金色渐变横条作为强调条，文字 `{colors.on-dark}` 使用 `{typography.heading-xl}`，内边距 `48px 32px`，圆角 `{rounded.md}`。
- 首页“探索 PlayStation Plus”的全宽横幅。

**`carousel-paddle`** — 圆形轮播控制按钮
- 背景 `rgba(255,255,255,0.16)`，图标 `{colors.on-dark}`，圆角 `{rounded.full}`，大小 48px。
- 固定在游戏卡片轮播的左侧/右侧边缘。

**`pagination-dot`** + **`pagination-dot-active`**
- 8px 圆圈位于 `{rounded.full}`。默认填充 `{colors.ash-dark}`；激活时填充 `{colors.on-dark}`。
- 位于游戏卡片轨道下方的轮播位置指示器。

### 行内

**`badge-info`** — 小型信息标签
- 背景 `{colors.primary}`，文字 `{colors.on-primary}` 使用 `{typography.caption-sm}` 字体，内边距 `4px 10px`，圆角 `{rounded.full}`。
- “新上市”、“预购”、“即将上线”标签叠加在游戏卡片上。

**`link-inline`** — 正文段落中的锚点链接
- 浅色画布上为 `{colors.link-light}` 文字 / 深色画布上为 `{colors.link-dark}` 文字，默认无下划线。支持文章段落内的行内正文链接。

### 导航

**`primary-nav`**
- 背景 `{colors.canvas-dark}`，文字 `{colors.on-dark}`，高度约 48px，类型 `{typography.body-strong}`，圆角 `{rounded.none}`。
- 布局（桌面端）：PlayStation P 标志位于最左端，导航行居中（“游戏 · PS5 · PS4 · PS VR2 · 订阅服务 · 硬件 · 移动端 · 新闻 · 商店 · 支持”），右侧为一组图标（搜索图标 + 语言 + 购物车图标 + 用户头像圆圈）。

**`sub-nav`** — 次级导航条
- 背景 `{colors.canvas-dark}`，文字 `{colors.on-dark}` 使用 `{typography.caption-md}` 字体，高度约 40px，圆角 `{rounded.none}`。
- 位于 PS5 游戏 / 单个游戏 / PS Plus 页面的主导航下方，带有特定区域的锚点链接。

**顶部导航（移动端）**
- 左侧为汉堡菜单图标，中央为 P 标志，右侧为搜索和购物车图标。主导航折叠为一个全屏深色抽屉，从左侧滑出。

### 页脚

**`footer-section`**
- 背景 `{colors.primary}`（PlayStation Blue），文字 `{colors.on-primary}` 使用 `{typography.caption-md}` 字体，内边距 `{spacing.xxl}`（48px）垂直方向。
- 布局：左上角放置大型 PlayStation 标志，多列链接网格（区域选择器、商店链接、账户、支持、社交），底部一行包含条款/隐私声明，文字使用 `{typography.caption-sm}`。
- 页脚的蓝色背景是系统“已完成——返回品牌”的锚点。

### 支持页专用

**`support-row`** — 支持文章列表行
- 背景 `{colors.canvas-light}`，文字 `{colors.ink}` 使用 `{typography.body-md}` 字体，内边距 `16px 0`，底部带有 1px `{colors.hairline-light}` 分隔线。
- 用于支持页面的常见问题（FAQ）或分类列表行，右侧边缘带有小型向右箭头图标。

## 设计建议与禁忌

> **中文导读**　应用到主机商城时，保持“冷蓝层叠主机风”的视觉层次。用于白纸公文前，先复核信息密度与主操作的可见性。

### 做
- 仅保留 `{colors.primary}`（PlayStation Blue）用于主操作按钮和页脚背景。蓝色条带极为珍贵——每页最多仅允许一个全屏蓝色条带。
- 仅保留 `{colors.commerce}`（橙色）用于商店/购买/预售操作按钮。它绝不用于营销装饰或首屏胶囊按钮。
- 使用 PlayStation SST 字重 300 作为展示标题（54 / 44 / 35 / 28 / 22）。轻字重为品牌语调。
- 内容区块以 `{spacing.section}`（96px）的节奏堆叠，下一区块的背景色从页面边缘到边缘覆盖，区块之间不使用装饰性分隔线。
- 在每一个 CTA 胶囊按钮上使用 `{rounded.full}` (9999px)，在每一个产品卡片上使用 `{rounded.md}` (8px)。两圆角词汇构成了除输入元素之外的完整形状系统。
- 在深色或浅色条带内，将全屏游戏键艺术与主机渲染图配对；让图像占据条带垂直高度的 60-90%。
- 仅在 PlayStation Plus 等级提示中使用 `{component.ps-plus-banner}` 加金色渐变 —— 严禁在其他组件上使用金色装饰。

### 不做
- 不在静止卡片上添加阴影。系统为平面画布；卡片仅在点击时抬升。
- 不用其他蓝色替代 `{colors.primary}`。品牌蓝色是精确的 —— 默认状态为 `#0070d1`，按下状态为 `#0064b7`。
- 不在营销/首屏 CTA 上使用 `{colors.commerce}`（橙色）。该颜色专用于商店操作。
- 不引入无衬线体正文字体、斜体或等宽字体。PlayStation SST 承载所有文本角色。
- 不软化胶囊按钮的几何形状。所有 CTA 均为 `{rounded.full}` —— 不存在中圆角按钮。
- 不在非 PS Plus 标语上使用金色 PS Plus 渐变。这是专属于 PS Plus 等级的品牌资产。
- 不要在 chrome 上使用渐变。允许的渐变仅限于金色 PS Plus 强调色，以及“ON PLAYSTATION”条带的柔和自上而下的深色渐变。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| ultrawide | 1920px+ | 首屏主视觉带保持在内容最大宽度 1280px；外边距扩展至 ~80px |
| desktop-large | 1440px | 默认桌面布局 — 4 及以上屏幕显示游戏卡片轮播，完整主导航 |
| desktop | 1280px | 与桌面大屏相同布局，但外边距更窄 |
| desktop-small | 1024px | 游戏卡片轨道收缩至 3 及以上；子导航保持横向显示 |
| tablet | 768px | 游戏卡片 → 2 及以上；主导航变为汉堡菜单抽屉 |
| mobile | 480px | 全部单列布局；首屏 `{typography.display-xl}` 缩放 54px → ~32px |
| mobile-narrow | 320px | 模块间距收紧至 32px；首屏进一步缩放至 ~28px |

### 触摸目标
所有交互元素符合 WCAG AAA 标准（≥ 44×44px）。`{component.button-primary}` 和 `{component.button-commerce}` 高度为 48px，水平内边距为 28px（实际可点击区域约为 ~48×100px）。`{component.text-input}` 高度为 48px。`{component.support-search-bar}` 高度为 56px。`{component.filter-pill}` 高度约为 ~36–40px，水平内边距扩展至 16px，通过内边距延伸实现可点击区域达 44px。`{component.carousel-paddle}` 恰好为 48×48 的圆形。

### 压缩策略
- **主导航：** 桌面横向集群 → 平板汉堡菜单抽屉 768px。右侧图标（搜索、购物车、账户）在所有断点均保持可见。
- **次导航：** 桌面端水平锚点行 → 平板端水平滚动 → 移动端下拉选择。
- **游戏卡片轮播：** 4及以上 → 3及以上 → 2及以上在 1024 和 768px 处；轮播滑块在每个桌面断点均保持可见，移动端隐藏以支持触控滑动。
- **首屏带状区域：** 在所有断点均保持全屏显示；仅内部内容列从 2 列（文本左 + 图片右）调整为单列（文本在图片上方）。
- **主机展示区：** 桌面端 5 及以上为缩略图条 → 平板端 3 及以上并支持水平滚动 → 移动端 1 及以上并带滑块。
- **支持页面：** 桌面端 30/70 分栏（侧边栏 + 主体内容） → 平板端侧边栏升级为顶部折叠面板 → 移动端完全折叠为折叠面板。
- **区块内边距：** `{spacing.section}`（96px）在台式机 → 64px 在平板 → 48px 在移动端。
- **首屏标题：** 桌面端为 `{typography.display-xl}`（54px），随断点层级向下缩放 44px / 32px / 28px。

### 图片行为
- 游戏画面（主机渲染图、游戏主图）在移动端采用艺术方向裁剪，确保带状区域坍缩为单列时主体居中。
- 游戏卡片封面图在所有断点均保持 16:9 的比例；仅列数发生变化。
- 主机展示区缩略图在所有断点均保持其自然宽高比（约 ~1:1 产品渲染）。
- 所有非关键的视觉元素在用户滚动进入下一章节时进行懒加载。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。提取其 YAML 配置并验证每个属性均能正确解析。
2. 直接引用组件名称和令牌（`{colors.primary}`、`{component.button-primary-pressed}`、`{rounded.full}`）—— 不得 paraphrase。
3. 编辑后运行 `npx @google/design.md lint DESIGN.md` — `broken-ref`、`contrast-ratio` 和 `orphaned-tokens` 警告自动标记问题。
4. 新变体作为独立的组件条目添加（`-pressed`、`-disabled`）—— 不得嵌入正文内容中。
5. 正文默认使用 `{typography.body-md}`（18px / 400 / 1.5）；仅在页面顶部 hero 标题处使用 `{typography.display-xl}`；导航主链接使用 `{typography.body-strong}`。
6. 每视口保持 `{colors.primary}` 的稀有性—— 每页最多一个全屏覆盖的 PlayStation Blue 色带。
7. 引入新组件时，先询问是否能用现有的胶囊形 + 8px 半径卡片 + 全屏色带的词汇体系表达，再添加新令牌。系统的强大之处在于几乎无需新增令牌。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- **移动端截图未捕获** — 响应式行为基于桌面证据和断点堆栈，合成 PlayStation 已知的移动端模式（汉堡菜单、单列色带重排、hero 缩小）。
- **悬停状态未按系统政策记录**。
- **登录 / 认证组件**（登录模态框、账户仪表盘、个人资料页面）未包含在捕获页面中。
- **PlayStation Store** 在店内浏览界面（PDP / 购物车 / 结账）未包含在捕获的界面中——这些界面采用更密集的数据表格布局，本文件未描述。
- **游戏页面特定主题** — `/marathon/` 页面使用 `{colors.marathon-yellow}` 作为章节强调色。其他游戏页面可能引入各自标题专属的品牌颜色，这些颜色会超出文档所描述的系统范围。
- **表单验证状态**（成功 / 错误的行内提示信息）在捕获界面中仅包含 `{colors.warning}` 颜色令牌之外的内容。

## 设计词元原值

```yaml
---
version: alpha
name: PlayStation-design-analysis
description: |
  A three-surface marketing system organized around alternating black, white, and PlayStation Blue chapters that scroll past the viewer like a console launch trailer. Each section has a single editorial purpose — hero photography, console product render, PS Plus tier callout, news strip — and each owns one of three full-bleed canvas modes. The chrome is unusually quiet for a gaming brand: bright PlayStation Blue (`#0070d1`) carries every primary CTA as a fully-rounded pill, the proprietary SST face renders display copy at a signature weight 300 (light) for an airy, premium feel, and a crisp 8px-radius secondary card system carries product info on either canvas mode. The system never decorates — no gradient backgrounds on chrome, no atmospheric mesh, no drop shadows beyond a faint section-divide. Imagery does all the heavy lifting: console glamour shots, game key art, and PS Plus tier illustrations occupy 60-90% of every section, with copy compressed into a small editorial slot.

colors:
  primary: "#0070d1"
  primary-pressed: "#0064b7"
  primary-active: "#004d8d"
  on-primary: "#ffffff"
  link-light: "#0064b7"
  link-dark: "#53b1ff"
  commerce: "#d53b00"
  commerce-pressed: "#aa2f00"
  commerce-link-base: "#d63d00"
  on-commerce: "#ffffff"
  ink: "#000000"
  ink-deep: "#121314"
  ink-elevated: "#181818"
  charcoal: "#1f2024"
  body-light: "rgba(0,0,0,0.6)"
  mute-light: "#6b6b6b"
  ash-light: "#cccccc"
  body-dark: "rgba(255,255,255,0.7)"
  mute-dark: "rgba(229,229,229,0.55)"
  ash-dark: "rgba(229,229,229,0.2)"
  canvas-light: "#ffffff"
  surface-soft: "#f3f3f3"
  surface-card: "#f5f7fa"
  surface-filter: "rgba(245,247,250,0.3)"
  canvas-dark: "#000000"
  surface-dark-elevated: "#121314"
  surface-dark-card: "#181818"
  hairline-light: "#f3f3f3"
  hairline-dark: "rgba(229,229,229,0.2)"
  on-dark: "#ffffff"
  on-dark-mute: "#cccccc"
  warning: "#c81b3a"
  ps-plus-gold-start: "#ffce21"
  ps-plus-gold-mid: "#f5a623"
  ps-plus-gold-end: "#ee8e00"
  marathon-yellow: "#deff20"

typography:
  display-xl:
    fontFamily: PlayStation SST
    fontSize: 54px
    fontWeight: 300
    lineHeight: 1.25
    letterSpacing: -0.1px
  display-lg:
    fontFamily: PlayStation SST
    fontSize: 44px
    fontWeight: 300
    lineHeight: 1.25
    letterSpacing: 0.1px
  display-md:
    fontFamily: PlayStation SST
    fontSize: 35px
    fontWeight: 300
    lineHeight: 1.25
    letterSpacing: 0
  heading-xl:
    fontFamily: PlayStation SST
    fontSize: 28px
    fontWeight: 300
    lineHeight: 1.25
    letterSpacing: 0.1px
  heading-lg:
    fontFamily: PlayStation SST
    fontSize: 22px
    fontWeight: 300
    lineHeight: 1.25
    letterSpacing: 0.1px
  heading-md:
    fontFamily: PlayStation SST
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1
    letterSpacing: 0
  body-md:
    fontFamily: PlayStation SST
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0.1px
  body-strong:
    fontFamily: PlayStation SST
    fontSize: 18px
    fontWeight: 500
    lineHeight: 1.25
    letterSpacing: 0.4px
  body-sm:
    fontFamily: PlayStation SST
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  caption-md:
    fontFamily: PlayStation SST
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  caption-sm:
    fontFamily: PlayStation SST
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0
  link-md:
    fontFamily: PlayStation SST
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  button-lg:
    fontFamily: PlayStation SST
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: 0.45px
  button-md:
    fontFamily: PlayStation SST
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: 0.324px

rounded:
  none: 0px
  sm: 4px
  md: 8px
  lg: 16px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  xxl: 48px
  section: 96px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-lg}"
    rounded: "{rounded.full}"
    padding: 12px 28px
    height: 48px
  button-primary-pressed:
    backgroundColor: "{colors.primary-pressed}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-lg}"
    rounded: "{rounded.full}"
  button-commerce:
    backgroundColor: "{colors.commerce}"
    textColor: "{colors.on-commerce}"
    typography: "{typography.button-lg}"
    rounded: "{rounded.full}"
    padding: 12px 28px
    height: 48px
  button-commerce-pressed:
    backgroundColor: "{colors.commerce-pressed}"
    textColor: "{colors.on-commerce}"
    typography: "{typography.button-lg}"
    rounded: "{rounded.full}"
  button-secondary-light:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.button-lg}"
    rounded: "{rounded.full}"
    padding: 12px 28px
    height: 48px
  button-secondary-dark:
    backgroundColor: "transparent"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-lg}"
    rounded: "{rounded.full}"
    padding: 12px 28px
    height: 48px
  button-disabled:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ash-light}"
    rounded: "{rounded.full}"
  text-input:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 12px 16px
    height: 48px
  text-input-focused:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sm}"
  filter-pill:
    backgroundColor: "{colors.surface-filter}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: 8px 16px
  filter-pill-active:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
  product-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 24px
  product-card-dark:
    backgroundColor: "{colors.surface-dark-card}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 24px
  game-tile:
    backgroundColor: "{colors.surface-dark-elevated}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
    padding: 0px
  feature-card:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 32px
  hero-band-blue:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.display-md}"
    rounded: "{rounded.none}"
    padding: 96px 48px
  hero-band-dark:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-xl}"
    rounded: "{rounded.none}"
    padding: 96px 48px
  hero-band-light:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.display-xl}"
    rounded: "{rounded.none}"
    padding: 96px 48px
  ps-plus-banner:
    backgroundColor: "{colors.surface-dark-elevated}"
    textColor: "{colors.on-dark}"
    typography: "{typography.heading-xl}"
    rounded: "{rounded.md}"
    padding: 48px 32px
  carousel-paddle:
    backgroundColor: "rgba(255,255,255,0.16)"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.full}"
    size: 48px
  pagination-dot:
    backgroundColor: "{colors.ash-dark}"
    rounded: "{rounded.full}"
    size: 8px
  pagination-dot-active:
    backgroundColor: "{colors.on-dark}"
    rounded: "{rounded.full}"
    size: 8px
  badge-info:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption-sm}"
    rounded: "{rounded.full}"
    padding: 4px 10px
  primary-nav:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-strong}"
    rounded: "{rounded.none}"
    height: 48px
  sub-nav:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.caption-md}"
    rounded: "{rounded.none}"
    height: 40px
  footer-section:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption-md}"
    rounded: "{rounded.none}"
    padding: 48px 32px
  support-search-bar:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.full}"
    padding: 12px 24px
    height: 56px
  support-row:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"
    padding: 16px 0px
  link-inline:
    textColor: "{colors.link-light}"
    typography: "{typography.link-md}"
---
```
