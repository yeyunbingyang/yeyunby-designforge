# HP · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　利落的蓝白分区强调设备规格。使用棱角分明的面板，让套餐与配件可横向比较。

HP 的风格看起来像是消费电子目录与企业软件产品页面的结合。整个系统以 **纯白色** (`{colors.canvas}` — `#ffffff`) 为底色，使用细灰面板 (`{colors.cloud}` / `{colors.fog}`) 作为不同板块的交替分隔。仅有一种色彩动作色 —— **HP 电蓝色** (`{colors.primary}` — `#024ad8`) —— 和一种墨色 (`{colors.ink}` — `#1a1a1a`)；两者共同完成了九成的工作。所有界面的字体均采用同一字体族：**Forma DJR Micro**，这是 HP 自研的几何性格罗特字体，标题使用 500 字重，正文使用 400 字重 —— 简洁、中性，略带机械感。

标志性手势是 **锐角蓝色斜线** —— 从 HP 标志中平行斜线演变而来的尖锐 0-半径斜切 —— 用于锚定首页主视觉、笔记本页面主视觉以及打印机定价页面。这些斜线出现在主宣传卡片的左右边缘，位于产品图片的后方。在这些装饰性斜线之外，所有其他界面均为矩形，卡片采用 **柔和的 8–16px 圆角**，按钮则为 4px 圆角。

系统分为三种语音模式：一种是**白色商业正文**（用于产品浏览，如卡片、分类图标、价格层级）；一种是**深海军斜体**（`{colors.ink}` 接近黑色）用于证言模块、结尾“我们如何帮助您？”的页脚前导部分以及页脚；还有一种是**浅雾色带**（`{colors.cloud}` / `{colors.fog}`）用于工具类区域，如对比条和常见问题弹出面板。蓝色强调色仅出现在有填充的主操作按钮、链接文字、箭头装饰以及特色层级中的活跃价格标签上，从不作为模块背景色使用。

**关键特性：**
- 纯白色画布（`{colors.canvas}`）搭配深墨色（`{colors.ink}`）贯穿所有正文界面；浅雾色带（`{colors.cloud}`、`{colors.fog}`）交替出现以形成模块节奏
- HP 电蓝色（`{colors.primary}`）是唯一用于CTA填充和链接文字的颜色；每个视口最多出现两次
- 全面定制的 Forma DJR Micro 字体贯穿所有界面元素——包括显示、正文、按钮、副标题——字重分别为 400 / 500 / 600 / 700
- 卡片圆角为 `{rounded.xl}`（16px）用于产品/价格单元；按钮圆角为 `{rounded.md}`（4px），标签采用大写格式
- 几何蓝色箭头（`{colors.primary}` 的矩形切角为 45°）用于框住首屏图片，并强化品牌标识
- 深海军斜体字 (`{colors.ink}`) 覆盖每页的节奏 — 证言带、"我们如何帮助您？" 引言部分，以及页脚
- 段落节奏：功能条 → 顶部导航 → 白色正文 → 云层带 → 深色块 → 云层带 → 深色页脚

## 配色

> **中文导读**　先看主色 `#024ad8`，再对照以下色值在背景、文字和操作中的分工。`primary`（#024ad8）、`primary-bright`（#296ef9）、`primary-deep`（#0e3191）、`primary-soft`（#c9e0fc）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#024ad8` | `主要操作` |
| `primary-bright` | `#296ef9` | `主要操作` |
| `primary-deep` | `#0e3191` | `主要操作` |
| `primary-soft` | `#c9e0fc` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `ink` | `#1a1a1a` | `文字与图形` |
| `ink-deep` | `#000000` | `文字与图形` |
| `ink-soft` | `#292929` | `文字与图形` |
| `on-ink` | `#ffffff` | `对应背景上的前景色` |
| `canvas` | `#ffffff` | `画布` |
| `paper` | `#ffffff` | `专用色，参照下文` |
| `cloud` | `#f7f7f7` | `专用色，参照下文` |
| `fog` | `#e8e8e8` | `专用色，参照下文` |
| `steel` | `#c2c2c2` | `专用色，参照下文` |
| `graphite` | `#636363` | `专用色，参照下文` |
| `charcoal` | `#3d3d3d` | `专用色，参照下文` |
| `hairline` | `#e8e8e8` | `细边线` |
| `hairline-strong` | `#c2c2c2` | `细边线` |
| `link` | `#024ad8` | `链接` |
| `link-pressed` | `#0e3191` | `链接` |
| `bloom-coral` | `#ff5050` | `专用色，参照下文` |
| `bloom-rose` | `#f9d4d2` | `专用色，参照下文` |
| `bloom-deep` | `#b3262b` | `专用色，参照下文` |
| `bloom-wine` | `#5a1313` | `专用色，参照下文` |
| `storm-mist` | `#8ebdce` | `专用色，参照下文` |
| `storm-sea` | `#7fadbe` | `专用色，参照下文` |
| `storm-deep` | `#356373` | `专用色，参照下文` |
| `error` | `#b3262b` | `错误` |

> **无交互子部分。** 悬停颜色被静默过滤。允许的子部分：品牌与强调色、界面底色、文本、语义元素。

### 品牌与强调色
- **HP 电蓝色** (`{colors.primary}` — `#024ad8`)：系统的唯一信号 — 主操作按钮填充色、链接颜色、箭头装饰填充色、激活子导航指示器。预留。
- **亮蓝色** (`{colors.primary-bright}` — `#296ef9`)：一种稍浅的变体，用于深色块内部（证言卡片按钮、深色带 CTA 链接），以避免深蓝色造成视觉混浊。
- **深海军** (`{colors.primary-deep}` — `#0e3191`)：主操作按钮的按下态以及已访问链接的颜色。
- **浅蓝色** (`{colors.primary-soft}` — `#c9e0fc`)：淡蓝色界面，用于客户故事卡片和选择标签中。

### 界面底色
- **画布** (`{colors.canvas}` — `#ffffff`)：通用页面背景色。白色，完全不透明。
- **纸张** (`{colors.paper}` — `#ffffff`)：卡片界面底色 — 与画布相同为白色，通过细线边框或阴影提供立体感。
- **云** (`{colors.cloud}` — `#f7f7f7`): 最浅的灰色条带，用于交替行背景和产品功能卡片组。
- **雾** (`{colors.fog}` — `#e8e8e8`): 稍深的灰色底色条带，用于 FAQ 外层面板和“热门笔记本”标题条。
- **钢** (`{colors.steel}` — `#c2c2c2`): 用于带边框元素的细线边框，强调更强（聚焦状态、激活过滤器）。
- **绽放珊瑚 / 花瓣玫瑰**（`{colors.bloom-coral}` / `{colors.bloom-rose}` — `#ff5050`, `#f9d4d2`）：促销标签“省 25%” + 软粉色生活方式强调色出现在促销主视觉上。
- **风暴雾 / 海洋 / 深色** (`{colors.storm-mist}`, `{colors.storm-sea}`, `{colors.storm-deep}` — `#8ebdce`, `#7fadbe`, `#356373`): 专属青色调风暴系列，用于打印机计划插画背景及辅助信息图的点缀。

### 文字
- **墨** (`{colors.ink}` — `#1a1a1a`): 白色背景上的通用文字颜色——标题、正文、按钮标签、导航。
- **深墨色**（`{colors.ink-deep}` — `#000000`）：纯黑色，用于品牌字标及徽章外围 1px 的细描边。
- **浅墨** (`{colors.ink-soft}` — `#292929`): 一种接近黑色的替代色，用于深海军蓝区块内部，作为细微的纹理变化。
- **墨上色** (`{colors.on-ink}` — `#ffffff`): 纯白色，用于所有深海军蓝区块中的标题和正文文字。
- **炭黑** (`{colors.charcoal}` — `#3d3d3d`): 白色背景上的低调正文颜色 — 次要描述、细小印刷免责声明。
- **灰黑色** (`{colors.graphite}` — `#636363`): 小字号颜色，用于法律条款和时间戳元数据。

### 语义色
- **勃朗深** (`{colors.bloom-deep}` — `#b3262b`) + **勃朗酒红** (`{colors.bloom-wine}` — `#5a1313`): 错误提示和折扣强调色。深砖红色根据布局呈现“促销”或“破坏性”效果。
- **风暴深** (`{colors.storm-deep}` — `#356373`): 作为中性状态强调色使用（例如打印机计划层级“多功能”层级的颜色）。

## 字体排版

> **中文导读**　标题样张使用 `Forma DJR Micro`，字号 `72px`，字重 `500`，行高 `1.0`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xxl` | `Forma DJR Micro` | `72px` | `500` | `1.0` | `0` |
| `display-xl` | `Forma DJR Micro` | `56px` | `500` | `1.0` | `0` |
| `display-lg` | `Forma DJR Micro` | `44px` | `500` | `1.0` | `0` |
| `display-md` | `Forma DJR Micro` | `32px` | `500` | `1.0` | `0` |
| `display-sm` | `Forma DJR Micro` | `24px` | `500` | `1.17` | `0` |
| `display-xs` | `Forma DJR Micro` | `20px` | `500` | `1.0` | `0` |
| `body-lg` | `Forma DJR Micro` | `18px` | `400` | `1.33` | `0` |
| `body-md` | `Forma DJR Micro` | `16px` | `400` | `1.38` | `0` |
| `body-emphasis` | `Forma DJR Micro` | `16px` | `500` | `1.38` | `0` |
| `caption-md` | `Forma DJR Micro` | `14px` | `400` | `1.5` | `0` |
| `caption-sm` | `Forma DJR Micro` | `12px` | `400` | `1.33` | `0` |
| `caption-bold` | `Forma DJR Micro` | `14px` | `700` | `1.3` | `0` |
| `link-md` | `Forma DJR Micro` | `16px` | `500` | `1.38` | `0` |
| `button-md` | `Forma DJR Micro` | `14px` | `600` | `1.4` | `0.7px` |
| `button-sm` | `Forma DJR Micro` | `12.6px` | `700` | `1.0` | `0.126px` |
| `price-md` | `Forma DJR Micro` | `24px` | `500` | `1.17` | `0` |

### 字体族

语气为**单家族**：在所有界面中统一使用 Forma DJR Micro（惠普定制的几何性格罗特字体，备用字体为 Arial）—— 显示文本、正文、按钮、标题说明。Forma DJR Micro 是一种宽体、略带圆角的格罗特字体，专为小尺寸光学清晰度设计，确保在 UI 镜面层级下仍可清晰辨认。惠普在正文使用 400 字重，显示标题使用 500 字重，强调内容和按钮标签使用 600 / 700 字重。

16 / 14 / 12 像素的标题层级承载产品目录元数据——型号编号、规格行、细小印刷内容——字重为 400，行高为 1.4 – 1.5。按钮标签提升至 600 / 700 字重，采用正向 0.5 – 1.1px 字间距，并进行大写转换——这是系统中唯一记录字母的场景。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xxl}` | 72px | 500 | 1.0 | 0 | 首屏主视觉标题（首页，笔记本产品中心）|
| `{typography.display-xl}` | 56px | 500 | 1.0 | 0 | 首页落地页的栏目标题|
| `{typography.display-lg}` | 44px | 500 | 1.0 | 0 | 电商页面的子栏目标题|
| `{typography.display-md}` | 32px | 500 | 1.0 | 0 | 促销条标题、FAQ部分标题|
| `{typography.display-sm}` | 24px | 500 | 1.17 | 0 | 卡片标题、价格层级名称|
| `{typography.display-xs}` | 20px | 500 | 1.0 | 0 | 行内列表标题、折叠面板标签|
| `{typography.body-lg}` | 18px | 400 | 1.33 | 0 | 引导段落|
| `{typography.body-md}` | 16px | 400 | 1.38 | 0 | 正文默认字体|
| `{typography.body-emphasis}` | 16px | 500 | 1.38 | 0 | 加粗的首行文字|
| `{typography.caption-md}` | 14px | 400 | 1.5 | 0 | 规格、元数据、图注|
| `{typography.caption-bold}` | 14px | 700 | 1.3 | 0 | 促销标签、卡片内高亮内容|
| `{typography.caption-sm}` | 12px | 400 | 1.33 | 0 | 脚注、法律条款|
| `{typography.link-md}` | 16px | 500 | 1.38 | 0 | 行内链接强调|
| `{typography.button-md}` | 14px | 600 | 1.4 | 0.7px | 一级/二级按钮标签（大写）|
| `{typography.button-sm}` | 12.6px | 700 | 1.0 | 0.126px | 紧凑布局单元格中的按钮标签|
| `{typography.price-md}` | 24px | 500 | 1.17 | 0 | 等级和产品价格标签|

### 排版原则

值得强调的排版决策：HP 为所有显示尺寸均使用 **500 字重**，包括最大的 72px 首屏主标题。大多数编辑系统在首屏规模会直接跳到 600/700；HP 却没有。这种效果显得开放且亲切，而非命令式——这符合一个在同一系列目录中面向消费者、中小企业和企业用户的品牌定位。

Forma DJR Micro 的圆润哥特风格带来了大部分的亲和感。系统中除法律免责声明外，没有斜体；强调效果通过字重实现（500 → 正文强调，700 → 标题粗体）。

### 关于字体替代方案

Forma DJR Micro 为专有字体（Commercial Type / Mark Caneso）。最接近的开源替代方案：
- **Inter** 在 400 / 500 / 600 / 700 字重下使用——比 Forma DJR Micro 稍窄；需将字体大小增加约 3% 来补偿
- **Manrope** 在 400 / 500 / 600 / 700 字重下使用——比例更接近，曲线更柔和；可直接使用，无需调整度量
- **Roboto** 在 400 / 500 / 700 字重下使用——字符更扁平；作为最后的备用方案使用

在交换时，将正文行高设置为 1.4，并明确设置显示行高为 1.0 —— Forma DJR Micro 的行高数值较紧凑，而大多数替代方案默认更松散。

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
| `section` | `80px` |

### 间距系统

- **基础单位**：8px。较小的半步为 4px。该比例较为温和——大多数卡片内边距落在 16px 或 24px；区块间距为 80px。
- **令牌（前置内容）**：`{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 20px · `{spacing.xl}` 24px · `{spacing.xxl}` 32px · `{spacing.section}` 80px
- **区块内边距**：在桌面端，主要区块之间垂直间距为 `{spacing.section}`（80px）；在移动端坍缩至 ~48px。
- **卡片内部边距**：产品卡片为 `{spacing.xl}`（24px）；促销条和功能卡片为 `{spacing.xxl}`（32px）；紧凑型文章卡片为 `{spacing.md}`（16px）。
- **栏间距**：在桌面端，网格列之间为 `{spacing.xl}`（24px）；在平板/移动端为 `{spacing.md}`（16px）。

80px 区块间距是通用节奏常数——它出现在主页每个主要区块之间，出现在打印机计划页的首屏区域与对比表格之间，以及笔记本商店页的功能行之间。

### 网格与容器

- **桌面最大宽度**：1366px 内容容器，带有全屏画布背景的区块。
- **首屏主视觉**：一个全宽的单图卡片（首页和笔记本枢纽首屏），标题叠加层定位在左上或右上。
- **产品系列网格**：4 列在 >1200px，3 列在 1024–1199px，2 列在 768–1023px，1 在 768px 以下。
- **定价层级**：4 列，大于 1024px，2x2 网格布局在 768 至 1023px，下方单列折叠面板在 768px。
- **页脚**：5 列链接网格在 >1024px，在移动端收缩为 2 列，然后折叠。

### 空白空间设计哲学

留白是 **商业整洁** 的——在首屏摄影周围留出充足空间，围绕产品规格行则紧凑。产品卡片在图片上方和下方留出呼吸空间（≥32px），使笔记本或打印机看起来像主视觉图，而非缩略图。细小印刷免责声明区域（法律条款、脚注行）行高收紧至 1.3，字体缩小至 11–12px，以保持大部分细小内容紧凑。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 — 平面 | 无边框，无阴影。 | 段落分隔带（白色、云状、雾状），全幅填充的首屏图片 |
| 1 — 薄边 | 1px 实线 `{colors.hairline}`（`#e8e8e8`）边框，无阴影。 | 轮廓按钮、对比表单元格、FAQ 折叠外层 |
| 2 — 软隆起 | `0 2px 8px rgba(26, 26, 26, 0.08)`。 | 产品卡片、定价层级列、客户故事卡片 |
| 3 — 浮动模态框 | `0 8px 24px rgba(26, 26, 26, 0.12)`。| 加入购物车抽屉、移动端导航面板、图片放大模态框 |

系统整体以扁平化为主 — 深度感通过 **色彩对比**（云带与同带白色卡片）来传达，而非阴影层级。Soft Lift 层级是目录页的核心设计 — 每个产品卡片和价格列都采用该层级；其他元素均不使用。浮动模态框极为罕见，仅用于临时覆盖层。

### 装饰性深度

系统最具辨识度的深度设计是 **HP 蓝色箭头对** — 两个锐角 `{colors.primary}` 斜线（无圆角，无阴影），位于首页主视觉卡片和笔记本店铺主视觉的左右两侧。它们并非装饰性噪音，而是 HP 品牌标志中两条平行斜线的具象化延伸，放大至建筑级尺寸。将其视为品牌元素，而非通用几何装饰。

首页和笔记本店铺页面的摄影，将产品图片置于 `{rounded.xl}` (16px) 容器内，搭配柔和的 1px 发线。生活方式摄影（用户评价、"HP 如何服务 X"）则完整填充在深海军蓝板块中，不进行圆角处理。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（2px）、`sm`（3px）、`md`（4px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `2px` |
| `sm` | `3px` |
| `md` | `4px` |
| `lg` | `8px` |
| `xl` | `16px` |
| `pill` | `9999px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 主视觉箭头装饰、全屏图片主视觉、横幅条 |
| `{rounded.xs}` | 2px | 次级芯片背景，促销标签胶囊形按钮 |
| `{rounded.sm}` | 3px | 次级操作按钮的默认圆角（小触控区域） |
| `{rounded.md}` | 4px | 主按钮、次级按钮、文本输入框 |
| `{rounded.lg}` | 8px | 标签胶囊形按钮、分类图标卡片、FAQ 行容器 |
| `{rounded.xl}` | 16px | 产品卡片、定价层级、客户故事瓷砖、照片框 |
| `{rounded.pill}` | 9999px | 分类子导航标签、搜索胶囊输入框、筛选标签 |

系统遵循清晰的两级理念：**按钮保持锐利**（4px，几乎为矩形）而**卡片和照片框保持柔和**（16px）。这一划分是视觉特征——锐利的交互元素与柔和的容器表面形成对比。

### 摄影几何

首屏摄影置于 `{rounded.xl}`（16px）框内，无边框。笔记本网格内的产品系列缩略图采用 1:1（方形）置于 `{colors.canvas}` 背景上，留白使笔记本占据画面约 70%。客户故事摄影使用 16:9 放置于相同的 `{rounded.xl}` 框内。不存在全屏圆形头像；证言头像为 4px 圆角的方形。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“采购电脑套装”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 12px 24px · 高度 44px` |
| `button-primary-pressed` | `背景色 {colors.primary-deep} · 文字色 {colors.on-primary}` |
| `button-primary-disabled` | `背景色 {colors.steel} · 文字色 {colors.on-primary}` |
| `button-ink` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 12px 24px · 高度 44px` |
| `button-outline` | `背景色 {colors.canvas} · 文字色 {colors.primary} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 12px 24px · 高度 44px` |
| `button-outline-ink` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 12px 24px · 高度 44px` |
| `button-text-link` | `背景色 {colors.canvas} · 文字色 {colors.primary} · 排版 {typography.link-md} · 内边距 4px 0` |
| `badge-pill-ink` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 6px 12px` |
| `badge-pill-outline` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 6px 12px` |
| `badge-sale-coral` | `背景色 {colors.bloom-coral} · 文字色 {colors.on-primary} · 排版 {typography.caption-bold} · 圆角 {rounded.sm} · 内边距 4px 8px` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 12px 16px · 高度 44px` |
| `text-input-focused` | `背景色 {colors.canvas} · 文字色 {colors.ink}` |
| `text-input-search` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 12px 16px · 高度 40px` |
| `card-product` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.xl} · 内边距 24px` |
| `card-product-feature` | `背景色 {colors.cloud} · 文字色 {colors.ink} · 圆角 {rounded.xl} · 内边距 32px` |
| `card-pricing-tier` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.xl} · 内边距 24px` |
| `card-pricing-tier-featured` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.xl} · 内边距 24px` |
| `card-customer-story` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.xl} · 内边距 16px` |
| `card-article-tile` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.xl} · 内边距 16px` |
| `card-category-icon` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-emphasis} · 圆角 {rounded.lg} · 内边距 16px` |
| `promo-strip-dark` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 48px` |
| `hero-promo-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.xl} · 内边距 32px` |
| `utility-strip` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.caption-md} · 高度 36px · 内边距 0 24px` |
| `nav-bar-top` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 高度 64px · 内边距 0 32px` |
| `nav-link` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 内边距 8px 16px` |
| `category-tab` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-emphasis} · 圆角 {rounded.pill} · 内边距 8px 20px` |
| `category-tab-active` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.pill}` |
| `faq-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-emphasis} · 圆角 {rounded.lg} · 内边距 20px 24px` |
| `chevron-decoration` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 圆角 {rounded.none}` |
| `help-band-dark` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 内边距 64px 32px` |
| `footer-dark` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 内边距 64px 32px` |

> **未记录悬停状态。** 下面每个组件规格仅记录默认状态和激活/按下状态。变体以独立的前端条目形式存在。

### 按钮

**`button-primary`** — 唯一的 HP 电蓝色主操作按钮
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，类型 `{typography.button-md}`（大写，0.7px 字距），内边距 `{spacing.sm} {spacing.xl}`（12 × 24），高度 44px，圆角 `{rounded.md}`
- 按下状态 `button-primary-pressed` — 背景 `{colors.primary-deep}`，文字相同
- 禁用状态 `button-primary-disabled` — 背景 `{colors.steel}`，白色文字
- 用于：“立即购买”、“现在购物”、“获取打印机”、主要表单提交

**`button-ink`** — 黑色实心主操作按钮
- 背景 `{colors.ink}`，文字 `{colors.on-primary}`，内边距 `{spacing.sm} {spacing.xl}`，高度 44px，圆角 `{rounded.md}`，类型 `{typography.button-md}`
- 用于：“立即购买”在深色图片叠加层上，“比较”、“定制”、“了解更多”等次要主操作，避免蓝色与图片内容冲突

**`button-outline`** — 蓝色文字描边主操作按钮
- 背景 `{colors.canvas}`，文字 `{colors.primary}`，1px `{colors.primary}` 边框，内边距 `{spacing.sm} {spacing.xl}`，高度 44px，圆角 `{rounded.md}`
- 用于：“比较”、“定制”、“了解更多” — 在白色背景上作为次要操作

**`button-outline-ink`** — 黑色文字描边主操作按钮
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1px `{colors.ink}` 边框，内边距 `{spacing.sm} {spacing.xl}`，高度 44px，圆角 `{rounded.md}`
- 用于：产品系列卡片网格内的“查看”按钮 — 与蓝色主色调形成中性对比

**`button-text-link`** — 带下划线的内联蓝色链接
- 背景 `{colors.canvas}`，文字 `{colors.primary}`，类型 `{typography.link-md}`，内边距 `{spacing.xxs} 0`
- 用于：卡片内或免责声明行中的“查看详情”、“阅读更多”

### 卡片与容器

**`card-product`** — 核心产品卡片
- 背景 `{colors.canvas}`，圆角 `{rounded.xl}`（16px），内边距 `{spacing.xl}`（24px），软抬升阴影
- 布局：顶部为首屏主图（1:1 比例），标题使用 `{typography.display-xs}`，规格行使用 `{typography.caption-md}`，价格使用 `{typography.price-md}`，CTA 固定在底部
- 用于：笔记本电脑目录卡片、台式机目录卡片

**`card-product-feature`** — 全行特性卡片，包含图片与文案
- 背景 `{colors.cloud}`，圆角 `{rounded.xl}`，内边距 `{spacing.xxl}`（32px）
- 布局：左侧为图片（50% 宽度），右侧为文案，包含小标题 + 标题 + 正文 + CTA 对
- 用于：“热门笔记本”特性行、“购买这些必备品”

**`card-pricing-tier`** + **`card-pricing-tier-featured`**
- 背景 `{colors.canvas}`，圆角 `{rounded.xl}`，内边距 `{spacing.xl}`，软抬升阴影
- 等级名称使用 `{typography.display-sm}`，月价使用 `{typography.display-md}`，周期为 `{typography.caption-md}`，页数说明，完整特性列表，主 CTA
- 推荐等级在价格标签上使用 `{colors.primary}` 颜色强调，并以 `{colors.primary}` 薄顶部边框替代彩色背景 —— 从未使用深色背景

**`card-customer-story`** — 三格并列的用户评价卡片
- 背景 `{colors.canvas}`，圆角 `{rounded.xl}`，内边距 `{spacing.md}`（16px），软抬升阴影
- 16:9 顶部图片置于 `{rounded.xl}` 框内，引文摘录使用 `{typography.body-md}`，底部为署名行
- 用于“查看客户评价”首页区域

**`card-article-tile`** — “HP 最新动态”四格卡片
- 背景 `{colors.canvas}`，圆角 `{rounded.xl}`，内边距 `{spacing.md}`，软抬升阴影
- 16:9 小图置于顶部，日期标题栏使用 `{typography.caption-sm}`，标题使用 `{typography.body-emphasis}`，"阅读更多"链接

**`card-category-icon`** — 首页“我们的产品”行中的小型图标与标签卡片
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`（8px），内边距 `{spacing.md}`
- 顶部为 48px 图标，下方为 `{typography.body-emphasis}` 标签
- 用于：笔记本电脑、台式机、打印机、计算机工具、配件、企业解决方案

**`hero-promo-card`** — 首页首屏卡片，带有箭头装饰
- 背景 `{colors.canvas}`，圆角 `{rounded.xl}`，内边距 `{spacing.xxl}`（32px）
- 摄影占据左侧一半；文案区块（标题栏 + 主标题 + 价格标签 + CTA 对）占据右侧一半
- 卡片边界左右两侧外侧分别由 `chevron-decoration` 蓝色斜线装饰

**`promo-strip-dark`** — 行内深海军用推广区块
- 背景 `{colors.ink}`，文字 `{colors.on-ink}`，圆角 `{rounded.xl}`，内边距 `{spacing.xxl} 48px`
- 用于：“工作何时开始干扰工作？”中页推广，中小企业客户评价板块

### 输入与表单

**`text-input`** + **`text-input-focused`**
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，圆角 `{rounded.md}`，内边距 `{spacing.sm} {spacing.md}`，高度 44px
- 1px `{colors.steel}` 边框，默认状态；聚焦时获得 1px `{colors.ink}` 边框（无光环）

**`text-input-search`** — 顶部导航中的胶囊搜索
- 背景 `{colors.canvas}`，圆角 `{rounded.md}`，内边距 `{spacing.sm} {spacing.md}`，高度 40px，1px `{colors.steel}` 边框，右侧放置放大镜图标

**`badge-pill-ink`** — 填充式标签胶囊
- 背景 `{colors.ink}`，文字 `{colors.on-primary}`，圆角 `{rounded.lg}`，内边距 6px 12px，类型 `{typography.body-md}`
- 用于产品标题旁，标记“新品”或“精选”标识

**`badge-pill-outline`** — 空心标签胶囊
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1px `{colors.ink}` 边框，圆角 `{rounded.lg}`，内边距 6px 12px

**`badge-sale-coral`** — 促销价格标签
- 背景 `{colors.bloom-coral}`，文字 `{colors.on-primary}`，圆角 `{rounded.sm}`，内边距 `{spacing.xxs} {spacing.xs}`，类型 `{typography.caption-bold}`
- 用于：“节省 $200”，“25% 折”等叠加标签，出现在首屏促销卡片上

### 导航

**`utility-strip`** — 页首工具栏
- 背景 `{colors.ink}`，文字 `{colors.on-primary}`，高度 36px，内边距 0 {spacing.xl}，类型 `{typography.caption-md}`
- 包含：地区/语言选择器、“面向企业 / 面向家庭”切换按钮、“登录”链接、购物车链接

**`nav-bar-top`** — 桌面顶部导航（位于工具栏下方）
- 背景 `{colors.canvas}`，高度 64px，内边距 0 32px
- 布局：HP 字标左对齐 → 中间分类列表（笔记本电脑 / 台式机 / 打印机 / 配件 / 解决方案 / 支持）→ 右侧区域包含搜索框、登录链接、购物车图标
- 1px `{colors.hairline}` 底边线将导航栏与页面内容分隔

**`nav-link`**
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-md}`，内边距 `{spacing.xs} {spacing.md}`
- 当前页面在文本基线下方绘制一条 2px `{colors.primary}` 下划线

**顶部导航（移动端）**
- 相同高度，汉堡菜单图标替代中间分类列表，搜索框和购物车图标保持可见
- 侧边栏以全画布面板形式展开，包含 `{typography.body-lg}` 链接列表，并在底部固定显示登录 CTA

**`category-tab`** + **`category-tab-active`** — 胶囊式子导航
- 默认：背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-emphasis}`，圆角 `{rounded.pill}`，内边距 `{spacing.xs} {spacing.lg}`
- 激活状态：背景 `{colors.ink}`，文字 `{colors.on-primary}`，保持相同圆角
- 用于笔记本电脑页面的“全部 / 热门 / 促销”筛选，以及首页“我们如何帮助您？”关闭区域

### 标志性组件

**`chevron-decoration`** — 几何蓝色斜线图案
- 背景 `{colors.primary}`，圆角 `{rounded.none}`，无阴影
- 渲染为一个锐利的平行四边形，斜切角度约为 60°，高度与相邻的首屏卡片一致
- 仅用于首屏区域和全页横幅，禁止在卡片内部作为装饰性噪音使用

**`faq-row`** — 打印机计划 FAQ 中的折叠面板行
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.lg} {spacing.xl}`，文字 `{typography.body-emphasis}`
- 1px `{colors.hairline}` 分隔线位于行之间；折叠时右侧显示向下箭头图标，展开时显示向上箭头图标
- 正文回答在展开后嵌入同一行容器内的 `{typography.body-md}` 中

**`help-band-dark`** — 关闭时的“我们如何能帮上忙？”预热带
- 背景 `{colors.ink}`，文字 `{colors.on-primary}`，内边距 64px {spacing.xl}
- 布局：带低透明度的大尺寸生活方式照片作为带背景，中心对齐的芯片式分类标签：浏览主题 / 在线聊天 / 联系 / 诊断 / 订单状态

**`footer-dark`**
- 背景 `{colors.ink}`，文字 `{colors.on-primary}`，字体 `{typography.body-md}`，内边距 64px {spacing.xl}
- 5 列链接网格（公司 / 商店 / 支持 / 资源 / 连接），带有 `{typography.body-emphasis}` 标题和 `{typography.caption-md}` 链接行
- 底部条包含社交图标、语言选择器和法律条款，颜色为 `{typography.caption-sm}` 淡化至 `{colors.steel}`

## 设计建议与禁忌

> **中文导读**　应用到设备采购时，保持“蓝白棱角设备目录”的视觉层次。用于有机手绘前，先复核信息密度与主操作的可见性。

### 做
- 保留 `{colors.primary}` 用于主操作按钮、链接颜色以及 `chevron-decoration` 主题——每个视口最多使用两次
- 所有 Forma DJR Micro 标题设置为字重 500，行高 1.0 —— 避免在首屏规模下增加字重
- 使用 `{rounded.xl}`（16px）用于卡片和照片框；`{rounded.md}`（4px）用于按钮和输入框 —— 保持两级区分清晰
- 白色 `{colors.canvas}` 正文条带搭配 `{colors.cloud}` (`#f7f7f7`) 交替条带；让灰色负责呼吸感
- 每页以深藏蓝 `{colors.ink}` 板块收尾——“我们如何帮助您？”的前奏 + 底部
- 按钮标签使用大写，搭配 `{typography.button-md}`（0.7px 字距）——系统中唯一进行字母字距控制的地方
- 仅在产品卡片和定价层级使用 Soft Lift 阴影——其他部分条带保持平面
- 将产品摄影框入 `{rounded.xl}` 容器内；绝不使用全屏圆形遮罩

### 不做
- 不在 `{colors.primary}` 系列之外引入次级饱和色，仅允许 `bloom-coral` 销售标签和 `storm` 打印计划强调色
- 不使用厚重的材质阴影——深度通过颜色对比（云层与白色）和 Soft Lift 仅实现
- 不在 `{rounded.md}`（4px）以上对按钮进行圆角处理；软 8px+ 按钮会显得品牌不同
- 不在 12px 之下使用 Forma DJR Micro——11px 处的小字标题为最低标准
- 不将箭头装饰用作行内杂噪；它仅是首屏专属的建筑元素，与标志词组相关联
- 不通过降低墨色文字透明度来创建层级——应切换界面底色或转为 `{colors.charcoal}` / `{colors.graphite}`
- 不用通用无衬线字体替代 HP 标志；该标志是定制标志，具有专属比例

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 480px | 单列堆叠布局；汉堡菜单导航；节区内边距缩小至约 48px；首屏衬线字体缩放至约 36px |
| 移动端-大屏 | 480–767px | 列数相同；首屏主视觉缩放至 ~44px；价格层级垂直堆叠 |
| 平板 | 768–1023px | 2列产品网格；价格 2x2；导航仍为全文本标签 |
| 台式机 | 1024–1279px | 3列产品网格布局；4列定价；完整导航 |
| 大台式机 | ≥ 1280px | 4列产品网格布局；1366px内容最大宽度，搭配全屏带状区域 |

### 触摸目标

每个交互元素在移动端清除 44×44px。`button-primary` 在 44px 高度加上 24px 水平内边距满足 WCAG-AAA 触摸目标。`category-tab` 在 8px 20px 内边距下触屏上提升至 12px 24px。导航链接的点击区域在文本行之外不可见地延伸至完整 44px 行高。顶部导航中固定的购物车/登录图标使用 44×44 无形点击区域环绕其可见 24×24 图标。

### 压缩策略

- **功能条**：在所有断点下始终可见；下拉菜单折叠为一个“账户”图标位于 768px 下方
- **顶部导航**：中间分类列表折叠为汉堡菜单抽屉位于 1024px 下方；右侧的搜索 + 登录 + 购物车保持可见
- **首屏主视觉**：在所有断点均保持单列；平板上箭头装饰缩小至 ~60% 尺寸，移动端完全消失
- **产品系列网格**：4 → 3 → 2 → 1列，随着断点缩小而变化；卡片在所有尺寸下保持`{rounded.xl}`圆角
- **价格对比表**：桌面端为 4 列网格，平板上收缩为 2x2，随后在移动端堆叠为独立的折叠卡片式卡片
- **页脚**：5列链接网格 → 2列平板设备 → 移动端单列折叠面板；首页标志保持左对齐

### 图片行为

首屏摄影在所有断点均使用 `{rounded.xl}` 容器。移动端的箭头装饰消失；底层照片卡片在视口内居中。证言和“我们如何帮助”区域的生活方式摄影保持 16:9 的比例，采用横向裁剪而非移动端的黑边裁剪。桌面端与移动端之间没有艺术方向的裁剪切换——所有尺寸均使用同一张图片。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件；避免在一次迭代中重构整个区域
2. 直接引用组件名称和令牌 (`{colors.primary}`, `{typography.display-xxl}`, `{rounded.xl}`, `card-product`) — 不要以文字形式转换为十六进制/像素
3. 编辑后运行 `npx @google/design.md lint DESIGN.md` — `broken-ref`、`contrast-ratio` 和 `orphaned-tokens` 警告会自动标记问题
4. 新变体作为独立组件条目添加 (`-pressed`、`-disabled`、`-focused`)；绝不将状态嵌入正文内容中
5. 正文默认使用 `{typography.body-md}`；需要加粗时使用 `{typography.body-emphasis}`；保持显示尺寸以确保真正的标题语义
6. 保持 `{colors.primary}` 的稀有性 — 每个视口最多两个火焰元素（一个 CTA + 一个箭头装饰）。一个视口内三个火焰元素属于过饱和
7. 引入新板块时，从 `{colors.canvas}` / `{colors.cloud}` / `{colors.fog}` / `{colors.ink}` 中选择 — 六种预定义的底色模式构成了整个底色语汇

## 设计词元原值

```yaml
---
version: alpha
name: HP-design-analysis
description: An inspired interpretation of HP's design language — a white-paper enterprise-consumer system anchored by HP Electric Blue (`#024ad8`) as the lone signal CTA, near-black ink (`#1a1a1a`) for headlines, geometric Forma-DJR sans throughout, and angular blue-chevron decorations that nod to the HP wordmark's slashes. Cards round at 8–16px, photos sit in soft 16px frames, and dark navy slabs anchor the customer-story and "how can we help" closing bands.

colors:
  primary: "#024ad8"
  primary-bright: "#296ef9"
  primary-deep: "#0e3191"
  primary-soft: "#c9e0fc"
  on-primary: "#ffffff"
  ink: "#1a1a1a"
  ink-deep: "#000000"
  ink-soft: "#292929"
  on-ink: "#ffffff"
  canvas: "#ffffff"
  paper: "#ffffff"
  cloud: "#f7f7f7"
  fog: "#e8e8e8"
  steel: "#c2c2c2"
  graphite: "#636363"
  charcoal: "#3d3d3d"
  hairline: "#e8e8e8"
  hairline-strong: "#c2c2c2"
  link: "#024ad8"
  link-pressed: "#0e3191"
  bloom-coral: "#ff5050"
  bloom-rose: "#f9d4d2"
  bloom-deep: "#b3262b"
  bloom-wine: "#5a1313"
  storm-mist: "#8ebdce"
  storm-sea: "#7fadbe"
  storm-deep: "#356373"
  error: "#b3262b"

typography:
  display-xxl:
    fontFamily: Forma DJR Micro
    fontSize: 72px
    fontWeight: 500
    lineHeight: 1.0
    letterSpacing: 0
  display-xl:
    fontFamily: Forma DJR Micro
    fontSize: 56px
    fontWeight: 500
    lineHeight: 1.0
    letterSpacing: 0
  display-lg:
    fontFamily: Forma DJR Micro
    fontSize: 44px
    fontWeight: 500
    lineHeight: 1.0
    letterSpacing: 0
  display-md:
    fontFamily: Forma DJR Micro
    fontSize: 32px
    fontWeight: 500
    lineHeight: 1.0
    letterSpacing: 0
  display-sm:
    fontFamily: Forma DJR Micro
    fontSize: 24px
    fontWeight: 500
    lineHeight: 1.17
    letterSpacing: 0
  display-xs:
    fontFamily: Forma DJR Micro
    fontSize: 20px
    fontWeight: 500
    lineHeight: 1.0
    letterSpacing: 0
  body-lg:
    fontFamily: Forma DJR Micro
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.33
    letterSpacing: 0
  body-md:
    fontFamily: Forma DJR Micro
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.38
    letterSpacing: 0
  body-emphasis:
    fontFamily: Forma DJR Micro
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.38
    letterSpacing: 0
  caption-md:
    fontFamily: Forma DJR Micro
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  caption-sm:
    fontFamily: Forma DJR Micro
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.33
    letterSpacing: 0
  caption-bold:
    fontFamily: Forma DJR Micro
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: 0
  link-md:
    fontFamily: Forma DJR Micro
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.38
    letterSpacing: 0
  button-md:
    fontFamily: Forma DJR Micro
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0.7px
    textTransform: uppercase
  button-sm:
    fontFamily: Forma DJR Micro
    fontSize: 12.6px
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: 0.126px
  price-md:
    fontFamily: Forma DJR Micro
    fontSize: 24px
    fontWeight: 500
    lineHeight: 1.17
    letterSpacing: 0

rounded:
  none: 0px
  xs: 2px
  sm: 3px
  md: 4px
  lg: 8px
  xl: 16px
  pill: 9999px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 20px
  xl: 24px
  xxl: 32px
  section: 80px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 12px 24px
    height: 44px
  button-primary-pressed:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.on-primary}"
  button-primary-disabled:
    backgroundColor: "{colors.steel}"
    textColor: "{colors.on-primary}"
  button-ink:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 12px 24px
    height: 44px
  button-outline:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 12px 24px
    height: 44px
  button-outline-ink:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 12px 24px
    height: 44px
  button-text-link:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.link-md}"
    padding: 4px 0
  badge-pill-ink:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 6px 12px
  badge-pill-outline:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 6px 12px
  badge-sale-coral:
    backgroundColor: "{colors.bloom-coral}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.sm}"
    padding: 4px 8px
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 12px 16px
    height: 44px
  text-input-focused:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
  text-input-search:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 12px 16px
    height: 40px
  card-product:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    padding: 24px
  card-product-feature:
    backgroundColor: "{colors.cloud}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    padding: 32px
  card-pricing-tier:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    padding: 24px
  card-pricing-tier-featured:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    padding: 24px
  card-customer-story:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    padding: 16px
  card-article-tile:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    padding: 16px
  card-category-icon:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-emphasis}"
    rounded: "{rounded.lg}"
    padding: 16px
  promo-strip-dark:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: 48px
  hero-promo-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    padding: 32px
  utility-strip:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption-md}"
    height: 36px
    padding: 0 24px
  nav-bar-top:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    height: 64px
    padding: 0 32px
  nav-link:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    padding: 8px 16px
  category-tab:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-emphasis}"
    rounded: "{rounded.pill}"
    padding: 8px 20px
  category-tab-active:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.pill}"
  faq-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-emphasis}"
    rounded: "{rounded.lg}"
    padding: 20px 24px
  chevron-decoration:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.none}"
  help-band-dark:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    padding: 64px 32px
  footer-dark:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    padding: 64px 32px
---
```
