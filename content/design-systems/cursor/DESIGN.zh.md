# Cursor · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　暖灰色代码面板用橙色标记变更。原文与提议保持逐行对齐，接受前能先看影响。

Cursor 的营销网站呈现出一种沉稳自信的开发者品牌形象，强调编辑内容的宁静，而非 IDE 的黑暗界面。页面底色为 **暖奶油色**（`{colors.canvas}` — #f7f7f4），正文与显示内容均采用暖近黑色墨水（`{colors.ink}` — #26251e）。品牌主色调为 **Cursor橙色**（`{colors.primary}` — #f54e00），仅用于主操作按钮和品牌标识，使用频率极低。

字体采用 **CursorGothic** 作为唯一的无衬线字体族。显示文本采用 400 字重，并带有负字间距——呈现出杂志式编辑风格，而非技术类的夸张风格。JetBrains Mono 负责所有代码界面（代码界面约占页面一半）。

品牌最显著的视觉特征是 **AI时间轴胶囊配色**：五个柔和的胶囊色（桃色 `{colors.timeline-thinking}`、薄荷绿 `{colors.timeline-grep}`、蓝色 `{colors.timeline-read}`、薰衣草紫 `{colors.timeline-edit}`、金色 `{colors.timeline-done}`），用于标记产品内时间轴可视化中的 AI 操作阶段。仅在产品界面中使用，绝不会作为系统操作的颜色。

**关键特性：**
- 画布为暖奶油色，而非白色。墨色为暖色（#26251e），而非纯黑色。
- 主操作按钮颜色：`{colors.primary}`（Cursor橙色 #f54e00）。使用频率极低。
- 显示文本字重保持在 400，绝不使用粗体。保持杂志风格。
- AI时间线柔和色系：5 专用于产品内代理操作阶段的token。
- 紧凑的 8px 主操作按钮圆角 —— 开发者语境。
- 仅使用极细线条深度；无阴影效果。
- 80px部分的节奏韵律。

## 配色

> **中文导读**　先看主色 `#f54e00`，再对照以下色值在背景、文字和操作中的分工。`primary`（#f54e00）、`primary-active`（#d04200）、`ink`（#26251e）、`body`（#5a5852）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#f54e00` | `主要操作` |
| `primary-active` | `#d04200` | `主要操作` |
| `ink` | `#26251e` | `文字与图形` |
| `body` | `#5a5852` | `正文` |
| `body-strong` | `#26251e` | `正文` |
| `muted` | `#807d72` | `次要信息` |
| `muted-soft` | `#a09c92` | `次要信息` |
| `hairline` | `#e6e5e0` | `细边线` |
| `hairline-soft` | `#efeee8` | `细边线` |
| `hairline-strong` | `#cfcdc4` | `细边线` |
| `canvas` | `#f7f7f4` | `画布` |
| `canvas-soft` | `#fafaf7` | `画布` |
| `surface-card` | `#ffffff` | `界面表面` |
| `surface-strong` | `#e6e5e0` | `界面表面` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `timeline-thinking` | `#dfa88f` | `专用色，参照下文` |
| `timeline-grep` | `#9fc9a2` | `专用色，参照下文` |
| `timeline-read` | `#9fbbe0` | `专用色，参照下文` |
| `timeline-edit` | `#c0a8dd` | `专用色，参照下文` |
| `timeline-done` | `#c08532` | `专用色，参照下文` |
| `semantic-error` | `#cf2d56` | `语义状态` |
| `semantic-success` | `#1f8a65` | `语义状态` |

### 品牌与强调色
- **光标橙色** (`{colors.primary}` — #f54e00)：主操作按钮胶囊、字标、首屏强调色。使用频率极低。
- **光标橙色激活态** (`{colors.primary-active}` — #d04200)：点击状态。

### 界面底色
- **画布** (`{colors.canvas}` — #f7f7f4)：暖奶油色页面底色。
- **画布柔和** (`{colors.canvas-soft}` — #fafaf7)：在mockup中IDE面板的背景色。
- **卡片底色** (`{colors.surface-card}` — #ffffff)：纯白色卡片表面 — 与奶油色画布形成轻微对比。
- **强底色** (`{colors.surface-strong}` — #e6e5e0)：徽章、标签胶囊。

### 轻线
- **极细线** (`{colors.hairline}` — #e6e5e0)：1px 分隔线。
- **极细线柔和** (`{colors.hairline-soft}` — #efeee8)：更浅的分隔线。
- **极细线强** (`{colors.hairline-strong}` — #cfcdc4)：更明显的面板边框。

### 文字
- **墨色** (`{colors.ink}` — #26251e)：显示文本、正文强调。暖近黑色。
- **正文** (`{colors.body}` — #5a5852)：默认运行文本。
- **强正文** (`{colors.body-strong}` — #26251e)：与墨色相同。
- **灰调** (`{colors.muted}` — #807d72): 副标题。
- **浅灰** (`{colors.muted-soft}` — #a09c92): 禁用文本。
- **主色文字** (`{colors.on-primary}` — #ffffff): 白色文字在游标橙色背景上。

### 时间线（AI操作签名）
- **思考中** (`{colors.timeline-thinking}` — #dfa88f): 粉色。仅用于产品内代理时间线内部。
- **搜索** (`{colors.timeline-grep}` — #9fc9a2): 青绿色。
- **阅读** (`{colors.timeline-read}` — #9fbbe0): 浅蓝色。
- **编辑** (`{colors.timeline-edit}` — #c0a8dd): 紫罗兰色。
- **完成** (`{colors.timeline-done}` — #c08532): 温暖金色。

### 语义色
- **成功** (`{colors.semantic-success}` — #1f8a65): 确认指示器。
- **错误** (`{colors.semantic-error}` — #cf2d56): 验证错误。

## 字体排版

> **中文导读**　标题样张使用 `'CursorGothic', system-ui, 'Helvetica Neue', Helvetica, Arial, sans-serif`，字号 `72px`，字重 `400`，行高 `1.1`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-mega` | `'CursorGothic', system-ui, 'Helvetica Neue', Helvetica, Arial, sans-serif` | `72px` | `400` | `1.1` | `-2.16px` |
| `display-lg` | `'CursorGothic', sans-serif` | `36px` | `400` | `1.2` | `-0.72px` |
| `display-md` | `'CursorGothic', sans-serif` | `26px` | `400` | `1.25` | `-0.325px` |
| `display-sm` | `'CursorGothic', sans-serif` | `22px` | `400` | `1.3` | `-0.11px` |
| `title-md` | `'CursorGothic', sans-serif` | `18px` | `600` | `1.4` | `0` |
| `title-sm` | `'CursorGothic', sans-serif` | `16px` | `600` | `1.4` | `0` |
| `body-md` | `'CursorGothic', sans-serif` | `16px` | `400` | `1.5` | `0` |
| `body-tracked` | `'CursorGothic', sans-serif` | `16px` | `400` | `1.5` | `0.08px` |
| `body-sm` | `'CursorGothic', sans-serif` | `14px` | `400` | `1.5` | `0` |
| `caption` | `'CursorGothic', sans-serif` | `13px` | `400` | `1.4` | `0` |
| `caption-uppercase` | `'CursorGothic', sans-serif` | `11px` | `600` | `1.4` | `0.88px` |
| `code` | `'JetBrains Mono', 'Fira Code', monospace` | `13px` | `400` | `1.5` | `0` |
| `button` | `'CursorGothic', sans-serif` | `14px` | `500` | `1.0` | `0` |
| `nav-link` | `'CursorGothic', sans-serif` | `14px` | `500` | `1.4` | `0` |

### 字体族
**CursorGothic** 是授权的显示字体与正文字体族。备用字体：`system-ui, "Helvetica Neue", Helvetica, Arial, sans-serif`。代码界面切换为 **JetBrains Mono**。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-mega}` | 72px | 400 | 1.1 | -2.16px | 首页首屏 h1 |
| `{typography.display-lg}` | 36px | 400 | 1.2 | -0.72px | 小节标题 |
| `{typography.display-md}` | 26px | 400 | 1.25 | -0.325px | 子小节标题 |
| `{typography.display-sm}` | 22px | 400 | 1.3 | -0.11px | 卡片组标题 |
| `{typography.title-md}` | 18px | 600 | 1.4 | 0 | 组件标题 |
| `{typography.title-sm}` | 16px | 600 | 1.4 | 0 | 标签列表 |
| `{typography.body-md}` | 16px | 400 | 1.5 | 0 | 默认正文 |
| `{typography.body-tracked}` | 16px | 400 | 1.5 | 0.08px | 跟踪的编辑正文 |
| `{typography.body-sm}` | 14px | 400 | 1.5 | 0 | 底部正文 |
| `{typography.caption}` | 13px | 400 | 1.4 | 0 | 图片说明 |
| `{typography.caption-uppercase}` | 11px | 600 | 1.4 | 0.88px | 小节标签、时间线胶囊标签 |
| `{typography.code}` | 13px | 400 | 1.5 | 0 | 代码块 — JetBrains Mono |
| `{typography.button}` | 14px | 500 | 1.0 | 0 | CTA 胶囊标签 |
| `{typography.nav-link}` | 14px | 500 | 1.4 | 0 | 顶部导航菜单 |

### 排版原则
- **显示字重保持为 400。** 杂志风格，永不加粗。
- **仅在显示文本上使用负字距。** -0.11px 到 -2.16px 字距。
- **所有代码界面使用 JetBrains Mono。**

### 关于字体替代方案
CursorGothic 有授权。开源替代方案：**Inter** 字重 400，字距 -1.5%。或使用 **GT Sectra** 以获得更贴近编辑风格的视觉效果。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（4px）、`xs`（8px）、`sm`（12px）、`base`（16px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `4px` |
| `xs` | `8px` |
| `sm` | `12px` |
| `base` | `16px` |
| `md` | `20px` |
| `lg` | `24px` |
| `xl` | `32px` |
| `xxl` | `48px` |
| `section` | `80px` |

### 间距系统
- **基线单位：** 4px。
- **Token 示例：** `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.base}` 16px · `{spacing.md}` 20px · `{spacing.lg}` 24px · `{spacing.xl}` 32px · `{spacing.xxl}` 48px · `{spacing.section}` 80px。
- **小节内边距：** 80px。

### 网格与容器
- 最大内容宽度：约 1200px。
- 编辑正文：12 列网格。
- 功能卡片网格：在桌面端支持 2 列以上用于分栏，3 列以上用于优势展示。
- 页脚：桌面端为 5 列。

### 空白空间设计哲学
丰富的编辑节奏——更接近印刷杂志而非科技网站。奶油色画布留有充足空间；各板块内的卡片间距较近（16 到 24px 间距）。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

该系统采用**仅使用极细线条的层级效果**。无阴影，无层级区分。卡片通过 1px 条极细线条及浅色与奶油色之间的微弱对比浮于画布之上。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 平面（画布） | `{colors.canvas}` (#f7f7f4) | 正文板块、页脚 |
| 卡片 | `{colors.surface-card}` (#ffffff) | 内容卡片 |
| 极细线条边框 | 1px `{colors.hairline}` | 卡片轮廓、分隔线 |
| IDE 区域 | `{colors.canvas-soft}` (#fafaf7) | IDE 模拟卡片内部 |

### 装饰性深度
- **IDE 模拟卡片** 是唯一一个“抬升”元素。白色卡片置于奶油色背景上，内部结构模拟实际 Cursor 编辑器。
- **时间轴柔和胶囊** 增加色彩层次，但不产生表面抬升效果。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（4px）、`sm`（6px）、`md`（8px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `4px` |
| `sm` | `6px` |
| `md` | `8px` |
| `lg` | `12px` |
| `xl` | `16px` |
| `pill` | `9999px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 保留 |
| `{rounded.xs}` | 4px | 行内标签 |
| `{rounded.sm}` | 6px | 紧凑行 |
| `{rounded.md}` | 8px | CTA 按钮、表单输入 |
| `{rounded.lg}` | 12px | 卡片、IDE 区域 |
| `{rounded.xl}` | 16px | 较大的功能卡片（罕见） |
| `{rounded.pill}` | 9999px | 时间轴胶囊、徽章 |
| `{rounded.full}` | 9999px | 头像（罕见） |

## 组件与状态

> **中文导读**　以 `top-nav` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“预览并应用代码差异”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `top-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.nav-link} · 高度 64px` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 10px 18px · 高度 40px` |
| `button-primary-active` | `背景色 {colors.primary-active} · 文字色 {colors.on-primary} · 圆角 {rounded.md}` |
| `button-secondary` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 9px 17px · 高度 40px` |
| `button-tertiary-text` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button}` |
| `button-download` | `背景色 {colors.ink} · 文字色 {colors.canvas} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 12px 20px · 高度 44px` |
| `hero-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-mega} · 内边距 80px` |
| `ide-mockup-card` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 圆角 {rounded.lg} · 内边距 0` |
| `ide-pane` | `背景色 {colors.canvas-soft} · 文字色 {colors.body} · 排版 {typography.code} · 圆角 {rounded.md} · 内边距 16px` |
| `feature-card` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.title-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `comparison-card` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `timeline-pill-thinking` | `背景色 {colors.timeline-thinking} · 文字色 {colors.ink} · 排版 {typography.caption-uppercase} · 圆角 {rounded.pill} · 内边距 4px 10px` |
| `timeline-pill-grep` | `背景色 {colors.timeline-grep} · 文字色 {colors.ink} · 排版 {typography.caption-uppercase} · 圆角 {rounded.pill} · 内边距 4px 10px` |
| `timeline-pill-read` | `背景色 {colors.timeline-read} · 文字色 {colors.ink} · 排版 {typography.caption-uppercase} · 圆角 {rounded.pill} · 内边距 4px 10px` |
| `timeline-pill-edit` | `背景色 {colors.timeline-edit} · 文字色 {colors.ink} · 排版 {typography.caption-uppercase} · 圆角 {rounded.pill} · 内边距 4px 10px` |
| `timeline-pill-done` | `背景色 {colors.timeline-done} · 文字色 {colors.on-primary} · 排版 {typography.caption-uppercase} · 圆角 {rounded.pill} · 内边距 4px 10px` |
| `code-block` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.code} · 圆角 {rounded.lg} · 内边距 20px` |
| `pricing-tier-card` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `pricing-tier-featured` | `背景色 {colors.ink} · 文字色 {colors.canvas} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `text-input` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 12px 16px · 高度 44px` |
| `badge-pill` | `背景色 {colors.surface-strong} · 文字色 {colors.ink} · 排版 {typography.caption-uppercase} · 圆角 {rounded.pill} · 内边距 4px 10px` |
| `cta-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-lg} · 内边距 96px` |
| `testimonial-card` | `背景色 {colors.surface-card} · 文字色 {colors.body} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-sm} · 内边距 64px 48px` |
| `footer-link` | `背景色 transparent · 文字色 {colors.body} · 排版 {typography.body-sm}` |

### 顶部导航

**`top-nav`** — 背景 `{colors.canvas}`，文字 `{colors.ink}`，高度 64px。布局：左侧为 Cursor 标识，右侧为主水平菜单（定价 / 功能 / 企业 / 博客 / 论坛 / 职位），Sign In + Download 为主操作按钮。

### 按钮

**`button-primary`** — 标志性的 Cursor 橙色主操作按钮。背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体 `{typography.button}`（14px / 500），内边距 10px × 18px，高度 40px，圆角 `{rounded.md}`（8px）。

**`button-primary-active`** — 点击状态。背景 `{colors.primary-active}`。

**`button-secondary`** — 奶油色背景上的白色胶囊卡片。背景 `{colors.surface-card}`，文字 `{colors.ink}`，1px `{colors.hairline-strong}` 边框。

**`button-tertiary-text`** — 行内墨色文字链接。

**`button-download`** — 更大的墨色画布主操作按钮。背景 `{colors.ink}`，文字 `{colors.canvas}`，内边距 12px × 20px，高度 44px。用于“下载 macOS 版”类主操作按钮。

### 首屏与 IDE 模拟图

**`hero-band`** — 背景 `{colors.canvas}`，全宽展示标题使用 `{typography.display-mega}`（72px / 400 / -2.16px），副标题使用 `{typography.body-md}`，两个操作按钮（`button-download` + `button-tertiary-text`），下方居中放置一个 IDE 模拟卡片。

**`ide-mockup-card`** — 一个白色卡片，包含多面板的 IDE 模拟（侧边栏 + 主编辑区 + 聊天面板 + 终端）。背景 `{colors.surface-card}`，圆角 `{rounded.lg}`（12px），1px `{colors.hairline}` 边框，无内边距（各面板边缘到边缘填充卡片）。

**`ide-pane`** — IDE 模拟内部的单个面板。背景 `{colors.canvas-soft}`，文字 `{colors.body}` 使用 `{typography.code}`（JetBrains Mono 13px），圆角 `{rounded.md}`（8px），内边距 16px。

### 卡片

**`feature-card`** — 背景 `{colors.surface-card}`，文字 `{colors.ink}`，类型 `{typography.title-md}`，圆角 `{rounded.lg}`，内边距 24px。1px `{colors.hairline}` 边框。

**`comparison-card`** — 左右并列的“光标 vs 其他工具”卡片。相同底色和圆角；内部分为 2 列。

**`testimonial-card`** — 引用卡片。背景 `{colors.surface-card}`，文字 `{colors.body}`，圆角 `{rounded.lg}`，内边距 24px。

### AI 时间线（签名）

**`timeline-pill-thinking`** — 石榴色胶囊。背景 `{colors.timeline-thinking}`，文字 `{colors.ink}`，类型 `{typography.caption-uppercase}`（11px / 600 / 0.88px 字距，大写），圆角 `{rounded.pill}`，内边距 4px × 10px。标记产品时间线中的“思考”阶段。

**`timeline-pill-grep`** — 绿松石色胶囊。相同形状，背景 `{colors.timeline-grep}`。标记“查找”阶段。

**`timeline-pill-read`** — 浅天蓝色胶囊。背景 `{colors.timeline-read}`。标记“阅读”阶段。

**`timeline-pill-edit`** — 紫罗兰色胶囊。背景 `{colors.timeline-edit}`。标记“编辑”阶段。

**`timeline-pill-done`** — 金胶囊。背景 `{colors.timeline-done}`，文字 `{colors.on-primary}` 白色。标记“已完成”阶段。

### 代码

**`code-block`** — 内联代码块。背景 `{colors.surface-card}`，文字 `{colors.ink}` 为 `{typography.code}`，圆角 `{rounded.lg}`，内边距 20px，1px `{colors.hairline}` 边框。

### 价格

**`pricing-tier-card`** — 背景 `{colors.surface-card}`，圆角 `{rounded.lg}`，内边距 32px，1px `{colors.hairline}` 边框。

**`pricing-tier-featured`** — 特色层级变为墨色。背景 `{colors.ink}`，文字 `{colors.canvas}`。相同形状，深色反相表示“突出”，无需彩色条带。

### 表单与标签

**`text-input`** — 背景 `{colors.surface-card}`，文字 `{colors.ink}`，圆角 `{rounded.md}`（8px），内边距 12px × 16px，高度 44px。

**`badge-pill`** — 小型大写胶囊。背景 `{colors.surface-strong}`，文字 `{colors.ink}`，类型 `{typography.caption-uppercase}`，圆角 `{rounded.pill}`，内边距 4px × 10px。

### CTA / 页脚

**`cta-band`** — 页脚前的“现在试用 Cursor”条带。背景 `{colors.canvas}`，居中显示标题为 `{typography.display-lg}`，单个 Cursor 橙色 CTA。96px 垂直内边距。

**`footer`** — 闭合页脚。背景 `{colors.canvas}`，文字 `{colors.body}`。5 列链接列表。64×48px 内边距。

**`footer-link`** — 背景透明，文字 `{colors.body}`，字体 `{typography.body-sm}`。

## 设计建议与禁忌

> **中文导读**　应用到编辑器介绍时，保持“暖灰橙点代码展台”的视觉层次。用于缤纷活动页前，先复核信息密度与主操作的可见性。

### 做
- 保留 `{colors.primary}`（Cursor 橙色）用于主要 CTA 和品牌标志。
- 保持显示字重为 400。编辑风格依赖于此。
- 使用奶油色 `{colors.canvas}` 页面底色——永远不要使用纯白色。
- 所有代码界面（内联、代码块、IDE 区域）均使用 JetBrains Mono 渲染。
- 仅在产品内代理可视化中使用时间线柔和色——绝不能作为系统操作颜色。

### 不做
- 不引入第二个品牌操作色。仅 Cursor Orange 一种。
- 不将字重降至粗体（700+）。杂志风格依赖于 400。
- 不添加阴影效果。细线加奶油背景的对比度承载深度。
- 不在非时间线 UI 上使用时间线柔和色。这些颜色仅限于代理时间线。
- 不从第三方组件（如 Cookie 同意、OneTrust）中提取 CTA 颜色。实际产品 CTA 上显示的品牌 CTA 才是正确的。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 640px | 首屏 h1 72→32px；IDE 模拟图坍缩为单面板预览；功能网格 1-up；导航汉堡菜单。 |
| 平板 | 640–1024px | 首屏 h1 56px；IDE 模拟图压缩；功能网格 2-up。 |
| 台式机 | 1024–1280px | 完整首屏 h1 72px；完整多面板 IDE 模拟图；功能网格 3-up。 |
| 宽屏 | > 1280px | 内容高度限制在 1200px。|

### 触摸目标
- 主操作按钮高度为 40px ——符合 WCAG AA 标准，并为 AAA 标准预留了间距。
- 下载 CTA 在 44px 处，等级为 AAA。

### 压缩策略
- 视口宽度低于 768px 时，顶部导航收起为汉堡菜单。
- IDE 模拟图多面板在移动端坍缩为单个主面板预览。
- 功能网格：3-up → 2-up → 1-up。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 每次只调整一个组件。
2. CTA 默认为 `{rounded.md}`（8px）。卡片使用 `{rounded.lg}`（12px）。
3. 变体作为独立条目存在于`components:`中。
4. 统一使用 `{token.refs}`，不直接写入十六进制色值。
5. 不记录悬停状态。
6. CursorGothic 400 用于显示，400/500/600 用于正文。JetBrains Mono 应用于所有代码界面。
7. 橙色光标始终保持稀缺。
8. 时间线柔和色调仍限定在产品内代理可视化范围内。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- CursorGothic 是授权字体；Inter 为替代字体。
- 动画时长（时间轴胶囊入场、IDE 区域显现）超出范围。
- 产品内界面（代码编辑器、聊天面板、代理时间轴）仅部分通过营销 IDE 模拟图呈现。
- 超出聚焦范围的表单验证状态在捕获界面中不可见。

## 设计词元原值

```yaml
---
version: alpha
name: Cursor-design-analysis
description: An AI-first code editor whose marketing site reads like a quietly-confident developer-tools brand with a warm-cream editorial canvas (`#f7f7f4`) instead of the typical dark IDE atmosphere. Near-black warm ink (`#26251e`) carries body and display alike — display sits at weight 400 with negative letter-spacing for a magazine feel rather than a bold tech voice. The single brand voltage is **Cursor Orange** (`#f54e00`) reserved for primary CTAs and the wordmark. A signature pastel timeline palette (peach, mint, blue, lavender, gold) marks AI-action stages (Thinking / Reading / Editing / Grepping / Done) — only inside in-product timeline visualizations. Cards use minimal hairlines, no shadows, generous 80px section rhythm. CursorGothic for display/body, JetBrains Mono on every code surface (which is roughly half the page).

colors:
  primary: "#f54e00"
  primary-active: "#d04200"
  ink: "#26251e"
  body: "#5a5852"
  body-strong: "#26251e"
  muted: "#807d72"
  muted-soft: "#a09c92"
  hairline: "#e6e5e0"
  hairline-soft: "#efeee8"
  hairline-strong: "#cfcdc4"
  canvas: "#f7f7f4"
  canvas-soft: "#fafaf7"
  surface-card: "#ffffff"
  surface-strong: "#e6e5e0"
  on-primary: "#ffffff"
  timeline-thinking: "#dfa88f"
  timeline-grep: "#9fc9a2"
  timeline-read: "#9fbbe0"
  timeline-edit: "#c0a8dd"
  timeline-done: "#c08532"
  semantic-error: "#cf2d56"
  semantic-success: "#1f8a65"

typography:
  display-mega:
    fontFamily: "'CursorGothic', system-ui, 'Helvetica Neue', Helvetica, Arial, sans-serif"
    fontSize: 72px
    fontWeight: 400
    lineHeight: 1.1
    letterSpacing: -2.16px
  display-lg:
    fontFamily: "'CursorGothic', sans-serif"
    fontSize: 36px
    fontWeight: 400
    lineHeight: 1.2
    letterSpacing: -0.72px
  display-md:
    fontFamily: "'CursorGothic', sans-serif"
    fontSize: 26px
    fontWeight: 400
    lineHeight: 1.25
    letterSpacing: -0.325px
  display-sm:
    fontFamily: "'CursorGothic', sans-serif"
    fontSize: 22px
    fontWeight: 400
    lineHeight: 1.3
    letterSpacing: -0.11px
  title-md:
    fontFamily: "'CursorGothic', sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  title-sm:
    fontFamily: "'CursorGothic', sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  body-md:
    fontFamily: "'CursorGothic', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-tracked:
    fontFamily: "'CursorGothic', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0.08px
  body-sm:
    fontFamily: "'CursorGothic', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  caption:
    fontFamily: "'CursorGothic', sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  caption-uppercase:
    fontFamily: "'CursorGothic', sans-serif"
    fontSize: 11px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0.88px
    textTransform: uppercase
  code:
    fontFamily: "'JetBrains Mono', 'Fira Code', monospace"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  button:
    fontFamily: "'CursorGothic', sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.0
    letterSpacing: 0
  nav-link:
    fontFamily: "'CursorGothic', sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0

rounded:
  none: 0px
  xs: 4px
  sm: 6px
  md: 8px
  lg: 12px
  xl: 16px
  pill: 9999px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  base: 16px
  md: 20px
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
    rounded: "{rounded.md}"
    padding: 10px 18px
    height: 40px
  button-primary-active:
    backgroundColor: "{colors.primary-active}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
  button-secondary:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 9px 17px
    height: 40px
  button-tertiary-text:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.button}"
  button-download:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.canvas}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 12px 20px
    height: 44px
  hero-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-mega}"
    padding: 80px
  ide-mockup-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
    padding: 0
  ide-pane:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.body}"
    typography: "{typography.code}"
    rounded: "{rounded.md}"
    padding: 16px
  feature-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.title-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  comparison-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  timeline-pill-thinking:
    backgroundColor: "{colors.timeline-thinking}"
    textColor: "{colors.ink}"
    typography: "{typography.caption-uppercase}"
    rounded: "{rounded.pill}"
    padding: 4px 10px
  timeline-pill-grep:
    backgroundColor: "{colors.timeline-grep}"
    textColor: "{colors.ink}"
    typography: "{typography.caption-uppercase}"
    rounded: "{rounded.pill}"
    padding: 4px 10px
  timeline-pill-read:
    backgroundColor: "{colors.timeline-read}"
    textColor: "{colors.ink}"
    typography: "{typography.caption-uppercase}"
    rounded: "{rounded.pill}"
    padding: 4px 10px
  timeline-pill-edit:
    backgroundColor: "{colors.timeline-edit}"
    textColor: "{colors.ink}"
    typography: "{typography.caption-uppercase}"
    rounded: "{rounded.pill}"
    padding: 4px 10px
  timeline-pill-done:
    backgroundColor: "{colors.timeline-done}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption-uppercase}"
    rounded: "{rounded.pill}"
    padding: 4px 10px
  code-block:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.code}"
    rounded: "{rounded.lg}"
    padding: 20px
  pricing-tier-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  pricing-tier-featured:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.canvas}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  text-input:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 12px 16px
    height: 44px
  badge-pill:
    backgroundColor: "{colors.surface-strong}"
    textColor: "{colors.ink}"
    typography: "{typography.caption-uppercase}"
    rounded: "{rounded.pill}"
    padding: 4px 10px
  cta-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-lg}"
    padding: 96px
  testimonial-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.body}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  footer:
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
