# Mercury · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　墨紫与浅灰区分总览和明细。币种、金额和审批状态保持一致的阅读顺序。

水银的感觉像是一家私行银行，恰好转型成了软件公司：安静、精准且略带夜色。首屏主视觉沉浸于深墨紫色的夜色（`{colors.night}` — #171721）。标题采用浅薰衣草白（`{colors.on-dark}`），卡片略微提亮一阶（`{colors.night-raised}`），产品图片从黑暗中柔和地浮现。进入产品与定价页面后，整个系统切换到白天：近白色画布（`{colors.canvas}`），深紫墨色文字（`{colors.ink}`），浅薰衣草色的功能卡片（`{colors.lavender}`）。导航栏和页脚在每一页都保持夜色，使每个明亮页面都被深色所包围。

一种颜色贯穿两个世界中的操作：水银靛蓝 (`{colors.primary}` — #5266eb)。它填充导航栏和首屏中“开账户”胶囊按钮、年度定价切换开关，以及计划名称中的品牌强调色。其余所有可点击元素都更柔和：半透明的次级胶囊按钮染有薰衣草灰、淡紫或靛蓝的 10% 染色，均带有 generous 40px 胶囊圆角。整体效果平静而自信，仅有一个饱和按钮，其余部分则轻声细语。

字体是墨水（Mercury）自研的系列：标题使用 arcadiaDisplay，正文使用 arcadia，采用异常轻的可变字重（360 用于正文，420 用于 UI，480 用于标题）。页面上没有任何传统意义上的粗体。标题的视觉存在感来自尺寸和略微增加的字距，而非字重。

**关键特性：**
- 两个原生界面主题：暗色首页（`{colors.night}` / `{colors.night-raised}`）和浅色产品页（`{colors.canvas}` / `{colors.lavender}`），均以夜间导航栏和底部栏为框架。
- 唯一饱和的行动色 `{colors.primary}`，呈现于一个 `{rounded.xl}` 胶囊按钮上。
- 次要操作以半透明胶囊（`{rounded.pill}`）形式呈现，而非轮廓线或灰色按钮。
- 使用自研 arcadia / arcadiaDisplay 字体，字重为轻可变字重（360–480）。
- 卡片采用柔和圆角（`{rounded.md}`），搭配充足的 `{spacing.xxl}` 内边距，无阴影。
- 页面节奏：夜间导航栏 → 暗色或浅色首屏主视觉 → 交替出现的卡片网格 → 居中的引言 → 结尾 CTA → 夜间底部栏。

## 配色

> **中文导读**　先看主色 `#5266eb`，再对照以下色值在背景、文字和操作中的分工。`primary`（#5266eb）、`on-primary`（#ffffff）、`periwinkle`（#9cb4e8）、`canvas`（#fbfcfd）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#5266eb` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `periwinkle` | `#9cb4e8` | `专用色，参照下文` |
| `canvas` | `#fbfcfd` | `画布` |
| `surface` | `#ffffff` | `界面表面` |
| `surface-tint` | `#fbfbff` | `界面表面` |
| `lavender` | `#edecfb` | `专用色，参照下文` |
| `night` | `#171721` | `专用色，参照下文` |
| `night-raised` | `#1e1e2a` | `专用色，参照下文` |
| `ink` | `#28253b` | `文字与图形` |
| `ink-secondary` | `#554e7b` | `文字与图形` |
| `on-dark` | `#ededf3` | `对应背景上的前景色` |
| `fog` | `#c3c3cc` | `专用色，参照下文` |
| `slate` | `#70707d` | `专用色，参照下文` |

> 分析来源页面：首页、定价页以及企业银行产品页。

### 品牌与强调色
- **墨水靛蓝**（`{colors.primary}` — #5266eb）：“开账户”胶囊按钮、年度定价切换开关、品牌强调色用于计划名称（“Plus”、“Pro”），以及浅色世界次要胶囊背后的 10% 色调。
- **主色** (`{colors.on-primary}` — #ffffff): 用于靛蓝色背景上的标签。
- **薰衣草色** (`{colors.periwinkle}` — #9cb4e8): 在深色区域中作为“联系销售”胶囊按钮的填充色，透明度为 20%。

### 界面底色
- **画布色** (`{colors.canvas}` — #fbfcfd): 产品页和定价页的浅色页面背景。
- **界面底色** (`{colors.surface}` — #ffffff): 定价卡片内的层级列，以及邮箱收集字段。
- **界面底色渐变** (`{colors.surface-tint}` — #fbfbff): 定价对比卡片的包装层，比白色略冷。
- **薰衣草色** (`{colors.lavender}` — #edecfb): 在浅色页面上用于功能和产品卡片。
- **夜色** (`{colors.night}` — #171721): 每页的导航栏、首页画布以及页脚。
- **夜色提升** (`{colors.night-raised}` — #1e1e2a): 在深色首页上的功能和亮点卡片。

### 文字
- **墨色** (`{colors.ink}` — #28253b): 浅色页面上的标题和正文。
- **墨色次级** (`{colors.ink-secondary}` — #554e7b): 浅色页面上的描述、副标题和眉线。
- **在深色背景上** (`{colors.on-dark}` — #ededf3): 在夜色背景上用于标题和主文本。
- **雾色** (`{colors.fog}` — #c3c3cc): 在夜色背景上的次级文本、导航眉线，以及浅色页面中accordion行之间的 1px 边线。
- **灰石色** (`{colors.slate}` — #70707d): 深色首页中列表行之间的 1px 分隔线。

## 字体排版

> **中文导读**　标题样张使用 `arcadiaDisplay`，字号 `52px`，字重 `480`，行高 `1.1`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display` | `arcadiaDisplay` | `52px` | `480` | `1.1` | `0` |
| `stat` | `arcadiaDisplay` | `60px` | `480` | `1.1` | `0` |
| `heading-1` | `arcadiaDisplay` | `42px` | `480` | `1.15` | `0.42px` |
| `heading-2` | `arcadiaDisplay` | `28px` | `480` | `1.2` | `0.42px` |
| `lead` | `arcadiaDisplay` | `24px` | `480` | `1.2` | `0.48px` |
| `body-lg` | `arcadia` | `18px` | `360` | `1.35` | `0` |
| `body` | `arcadia` | `16px` | `400` | `1.4` | `0` |
| `ui` | `arcadia` | `16px` | `420` | `1` | `0` |
| `ui-sm` | `arcadia` | `14px` | `420` | `1` | `0.07px` |
| `eyebrow` | `arcadia` | `14px` | `500` | `1` | `0.28px` |
| `legal` | `arcadia` | `12px` | `400` | `1.4` | `0.24px` |

### 字体族
- **arcadiaDisplay**：Mercury 为标题、数据统计和大引文定制的显示字体，字重 480，在卡片尺寸下采用轻微正向字距。
- **arcadia**：与正文内容相匹配的文本字体（360–400），用于 UI 标签和按钮（420），以及小型大写眉饰（500）。

### 层级

| Token | 家族 | 尺寸 | 字重 | 行高 | 字距 | 用途 |
|---|---|---|---|---|---|---|
| `{typography.stat}` | arcadiaDisplay | 60px | 480 | 1.1 | 0 | 大型数据数字（"300K+"） |
| `{typography.display}` | arcadiaDisplay | 52px | 480 | 1.1 | 0 | 首屏标题 |
| `{typography.heading-1}` | arcadiaDisplay | 42px | 480 | 1.15 | 0.42px | 小节标题 |
| `{typography.heading-2}` | arcadiaDisplay | 28px | 480 | 1.2 | 0.42px | 卡片标题、计划名称 |
| `{typography.lead}` | arcadiaDisplay | 24px | 480 | 1.2 | 0.48px | 引言语句、突出引文 |
| `{typography.body-lg}` | arcadia | 18px | 360 | 1.35 | 0 | 卡片描述、开头内容 |
| `{typography.body}` | arcadia | 16px | 400 | 1.4 | 0 | 默认正文内容 |
| `{typography.ui}` | arcadia | 16px | 420 | 1 | 0 | 按钮、导航、输入框 |
| `{typography.ui-sm}` | arcadia | 14px | 420 | 1 | 0.07px | 小型胶囊按钮、折叠面板标签 |
| `{typography.eyebrow}` | arcadia | 14px | 500 | 1 | 0.28px | 大写眉饰（"COMPARE PLANS"） |
| `{typography.legal}` | arcadia | 12px | 400 | 1.4 | 0.24px | 声明、页脚细小文字 |

### 排版原则
- 全处使用轻字重：正文 360，UI 420，标题 480。层级来自大小和颜色。
- 标题在卡片尺寸下采用轻微正字距，而非通常的负字距收紧。
- 大写仅用于小标题。

### 关于字体替代方案
arcadia 和 arcadiaDisplay 为自有字体。Inter（可变字体，用于 350–480）是两者最接近的开源替代方案。保留轻字重，并在显示尺寸下增加约 0.01em 的字距，以匹配 arcadiaDisplay 的开敞效果。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xs`（8px）、`sm`（12px）、`md`（16px）、`lg`（20px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xs` | `8px` |
| `sm` | `12px` |
| `md` | `16px` |
| `lg` | `20px` |
| `xl` | `24px` |
| `xxl` | `32px` |
| `huge` | `40px` |
| `section` | `80px` |
| `section-lg` | `128px` |

### 间距系统
- **基础单位**：8px。
- **配色单元**：`{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 20px · `{spacing.xl}` 24px · `{spacing.xxl}` 32px · `{spacing.huge}` 40px · `{spacing.section}` 80px · `{spacing.section-lg}` 128px。
- 卡片在水平方向内边距 `{spacing.xxl}`，胶囊形按钮在水平方向内边距 20px。每页各部分之间垂直间距为 `{spacing.section}` 至 `{spacing.section-lg}`。

### 网格与容器
- 内容居中于约 1100–1200px 的列中。标题更窄（约 600px），并居中。
- 特性卡片以 2 和 3 列布局呈现。定价卡片是一个 3 列的对比表格，宽约 900px。
- 分栏区域配对一列文本与一个产品原型图。

### 空白空间设计哲学
丰富的垂直空间和居中的标题使每个部分都呈现出宁静、类似画廊的节奏。卡片通过填充色而非边框与画布分离。

### 响应式策略

#### 断点
| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 台式机 | ≥ 1200px | 完整导航栏带下拉胶囊按钮；3列网格；分段内容并列显示 |
| 笔记本 | 1024–1199px | 容器更窄；标题流畅缩放 |
| 平板 | 768–1023px | 网格以 2 列布局；分段区域堆叠 |
| 手机 | < 768px | 导航折叠为菜单；单列卡片；定价表变为堆叠层级 |

#### 触摸目标
胶囊形按钮高为 40px，邮件收集功能为 46px。在触控设备上，将触控区域扩展至 44px。

#### 压缩策略
- 导航下拉胶囊按钮折叠为菜单。"开通账户"胶囊按钮保持可见。
- 卡片网格从 3 列重新排列为 2 列，再变为 1 列。
- 标题尺寸为流体，随视口大小缩放。
- 邮箱收集在窄屏上将输入框堆叠在按钮上方。

#### 图片行为
产品示意图和插画置于圆角卡片（`{rounded.md}`）内或浮于画布上。首页首屏摄影为全屏覆盖，并渐变融入夜色画布。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 — 平面 | 无阴影；由填充色分隔 | 画布、卡片、胶囊按钮 |
| 1 — 轻柔堆叠 | 极浅的层叠阴影（≈2–9% 印墨） | 浅色页面上的定价卡片和产品示意图 |
| 2 — 光晕 | `{colors.night}`上的摄影图片和发光插画 | 首页首屏区域和功能艺术 |

深度几乎完全是明暗对比的：卡片通过颜色的一级变化提升，而非阴影。唯一的阴影是定价卡片和悬浮产品预览下方极细、低透明度的叠加层。

### 装饰性深度
深色首页使用明亮、柔和照明的 3D 图形（发光球体、光迹、指纹图案），在UI边框本身不使用渐变的情况下赋予夜色画布氛围。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（4px）、`sm`（8px）、`md`（12px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `4px` |
| `sm` | `8px` |
| `md` | `12px` |
| `lg` | `16px` |
| `xl` | `32px` |
| `pill` | `40px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 导航栏、页脚、表格列 |
| `{rounded.xs}` | 4px | 小标签、复选框 |
| `{rounded.sm}` | 8px | 图片、小控件、下拉选择 |
| `{rounded.md}` | 12px | 功能卡片、定价卡片、区域 |
| `{rounded.lg}` | 16px | 较大面板和媒体框 |
| `{rounded.xl}` | 32px | 主要“开通账户”胶囊按钮、输入框左侧边缘 |
| `{rounded.pill}` | 40px | 次要按钮和导航胶囊按钮 |
| `{rounded.full}` | 9999px | 圆形图标按钮、切换开关、邮箱收集 |

### 摄影几何
产品截图和插图置于 `{rounded.md}` 或 `{rounded.lg}` 框内。首屏摄影为全屏覆盖。客户Logo以扁平化单色条形式出现。

## 组件与状态

> **中文导读**　以 `nav-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“审核企业预算”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `nav-bar` | `背景色 {colors.night} · 文字色 {colors.on-dark} · 排版 {typography.ui} · 圆角 {rounded.none} · 内边距 16px 32px · 高度 72px` |
| `nav-link` | `文字色 {colors.on-dark} · 排版 {typography.ui} · 圆角 {rounded.pill} · 内边距 0px 20px · 高度 40px` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.ui} · 圆角 {rounded.xl} · 内边距 0px 20px · 高度 40px` |
| `button-glass-dark` | `背景色 rgba(175, 178, 206, 0.2) · 文字色 {colors.on-dark} · 排版 {typography.ui} · 圆角 {rounded.pill} · 内边距 0px 20px · 高度 40px` |
| `button-tint-dark` | `背景色 rgba(156, 180, 232, 0.2) · 文字色 {colors.on-dark} · 排版 {typography.ui} · 圆角 {rounded.pill} · 内边距 0px 20px · 高度 40px` |
| `button-tint-light` | `背景色 rgba(82, 102, 235, 0.1) · 文字色 {colors.ink} · 排版 {typography.ui} · 圆角 {rounded.pill} · 内边距 0px 20px · 高度 40px` |
| `button-outline-light` | `背景色 rgba(112, 115, 147, 0.1) · 文字色 {colors.ink} · 排版 {typography.ui} · 圆角 {rounded.pill} · 内边距 0px 20px · 高度 40px` |
| `button-small` | `背景色 rgba(82, 102, 235, 0.1) · 文字色 {colors.ink} · 排版 {typography.ui-sm} · 圆角 {rounded.pill} · 内边距 0px 16px · 高度 32px` |
| `button-icon-round` | `文字色 {colors.on-dark} · 圆角 {rounded.full}` |
| `text-input` | `文字色 {colors.ink} · 排版 {typography.ui} · 圆角 {rounded.xl} · 内边距 0px 0px 0px 20px · 高度 46px` |
| `email-capture` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.ui} · 圆角 {rounded.full}` |
| `feature-card-dark` | `背景色 {colors.night-raised} · 文字色 {colors.on-dark} · 排版 {typography.heading-2} · 圆角 {rounded.md} · 内边距 {spacing.xxl}` |
| `feature-card-light` | `背景色 {colors.lavender} · 文字色 {colors.ink} · 排版 {typography.heading-2} · 圆角 {rounded.md} · 内边距 {spacing.xxl}` |
| `pricing-card` | `背景色 {colors.surface-tint} · 文字色 {colors.ink} · 排版 {typography.heading-2} · 圆角 {rounded.md}` |
| `pricing-tier-column` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none}` |
| `toggle-switch` | `背景色 {colors.primary} · 文字色 {colors.ink-secondary} · 排版 {typography.ui} · 圆角 {rounded.full}` |
| `accordion-row` | `文字色 {colors.ink} · 排版 {typography.ui-sm} · 圆角 {rounded.none} · 内边距 10px 0px` |
| `eyebrow-label` | `文字色 {colors.ink-secondary} · 排版 {typography.eyebrow} · 圆角 {rounded.none}` |
| `stat-block` | `文字色 {colors.on-dark} · 排版 {typography.stat} · 圆角 {rounded.none}` |
| `quote-block` | `文字色 {colors.ink} · 排版 {typography.lead} · 圆角 {rounded.none}` |
| `logo-strip` | `文字色 {colors.on-dark} · 圆角 {rounded.none}` |
| `site-footer` | `背景色 {colors.night} · 文字色 {colors.on-dark} · 排版 {typography.legal} · 圆角 {rounded.none}` |
| `ex-pricing-tier` | `description Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface. · 背景色 {colors.surface} · 文字色 {colors.ink} · 边框色 {colors.fog} · 圆角 {rounded.md} · 内边距 {spacing.xxl}` |
| `ex-pricing-tier-featured` | `description Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode). · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.md} · 内边距 {spacing.xxl}` |
| `ex-product-selector` | `description What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery). · 背景色 {colors.surface} · 圆角 {rounded.md} · 内边距 {spacing.xl}` |
| `ex-cart-drawer` | `description Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart). · 背景色 {colors.surface} · 圆角 {rounded.md} · 内边距 {spacing.xl} · item-divider {colors.fog}` |
| `ex-app-shell-row` | `description Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.sm} · 内边距 {spacing.xs} {spacing.sm}` |
| `ex-data-table-cell` | `description Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm. · headerBackground {colors.surface} · 表头排版 {typography.eyebrow} · 正文排版 {typography.body} · cellPadding {spacing.sm} {spacing.md} · rowBorder {colors.fog}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside. · 背景色 {colors.surface} · 圆角 {rounded.md} · 内边距 {spacing.xxl}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as feature-card with elevated shadow. · 背景色 {colors.surface} · 圆角 {rounded.md} · 内边距 {spacing.xxl}` |
| `ex-empty-state-card` | `description Empty-state illustration frame. · 背景色 {colors.surface} · 圆角 {rounded.md} · 内边距 {spacing.huge} · 图注排版 {typography.body}` |
| `ex-toast` | `description Toast notification surface — feature-card shape + medium shadow. · 背景色 {colors.surface} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md} · 排版 {typography.body}` |

> 仅记录默认状态。变体以独立的 `components:` 条目存在。

### 导航

**`nav-bar`**：每页均有一个 72px `{colors.night}` 条，内含 16px × 32px 内边距。左侧为品牌标识，中央为下拉 `nav-link` 胶囊按钮，右侧为“登录”加一个 `button-primary`。

**`nav-link`**: 透明 40px 胶囊形 (`{rounded.pill}`, 0 × 20px 内边距) 在 `{colors.on-dark}` `{typography.ui}` 中，带有小型箭头。

### 按钮

**`button-primary`**: 一个 `{colors.primary}` 胶囊形，带有 `{colors.on-primary}` `{typography.ui}` 标签，`{rounded.xl}` 圆角，0 × 20px 内边距和 40px 高度。用于“开立账户”。

**`button-glass-dark`**: 一个半透明的淡薰衣草灰胶囊形 (20% 填充，带有 1px 边框在 36% 处)，包含一个 `{colors.on-dark}` 标签。用于深色首屏（“启动演示”）。

**`button-tint-dark`**: 一个淡薰衣草色胶囊形，透明度为 20%，带有 `{colors.on-dark}` 标签。用于深色区域中的“联系销售”。

**`button-tint-light`**: 一个靛蓝色胶囊形，透明度为 10%，带有 `{colors.ink}` 标签。用于“探索演示”以及浅色页面中的卡片内“开立账户”。

**`button-outline-light`**: 一个灰紫色胶囊形，透明度为 10%，带有 1px 边框在 22% 处，以及一个 `{colors.ink}` 标签。用于浅色首屏中的“联系销售”。

**`button-small`**: `button-tint-light` 的 32px 高版本，在 `{typography.ui-sm}` 中，内边距为 0 × 16px（“展开全部”）。

**`button-icon-round`**: 圆形图标控件 (`{rounded.full}`)，用于播放/暂停和聚光灯卡片中的“+”交互。

### 输入与表单

**`text-input`**: 一个邮箱输入框，文本为 `{typography.ui}`，左侧内边距为 20px，高度为 46px，仅在左侧边缘有 `{rounded.xl}`，因此与旁边按钮融合。

**`email-capture`**: 首屏注册胶囊，一个 `text-input` 与一个 `button-primary` 相连，整体位于一个圆角完整的壳中。

**`toggle-switch`**: 一个 `{colors.primary}` 胶囊形开关，旁边是 `{colors.ink-secondary}` `{typography.ui}` 标签（“年度定价（15% 折）”）。

### 卡片与容器

**`feature-card-dark`**: `{colors.night-raised}` 填充，`{rounded.md}` 圆角，`{spacing.xxl}` 内边距，一个 `{typography.heading-2}` 标题，使用 `{colors.on-dark}` 和 `{colors.fog}` 正文内容。用于首页焦点展示和功能卡片。

**`feature-card-light`**: 在 `{colors.lavender}` 上保持相同形状，带有 `{colors.ink}` 标题和 `{colors.ink-secondary}` `{typography.body-lg}` 描述。用于产品-平台卡片。

**`pricing-card`**: 一个 `{colors.surface-tint}` 包裹容器，具有 `{rounded.md}` 圆角和非常微弱的阴影。内部包含一个首行标题，包含 `eyebrow-label` 和 `toggle-switch`，然后是三个 `pricing-tier-column`。

**`pricing-tier-column`**: 一个白色列，包含计划名称（`{typography.heading-2}`，计划后缀在 `{colors.primary}`），价格，一个 `{colors.ink-secondary}` 描述，一个 `button-tint-light` 或 `button-primary`，以及图标引导的功能列表。

**`accordion-row`**: 一个全宽行，包含前置图标、`{typography.ui-sm}` 标签、尾部箭头，10px 垂直内边距，以及行间 1px `{colors.fog}` 分隔线。用于计划对比和常见问题解答。

### 标志性组件

**`eyebrow-label`**：在浅色页面中使用 `{typography.eyebrow}` 大小的全大写 `{colors.ink-secondary}`，在深色页面中使用 `{colors.fog}`（“对比方案”）。

**`stat-block`**: 一个 `{typography.stat}` 数字，使用 `{colors.on-dark}` 字体，置于一个小的 `{colors.fog}` 副标题上方，排列在首页的一行四格中。

**`quote-block`**: 一个居中的引言，使用 `{typography.lead}` 字体，下方署名使用 `{typography.body}` 字体。

**`logo-strip`**: 夜间画布上一行单色客户品牌标识。

**`site-footer`**：一个 `{colors.night}` 条带，包含多列链接列表，列表在 `{colors.fog}` 中显示，列标题在 `{colors.on-dark}` 中，下方是一段长的 `{typography.legal}` 声明。

### 示例（示意性）

> 自动推导的套件镜像演示界面 (`scripts/derive-examples-block.mjs`)。每个 `ex-*` 条目引用品牌原生组件，以便下游使用者 (`/preview-design`, `/generate-kit`) 一致地重新包装相同的 10 界面。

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

> **中文导读**　应用到企业银行时，保持“墨紫与浅灰金融分层”的视觉层次。用于儿童游戏前，先复核信息密度与主操作的可见性。

### 做
- 使用 `{colors.primary}` 作为视图中最关键的操作，通常为“开通账户”。
- 将次要操作设计为半透明胶囊按钮 (`{rounded.pill}`)：深灰紫色或薰衣草色在深色背景上，靛蓝色或灰紫色在浅色背景上。
- 用 `{colors.night}` 导航栏和页脚框住浅色页面。
- 保持字体轻盈：`{typography.body-lg}` 为 360，UI 字体为 420，标题为 480。
- 用填充 (`{colors.lavender}`, `{colors.night-raised}`) 而非边框或厚重阴影来区分卡片与画布。
- 居中段落标题，并为每个段落提供 `{spacing.section}` 或以上垂直空间。

### 不做
- 一个组内不要使用超过一个实心 `{colors.primary}` 按钮。其余全部保持半透明。
- 不要使用粗体加粗的文本。品牌字体从未超过 500。
- 不要使用带有硬边框的按钮或方形角的交互操作。
- 不要在夜间界面使用浅色文字 (`{colors.ink}`)，或在浅色画布上使用 `{colors.on-dark}`。
- 不要添加强烈的投影阴影。层级是通过明暗变化实现的。
- 不要在 Chrome 中引入状态绿色或橙色。这些颜色属于产品原型，不属于界面设计。

## 设计词元原值

```yaml
---
version: alpha
name: Mercury Analysis
description: An analysis of Mercury's design language — a fintech system that moves between a deep ink-violet night world on the homepage and a pale, near-white light world on its product and pricing pages, held together by one confident indigo action pill, soft translucent secondary pills, gently rounded cards and a quiet custom sans set at unusually light weights.

colors:
  primary: "#5266eb"
  on-primary: "#ffffff"
  periwinkle: "#9cb4e8"
  canvas: "#fbfcfd"
  surface: "#ffffff"
  surface-tint: "#fbfbff"
  lavender: "#edecfb"
  night: "#171721"
  night-raised: "#1e1e2a"
  ink: "#28253b"
  ink-secondary: "#554e7b"
  on-dark: "#ededf3"
  fog: "#c3c3cc"
  slate: "#70707d"

typography:
  display:
    fontFamily: arcadiaDisplay
    fontSize: 52px
    fontWeight: 480
    lineHeight: 1.1
    letterSpacing: 0
  stat:
    fontFamily: arcadiaDisplay
    fontSize: 60px
    fontWeight: 480
    lineHeight: 1.1
    letterSpacing: 0
  heading-1:
    fontFamily: arcadiaDisplay
    fontSize: 42px
    fontWeight: 480
    lineHeight: 1.15
    letterSpacing: 0.42px
  heading-2:
    fontFamily: arcadiaDisplay
    fontSize: 28px
    fontWeight: 480
    lineHeight: 1.2
    letterSpacing: 0.42px
  lead:
    fontFamily: arcadiaDisplay
    fontSize: 24px
    fontWeight: 480
    lineHeight: 1.2
    letterSpacing: 0.48px
  body-lg:
    fontFamily: arcadia
    fontSize: 18px
    fontWeight: 360
    lineHeight: 1.35
    letterSpacing: 0
  body:
    fontFamily: arcadia
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  ui:
    fontFamily: arcadia
    fontSize: 16px
    fontWeight: 420
    lineHeight: 1
    letterSpacing: 0
  ui-sm:
    fontFamily: arcadia
    fontSize: 14px
    fontWeight: 420
    lineHeight: 1
    letterSpacing: 0.07px
  eyebrow:
    fontFamily: arcadia
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1
    letterSpacing: 0.28px
  legal:
    fontFamily: arcadia
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0.24px

rounded:
  none: 0px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 32px
  pill: 40px
  full: 9999px

spacing:
  xs: 8px
  sm: 12px
  md: 16px
  lg: 20px
  xl: 24px
  xxl: 32px
  huge: 40px
  section: 80px
  section-lg: 128px

components:
  # ─── Brand-native components (extracted) ───
  nav-bar:
    backgroundColor: "{colors.night}"
    textColor: "{colors.on-dark}"
    typography: "{typography.ui}"
    rounded: "{rounded.none}"
    padding: "16px 32px"
    height: 72px

  nav-link:
    textColor: "{colors.on-dark}"
    typography: "{typography.ui}"
    rounded: "{rounded.pill}"
    padding: "0px 20px"
    height: 40px

  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.ui}"
    rounded: "{rounded.xl}"
    padding: "0px 20px"
    height: 40px

  button-glass-dark:
    backgroundColor: "rgba(175, 178, 206, 0.2)"
    textColor: "{colors.on-dark}"
    typography: "{typography.ui}"
    rounded: "{rounded.pill}"
    padding: "0px 20px"
    height: 40px

  button-tint-dark:
    backgroundColor: "rgba(156, 180, 232, 0.2)"
    textColor: "{colors.on-dark}"
    typography: "{typography.ui}"
    rounded: "{rounded.pill}"
    padding: "0px 20px"
    height: 40px

  button-tint-light:
    backgroundColor: "rgba(82, 102, 235, 0.1)"
    textColor: "{colors.ink}"
    typography: "{typography.ui}"
    rounded: "{rounded.pill}"
    padding: "0px 20px"
    height: 40px

  button-outline-light:
    backgroundColor: "rgba(112, 115, 147, 0.1)"
    textColor: "{colors.ink}"
    typography: "{typography.ui}"
    rounded: "{rounded.pill}"
    padding: "0px 20px"
    height: 40px

  button-small:
    backgroundColor: "rgba(82, 102, 235, 0.1)"
    textColor: "{colors.ink}"
    typography: "{typography.ui-sm}"
    rounded: "{rounded.pill}"
    padding: "0px 16px"
    height: 32px

  button-icon-round:
    textColor: "{colors.on-dark}"
    rounded: "{rounded.full}"

  text-input:
    textColor: "{colors.ink}"
    typography: "{typography.ui}"
    rounded: "{rounded.xl}"
    padding: "0px 0px 0px 20px"
    height: 46px

  email-capture:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.ui}"
    rounded: "{rounded.full}"

  feature-card-dark:
    backgroundColor: "{colors.night-raised}"
    textColor: "{colors.on-dark}"
    typography: "{typography.heading-2}"
    rounded: "{rounded.md}"
    padding: "{spacing.xxl}"

  feature-card-light:
    backgroundColor: "{colors.lavender}"
    textColor: "{colors.ink}"
    typography: "{typography.heading-2}"
    rounded: "{rounded.md}"
    padding: "{spacing.xxl}"

  pricing-card:
    backgroundColor: "{colors.surface-tint}"
    textColor: "{colors.ink}"
    typography: "{typography.heading-2}"
    rounded: "{rounded.md}"

  pricing-tier-column:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"

  toggle-switch:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.ink-secondary}"
    typography: "{typography.ui}"
    rounded: "{rounded.full}"

  accordion-row:
    textColor: "{colors.ink}"
    typography: "{typography.ui-sm}"
    rounded: "{rounded.none}"
    padding: "10px 0px"

  eyebrow-label:
    textColor: "{colors.ink-secondary}"
    typography: "{typography.eyebrow}"
    rounded: "{rounded.none}"

  stat-block:
    textColor: "{colors.on-dark}"
    typography: "{typography.stat}"
    rounded: "{rounded.none}"

  quote-block:
    textColor: "{colors.ink}"
    typography: "{typography.lead}"
    rounded: "{rounded.none}"

  logo-strip:
    textColor: "{colors.on-dark}"
    rounded: "{rounded.none}"

  site-footer:
    backgroundColor: "{colors.night}"
    textColor: "{colors.on-dark}"
    typography: "{typography.legal}"
    rounded: "{rounded.none}"

  # ─── Examples (illustrative, kit-mirror) ───

  ex-pricing-tier:
    description: "Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface."
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    borderColor: "{colors.fog}"
    rounded: "{rounded.md}"
    padding: "{spacing.xxl}"
  ex-pricing-tier-featured:
    description: "Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode)."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
    padding: "{spacing.xxl}"
  ex-product-selector:
    description: "What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery)."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
  ex-cart-drawer:
    description: "Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart)."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
    item-divider: "{colors.fog}"
  ex-app-shell-row:
    description: "Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator."
    backgroundColor: "{colors.canvas}"
    activeIndicator: "{colors.primary}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xs} {spacing.sm}"
  ex-data-table-cell:
    description: "Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm."
    headerBackground: "{colors.surface}"
    headerTypography: "{typography.eyebrow}"
    bodyTypography: "{typography.body}"
    cellPadding: "{spacing.sm} {spacing.md}"
    rowBorder: "{colors.fog}"
  ex-auth-form-card:
    description: "Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.md}"
    padding: "{spacing.xxl}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as feature-card with elevated shadow."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.md}"
    padding: "{spacing.xxl}"
  ex-empty-state-card:
    description: "Empty-state illustration frame."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.md}"
    padding: "{spacing.huge}"
    captionTypography: "{typography.body}"
  ex-toast:
    description: "Toast notification surface — feature-card shape + medium shadow."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm} {spacing.md}"
    typography: "{typography.body}"

---
```
