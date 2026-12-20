# Airtable · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　浅底网格保证字段整齐，彩色标签让同一条记录在表格和看板里都容易辨认。

Airtable 的营销界面呈现出低调的编辑风格。整体氛围是白色画布、深色文字、充足的留白，以及接近黑色的胶囊型 CTA 按钮——除非某个部分需要突出，否则没有任何元素争夺注意力。品牌张力并非来自渐变或强调色块，而是来自每两到三屏中出现的 **全屏覆盖的签名卡片**，使用 `{colors.signature-coral}`、`{colors.signature-forest}`、`{colors.surface-dark}` 字体，突出长滚动解释页的视觉重点。在这些签名卡片之间，页面阅读起来如同印刷杂志：一个标题、辅助文案、一组小图像，再配上呼吸空间。

字体风格采用 Haas Grotesk，中等字重（显示标题用 400，副标题和按钮用 500）。显示标题的粗细从不超过 500 —— 强调来自尺寸和色彩对比，而非字重。正文始终保持 14px / 400。定价页面拥有自己的语言体系：**Inter Display** 采用不寻常的中等字重（475 / 575），以及 **胶囊形状的按钮**（`{rounded.pill}`），这些元素仅出现在本页面，构成一个刻意的子系统，传达“本页面聚焦商业精准性”的信息。

**关键特性：**
- 主操作按钮使用 `{colors.primary}`（近黑墨色）搭配白字，圆角为 `{rounded.lg}`（12px）。它要传达明确、果断的操作意图，不能仅作装饰。
- 次级操作按钮为 `{colors.canvas}` 按钮，文字为 `{colors.ink}`，并带有细线描边。二者共同构成 Airtable 的标志性按钮组合。
- 首屏为白色背景。没有大气渐变，没有网格，也没有背景装饰。品牌力源自字体与按钮在干净空白空间中的呈现。
- 品牌张力体现在 **标志性界面卡片** 中：`{colors.signature-coral}`、`{colors.signature-forest}` 和 `{colors.surface-dark}` 每几屏都会完整展示产品信息。
- 演示卡片网格中，产品界面片段以 `{colors.signature-peach}`、`{colors.signature-mint}`、`{colors.signature-cream}` 及其他暖色调柔和背景呈现。
- 首屏节奏：白色画布 → 珊瑚色签名卡片 → 白色正文 → 米色提示带 → 深海军绿色主操作按钮 → 浅灰色操作横幅 → 底部栏。每次签名界面之间，画布都会重置。
- 圆角具有层级结构：`{rounded.lg}` (12px) 用于主操作按钮和大型签名卡片，`{rounded.md}` (10px) 用于内容卡片和演示网格，`{rounded.sm}` (6px) 用于输入框，`{rounded.full}` 用于图标按钮。定价按钮跳转至 `{rounded.pill}`，以标示其为独立语系。
- 垂直节奏在主要区块之间为 `{spacing.section}` (96px) —— 全页统一。

## 配色

> **中文导读**　先看主色 `#181d26`，再对照以下色值在背景、文字和操作中的分工。`primary`（#181d26）、`primary-active`（#0d1218）、`ink`（#181d26）、`body`（#333840）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#181d26` | `主要操作` |
| `primary-active` | `#0d1218` | `主要操作` |
| `ink` | `#181d26` | `文字与图形` |
| `body` | `#333840` | `正文` |
| `muted` | `#41454d` | `次要信息` |
| `hairline` | `#dddddd` | `细边线` |
| `border-strong` | `#9297a0` | `专用色，参照下文` |
| `canvas` | `#ffffff` | `画布` |
| `surface-soft` | `#f8fafc` | `界面表面` |
| `surface-strong` | `#e0e2e6` | `界面表面` |
| `surface-dark` | `#181d26` | `界面表面` |
| `surface-dark-elevated` | `#1d1f25` | `界面表面` |
| `signature-coral` | `#aa2d00` | `专用色，参照下文` |
| `signature-forest` | `#0a2e0e` | `专用色，参照下文` |
| `signature-cream` | `#f5e9d4` | `专用色，参照下文` |
| `signature-peach` | `#fcab79` | `专用色，参照下文` |
| `signature-mint` | `#a8d8c4` | `专用色，参照下文` |
| `signature-yellow` | `#f4d35e` | `专用色，参照下文` |
| `signature-mustard` | `#d9a441` | `专用色，参照下文` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `link` | `#1b61c9` | `链接` |
| `link-active` | `#1a3866` | `链接` |
| `info` | `#254fad` | `专用色，参照下文` |
| `info-border` | `#458fff` | `专用色，参照下文` |
| `success` | `#006400` | `成功` |
| `success-border` | `#39bf45` | `成功` |
| `pricing-ink` | `#1d1f25` | `专用色，参照下文` |

### 品牌与强调色
- **主色** (`{colors.primary}` — #181d26)：品牌主色调。用于主操作按钮背景、h1/h2 显示字体以及 `{component.surface-dark}` 区域。并非“蓝色，再变黑色”——黑色在整个营销体系中就是主色。
- **主色激活态** (`{colors.primary-active}` — #0d1218)：主按钮的按下状态。

### 界面底色
- **画布** (`{colors.canvas}` — #ffffff)：页面默认背景；所有内容区块的基底。
- **界面柔和色** (`{colors.surface-soft}` — #f8fafc)：标签式功能卡片和主打定价层级。
- **界面强烈色** (`{colors.surface-strong}` — #e0e2e6)：靠近底部的浅灰色“开始使用 Airtable”操作横幅。
- **深色底面**（`{colors.surface-dark}` — #181d26）：用于页面中部的深海军绿色 CTA 卡片（例如“通往 10× 每一位组织成员的路径”）。
- **界面底色深抬升** (`{colors.surface-dark-elevated}` — #1d1f25): 文章页首屏背景，位于彩虹条叠加层之下。
- **极细线**（`{colors.hairline}` — #dddddd）：输入框边框、表格分隔线、次级按钮边框所采用的 1px 色调。

### 文字
- **墨色** (`{colors.ink}` — #181d26): 最强的文本——h1/h2展示字体及主按钮在浅色背景上的文字。其十六进制值与`{colors.primary}`相同，因为它们在文本和按钮层级上表达的是相同角色。
- **正文** (`{colors.body}` — #333840): 默认的行文本颜色。
- **弱化色** (`{colors.muted}` — #41454d): 页脚链接、面包屑导航、图注。
- **边框强** (`{colors.border-strong}` — #9297a0): 禁用次级按钮上的 1px 边框颜色。
- **在主色 / 在深色背景上** (`{colors.on-primary}` — #ffffff): 主按钮和深色背景上的文字颜色。

### 签名卡片界面底色
这些颜色承载着Airtable的品牌张力。它们以全屏、全卡片的形式呈现——从不作为小元素上的强调色。
- **珊瑚色** (`{colors.signature-coral}` — #aa2d00): 首页最大的签名卡片（“以原型速度生产应用”）。全屏深珊瑚色背景，白色文字。
- **森林** (`{colors.signature-forest}` — #0a2e0e): 用于首页演示网格集群的深绿色标志性卡片。
- **米色** (`{colors.signature-cream}` — #f5e9d4): 米色提示条（“通往组织中每位成员的 10× 路径”）—— 一种柔和的米黄色背景，包含深色文字和产品 UI 元素。
- **桃色** (`{colors.signature-peach}` — #fcab79)，**薄荷绿** (`{colors.signature-mint}` — #a8d8c4)，**黄色** (`{colors.signature-yellow}` — #f4d35e)，**芥末黄** (`{colors.signature-mustard}` — #d9a441): 演示卡片背景，承载多卡片网格区域内的小型产品 UI 片段。

### 语义色
- **链接**（`{colors.link}` — #1b61c9）：用于正文中的行内链接和锚文本。按下时加深为 `{colors.link-active}`（#1a3866）。虽然 CSS 变量名为 `--theme_button-background-primary`，该颜色**不用于**主按钮，仅表示链接。
- **信息** (`{colors.info}` — #254fad) 和 **信息边框** (`{colors.info-border}` — #458fff): 行内信息标签和聚焦输入框的轮廓。
- **成功** (`{colors.success}` — #006400) 和 **成功边框** (`{colors.success-border}` — #39bf45): 确认状态。

## 字体排版

> **中文导读**　标题样张使用 `Haas Groot Disp, Haas, sans-serif`，字号 `48px`，字重 `500`，行高 `1.1`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `Haas Groot Disp, Haas, sans-serif` | `48px` | `500` | `1.1` | `0` |
| `display-lg` | `Haas Groot Disp, Haas, sans-serif` | `40px` | `400` | `1.2` | `0` |
| `display-md` | `Haas Groot Disp, Haas, sans-serif` | `32px` | `400` | `1.2` | `0` |
| `title-lg` | `Haas, sans-serif` | `24px` | `400` | `1.35` | `0.12px` |
| `title-md` | `Haas Groot Disp, Haas, sans-serif` | `20px` | `400` | `1.5` | `0` |
| `title-sm` | `Haas, sans-serif` | `18px` | `500` | `1.4` | `0` |
| `label-md` | `Haas, sans-serif` | `16px` | `500` | `1.4` | `0` |
| `button` | `Haas, sans-serif` | `16px` | `500` | `1.4` | `0` |
| `body-md` | `Haas, sans-serif` | `14px` | `400` | `1.25` | `0` |
| `caption` | `Haas, sans-serif` | `14px` | `500` | `1.35` | `0.16px` |
| `legal` | `Haas, sans-serif` | `13.12px` | `600` | `1.2` | `0` |
| `pricing-display` | `Inter Display, system-ui, sans-serif` | `44.8px` | `475` | `1.1` | `0` |
| `pricing-section` | `Inter Display, system-ui, sans-serif` | `28px` | `475` | `1.2` | `0` |
| `pricing-card-title` | `Inter Display, system-ui, sans-serif` | `20px` | `475` | `1.3` | `0` |

### 字体族
系统使用 **Haas / Haas Groot Disp**（Airtable 授权的显示字体与文本字体）。Haas Groot Disp 适用于显示尺寸（h1 / h2）；Haas Grotesk 适用于 24px 及以下所有尺寸。备用字体层级依次为 `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Oxygen, Ubuntu, Cantarell, "Fira Sans", "Droid Sans", "Helvetica Neue", sans-serif`。

价格界面采用独立的**Inter Display**字栈，字重为中等（475 / 575）——一个明确的子系统，传达商业精准性。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 48px | 500 | 1.1 | 0 | 文章页 h2 — 二级编辑标题 |
| `{typography.display-lg}` | 40px | 400 | 1.2 | 0 | 首页 h1 主视觉 |
| `{typography.display-md}` | 32px | 400 | 1.2 | 0 | 平台页 h2 — 特性区域标题 |
| `{typography.title-lg}` | 24px | 400 | 1.35 | 0.12px | 栏目标题 |
| `{typography.title-md}` | 20px | 400 | 1.5 | 0 | 选项卡特性卡片中的子栏目标题 |
| `{typography.title-sm}` | 18px | 500 | 1.4 | 0 | 文章卡片标题 |
| `{typography.label-md}` | 16px | 500 | 1.4 | 0 | 演示卡片标题，列表标签 |
| `{typography.button}` | 16px | 500 | 1.4 | 0 | 标准 CTA 按钮标签 |
| `{typography.body-md}` | 14px | 400 | 1.25 | 0 | 正文内容，页脚链接，顶部导航项 |
| `{typography.caption}` | 14px | 500 | 1.35 | 0.16px | 浅色字幕和元信息文本 |
| `{typography.legal}` | 13.12px | 600 | 1.2 | 0 | 隐私政策/法律 CTA 按钮 |
| `{typography.pricing-display}` | 44.8px | 475 | 1.1 | 0 | 价格页 h1 |
| `{typography.pricing-section}` | 28px | 475 | 1.2 | 0 | 价格页区域标题 |
| `{typography.pricing-card-title}` | 20px | 475 | 1.3 | 0 | 价格层级卡片的计划名称 |

### 排版原则
Haas 的展示文字偏好 400 字重，即使是 40px 的 h1 也**不加粗**。重点靠字号、色彩对比和标志性的卡片底色体现。副标题、按钮和文章标题需要强调时用 500，编辑正文不用 600 或 700。只有 `{typography.legal}` 使用真正的粗体（600），可见粗体留给服务条款页面，营销页面不用。

价格页子系统使用 Inter Display 字体 `font-weight: 475` —— 一种介于常规（400）与中等（500）之间的自定义中等字重，以可变字体形式提供。

### 关于字体替代方案
若 Haas Groot Disp 和 Haas Grotesk 无法使用，**Inter Display**（可变字体）是两者最接近的开源替代方案 —— 将行高向下调整约 5%，以匹配 Haas 更紧凑的顶线高度。在价格页子系统中，直接使用 Inter Display。在 macOS / iOS 上，**system-ui** 足够；在 Windows 上，字体链会降级至 Segoe UI，这是一种可用但略显冷调的替代方案。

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
| `section` | `96px` |

### 间距系统
- **基础单位：** 4px（所有间距均对齐至 4 的倍数）。
- **令牌：** `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 24px · `{spacing.xl}` 32px · `{spacing.xxl}` 48px · `{spacing.section}` 96px。
- **首屏间距（垂直）：** `{spacing.section}` (96px) 是通用的垂直节奏常量 — 每个页面上的所有主要编辑区块均采用 96px 顶部 + 96px 底部内部间距。
- **卡片内部间距：** `{spacing.xl}` (32px) 用于标签式功能卡片和定价层级卡片；`{spacing.xxl}` (48px) 用于签名珊瑚色 / 森林色 / 深色卡片内部；`{spacing.lg}` (24px) 用于米色提示卡片和演示网格卡片。
- **栏间距：** `{spacing.lg}` (24px) 用于 3 列网格中的卡片之间；`{spacing.md}` (16px) 用于更密集的Logo条和页脚列之间的栏间距。

### 网格与容器
- **最大内容宽度：** 约 1280px 居中，左右预留 `{spacing.xxl}` (48px) 的水平空间。
- **正文内容：** 在大断点处为单列 8/12，在移动端收缩为单列。
- **演示卡片网格：** 在桌面端为 3 或 4 列，平板端为 2 列，移动端为 1 列。卡片尺寸在网格内刻意不均匀，以避免呈现统一的“规格表”感。
- **Logo条：** 在桌面端为单行 6 种单色合作伙伴Logo；在移动端转为 3 列排列。

### 空白空间设计哲学
Airtable 将空白空间作为主要的视觉氛围工具。首屏主视觉部分在标题与副标题配对之上和之下，均留有 96px+ 的纯空白空间，该空白区域中不添加任何装饰。主视觉刻意保持平静——没有渐变、没有极光、没有背景网状纹理。系统相信仅靠空白空间即可完成视觉框定。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 平面 | 无阴影，无边框 | 正文区域、顶部导航、页脚 |
| 轻柔的细线边框 | 1px `{colors.hairline}` 边框 | 输入框、次级导航轨道、对比表格分隔线、次级按钮 |
| 按钮静止态 | 带有微弱蓝色色调光晕的柔和下压效果，透明度较低 | 主操作按钮（蓝色调源自链接颜色，作为深色按钮下微弱的强调色呈现） |
| 按钮聚焦态 | 在较高透明度下呈现外层 2px 蓝色环 | 主操作按钮的键盘聚焦状态 |
| 卡片平面态 | 无阴影；依赖与界面底色之间的色彩对比 | 特色珊瑚色/森林绿/深色卡片、米色提示框、演示网格卡片 |

层级设计哲学是**色块优先，阴影其次**。阴影极简；深度通过白色画布与标志性表面卡片之间的对比来体现。营销系统中不存在任何软光晕 / 大气阴影 / 重层级的语言。

### 装饰性深度
- **垂直彩虹条纹**仅出现在文章首屏主视觉中——多色垂直条带置于 `{colors.surface-dark-elevated}` 上。这是一种单页处理，非系统级标志性设计。
- 演示卡片网格采用**摄影式深度**：每张卡片均包含真实产品 UI 截图或原型图，通过可读的视觉元素密度来营造深度，而非依赖装饰性效果。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（2px）、`sm`（6px）、`md`（10px）、`lg`（12px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `2px` |
| `sm` | `6px` |
| `md` | `10px` |
| `lg` | `12px` |
| `pill` | `9999px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 2px | Cookie 同意及法律 CTA 按钮 — 系统必需表面 |
| `{rounded.sm}` | 6px | 文本输入框，小型内联按钮 |
| `{rounded.md}` | 10px | 次要内容卡片，文章卡片，米色提示框 |
| `{rounded.lg}` | 12px | 主操作按钮，标志性表面卡片，带标签的功能卡片 |
| `{rounded.pill}` | 9999px | 价格页 CTA 按钮（子系统专属） |
| `{rounded.full}` | 9999px / 50% | 圆形图标按钮，头像表面 |

### 摄影几何
产品 UI 截图在演示卡片网格中保留原生宽高比（通常为 4:3 或 16:10），并裁剪进 `{rounded.md}` 容器内。首屏主视觉插图横向溢出，无圆角。文章卡片缩略图使用 16:9，带有 `{rounded.md}` 圆角。评论中的头像使用 `{rounded.full}`（完美圆形）。价格对比表图片保持矩形，无圆角。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“排期表转看板”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.lg} · 内边距 16px 24px` |
| `button-primary-active` | `背景色 {colors.primary-active} · 文字色 {colors.on-primary} · 圆角 {rounded.lg}` |
| `button-secondary` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.lg} · 内边距 16px 24px` |
| `button-secondary-on-dark` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.lg} · 内边距 16px 24px` |
| `button-legal` | `背景色 {colors.link} · 文字色 {colors.on-primary} · 排版 {typography.legal} · 圆角 {rounded.xs} · 内边距 12px 10px` |
| `button-icon-circular` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.full} · size 40px` |
| `button-pricing-pill` | `背景色 {colors.canvas} · 文字色 {colors.pricing-ink} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 12px 24px` |
| `text-link` | `背景色 transparent · 文字色 {colors.link} · 排版 {typography.body-md}` |
| `top-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 高度 64px` |
| `hero-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-lg} · 内边距 96px` |
| `signature-coral-card` | `背景色 {colors.signature-coral} · 文字色 {colors.on-primary} · 排版 {typography.display-md} · 圆角 {rounded.lg} · 内边距 48px` |
| `signature-forest-card` | `背景色 {colors.signature-forest} · 文字色 {colors.on-primary} · 排版 {typography.display-md} · 圆角 {rounded.lg} · 内边距 48px` |
| `hero-card-dark` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.display-md} · 圆角 {rounded.lg} · 内边距 48px` |
| `feature-card-tabbed` | `背景色 {colors.surface-soft} · 文字色 {colors.ink} · 排版 {typography.title-lg} · 圆角 {rounded.lg} · 内边距 32px` |
| `cream-callout-card` | `背景色 {colors.signature-cream} · 文字色 {colors.ink} · 排版 {typography.title-lg} · 圆角 {rounded.md} · 内边距 24px` |
| `demo-grid-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.label-md} · 圆角 {rounded.md} · 内边距 16px` |
| `logo-strip` | `背景色 {colors.canvas} · 文字色 {colors.muted} · 排版 {typography.body-md} · 内边距 32px` |
| `article-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.title-sm} · 圆角 {rounded.md} · 内边距 16px` |
| `topic-filter-rail` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-md} · 宽度 240px` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 12px 16px · 高度 44px` |
| `text-input-focus` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.sm}` |
| `pricing-tier-card` | `背景色 {colors.canvas} · 文字色 {colors.pricing-ink} · 排版 {typography.pricing-card-title} · 圆角 {rounded.md} · 内边距 32px` |
| `pricing-tier-card-featured` | `背景色 {colors.surface-soft} · 文字色 {colors.pricing-ink} · 排版 {typography.pricing-card-title} · 圆角 {rounded.md} · 内边距 32px` |
| `pricing-comparison-row` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-md} · 内边距 12px` |
| `cta-band-light` | `背景色 {colors.surface-strong} · 文字色 {colors.ink} · 排版 {typography.display-md} · 圆角 {rounded.lg} · 内边距 48px` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-md} · 内边距 64px` |

> **未记录悬停状态。** 根据全局无悬停政策（步骤 6），以下每个组件规格仅记录默认状态和激活/按下状态。变体作为 `components:` 前置内容中的独立条目存在。

**`top-nav`** — 一个高为 64px 的白色条形，固定在每页顶部。Airtable 品牌标识位于左侧；主水平菜单（平台、解决方案、资源、企业、定价）位于左中部，使用 `{typography.body-md}`；右侧区域包含“预约演示”的轮廓链接、“免费注册”`{component.button-primary}` 和“登录”文本链接。导航在所有页面均保持浅色，Airtable 不会在深色区域反转导航。

### 按钮

**`button-primary`** — 标志性的主操作按钮。背景 `{colors.primary}`（近黑色），文字 `{colors.on-primary}`，字型 `{typography.button}`，内边距 16px × 24px，圆角 `{rounded.lg}` (12px)。这是在每个首屏主视觉中可见的“免费开始”/“免费注册”按钮，风格自信且具有最终性——并非装饰性——因此系统使用极为克制（每个视口仅一个）。
- 激活状态：`button-primary-active` 变为 `{colors.primary-active}`（#0d1218）。

**`button-secondary`** — 白色描边按钮（例如“预约演示”）。背景 `{colors.canvas}`，文字 `{colors.ink}`，字型 `{typography.button}`，圆角 `{rounded.lg}` (12px)，1px 线条描边。与 `{component.button-primary}` 并列，作为“较不积极”的选择。

**`button-secondary-on-dark`** — 与 `{component.button-secondary}` 相同形状，但用于标志性的珊瑚色/森林色/深色背景界面。背景 `{colors.canvas}`，文字 `{colors.ink}` —— 白色按钮在深色背景上保持白色，因为系统在营销网站上从未采用半透明深色风格进行反色处理。

**`button-pricing-pill`** — 价格页的主操作按钮系列。背景 `{colors.canvas}`，文字 `{colors.pricing-ink}`，圆角 `{rounded.pill}` (9999px)，内边距 12px × 24px。这是营销系统中唯一出现胶囊形状的地方。将其视为价格子系统信号的一部分。

**`button-legal`** — Cookie-consent 和法律声明栏的按钮。背景 `{colors.link}`，文字 `{colors.on-primary}`，字体 `{typography.legal}`（13.12px / 600），圆角 `{rounded.xs}`（2px），内边距 12px × 10px。2px 的圆角和 600 的字重表明“这是一个必需的系统界面”，而非设计的品牌界面。

**`button-icon-circular`** — 40px × 40px 的圆形按钮，背景为 `{colors.canvas}`，细线边框，带有 `{colors.ink}` 图标。用于轮播控件、“分享”和“返回”操作。

**`text-link`** — 正文中链接，使用 `{colors.link}`（#1b61c9，实际链接的蓝色）。默认无下划线。字体继承 `{typography.body-md}`。

### 卡片与容器

**`hero-band`** — 全页宽度的白色画布首屏主视觉。无界面卡片，无边框，无阴影，无大气渐变——仅包含标题、副标题，以及主按钮和次按钮组合，置于 96px 的空白空间中。垂直内边距 `{spacing.section}`（96px）。

**`signature-coral-card`** — 首页上的大尺寸全屏珊瑚色卡片（“以原型速度生产应用”）。背景 `{colors.signature-coral}`（#aa2d00，深珊瑚色/氧化红色），文字 `{colors.on-primary}`，圆角 `{rounded.lg}`（12px），内部内边距 `{spacing.xxl}`（48px）。包含一个 h2 文字 `{typography.display-md}`，辅助文案 `{typography.body-md}`，以及 `{component.button-secondary-on-dark}` 作为 CTA。

**`signature-forest-card`** — 一个深绿色的签名卡片（`{colors.signature-forest}` — #0a2e0e），作为首页珊瑚色卡片的演示网格兄弟组件使用。

**`hero-card-dark`** — 中间页的深海军绿色 CTA 卡（例如“通往组织中每位成员的 10× 路径”）。背景 `{colors.surface-dark}` (#181d26)，文字 `{colors.on-dark}`，圆角 `{rounded.lg}` (12px)，内部内边距 `{spacing.xxl}` (48px)。颜色与 `{colors.primary}` 相同，因为该系统将墨色同时用作文字颜色和标志性深色背景。

**`feature-card-tabbed`** — 浅米色卡片（例如：首页“Coke / Pelosi / Conde Nast / Time Inc”选项卡式功能卡片）。背景 `{colors.surface-soft}`，圆角 `{rounded.lg}` (12px)，内部内边距 `{spacing.xl}` (32px)。左侧轨道承载垂直堆叠的选项卡标签，使用 `{typography.title-md}` 字体；右侧面板展示当前选项卡的内容（插图 + 正文 + 小型CTA）。

**`cream-callout-card`** — 米色突出卡片 (`{colors.signature-cream}`)。圆角 `{rounded.md}` (10px)，内部内边距 `{spacing.lg}` (24px)。承载产品UI片段或数据突出信息——比深色/珊瑚色签名卡片更柔和，但仍是一种明确的品牌表面。

**`demo-grid-card`** — 用于每页多卡片网格中，以突出页面结构。背景 `{colors.canvas}` 或其中一个演示网格底色 (`{colors.signature-peach}`, `{colors.signature-mint}`, `{colors.signature-yellow}`, `{colors.signature-mustard}`)，圆角 `{rounded.md}` (10px)，内部内边距 `{spacing.md}` (16px)。每张卡片框住一个产品UI片段。卡片高度刻意变化，以避免产生统一的“规格表”感。

**`logo-strip`** — 水平单色合作伙伴Logo行（HBO、Netflix、Amazon、Time、Conde Nast）。Logo 使用 `{colors.muted}` 字重，背景为 `{colors.canvas}`，垂直内边距为 `{spacing.xl}`（32px）。桌面端为 6 个Logo，移动端为 3 个。

**`article-card`** — 文章页面上的热门故事网格。背景为 `{colors.canvas}`，圆角为 `{rounded.md}`（10px），内部内边距为 `{spacing.md}`（16px）。每个卡片包含一个彩色插图缩略图（16:9），一个小型大写分类标签，一个 `{typography.title-sm}` 标题，以及一行元信息。桌面端显示 3 个及以上。

**`topic-filter-rail`** — 文章页面左侧的侧栏。240px 宽，`{colors.canvas}` 背景色，`{typography.body-md}`，垂直分组的类别标题（“营销”、“产品”、“项目管理”、“运营”），带有子项目符号。当前项带有小型数字计数徽章。

### 输入与表单

**`text-input`** — 标准文本输入框。背景色 `{colors.canvas}`，文字颜色 `{colors.ink}`，输入类型 `{typography.body-md}`，圆角 `{rounded.sm}`（6px），内边距 12px × 16px，高度 44px。1px 线条边框，颜色为 `{colors.hairline}`。

**`text-input-focus`** — 聚焦状态。边框变粗或变色为`{colors.info-border}`。

### 价格子系统

**`pricing-tier-card`** — 标准层级卡片。背景`{colors.canvas}`，文字`{colors.pricing-ink}`，计划名称使用`{typography.pricing-card-title}`字重，圆角`{rounded.md}`（10px），内部内边距`{spacing.xl}`（32px）。包含计划名称、价格区块（`{typography.pricing-display}`（44.8px / 475））、功能清单，以及底部的`{component.button-pricing-pill}`。

**`pricing-tier-card-featured`** — 特色层级（通常为“团队”或“企业”）。背景变为 `{colors.surface-soft}`。无强调边框，无徽章——背景色调的改变是唯一的信号。

**`pricing-comparison-row`** — 价格页底部长对比表格的每一行。左侧列显示标签；检查标记或数值分布在 4 计划列中。每行 12px 垂直内边距，行间以细线分隔。

### 导航变体

**`footer`** — 浅色背景 (`{colors.canvas}`)，桌面端覆盖“平台 / 解决方案 / 资源 / 学习 / 公司”子树的 6 列链接列表。垂直内边距 `{spacing.section}` 分配在上部链接区块和底部法律行之间。字体 `{typography.body-md}`。

**`cta-band-light`** — 位于页脚附近的“开始使用 Airtable”CTA 条。背景 `{colors.surface-strong}`（#e0e2e6），文字 `{colors.ink}`，圆角 `{rounded.lg}`（12px），内边距 `{spacing.xxl}`（48px）。包含一个 `{typography.display-md}` 字体的 h2 和一个 `{component.button-primary}`。

### 标志性组件

**文章垂直彩虹条主视觉** — 文章页的主视觉设计。多色垂直条带，宽度不一，置于 `{colors.surface-dark-elevated}` 上。h1 + 副标题 + CTA 集群位于条带上方的左上角居中位置。这是一个单页主视觉设计，而非系统级标志性组件——不得推广为多页模式。

## 设计建议与禁忌

> **中文导读**　应用到协作工具时，保持“白底彩色模块编排”的视觉层次。用于单图展览前，先复核信息密度与主操作的可见性。

### 做
- 保持 `{component.button-primary}` 接近黑色。品牌的主操作按钮是 `{colors.primary}`，而不是链接蓝色。混淆两者会使自信的首屏视觉变成困惑的。
- 每个视口仅保留一个 `{component.button-primary}` 作为主要操作。系统在品牌操作层级上设计为稀缺性。
- 使用 `{component.button-secondary}`（白色带细线描边）与 `{component.button-primary}` 自然搭配。二者组合构成 Airtable 的标志性按钮行。
- 信任留白作为首屏的氛围。首屏带状区域刻意保持平静——没有渐变、没有网状纹理、没有氛围背景。违背这一点会显得偏离品牌调性。
- 使用 `{component.signature-coral-card}`、`{component.signature-forest-card}` 和 `{component.hero-card-dark}` 来打破内容的单调性。这些是品牌的关键视觉时刻。
- 保持 `{component.demo-grid-card}` 在网格中的高度不一致。统一高度会像产品规格表。
- 将定价界面视为独立的语系：保持 `{typography.pricing-display}`、`{typography.pricing-card-title}` 和 `{component.button-pricing-pill}` 一起出现。将它们与 Haas Grotesk 按钮字体混合会破坏子系统的语感。
- 每个内容带均以 `{spacing.section}`（96px）的垂直内边距作为锚点。

### 不做
- 不要把 `{colors.link}`（#1b61c9）作为主按钮颜色。它是链接色。主按钮颜色是 `{colors.primary}`（#181d26，接近黑色）。将链接蓝色视为品牌操作是最常见的误解，尤其是在阅读 Airtable 的 CSS 变量时。
- 首屏主视觉不要添加渐变背景。Airtable 的首屏是白色，绝对不能变。Mesh、aurora、spotlight 渐变都看起来像是“另一个 SaaS 模板”——不是 Airtable。
- 不要加粗显示字重的字体。`{typography.display-xl}` 和 `{typography.display-lg}` 是故意设置为字重 400 / 500 —— 使用 700 会看起来像营销页模板。
- 不要在定价区域之外使用 `{rounded.pill}`。它是子系统信号，不是通用圆角选项。
- 不要在连续两个区块中重复相同的底色模式。编辑节奏依赖于韵律：白色 → 标志性卡片 → 白色 → 米色 → 深色 → 白色。连续两个白色会看起来像一篇排版博客。
- 不要在系统已编码之外增加悬停状态样式。系统仅定义了默认状态和激活/按下状态。
- 不要引入系统之外的额外强调色。系统已有的电压色系包含珊瑚、森林绿、深海军、米色、桃色、薄荷绿、黄色和芥末黄。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 768px | 单列正文；顶部导航折叠为汉堡菜单；演示网格下移至 1 列以上；标志性卡片保持全屏展示；logo 条折叠至 2 行 |
| 平板 | 768–1024px | 2及以上展示网格；顶部导航保持水平但更紧凑；奶油色提示卡片在 2 及以上时堆叠；价格对比表格变为水平滚动 |
| 台式机 | 1024–1440px | 3及以上展示网格（4及以上内容更紧凑）；顶部导航完整显示所有菜单项；价格层级卡片横向排列为 4 |
| 宽屏 | > 1440px | 与台式机相同，但外边距更大；内容最大宽度限制在约 1280px，页面增加外边距而非放大字体 |

### 触摸目标
- `{component.button-primary}` 及其兄弟元素渲染尺寸为 48 × 48px 最小值（16px 垂直内边距 + 16px 行高）——舒适地高于 WCAG AAA 的 44 × 44。
- `{component.button-icon-circular}` 恰好是 40 × 40px — 略低于 WCAG 推荐的 44，但居中的图标和圆点半径在视觉上进行了补偿。
- `{component.text-input}` 的高度是 44px。

### 压缩策略
- 顶部导航在小于 768px 时折叠为汉堡菜单；菜单以全屏弹窗形式展开，而非下拉菜单。
- 卡片网格通过减少列数而非缩小卡片尺寸来实现。
- `{component.feature-card-tabbed}` 在移动端将选项卡轨道重新堆叠到内容区域之上。
- 价格对比表格在小于 1024px 时转为水平滑动；四个计划标题保持可见，内容行滚动

### 图片行为
- 首屏主视觉的 UI 截图裁剪以适应其容器，而非放大缩放。
- 首屏插图在移动端扩展至全宽，丢失水平边距。
- 签名卡片图片（位于珊瑚色/森林色/深色卡片内）压缩至卡片宽度，不进行裁剪。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。直接引用其 YAML 键名（`{component.button-primary}`、`{component.signature-coral-card}`）。
2. 添加新组件时，首先决定它属于哪个子系统：主编辑系统（Haas，`{rounded.lg}`/`{rounded.md}`）还是定价子系统（Inter Display，`{rounded.pill}`）。
3. 已有组件的变体（`-active`、`-disabled`、`-focus`）作为独立条目存在于 `components:` 中——绝不以嵌套状态对象形式存在。
4. 在所有文本中提及颜色、圆角、排版角色或间距值时，一律使用 `{token.refs}`。十六进制代码最多仅出现在参考值旁边。
5. 从不记录悬停状态。系统仅记录默认状态和激活/按下状态。
6. 编辑后运行 `npx @google/design.md lint DESIGN.md` ——`broken-ref`、`contrast-ratio` 和 `orphaned-tokens` 警告会自动标记问题。
7. 对强调存疑时：优先使用更大的字体，再使用更粗的字体；签名表面卡片优先于实心强调色。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- 首屏主视觉中柔和色样演示网格界面底色（`{colors.signature-peach}`、`{colors.signature-mint}`、`{colors.signature-yellow}`、`{colors.signature-mustard}`）的精确十六进制值是通过截图像素采样推断得出的。部分产品发布可能会季节性地更换这些界面底色。
- 所有组件的悬停行为未被记录（根据全局无悬停政策）。
- 动画与过渡时长不在范围之内。
- 除 `text-input-focus` 之外的表单验证状态未被提取——输入框的错误和成功状态需要单独的表单页面来确认。
- 价格对比表中的勾选标记图标和列分隔线宽度仅在结构上被描述，未被正式定义为设计令牌。
- CSS 变量 `--theme_button-background-primary: #1b61c9` 存在于 `:root`，但在营销网站的任何位置均未作为主操作按钮颜色使用。它对应的是链接/信息色角色。此处记录以便未来提取时避免再次陷入误导性的变量命名问题。

## 设计词元原值

```yaml
---
version: alpha
name: Airtable-design-analysis
description: A sober, editorial workflow-software interface anchored on white canvas and dark-ink type, where brand voltage comes from full-bleed signature cards in coral, dark green, peach, and dark navy that punctuate long-scroll explainer pages. Primary actions use a near-black pill CTA; secondary actions sit in a white outlined button. Type runs Haas Grotesk in modest weights — never bold for its own sake.

colors:
  primary: "#181d26"
  primary-active: "#0d1218"
  ink: "#181d26"
  body: "#333840"
  muted: "#41454d"
  hairline: "#dddddd"
  border-strong: "#9297a0"
  canvas: "#ffffff"
  surface-soft: "#f8fafc"
  surface-strong: "#e0e2e6"
  surface-dark: "#181d26"
  surface-dark-elevated: "#1d1f25"
  signature-coral: "#aa2d00"
  signature-forest: "#0a2e0e"
  signature-cream: "#f5e9d4"
  signature-peach: "#fcab79"
  signature-mint: "#a8d8c4"
  signature-yellow: "#f4d35e"
  signature-mustard: "#d9a441"
  on-primary: "#ffffff"
  on-dark: "#ffffff"
  link: "#1b61c9"
  link-active: "#1a3866"
  info: "#254fad"
  info-border: "#458fff"
  success: "#006400"
  success-border: "#39bf45"
  pricing-ink: "#1d1f25"

typography:
  display-xl:
    fontFamily: "Haas Groot Disp, Haas, sans-serif"
    fontSize: 48px
    fontWeight: 500
    lineHeight: 1.1
    letterSpacing: 0
  display-lg:
    fontFamily: "Haas Groot Disp, Haas, sans-serif"
    fontSize: 40px
    fontWeight: 400
    lineHeight: 1.2
    letterSpacing: 0
  display-md:
    fontFamily: "Haas Groot Disp, Haas, sans-serif"
    fontSize: 32px
    fontWeight: 400
    lineHeight: 1.2
    letterSpacing: 0
  title-lg:
    fontFamily: "Haas, sans-serif"
    fontSize: 24px
    fontWeight: 400
    lineHeight: 1.35
    letterSpacing: 0.12px
  title-md:
    fontFamily: "Haas Groot Disp, Haas, sans-serif"
    fontSize: 20px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  title-sm:
    fontFamily: "Haas, sans-serif"
    fontSize: 18px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  label-md:
    fontFamily: "Haas, sans-serif"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  button:
    fontFamily: "Haas, sans-serif"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  body-md:
    fontFamily: "Haas, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.25
    letterSpacing: 0
  caption:
    fontFamily: "Haas, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.35
    letterSpacing: 0.16px
  legal:
    fontFamily: "Haas, sans-serif"
    fontSize: 13.12px
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: 0
  pricing-display:
    fontFamily: "Inter Display, system-ui, sans-serif"
    fontSize: 44.8px
    fontWeight: 475
    lineHeight: 1.1
    letterSpacing: 0
  pricing-section:
    fontFamily: "Inter Display, system-ui, sans-serif"
    fontSize: 28px
    fontWeight: 475
    lineHeight: 1.2
    letterSpacing: 0
  pricing-card-title:
    fontFamily: "Inter Display, system-ui, sans-serif"
    fontSize: 20px
    fontWeight: 475
    lineHeight: 1.3
    letterSpacing: 0

rounded:
  xs: 2px
  sm: 6px
  md: 10px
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
  section: 96px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.lg}"
    padding: 16px 24px
  button-primary-active:
    backgroundColor: "{colors.primary-active}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.lg}"
  button-secondary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.lg}"
    padding: 16px 24px
  button-secondary-on-dark:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.lg}"
    padding: 16px 24px
  button-legal:
    backgroundColor: "{colors.link}"
    textColor: "{colors.on-primary}"
    typography: "{typography.legal}"
    rounded: "{rounded.xs}"
    padding: 12px 10px
  button-icon-circular:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    size: 40px
  button-pricing-pill:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.pricing-ink}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 12px 24px
  text-link:
    backgroundColor: transparent
    textColor: "{colors.link}"
    typography: "{typography.body-md}"
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    height: 64px
  hero-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-lg}"
    padding: 96px
  signature-coral-card:
    backgroundColor: "{colors.signature-coral}"
    textColor: "{colors.on-primary}"
    typography: "{typography.display-md}"
    rounded: "{rounded.lg}"
    padding: 48px
  signature-forest-card:
    backgroundColor: "{colors.signature-forest}"
    textColor: "{colors.on-primary}"
    typography: "{typography.display-md}"
    rounded: "{rounded.lg}"
    padding: 48px
  hero-card-dark:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-md}"
    rounded: "{rounded.lg}"
    padding: 48px
  feature-card-tabbed:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.title-lg}"
    rounded: "{rounded.lg}"
    padding: 32px
  cream-callout-card:
    backgroundColor: "{colors.signature-cream}"
    textColor: "{colors.ink}"
    typography: "{typography.title-lg}"
    rounded: "{rounded.md}"
    padding: 24px
  demo-grid-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.label-md}"
    rounded: "{rounded.md}"
    padding: 16px
  logo-strip:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.muted}"
    typography: "{typography.body-md}"
    padding: 32px
  article-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.title-sm}"
    rounded: "{rounded.md}"
    padding: 16px
  topic-filter-rail:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-md}"
    width: 240px
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 12px 16px
    height: 44px
  text-input-focus:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sm}"
  pricing-tier-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.pricing-ink}"
    typography: "{typography.pricing-card-title}"
    rounded: "{rounded.md}"
    padding: 32px
  pricing-tier-card-featured:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.pricing-ink}"
    typography: "{typography.pricing-card-title}"
    rounded: "{rounded.md}"
    padding: 32px
  pricing-comparison-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-md}"
    padding: 12px
  cta-band-light:
    backgroundColor: "{colors.surface-strong}"
    textColor: "{colors.ink}"
    typography: "{typography.display-md}"
    rounded: "{rounded.lg}"
    padding: 48px
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-md}"
    padding: 64px
---
```
