# Ferrari · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　暗色大幅照片与赛车红短线并置。斜向构图强调速度，计时数字保持稳定宽度。

法拉利官网的视觉风格更接近电影化杂志专题 —— 比典型的汽车 OEM 网站更像高端杂志的版面。页面底色为 **近黑色**（`{colors.canvas}` — #181818），显示文字为纯白色；白色画布条带仅在特定编辑场景中出现（如二手车列表、价格表、经销商界面）。单一品牌主色调为 **Rosso Corsa**（`{colors.primary}` — #da291c），即标志性的法拉利赛车红，仅用于主要 CTA 按钮、Cavallino 标记以及 Formula 1 赛事位置高亮。

字体统一使用 **FerrariSans** 作为唯一的无衬线字体族，字重适中 —— 标题 500，正文 400。CTA 文字以大写呈现，字间距 generous（1.1-1.4px）。品牌从未使用加粗的标题文字。

品牌最鲜明的视觉特征是 **全屏延展的电影感主视觉照片** —— 首屏图像展示汽车摄影、车型细节或赛道侧的涂装，不出现任何干扰性元素。标题悬浮在照片底部或紧贴其下方设置为窄带。行间距遵循明确的 8px 间距 token 级别：`xxxs` 4 / `xxs` 8 / `xs` 16 / `sm` 24 / `md` 32 / `lg` 48 / `xl` 64 / `xxl` 96 / `super` 128。

**关键特性：**
- 单一强调色：`{colors.primary}`（Rosso Corsa #da291c），用于主操作按钮、Cavallino、F1排位亮点。使用极少。
- 近黑色画布（#181818）——从未为纯黑色。仅在编辑内容场景中使用白色画布带。
- 单一无衬线字体族：FerrariSans，适用于所有文本角色。
- 显示字重保持为 500 —— 从未使用粗体。
- CTA标签以大写形式呈现，字距为 1.4px。
- 所有CTA、卡片和带状元素均采用锐利的`{rounded.none}`（0px）圆角——体现豪华汽车的精准度。
- 全屏沉浸式电影级主视觉摄影构成页面边框。
- 明确的 8px 间距 token 级别，包含命名层级（xxxs 至 super）。
- 细线+摄影纵深效果——无阴影层级。

## 配色

> **中文导读**　先看主色 `#da291c`，再对照以下色值在背景、文字和操作中的分工。`primary`（#da291c）、`primary-active`（#b01e0a）、`primary-hover`（#9d2211）、`ink`（#ffffff）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#da291c` | `主要操作` |
| `primary-active` | `#b01e0a` | `主要操作` |
| `primary-hover` | `#9d2211` | `主要操作` |
| `ink` | `#ffffff` | `文字与图形` |
| `body` | `#969696` | `正文` |
| `body-strong` | `#ffffff` | `正文` |
| `body-on-light` | `#181818` | `正文` |
| `muted` | `#666666` | `次要信息` |
| `muted-soft` | `#8f8f8f` | `次要信息` |
| `hairline` | `#303030` | `细边线` |
| `hairline-on-light` | `#d2d2d2` | `细边线` |
| `hairline-soft` | `#ebebeb` | `细边线` |
| `canvas` | `#181818` | `画布` |
| `canvas-elevated` | `#303030` | `画布` |
| `canvas-light` | `#ffffff` | `画布` |
| `surface-card` | `#303030` | `界面表面` |
| `surface-soft-light` | `#f7f7f7` | `界面表面` |
| `surface-strong-light` | `#ebebeb` | `界面表面` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-light` | `#181818` | `对应背景上的前景色` |
| `accent-yellow-hypersail` | `#fff200` | `强调` |
| `accent-yellow` | `#f6e500` | `强调` |
| `semantic-info` | `#4c98b9` | `语义状态` |
| `semantic-success` | `#03904a` | `语义状态` |
| `semantic-warning` | `#f13a2c` | `语义状态` |

### 品牌与强调色
- **Rosso Corsa**（`{colors.primary}` — #da291c）：标志性法拉利赛车红。主操作按钮填充色、Cavallino标志、F1车手排位亮点。使用极少。
- **Rosso Corsa Active**（`{colors.primary-active}` — #b01e0a）：按下状态。
- **Rosso Corsa Hover-darker**（`{colors.primary-hover}` — #9d2211）：为完整性记录；根据无悬停政策，此状态未在预览HTML中使用。
- **Hypersail Yellow**（`{colors.accent-yellow-hypersail}` — #fff200）+ **Yellow**（`{colors.accent-yellow}` — #f6e500）：专用于Hypersail帆船项目及全球焦点环颜色的次品牌强调色。不属于主汽车色彩体系。

### 界面底色
- **画布** (`{colors.canvas}` — #181818): 深黑色页面底色 — 从不为纯黑，略带暖调。
- **抬升画布** (`{colors.canvas-elevated}` — #303030): 卡片和面板置于深色画布上。
- **浅色画布** (`{colors.canvas-light}` — #ffffff): 白色编辑带（预售列表、价格信息）。
- **表面卡片** (`{colors.surface-card}` — #303030): 与抬升画布相同 — 驱动卡片、车身照片板。
- **柔和浅色表面** (`{colors.surface-soft-light}` — #f7f7f7): 浅色编辑带交替显示。
- **强烈浅色表面** (`{colors.surface-strong-light}` — #ebebeb): 浅色画布分隔线、徽章。

### 轻线
- **细线** (`{colors.hairline}` — #303030): 深色背景上的 1px 分隔线 — 六进制码与 `{colors.canvas-elevated}` 相同。
- **细线在浅色背景上** (`{colors.hairline-on-light}` — #d2d2d2): 在浅色带上的 1px 分隔线。
- **柔和细线** (`{colors.hairline-soft}` — #ebebeb): 更浅的分隔线。

### 文字
- **墨色** (`{colors.ink}` — #ffffff): 深色背景上的显示文本和正文强调。
- **正文** (`{colors.body}` — #969696): 深色背景上的默认运行文本。
- **Body Strong** (`{colors.body-strong}` — #ffffff): 与 Ink 相同。
- **正文在浅色背景上** (`{colors.body-on-light}` — #181818): 浅色带上的默认文本。
- **中性色** (`{colors.muted}` — #666666): 深色背景上的副标题、图注。
- **柔和中性色** (`{colors.muted-soft}` — #8f8f8f): 禁用链接文本。
- **主色背景上** (`{colors.on-primary}` — #ffffff): 白色文本在 Rosso Corsa 色上。

### 语义色
- **信息色** (`{colors.semantic-info}` — #4c98b9): 信息徽章、提示背景。
- **成功** (`{colors.semantic-success}` — #03904a): 确认。
- **警告** (`{colors.semantic-warning}` — #f13a2c): 验证警告。

## 字体排版

> **中文导读**　标题样张使用 `'FerrariSans', -apple-system, system-ui, sans-serif`，字号 `80px`，字重 `500`，行高 `1.05`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-mega` | `'FerrariSans', -apple-system, system-ui, sans-serif` | `80px` | `500` | `1.05` | `-1.6px` |
| `display-xl` | `'FerrariSans', sans-serif` | `56px` | `500` | `1.1` | `-1.12px` |
| `display-lg` | `'FerrariSans', sans-serif` | `36px` | `500` | `1.2` | `-0.36px` |
| `display-md` | `'FerrariSans', sans-serif` | `26px` | `500` | `1.5` | `0.195px` |
| `title-md` | `'FerrariSans', sans-serif` | `18px` | `700` | `1.2` | `0` |
| `title-sm` | `'FerrariSans', sans-serif` | `16px` | `500` | `1.4` | `0.08px` |
| `body-md` | `'FerrariSans', sans-serif` | `14px` | `400` | `1.5` | `0` |
| `body-sm` | `'FerrariSans', sans-serif` | `13px` | `400` | `1.5` | `0` |
| `caption` | `'FerrariSans', sans-serif` | `12px` | `400` | `1.4` | `0` |
| `caption-uppercase` | `'FerrariSans', sans-serif` | `11px` | `600` | `1.4` | `1.1px` |
| `button` | `'FerrariSans', sans-serif` | `14px` | `700` | `1.0` | `1.4px` |
| `nav-link` | `'FerrariSans', sans-serif` | `13px` | `600` | `1.4` | `0.65px` |
| `number-display` | `'FerrariSans', sans-serif` | `80px` | `700` | `1.0` | `-1.6px` |

### 字体族
**FerrariSans** 是覆盖所有文本角色的授权单 sans 字体族。备用字体：`-apple-system, system-ui, sans-serif`。无正文/显示字体分离。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-mega}` | 80px | 500 | 1.05 | -1.6px | 首屏主视觉 h1 |
| `{typography.display-xl}` | 56px | 500 | 1.1 | -1.12px | 次级主视觉 |
| `{typography.display-lg}` | 36px | 500 | 1.2 | -0.36px | 小节标题、车标带 |
| `{typography.display-md}` | 26px | 500 | 1.5 | 0.195px | 子小节标题 |
| `{typography.title-md}` | 18px | 700 | 1.2 | 0 | 组件标题 |
| `{typography.title-sm}` | 16px | 500 | 1.4 | 0.08px | 列表标签 |
| `{typography.body-md}` | 14px | 400 | 1.5 | 0 | 默认正文 |
| `{typography.body-sm}` | 13px | 400 | 1.5 | 0 | 页脚正文 |
| `{typography.caption}` | 12px | 400 | 1.4 | 0 | 图片说明 |
| `{typography.caption-uppercase}` | 11px | 600 | 1.4 | 1.1px | 小节标签、徽章 |
| `{typography.button}` | 14px | 700 | 1.0 | 1.4px（大写）| CTA 胶囊标签 |
| `{typography.nav-link}` | 13px | 600 | 1.4 | 0.65px（大写）| 顶部导航菜单项 |
| `{typography.number-display}` | 80px | 700 | 1.0 | -1.6px | 赛车排名高亮、规格值 |

### 排版原则
- **显示字重保持为 500。** 新闻编辑的自信，而非夸张。电影级摄影承担了视觉的重担——字体无需竞争。
- **CTA标签为大写，字距为 1.4px。** 带有奢侈品精准感。
- **导航标签为大写，字距为 0.65px。** 与CTA语气保持一致。
- **仅在显示文本上采用负字距。** 显示尺寸为 -0.36px 到 -1.6px；正文保持为 0。

### 关于字体替代方案
FerrariSans已获授权。开源替代方案：**Inter** 字重为 500，字距为 -1%，或 **Söhne** 以获得更接近人文风格的比例。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxxs`（4px）、`xxs`（8px）、`xs`（16px）、`sm`（24px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxxs` | `4px` |
| `xxs` | `8px` |
| `xs` | `16px` |
| `sm` | `24px` |
| `md` | `32px` |
| `lg` | `48px` |
| `xl` | `64px` |
| `xxl` | `96px` |
| `super` | `128px` |

### 间距系统
- **基线单位：** 4px。
- **令牌：** `{spacing.xxxs}` 4px · `{spacing.xxs}` 8px · `{spacing.xs}` 16px · `{spacing.sm}` 24px · `{spacing.md}` 32px · `{spacing.lg}` 48px · `{spacing.xl}` 64px · `{spacing.xxl}` 96px · `{spacing.super}` 128px。
- **节段内边距：** 主要区块为 `{spacing.xxl}`（96px）；首屏区块深度保留为 `{spacing.super}`（128px）。

### 网格与容器
- 最大内容宽度：在新闻区块约为 ~1280px。首屏摄影采用全屏覆盖。
- 编辑正文：12 列网格。
- 特性卡片网格：在桌面端首屏分屏为 2 列以上，利益点网格为 3 列以上，二手商品列表卡片为 4 列以上。
- 页脚：桌面端为 5 列。

### 空白空间设计哲学
丰富的编辑节奏。电影感的主视觉摄影占据充足的视口空间；正文部分则采用更紧凑的编辑布局排列。画布色系的编辑带（预购、价格）密度高于深色电影带。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

系统采用 **摄影纵深 + 明暗阶差** 的层级效果。除了一处单个柔和的小型 `{shadow.small}` 被记录在提取的令牌中外，不使用阴影效果。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 平面（画布） | `{colors.canvas}` (#181818) | 正文带、页脚 |
| 卡片 | `{colors.canvas-elevated}` (#303030) | 驾驶员卡片、车体标识板 |
| 浅色带 | `{colors.canvas-light}` (#ffffff) | 预购列表、价格信息 |
| 裁边线 | 1px `{colors.hairline}` 或 `{colors.hairline-on-light}` | 卡片轮廓、分隔线 |
| 柔性阴影 | `0 4px 8px rgba(0,0,0,0.1)` | 悬停卡片（单层阴影） |
| 摄影风格 | 全屏电影影像 | 主视觉带、车体照片 |

### 装饰性深度
- **全屏电影摄影** 是品牌的主视觉纵深处理方式。
- **品牌红色渐变** (`linear-gradient(180deg, #a00c01, #da291c 64%)`)：在强调色带和主操作按钮悬停状态中使用 Rosso Corsa 渐变。
- **深灰色渐变** (`linear-gradient(180deg, #3c3c3c, #030303 64%)`)：用于板块过渡处的氛围性暗化处理。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（2px）、`sm`（4px）、`md`（6px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `2px` |
| `sm` | `4px` |
| `md` | `6px` |
| `lg` | `8px` |
| `xl` | `12px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 所有 CTA、卡片、带状区域 — 主要圆角 |
| `{rounded.xs}` | 2px | 紧凑徽章（罕见） |
| `{rounded.sm}` | 4px | 表单输入项 |
| `{rounded.md}` | 6px | 紧凑卡片（罕见） |
| `{rounded.lg}` | 8px | 仅移动端收起卡片 |
| `{rounded.xl}` | 12px | 模态框/对话框的角落（罕见） |
| `{rounded.full}` | 9999px | 头像板、徽章胶囊形 |

圆角术语默认为**锐利**。锐利 0px 角是品牌按钮的形状——永远不使用圆润的胶囊形。胶囊形几何仅用于徽章标签。

## 组件与状态

> **中文导读**　以 `top-nav-on-dark` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“赛道分段计时”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `top-nav-on-dark` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.nav-link} · 高度 64px` |
| `top-nav-on-light` | `背景色 {colors.canvas-light} · 文字色 {colors.body-on-light} · 排版 {typography.nav-link} · 高度 64px` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.none} · 内边距 14px 32px · 高度 48px` |
| `button-primary-active` | `背景色 {colors.primary-active} · 文字色 {colors.on-primary} · 圆角 {rounded.none}` |
| `button-outline-on-dark` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.none} · 内边距 13px 31px · 高度 48px` |
| `button-outline-on-light` | `背景色 transparent · 文字色 {colors.body-on-light} · 排版 {typography.button} · 圆角 {rounded.none} · 内边距 13px 31px · 高度 48px` |
| `button-tertiary-text` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button}` |
| `hero-band-cinema` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-mega} · 内边距 0` |
| `hero-band-light` | `背景色 {colors.canvas-light} · 文字色 {colors.body-on-light} · 排版 {typography.display-xl} · 内边距 96px` |
| `feature-card-photo` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.title-md} · 圆角 {rounded.none} · 内边距 0` |
| `feature-card-light` | `背景色 {colors.canvas-light} · 文字色 {colors.body-on-light} · 排版 {typography.title-md} · 圆角 {rounded.none} · 内边距 32px` |
| `livery-band` | `背景色 {colors.primary} · 文字色 {colors.ink} · 排版 {typography.display-lg} · 内边距 96px` |
| `preowned-listing-card` | `背景色 {colors.canvas-light} · 文字色 {colors.body-on-light} · 排版 {typography.body-md} · 圆角 {rounded.none} · 内边距 24px` |
| `spec-cell` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.number-display} · 内边距 24px 0` |
| `race-position-cell` | `背景色 transparent · 文字色 {colors.primary} · 排版 {typography.number-display}` |
| `race-calendar-row` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.body-md} · 内边距 16px 0` |
| `driver-card` | `背景色 {colors.canvas-elevated} · 文字色 {colors.ink} · 排版 {typography.title-md} · 圆角 {rounded.none} · 内边距 24px` |
| `text-input-on-dark` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 14px 16px · 高度 48px` |
| `text-input-on-light` | `背景色 {colors.canvas-light} · 文字色 {colors.body-on-light} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 14px 16px · 高度 48px` |
| `badge-pill` | `背景色 {colors.canvas-elevated} · 文字色 {colors.ink} · 排版 {typography.caption-uppercase} · 圆角 {rounded.full} · 内边距 4px 12px` |
| `cta-band-dark` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-lg} · 内边距 96px` |
| `newsletter-input-band` | `背景色 {colors.canvas-elevated} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 32px` |
| `footer-dark` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-sm} · 内边距 64px 48px` |
| `footer-link` | `背景色 transparent · 文字色 {colors.body} · 排版 {typography.body-sm}` |

### 顶部导航

**`top-nav-on-dark`** — 深色首屏页面默认顶部导航。背景 `{colors.canvas}`，文字 `{colors.ink}`，高度 64px。布局：左侧为Cavallino标志，右侧为主水平菜单（车型 / F1 / 生活方式 / 车主 / 二手车），语言选择器+工具栏。菜单项文字采用大写，字距为 0.65px。

**`top-nav-on-light`** — 用于图文轻带的白色画布变体。

### 按钮

**`button-primary`** — 标志性的Rosso Corsa主操作按钮。背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体类型 `{typography.button}`（14px / 700 / 1.4px 字距，大写），内边距 14px × 32px，高度 48px，**圆角 `{rounded.none}`（0px — 锐利角）**。

**`button-primary-active`** — 点击状态。背景 `{colors.primary-active}`。

**`button-outline-on-dark`** — 透明背景，带有 1px 白色边框。背景透明，文字 `{colors.ink}`，1px 白色边框，保持锐利 0px 圆角。

**`button-outline-on-light`** — 透明背景，轻带部分带有 1px 墨色边框。

**`button-tertiary-text`** — 行内文本链接，大写字距。

### 首屏带状区域

**`hero-band-cinema`** — 全屏电影感照片。背景 `{colors.canvas}` 在下方，但照片填充视口。标题悬浮在照片底部或紧贴于其下方，在 `{typography.display-mega}`（80px / 500 / -1.6px）中显示。一个主操作按钮 + 一个轮廓按钮。零内边距——照片从边缘到边缘完全填充。

**`hero-band-light`** — 用于编辑类模块的白底变体。背景 `{colors.canvas-light}`，文字 `{colors.body-on-light}`，内边距 96px。

### 卡片

**`feature-card-photo`** — 以图片为主的卡片。背景 `{colors.canvas}`，文字 `{colors.ink}`，圆角 `{rounded.none}`。图片填充顶部边缘到边缘；标题 + 正文位于下方，采用紧凑的字体。

**`feature-card-light`** — 白底变体。背景 `{colors.canvas-light}`，文字 `{colors.body-on-light}`，圆角 `{rounded.none}`，内边距 32px。

**`driver-card`** — F1车手肖像卡片。背景 `{colors.canvas-elevated}`，文字 `{colors.ink}`，圆角 `{rounded.none}`，内边距 24px。布局：车手肖像 + 姓名 + 赛车号码 + 车队徽章。

### 编辑类界面

**`livery-band`** — 一个全宽的 Rosso Corsa 强调带。背景 `{colors.primary}`，文字 `{colors.ink}`，字体 `{typography.display-lg}`，96px 内边距。用于在深色编辑类模块之间突出显示车体标识。

**`preowned-listing-card`** — 用于二手车列表网格中。背景 `{colors.canvas-light}`，文字 `{colors.body-on-light}`，圆角 `{rounded.none}`，内边距 24px。布局：车照在顶部 + 车型名称 + 年份/里程 + 价格。

### 规格与赛事界面

**`spec-cell`** — 技术规格提示。透明背景，数值在 `{typography.number-display}`（80px / 700 / -1.6px 白色），标签在下方使用 `{typography.caption-uppercase}`。

**`race-position-cell`** — F1车手完赛名次。相同数字显示结构，文字使用 `{colors.primary}` Rosso Corsa 以体现品牌赛车身份。

**`race-calendar-row`** — F1赛程日历中用发丝线分割的行。布局：日期列在左，赛事名称+赛道在中，成绩列在右。

### 表单与标签

**`text-input-on-dark`** — 背景 `{colors.canvas}`，文字 `{colors.ink}`，圆角 `{rounded.sm}`（4px），内边距 14px × 16px，高度 48px，1px `{colors.hairline}` 边框。

**`text-input-on-light`** — 白色画布变体。

**`badge-pill`** — 小型大写胶囊形。背景 `{colors.canvas-elevated}`，文字 `{colors.ink}`，类型 `{typography.caption-uppercase}`（11px / 600 / 1.1px 字距，大写），圆角 `{rounded.full}`（9999px），内边距 4px × 12px。胶囊形结构唯一使用场景。

### 新闻简报 / 主操作按钮 / 页脚

**`newsletter-input-band`** — 新闻简报注册条。背景 `{colors.canvas-elevated}`，内边距 32px，圆角 `{rounded.sm}`。包含一个内联邮箱输入框和主操作按钮。

**`cta-band-dark`** — 页脚前条。背景 `{colors.canvas}`，居中显示标题使用 `{typography.display-lg}`，单个 Rosso Corsa 主操作按钮。96px 内边距。

**`footer-dark`** — 结尾深色页脚。背景 `{colors.canvas}`，文字 `{colors.body}`。5 列链接列表。64×48px 内边距。

**`footer-link`** — 背景透明，文字 `{colors.body}`，字体 `{typography.body-sm}`。

## 设计建议与禁忌

> **中文导读**　应用到跑车发布时，保持“赛车红电影式暗场”的视觉层次。用于文档检索前，先复核信息密度与主操作的可见性。

### 做
- 保留 `{colors.primary}`（Rosso Corsa）用于主操作按钮、Cavallino 标记以及F1完赛名次高亮。
- 将每个 CTA 设置为 `{rounded.none}`（0px 的锐角）——品牌的标志性精准度。
- 使用 `{typography.button}` 字体将 CTA 标签渲染为大写，字距为 1.4px。
- 每个首屏主视觉均搭配一张全覆盖的电影级摄影作品——摄影作品即是深度。
- 使用明确的 8px 间距层级（`xxxs` 至 `super`），而非随意的 px 值。
- 保持显示字重为 500 —— 严禁使用粗体。

### 不做
- 不引入除 Rosso Corsa 之外的饱和品牌色。
- 不使用圆角或胶囊形的 CTA —— 锐角 0px 是品牌的按钮。
- 不对显示文案加粗。电影级摄影承担了视觉上的主要表现力。
- 不在 Hypersail 航行项目语境之外使用 Hypersail 黄色。
- 不使用纯黑色画布。品牌的画布为 `{colors.canvas}`（#181818）——略带暖调。
- 不添加阴影层级。摄影效果与亮度阶梯层级承载深度。
- 不从第三方组件（Cookie 同意、OneTrust）中提取 CTA 颜色。品牌 CTA 颜色应是实际产品 CTA 中显示的颜色，而非注入的弹窗中的颜色。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 640px | 首屏摄影作品垂直裁剪；首屏 h1 80→32px；功能卡片网格 1 列以上；导航汉堡菜单；二手车列表 1 列以上。 |
| 平板 | 640–1024px | 首屏 h1 56px；功能卡片网格 2 列以上；二手车列表 2 列以上。 |
| 台式机 | 1024–1280px | 全屏首屏 h1 80px；功能卡片网格 3 列以上；二手车列表 4 列以上。 |
| 宽屏 | > 1280px | 编辑正文内容高度限制在 1280px；首屏摄影保持全屏覆盖。|

### 触摸目标
- 主操作按钮在 48px 高度处 — 符合 WCAG AAA 标准 (44 × 44)。
- 导航项以大写形式呈现，字距为 0.65px，并留有间距以形成有效的 48px 触摸区域。

### 压缩策略
- 视口宽度低于 768px 时，顶部导航收起为汉堡菜单。
- 首屏照片根据断点进行构图调整 — 桌面端采用宽屏电影构图；移动端则裁剪更紧或转为竖向。
- 功能卡片网格：4 列及以上 → 3 列及以上 → 2 列及以上 → 1 列及以上。
- F1 驾驶员卡片：桌面端为 2 列及以上，移动端为 1 列及以上。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 每次只调整一个组件。
2. 按钮默认使用 `{rounded.none}`（0px 粗）。卡片也使用 `{rounded.none}`。胶囊形按钮仅用于徽章。
3. 变体作为独立条目存在于`components:`中。
4. 统一使用 `{token.refs}`，不直接写入十六进制色值。
5. 不记录悬停状态。
6. FerrariSans 500 用于显示，400/700 用于正文。CTA 和导航栏使用大写加字距调整。
7. 红色赛道色 Rosso Corsa 保持稀缺——仅用于主操作按钮、Cavallino 及比赛名次高亮。
8. 使用明确命名的 8px 间距层级。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- FerrariSans 是授权字体；Inter 在 500 字重下是已记录的替代方案。
- 动画时长（首屏景深、标志带入场、排名计数器）超出范围。
- 产品内界面（二手配置器、F1 数据叠加层）仅通过营销界面部分呈现。
- 超出聚焦范围的表单验证状态在捕获界面中不可见。
- 超级帆黄色徽章被提取，但仅在超级帆帆船项目语境中出现——被记录为已纳入强调色范畴。

## 设计词元原值

```yaml
---
version: alpha
name: Ferrari-design-analysis
description: A luxury-automotive brand whose marketing surfaces read as cinematic editorial. The base canvas is **near-black** (`#181818`) holding pure white display type; white-canvas bands appear only inside specific editorial contexts (preowned listings, pricing tables). The single brand voltage is **Rosso Corsa** (`#da291c`) — the iconic Ferrari racing red — used scarcely on primary CTAs, the Cavallino mark, and Formula 1 race-position highlights. Type runs **FerrariSans** at modest weights (display 500, body 400) — never bombastic. Spacing follows an explicit 8px token ladder (`xxxs` 4px through `super` 128px); generous editorial pacing throughout. The brand's strongest visual signature is the **full-bleed cinematic hero photograph** that fills the viewport top with car photography, model details, or trackside livery — followed by a tighter editorial body layout below.

colors:
  primary: "#da291c"
  primary-active: "#b01e0a"
  primary-hover: "#9d2211"
  ink: "#ffffff"
  body: "#969696"
  body-strong: "#ffffff"
  body-on-light: "#181818"
  muted: "#666666"
  muted-soft: "#8f8f8f"
  hairline: "#303030"
  hairline-on-light: "#d2d2d2"
  hairline-soft: "#ebebeb"
  canvas: "#181818"
  canvas-elevated: "#303030"
  canvas-light: "#ffffff"
  surface-card: "#303030"
  surface-soft-light: "#f7f7f7"
  surface-strong-light: "#ebebeb"
  on-primary: "#ffffff"
  on-dark: "#ffffff"
  on-light: "#181818"
  accent-yellow-hypersail: "#fff200"
  accent-yellow: "#f6e500"
  semantic-info: "#4c98b9"
  semantic-success: "#03904a"
  semantic-warning: "#f13a2c"

typography:
  display-mega:
    fontFamily: "'FerrariSans', -apple-system, system-ui, sans-serif"
    fontSize: 80px
    fontWeight: 500
    lineHeight: 1.05
    letterSpacing: -1.6px
  display-xl:
    fontFamily: "'FerrariSans', sans-serif"
    fontSize: 56px
    fontWeight: 500
    lineHeight: 1.1
    letterSpacing: -1.12px
  display-lg:
    fontFamily: "'FerrariSans', sans-serif"
    fontSize: 36px
    fontWeight: 500
    lineHeight: 1.2
    letterSpacing: -0.36px
  display-md:
    fontFamily: "'FerrariSans', sans-serif"
    fontSize: 26px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0.195px
  title-md:
    fontFamily: "'FerrariSans', sans-serif"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: 0
  title-sm:
    fontFamily: "'FerrariSans', sans-serif"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0.08px
  body-md:
    fontFamily: "'FerrariSans', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-sm:
    fontFamily: "'FerrariSans', sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  caption:
    fontFamily: "'FerrariSans', sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  caption-uppercase:
    fontFamily: "'FerrariSans', sans-serif"
    fontSize: 11px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 1.1px
    textTransform: uppercase
  button:
    fontFamily: "'FerrariSans', sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: 1.4px
    textTransform: uppercase
  nav-link:
    fontFamily: "'FerrariSans', sans-serif"
    fontSize: 13px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0.65px
    textTransform: uppercase
  number-display:
    fontFamily: "'FerrariSans', sans-serif"
    fontSize: 80px
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: -1.6px

rounded:
  none: 0px
  xs: 2px
  sm: 4px
  md: 6px
  lg: 8px
  xl: 12px
  full: 9999px

spacing:
  xxxs: 4px
  xxs: 8px
  xs: 16px
  sm: 24px
  md: 32px
  lg: 48px
  xl: 64px
  xxl: 96px
  super: 128px

components:
  top-nav-on-dark:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.nav-link}"
    height: 64px
  top-nav-on-light:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.body-on-light}"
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
  button-outline-on-dark:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 13px 31px
    height: 48px
  button-outline-on-light:
    backgroundColor: transparent
    textColor: "{colors.body-on-light}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 13px 31px
    height: 48px
  button-tertiary-text:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.button}"
  hero-band-cinema:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-mega}"
    padding: 0
  hero-band-light:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.body-on-light}"
    typography: "{typography.display-xl}"
    padding: 96px
  feature-card-photo:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.title-md}"
    rounded: "{rounded.none}"
    padding: 0
  feature-card-light:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.body-on-light}"
    typography: "{typography.title-md}"
    rounded: "{rounded.none}"
    padding: 32px
  livery-band:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.ink}"
    typography: "{typography.display-lg}"
    padding: 96px
  preowned-listing-card:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.body-on-light}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"
    padding: 24px
  spec-cell:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.number-display}"
    padding: 24px 0
  race-position-cell:
    backgroundColor: transparent
    textColor: "{colors.primary}"
    typography: "{typography.number-display}"
  race-calendar-row:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    padding: 16px 0
  driver-card:
    backgroundColor: "{colors.canvas-elevated}"
    textColor: "{colors.ink}"
    typography: "{typography.title-md}"
    rounded: "{rounded.none}"
    padding: 24px
  text-input-on-dark:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 14px 16px
    height: 48px
  text-input-on-light:
    backgroundColor: "{colors.canvas-light}"
    textColor: "{colors.body-on-light}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 14px 16px
    height: 48px
  badge-pill:
    backgroundColor: "{colors.canvas-elevated}"
    textColor: "{colors.ink}"
    typography: "{typography.caption-uppercase}"
    rounded: "{rounded.full}"
    padding: 4px 12px
  cta-band-dark:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-lg}"
    padding: 96px
  newsletter-input-band:
    backgroundColor: "{colors.canvas-elevated}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 32px
  footer-dark:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
    padding: 64px 48px
  footer-link:
    backgroundColor: transparent
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
---
```
