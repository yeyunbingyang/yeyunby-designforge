# Nintendo (2001) · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　蓝紫色金属面板和高光描边还原早期游戏目录，积分条保留夸张的撞色。

Nintendo.com circa 2001 是以 **主机硬件** 的形式呈现的网页。与当时大多数网站倾向使用粗犷纹理或企业渐变不同，该界面由 **磨砂紫金属板** 构成——每个区域均为独立的斜面面板，顶部带有更亮的高光，底部则有一条 `{colors.chrome-indigo}` 的阴影线，仿佛是从 Game Boy 使用的同一注塑塑料中压铸而成。整个页面呈现出一个机器面板的视觉效果：主体为 `{colors.canvas}` 紫色铬金属，内嵌模块，最大面板的角部采用物理 **倒角**（切割角度为 45°），而非圆角，强化了其作为制造品的质感。

系统采用严格的三色对比。结构色为冷调的靛蓝到深靛铬色（`{colors.canvas}`、`{colors.periwinkle}`、`{colors.chrome-indigo}`）。权威色为`{colors.carbon}`碳海军蓝——顶部导航栏、右侧功能按钮和底部栏，均为近黑色块面，表面带有细微的**半色调点阵纹理**，类似扬声器格栅。能量色温暖且仅用于一项任务：告诉你该往哪里去。`{colors.nav-gold}`点亮主菜单文字，`{colors.amber}`填充功能标签和徽章，`{colors.signal}`橙色标记所有“前进”提示——圆形箭头按钮、每条标题旁的箭头标签、提交按钮。该系统中的温暖始终意味着“操作”；冷调的铬色从不承载这种含义。

视觉氛围源自**首屏主视觉区域**，以充满画面的产物品摄影打破薰衣草色的平静——在 Systems 上是电路板蓝，Games 上是模糊的赛道红，Home 上是柔和的薰衣草色晕染，每个区域均配有粗壮的 `{typography.display}` 字样，以白色呈现，带有厚重描边和强烈外投阴影，这是游戏盒封面字体的视觉标志。一个像素耳朵的马里奥从顶部标题区域探出头，伴随着“欢迎来到任天堂官网！”的气泡对话，将整个界面牢牢锚定在品牌的活泼角色语调上。

**关键特性：**
- 每个 UI 区域均为 `{colors.canvas}` 薰衣草色的**磨边金属板**，顶部边缘发光，底部以 `{colors.chrome-indigo}` 形成阴影轮廓——页面是拼装而成，而非布局设计。
- 最大模块采用**倒角（切角）面板几何结构**；大部分铬色均为锐边 (`{rounded.none}`)，圆角仅保留于 logo 胶囊、电台圆点及圆箭头徽章 (`{rounded.full}`)。
- 采用 `{colors.carbon}` 炭灰色的**命令层**，带有网状点纹理，承载顶部导航栏、右侧栏按钮及页脚。
- 温暖感仅作为**方向性信号**存在：`{colors.nav-gold}` 用于菜单文字，`{colors.amber}` 用于功能芯片/徽章，`{colors.signal}` 用于所有前进/提交提示。
- **摄影风格首屏字段** 在页面特定的强调色调下循环变化（`{colors.lavender}` 首页 → `{colors.systems-teal}` 系统 → `{colors.games-red}` 游戏），并以轮廓线呈现 `{typography.display}` 的盒子艺术文字标志。
- 一个密集的、**模块化网格** —— 顶栏、双导航栏、首屏主视觉，随后是占据三分之二内容区域的堆叠列表/特色面板，与右侧三分之一的操作栏并列 —— 空白极小。
- **以角色为驱动**：马里奥吉祥物的对话气泡顶栏与ESRB认证徽章，框定了铬色，赋予品牌个性与监管信任标识。

## 配色

> **中文导读**　先看主色 `#e60012`，再对照以下色值在背景、文字和操作中的分工。`primary`（#e60012）、`signal`（#f68d1f）、`amber`（#ecab37）、`nav-gold`（#e48600）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#e60012` | `主要操作` |
| `signal` | `#f68d1f` | `专用色，参照下文` |
| `amber` | `#ecab37` | `专用色，参照下文` |
| `nav-gold` | `#e48600` | `专用色，参照下文` |
| `canvas` | `#7a8aba` | `画布` |
| `canvas-soft` | `#9fbee7` | `画布` |
| `sky` | `#9fbee7` | `专用色，参照下文` |
| `lavender` | `#acace7` | `专用色，参照下文` |
| `ice` | `#c0d5e6` | `专用色，参照下文` |
| `periwinkle` | `#8ba1d4` | `专用色，参照下文` |
| `chrome-indigo` | `#3d4f97` | `专用色，参照下文` |
| `muted-indigo` | `#60619c` | `次要信息` |
| `platinum` | `#dedede` | `专用色，参照下文` |
| `surface` | `#ffffff` | `界面表面` |
| `carbon` | `#21242e` | `专用色，参照下文` |
| `hairline` | `#5a5f8c` | `细边线` |
| `ink` | `#21242e` | `文字与图形` |
| `ink-soft` | `#3d4f97` | `文字与图形` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `systems-teal` | `#206479` | `专用色，参照下文` |
| `games-red` | `#a7282b` | `专用色，参照下文` |
| `error` | `#e60012` | `错误` |

色彩方案是**冷金属基底搭配受限的暖色信号**。可理解为三层结构：所有元素均基于青紫色铬色构建，碳质指令面板，以及唯一饱和的暖色引导元素，是稳态界面中唯一的饱和色。

### 品牌与强调色
- **任天堂红**（`{colors.primary}` — #e60012）：赛道标志文字标志与品牌的锚定主色调。仅作为纯粹的品牌标识使用，同时作为验证/提示类颜色，绝不用于除标志板外的界面填充。
- **信号橙** (`{colors.signal}` — #f68d1f): “前进”的颜色。填充所有圆形箭头按钮、每条标题旁的三角形芯片、提交按钮以及“在平台播放”标识。如果某项内容推动你向前，那就是橙色。
- **琥珀色** (`{colors.amber}` — #ecab37): 工具类能量。填充代码库/游戏查找器/前往芯片、信息框头部标签页、抽奖星星以及ESRB隐私认证标识。与信号橙区别在于更显金色，专用于*工具和标记*，而非*前进动作*。
- **导航金** (`{colors.nav-gold}` — #e48600): 深沉的橙金色，专用于主导航文字（游戏、系统、新闻、Nsider、下载）在碳条上发光。

### 界面底色
- **薰衣草金属色** (`{colors.canvas}` — #7a8aba): 主界面正文——所有模块嵌入的磨砂金属铬色。
- **浅薰衣草** (`{colors.periwinkle}` — #8ba1d4): 提升的中层面板（投票面板、系统卡片）——比画布亮一级，用于层级表现。
- **浅天蓝** (`{colors.sky}` / `{colors.canvas-soft}` — #9fbee7): 次级导航条和浅嵌入面板的填充色。
- **浅薰衣草紫** (`{colors.lavender}` — #acace7): 首页主视觉区域和侧边推广卡片。
- **浅冰色** (`{colors.ice}` — #c0d5e6): 新闻主视觉面板区域。
- **Chrome Indigo** (`{colors.chrome-indigo}` — #3d4f97): 每个板块下方的斜边边框/阴影线，以及导航标签页的前导倾斜边缘。
- **Muted Indigo** (`{colors.muted-indigo}` — #60619c): 未激活的标签页和凹陷的铬色。
- **Platinum Gray** (`{colors.platinum}` — #dedede): 列表行和内嵌内容的背景表面——新闻标题和归档行位于这一清爽的铂金色背景上。
- **White** (`{colors.surface}` — #ffffff): 内容卡片、表单字段、logo 胶囊按钮，以及列表行高亮。

### 文字
- **Carbon Navy** (`{colors.ink}` — #21242e): 在浅铬色背景上的主要文本，以及深色命令层（导航栏、轨道按钮、页脚）的填充色。
- **Chrome Indigo** (`{colors.ink-soft}` — #3d4f97): 次级文本和小写字母铬色标签。
- **White** (`{colors.on-primary}` — #ffffff): 在碳色、红色和橙色铬色背景上的文本。

### 语义色
- **Error / Alert** (`{colors.error}` — #e60012): 验证和破坏性状态复用品牌红色。
- **Systems Teal** (`{colors.systems-teal}` — #206479): 页面强调色调——系统首屏的电路板青色区域。
- **Games Red** (`{colors.games-red}` — #a7282b): 页面强调色调——游戏首屏的模糊运动赛道区域。

## 字体排版

> **中文导读**　标题样张使用 `Arial`，字号 `13px`，字重 `700`，行高 `1`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `nav-link` | `Arial` | `13px` | `700` | `1` | `0.5px` |
| `ui-label` | `Arial` | `11px` | `700` | `1.1` | `0.5px` |
| `display` | `Arial Black` | `44px` | `900` | `1` | `0` |
| `hero-tagline` | `Arial` | `15px` | `700` | `1.3` | `0` |
| `body` | `Arial` | `12px` | `400` | `1.4` | `0` |
| `link` | `Arial` | `12px` | `700` | `1.4` | `0` |
| `micro` | `Arial` | `10px` | `400` | `1.3` | `0` |

### 字体族
时代的网页安全现实是——全篇皆为 **Arial / Helvetica**，没有网页字体。系统字符的呈现并非来自字体选择，而是来自*处理方式*：每个chrome标签均采用紧密的大写字距，首屏字标则采用厚重的描边与阴影显示风格，模仿console盒装艺术字标。正文使用普通细小的Arial；链接则同属Arial字体，但加粗，字号为`{colors.ink-soft}`。

微标签（左侧垂直栏标签、页脚细小说明）采用特定时期小位图渲染的 Arial 字体所具有的柔和像素化特征——为实现真实还原，建议将 Arial 与像素风格字体如 **Silkscreen** 或 **VT323** 配合使用，字号范围为 10–11px。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display}` | 44px | 900 | 1 | 0 | 首屏盒装艺术字标（白色，厚重描边 + 硬阴影） |
| `{typography.hero-tagline}` | 15px | 700 | 1.3 | 0 | 首屏辅助标语（“精美的图形，出色的声音……”） |
| `{typography.nav-link}` | 13px | 700 | 1 | 0.5px | 一级导航菜单文字，大写 |
| `{typography.ui-label}` | 11px | 700 | 1.1 | 0.5px | 栏目标题标签、面板标题、按钮文字——大写 |
| `{typography.link}` | 12px | 700 | 1.4 | 0 | 新闻标题链接，“阅读更多” |
| `{typography.body}` | 12px | 400 | 1.4 | 0 | 描述文字、投票文本、信息框内容 |
| `{typography.micro}` | 10px | 400 | 1.3 | 0 | 底部版权、日历单元格、细小说明 |

### 排版原则
- **大写加字距是 Chrome 的声音。** 每个结构标签——导航文字、面板标题（“官方新闻”、“精选站点”、“玩家投票”）、按钮文字——均使用大写 Arial Bold，字距为半像素。看起来就像控制器上的丝印传奇。
- **显示类型为描边，从不为平面。** 首屏主视觉文字始终带有明显的对比描边和硬性偏移阴影，使其从照片背景中突出——这是盒子艺术的惯例。
- **正文保持小巧低调。** 在 12px 字号下，说明性文字从不与 Chrome 元素竞争；层级完全由标签和摄影构成。

### 关于字体替代方案
Arial 全系统免费提供，无需替代。为重现微标签的位图渲染效果，需叠加一个像素字体（**Silkscreen**、**VT323** 或 **Press Start 2P**，用于最粗的图例），层叠量设为 10–11px，并关闭抗锯齿。显示的字标为定制的徽标字体；最接近的开源替代方案是 **Archivo Black**（斜体）或 **Arial Black**，配合 CSS 文本描边，并设置 `text-shadow` 偏移量。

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
| `section` | `48px` |

### 间距系统
- **基础单位**：8px (`{spacing.sm}`) — 列表行与网格单元格之间的栏间距节奏。
- **令牌**：`{spacing.xxs}` 2px · `{spacing.xs}` 4px · `{spacing.sm}` 8px · `{spacing.md}` 12px · `{spacing.lg}` 16px · `{spacing.xl}` 24px · `{spacing.xxl}` 32px · `{spacing.section}` 48px
- 面板具有 **12px 内部内边距**（`{spacing.md}`）；较大内容模块使用 **16px**（`{spacing.lg}`）。模块间间距为 16–24px。布局刻意紧凑——空白区域是面板之间的结构缝，而非奢侈设计。

### 网格与容器
- **固定宽度画布** ~780–830px 宽（桌面时代的固定表格布局，居中）。不支持流式缩放——界面尺寸固定为单个目标窗口，如同应用程序。
- **顶部栏行**：马里奥吉祥物加气泡对话框（左侧）和搜索模块（右侧）悬浮在 chrome 之上。
- **双导航栏**：一个碳色主栏（logo + 5 区域文字 + Code Bank / Game Finder 工具标签）叠加在一条薰衣草色次级条上（Parents, Customer Service, Corporate, Global, Privacy, Store, Contact）
- **正文**：一个全宽首屏面板，随后是**两栏分区**——一个约三分之二内容区域的堆叠面板（官方新闻列表，精选站点 2×2 网格等）与一个约三分之一的**右侧操作栏**（登录 / 订阅 / 新闻简讯 / 帮助按钮，一个信息框，一个侧边推广卡片）
- **左侧栏**：一个细长的垂直标签条，旋转排列（Top Ten, Top Rentals, Player's Choice, ESRB 评级），裁剪至 chrome 边缘

### 空白空间设计哲学
空白区域是**工程缝合线**，而非留白空间。模块彼此紧贴，仅由细小的 `{colors.chrome-indigo}` 倾斜线和几像素画布分隔，使视线自然感知为一组组面板。密度是刻意设计的：它让页面呈现出一个紧凑的控制面板，所有内容均一触即达

### 响应式策略

#### 断点
| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 仅限桌面端 | ~780–830px 固定 | 原生且唯一的目标——固定宽度的应用式布局 |
| 窄窗口 | < 780px | 水平滚动（不重排）；表格布局不会坍缩 |

这是一个**非响应式、固定画布**的设计。它针对单一桌面窗口尺寸创建，不会重新排版。一个忠实的*现代*重实现应保留桌面环境中的固定边框隐喻，并在小于~720px时，将右侧操作栏堆叠至内容列下方，将双导航栏合并为一个碳色栏，并添加展开切换按钮。

#### 触摸目标
原始设计阶段（仅鼠标时代）未考虑此项；按钮和芯片的高度为 18–28px。现代版本必须将 `{components.button-primary}`、`{components.button-icon-arrow}`、`{components.radio-option}` 的点击区域扩大至至少 44×44px。

#### 压缩策略
在现代窄视口下：双导航栏 → 单碳色栏 + 菜单展开；双列正文 → 单列堆叠，右侧操作栏移至内容下方；左侧旋转标签条 → 变为水平滚动芯片行或移除；固定首屏 → 流体全屏首屏，保留轮廓化品牌标识。

#### 图片行为
首屏字段是**全屏摄影图层**，裁剪至面板的斜角矩形内；特色站点和游戏卡片为固定像素缩略图（~95×60px），以紧密网格排列。不使用懒加载（该时代尚未出现）。产品渲染置于纹理背景上，而非透明裁切区域。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

该系统中的深度是**物理倒角模拟**，而非软阴影。不存在模糊的投影词汇；每个面板都呈现出一块凸起的注塑塑料的视觉效果。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 — 内嵌 | 嵌入画布；`{colors.chrome-indigo}` 较深的上边缘，较浅的下边缘 | 列表行、表单字段、画布主体本身 |
| 1 — 板件 | 平面面板；较亮的顶部高光，`{colors.chrome-indigo}` 底部阴影线 | 内容面板、系统卡片、信息框 |
| 2 — 提升芯片 | 带明亮上边缘和硬质底部阴影的倒角按钮 | 工具芯片、提交/确认按钮、导航标签页 |
| 3 — 命令板 | `{colors.carbon}` 接近黑色，带有网纹纹理，位于“铬材之上” | 顶部导航栏、右侧栏按钮、底部栏 |

### 装饰性深度
深度也通过**纹理与摄影**体现：碳板上的网纹点阵呈现出凹陷的扬声器格栅效果；主视觉区域采用运动模糊、电路板图案以及带有自身投影阴影的产品渲染，形成真实的画面纵深感；外层铬材的倒角边缘暗示了机加工面板的轮廓。左侧栏旋转标签看起来像是“嵌入”在主铬材之后，是一个细微但有效的分层提示。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（2px）、`sm`（4px）、`md`（6px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `2px` |
| `sm` | `4px` |
| `md` | `6px` |
| `lg` | `10px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 默认样式 — 导航栏、页脚、大多数chrome面板（锐角/倒角，非圆角）|
| `{rounded.xs}` | 2px | 工具按钮、表单字段、徽章|
| `{rounded.sm}` | 4px | 小型面板、特色卡片、列表行|
| `{rounded.md}` | 6px | 内容面板、首屏面板|
| `{rounded.lg}` | 10px | 外层区域面板、吉祥物气泡|
| `{rounded.full}` | 9999px | 标志跑道胶囊形、无线电圆点、圆箭头徽章|

特征是 **锐利中带有节制的圆润**。chrome部分采用硬边，常为 *倒角*（角落切割 45° 而非圆弧）—— 这是制造面板的典型风格。圆润仅出现在表示物理控件的位置：完整的胶囊形标志、圆形无线电按钮，以及圆形的Signal-Orange箭头徽章。现代设计应避免过度圆润每个角落；锐角面板与少数胶囊元素之间的张力，才是整体风格的精髓。

### 摄影几何
首屏摄影填充斜切矩形，比例约为 4:1（横幅）和 16:9，在面板内全 bleed。重点网站和游戏缩略图为近 4:3 的固定方块（~95×60px），由 1–2px `{colors.chrome-indigo}` 边框环绕，`{rounded.sm}` 角落。吉祥物为透明剪影，叠加在标题栏上，打破矩形网格以体现个性。

## 组件与状态

> **中文导读**　以 `nav-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“双人竞速积分”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `nav-bar` | `背景色 {colors.carbon} · 文字色 {colors.nav-gold} · 排版 {typography.nav-link} · 圆角 {rounded.none} · 内边距 {spacing.sm} · 高度 28px` |
| `subnav-strip` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.ui-label} · 圆角 {rounded.none} · 内边距 {spacing.xs}` |
| `logo-pill` | `背景色 {colors.surface} · 文字色 {colors.primary} · 排版 {typography.display} · 圆角 {rounded.full} · 内边距 {spacing.xs}` |
| `button-primary` | `背景色 {colors.amber} · 文字色 {colors.carbon} · 排版 {typography.ui-label} · 圆角 {rounded.xs} · 内边距 {spacing.md}` |
| `button-primary-pressed` | `背景色 {colors.nav-gold} · 文字色 {colors.carbon} · 排版 {typography.ui-label} · 圆角 {rounded.xs} · 内边距 {spacing.md}` |
| `button-submit` | `背景色 {colors.signal} · 文字色 {colors.on-primary} · 排版 {typography.ui-label} · 圆角 {rounded.xs} · 内边距 {spacing.lg}` |
| `button-secondary` | `背景色 {colors.carbon} · 文字色 {colors.on-primary} · 排版 {typography.ui-label} · 圆角 {rounded.none} · 内边距 {spacing.md}` |
| `button-icon-arrow` | `背景色 {colors.signal} · 文字色 {colors.on-primary} · 圆角 {rounded.full} · size 22px` |
| `button-arrow-chip` | `背景色 {colors.signal} · 文字色 {colors.on-primary} · 圆角 {rounded.xs} · 内边距 {spacing.xs} · size 18px` |
| `search-field` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.xs} · 内边距 {spacing.xs} · 高度 20px` |
| `text-input` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.xs} · 内边距 {spacing.xs} · 高度 20px` |
| `select-dropdown` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.xs} · 内边距 {spacing.xs} · 高度 24px` |
| `field-label` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.link} · 圆角 {rounded.none} · 内边距 {spacing.xxs}` |
| `form-panel` | `背景色 {colors.platinum} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.md} · 内边距 {spacing.lg}` |
| `dotted-divider` | `背景色 {colors.muted-indigo} · 文字色 {colors.muted-indigo} · 圆角 {rounded.none} · 高度 1px` |
| `hero-panel` | `背景色 {colors.lavender} · 文字色 {colors.surface} · 排版 {typography.display} · 圆角 {rounded.md} · 内边距 {spacing.lg}` |
| `section-label-bar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.ui-label} · 圆角 {rounded.none} · 内边距 {spacing.sm}` |
| `news-row` | `背景色 {colors.platinum} · 文字色 {colors.ink-soft} · 排版 {typography.link} · 圆角 {rounded.sm} · 内边距 {spacing.sm}` |
| `featured-tile` | `背景色 {colors.carbon} · 文字色 {colors.on-primary} · 排版 {typography.micro} · 圆角 {rounded.sm} · 内边距 {spacing.xxs}` |
| `poll-panel` | `背景色 {colors.periwinkle} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.md} · 内边距 {spacing.md}` |
| `radio-option` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.full} · size 12px` |
| `info-box` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.sm} · 内边距 {spacing.md}` |
| `promo-card` | `背景色 {colors.lavender} · 文字色 {colors.ink} · 排版 {typography.display} · 圆角 {rounded.sm} · 内边距 {spacing.md}` |
| `system-tile` | `背景色 {colors.periwinkle} · 文字色 {colors.ink} · 排版 {typography.ui-label} · 圆角 {rounded.sm} · 内边距 {spacing.sm}` |
| `link-row-card` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.sm} · 内边距 {spacing.sm}` |
| `calendar-widget` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.micro} · 圆角 {rounded.sm} · 内边距 {spacing.sm}` |
| `left-rail-tab` | `背景色 {colors.carbon} · 文字色 {colors.canvas-soft} · 排版 {typography.ui-label} · 圆角 {rounded.none} · 内边距 {spacing.xs}` |
| `footer-bar` | `背景色 {colors.carbon} · 文字色 {colors.canvas-soft} · 排版 {typography.micro} · 圆角 {rounded.none} · 内边距 {spacing.lg}` |
| `esrb-badge` | `背景色 {colors.amber} · 文字色 {colors.carbon} · 排版 {typography.micro} · 圆角 {rounded.xs} · 内边距 {spacing.xxs}` |
| `esrb-rating-square` | `背景色 {colors.surface} · 文字色 {colors.carbon} · 排版 {typography.ui-label} · 圆角 {rounded.xs} · size 20px` |
| `mascot-bubble` | `背景色 {colors.surface} · 文字色 {colors.carbon} · 排版 {typography.micro} · 圆角 {rounded.lg} · 内边距 {spacing.sm}` |
| `ex-pricing-tier` | `description Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface. · 背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.lg} · 内边距 {spacing.md}` |
| `ex-pricing-tier-featured` | `description Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode). · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.lg} · 内边距 {spacing.md}` |
| `ex-product-selector` | `description What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery). · 背景色 {colors.surface} · 圆角 {rounded.lg} · 内边距 {spacing.md}` |
| `ex-cart-drawer` | `description Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart). · 背景色 {colors.surface} · 圆角 {rounded.lg} · 内边距 {spacing.md} · item-divider {colors.hairline}` |
| `ex-app-shell-row` | `description Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.sm} · 内边距 {spacing.sm} {spacing.md}` |
| `ex-data-table-cell` | `description Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm. · headerBackground {colors.canvas-soft} · 表头排版 {typography.ui-label} · 正文排版 {typography.body} · cellPadding {spacing.xs} {spacing.sm} · rowBorder {colors.hairline}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside. · 背景色 {colors.surface} · 圆角 {rounded.lg} · 内边距 {spacing.md}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as feature-card with elevated shadow. · 背景色 {colors.surface} · 圆角 {rounded.lg} · 内边距 {spacing.md}` |
| `ex-empty-state-card` | `description Empty-state illustration frame. · 背景色 {colors.canvas-soft} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · 图注排版 {typography.body}` |
| `ex-toast` | `description Toast notification surface — feature-card shape + medium shadow. · 背景色 {colors.surface} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md} · 排版 {typography.body}` |

> 未记录悬停状态。以下每项规范均涵盖默认状态和（若提取）按下/激活状态。变体作为独立 `components:` 条目存在。

### 导航

**`nav-bar`** — 一级顶部导航
- `{colors.carbon}` 板块，带有轻微半色调点纹，高约 ~28px，左侧显示 `{components.logo-pill}`，中间五个 `{colors.nav-gold}` 区域文字使用 `{typography.nav-link}` 大写，右侧为琥珀色的“代码银行”/“游戏查找”功能标签。锐角 (`{rounded.none}`)，`{spacing.sm}` 内边距。

**`subnav-strip`** — 二级导航
- 一条 `{colors.canvas-soft}` 天蓝色条带位于导航栏下方，承载功能链接（家长、客户服务、企业、全球、隐私、商店、联系）使用 `{typography.ui-label}` `{colors.ink}`，由细线分隔。锐角，`{spacing.xs}` 内边距。

**`left-rail-tab`** — 旋转区域标签
- 一条细长的垂直 `{colors.carbon}` 选项卡条（Top Ten、Top Rentals、Player's Choice、ESRB Ratings），`{typography.ui-label}` 文字垂直旋转，置于 `{colors.canvas-soft}`，左边缘裁剪。尖角，`{spacing.xs}` 内边距。

### 品牌与顶部导航

**`logo-pill`** — 家电赛道标志
- `{colors.primary}` 红色字标置于白色 `{rounded.full}` 赛道胶囊内，轮廓线描边。位于导航栏左侧。`{spacing.xs}` 内边距。

**`mascot-bubble`** — 马里奥欢迎气泡
- 白色 `{rounded.lg}` 圆角矩形气泡带尾，内含“Welcome to Nintendo.com!”文字，`{typography.micro}` `{colors.carbon}`，与顶部导航中的马里奥剪影搭配。`{spacing.sm}` 内边距。

### 按钮

**`button-primary`** — 橙色工具/去芯片
- `{colors.amber}` 填充，`{colors.carbon}` 文字使用 `{typography.ui-label}`，`{rounded.xs}` 角度，`{spacing.md}` 内边距，顶部有斜面高亮。日常工具按钮（Code Bank、Game Finder、Go）。
- 按下状态为 **`button-primary-pressed`** — 填充加深至 `{colors.nav-gold}`。

**`button-submit`** — 向前/提交
- `{colors.signal}` 橙色填充，`{colors.on-primary}` 白色文字使用 `{typography.ui-label}`，`{rounded.xs}`，`{spacing.lg}` 内边距。提交操作（投票提交、进入档案库）。

**`button-secondary`** — 右侧栏操作按钮
- `{colors.carbon}` 近黑色块状，`{colors.on-primary}` 白色文字使用 `{typography.ui-label}`，尖角 `{rounded.none}`，`{spacing.md}` 内边距，带有小前导图标。用于右侧栏的登录/订阅/新闻简报/帮助。

**`button-icon-arrow`** — 圆形向前箭头
- 一个 22px `{colors.signal}` 橙色 `{rounded.full}` 的圆盘，带有白色斜杠——首屏面板和节段链接中的主要“前往”操作提示。

**`button-arrow-chip`** — 标题斜杠芯片
- 一个 18px `{colors.signal}` 橙色 `{rounded.xs}` 的芯片，带有白色向右的斜杠，位于每个 `{components.news-row}` 的右侧端点，用于跳转至文章。

### 输入与表单

**`search-field`** — 页眉搜索输入框
- 白色 `{colors.surface}` 输入框，`{colors.ink}` 文字使用 `{typography.body}`，`{rounded.xs}` 角落，1px `{colors.hairline}` 边框，高度约 ~20px，搭配一个“全部”分类下拉菜单和一个琥珀色的“前往”芯片。

**`text-input`** — 通用文本输入框
- 与 `search-field` 相同的结构：白色填充，`{colors.ink}` 文字，`{rounded.xs}`，`{colors.hairline}` 1px 边框，`{spacing.xs}` 内边距。用于登录表单（用户名 / 密码 / 邮箱）、新闻归档关键词和日期字段。

**`select-dropdown`** — 原生下拉选择（“点击选择”）
- 白色 `{colors.surface}` 输入框，`{colors.ink}` 文字使用 `{typography.body}`，`{rounded.xs}` 角落，带有硬边 1px `{colors.carbon}` 边框（比输入框更锐利），在右侧边缘闭合于一个斜角的原生下拉斜杠按钮。高度约 ~24px，`{spacing.xs}` 内边距。用于注册表单中的月份 / 年份选择器。

**`field-label`** — 表单内联标签
- 一个粗体 `{colors.ink}` 标签，使用 `{typography.link}`（Arial Bold 12px），位于其输入框左侧（用户名、密码、邮箱、月份、年份）。`{rounded.none}`，`{spacing.xxs}` 内边距。

**`radio-option`** — 投票单选按钮
- 一个 12px 白色 `{rounded.full}` 单选圆点，搭配一个 `{colors.hairline}` 轨道，与 `{typography.body}` 选项文字配合使用。用于玩家投票。

**`form-panel`** — 表单容器（登录 / 注册）
- 一个 `{colors.platinum}` 浅灰色 `{rounded.md}` 区域，内含表单，顶部配有 `{components.section-label-bar}` 标题（≡ 登录 / ≡ 注册）。`{spacing.lg}` 内部结构。登录页面将两个表单并列排列。

**`dotted-divider`** — 点状发线分隔线
- 一个 1px 点状 `{colors.muted-indigo}` 分隔线，用于表单子部分之间（如“注意：”行、“忘记密码？”）。一个反复出现的 Y2K 铬金属细节——采用点状而非实线。

### 卡片与面板

**`hero-panel`** — 摄影主视觉板块
- 一个 `{rounded.md}` 倾斜矩形，内填全屏产品摄影，背景为页面色调（`{colors.lavender}` / `{colors.systems-teal}` / `{colors.games-red}`），顶部配有带描边的 `{typography.display}` 标识和一个 `{components.button-icon-arrow}` 召唤行动。`{spacing.lg}` 内部结构。

**`section-label-bar`** — 面板标题
- 一个 `{colors.canvas}` 标题条，左侧带有小网格/列表图标，上方为大写 `{typography.ui-label}` 标题（“官方新闻”、“精选站点”、“玩家投票”）。角部锐利，`{spacing.sm}` 内边距。每个内容模块均以该标题收尾。

**`news-row`** — 大标题列表行
- 一个 `{colors.platinum}` `{rounded.sm}` 行，包含一个小类图标、一个 `{typography.link}` 大标题（`{colors.ink-soft}`），以及尾部的 `{components.button-arrow-chip}`。`{spacing.sm}` 内边距。嵌套于“官方新闻”/“其他头条”列表中。

**`featured-tile`** — 精选站点缩略图
- 一个 `{colors.carbon}` 边框的 `{rounded.sm}` 图片块（~95×60px），包含一个截图缩略图，配以 `{typography.micro}` URL 标题（例如 www.pokemon.com）。紧凑的 `{spacing.xxs}` 内边距，以 2×2 网格排列。

**`poll-panel`** — 玩家投票模块
- 一个 `{colors.periwinkle}` 升起的 `{rounded.md}` 板块，提出一个问题，列出 `{components.radio-option}` 个选项，以 `{components.button-submit}` 结尾。`{spacing.md}` 内部设计。

**`info-box`** — “什么是”说明卡片
- 一个白色 `{colors.surface}` `{rounded.sm}` 卡片，带有琥珀色标题标签（“什么是 — 游戏查找”），以及 `{typography.body}` 说明性文字。`{spacing.md}` 内边距。位于右侧栏。

**`promo-card`** — 侧边产品推广
- 一个 `{colors.lavender}` `{rounded.sm}` 卡片，上方放置一个轮廓产品标志（例如 Game Boy Advance），背景为小型产品渲染图，位于右侧栏。`{spacing.md}` 内边距。

**`system-tile`** — 硬件网格卡片（系统页面）
- 一个 `{colors.periwinkle}` `{rounded.sm}` 图片块，包含一个主机渲染图，背景为电路板，系统名称以轮廓形式呈现（Nintendo 64、超级任天堂、Game Boy）。`{spacing.sm}` 内边距，以 2×3 网格排列。

**`link-row-card`** — 工具链接卡片（系统页面）
- 一个白色 `{rounded.sm}` 卡片，带有琥珀色标签标签（技术帮助、门店定位、在线商店）、一个图标，以及一条 `{typography.body}` 描述。`{spacing.sm}` 内边距。

**`calendar-widget`** — 月历（新闻页面）
- 一个白色 `{rounded.sm}` 网格日历，置于 `{typography.micro}` 中，带有 `{colors.carbon}` 标题栏（例如“六月 01”），突出显示事件日期，并配有月份选择下拉菜单。`{spacing.sm}` 内边距。

### 标签与页脚

**`esrb-badge`** — ESRB 隐私认证标志
- 一个小型 `{colors.amber}` `{rounded.xs}` 标签，显示“ESRB — 隐私认证”，颜色为 `{typography.micro}` `{colors.carbon}`，固定在页脚位置

**`esrb-rating-square`** — 游戏内容评级方块
- 一个 20px 白色 `{rounded.xs}` 方块，标注内容评级字母（E、T），颜色为 `{typography.ui-label}` `{colors.carbon}`，位于每款游戏卡片上

**`footer-bar`** — 页脚
- 一个 `{colors.carbon}` 阴角板，包含“©1997–2001 Nintendo…”版权信息，颜色为 `{typography.micro}` `{colors.canvas-soft}`，ESRB 标志及隐私链接。角部锐利，`{spacing.lg}` 内边距

### 示例（示意性）

> 套件镜像演示表面。每个 `ex-*` 条目均引用品牌原生组件，以便下游消费者（`/preview-design`、`/generate-kit`）一致地重新设计相同的 10 表面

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

> **中文导读**　应用到怀旧游戏时，保持“千禧蓝紫金属面板”的视觉层次。用于现代极简文档前，先复核信息密度与主操作的可见性。

### 做
- 每个区域均构建为 **斜面板**：一个 `{colors.canvas}` 主体，顶部边缘更明亮，下方带有 `{colors.chrome-indigo}` 阴影线。整体“组装机器”的感觉依赖于此
- 将暖色仅用于 **引导标识** — `{colors.nav-gold}` 用于导航文字，`{colors.amber}` 用于功能/标签，`{colors.signal}` 用于前进/提交操作。冷色铬材质永不承载操作色
- 保持结构标签使用 **全大写 Arial Bold 字体，0.5px 字距** (`{typography.ui-label}`) — 这是整个系统丝印图例的发声方式。
- 将首屏主视觉文字标志渲染为 **描边加投影的 `{typography.display}`**，覆盖全 bleed 的照片背景，背景色调按页面配色。
- 使用 `{colors.carbon}` 配合网纹纹理作为 **命令层**（导航栏、右侧栏、页脚）的视觉元素，以区分“系统控制”与“内容”。
- 让面板之间 **紧贴拼接**，采用细边倒角缝线；密度是预期的纹理表现。
- 默认角部为 **锐角/倒角** (`{rounded.none}`)；仅在 logo 胶囊形、单选按钮圆点、圆箭头徽章 上增加圆润。

### 不做
- 不要让每个角都变得柔和 —— 将锐利的金属质感变为统一的圆角卡片系统，会抹去制造面板的识别特征。
- 不要引入 **柔和模糊的投影** 来表达层级；此处的深度应体现为硬倒角和图像摄影，而非 Material 系统的层级表现。
- 不要让 `{colors.signal}` 和 `{colors.amber}` 进入装饰性使用 —— 温暖色必须始终代表“在此操作”。
- 不要在页面色调首屏（`{colors.systems-teal}`、`{colors.games-red}`）之外添加强调色；稳态的金属色严格限定为冷色紫灰 + 炭色。
- 不要扩大正文或空白区域以形成轻盈的现代布局；密集、固定画布的排版是品牌特征。
- 不要将双导航结构（金色主文字置于浅色次级条带之上）简化为一条条目——分层命令层级是标志性设计。
- 不渲染首屏主视觉或系统标识文字为平面文本；缺少描边与阴影时，会完全失去盒装艺术的参考感。

## 设计词元原值

```yaml
---
version: alpha
name: Nintendo.com (2001) Analysis
description: An analysis of Nintendo.com's 2001 design language — a brushed-periwinkle "console chrome" interface where every panel is a beveled metal plate, navigation glows amber over a halftone-dotted carbon bar, and bold outlined display type sits on circuit-board hero fields. A Y2K hardware aesthetic that treats the web page like the faceplate of a game system.

colors:
  primary: "#e60012"          # Nintendo Red — racetrack logo, alert
  signal: "#f68d1f"           # Signal Orange — forward cues, submit, "Play It On"
  amber: "#ecab37"            # Amber — utility buttons, info-box tabs, badges
  nav-gold: "#e48600"         # Nav Gold — top-nav menu links
  canvas: "#7a8aba"           # Periwinkle metallic — primary interface body
  canvas-soft: "#9fbee7"      # Pale Sky — secondary-nav strip, light inset panels
  sky: "#9fbee7"              # Pale Sky alias
  lavender: "#acace7"         # Pale Lavender — home hero field
  ice: "#c0d5e6"              # Pale Ice — news hero field
  periwinkle: "#8ba1d4"       # Light Periwinkle — raised mid panels
  chrome-indigo: "#3d4f97"    # Chrome Indigo — beveled borders, tab edges
  muted-indigo: "#60619c"     # Muted Indigo — inactive tabs, secondary chrome
  platinum: "#dedede"         # Platinum Gray — list-row / inset content surface
  surface: "#ffffff"          # White — content cards, list-row highlight
  carbon: "#21242e"           # Carbon Navy — nav bar, dark buttons, footer, ink
  hairline: "#5a5f8c"         # blended bevel divider
  ink: "#21242e"              # primary text on light
  ink-soft: "#3d4f97"         # secondary text / chrome labels
  on-primary: "#ffffff"       # text on dark/red/orange chrome
  systems-teal: "#206479"     # Systems hero circuit-board cyan
  games-red: "#a7282b"        # Games F-1 racing hero
  error: "#e60012"            # validation / destructive (shares brand red)

typography:
  nav-link:
    fontFamily: Arial
    fontSize: 13px
    fontWeight: 700
    lineHeight: 1
    letterSpacing: 0.5px
  ui-label:
    fontFamily: Arial
    fontSize: 11px
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: 0.5px
  display:
    fontFamily: Arial Black
    fontSize: 44px
    fontWeight: 900
    lineHeight: 1
    letterSpacing: 0
  hero-tagline:
    fontFamily: Arial
    fontSize: 15px
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: 0
  body:
    fontFamily: Arial
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  link:
    fontFamily: Arial
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1.4
    letterSpacing: 0
  micro:
    fontFamily: Arial
    fontSize: 10px
    fontWeight: 400
    lineHeight: 1.3
    letterSpacing: 0

rounded:
  none: 0px
  xs: 2px
  sm: 4px
  md: 6px
  lg: 10px
  full: 9999px

spacing:
  xxs: 2px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  xxl: 32px
  section: 48px

components:
  nav-bar:
    backgroundColor: "{colors.carbon}"
    textColor: "{colors.nav-gold}"
    typography: "{typography.nav-link}"
    rounded: "{rounded.none}"
    padding: "{spacing.sm}"
    height: 28px
  subnav-strip:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.ui-label}"
    rounded: "{rounded.none}"
    padding: "{spacing.xs}"
  logo-pill:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.primary}"
    typography: "{typography.display}"
    rounded: "{rounded.full}"
    padding: "{spacing.xs}"
  button-primary:
    backgroundColor: "{colors.amber}"
    textColor: "{colors.carbon}"
    typography: "{typography.ui-label}"
    rounded: "{rounded.xs}"
    padding: "{spacing.md}"
  button-primary-pressed:
    backgroundColor: "{colors.nav-gold}"
    textColor: "{colors.carbon}"
    typography: "{typography.ui-label}"
    rounded: "{rounded.xs}"
    padding: "{spacing.md}"
  button-submit:
    backgroundColor: "{colors.signal}"
    textColor: "{colors.on-primary}"
    typography: "{typography.ui-label}"
    rounded: "{rounded.xs}"
    padding: "{spacing.lg}"
  button-secondary:
    backgroundColor: "{colors.carbon}"
    textColor: "{colors.on-primary}"
    typography: "{typography.ui-label}"
    rounded: "{rounded.none}"
    padding: "{spacing.md}"
  button-icon-arrow:
    backgroundColor: "{colors.signal}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.full}"
    size: 22px
  button-arrow-chip:
    backgroundColor: "{colors.signal}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.xs}"
    padding: "{spacing.xs}"
    size: 18px
  search-field:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.xs}"
    padding: "{spacing.xs}"
    height: 20px
  text-input:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.xs}"
    padding: "{spacing.xs}"
    height: 20px
  select-dropdown:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.xs}"
    padding: "{spacing.xs}"
    height: 24px
  field-label:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.link}"
    rounded: "{rounded.none}"
    padding: "{spacing.xxs}"
  form-panel:
    backgroundColor: "{colors.platinum}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: "{spacing.lg}"
  dotted-divider:
    backgroundColor: "{colors.muted-indigo}"
    textColor: "{colors.muted-indigo}"
    rounded: "{rounded.none}"
    height: 1px
  hero-panel:
    backgroundColor: "{colors.lavender}"
    textColor: "{colors.surface}"
    typography: "{typography.display}"
    rounded: "{rounded.md}"
    padding: "{spacing.lg}"
  section-label-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.ui-label}"
    rounded: "{rounded.none}"
    padding: "{spacing.sm}"
  news-row:
    backgroundColor: "{colors.platinum}"
    textColor: "{colors.ink-soft}"
    typography: "{typography.link}"
    rounded: "{rounded.sm}"
    padding: "{spacing.sm}"
  featured-tile:
    backgroundColor: "{colors.carbon}"
    textColor: "{colors.on-primary}"
    typography: "{typography.micro}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xxs}"
  poll-panel:
    backgroundColor: "{colors.periwinkle}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: "{spacing.md}"
  radio-option:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.full}"
    size: 12px
  info-box:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md}"
  promo-card:
    backgroundColor: "{colors.lavender}"
    textColor: "{colors.ink}"
    typography: "{typography.display}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md}"
  system-tile:
    backgroundColor: "{colors.periwinkle}"
    textColor: "{colors.ink}"
    typography: "{typography.ui-label}"
    rounded: "{rounded.sm}"
    padding: "{spacing.sm}"
  link-row-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    padding: "{spacing.sm}"
  calendar-widget:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.micro}"
    rounded: "{rounded.sm}"
    padding: "{spacing.sm}"
  left-rail-tab:
    backgroundColor: "{colors.carbon}"
    textColor: "{colors.canvas-soft}"
    typography: "{typography.ui-label}"
    rounded: "{rounded.none}"
    padding: "{spacing.xs}"
  footer-bar:
    backgroundColor: "{colors.carbon}"
    textColor: "{colors.canvas-soft}"
    typography: "{typography.micro}"
    rounded: "{rounded.none}"
    padding: "{spacing.lg}"
  esrb-badge:
    backgroundColor: "{colors.amber}"
    textColor: "{colors.carbon}"
    typography: "{typography.micro}"
    rounded: "{rounded.xs}"
    padding: "{spacing.xxs}"
  esrb-rating-square:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.carbon}"
    typography: "{typography.ui-label}"
    rounded: "{rounded.xs}"
    size: 20px
  mascot-bubble:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.carbon}"
    typography: "{typography.micro}"
    rounded: "{rounded.lg}"
    padding: "{spacing.sm}"

  # ─── Examples (illustrative) — kit-mirror demonstration surfaces ───
  ex-pricing-tier:
    description: "Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface."
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.lg}"
    padding: "{spacing.md}"
  ex-pricing-tier-featured:
    description: "Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode)."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.lg}"
    padding: "{spacing.md}"
  ex-product-selector:
    description: "What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery)."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.md}"
  ex-cart-drawer:
    description: "Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart)."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.md}"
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
    headerTypography: "{typography.ui-label}"
    bodyTypography: "{typography.body}"
    cellPadding: "{spacing.xs} {spacing.sm}"
    rowBorder: "{colors.hairline}"
  ex-auth-form-card:
    description: "Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.md}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as feature-card with elevated shadow."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.md}"
  ex-empty-state-card:
    description: "Empty-state illustration frame."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
    captionTypography: "{typography.body}"
  ex-toast:
    description: "Toast notification surface — feature-card shape + medium shadow."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm} {spacing.md}"
    typography: "{typography.body}"

---
```
