# Al Jazeera · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　让黑色标题承担层次。橙色用于栏目和导读，多栏之间用细线分开。

阿尔 Jazeera 的新闻界面是一台印刷机，而非一个产品。页面是平整的 `{colors.canvas}` 纸张，边缘到边缘密密地排列着照片和密集的 Roboto 标题堆叠；没有阴影，没有色调卡片填充，没有装饰性渐变——层级完全由字重、规则和网格的纪律来承载。在这样严苛的风格中，品牌以单一饱和的橙色签名：`{colors.primary}` 标志块位于标题栏，以及每个板块顶部的短橙色条（“必读”、“观点”、“专题”）。橙色从不填充按钮，也从不用于链接颜色——它是一支标记笔，而非控制元素。

紧迫感自有其色彩。`{colors.live-red}` 专属于实时系统：标题栏旁的 LIVE 标签、突发报道带、逐分钟时间线的脉动点，以及持续报道中的 LIVE UPDATES 标签。相比之下，操作元素则保持低调，为黑色对象——注册和订阅采用紧凑的 `{colors.ink}` 胶囊按钮，`{rounded.lg}`，邮件订阅则为圆润的 `{rounded.xl}` 邮件胶囊——以确保任何元素都不与新闻图像争夺注意力。

公司网络页面翻转了极性，却保留了家族珠宝元素。在近黑色的 `{colors.network-canvas}` 背景上，一条 `{colors.night-navy}` 实用条和皇家 `{colors.indigo}` 首屏面板框出单色领导人物肖像；`{colors.gold}` 规则和 `{colors.amber}` 活跃链接承载着网络的镀金鹰徽身份；而 `{colors.rail-teal}` 和 `{colors.rail-red}` 标签处的鲜艳竖向轨道从边距延伸至整个区域。整体呈现为广播品牌标题语言应用于网页的效果。

**关键特性：**
- 平面白色纸张，零层级——`{colors.hairline}` 规则与留白在新闻界面中完成所有分隔
- 单色签名：`{colors.primary}` 仅以 logo 区出现，且在 `{typography.section-eyebrow}` 标签前的 8px 轮廓条中显示
- 专属实时新闻配色系统——`{colors.live-red}` 标签、条带和时间轴圆点通过`{colors.silver}` 轨道连接
- 紧凑的黑色胶囊控件（`{rounded.lg}`）和`{rounded.xl}`胶囊输入框；媒体缩略图圆角为`{rounded.md}`，文章图片保持方形
- 仅使用 Roboto 字体的层级结构，从 300 字重的全大写眉线到 900 字重的 LIVE 与 Trending 标签
- 网络次级界面层：`{colors.network-canvas}` 深色背景，`{colors.indigo}` 首屏面板，`{colors.gold}`/`{colors.amber}` 镀金装饰，以及青色/猩红色区域轨道
- 页面节奏为：白色页眉 → 实时条带 → 图片密集网格 → `{colors.soft}` 新闻简报卡片 → 白色页脚；网络页面则为：深蓝条带 → 白色导航栏 → 深色竖版画布 → 黑色页脚

## 配色

> **中文导读**　先看主色 `#fa9000`，再对照以下色值在背景、文字和操作中的分工。`primary`（#fa9000）、`on-primary`（#ffffff）、`live-red`（#c31833）、`ink`（#000000）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#fa9000` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `live-red` | `#c31833` | `专用色，参照下文` |
| `ink` | `#000000` | `文字与图形` |
| `charcoal` | `#333333` | `专用色，参照下文` |
| `slate` | `#595959` | `专用色，参照下文` |
| `canvas` | `#ffffff` | `画布` |
| `soft` | `#f0f0f0` | `专用色，参照下文` |
| `hairline` | `#d8d8d8` | `细边线` |
| `silver` | `#bebebe` | `专用色，参照下文` |
| `indigo` | `#272967` | `专用色，参照下文` |
| `night-navy` | `#100e2f` | `专用色，参照下文` |
| `network-canvas` | `#181818` | `专用色，参照下文` |
| `gold` | `#dba200` | `专用色，参照下文` |
| `amber` | `#ffa000` | `专用色，参照下文` |
| `select-gold` | `#ffc500` | `专用色，参照下文` |
| `rail-teal` | `#00cbca` | `专用色，参照下文` |
| `rail-red` | `#bc0000` | `专用色，参照下文` |
| `mist` | `#dddddd` | `专用色，参照下文` |
| `graphite` | `#323232` | `专用色，参照下文` |

新闻首页、实时博客以及网络领导层与奖项页面共享一种身份，贯穿两种对立极性。

### 品牌与强调色
- **Jazeera Orange**（`{colors.primary}` — #fa9000）：用于报头标识底色和栏目小标题旁的色条。只用于品牌识别，不表示交互。
- **实时红色** (`{colors.live-red}` — #c31833)：突发事件条带、LIVE标识、时间轴圆点、实时标签。纯粹“正在发生”的颜色，除此之外无其他。
- **金色** (`{colors.gold}` — #dba200)：网络规则与边框的装饰性镀金。
- **琥珀色** (`{colors.amber}` — #ffa000)：网络页面中激活的导航链接。
- **精选金色** (`{colors.select-gold}` — #ffc500)：网络在筛选器上采用的厚重 3px 控制边框。
- **轨道青色** (`{colors.rail-teal}`) 和 **轨道猩红** (`{colors.rail-red}`)：领导层网格旁的垂直栏目标签轨道——页面边距上呈现的广播下部色块。

### 界面底色
- **纸张色** (`{colors.canvas}` — #ffffff)：新闻画布、导航栏、页脚。
- **柔和色** (`{colors.soft}` — #f0f0f0)：新闻简报卡片填充色以及最细微的分隔色调。
- **夜画布** (`{colors.network-canvas}` — #181818): 人物卡片在网页面的深色背景。
- **皇家靛蓝** (`{colors.indigo}` — #272967): 页面标题背后的网络主视觉面板。
- **夜海军** (`{colors.night-navy}` — #100e2f): 网络的细窄工具条。
- **发线** (`{colors.hairline}` — #d8d8d8) 和 **银色** (`{colors.silver}` — #bebebe): 分隔线色调 — 列表分隔线、卡片边框以及实时时间轴轨道。

### 文字
- **墨色** (`{colors.ink}`): 标题、独立标签以及黑色胶囊填充。
- **炭黑** (`{colors.charcoal}` — #333333): 文章正文文字。
- **灰石色** (`{colors.slate}` — #595959): 次级文字、眉标标签、超大“最受欢迎”数字、输入框边框以及单色logo渲染。
- **雾色** (`{colors.mist}` — #dddddd): 在网络深色背景上的浅色文字。
- **灰黑色** (`{colors.graphite}` — #323232): 网络正文文字以及在浅色带上的规则线。

### 语义色
- 唯一的语义信号是 `{colors.live-red}` 表示实时/突发状态。没有成功或警告颜色 — 新闻界面保持中性。

### 品牌渐变
- 无。每个品牌表面均为平面填充；即使网络的靛蓝面板和金色规则线也均为实色。

## 字体排版

> **中文导读**　标题样张使用 `Roboto`，字号 `40px`，字重 `700`，行高 `1.2`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `headline-xl` | `Roboto` | `40px` | `700` | `1.2` | `0` |
| `headline-lg` | `Roboto` | `32px` | `700` | `1.25` | `0` |
| `headline-md` | `Roboto` | `24px` | `700` | `1.3` | `0` |
| `headline-sm` | `Roboto` | `18px` | `700` | `1.35` | `0` |
| `network-display` | `Roboto` | `36px` | `700` | `1.2` | `0` |
| `section-eyebrow` | `Roboto` | `24px` | `300` | `1.2` | `0` |
| `label-black` | `Roboto` | `14px` | `900` | `1` | `0` |
| `body` | `Roboto` | `16px` | `400` | `1.5` | `0` |
| `body-sm` | `Roboto` | `14px` | `400` | `1.45` | `0` |
| `caption` | `Roboto` | `12px` | `400` | `1.4` | `0` |
| `button` | `Roboto` | `16px` | `400` | `1` | `0` |

### 字体族
Roboto 负责整个系统——包括新闻和企业内容——从 300 字重的全大写眉部到 900 字重的状态标签。唯一的其他字体是网络自定义的 Al-Jazeera 字标，仅用于标志艺术。文章页面的正文文字采用 Roboto 中性 400 字重。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.headline-xl}` | 40px | 700 | 1.2 | 0 | 实时博客和文章导语标题 |
| `{typography.headline-lg}` | 32px | 700 | 1.25 | 0 | 首页顶部故事 |
| `{typography.headline-md}` | 24px | 700 | 1.3 | 0 | 卡片标题、简讯标题 |
| `{typography.headline-sm}` | 18px | 700 | 1.35 | 0 | 列表标题、热门内容行 |
| `{typography.network-display}` | 36px | 700 | 1.2 | 0 | 网络页面标题和领头人姓名 |
| `{typography.section-eyebrow}` | 24px | 300 | 1.2 | 0 | 位于橙色栏后的大写栏目标签 |
| `{typography.label-black}` | 14px | 900 | 1 | 0 | 热门、LIVE 和状态标签 |
| `{typography.body}` | 16px | 400 | 1.5 | 0 | 文章和界面正文 |
| `{typography.body-sm}` | 14px | 400 | 1.45 | 0 | 元数据、导航链接、页脚列 |
| `{typography.caption}` | 12px | 400 | 1.4 | 0 | 时间戳、署名、细小说明 |
| `{typography.button}` | 16px | 400 | 1 | 0 | 胶囊形标签文字 |

### 排版原则
- 字重构成层级：700 用于所有标题层级，300 用于轻盈的全大写眉线，900 专用于极小的紧急标签——同一字体族内刻意拉宽的 300↔900 间距
- 标题设置紧密密集；系统不仅容忍，甚至拥抱拥挤的新闻网格。
- 时间戳和线框风格的元数据位于 `{typography.caption}` `{colors.slate}`，始终处于标题区块的从属位置。

### 关于字体替代方案
Roboto 是开源字体——可直接使用。Al-Jazeera 品牌标识字母设计为专有Logo艺术，不得用任何文本字体进行近似。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（2px）、`xs`（4px）、`sm`（8px）、`md`（12px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `2px` |
| `xs` | `4px` |
| `sm` | `8px` |
| `md` | `12px` |
| `lg` | `16px` |
| `xl` | `20px` |
| `xxl` | `24px` |
| `huge` | `30px` |

### 间距系统
- **基础单位**：8px，搭配紧凑的 2/4px 步长，用于Chrome和元数据。
- **令牌（前置内容）**：`{spacing.xxs}` 2px · `{spacing.xs}` 4px · `{spacing.sm}` 8px · `{spacing.md}` 12px · `{spacing.lg}` 16px · `{spacing.xl}` 20px · `{spacing.xxl}` 24px · `{spacing.huge}` 30px
- 新闻密度保持间距较小——卡片之间为 `{spacing.sm}`-`{spacing.lg}`；简讯卡片内边距为 `{spacing.xl}`；网络板块留白为 `{spacing.xxl}`+。

### 网格与容器
- 首页采用紧凑的 1100px 列式新闻网格：主新闻 + 次级列 + 边栏，随后为全宽区块（视频轮播、专题、图集）。
- 实时博客采用单列阅读区加右侧边栏；更新内容以带时间戳的区块堆叠呈现。
- 网络页面采用满屏带状布局：首屏主视觉面板，随后是 4 增强的竖向网格，左侧边栏占据左边距。

### 空白空间设计哲学
留白按栏位计算。设计刻意紧凑——间距来自细线规则、时间戳和字重对比，而非空隙。只有网络页面在人物图像周围允许充足的深色留白。

### 响应式策略

#### 断点
| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 桌面端 | 1280px | 全新闻网格布局，右侧边栏存在 |
| 笔记本 | 1024px | 边栏折叠；网格变为 2 列布局 |
| 平板 | 768-992px | 导航栏收缩；轮播图显示更少卡片 |
| 大屏手机 | 600px | 单列堆叠；缩略图移至标题旁 |
| 手机 | 480px 及以下 | 全宽媒体内容；胶囊按钮保持紧凑尺寸 |

#### 触摸目标
黑色胶囊按钮在 6px 17px 位置环绕 16px 标签——保持其周围行间距，确保目标清晰可见 44×44。时间线项目和“最受欢迎”行均为全宽可点击区域。

#### 压缩策略
导航栏收缩为汉堡菜单，而 LIVE 胶囊和logo区块保持不变。新闻网格逐列收缩，最终变为单列手机流；时间线始终保留其点状边栏，适用于所有宽度；网络人物网格从 4 → 2 → 1 逐步变化，栏目边栏移至网格上方。

#### 图片行为
新闻摄影采用激进裁剪 16:9 和 4:3，在文章网格中为方形角，`{rounded.md}` 在视频轮播和缩略图行中。网络领导人物肖像保持一致的摄影室灰调，以高卡片形式展示，并叠加姓名层。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 平面 | 无 — 仅规则 | 整个新闻界面 |
| 规则 | 1px `{colors.hairline}` / `{colors.soft}` 分隔线；1px `{colors.ink}` 底部规则 | 列表、卡片、板块边界 |
| 下拉菜单 | 0 6px 12px rgba(0, 0, 0, 0.175) | 网络菜单 — 系统中唯一的阴影 |

阴影理念：新闻界面保持平面。摄影内容提供编辑端的所有深度；网络的深色背景提供企业端的深度。单个下拉菜单阴影仅出于可用性考虑，而非风格设计。

### 装饰性深度
- **照片遮罩**：领导人物肖像卡片底部渐变为深色，使白色姓名保持对比度。
- **板块轨道**：青色与猩红色的竖向条线呈现如广播侧边带的视觉效果，为平面页面赋予舞台纵深感。
- **极性转变**：从白色报纸到 `{colors.network-canvas}` 企业深色的转变本身即为系统的深度表达。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（2px）、`sm`（4px）、`md`（10px）、`lg`（18px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `2px` |
| `sm` | `4px` |
| `md` | `10px` |
| `lg` | `18px` |
| `xl` | `22px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 2px | 实时标签、网络按钮 |
| `{rounded.sm}` | 4px | 提示框、小标签 |
| `{rounded.md}` | 10px | 视频轮播卡片、缩略图图像 |
| `{rounded.lg}` | 18px | 黑色胶囊按钮 |
| `{rounded.xl}` | 22px | 邮箱胶囊输入框 |
| `{rounded.full}` | 9999px | 小型计数胶囊、圆形图标按钮、头像 |

尺寸呈双模态：编辑内容图像和徽章保持近方形（2-10px），而所有控件均为胶囊形（18-22px，图标为完整圆形）——在扁平页面上，按钮仅通过形状自我表达。

### 摄影几何
- 文章网格：方形角 16:9 和 4:3 的裁剪，紧密排列，边与边相接。
- 视频轮播：竖向卡片在 `{rounded.md}` 处。
- 缩略图行：小尺寸 130×87 静态图在 `{rounded.md}` 旁，邻接 `{typography.headline-sm}` 链接。
- 意见类内容：圆形 `{rounded.full}` 作者头像。
- 网络类内容：高宽比竖向卡片带底衬，方形角。

## 组件与状态

> **中文导读**　以 `nav-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“编排新闻头版”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `nav-bar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 内边距 0px 15px` |
| `logo-block` | `背景色 {colors.primary} · 文字色 {colors.on-primary}` |
| `button-pill-dark` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.lg} · 内边距 6px 17px` |
| `button-pill-mini` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.caption} · 圆角 {rounded.full} · 内边距 1px 6px` |
| `section-eyebrow-lockup` | `文字色 {colors.slate} · 排版 {typography.section-eyebrow} · 边框色 {colors.primary}` |
| `news-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.headline-md}` |
| `media-thumb` | `圆角 {rounded.md}` |
| `live-badge` | `文字色 {colors.live-red} · 排版 {typography.label-black} · 圆角 {rounded.xs}` |
| `breaking-band` | `背景色 {colors.live-red} · 文字色 {colors.on-primary} · 排版 {typography.headline-sm}` |
| `live-strip-item` | `文字色 {colors.ink} · 排版 {typography.body-sm} · 边框色 {colors.silver}` |
| `most-popular-row` | `文字色 {colors.ink} · 排版 {typography.headline-sm} · 边框色 {colors.hairline} · 内边距 16px 0px` |
| `popular-numeral` | `文字色 {colors.slate} · 排版 {typography.headline-lg}` |
| `newsletter-card` | `背景色 {colors.soft} · 文字色 {colors.ink} · 排版 {typography.headline-md} · 内边距 20px` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 边框色 {colors.slate} · 圆角 {rounded.xl} · 内边距 0px 15px` |
| `avatar-circle` | `圆角 {rounded.full}` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm}` |
| `network-utility-strip` | `背景色 {colors.night-navy} · 文字色 {colors.on-primary} · 排版 {typography.body-sm}` |
| `network-nav` | `背景色 {colors.canvas} · 文字色 {colors.graphite} · 排版 {typography.body-sm}` |
| `network-nav-active` | `文字色 {colors.amber} · 排版 {typography.body-sm}` |
| `network-hero-panel` | `背景色 {colors.indigo} · 文字色 {colors.on-primary} · 排版 {typography.network-display} · 内边距 24px` |
| `leader-band` | `文字色 {colors.on-primary} · 排版 {typography.network-display}` |
| `leader-card` | `背景色 {colors.network-canvas} · 文字色 {colors.on-primary} · 排版 {typography.headline-md}` |
| `section-rail-teal` | `背景色 {colors.rail-teal} · 文字色 {colors.on-primary} · 排版 {typography.body-sm}` |
| `section-rail-red` | `背景色 {colors.rail-red} · 文字色 {colors.on-primary} · 排版 {typography.body-sm}` |
| `award-card` | `背景色 {colors.canvas} · 文字色 {colors.graphite} · 排版 {typography.headline-sm}` |
| `network-select` | `背景色 {colors.canvas} · 文字色 {colors.graphite} · 排版 {typography.body-sm} · 边框色 {colors.select-gold}` |
| `network-footer` | `背景色 {colors.ink} · 文字色 {colors.mist} · 排版 {typography.body-sm}` |
| `ex-pricing-tier` | `description Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface. · 背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.md} · 内边距 {spacing.xl}` |
| `ex-pricing-tier-featured` | `description Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode). · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.md} · 内边距 {spacing.xl}` |
| `ex-product-selector` | `description What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery). · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.xl}` |
| `ex-cart-drawer` | `description Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart). · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.xl} · item-divider {colors.hairline}` |
| `ex-app-shell-row` | `description Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.lg}` |
| `ex-data-table-cell` | `description Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm. · headerBackground {colors.canvas} · 表头排版 {typography.caption} · 正文排版 {typography.body-sm} · cellPadding {spacing.md} {spacing.lg} · rowBorder {colors.hairline}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside. · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.xl}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as feature-card with elevated shadow. · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.xl}` |
| `ex-empty-state-card` | `description Empty-state illustration frame. · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.huge} · 图注排版 {typography.body}` |
| `ex-toast` | `description Toast notification surface — feature-card shape + medium shadow. · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.md} {spacing.lg} · 排版 {typography.body-sm}` |

### 按钮

**`button-pill-dark`** — 注册、订阅、LIVE 标题栏控件
- 填充 `{colors.ink}`，标签 `{colors.on-primary}` 在 `{typography.button}`，圆角 `{rounded.lg}`，内边距 6px 17px。贯穿新闻界面的静态操作形态。

**`button-pill-mini`**
- 微小的 `{colors.ink}` 计数胶囊在 `{rounded.full}`，内边距 1px 6px —— 图片计数叠加和紧凑切换。

### 卡片与容器

**`news-card`**
- 方形摄影图置于或邻接 `{typography.headline-md}`/`{typography.headline-sm}` 印刷标题上方或旁边，带 `{typography.caption}` 元数据；无填充，无边框——位置与字重定义其形态。

**`media-thumb`**
- 视频轮播和缩略图链接行中使用的 `{rounded.md}` 静态图。

**`newsletter-card`**
- `{colors.soft}` 区域，`{typography.headline-md}` 标题，辅助 `{typography.body-sm}`，包含 `text-input` 和一个 `button-pill-dark`，内边距 `{spacing.xl}`。

**`most-popular-row`** + **`popular-numeral`**
- 排名列表行按 `{colors.hairline}` 分割，右侧大号 `{colors.slate}` 数字置于 `{typography.headline-lg}` 位置，配以 `{typography.headline-sm}` 标题。

**`award-card`**
- 网络奖项网格单元格：方形新闻图片，`{typography.headline-sm}` 标题，`{typography.caption}` 日期，`{colors.graphite}` 摘要。

**`leader-card`** + **`leader-band`**
- `{colors.network-canvas}` 上的头像卡片，带有底衬，`{colors.on-primary}` 名称/职位文字；高层领导拥有全宽灰底工作室条，上方配有 `{typography.network-display}` 名称，下方为短白横线。

### 输入与表单

**`text-input`** — 邮件胶囊
- `{colors.canvas}` 填充，1px `{colors.slate}` 边框，圆角 `{rounded.xl}`，内边距 0px 15px，`{typography.body}` 文字。

**`network-select`**
- 网络筛选控件：`{colors.canvas}` 填充，重边 3px `{colors.select-gold}` 边框 —— 系统中最显眼的控件边缘。

### 导航

**`nav-bar`** — 顶部导航（桌面端，新闻）
- 白色条带：`logo-block` 左侧（`{colors.primary}` 方形中的白色鹰徽），黑色 `{typography.body}` 链接带下拉箭头，随后是 LIVE 胶囊，搜索和注册胶囊在右侧。下方设有趋势条带，带有 `{typography.label-black}` 标签和主题链接。

**`network-utility-strip`** + **`network-nav`** + **`network-nav-active`**
- 公司头部将 `{colors.night-navy}` 工具条（语言 + 社交）叠加在白色导航栏之上，当前项切换为 `{colors.amber}`；金色鹰徽位于左侧。

**顶部导航（移动端）**
- 新闻导航收缩为汉堡菜单 + 标志块 + LIVE 胶囊。

**`footer`** / **`network-footer`**
- 新闻页脚：白色，顶部为细线边的链接列，包含鹰徽。网络页脚：`{colors.ink}` 黑色，`{colors.mist}` 链接，以及金色网络标志。

### 标志性组件

**`section-eyebrow-lockup`**
- 系统的标志：一条 8px 宽的 `{colors.primary}` 条，紧贴一个大写 `{typography.section-eyebrow}` 标签，背景为 `{colors.slate}`。每个专题板块均以该元素开启。

**`live-badge`** + **`breaking-band`** + **`live-strip-item`**
- 实时装置：一个 `{typography.label-black}` LIVE UPDATES 标签，颜色为 `{colors.live-red}`（带有 `{rounded.xs}` 标记）；一条全宽的 `{colors.live-red}` 突发带，包含 `{colors.on-primary}` 标题文本；以及逐分钟条带 —— 一条 `{colors.live-red}` 个点位于 `{colors.silver}` 轨道上，旁边配以带时间戳的 `{typography.body-sm}` 内容。

**`section-rail-teal`** / **`section-rail-red`**
- 网络板块轨道：全高度的垂直条，颜色为 `{colors.rail-teal}` 和 `{colors.rail-red}`，条旁配有旋转的白色大写标签，与竖向网格并列。

**`network-hero-panel`**
- `{colors.indigo}` 标题面板开启网络页面：`{typography.network-display}` 白色标题，配以 `{typography.body-sm}` 正文内容，置于全幅摄影旁。

**`logo-block`**
- 页眉标识：一个实心 `{colors.primary}` 方形，左侧配有白色鹰形书法标志，与品牌文字标志并列。系统中最大的橙色界面底色。

**`avatar-circle`**
- 意见栏目中的圆形 `{rounded.full}` 作者头像。

### 示例（示意性）

> 套件镜像演示界面。每个 `ex-*` 条目通过令牌语法引用品牌原生组件，使下游使用者能一致地重新包装相同的 10 界面 —— 这些是基于该品牌令牌标注的示例组合，而非从网站中提取的组件。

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

> **中文导读**　应用到资讯门户时，保持“橙色点题的多栏新闻版”的视觉层次。用于单步骤表单前，先复核信息密度与主操作的可见性。

### 做
- 保持 `{colors.primary}` 作为品牌标识职责——logo 区块和眉栏——并由黑色胶囊按钮承载所有操作。
- 严格将 `{colors.live-red}` 保留用于实时/突发状态：徽章、条带、时间线圆点。
- 用 `section-eyebrow-lockup` 开启每个编辑内容区块（橙色栏 + 300 字重大写标签）。
- 保持新闻界面平实：仅使用极细线规则与字重对比，绝不使用阴影或色调卡片。
- 在文章网格中密集且方形使用摄影图；将 `{rounded.md}` 保留用于轮播图和缩略图。
- 在网络页面上，保持金色家族——`{colors.gold}` 规则，`{colors.amber}` 活跃链接——覆盖深色 `{colors.network-canvas}`。
- 有意识地使用 Roboto 的宽字重分布：300 用于眉栏，700 用于标题，900 用于紧急标签。

### 不做
- 不要将按钮或链接填充为 `{colors.primary}` ——橙色交互边框破坏了标记笔规则。
- 不要将 `{colors.live-red}` 用于装饰性用途；若非实时报道，它就不是红色。
- 不要在新闻网格中添加阴影、渐变或卡片填充——密度与规则才是美学。
- 不要对文章摄影图进行圆角处理；方形裁剪是新闻机构风格的一部分。
- 不要将网络的金色/琥珀色/靛蓝色家族引入新闻界面，或把橙色眉栏系统用于企业页面。
- 不要软化眉毛 — 它们保持大写，轻字重，且带有分隔线。
- 不要引入新的强调色；配色方案的色彩预算已全部用于橙色、活红色，以及网络的金色和轨道色。

## 设计词元原值

```yaml
---
version: alpha
name: Al Jazeera Analysis
description: An analysis of Al Jazeera's design language — a hard-news editorial system built on flat white paper and dense Roboto headline stacks, signed by one saturated orange used as logo block and section-eyebrow bar, punctuated by a live-red that marks breaking coverage with timeline dots and LIVE badges, and interfaced through compact black pills; the corporate network pages extend the same identity onto a near-black canvas with royal-indigo hero panels, gold rules and amber links, and vivid teal and crimson section rails beside monochrome leadership portraiture.

colors:
  primary: "#fa9000"
  on-primary: "#ffffff"
  live-red: "#c31833"
  ink: "#000000"
  charcoal: "#333333"
  slate: "#595959"
  canvas: "#ffffff"
  soft: "#f0f0f0"
  hairline: "#d8d8d8"
  silver: "#bebebe"
  indigo: "#272967"
  night-navy: "#100e2f"
  network-canvas: "#181818"
  gold: "#dba200"
  amber: "#ffa000"
  select-gold: "#ffc500"
  rail-teal: "#00cbca"
  rail-red: "#bc0000"
  mist: "#dddddd"
  graphite: "#323232"

typography:
  headline-xl:
    fontFamily: Roboto
    fontSize: 40px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: 0
  headline-lg:
    fontFamily: Roboto
    fontSize: 32px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: 0
  headline-md:
    fontFamily: Roboto
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: 0
  headline-sm:
    fontFamily: Roboto
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.35
    letterSpacing: 0
  network-display:
    fontFamily: Roboto
    fontSize: 36px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: 0
  section-eyebrow:
    fontFamily: Roboto
    fontSize: 24px
    fontWeight: 300
    lineHeight: 1.2
    letterSpacing: 0
  label-black:
    fontFamily: Roboto
    fontSize: 14px
    fontWeight: 900
    lineHeight: 1
    letterSpacing: 0
  body:
    fontFamily: Roboto
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-sm:
    fontFamily: Roboto
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.45
    letterSpacing: 0
  caption:
    fontFamily: Roboto
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  button:
    fontFamily: Roboto
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1
    letterSpacing: 0

rounded:
  xs: 2px
  sm: 4px
  md: 10px
  lg: 18px
  xl: 22px
  full: 9999px

spacing:
  xxs: 2px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 20px
  xxl: 24px
  huge: 30px

components:
  nav-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    padding: 0px 15px

  logo-block:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"

  button-pill-dark:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.lg}"
    padding: 6px 17px

  button-pill-mini:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption}"
    rounded: "{rounded.full}"
    padding: 1px 6px

  section-eyebrow-lockup:
    textColor: "{colors.slate}"
    typography: "{typography.section-eyebrow}"
    borderColor: "{colors.primary}"

  news-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.headline-md}"

  media-thumb:
    rounded: "{rounded.md}"

  live-badge:
    textColor: "{colors.live-red}"
    typography: "{typography.label-black}"
    rounded: "{rounded.xs}"

  breaking-band:
    backgroundColor: "{colors.live-red}"
    textColor: "{colors.on-primary}"
    typography: "{typography.headline-sm}"

  live-strip-item:
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    borderColor: "{colors.silver}"

  most-popular-row:
    textColor: "{colors.ink}"
    typography: "{typography.headline-sm}"
    borderColor: "{colors.hairline}"
    padding: 16px 0px

  popular-numeral:
    textColor: "{colors.slate}"
    typography: "{typography.headline-lg}"

  newsletter-card:
    backgroundColor: "{colors.soft}"
    textColor: "{colors.ink}"
    typography: "{typography.headline-md}"
    padding: 20px

  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    borderColor: "{colors.slate}"
    rounded: "{rounded.xl}"
    padding: 0px 15px

  avatar-circle:
    rounded: "{rounded.full}"

  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"

  network-utility-strip:
    backgroundColor: "{colors.night-navy}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-sm}"

  network-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.graphite}"
    typography: "{typography.body-sm}"

  network-nav-active:
    textColor: "{colors.amber}"
    typography: "{typography.body-sm}"

  network-hero-panel:
    backgroundColor: "{colors.indigo}"
    textColor: "{colors.on-primary}"
    typography: "{typography.network-display}"
    padding: 24px

  leader-band:
    textColor: "{colors.on-primary}"
    typography: "{typography.network-display}"

  leader-card:
    backgroundColor: "{colors.network-canvas}"
    textColor: "{colors.on-primary}"
    typography: "{typography.headline-md}"

  section-rail-teal:
    backgroundColor: "{colors.rail-teal}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-sm}"

  section-rail-red:
    backgroundColor: "{colors.rail-red}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-sm}"

  award-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.graphite}"
    typography: "{typography.headline-sm}"

  network-select:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.graphite}"
    typography: "{typography.body-sm}"
    borderColor: "{colors.select-gold}"

  network-footer:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.mist}"
    typography: "{typography.body-sm}"

  # ─── Examples (illustrative, kit-mirror) ───
  ex-pricing-tier:
    description: "Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface."
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
  ex-pricing-tier-featured:
    description: "Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode)."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
  ex-product-selector:
    description: "What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery)."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
  ex-cart-drawer:
    description: "Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart)."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
    item-divider: "{colors.hairline}"
  ex-app-shell-row:
    description: "Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator."
    backgroundColor: "{colors.canvas}"
    activeIndicator: "{colors.primary}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm} {spacing.lg}"
  ex-data-table-cell:
    description: "Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm."
    headerBackground: "{colors.canvas}"
    headerTypography: "{typography.caption}"
    bodyTypography: "{typography.body-sm}"
    cellPadding: "{spacing.md} {spacing.lg}"
    rowBorder: "{colors.hairline}"
  ex-auth-form-card:
    description: "Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as feature-card with elevated shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
  ex-empty-state-card:
    description: "Empty-state illustration frame."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.huge}"
    captionTypography: "{typography.body}"
  ex-toast:
    description: "Toast notification surface — feature-card shape + medium shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.md} {spacing.lg}"
    typography: "{typography.body-sm}"

---
```
