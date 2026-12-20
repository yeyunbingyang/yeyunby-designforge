# Cohere · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　白色留白分隔企业叙事，深绿色强调检索入口。结果先呈现要点，再附出处。

Cohere 当前的网页呈现如同一个沉稳的企业级AI指挥中心，风格克制。首页以巨大的字体声明覆盖白色画布开启，随后通过摄影、深色产品效果图、信任标识以及充足的留白，营造出AI基础设施可控而非投机的感觉。产品页面则转向深绿色黑或深海军蓝条带，而博客与研究页面则转向出版系统风格的清晰性：大尺寸筛选器、细线规则、密集列表以及浅色技术背景。

系统的独特之处在于简洁的黑白界面与触感品牌影像的结合。网站在常规界面中避免使用装饰性铬色；色彩通过摄影、抽象 3D 媒体、珊瑚博客分类标签、蓝色研究链接以及深色产品环境呈现。卡片采用圆角但不萌态。字体大、字距紧凑，几乎呈现等宽风格，贯穿营销、产品和编辑内容表面，形成研究实验室的节奏感。

**关键特性：**
- 高大宏伟的展示标题，字行间距极紧，负字距。
- 白色编辑画布被深绿色、深海军蓝以及以图像驱动的行动号召带打断。
- 圆角的媒体卡片和产品卡片，通常为 8px 到 22px。
- 接近黑色或白色的胶囊型操作按钮，大多数次要操作以下划文本链接呈现。
- 信任标志条，采用单色合作伙伴标识，垂直间距极宽。
- 使用深色面板、小型状态标签和产品集成徽章的代理控制台模拟图。
- 博客和研究界面中突出分类标签、长条分隔列表以及搜索字段。

## 配色

> **中文导读**　先看主色 `#17171c`，再对照以下色值在背景、文字和操作中的分工。`primary`（#17171c）、`cohere-black`（#000000）、`ink`（#212121）、`deep-green`（#003c33）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#17171c` | `主要操作` |
| `cohere-black` | `#000000` | `专用色，参照下文` |
| `ink` | `#212121` | `文字与图形` |
| `deep-green` | `#003c33` | `专用色，参照下文` |
| `dark-navy` | `#071829` | `专用色，参照下文` |
| `canvas` | `#ffffff` | `画布` |
| `soft-stone` | `#eeece7` | `专用色，参照下文` |
| `pale-green` | `#edfce9` | `专用色，参照下文` |
| `pale-blue` | `#f1f5ff` | `专用色，参照下文` |
| `hairline` | `#d9d9dd` | `细边线` |
| `border-light` | `#e5e7eb` | `专用色，参照下文` |
| `card-border` | `#f2f2f2` | `卡片` |
| `muted` | `#93939f` | `次要信息` |
| `slate` | `#75758a` | `专用色，参照下文` |
| `body-muted` | `#616161` | `正文` |
| `action-blue` | `#1863dc` | `专用色，参照下文` |
| `focus-blue` | `#4c6ee6` | `专用色，参照下文` |
| `coral` | `#ff7759` | `专用色，参照下文` |
| `coral-soft` | `#ffad9b` | `专用色，参照下文` |
| `form-focus` | `#9b60aa` | `专用色，参照下文` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `error` | `#b30000` | `错误` |

### 品牌与强调色

- **Cohere Black** (`#000000`): 首屏主视觉，最高对比度文本，以及全局品牌锚点。
- **Near-Black Primary** (`#17171c`): 主操作按钮、深色页脚，以及深色 UI 卡片。
- **Deep Enterprise Green** (`#003c33`): 北区和命令式深色区域的产品主视觉带。
- **Dark Navy** (`#071829`): 金融服务业和安全导向解决方案带。
- **Action Blue** (`#1863dc`): 编辑内容链接、分页导航，以及次要操作强调。
- **Coral** (`#ff7759`): 博客分类标签、分类结构线，以及温暖的产品标识。
- **Soft Coral** (`#ffad9b`): 浅色标签边框和分段文章标签详情。

### 界面底色与背景

- **Canvas White** (`#ffffff`): 主页背景和表单/卡片界面底色。
- **Soft Stone** (`#eeece7`): 产品卡片、用户评价占位区，以及温暖的中性底色块。
- **Pale Green Wash** (`#edfce9`): 北区页面区域背景，位于叠加的深色能力面板之后。
- **Pale Blue Wash** (`#f1f5ff`): 博客 CTA 表面，位于抽象 3D 图像之后。
- **Card Border** (`#f2f2f2`): 最浅的卡片边界线。

### 文本与规则

- **Ink** (`#212121`): 默认正文文本和在浅色背景上的大多数链接文本。
- **浅灰 slate** (`#93939f`): 底部链接、日期、元数据以及弱化标签。
- **灰 slate** (`#75758a`): 研究区隔线和三级文本。
- **细线** (`#d9d9dd`): 标准列表线和区域分隔线。
- **边框浅色** (`#e5e7eb`): 次级分隔线和工具线。

### 语义色

- **聚焦蓝色** (`#4c6ee6`): 键盘聚焦和环色。
- **表单聚焦紫色** (`#9b60aa`): 文本输入框的聚焦边框。
- **错误红色** (`#b30000`): 与验证状态相关的提取环/阴影色。

### 渐变系统

Cohere 不将渐变作为通用 UI 填充使用。渐变和颜色字段是媒体驱动的：抽象 3D 首屏图像、深蓝色开放科学粒子场、红橙色产品视频海报、以及深绿色到黑色的产品环境。保持 UI 表面为平面；将渐变丰富性保留用于大型媒体面板和 CTA 图像带。

## 字体排版

> **中文导读**　标题样张使用 `CohereText`，字号 `96px`，字重 `400`，行高 `1`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `hero-display` | `CohereText` | `96px` | `400` | `1` | `-1.92px` |
| `product-display` | `CohereText` | `72px` | `400` | `1` | `-1.44px` |
| `section-display` | `Unica77 Cohere Web` | `60px` | `400` | `1` | `-1.2px` |
| `section-heading` | `Unica77 Cohere Web` | `48px` | `400` | `1.2` | `-0.48px` |
| `card-heading` | `Unica77 Cohere Web` | `32px` | `400` | `1.2` | `-0.32px` |
| `feature-heading` | `Unica77 Cohere Web` | `24px` | `400` | `1.3` | `0` |
| `body-large` | `Unica77 Cohere Web` | `18px` | `400` | `1.4` | `0` |
| `body` | `Unica77 Cohere Web` | `16px` | `400` | `1.5` | `0` |
| `button` | `Unica77 Cohere Web` | `14px` | `500` | `1.71` | `0` |
| `caption` | `Unica77 Cohere Web` | `14px` | `400` | `1.4` | `0` |
| `mono-label` | `CohereMono` | `14px` | `400` | `1.4` | `0.28px` |
| `micro` | `Unica77 Cohere Web` | `12px` | `400` | `1.4` | `0` |

### 字体族

- **展示类**：`CohereText`，降级至 `Space Grotesk`、`Inter`、`ui-sans-serif` 和 `system-ui`。
- **正文/UI**：`Unica77 Cohere Web`，降级至 `Inter`、`Arial`、`ui-sans-serif` 和 `system-ui`。
- **技术标签**：`CohereMono`，降级至 `Arial`、`ui-sans-serif` 和 `system-ui`。
- **图标**：Cohere 使用自定义图标字体和细线几何插画。

### 层级

| 角色 | 字体 | 大小 | 字重 | 行高 | 字间距 | 说明 |
|---|---|---:|---:|---:|---:|---|
| 首屏主视觉 | CohereText | 96px | 400 | 1.00 | -1.92px | 首页声明字号。|
| 产品展示 | CohereText | 72px | 400 | 1.00 | -1.44px | 产品与研究主视觉标题。|
| 区域展示 | Unica77 | 60px | 400 | 1.00 | -1.2px | 大型产品页标题。|
| 区域标题 | Unica77 | 48px | 400 | 1.20 | -0.48px | 分栏主视觉与操作按钮标题。|
| 卡片标题 | Unica77 | 32px | 400 | 1.20 | -0.32px | 特性卡片和列表区标题。|
| 特性标题 | Unica77 | 24px | 400 | 1.30 | 0 | 卡片、筛选器和文章标题。|
| 正文大号 | Unica77 | 18px | 400 | 1.40 | 0 | 引言文本和较大段落。|
| 正文 | Unica77 | 16px | 400 | 1.50 | 0 | 默认文案和链接文本。|
| 按钮 | Unica77 | 14px | 500 | 1.71 | 0 | 紧凑型操作按钮标签。|
| 标注 | Unica77 | 14px | 400 | 1.40 | 0 | 元数据和小说明文本。|
| 等宽标签 | CohereMono | 14px | 400 | 1.40 | 0.28px | 大写技术标签。|
| 微型 | Unica77 | 12px | 400 | 1.40 | 0 | 页脚、导航微文案和小链接。|

### 排版原则

- 少量使用大字号文本；Cohere 页面通常只有一个超大标题，之后则采用克制的 16px-24px UI 文案。
- 保持显示类型紧凑。首屏文案应显得紧凑且有轮廓感，而非松散空旷。
- 避免使用厚重的粗体字重。字号、字间距和背景对比度已承担了大部分层级结构的工作。
- 使用大写等宽字体标注分类和系统标记，尤其在产品和研究页面中。
- 新闻类页面可使用珊瑚色芯片和蓝色链接，但基础字体仍保持黑色且克制。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（2px）、`xs`（6px）、`sm`（8px）、`md`（12px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `2px` |
| `xs` | `6px` |
| `sm` | `8px` |
| `md` | `12px` |
| `lg` | `16px` |
| `xl` | `24px` |
| `xxl` | `32px` |
| `section` | `80px` |

### 间距系统

系统采用 8px 作为基础字体，包含多个独立的对齐值：`2px`、`6px`、`8px`、`10px`、`12px`、`16px`、`20px`、`22px`、`24px`、`28px`、`32px`、`36px`、`40px`、`56px`、`60px`、`64px` 和 `80px`。

大型区块依赖显著的垂直留白。首页将信任标志条置于首屏媒体内容下方较远位置。产品页面常在大面积空白区域中放置深色面板，仅在末尾部分才过渡到密集的表单或页脚。

### 网格与容器

- 全局导航采用三区布局：左侧为logo，中央为菜单，右侧为登录/CTA。
- 首页首屏采用居中文字，上方搭配两个卡片的媒体组合：一个宽幅产品示意图卡片与一个较窄的摄影卡片并列。
- 特色区块在桌面端通常使用 3 列卡片。
- 产品页面交替使用居中主视觉区块、信任标志条、大尺寸单功能带，以及 2 或 3 列的卡片网格。
- 研究页面采用全宽列表，包含日期和标签列，而非装饰性卡片。
- 表单在深色或石质背景上使用两列输入行，包裹在圆角白色卡片中。

### 空白空间设计哲学

Cohere 将空白空间作为信任信号。品牌主张、客户证明、产品证明与 CTA 之间通过较大的空隙分隔。仅在信息架构需要时才呈现密集内容：研究论文行、博客卡片网格、联系表单字段。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

Cohere 主要为扁平设计。深度来自界面底色交替、媒体对比、圆角和细边框，而非阴影效果。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 扁平 | 无阴影，白色或深色背景 | 主视觉文案、研究列表、编辑内容区域 |
| 带边框 | 1px `#d9d9dd`，`#e5e7eb` 或深色半透明规则线 | 研究行、表单、浅色卡片、页脚输入框 |
| 媒体提升 | 圆角图像或视频覆盖对比色区域 | 主视觉图片卡片、产品视频、CTA 图像 |
| 深色产品区域 | 深绿色或海军蓝全宽带 | 命令、北区、金融服务、安全区域 |

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（4px）、`sm`（8px）、`md`（16px）、`lg`（22px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `4px` |
| `sm` | `8px` |
| `md` | `16px` |
| `lg` | `22px` |
| `xl` | `30px` |
| `pill` | `32px` |
| `full` | `9999px` |

### 圆角尺寸规范

| Token | 值 | 角色 |
|---|---:|---|
| `xs` | 4px | 小尺寸图片、搜索框、文章缩略图、辅助元素 |
| `sm` | 8px | 博客标签、卡片、小媒体、弹窗 |
| `md` | 16px | 中等产品卡片和分组区块 |
| `lg` | 22px | 特色媒体卡片和柔和占位图圆角 |
| `xl` | 30px | 研究/主题筛选胶囊按钮 |
| `pill` | 32px | 主要操作按钮 |
| `full` | 9999px | 圆形状态元素和完全胶囊形状的控件 |

### 图片处理规范

图片不是文本的装饰背景，除非用于 CTA 区域。大多数图像以带有可见圆角的圆角卡片形式呈现：产品视频、企业摄影、文章缩略图以及抽象 3D 渲染图。主要圆角值为 8px 和 22px。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“检索企业知识库”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 12px 24px` |
| `button-secondary` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.xs} · 内边距 8px 0` |
| `button-pill-outline` | `背景色 transparent · 文字色 {colors.primary} · 排版 {typography.button} · 圆角 {rounded.xl} · 内边距 6px 12px` |
| `announcement-bar` | `背景色 {colors.cohere-black} · 文字色 {colors.on-dark} · 排版 {typography.micro} · 高度 36px` |
| `hero-photo-card` | `背景色 {colors.canvas} · 圆角 {rounded.lg}` |
| `agent-console-card` | `背景色 {colors.primary} · 文字色 {colors.on-dark} · 圆角 {rounded.sm} · 内边距 24px` |
| `trust-logo-strip` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.caption}` |
| `capability-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.xs} · 内边距 24px` |
| `dark-feature-band` | `背景色 {colors.deep-green} · 文字色 {colors.on-dark} · 圆角 {rounded.lg} · 内边距 80px` |
| `product-card` | `背景色 {colors.soft-stone} · 文字色 {colors.ink} · 圆角 {rounded.sm} · 内边距 32px` |
| `blog-filter-chip` | `背景色 transparent · 文字色 {colors.coral} · 排版 {typography.card-heading} · 圆角 {rounded.sm} · 内边距 8px 14px` |
| `research-table` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-large}` |
| `contact-form-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.lg} · 内边距 32px` |
| `footer-newsletter` | `背景色 {colors.primary} · 文字色 {colors.on-dark} · 排版 {typography.micro}` |

### **`button-primary`**

接近黑色或白色胶囊型主操作按钮，根据界面底色对比关系决定。使用 14px-16px Unica77 字体，12px 24px 内边距，以及 32px 胶囊形圆角。这是“请求演示”、“提交”以及首屏主操作按钮的主行动风格。

### **`button-secondary`**

纯文本操作链接，通常带下划线或规则对齐，无填充背景。用于“探索产品”、“试用Playground”、新闻订阅和次要首屏操作。

### **`button-pill-outline`**

胶囊形轮廓控件，透明填充，1px 深色边框，30px 圆角。用于研究筛选、主题标签和轻量级分类控件。

### **`announcement-bar`**

导航上方全宽黑色条，36px 高，居中放置细小文字，包含带下划线的“了解更多”链接，右端设有关闭控件。

### **`hero-photo-card`**

圆角媒体卡片，用于首页首屏和解决方案页面。结合摄影或抽象图像与叠加的深色代理控制台模块。大卡片通常为 22px 圆角，小缩略图则为 8px 圆角。

### **`agent-console-card`**

深色产品示意图面板，展示代理名称、状态标签、集成徽章、提示字段和生成响应卡片。背景为近黑色，文字为白色或浅灰，小强调标签使用产品色。

### **`trust-logo-strip`**

一行单色客户Logo正中央放置文案。刻意保持低调：无卡片、无边框，仅保留大间距，Logo为黑色或白色，根据背景而定。

### **`capability-card`**

内容区块搭配细线几何插画，24px 标题，正文内容，以及一个文本链接。在浅色背景上，卡片通常仅带有顶部边框或微妙的图像/卡片关系，而非完整边框。

### **`dark-feature-band`**

深绿色或海军蓝全宽区域，用于展示产品功能、安全声明及特性拆解。文字变为白色；卡片使用更暗的半透明底色、浅色边框和抽象线条插图。

### **`product-card`**

温暖石材风格的卡片，用于产品/模型概要。通常在桌面端为 3 列，具有 8px 圆角，充足内边距，一个小型胶囊按钮，一条分隔线，以及带勾选标记的项目列表。

### **`blog-filter-chip`**

大型珊瑚色分类标签芯片，用于博客首页。激活状态的芯片变为珊瑚色填充并搭配深色文字；非激活状态的芯片使用珊瑚色轮廓和浅色填充。字体相对于常规筛选器更大，使分类成为一级主导控件。

### **`research-table`**

以分隔线分隔的发布列表，标题靠左，主题胶囊居中，日期靠右。行高，白色，以边框为视觉引导；上方筛选器使用多个紧凑的轮廓胶囊。

### **`contact-form-card`**

圆角白色表单面板，置于深绿色或温暖石材区域背景中。输入框为矩形，带有细灰边框，12px-16px 内边距，标签和占位符紧凑排列。提交按钮采用与主操作按钮相同的近黑色胶囊样式。

### **`footer-newsletter`**

深色页脚订阅区块，带有珊瑚色“AI发展迅速”标签，白色标题，弱化版法律小字，单行邮箱输入框，以及箭头提交标记。页脚列使用白色栏目标签和弱化链接。

## 设计建议与禁忌

> **中文导读**　应用到企业方案时，保持“白场深绿企业分区”的视觉层次。用于娱乐社区前，先复核信息密度与主操作的可见性。

### 做

- 使用白色画布作为默认界面底色；引入深绿色或藏蓝作为全宽产品区块。
- 保持主要操作按钮为胶囊形，且在浅色背景上近黑色。
- 在主要媒体卡片和占位符上使用 22px 圆角。
- 使用珊瑚色用于编辑分类和小型暖色点缀，而非作为主要操作按钮系统。
- 使用单色信任标志，且间距较宽。
- 使用细线几何图标用于研究和能力图标。
- 让摄影和产品渲染图承载色彩，而UI外壳保持克制。

### 不做

- 不将珊瑚色或蓝色作为广泛装饰性背景色。
- 不在卡片上添加厚重的阴影效果。
- 不将每个板块都设计为卡片形式；Cohere 通常使用无边框的行、分隔线和开放空间。
- 不在主要媒体下方使用 8px 以下的圆角卡片。
- 不用单一无衬线字体替代标题与正文的区分。
- 不在文档或预览中展示未文档化的交互变体。
- 不要将饱和渐变用作常规 UI 背景；保持渐变以媒体为引导。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---:|---|
| 小型移动设备 | <425px> | 单列卡片，紧凑导航，缩小首屏标题尺寸 |
| 移动设备 | 425-640px | 首屏媒体堆叠，卡片网格变为单列，表单行堆叠 |
| 大型移动设备 | 640-768px | 更宽的单列布局，媒体卡片更大 |
| 平板设备 | 768-1024px | 开始双列卡片，导航间距收紧 |
| 桌面设备 | 1024-1440px | 完整导航，3 列卡片网格，首屏内容分拆 |
| 大型桌面设备 | 1440-2560px | 宽幅容器和较大的垂直空白间距 |

### 触摸目标

主操作按钮和胶囊形按钮通过 12px-24px 内边距和胶囊形圆角实现舒适的触控尺寸。研究筛选标签和博客分类标签比标准标签更大，使密集的分类表面在触控设备上可操作。

### 压缩策略

- 导航从完整的水平链接收缩为紧凑的移动端菜单。
- 首屏媒体从分列卡片变为堆叠卡片。
- 产品与能力网格从 3 列收缩为 2，再变为 1。
- 表单字段从成对行收缩为单列。
- 研究行保留其规则分隔的结构，但在较小宽度下将元数据堆叠在标题下方。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 从纯白画布或全宽深绿/海军蓝条带开始；除非截图显示特定的行动号召/表单区域，否则避免使用中灰背景。
2. 使用`button-primary`表示单个最高优先级操作，使用`button-secondary`表示配套操作。
3. 使用`hero-photo-card`或`agent-console-card`时，当页面需要视觉冲击力；避免虚构的仪表盘数据。
4. 对于编辑页，应将`blog-filter-chip`、`button-pill-outline`和`research-table`结合使用，而非采用通用的营销卡片。
5. 保持组件示例在结构上的真实性：使用占位产品框架比虚构产品内容更佳。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- 精确的专有字体文件未打包；在外部实现时，请使用文档中规定的降级方案。
- 本次公开更新未重新生成移动端截图，因此移动端行为基于桌面系统和现有的响应式模式进行记录。
- 部分动态页面会延迟加载内容区块；空白评价占位符被记录为占位骨架表面，而非填充的评价卡片。

## 设计词元原值

```yaml
---
version: alpha
name: Cohere-design-analysis
description: Cohere's 2026 web system is a controlled enterprise AI interface built from stark white editorial space, deep green-black product bands, soft mineral surfaces, rounded media cards, and a distinctive type split between monospaced-feeling display headlines and precise Unica77 UI text.

colors:
  primary: "#17171c"
  cohere-black: "#000000"
  ink: "#212121"
  deep-green: "#003c33"
  dark-navy: "#071829"
  canvas: "#ffffff"
  soft-stone: "#eeece7"
  pale-green: "#edfce9"
  pale-blue: "#f1f5ff"
  hairline: "#d9d9dd"
  border-light: "#e5e7eb"
  card-border: "#f2f2f2"
  muted: "#93939f"
  slate: "#75758a"
  body-muted: "#616161"
  action-blue: "#1863dc"
  focus-blue: "#4c6ee6"
  coral: "#ff7759"
  coral-soft: "#ffad9b"
  form-focus: "#9b60aa"
  on-primary: "#ffffff"
  on-dark: "#ffffff"
  error: "#b30000"

typography:
  hero-display:
    fontFamily: CohereText
    fontSize: 96px
    fontWeight: 400
    lineHeight: 1
    letterSpacing: -1.92px
  product-display:
    fontFamily: CohereText
    fontSize: 72px
    fontWeight: 400
    lineHeight: 1
    letterSpacing: -1.44px
  section-display:
    fontFamily: Unica77 Cohere Web
    fontSize: 60px
    fontWeight: 400
    lineHeight: 1
    letterSpacing: -1.2px
  section-heading:
    fontFamily: Unica77 Cohere Web
    fontSize: 48px
    fontWeight: 400
    lineHeight: 1.2
    letterSpacing: -0.48px
  card-heading:
    fontFamily: Unica77 Cohere Web
    fontSize: 32px
    fontWeight: 400
    lineHeight: 1.2
    letterSpacing: -0.32px
  feature-heading:
    fontFamily: Unica77 Cohere Web
    fontSize: 24px
    fontWeight: 400
    lineHeight: 1.3
    letterSpacing: 0
  body-large:
    fontFamily: Unica77 Cohere Web
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  body:
    fontFamily: Unica77 Cohere Web
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  button:
    fontFamily: Unica77 Cohere Web
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.71
    letterSpacing: 0
  caption:
    fontFamily: Unica77 Cohere Web
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  mono-label:
    fontFamily: CohereMono
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0.28px
  micro:
    fontFamily: Unica77 Cohere Web
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0

rounded:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 22px
  xl: 30px
  pill: 32px
  full: 9999px

spacing:
  xxs: 2px
  xs: 6px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  xxl: 32px
  section: 80px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 12px 24px
  button-secondary:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.xs}"
    padding: 8px 0
  button-pill-outline:
    backgroundColor: transparent
    textColor: "{colors.primary}"
    typography: "{typography.button}"
    rounded: "{rounded.xl}"
    padding: 6px 12px
  announcement-bar:
    backgroundColor: "{colors.cohere-black}"
    textColor: "{colors.on-dark}"
    typography: "{typography.micro}"
    height: 36px
  hero-photo-card:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
  agent-console-card:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.sm}"
    padding: 24px
  trust-logo-strip:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
  capability-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.xs}"
    padding: 24px
  dark-feature-band:
    backgroundColor: "{colors.deep-green}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.lg}"
    padding: 80px
  product-card:
    backgroundColor: "{colors.soft-stone}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sm}"
    padding: 32px
  blog-filter-chip:
    backgroundColor: transparent
    textColor: "{colors.coral}"
    typography: "{typography.card-heading}"
    rounded: "{rounded.sm}"
    padding: 8px 14px
  research-table:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-large}"
  contact-form-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
    padding: 32px
  footer-newsletter:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-dark}"
    typography: "{typography.micro}"
---
```
