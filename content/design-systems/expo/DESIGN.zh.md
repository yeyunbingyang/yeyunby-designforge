# Expo · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　天蓝光晕从白色工具区向外扩散，用简洁的构建列表标出各端进度。

Expo 的营销网站看起来像一个沉稳自信的 React-Native 开发者平台。基底画布是 **纯白色** (`{colors.canvas}` — #ffffff)，首屏区域后方有一层柔和的 **天蓝色渐变氛围层**。近黑色墨色 `{colors.ink}` (#171717) 负责正文和界面显示。单一品牌主色调是 **纯黑色** (`{colors.primary}` — #000000)，用于主要的 CTA 按钮——简洁且具有编辑风格。一个小型蓝色文本链接强调色 (`{colors.text-link}` — #0d74ce) 用于正文内的链接，绝不作为 CTA 使用。

字体采用 **Inter** 作为唯一的无衬线字体族，字重适中（显示文本 600，正文 400）。JetBrains Mono 负责所有代码界面。无自定义字体——品牌信任 Inter 的编辑中立性。

品牌最鲜明的视觉特征是 **设备模拟首屏主图**——一个居中的 MacBook 与 iPhone 组合，展示真实的 Expo 开发界面（Expo Studio、EAS Build 控制台、Expo Go 模拟器），背景为天蓝色渐变氛围层。该组合图成为页面的视觉主体，而非插画。

**关键特性：**
- 仅在首屏区域使用纯白色画布，背景为天蓝色渐变氛围层。
- 单一主要 CTA：纯黑色胶囊按钮位于 `{rounded.md}` (8px) —— 精简的开发者工具风格。
- 文本链接蓝色 (`{colors.text-link}`) 仅用于内联链接 — 从不用于 CTA。
- 使用 Inter 作为唯一的无衬线字体族 — 不使用自定义显示字体。
- 所有代码界面均使用 JetBrains Mono。
- 首屏主视觉采用设备模拟图，包含真实的 Expo 产品界面，即品牌风格。
- 使用极细线 + 软落深效果；品牌视觉装饰仅限于首屏，其他区域不得添加大气装饰。
- 96px 段落节奏。

## 配色

> **中文导读**　先看主色 `#000000`，再对照以下色值在背景、文字和操作中的分工。`primary`（#000000）、`primary-active`（#1a1a1a）、`text-link`（#0d74ce）、`text-link-secondary`（#476cff）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#000000` | `主要操作` |
| `primary-active` | `#1a1a1a` | `主要操作` |
| `text-link` | `#0d74ce` | `专用色，参照下文` |
| `text-link-secondary` | `#476cff` | `专用色，参照下文` |
| `ink` | `#171717` | `文字与图形` |
| `body` | `#60646c` | `正文` |
| `body-strong` | `#171717` | `正文` |
| `muted` | `#999999` | `次要信息` |
| `muted-soft` | `#cccccc` | `次要信息` |
| `hairline` | `#f0f0f3` | `细边线` |
| `hairline-soft` | `#f5f5f7` | `细边线` |
| `hairline-strong` | `#dcdee0` | `细边线` |
| `canvas` | `#ffffff` | `画布` |
| `canvas-soft` | `#fafafa` | `画布` |
| `surface-card` | `#ffffff` | `界面表面` |
| `surface-strong` | `#f0f0f3` | `界面表面` |
| `surface-dark` | `#171717` | `界面表面` |
| `surface-dark-elevated` | `#1a1a1a` | `界面表面` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-dark-soft` | `#b0b4ba` | `对应背景上的前景色` |
| `gradient-sky-light` | `#cfe7ff` | `渐变` |
| `gradient-sky-mid` | `#a8c8e8` | `渐变` |
| `accent-warning` | `#ab6400` | `强调` |
| `accent-preview` | `#8145b5` | `强调` |
| `accent-link-bright` | `#47c2ff` | `强调` |
| `semantic-error` | `#eb8e90` | `语义状态` |
| `semantic-success` | `#16a34a` | `语义状态` |

### 品牌与强调色
- **黑色** (`{colors.primary}` — #000000): 主操作按钮填充色。使用频率极低。
- **黑色激活态** (`{colors.primary-active}` — #1a1a1a): 按钮被点击时的状态。
- **文本链接蓝色** (`{colors.text-link}` — #0d74ce): 长篇内容中的内联正文链接。使用范围严格限定 — 从不用于 CTA。
- **法律链接蓝色** (`{colors.text-link-secondary}` — #476cff): 法律条款页底部的内联链接。
- **亮青色** (`{colors.accent-link-bright}` — #47c2ff): 在文档组件的链接中极稀疏使用。

### 界面底色
- **画布** (`{colors.canvas}` — #ffffff): 纯白色页面背景。
- **画布柔和** (`{colors.canvas-soft}` — #fafafa): 轻微交替的条带效果。
- **Surface Card** (`{colors.surface-card}` — #ffffff): 纯白色卡片。
- **表面强色** (`{colors.surface-strong}` — #f0f0f3): 标签、生态卡片、次级按钮。
- **表面深色** (`{colors.surface-dark}` — #171717): 深色特性卡片、代码块、IDE 模拟图、特色定价。
- **表面深色提升态** (`{colors.surface-dark-elevated}` — #1a1a1a): 深色卡片内部略浅一层。

### 大气背景
- **Sky Light** (`{colors.gradient-sky-light}` — #cfe7ff) + **Sky Mid** (`{colors.gradient-sky-mid}` — #a8c8e8): 首页 hero 背景仅使用柔和的天蓝色渐变，非品牌操作色。

### 轻线
- **Hairline** (`{colors.hairline}` — #f0f0f3): 默认 1px 分割线。
- **Hairline Soft** (`{colors.hairline-soft}` — #f5f5f7): 更浅的分割线。
- **Hairline Strong** (`{colors.hairline-strong}` — #dcdee0): 更明显的面板边框。

### 文字
- **Ink** (`{colors.ink}` — #171717): 用于显示文本和正文强调。
- **Body** (`{colors.body}` — #60646c): 默认运行文本——略带冷调的灰色。
- **Body Strong** (`{colors.body-strong}` — #171717): 与 ink 相同。
- **Muted** (`{colors.muted}` — #999999): 副标题。
- **Muted Soft** (`{colors.muted-soft}` — #cccccc): 禁用状态文本。
- **On Primary** (`{colors.on-primary}` — #ffffff): 黑色 CTA 上的白色文本。
- **On Dark** (`{colors.on-dark}` — #ffffff): 深色卡片上的白色文本。
- **On Dark Soft** (`{colors.on-dark-soft}` — #b0b4ba): 深色背景上的柔和米白。

### 语义色
- **Warning** (`{colors.accent-warning}` — #ab6400): 文档提示中的警告文本。
- **Preview** (`{colors.accent-preview}` — #8145b5): “Preview” 标签的颜色。
- **Success** (`{colors.semantic-success}` — #16a34a): 确认状态。
- **Error** (`{colors.semantic-error}` — #eb8e90): 表单验证错误。

## 字体排版

> **中文导读**　标题样张使用 `'Inter', -apple-system, system-ui, sans-serif`，字号 `64px`，字重 `600`，行高 `1.05`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-mega` | `'Inter', -apple-system, system-ui, sans-serif` | `64px` | `600` | `1.05` | `-1.92px` |
| `display-xl` | `'Inter', sans-serif` | `48px` | `600` | `1.1` | `-1.44px` |
| `display-lg` | `'Inter', sans-serif` | `36px` | `600` | `1.15` | `-1.08px` |
| `display-md` | `'Inter', sans-serif` | `28px` | `600` | `1.2` | `-0.84px` |
| `display-sm` | `'Inter', sans-serif` | `22px` | `600` | `1.25` | `-0.5px` |
| `title-md` | `'Inter', sans-serif` | `18px` | `600` | `1.4` | `0` |
| `title-sm` | `'Inter', sans-serif` | `16px` | `600` | `1.4` | `0` |
| `body-md` | `'Inter', sans-serif` | `16px` | `400` | `1.5` | `0` |
| `body-sm` | `'Inter', sans-serif` | `14px` | `400` | `1.5` | `0` |
| `caption` | `'Inter', sans-serif` | `13px` | `400` | `1.4` | `0` |
| `caption-uppercase` | `'Inter', sans-serif` | `11px` | `600` | `1.4` | `0.88px` |
| `code` | `'JetBrains Mono', 'Fira Code', monospace` | `13px` | `400` | `1.5` | `0` |
| `button` | `'Inter', sans-serif` | `14px` | `500` | `1.0` | `0` |
| `nav-link` | `'Inter', sans-serif` | `14px` | `500` | `1.4` | `0` |

### 字体族
**Inter** 是所有文本角色的单一无衬线字体。**JetBrains Mono** 负责所有代码表面。备用字体：`-apple-system, system-ui, sans-serif`。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-mega}` | 64px | 600 | 1.05 | -1.92px | 首屏主视觉 h1 |
| `{typography.display-xl}` | 48px | 600 | 1.1 | -1.44px | 附属主视觉 |
| `{typography.display-lg}` | 36px | 600 | 1.15 | -1.08px | 小节标题 |
| `{typography.display-md}` | 28px | 600 | 1.2 | -0.84px | 子小节标题 |
| `{typography.display-sm}` | 22px | 600 | 1.25 | -0.5px | 卡片组标题 |
| `{typography.title-md}` | 18px | 600 | 1.4 | 0 | 组件标题 |
| `{typography.title-sm}` | 16px | 600 | 1.4 | 0 | 标签列表 |
| `{typography.body-md}` | 16px | 400 | 1.5 | 0 | 默认正文 |
| `{typography.body-sm}` | 14px | 400 | 1.5 | 0 | 底部正文 |
| `{typography.caption}` | 13px | 400 | 1.4 | 0 | 图片说明 |
| `{typography.caption-uppercase}` | 11px | 600 | 1.4 | 0.88px | 小节标签、徽章 |
| `{typography.code}` | 13px | 400 | 1.5 | 0 | 代码块 — JetBrains Mono |
| `{typography.button}` | 14px | 500 | 1.0 | 0 | 操作按钮标签 |
| `{typography.nav-link}` | 14px | 500 | 1.4 | 0 | 顶部导航菜单 |

### 排版原则
- **显示字重保持为 600** — 自信但不夸张。Inter 字体 600 比 700 更清晰。
- **显示文字采用负字距** — -0.5px 到 -1.92px 字距。
- **所有代码界面使用 JetBrains Mono。**

### 关于字体替代方案
Inter 和 JetBrains Mono 均可免费使用 — 系统直接采用。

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
| `section` | `96px` |

### 间距系统
- **基线单位：** 4px。
- **代币：** `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.base}` 16px · `{spacing.md}` 20px · `{spacing.lg}` 24px · `{spacing.xl}` 32px · `{spacing.xxl}` 48px · `{spacing.section}` 96px。
- **段落间距：** 96px。

### 网格与容器
- 最大内容宽度：约 1200px。
- 编辑正文：12 列网格。
- 特性卡片网格：桌面端首屏分屏为 2 列以上，优势网格为 3 列以上。
- 生态组件网格：桌面端 8 及以上。
- 页脚：桌面端为 5 列。

### 空白空间设计哲学
有充足的编辑节奏。白色画布不会与主视觉的渐变天空背景产生竞争；密集工作流区域内的卡片间距较近（16 到 24px 间距）。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 平面（画布） | `{colors.canvas}` (#ffffff) | 正文带、页脚 |
| 卡片 | `{colors.surface-card}` (#ffffff) | 内容卡片 |
| 极细线边框 | 1px `{colors.hairline}` | 卡片轮廓 |
| 软阴影 | `0 4px 12px rgba(0, 0, 0, 0.04)` | 悬停卡片（单层阴影） |
| 环境渐变 | 天蓝色径向渐变 | 主视觉背景仅用 |
| 深色反转 | `{colors.surface-dark}` (#171717) | 深色特性卡片、代码块、特色定价 |

### 装饰性深度
- **天空蓝渐变背景** 仅在首屏出现 —— 提供氛围深度，但不宣称是品牌色。
- **设备 Mockup 合成图** 作为页面边框 — MacBook + iPhone 展示真实的 Expo 开发界面。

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
| `xxl` | `24px` |
| `pill` | `9999px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 保留 |
| `{rounded.xs}` | 4px | 行内标签 |
| `{rounded.sm}` | 6px | 紧凑行 |
| `{rounded.md}` | 8px | CTA按钮、表单输入、生态模块卡片 |
| `{rounded.lg}` | 12px | 功能卡片、代码块、定价层级 |
| `{rounded.xl}` | 16px | 设备模拟图卡片 |
| `{rounded.xxl}` | 24px | 大型氛围感卡片（罕见） |
| `{rounded.pill}` | 9999px | 仅展示徽章 |
| `{rounded.full}` | 9999px | 头像板（罕见） |

紧凑的开发者友好圆角 —— 8px CTA、12px 卡片。胶囊形状仅用于徽章，绝不用于 CTA。

## 组件与状态

> **中文导读**　以 `top-nav` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“生成跨端构建任务”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `top-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.nav-link} · 高度 64px` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 10px 18px · 高度 40px` |
| `button-primary-active` | `背景色 {colors.primary-active} · 文字色 {colors.on-primary} · 圆角 {rounded.md}` |
| `button-secondary` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 9px 17px · 高度 40px` |
| `button-tertiary-text` | `背景色 transparent · 文字色 {colors.text-link} · 排版 {typography.button}` |
| `hero-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-mega} · 内边距 96px` |
| `device-mockup-card` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 圆角 {rounded.xl} · 内边距 0` |
| `feature-card` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.title-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `feature-card-dark` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.title-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `workflow-step-card` | `背景色 {colors.surface-card} · 文字色 {colors.body} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 20px` |
| `workflow-step-icon` | `背景色 {colors.surface-strong} · 圆角 {rounded.md} · size 32px` |
| `code-block` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.code} · 圆角 {rounded.lg} · 内边距 20px` |
| `ide-mockup-card` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 圆角 {rounded.lg} · 内边距 0` |
| `pricing-tier-card` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `pricing-tier-featured` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 32px` |
| `text-input` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 12px 16px · 高度 44px` |
| `badge-pill` | `背景色 {colors.surface-strong} · 文字色 {colors.ink} · 排版 {typography.caption-uppercase} · 圆角 {rounded.pill} · 内边距 4px 10px` |
| `ecosystem-tile` | `背景色 {colors.surface-card} · 圆角 {rounded.md} · size 64px` |
| `cta-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-lg} · 内边距 96px` |
| `testimonial-card` | `背景色 {colors.surface-card} · 文字色 {colors.body} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `footer-light` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-sm} · 内边距 64px 48px` |
| `footer-link` | `背景色 transparent · 文字色 {colors.body} · 排版 {typography.body-sm}` |

### 顶部导航

**`top-nav`** — 背景 `{colors.canvas}`，文字 `{colors.ink}`，高度 64px。布局：Expo 标识居左，主横向菜单（工具 / 工作流 / EAS / 定价 / 文档 / 展示），登录 + 开始使用 CTA 居右。

### 按钮

**`button-primary`** — 纯黑色胶囊。背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体类型 `{typography.button}`（14px / 500），内边距 10px × 18px，高度 40px，圆角 `{rounded.md}`（8px）。

**`button-primary-active`** — 点击状态。背景 `{colors.primary-active}`。

**`button-secondary`** — 白色卡片带 1px 强韧的边框。背景 `{colors.surface-card}`，文字 `{colors.ink}`，1px `{colors.hairline-strong}` 边框。

**`button-tertiary-text`** — 行内蓝色文字链接。背景透明，文字 `{colors.text-link}`。

### 首屏与设备模拟图

**`hero-band`** — 背景 `{colors.canvas}`，在居中的标题后方使用柔和的天蓝色渐变填充。标题使用 `{typography.display-mega}`（64px / 600 / -1.92px），副标题使用 `{typography.body-md}`，单个主操作按钮，然后下方 —— 设备 Mockup 组合图。

**`device-mockup-card`** — 一个分层的 MacBook + iPhone 组合图，展示真实的 Expo 开发界面。背景 `{colors.surface-card}`，圆角 `{rounded.xl}`。MacBook 上显示 EAS 控制台或 Expo Studio 截图；iPhone 叠加层显示 Expo Go 中运行的应用。这是页面边框。

### 卡片

**`feature-card`** — 背景 `{colors.surface-card}`，文字 `{colors.ink}`，字体 `{typography.title-md}`，圆角 `{rounded.lg}`，内边距 24px，1px `{colors.hairline-strong}` 边框。

**`feature-card-dark`** — 深色变体。背景 `{colors.surface-dark}`，文字 `{colors.on-dark}`。相同形状，深色反色。

**`workflow-step-card`** — “在所有设备上部署你的应用”工作流中的步骤。背景 `{colors.surface-card}`，文字 `{colors.body}`，圆角 `{rounded.lg}`，内边距 20px。布局：32px 正方形 `{component.workflow-step-icon}` + 步骤编号 + 标签 + 正文。

**`workflow-step-icon`** — 正方形面板。背景 `{colors.surface-strong}`，圆角 `{rounded.md}`，32px 尺寸。

**`testimonial-card`** — 引用卡片。背景 `{colors.surface-card}`，文字 `{colors.body}`，圆角 `{rounded.lg}`，内边距 24px。

### 代码与 IDE

**`code-block`** — 内联代码块。背景 `{colors.surface-dark}`，文字 `{colors.on-dark}` 使用 `{typography.code}`（JetBrains Mono 13px），圆角 `{rounded.lg}`，内边距 20px。深色背景上白色文字。

**`ide-mockup-card`** — 风格化的 IDE 模拟图。背景 `{colors.surface-dark}`，圆角 `{rounded.lg}`。多面板编辑器 + 终端预览。

### 价格

**`pricing-tier-card`** — 标准定价层级。背景 `{colors.surface-card}`，圆角 `{rounded.lg}`，内边距 32px，1px `{colors.hairline-strong}` 边框。

**`pricing-tier-featured`** — 推荐层级。背景 `{colors.surface-dark}`，文字 `{colors.on-dark}`。相同形状，深色反转。

### 生态系统

**`ecosystem-tile`** — 用于生态系统合作伙伴标志的方形logo板（TypeScript、React、Sentry等）。背景 `{colors.surface-card}`，圆角 `{rounded.md}`，64px 尺寸，1px `{colors.hairline}` 边框。

### 表单与标签

**`text-input`** — 背景 `{colors.surface-card}`，文字 `{colors.ink}`，圆角 `{rounded.md}`（8px），内边距 12px × 16px，高度 44px，1px `{colors.hairline-strong}` 边框。聚焦时边框加粗至 2px 墨色。

**`badge-pill`** — 小型大写胶囊。背景 `{colors.surface-strong}`，文字 `{colors.ink}`，类型 `{typography.caption-uppercase}`，圆角 `{rounded.pill}`，内边距 4px × 10px。

### CTA / 页脚

**`cta-band`** — 页脚前带。背景 `{colors.canvas}`，居中显示标题（`{typography.display-lg}`），单个黑色胶囊型CTA。96px 内边距。

**`footer-light`** — 页脚结束白色区域。背景 `{colors.canvas}`，文字 `{colors.body}`。5 列链接列表。64×48px 内边距。

**`footer-link`** — 背景透明，文字 `{colors.body}`，字体 `{typography.body-sm}`。

## 设计建议与禁忌

> **中文导读**　应用到开发平台时，保持“天蓝光晕白底工具风”的视觉层次。用于印刷报纸前，先复核信息密度与主操作的可见性。

### 做
- 保留 `{colors.primary}`（黑色）用于主操作按钮。
- 仅用于正文内链接使用 `{colors.text-link}`（蓝色）——绝不用于CTA或按钮。
- 所有CTA均设置为 `{rounded.md}`（8px）——开发者语境。
- 显示文本使用 Inter 字重 600，正文使用 400。
- 所有代码区域均使用 JetBrains Mono 渲染。
- 将主视觉与设备模拟图组合——这是页面的整体风格。

### 不做
- 不引入饱和的品牌行动色。黑色是唯一的CTA填充色。
- 不在CTA上使用蓝色（`{colors.text-link}`）。仅用于内联链接。
- 不要将显示字重低于 600 或高于 700。
- 不要在主操作按钮（CTA）上使用完整的胶囊形按钮——胶囊形按钮仅用于徽章。
- 不要在首屏之外复制天蓝色渐变背景。
- 不要从第三方组件（如 Cookie 同意、OneTrust）中提取 CTA 颜色。页面实际 CTA 上显示的颜色才是品牌 CTA 颜色。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 640px | 首屏 h1 64→32px；设备 mockup → 单 iPhone 屏幕；功能网格 1 列；导航汉堡菜单。|
| 平板 | 640–1024px | 首屏 h1 48px；设备 mockup 压缩；功能网格 2 列。|
| 台式机 | 1024–1280px | 全屏首屏 h1 64px；完整 MacBook + iPhone 组合图；功能网格 3 列。|
| 宽屏 | > 1280px | 内容高度限制在 1200px。|

### 触摸目标
- 主操作按钮高度为 40px ——符合 WCAG AA 标准，并为 AAA 标准预留了间距。
- 搜索输入框 44px — 字重为 AAA。

### 压缩策略
- 视口宽度低于 768px 时，顶部导航收起为汉堡菜单。
- 设备 mockup MacBook + iPhone 在移动端收缩为单个 iPhone 预览。
- 功能网格：3-up → 2-up → 1-up。
- 生态系统卡片网格：8 列 → 4 列 → 3 列 → 2 列。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 每次只调整一个组件。
2. CTA 默认为 `{rounded.md}`（8px）。卡片使用 `{rounded.lg}`（12px）。
3. 变体作为独立条目存在。
4. 统一使用 `{token.refs}`，不直接写入十六进制色值。
5. 不记录悬停状态。
6. Inter 600 用于显示，Inter 400 用于正文。JetBrains Mono 用于代码。
7. 黑色是唯一的 CTA 颜色；文本链接蓝色仅限内联使用。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- Inter 和 JetBrains Mono 均可免费使用——无授权问题。
- 动画时长（设备 mockup 平移、首屏入场）超出范围。
- 应用内界面（EAS 仪表盘交互、Expo Go 模拟器）仅部分通过营销 mockup 捕获。
- 超出聚焦范围的表单验证状态在捕获界面中不可见。

## 设计词元原值

```yaml
---
version: alpha
name: Expo-design-analysis
description: A React Native developer-platform whose marketing site reads like a quietly-confident infrastructure brand. The base canvas is pure white with a soft sky-blue gradient atmospheric wash behind the hero; near-black ink (`#171717`) carries body and display alike. The single brand voltage is **pure black** (`#000000`) for primary CTAs — minimal and editorial-feeling, paired with a small blue text-link accent (`#0d74ce`) reserved for inline body links. Type pairs Inter at modest weights (display 600, body 400) with JetBrains Mono on every code surface. The brand's strongest visual signature is the **device-mockup hero** — a centered MacBook + iPhone composite showing real Expo dev surfaces — over the gradient sky wash.

colors:
  primary: "#000000"
  primary-active: "#1a1a1a"
  text-link: "#0d74ce"
  text-link-secondary: "#476cff"
  ink: "#171717"
  body: "#60646c"
  body-strong: "#171717"
  muted: "#999999"
  muted-soft: "#cccccc"
  hairline: "#f0f0f3"
  hairline-soft: "#f5f5f7"
  hairline-strong: "#dcdee0"
  canvas: "#ffffff"
  canvas-soft: "#fafafa"
  surface-card: "#ffffff"
  surface-strong: "#f0f0f3"
  surface-dark: "#171717"
  surface-dark-elevated: "#1a1a1a"
  on-primary: "#ffffff"
  on-dark: "#ffffff"
  on-dark-soft: "#b0b4ba"
  gradient-sky-light: "#cfe7ff"
  gradient-sky-mid: "#a8c8e8"
  accent-warning: "#ab6400"
  accent-preview: "#8145b5"
  accent-link-bright: "#47c2ff"
  semantic-error: "#eb8e90"
  semantic-success: "#16a34a"

typography:
  display-mega:
    fontFamily: "'Inter', -apple-system, system-ui, sans-serif"
    fontSize: 64px
    fontWeight: 600
    lineHeight: 1.05
    letterSpacing: -1.92px
  display-xl:
    fontFamily: "'Inter', sans-serif"
    fontSize: 48px
    fontWeight: 600
    lineHeight: 1.1
    letterSpacing: -1.44px
  display-lg:
    fontFamily: "'Inter', sans-serif"
    fontSize: 36px
    fontWeight: 600
    lineHeight: 1.15
    letterSpacing: -1.08px
  display-md:
    fontFamily: "'Inter', sans-serif"
    fontSize: 28px
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: -0.84px
  display-sm:
    fontFamily: "'Inter', sans-serif"
    fontSize: 22px
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: -0.5px
  title-md:
    fontFamily: "'Inter', sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  title-sm:
    fontFamily: "'Inter', sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  body-md:
    fontFamily: "'Inter', sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-sm:
    fontFamily: "'Inter', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  caption:
    fontFamily: "'Inter', sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  caption-uppercase:
    fontFamily: "'Inter', sans-serif"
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
    fontFamily: "'Inter', sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.0
    letterSpacing: 0
  nav-link:
    fontFamily: "'Inter', sans-serif"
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
  xxl: 24px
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
  section: 96px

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
    textColor: "{colors.text-link}"
    typography: "{typography.button}"
  hero-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-mega}"
    padding: 96px
  device-mockup-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    padding: 0
  feature-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.title-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  feature-card-dark:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  workflow-step-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.body}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 20px
  workflow-step-icon:
    backgroundColor: "{colors.surface-strong}"
    rounded: "{rounded.md}"
    size: 32px
  code-block:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.code}"
    rounded: "{rounded.lg}"
    padding: 20px
  ide-mockup-card:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.lg}"
    padding: 0
  pricing-tier-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 32px
  pricing-tier-featured:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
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
  ecosystem-tile:
    backgroundColor: "{colors.surface-card}"
    rounded: "{rounded.md}"
    size: 64px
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
  footer-light:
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
