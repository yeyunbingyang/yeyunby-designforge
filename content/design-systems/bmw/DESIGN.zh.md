# BMW · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　白底车型信息与实景图分栏排列，用蓝色操作键引导比较和预约。

BMW的官网界面相比其运动风格张扬的兄弟品牌BMW M展现出更为**克制、汽车企业化**的风格。整体氛围轻盈：`{colors.canvas}` (#ffffff) 为底色，`{colors.surface-card}` (#fafafa) 用于承载浅灰色卡片背景，深海军绿 `{colors.surface-dark}` (#1a2129) 仅出现在首屏主视觉区域——每页一个，用于框住主车型渲染图。

字体采用BMW授权的 **BMW Type Next Latin**，提供两种字重：粗体 700（用于展示、按钮与导航），轻体 300（用于正文与次要文本）。这种对比——粗体展示与细体段落并置——构成了编辑风格，传递品牌“欧洲工程”之声。字重 500 故意缺失；字重 400 仅在中性功能场景下用于标题说明与导航链接。

品牌行动色，**宝马企业蓝**（`{colors.primary}` — #1c69d4），在所有主操作按钮中单独使用——按钮为**矩形，0px 圆角**，文字为白色。网站在页面节奏中交替使用蓝色按钮与深海军蓝首屏组合。M三色条纹（`{colors.m-blue-light}` → `{colors.m-blue-dark}` → `{colors.m-red}`）仅出现在赛车场景及M车型徽章/分隔线中——从未出现在企业网站的主要语言内容中。

配置与预订流程在相同系统上叠加了经销商端库存界面——滤镜标签、车型卡片、价格表——但字体和色彩保持一致；仅密度提升。

**关键特性：**
- 浅色 `{colors.canvas}` 为底色；深海军蓝 `{colors.surface-dark}` 仅出现在首屏区块内——页面节奏依赖于对比度。
- 宝马企业蓝（`{colors.primary}` — #1c69d4）作为唯一的主行动色。
- 宝马 Type Next Latin：字重 700 用于显示，字重 300 用于正文，是标志性搭配。
- 按钮为**矩形，0px 圆角**——属于企业风格，与M系列的运动化圆角相区别。
- 车型卡片以 4 列或 5 列网格排列，无细线边框或仅保留极简边框——仅包含白色背景、图片和标题。
- 摄影（模型渲染）置于环境中，无阴影——深度完全来自色块对比。
- M 三色条纹仅出现在 M 模型场景中——不属于企业语言体系。
- 段落节奏在 `{spacing.section}` (80px) 处保持一致，每一大板块均如此。

## 配色

> **中文导读**　先看主色 `#1c69d4`，再对照以下色值在背景、文字和操作中的分工。`primary`（#1c69d4）、`primary-active`（#0653b6）、`primary-disabled`（#d6d6d6）、`ink`（#262626）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#1c69d4` | `主要操作` |
| `primary-active` | `#0653b6` | `主要操作` |
| `primary-disabled` | `#d6d6d6` | `主要操作` |
| `ink` | `#262626` | `文字与图形` |
| `body` | `#3c3c3c` | `正文` |
| `body-strong` | `#1a1a1a` | `正文` |
| `muted` | `#6b6b6b` | `次要信息` |
| `muted-soft` | `#9a9a9a` | `次要信息` |
| `hairline` | `#e6e6e6` | `细边线` |
| `hairline-strong` | `#cccccc` | `细边线` |
| `canvas` | `#ffffff` | `画布` |
| `surface-soft` | `#f7f7f7` | `界面表面` |
| `surface-card` | `#fafafa` | `界面表面` |
| `surface-strong` | `#ebebeb` | `界面表面` |
| `surface-dark` | `#1a2129` | `界面表面` |
| `surface-dark-elevated` | `#262e38` | `界面表面` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-dark-soft` | `#bbbbbb` | `对应背景上的前景色` |
| `m-blue-light` | `#0066b1` | `专用色，参照下文` |
| `m-blue-dark` | `#1c69d4` | `专用色，参照下文` |
| `m-red` | `#e22718` | `专用色，参照下文` |
| `success` | `#22c55e` | `成功` |
| `warning` | `#f59e0b` | `警告` |
| `error` | `#dc2626` | `错误` |

### 品牌与强调色
- **宝马蓝（主色）** (`{colors.primary}` — #1c69d4)：品牌核心行动色。所有主操作按钮、"了解更多" 链接前缀（蓝色文字）、导航链接的激活状态。点击切换至 `{colors.primary-active}` (#0653b6)。
- **M 蓝色浅** (`{colors.m-blue-light}` — #0066b1) + **M 蓝色深** (`{colors.m-blue-dark}` — #1c69d4) + **M 红色** (`{colors.m-red}` — #e22718)：M 三色条纹——仅在企业官网的 M 模型页面和 "M" 标识上出现，绝不作为 CTA 颜色使用。

### 界面底色
- **Canvas** (`{colors.canvas}` — #ffffff)：页面默认底色。
- **Surface Soft** (`{colors.surface-soft}` — #f7f7f7)：浅灰色，用于页脚和子导航栏。
- **Surface Card** (`{colors.surface-card}` — #fafafa)：模型卡片照片区块后方的浅色背景板。
- **Surface Strong** (`{colors.surface-strong}` — #ebebeb)：稍深的灰色，用于板块分隔。
- **Surface Dark** (`{colors.surface-dark}` — #1a2129)：深海军蓝，用于首屏板块和大型深色 CTA。非纯黑色，带有暖调。
- **Surface Dark Elevated** (`{colors.surface-dark-elevated}` — #262e38)：亮度提升一级，用于深色首屏上的嵌套卡片。

### 轻线
- **轻线** (`{colors.hairline}` — #e6e6e6): 1px 分隔线 — 输入框轮廓、配置卡片轮廓、表格分隔线。
- **强轻线** (`{colors.hairline-strong}` — #cccccc): 更明显的 1px 轮廓 — 禁用的次级按钮、强调的表格边框。

### 文字
- **墨线** (`{colors.ink}` — #262626): 所有显示文本和主文本。非纯黑 — 在摄影场景中更柔和。
- **正文** (`{colors.body}` — #3c3c3c): 默认的行文本。
- **强正文** (`{colors.body-strong}` — #1a1a1a): 强调段落和导语文本。
- **弱化** (`{colors.muted}` — #6b6b6b): 页脚链接、面包屑导航、字幕。
- **弱化柔和** (`{colors.muted-soft}` — #9a9a9a): 禁用文本、细小印刷条款。
- **在主色上** (`{colors.on-primary}` — #ffffff): 蓝色按钮上的白色文本。
- **在深色上** (`{colors.on-dark}` — #ffffff): 深色首屏带上的白色文本。
- **在深色上柔和** (`{colors.on-dark-soft}` — #bbbbbb): 在深色带上的次要文本，略微淡化白色。

### 语义色
- **成功** (`{colors.success}` — #22c55e): 确认信息和“可用”指示。
- **警告** (`{colors.warning}` — #f59e0b): 警告提示。
- **错误** (`{colors.error}` — #dc2626): 验证错误。

## 字体排版

> **中文导读**　标题样张使用 `'BMW Type Next Latin', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif`，字号 `64px`，字重 `700`，行高 `1.05`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `'BMW Type Next Latin', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif` | `64px` | `700` | `1.05` | `0` |
| `display-lg` | `'BMW Type Next Latin', sans-serif` | `48px` | `700` | `1.1` | `0` |
| `display-md` | `'BMW Type Next Latin', sans-serif` | `32px` | `700` | `1.15` | `0` |
| `display-sm` | `'BMW Type Next Latin', sans-serif` | `24px` | `700` | `1.25` | `0` |
| `title-lg` | `'BMW Type Next Latin', sans-serif` | `20px` | `700` | `1.3` | `0` |
| `title-md` | `'BMW Type Next Latin', sans-serif` | `18px` | `700` | `1.4` | `0` |
| `title-sm` | `'BMW Type Next Latin', sans-serif` | `16px` | `700` | `1.4` | `0` |
| `body-md` | `'BMW Type Next Latin', sans-serif` | `16px` | `300` | `1.55` | `0` |
| `body-sm` | `'BMW Type Next Latin', sans-serif` | `14px` | `300` | `1.55` | `0` |
| `caption` | `'BMW Type Next Latin', sans-serif` | `12px` | `400` | `1.4` | `0.5px` |
| `label-uppercase` | `'BMW Type Next Latin', sans-serif` | `13px` | `700` | `1.3` | `1.5px` |
| `button` | `'BMW Type Next Latin', sans-serif` | `14px` | `700` | `1.0` | `0.5px` |
| `nav-link` | `'BMW Type Next Latin', sans-serif` | `14px` | `400` | `1.4` | `0.3px` |

### 字体族
系统使用 **BMW Type Next Latin** 两种字重：常规（显示文本 + UI 标签）和 **BMW Type Next Latin Light**（正文 + 次要文本）。降级栈：`system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif`。

显示/正文的区分是功能性的：
- BMW Type Next Latin (700) → 主标题、按钮标签、导航链接
- BMW Type Next Latin Light (300) → 正文、说明性文字
- BMW Type Next Latin (400) → 小字、中性导航链接场景

这三类字体的划分呼应了 BMW M 的设计逻辑——企业品牌与 M 子品牌共享相同的字体基因；仅在字重与尺寸比例上有所区别。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 64px | 700 | 1.05 | 0 | 首屏主视觉标题（"iX3"，车型名） |
| `{typography.display-lg}` | 48px | 700 | 1.1 | 0 | 小节标题 |
| `{typography.display-md}` | 32px | 700 | 1.15 | 0 | 子小节标题 |
| `{typography.display-sm}` | 24px | 700 | 1.25 | 0 | CTA 区域标题 |
| `{typography.title-lg}` | 20px | 700 | 1.3 | 0 | 卡片组标题 |
| `{typography.title-md}` | 18px | 700 | 1.4 | 0 | 车型卡片标题、引言段落 |
| `{typography.title-sm}` | 16px | 700 | 1.4 | 0 | 库存卡片标题、列表标签 |
| `{typography.body-md}` | 16px | 300 (Light) | 1.55 | 0 | 默认正文——BMW Type Next Latin Light |
| `{typography.body-sm}` | 14px | 300 (Light) | 1.55 | 0 | 页脚正文、细小说明文字 |
| `{typography.caption}` | 12px | 400 | 1.4 | 0.5px | 图片说明、元数据 |
| `{typography.label-uppercase}` | 13px | 700 | 1.3 | 1.5px | “了解更多”内联链接、分类标签 |
| `{typography.button}` | 14px | 700 | 1.0 | 0.5px | 普通 CTA 按钮标签 |
| `{typography.nav-link}` | 14px | 400 | 1.4 | 0.3px | 顶部导航菜单项 |

### 排版原则
- **700/300 对比度** 是编辑风格的标志性特征。字重 500 未包含在系统中。
- **无负字距** — BMW Type Next Latin 适用于宽体设计，因此字距保持默认。Apple/Cal.com 风格的收紧在此处会显得品牌不符。
- **大写行内链接** — “了解更多”风格的CTA使用大写并搭配 1.5px 字距。体现“机械精度”的语气。
- **字重 400 仅存在于狭窄范围内** — 仅用于标题和导航链接，两者均为中性功能角色。

### 关于字体替代方案
BMW Type Next Latin 是授权的 BMW 字体。开源替代方案：
- **Inter**（可变字体）—— 在字重 700/300 上匹配度很高。字距保持为 0.0em。
- **Saira Condensed** — 用于获得更紧凑的 BMW Type 风格。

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
| `section` | `80px` |

### 间距系统
- **基础单位：** 8px。
- **代币：** `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 24px · `{spacing.xl}` 32px · `{spacing.xxl}` 48px · `{spacing.section}` 80px。
- **节区内边距：** 每个主要编辑区块为 `{spacing.section}`（80px）。
- **卡片内部边距：** 模型和特性卡片为 `{spacing.lg}`（24px）。

### 网格与容器
- **最大内容宽度：** 约为 1440px，居中对齐。
- **正文内容：** 单列 12 网格。
- **模型卡片网格：** 在桌面端为 4 列或 5 列，在平板端为 2 列，在移动端为 1 列。
- **配置器库存网格：** 3个以上过滤行 + 4个以上车辆卡片，紧凑布局。

### 空白空间设计哲学
宝马的留白策略比宝马M的赛车风感格雷纳迪尔更紧凑——企业侧更侧重实用性。节段节奏为 80px（而非M的 96px）。卡片内边距为 24px（而非M的 32px）。页面更密集，更符合经销商功能需求。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 平面 | 无阴影，无边框 | 正文、顶部导航、底部栏、首屏带区 |
| 软细线 | 1px `{colors.hairline}` 边框 | 配置器选项卡片、表格分隔线 |
| 卡片底色 | `{colors.surface-card}` 背景——无阴影 | 车型卡片照片区域 |
| 摄影式 | 全边框摄影 | 首屏带区、车型渲染图 |

系统从不使用投影阴影。深度完全来自（a）色块对比（浅色画布 vs 深色首屏）和（b）摄影主体与光线。

### 装饰性深度
- **`m-stripe-divider`** — 一个 4px 高的横向三色条带（`{colors.m-blue-light}` → `{colors.m-blue-dark}` → `{colors.m-red}`）。仅在M车型语境、赛车徽章或作为M相关部分的分隔线中出现。不属于主企业流程。
- **摄影式深度** — 全屏车辆摄影（光线 + 主体）承担了原本铬合金装饰的作用。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（2px）、`sm`（4px）、`md`（8px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `2px` |
| `sm` | `4px` |
| `md` | `8px` |
| `lg` | `12px` |
| `pill` | `9999px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 每个按钮、卡片、输入框、配置器芯片——主导的圆角 |
| `{rounded.xs}` | 2px | 非常小的徽章，极为罕见 |
| `{rounded.sm}` | 4px | 小型内联按钮（罕见） |
| `{rounded.md}` | 8px | 仅限移动端的折叠卡片（罕见） |
| `{rounded.lg}` | 12px | 非常罕见——模态/对话框的角落 |
| `{rounded.pill}` | 9999px | 某些场景下的筛选标签（罕见） |
| `{rounded.full}` | 9999px / 50% | 头像，圆形图标按钮 |

圆角层级是二元的：**所有情况均为矩形，仅图标按钮为圆形。** 与苹果或 Cal.com 那种柔和圆角的 SaaS 风格形成明确区别，更接近宝马汽车集团“工程精准”风格的表达。

### 摄影几何
- 首屏摄影采用 16:9 或 21:9 的电影比例，全屏覆盖。
- 模型卡片照片采用 16:10 比例，边缘对齐，`{rounded.none}` 角度。
- 配置器车辆渲染置于白色摄影棚背景上，完整轮廓可见。

## 组件与状态

> **中文导读**　以 `top-nav` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“预约试驾”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `top-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.nav-link} · 高度 64px` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.none} · 内边距 14px 32px · 高度 48px` |
| `button-primary-active` | `背景色 {colors.primary-active} · 文字色 {colors.on-primary} · 圆角 {rounded.none}` |
| `button-primary-disabled` | `背景色 {colors.primary-disabled} · 文字色 {colors.muted} · 圆角 {rounded.none}` |
| `button-secondary` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.none} · 内边距 13px 31px · 高度 48px` |
| `button-secondary-on-dark` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.none} · 内边距 13px 31px` |
| `button-text-link` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.label-uppercase}` |
| `text-link` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.body-md}` |
| `hero-band-dark` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.display-xl} · 内边距 80px` |
| `hero-photo-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-lg} · 内边距 80px` |
| `model-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.title-md} · 圆角 {rounded.none} · 内边距 24px` |
| `model-card-photo` | `背景色 {colors.surface-card} · 圆角 {rounded.none}` |
| `feature-photo-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.title-md} · 圆角 {rounded.none} · 内边距 24px` |
| `spec-cell` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.display-sm} · 圆角 {rounded.none} · 内边距 24px` |
| `inventory-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.title-sm} · 圆角 {rounded.none} · 内边距 16px` |
| `filter-chip` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.caption} · 圆角 {rounded.none} · 内边距 8px 14px` |
| `filter-chip-active` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 圆角 {rounded.none}` |
| `configurator-option-tile` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.none} · 内边距 16px 24px` |
| `configurator-option-tile-selected` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.none} · 内边距 15px 23px` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.none} · 内边距 14px 16px · 高度 48px` |
| `cookie-consent-card` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-sm} · 圆角 {rounded.none} · 内边距 24px` |
| `category-tab` | `背景色 transparent · 文字色 {colors.muted} · 排版 {typography.label-uppercase} · 圆角 {rounded.none}` |
| `category-tab-active` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.label-uppercase} · 圆角 {rounded.none}` |
| `m-stripe-divider` | `背景色 transparent · 圆角 {rounded.none}` |
| `cta-band-photo` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.display-md} · 内边距 80px` |
| `footer` | `背景色 {colors.surface-soft} · 文字色 {colors.body} · 排版 {typography.body-sm} · 内边距 64px` |

### 顶部导航

**`top-nav`** — 一个白色固定在页面顶部的导航栏。高度为 64px，背景为 `{colors.canvas}`。左侧：宝马圆形徽标；中央：主水平菜单（车型、下一代、二手车、经销商、试驾）；右侧：购物车图标、语言选择器、个人资料。菜单项采用 `{typography.nav-link}`（14px / 400 / 0.3px 字距）。

### 按钮

**`button-primary`** — 首屏主操作按钮。背景 `{colors.primary}`（BMW 蓝色 #1c69d4），文字 `{colors.on-primary}`，字体 `{typography.button}`（BMW Type Next Latin 14px / 700 / 0.5px 字距），内边距 14px × 32px，高度 48px，圆角 `{rounded.none}`（0px — 矩形）。按下状态：`button-primary-active` 变为 `{colors.primary-active}`。

**`button-secondary`** — 一个白色按钮，带有细线描边。背景 `{colors.canvas}`，文字 `{colors.ink}`，1px `{colors.hairline-strong}` 边框，边距、高度、圆角与原样一致。

**`button-secondary-on-dark`** — 用于深色首屏带状区域。背景透明，文字 `{colors.on-dark}`，1px `{colors.on-dark}` 边框，保持矩形形状。

**`button-text-link`** — 一个内联的大写字符间距链接。无背景，文字 `{colors.ink}`，字体 `{typography.label-uppercase}`（13px / 700 / 1.5px 字距）。显示为“LEARN MORE”，以一个 `›` 向右箭头结尾。

**`text-link`** — 位于正文中的内联链接。文字 `{colors.ink}`，默认无下划线；根据上下文添加下划线。

### 卡片与容器

**`hero-band-dark`** — 全宽深海军蓝首屏。背景 `{colors.surface-dark}`，文字 `{colors.on-dark}`，垂直内边距 `{spacing.section}`（80px）。居中显示：车型名称用 `{typography.display-xl}`（64px / 700）字体 + 副标题 + 车辆渲染（右对齐或下方）。一个 `{component.button-primary}`（蓝色）或 `{component.button-secondary-on-dark}`。

**`hero-photo-band`** — 一个浅色画布的车型展示带。背景 `{colors.canvas}`，文字 `{colors.ink}`。车辆渲染占据大面积；右侧或下方显示标题 + 两个链接操作按钮 + 副标语。

**`model-card`** — 用于首页上的 4 列或 5 列模型卡片网格中（“BMW iX3”、“BMW iX”、“BMW 5 系列”）。背景 `{colors.canvas}`，圆角 `{rounded.none}`，内边距 `{spacing.lg}`（24px）。内容：顶部为模型渲染图（`{component.model-card-photo}` 在 `{colors.surface-card}` 上），下方为模型名称（`{typography.title-md}`（18px / 700）），一行标语（`{typography.body-sm}`（14px / 300）），以及一个 `{component.button-text-link}`（“了解更多 ›”）。

**`model-card-photo`** — 卡片的图片区域。背景 `{colors.surface-card}`（#fafafa — 浅灰色），圆角 `{rounded.none}`，完整轮廓的车辆渲染图。无内边距 — 图片从边缘到边缘延伸。

**`feature-photo-card`** — 一个功能/生活方式卡片。背景 `{colors.canvas}`，内边距 `{spacing.lg}`。顶部 16:9 图片，下方为 `{typography.title-md}` 标题 + 正文摘要。

**`spec-cell`** — 一个技术参数单元（模型详情页）。透明背景，由细线分隔。数值在上（`{typography.display-sm}` 24px / 700），标签在下（`{typography.label-uppercase}`）。

### 库存与配置工具

**`inventory-card`** — 在经销商库存页面上，每辆车一个卡片。背景 `{colors.canvas}`，内边距 `{spacing.md}`（16px），圆角 `{rounded.none}`。顶部为车辆图片，下方为模型 + 型号名称 + 价格 + “查看”链接。

**`filter-chip`** + **`filter-chip-active`** — 库存筛选标签（型号、年份、价格区间）。未激活：背景 `{colors.canvas}`，1px `{colors.hairline-strong}` 边框，文字 `{colors.ink}`，类型 `{typography.caption}`。激活：背景 `{colors.ink}`，文字 `{colors.on-dark}`。内边距 8px × 14px，圆角 `{rounded.none}`。

**`configurator-option-tile`** + **`configurator-option-tile-selected`** — 配置器选择单元（颜色、轮毂、内饰）。未激活：背景 `{colors.canvas}`，1px 薄边线。已选择：2px `{colors.primary}` 边框。内边距 16px × 24px，圆角 `{rounded.none}`。

### 输入与表单

**`text-input`** — 标准文本输入框。背景 `{colors.canvas}`，文字 `{colors.ink}`，类型 `{typography.body-md}`，圆角 `{rounded.none}`（0px），内边距 14px × 16px，高度 48px，1px 薄边线边框。聚焦时，边框变粗为墨色。

**`cookie-consent-card`** — Cookie 提示栏。背景 `{colors.canvas}`，1px 薄边线，内边距 `{spacing.lg}`（24px），`{typography.body-sm}`（14px / 300 — 法律文本中亮度均匀）。

### 选项卡 / 标签

**`category-tab`** + **`category-tab-active`** — 分类子导航。未激活：透明 + `{colors.muted}` 大写标签。激活：透明 + `{colors.ink}` 大写标签 + 2px 墨色下划线。12px 垂直内边距，无水平圆角。

### 品牌标识

**`m-stripe-divider`** — 一个 4px 高的横向三色条（`{colors.m-blue-light}` → `{colors.m-blue-dark}` → `{colors.m-red}`）。仅在 M 型号场景、赛车徽章或作为 M 相关部分的分隔线中出现。不在企业主流程中出现；在 M 型号详情页和 M Performance 徽章中作为内嵌分隔线使用。

### CTA / 页脚

**`cta-band-photo`** — 一个位于页脚之前的“探索全新 iX3”风格横幅。背景 `{colors.surface-dark}`，搭配全屏车辆照片。标题居中，使用 `{typography.display-md}` 字体（32px / 700 字重），并配一个 `{component.button-secondary-on-dark}`。80px 内边距。

**`footer`** — 页脚的收尾浅灰色部分。背景 `{colors.surface-soft}`（#f7f7f7 — 不为纯白 — 为浅灰色），文字 `{colors.body}`。一个 4 列链接列表：车型 / 服务 / 经销商 / 关于我们。垂直内边距 64px。下方为版权行，使用 `{typography.body-sm}` 字体，`{colors.muted}`。

## 设计建议与禁忌

> **中文导读**　应用到车型目录时，保持“蓝白分栏汽车画册”的视觉层次。用于密集日志前，先复核信息密度与主操作的可见性。

### 做
- 每个页面均使用 `{colors.canvas}`（纯白）；仅在首屏横幅中使用 `{colors.surface-dark}`。
- 主操作按钮搭配 `{colors.primary}`（BMW 蓝色）+ `{colors.on-primary}` 白色文字 + `{rounded.none}` 0px 圆角 —— 公司标准视觉。
- 页面标题使用 BMW Type Next Latin 700，正文使用 Light 300。对比度不可妥协。
- 使用大写且字间距均匀的链接，如“了解更多”作为行内操作按钮。
- 车型卡片照片置于 `{colors.surface-card}`，标题位于其下方 —— 标准 BMW 公司视觉模式。
- 每个板块的节奏保持在 `{spacing.section}`（80px）—— 比 BMW M 的 96px 更紧凑。
- 仅在 M 车型场景和赛车分隔线中保留 M 三色条纹。

### 不做
- 不添加除蓝色以外的品牌色 —— BMW 蓝色是唯一的主行动色。
- 不使用胶囊形或圆角按钮 —— `{rounded.none}`（0px）矩形按钮才是品牌按钮。
- 不将正文字重降至 500 — 系统使用 700 / 400 / 300；500 不存在。
- 不要加粗正文字体 — Light 300 是宝马企业编辑语调。
- 不要在卡片上添加阴影效果 — 深度来自图片与色块对比。
- 不要在两个连续的区块中使用相同的底色模式 — 光 → 深 hero → 光 → 光特征 → 深 CTA → 光 footer 必须轮转。
- 不要将 M 三色条用作 CTA 填充 — 仅用于分隔线或强调色角色。
- 不要在单页中混用语言 — UI 语言必须保持一致。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 768px | 三横线导航；首屏 h1 64→40px；车型卡片网格 1 列以上；配置器筛选标签 2 列以上；页脚 4 列 → 1 列 |
| 平板 | 768–1024px | 顶部导航收窄，二级菜单隐藏于“更多”下；车型卡片 2 列以上；库存 2 列以上 |
| 台式机 | 1024–1440px | 完整顶部导航；车型卡片网格 4 列或 5 列以上；库存 3 列以上；完整配置器界面 |
| 宽屏 | > 1440px | 与台式机相同，内容固定在 1440px；栏间距吸收剩余空间 |

### 触摸目标
- `{component.button-primary}` 最小尺寸 48 × 48px — 超过 WCAG AAA (44 × 44)。
- `{component.text-input}` 高度为 48px。
- 分类标签采用 12px 垂直内边距，有效触控区域 > 44px。

### 压缩策略
- 顶部导航在 768px 以下折叠为汉堡菜单；菜单以全屏弹窗形式展开。
- 首屏主视觉的内部布局缩减为单列。
- 模型卡片网格 4-列/5-列 → 2-列 → 1-列。
- 移动端配置器过滤器芯片行水平滚动。
- M 三色条在所有断点处保持 4px 高度。

### 图片行为
- 模型在每个断点处渲染缩放，同时保留原生宽高比。
- 首屏摄影在移动端可能调整为更垂直的裁剪（艺术方向）。
- 库存车辆照片在移动端可能从 16:9 移动到 4:3。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 聚焦于单一组件。直接引用其 YAML 键名（`{component.model-card}`，`{component.button-primary}`）。
2. 新组件默认使用 `{rounded.none}` (0px)。仅用于圆形图标按钮时使用 `{rounded.full}`。
3. 变体（`-active`、`-disabled`、`-selected`）作为独立条目存在于`components:`区块内。
4. `{token.refs}` 处处可见 — 严禁内联十六进制值。
5. 悬停状态从未被记录。仅记录了默认状态和激活/按下状态。
6. 标题使用 BMW Type Next Latin 700；正文使用 Light 300；三者固定。
7. 将 UI 文本保留在单一语言中——与页面的语言区域一致。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- BMW Type Next Latin 由宝马公司授权，未作为公开的网页字体发布；在 700/300 字重下使用 Inter 作为替代方案。
- 动画与过渡时长（配置器颜色切换、车型卡片悬停揭示）在此范围内不包含。
- 超出 `{component.text-input}` 聚焦范围的表单验证状态未被提取——错误/成功状态需在独立的表单页面中定义。
- 经销商库存子域名在字体和颜色上与主企业网站保持一致；仅 UI 密度提升（过滤器、表格、价格信息）。
- Cookie 同意弹窗可能遮挡部分首屏内容——主首屏带内容可能无法完整显示。
- 该企业网站上 M 三色条纹出现频率较低；完整的赛车运动背景存在于 BMW M 官方网站。

## 设计词元原值

```yaml
---
version: alpha
name: BMW-design-analysis
description: BMW's corporate site — distinct from BMW M's motorsport-bombastic variant, this is a measured and settled corporate-automotive interface. On a light (cream-tinted white) canvas, BMW corporate blue (#1c69d4) carries every primary CTA; dark navy hero bands frame model photography. BMW Type Next Latin sets the entire hierarchy on two weights — heavy 700 display and Light 300 body. Configuration and reservation flows ride a card-based 4-up grid, where each card holds a model render, a name, and a "Learn More" link.

colors:
  primary: "#1c69d4"
  primary-active: "#0653b6"
  primary-disabled: "#d6d6d6"
  ink: "#262626"
  body: "#3c3c3c"
  body-strong: "#1a1a1a"
  muted: "#6b6b6b"
  muted-soft: "#9a9a9a"
  hairline: "#e6e6e6"
  hairline-strong: "#cccccc"
  canvas: "#ffffff"
  surface-soft: "#f7f7f7"
  surface-card: "#fafafa"
  surface-strong: "#ebebeb"
  surface-dark: "#1a2129"
  surface-dark-elevated: "#262e38"
  on-primary: "#ffffff"
  on-dark: "#ffffff"
  on-dark-soft: "#bbbbbb"
  m-blue-light: "#0066b1"
  m-blue-dark: "#1c69d4"
  m-red: "#e22718"
  success: "#22c55e"
  warning: "#f59e0b"
  error: "#dc2626"

typography:
  display-xl:
    fontFamily: "'BMW Type Next Latin', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"
    fontSize: 64px
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: 0
  display-lg:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 48px
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: 0
  display-md:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 32px
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: 0
  display-sm:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: 0
  title-lg:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 20px
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: 0
  title-md:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.4
    letterSpacing: 0
  title-sm:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.4
    letterSpacing: 0
  body-md:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 16px
    fontWeight: 300
    lineHeight: 1.55
    letterSpacing: 0
  body-sm:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 14px
    fontWeight: 300
    lineHeight: 1.55
    letterSpacing: 0
  caption:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0.5px
  label-uppercase:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 13px
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: 1.5px
    textTransform: uppercase
  button:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: 0.5px
  nav-link:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0.3px

rounded:
  none: 0px
  xs: 2px
  sm: 4px
  md: 8px
  lg: 12px
  pill: 9999px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  xxl: 48px
  section: 80px

components:
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.nav-link}"
    height: 64px
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 14px 32px
    height: 48px
  button-primary-active:
    backgroundColor: "{colors.primary-active}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.none}"
  button-primary-disabled:
    backgroundColor: "{colors.primary-disabled}"
    textColor: "{colors.muted}"
    rounded: "{rounded.none}"
  button-secondary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 13px 31px
    height: 48px
  button-secondary-on-dark:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 13px 31px
  button-text-link:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.label-uppercase}"
  text-link:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
  hero-band-dark:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-xl}"
    padding: 80px
  hero-photo-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-lg}"
    padding: 80px
  model-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.title-md}"
    rounded: "{rounded.none}"
    padding: 24px
  model-card-photo:
    backgroundColor: "{colors.surface-card}"
    rounded: "{rounded.none}"
  feature-photo-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.title-md}"
    rounded: "{rounded.none}"
    padding: 24px
  spec-cell:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.display-sm}"
    rounded: "{rounded.none}"
    padding: 24px
  inventory-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.title-sm}"
    rounded: "{rounded.none}"
    padding: 16px
  filter-chip:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    rounded: "{rounded.none}"
    padding: 8px 14px
  filter-chip-active:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.none}"
  configurator-option-tile:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"
    padding: 16px 24px
  configurator-option-tile-selected:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: 15px 23px
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"
    padding: 14px 16px
    height: 48px
  cookie-consent-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"
    padding: 24px
  category-tab:
    backgroundColor: transparent
    textColor: "{colors.muted}"
    typography: "{typography.label-uppercase}"
    rounded: "{rounded.none}"
  category-tab-active:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.label-uppercase}"
    rounded: "{rounded.none}"
  m-stripe-divider:
    backgroundColor: transparent
    rounded: "{rounded.none}"
  cta-band-photo:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-md}"
    padding: 80px
  footer:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
    padding: 64px
---
```
