# Discord · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　深靛蓝分隔频道和消息列表，亮色标明未读与在线状态，头像帮助跟踪发言者。

Discord 的营销设计刻意突出。页面以深靛色画布（`{colors.canvas}` — #0a0d3a）为底，极少静止：被 Blurple、紫色和鲜艳洋红的动态网格浸染，再以全屏渐变条和超大圆角媒体元素点缀。相较多数产品页面以克制中性色低语，Discord 以厚重全大写 ABC Ginto Nord 字体高声宣告，叠加趣味性 3D 字符艺术，并让单一电光绿 CTA（`{colors.green}`）在冷调靛色背景中突出。整个系统读起来像一台游戏机：充满活力、色彩饱和、毫无争议地体现游戏原生风格。

品牌主色是 **Blurple** (`{colors.primary}` — #5865f2) — Discord 的标志性靛紫色。它主导主操作按钮、横幅和 CTA 条、数据卡片以及品牌标志。围绕它分布两个辅助色：用于最高意图“立即开始”操作的电光 **绿色** (`{colors.green}`)，以及填充渐变功能面板和步骤卡片的鲜艳 **洋红** (`{colors.magenta}` — #ec48bd)。界面底色采用冷色调深色堆叠 —— 靛色画布、抬升的靛色面板 (`{colors.surface-indigo}`)、墨黑 UI 卡片 (`{colors.surface-onyx}`)，以及纯黑色 (`{colors.surface-black}`) 的展示条。

几何形态柔和且富有余地。日常控件在 `{rounded.sm}` (12px) 和 `{rounded.lg}` (16px) 处圆角；媒体卡片和功能面板在 `{rounded.xl}` (40px) 之后向外弧形凸出；最生动的形状达到 `{rounded.jumbo}` (120px) 和胶囊形顶部。没有任何锐利边缘。结果是亲切、玩具感十足，旨在让软件体验像游戏一样。

**关键特性：**
- 深靛色画布 (`{colors.canvas}`)，由一个动态的 Blurple 到洋红的渐变网格点亮 —— 从不使用平面或中性背景。
- 一个标志性品牌色：Blurple (`{colors.primary}`) 主导 CTA、条带和品牌标志；电光绿色 (`{colors.green}`) 仅用于最高意图的操作。
- 鲜艳的洋红色（`{colors.magenta}`）渐变功能面板和步骤卡片传递出活泼、饱和的能量。
- 重字全大写显示字体在 `{typography.display-xl}`（ABC Ginto Nord 800）中，强烈突出于 generous rounded 媒体内容之上。
- 温和、玩具般的几何形态：12–16px 用于控件，40px+ 用于媒体内容，最大可达 `{rounded.jumbo}` 在标志形状上。
- 页面节奏：深靛色首屏 → 渐变+深色功能卡片 → 黑色展示带 → Blurple 背景条/主操作按钮带 → 巨型字标底部。

## 配色

> **中文导读**　先看主色 `#5865f2`，再对照以下色值在背景、文字和操作中的分工。`primary`（#5865f2）、`on-primary`（#ffffff）、`green`（#35ed7e）、`magenta`（#ec48bd）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#5865f2` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `green` | `#35ed7e` | `专用色，参照下文` |
| `magenta` | `#ec48bd` | `专用色，参照下文` |
| `link` | `#00b0f4` | `链接` |
| `canvas` | `#0a0d3a` | `画布` |
| `surface-indigo` | `#1e2353` | `界面表面` |
| `surface-onyx` | `#23272a` | `界面表面` |
| `surface-black` | `#000000` | `界面表面` |
| `ink` | `#ffffff` | `文字与图形` |
| `ink-dark` | `#000000` | `文字与图形` |
| `muted` | `#333333` | `次要信息` |
| `hairline` | `#23272a` | `细边线` |

> 分析页面：首页、广告/任务、nitro、热门游戏。Blurple、绿色、洋红色、白色显示字体，以及深靛色背景在每页中反复出现；nitro 增加价格表，热门游戏增加排名游戏列表。

### 品牌与强调色
- **Blurple**（`{colors.primary}` — #5865f2）：品牌标志性色彩。主操作按钮填充、背景条和 CTA 带、数据卡片、品牌标志。使用频率最高的行动色。
- **电绿色**（`{colors.green}` — #35ed7e）：专用于最高意图的 CTA（“开始” / “下载”），始终搭配 `{colors.ink-dark}` 文字。
- **鲜艳洋红色**（`{colors.magenta}` — #ec48bd）：填充渐变功能面板、步骤卡片和徽章的饱和粉红，作为冷调靛色的活泼反衬。
- **Link Cyan** (`{colors.link}` — #00b0f4): 深色背景上的内联文本链接颜色。

### 界面底色
- **Indigo Canvas** (`{colors.canvas}` — #0a0d3a): 深靛色页面基底，被动态品牌渐变网格渲染。
- **Raised Indigo** (`{colors.surface-indigo}` — #1e2353): 比基底高出一级 —— 深色功能卡片、定价表、游戏排名行、透明按钮。
- **Onyx** (`{colors.surface-onyx}` — #23272a): Discord 经典深色 UI 背景；产品金属色卡片和分隔线。
- **Black** (`{colors.surface-black}` — #000000): 全黑展示条，环绕产品媒体内容。

### 文字
- **White** (`{colors.ink}` — #ffffff): 所有展示内容和正文文本在深色基底上呈现。主导文本颜色。
- **Ink** (`{colors.ink-dark}` — #000000): 在浅色填充上的文本 —— 白色按钮和绿色 CTA。
- **Muted Ink** (`{colors.muted}` — #333333): 在偶尔出现的浅色背景上的次要文本（如白色产品预览卡片）。

### 品牌渐变
首屏和功能面板搭载一个动态网格，从 `{colors.primary}`（Blurple）过渡到深紫色，再进入鲜艳的 `{colors.magenta}`，边缘最终回归 `{colors.canvas}` 靛色。这是品牌的标志性氛围特征 —— 始终动态，永不为静态填充。

## 字体排版

> **中文导读**　标题样张使用 `ABC Ginto Nord`，字号 `82px`，字重 `800`，行高 `1.0`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `ABC Ginto Nord` | `82px` | `800` | `1.0` | `0` |
| `display-lg` | `ABC Ginto Nord` | `62px` | `800` | `1.05` | `0` |
| `display-md` | `ABC Ginto Nord` | `56px` | `700` | `1.05` | `0` |
| `heading-lg` | `ABC Ginto Nord` | `48px` | `700` | `1.1` | `0` |
| `heading-sm` | `ABC Ginto Nord` | `22px` | `700` | `1.2` | `0` |
| `body-lg` | `ABC Ginto` | `20px` | `500` | `1.4` | `0` |
| `link-lg` | `ABC Ginto` | `18px` | `500` | `1.4` | `0` |
| `body` | `ggsans` | `16px` | `400` | `1.5` | `0` |
| `link` | `ABC Ginto` | `16px` | `500` | `1.4` | `0` |
| `link-sm` | `ABC Ginto` | `14px` | `500` | `1.4` | `0` |

### 字体族
- **ABC Ginto Nord** — 重型展示字面。所有营销标题，使用 700–800 字重，常为全大写。字形宽大、自信、略显紧凑，视觉上呈现“游戏感”。
- **ABC Ginto** — 较轻的配套字体，用于引导段落、链接和按钮（字重 500）。
- **ggsans** — Discord 产品内的 UI 无衬线字体，用于密集正文内容（字重 16px / 400）。

**关于字体替代方案：** ABC Ginto Nord 和 ggsans 为专有字体。若进行开源重构，展示部分可搭配一款重型几何哥特体——**Hanken Grotesk** 或 **Space Grotesk**，字重设为 700–800；正文与 UI 部分则使用 **Inter** 或 **Plus Jakarta Sans**。保持标题加粗且字距紧凑；强烈、自信的展示字重是品牌声音的体现。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 82px | 800 | 1.0 | 0 | 首屏主视觉标题（全大写） |
| `{typography.display-lg}` | 62px | 800 | 1.05 | 0 | 顶部横幅带，主要标题 |
| `{typography.display-md}` | 56px | 700 | 1.05 | 0 | 小节标题，主操作带 |
| `{typography.heading-lg}` | 48px | 700 | 1.1 | 0 | 子小节标题 |
| `{typography.heading-sm}` | 22px | 700 | 1.2 | 0 | 卡片标题，步骤标签 |
| `{typography.body-lg}` | 20px | 500 | 1.4 | 0 | 引导段落 |
| `{typography.link-lg}` | 18px | 500 | 1.4 | 0 | 大型按钮标签，显著链接 |
| `{typography.body}` | 16px | 400 | 1.5 | 0 | 默认正文（ggsans）|
| `{typography.link}` | 16px | 500 | 1.4 | 0 | 导航链接、按钮标签|
| `{typography.link-sm}` | 14px | 500 | 1.4 | 0 | 小型链接、徽章、细小说明|

### 排版原则
- 标题简短、断言性强，且在 ABC Ginto Nord 800 中经常使用全大写——它是页面上最突出的元素。
- 正文采用更轻的 ABC Ginto / ggsans 400–500 字重，以保持显示文本的主导地位。
- 显示字重到正文字重的跃迁（800 → 400/500）是刻意设计的；中间没有使用犹豫的中等字重。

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
- 卡片内部使用 `{spacing.xl}`–`{spacing.section}` 字重；按钮在垂直方向上填充 `{spacing.sm}`–`{spacing.lg}`，水平方向上间距为 `{spacing.xl}`。

### 网格与容器
- 在全屏靛蓝背景上，内容列居中对齐，最大宽度约为 ~1200px。
- 特色区域交替采用两栏布局（文本 + 媒体）与堆叠的全宽渐变/深色卡片。
- 滚动条、主操作按钮和展示带均为全屏色块，内部自带圆角容器。

### 空白空间设计哲学
段落通过深靛色的纵向间隙呼吸，随后与饱和色带碰撞形成节奏。在卡片内，充足的内边距让超大尺寸的 3D 艺术作品和产品原型图仿佛浮于空中。

### 响应式策略

#### 断点
| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 768px | 单列布局；导航折叠为logo + 汉堡菜单；CTA按钮堆叠为全宽 |
| 平板 | 768–1023px | 两列布局开始堆叠；渐变卡片变为全宽 |
| 台式机 | 1024–1279px | 容器宽度收窄；多列网格布局保留 |
| 桌面端 | ≥ 1280px | 全多列网格布局；居中对齐约 ~1200px 列 |

(Discord 提供了异常密集的断点阶梯 —— 在 240px 与 ~2000px 之间有数十个断点 —— 以确保在所有宽度下超大显示文字和 3D 艺术作品保持平衡。)

#### 触摸目标
`{components.button-primary}` 和 `{components.button-green}` 通过垂直内边距确保不低于 ≥44px 的点击高度。移动端的导航链接和游戏排名行也满足相同的最小高度要求。

#### 压缩策略
深色顶部导航（logo · 链接 · 登录 · 下载CTA）在低于 768px 时折叠为 logo + 汉堡菜单。两列特性行堆叠为媒体在上、文字在下的形式；渐变和深色卡片扩展为全宽。硝气定价表变为水平滚动；热门游戏排名列表保持行布局但移除次要列。

#### 图片行为
产品 Mockup 和 3D 角色艺术置于圆角媒体框内（`{rounded.lg}`–`{rounded.xl}`），或超出卡片边缘作为装饰道具。媒体内容在容器内流畅缩放，且在所有宽度下保持角落圆角。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 — 平面 | 无阴影；通过色块分离 + 大圆角 | 大多数卡片，色带 |
| 1 — 轻柔浮起 | `0 3px 68px rgba(69,42,124,0.1)` — 宽幅、带有紫色调、极其扩散 | 浮动媒体卡片，抬升的 Mockup |

Discord 依靠 **色彩、渐变和圆角** 来营造深度，远多于依赖阴影。唯一提取的阴影是宽幅、带有紫色调的扩散光晕，将产品媒体从靛蓝色背景中抬升，且无硬边缘。

### 装饰性深度
- 动态的蓝紫色到洋红色渐变网格通过色彩和运动而非阴影来创造深度。
- 3D 角色艺术与产品道具重叠卡片边缘，以构建前景/背景的分层。
- 完全溢出的色带（Blurple、黑色）通过对比感与靛蓝色滚动背景形成深度。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（6px）、`sm`（12px）、`md`（14px）、`lg`（16px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `6px` |
| `sm` | `12px` |
| `md` | `14px` |
| `lg` | `16px` |
| `xl` | `40px` |
| `pill` | `50px` |
| `jumbo` | `120px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 6px | 小型幽灵按钮，紧凑芯片 |
| `{rounded.sm}` | 12px | 主要 / 绿色 CTA 按钮，链接，表格单元格 |
| `{rounded.md}` | 14px | 游戏等级行，中控元素 |
| `{rounded.lg}` | 16px | 白色 / 幽灵按钮，卡片，媒体框 |
| `{rounded.xl}` | 40px | 渐变功能面板，大尺寸媒体图块 |
| `{rounded.pill}` | 50px | 胶囊形帽，徽章，头像芯片 |
| `{rounded.jumbo}` | 120px | 签名超大圆角形状卡片 |
| `{rounded.full}` | 9999px | 圆形头像和图标按钮 |

### 摄影几何
媒体以柔和圆角的矩形呈现（`{rounded.lg}`–`{rounded.xl}`），永不采用硬边。首屏媒体块使用仅底部的圆角（88px 底部角落）形成下坠式基底。头像和圆形图标控件均为完整圆形。

## 组件与状态

> **中文导读**　以 `nav-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“频道权限与本地发言”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `nav-bar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.link} · 内边距 {spacing.md} {spacing.xl}` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.link-lg} · 圆角 {rounded.sm} · 内边距 {spacing.lg} {spacing.xl}` |
| `button-green` | `背景色 {colors.green} · 文字色 {colors.ink-dark} · 排版 {typography.link-lg} · 圆角 {rounded.sm} · 内边距 {spacing.sm} {spacing.xl}` |
| `button-white` | `背景色 {colors.ink} · 文字色 {colors.ink-dark} · 排版 {typography.link} · 圆角 {rounded.lg} · 内边距 {spacing.xs} {spacing.md}` |
| `button-ghost` | `背景色 {colors.surface-indigo} · 文字色 {colors.ink} · 排版 {typography.link} · 圆角 {rounded.lg} · 内边距 {spacing.md}` |
| `button-ghost-sm` | `背景色 {colors.surface-indigo} · 文字色 {colors.ink} · 排版 {typography.link-sm} · 圆角 {rounded.xs} · 内边距 {spacing.sm} {spacing.xxl}` |
| `hero` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-xl} · 内边距 {spacing.section}` |
| `feature-card-gradient` | `背景色 {colors.magenta} · 文字色 {colors.ink} · 圆角 {rounded.xl} · 内边距 {spacing.section}` |
| `feature-card-dark` | `背景色 {colors.surface-indigo} · 文字色 {colors.ink} · 圆角 {rounded.xl} · 内边距 {spacing.xxl}` |
| `showcase-band-black` | `背景色 {colors.surface-black} · 文字色 {colors.ink} · 圆角 {rounded.xl} · 内边距 {spacing.section}` |
| `stat-card` | `背景色 {colors.primary} · 文字色 {colors.ink} · 排版 {typography.display-md} · 圆角 {rounded.xl} · 内边距 {spacing.xxl}` |
| `step-card` | `背景色 {colors.magenta} · 文字色 {colors.ink} · 排版 {typography.heading-sm} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `cta-band` | `背景色 {colors.primary} · 文字色 {colors.ink} · 排版 {typography.display-md} · 圆角 {rounded.xl} · 内边距 {spacing.section}` |
| `marquee-band` | `背景色 {colors.primary} · 文字色 {colors.ink} · 排版 {typography.display-lg} · 内边距 {spacing.lg}` |
| `pricing-table` | `背景色 {colors.surface-indigo} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `game-rank-feature` | `背景色 {colors.surface-indigo} · 文字色 {colors.ink} · 排版 {typography.heading-sm} · 圆角 {rounded.lg} · 内边距 {spacing.md}` |
| `game-rank-row` | `背景色 {colors.surface-indigo} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md}` |
| `faq-accordion` | `背景色 {colors.surface-indigo} · 文字色 {colors.ink} · 排版 {typography.link-lg} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `badge` | `背景色 {colors.magenta} · 文字色 {colors.ink} · 排版 {typography.link-sm} · 圆角 {rounded.lg} · 内边距 {spacing.xxs} {spacing.sm}` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.link} · 内边距 {spacing.section}` |
| `ex-pricing-tier` | `description Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface. · 背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-pricing-tier-featured` | `description Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode). · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-product-selector` | `description What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery). · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-cart-drawer` | `description Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart). · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · item-divider {colors.hairline}` |
| `ex-app-shell-row` | `description Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md}` |
| `ex-data-table-cell` | `description Default data-table th + td chrome. Header uses small link-caps typography; body uses body. · headerBackground {colors.surface-indigo} · 表头排版 {typography.link-sm} · 正文排版 {typography.body} · cellPadding {spacing.sm} {spacing.md} · rowBorder {colors.hairline}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside. · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as feature-card with elevated shadow. · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-empty-state-card` | `description Empty-state illustration frame. · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.section} · 图注排版 {typography.body}` |
| `ex-toast` | `description Toast notification surface — feature-card shape + medium shadow. · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.sm} {spacing.md} · 排版 {typography.body}` |

> 未记录悬停状态。组件规范仅涵盖默认状态和激活/按下状态；变体为独立的 `components:` 条目。

### 按钮

**`button-primary`** — 蓝紫色胶囊型主操作按钮
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，类型 `{typography.link-lg}`，圆角 `{rounded.sm}`，内边距 `{spacing.lg} {spacing.xl}`。贯穿首屏和功能区域的日常操作按钮。

**`button-green`** — 淡绿色高意图主操作按钮（“开始” / “下载”）
- 背景 `{colors.green}`，文字 `{colors.ink-dark}`，类型 `{typography.link-lg}`，圆角 `{rounded.sm}`，内边距 `{spacing.sm} {spacing.xl}`。最高可见度的操作按钮；黑色标签用于对比。

**`button-white`** — 白色实心按钮
- 背景 `{colors.ink}`，文字颜色 `{colors.ink-dark}`，排版 `{typography.link}`，圆角 `{rounded.lg}`，内边距 `{spacing.xs} {spacing.md}`。

**`button-ghost`** — 深色背景上的半透明靛色按钮
- 背景 `{colors.surface-indigo}`，文字颜色 `{colors.ink}`，排版 `{typography.link}`，圆角 `{rounded.lg}`，内边距 `{spacing.md}`。

**`button-ghost-sm`** — 紧凑型透明按钮（任务CTA行）
- 背景 `{colors.surface-indigo}`，文字颜色 `{colors.ink}`，排版 `{typography.link-sm}`，圆角 `{rounded.xs}`，内边距 `{spacing.sm} {spacing.xxl}`。

### 卡片与容器

**`hero`** — 深靛色首屏主视觉
- 靛色 `{colors.canvas}` 区域搭配动态渐变网格，白色 `{colors.ink}` 全大写标题位于 `{typography.display-xl}`，引言段落，以及一组 CTA。首屏媒体块仅底部有弧度圆角。

**`feature-card-gradient`** — 充满活力的洋红渐变功能面板
- 背景 `{colors.magenta}` 渐变，白色文字，`{rounded.xl}`（40px），内边距 `{spacing.section}`。框住产品原型或 3D 原型。

**`feature-card-dark`** — 升起的深色功能卡片
- 背景 `{colors.surface-indigo}`，白色文字，`{rounded.xl}`，内边距 `{spacing.xxl}`。容纳产品截图 / 聊天原型。

**`showcase-band-black`** — 全黑产品展示带
- 背景 `{colors.surface-black}`，白色文字，`{rounded.xl}`，内边距 `{spacing.section}`。框住首屏产品演示。

**`stat-card`** — 大数字统计卡片（任务数）
- 背景 `{colors.primary}`（模糊靛色），白色文字，标题位于 `{typography.display-md}`，`{rounded.xl}`，内边距 `{spacing.xxl}`。

**`step-card`** — 编号步骤面板（1/2/3 过程）
- 背景 `{colors.magenta}` 渐变，白色文字，标签位于 `{typography.heading-sm}`，`{rounded.lg}`，内边距 `{spacing.xl}`。

**`cta-band`** — 全屏填充模糊靛色 CTA 带
- 背景 `{colors.primary}`，白色标题位于 `{typography.display-md}`，`{rounded.xl}`，内边距 `{spacing.section}`，配以 `button-white` 或 `button-green` CTA。

**`marquee-band`** — 滚动全大写横幅（"PLAY · CHAT · HANG OUT"）
- 背景 `{colors.primary}`，白色显示文字在 `{typography.display-lg}`，内边距 `{spacing.lg}`。

**`faq-accordion`** — 可折叠的常见问题FAQ行（nitro）
- 背景 `{colors.surface-indigo}`，白色文字，问题在 `{typography.link-lg}`，`{rounded.lg}`，内边距 `{spacing.xl}`。

### 输入与表单

> Discord的营销页面不展示独立的文本输入框；表单跳转至应用。套件镜像 `ex-*` 表单出现在模型输入下方，与品牌 `{rounded.lg}` 背景和 `{colors.surface-indigo}` 填充相匹配。

### 导航

**`nav-bar`** — 深色顶部导航
- 深靛色 `{colors.canvas}` 条，白色 `{colors.ink}` 链接在 `{typography.link}`，内边距 `{spacing.md} {spacing.xl}`。插槽：Discord标志 · 文本链接 · “登录” · 一个蓝紫色/绿色的下载CTA。在移动端折叠为标志加汉堡菜单。

**`footer`** — 深色链接页脚
- 深靛色 `{colors.canvas}`，白色链接在 `{typography.link}`，内边距 `{spacing.section}`，组织成多列链接组，位于一个巨大的“Discord”标志下方。

### 标志性组件

**`pricing-table`** — Nitro套餐对比表格
- 提升的深靛色 `{colors.surface-indigo}` 表面，正文文字在 `{typography.body}`，`{rounded.lg}`，内边距 `{spacing.xl}`。两个套餐列（Nitro基础 / Nitro），热门层级带有 `{colors.magenta}` 标签，每行以 `button-primary` “订阅”结束。

**`game-rank-feature`** — 排名最高的游戏卡片（热门游戏 #1/#2/#3）
- 提升的深靛色 `{colors.surface-indigo}` 卡片，大尺寸媒体，排名数字+标题在 `{typography.heading-sm}`，`{rounded.lg}`，内边距 `{spacing.md}`。

**`game-rank-row`** — 排名游戏列表行
- 提升靛蓝 `{colors.surface-indigo}`，正文文字大小为 `{typography.body}`，`{rounded.md}`，内边距 `{spacing.sm} {spacing.md}`。包含排名 · 图标 · 标题 · 元数据列。

**`badge`** — 小型圆角标签 / 分类芯片
- 背景 `{colors.magenta}`，白色文字 `{typography.link-sm}`，`{rounded.lg}`，内边距 `{spacing.xxs} {spacing.sm}`。

### 示例（示意性）

> 自动推导的套件镜像演示界面 (`scripts/derive-examples-block.mjs`)。每个 `ex-*` 条目引用品牌原生组件，以便下游消费者 (`/preview-design`, `/generate-kit`) 一致地重新包装相同的 10 界面。`TO_FILL` 标记表示缺失的组件 —— 在 LLM 判断阶段解决。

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

> **中文导读**　应用到社群邀请时，保持“深靛蓝游戏社区风”的视觉层次。用于严肃政务前，先复核信息密度与主操作的可见性。

### 做
- 以深靛蓝画布（`{colors.canvas}`）为基调，让动态的蓝到粉渐变营造氛围。
- 将 `{colors.green}` 保留用于页面上最高意图的主行动按钮；其余所有与行动相关的操作使用 `{colors.primary}` 蓝色。
- 头条使用 `{typography.display-xl}` ABC Ginto Nord 字体全大写强调；正文则果断降为 `{typography.body}`。
- 圆角充分处理 — 控件为 `{rounded.sm}`–`{rounded.lg}`，媒体和功能面板为 `{rounded.xl}`+。
- 将产品效果图置于 `{colors.magenta}` 渐变面板或 `{colors.surface-indigo}` 深色卡片内。
- 让 3D 字体角色与道具与卡片边缘重叠，以营造趣味深度。

### 不做
- 不将画布扁平化为中性灰色或纯黑色 — 靛蓝 + 渐变网格是品牌特征。
- 不将 `{colors.green}` 作为通用强调色使用；它仅用于高意图的主行动按钮。
- 不将标题使用怯懦的中等字重 — 字体应为 700–800 ABC Ginto Nord，否则会丢失品牌语调。
- 不对媒体或卡片做方形处理；柔和的 `{rounded.xl}`+ 几何形态是趣味风格的核心。
- 不依赖阴影来营造层次感；层次感来自色彩、渐变和叠加的视觉元素。
- 不引入第四种强烈强调色 — 蓝紫色、绿色和洋红是完整的色彩和弦。

## 设计词元原值

```yaml
---
version: alpha
name: Discord Analysis
description: An analysis of Discord's design language — a loud, playful gaming-native system built on a deep-indigo canvas lit by Blurple, electric green, and vibrant magenta gradients. Heavy ABC Ginto Nord display type shouts in all-caps over generously rounded media, gradient feature panels, and full-bleed Blurple bands; the mood is arcade-energetic, never corporate.

colors:
  primary: "#5865f2"
  on-primary: "#ffffff"
  green: "#35ed7e"
  magenta: "#ec48bd"
  link: "#00b0f4"
  canvas: "#0a0d3a"
  surface-indigo: "#1e2353"
  surface-onyx: "#23272a"
  surface-black: "#000000"
  ink: "#ffffff"
  ink-dark: "#000000"
  muted: "#333333"
  hairline: "#23272a"

typography:
  display-xl:
    fontFamily: ABC Ginto Nord
    fontSize: 82px
    fontWeight: 800
    lineHeight: 1.0
    letterSpacing: 0
  display-lg:
    fontFamily: ABC Ginto Nord
    fontSize: 62px
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: 0
  display-md:
    fontFamily: ABC Ginto Nord
    fontSize: 56px
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: 0
  heading-lg:
    fontFamily: ABC Ginto Nord
    fontSize: 48px
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: 0
  heading-sm:
    fontFamily: ABC Ginto Nord
    fontSize: 22px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: 0
  body-lg:
    fontFamily: ABC Ginto
    fontSize: 20px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  link-lg:
    fontFamily: ABC Ginto
    fontSize: 18px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  body:
    fontFamily: ggsans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  link:
    fontFamily: ABC Ginto
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  link-sm:
    fontFamily: ABC Ginto
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0

rounded:
  xs: 6px
  sm: 12px
  md: 14px
  lg: 16px
  xl: 40px
  pill: 50px
  jumbo: 120px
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
    typography: "{typography.link}"
    padding: "{spacing.md} {spacing.xl}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.link-lg}"
    rounded: "{rounded.sm}"
    padding: "{spacing.lg} {spacing.xl}"
  button-green:
    backgroundColor: "{colors.green}"
    textColor: "{colors.ink-dark}"
    typography: "{typography.link-lg}"
    rounded: "{rounded.sm}"
    padding: "{spacing.sm} {spacing.xl}"
  button-white:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.ink-dark}"
    typography: "{typography.link}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xs} {spacing.md}"
  button-ghost:
    backgroundColor: "{colors.surface-indigo}"
    textColor: "{colors.ink}"
    typography: "{typography.link}"
    rounded: "{rounded.lg}"
    padding: "{spacing.md}"
  button-ghost-sm:
    backgroundColor: "{colors.surface-indigo}"
    textColor: "{colors.ink}"
    typography: "{typography.link-sm}"
    rounded: "{rounded.xs}"
    padding: "{spacing.sm} {spacing.xxl}"
  hero:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-xl}"
    padding: "{spacing.section}"
  feature-card-gradient:
    backgroundColor: "{colors.magenta}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    padding: "{spacing.section}"
  feature-card-dark:
    backgroundColor: "{colors.surface-indigo}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xxl}"
  showcase-band-black:
    backgroundColor: "{colors.surface-black}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    padding: "{spacing.section}"
  stat-card:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.ink}"
    typography: "{typography.display-md}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xxl}"
  step-card:
    backgroundColor: "{colors.magenta}"
    textColor: "{colors.ink}"
    typography: "{typography.heading-sm}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  cta-band:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.ink}"
    typography: "{typography.display-md}"
    rounded: "{rounded.xl}"
    padding: "{spacing.section}"
  marquee-band:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.ink}"
    typography: "{typography.display-lg}"
    padding: "{spacing.lg}"
  pricing-table:
    backgroundColor: "{colors.surface-indigo}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  game-rank-feature:
    backgroundColor: "{colors.surface-indigo}"
    textColor: "{colors.ink}"
    typography: "{typography.heading-sm}"
    rounded: "{rounded.lg}"
    padding: "{spacing.md}"
  game-rank-row:
    backgroundColor: "{colors.surface-indigo}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm} {spacing.md}"
  faq-accordion:
    backgroundColor: "{colors.surface-indigo}"
    textColor: "{colors.ink}"
    typography: "{typography.link-lg}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  badge:
    backgroundColor: "{colors.magenta}"
    textColor: "{colors.ink}"
    typography: "{typography.link-sm}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxs} {spacing.sm}"
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.link}"
    padding: "{spacing.section}"

  # ─── Examples (illustrative) — auto-derived; resolve any TO_FILL markers below ───
  ex-pricing-tier:
    description: "Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface."
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-pricing-tier-featured:
    description: "Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode)."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-product-selector:
    description: "What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery)."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-cart-drawer:
    description: "Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart)."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
    item-divider: "{colors.hairline}"
  ex-app-shell-row:
    description: "Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator."
    backgroundColor: "{colors.canvas}"
    activeIndicator: "{colors.primary}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm} {spacing.md}"
  ex-data-table-cell:
    description: "Default data-table th + td chrome. Header uses small link-caps typography; body uses body."
    headerBackground: "{colors.surface-indigo}"
    headerTypography: "{typography.link-sm}"
    bodyTypography: "{typography.body}"
    cellPadding: "{spacing.sm} {spacing.md}"
    rowBorder: "{colors.hairline}"
  ex-auth-form-card:
    description: "Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as feature-card with elevated shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-empty-state-card:
    description: "Empty-state illustration frame."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.section}"
    captionTypography: "{typography.body}"
  ex-toast:
    description: "Toast notification surface — feature-card shape + medium shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.sm} {spacing.md}"
    typography: "{typography.body}"

---
```
