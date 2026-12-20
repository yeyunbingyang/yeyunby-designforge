# Vercel · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　黑白工程网格强调版本与构建阶段。细线分隔任务，状态文字与圆点配合。

Vercel 是一个开发者平台品牌——该页面是部署仪表盘的营销界面，面向已熟悉语法的工程师撰写。它凭借网络上最简洁清晰的视觉系统确立了这一定位：近白色 `{colors.canvas-soft}` 正文背景，接近黑色 `{colors.ink}` 字体颜色，采用 200 级灰度，为每一条分隔线、边框和禁用状态赋予明确的层级差异。品牌仅在营销层面引入色彩，即使用多段渐变网格（`{colors.gradient-develop-start}` → `{colors.gradient-preview-end}` → `{colors.gradient-ship-start}` → 青色 / 紫色 / 金色）悬浮于氛围背景中，从未将其缩小为单一色块。该渐变即为全部装饰系统。

字体是第二个关键表达。品牌自研的几何无衬线字体（Geist）承担所有叙事性内容的显示、正文、按钮——在显示时采用 600 字重，在按钮中采用 500 字重，在正文部分采用 400 字重。配套的等宽字体（Geist Mono）用于技术标签：终端模拟界面、代码块，有时用于文件名标题。标题采用句子大小写，且具有强烈的负字距（`-2.4px` 在 48 px 首屏中），品牌从未正向设置字距，仅在等宽标签中使用大写。

面板采用四步梯度：`{colors.canvas}`（卡片使用纯白色），`{colors.canvas-soft}` 98%（页面正文区域），`{colors.canvas-soft-2}` 95%（偶尔的内嵌区域），`{colors.primary}`（深墨色近黑色，用于需要深色模式处理的区域作为反色带）。阴影极为细微——每个提升层级的卡片均采用由 `0px 1px 1px #00000005` + `0px 2px 2px #0000000a` + 内嵌边框叠加构成的堆叠阴影。卡片从不使用厚重的外阴影漂浮，而是通过细线边框与柔和光晕固定在页面上。

**关键特性：**
- 一个纯黑色墨迹的主操作按钮 `{colors.primary}` 负责所有转化目标，辅以白色在白色背景上的次级操作 `button-secondary`。品牌在营销CTA中使用 100 px 的胶囊形按钮，而在应用内导航按钮中采用紧凑的 6 px 正方形。
- 一种多段渐变网格（青蓝-品红-琥珀）是唯一的装饰性金属质感，用于首屏主视觉和功能带氛围背景中。这是品牌的核心视觉语言。
- 每个部分的标题和小标签均使用等宽字体 `{typography.caption-mono}` 或 `{typography.code}`；其余内容均采用几何无衬线字体。
- 轻微叠加阴影层级 — 三个偏移层，叠加 4-12 % 黑色不透明度 — 从不使用单一厚重的投影阴影。
- 一个完整的 100–1000 灰色 + 蓝色 + 红色 + 橙色 + 绿色 + 青色 + 紫色 + 粉色 色彩尺度作为系统令牌集存在，但营销界面仅使用 `100`、`1000` 和 `700` 级别色调；其余颜色保留在产品界面的系统令牌中。
- “活跃 CPU”定价节奏：`pricing-card` 在定价页上以 3 起步，`pricing-card-featured`（Pro 级别）极性反转为 `{colors.primary}`，与白色卡片兄弟元素形成对比。

## 配色

> **中文导读**　先看主色 `#171717`，再对照以下色值在背景、文字和操作中的分工。`primary`（#171717）、`on-primary`（#ffffff）、`ink`（#171717）、`body`（#4d4d4d）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#171717` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `ink` | `#171717` | `文字与图形` |
| `body` | `#4d4d4d` | `正文` |
| `mute` | `#888888` | `专用色，参照下文` |
| `hairline` | `#ebebeb` | `细边线` |
| `hairline-strong` | `#a1a1a1` | `细边线` |
| `canvas` | `#ffffff` | `画布` |
| `canvas-soft` | `#fafafa` | `画布` |
| `canvas-soft-2` | `#f5f5f5` | `画布` |
| `link` | `#0070f3` | `链接` |
| `link-deep` | `#0761d1` | `链接` |
| `link-bg-soft` | `#d3e5ff` | `链接` |
| `success` | `#0070f3` | `成功` |
| `error` | `#ee0000` | `错误` |
| `error-soft` | `#f7d4d6` | `错误` |
| `error-deep` | `#c50000` | `错误` |
| `warning` | `#f5a623` | `警告` |
| `warning-soft` | `#ffefcf` | `警告` |
| `warning-deep` | `#ab570a` | `警告` |
| `violet` | `#7928ca` | `专用色，参照下文` |
| `violet-soft` | `#d8ccf1` | `专用色，参照下文` |
| `violet-deep` | `#4c2889` | `专用色，参照下文` |
| `cyan` | `#50e3c2` | `专用色，参照下文` |
| `cyan-soft` | `#aaffec` | `专用色，参照下文` |
| `cyan-deep` | `#29bc9b` | `专用色，参照下文` |
| `highlight-pink` | `#ff0080` | `专用色，参照下文` |
| `highlight-magenta` | `#eb367f` | `专用色，参照下文` |
| `gradient-develop-start` | `#007cf0` | `渐变` |
| `gradient-develop-end` | `#00dfd8` | `渐变` |
| `gradient-preview-start` | `#7928ca` | `渐变` |
| `gradient-preview-end` | `#ff0080` | `渐变` |
| `gradient-ship-start` | `#ff4d4d` | `渐变` |
| `gradient-ship-end` | `#f9cb28` | `渐变` |
| `selection-bg` | `#171717` | `专用色，参照下文` |
| `selection-fg` | `#f2f2f2` | `专用色，参照下文` |

### 品牌与强调色
- **墨色** (`{colors.primary}` — `#171717`)：唯一的主操作按钮颜色。接近纯黑的墨色，承载所有注册胶囊按钮、所有页脚 CTA、深色带极性反转。在浅色背景上作为文本颜色使用。（源自 `--ds-gray-1000`。）
- **青色** (`{colors.cyan}` — `#50e3c2`)：品牌渐变中使用的标志性 mint 青色，应用于 Geist 系统 Spotlight 令牌内部。在首屏渐变停点中可见。
- **高亮粉** (`{colors.highlight-pink}` — `#ff0080`)：品牌的高亮品红，作为预览渐变对中的高饱和度停点使用。
- **紫色** (`{colors.violet}` — `#7928ca`)：深紫色，作为预览渐变的起始色，以及开发者控制台高亮中的使用色。
- **链接蓝** (`{colors.link}` — `#0070f3`)：品牌的主链接色，以及遗留的 `--geist-success` 语义色。

### 界面底色
- **画布** (`{colors.canvas}` — `#ffffff`): 纯白色卡片 / 对话框 / 弹窗的底面。
- **画布柔和** (`{colors.canvas-soft}` — `#fafafa`): 页面默认背景 — 98 % 白色。几乎每个区域都基于这个色调呈现。
- **画布柔和 2** (`{colors.canvas-soft-2}` — `#f5f5f5`): 用于“代码编辑器内部背景”、“模板卡片悬停状态”和“下拉菜单”的稍深嵌套底面。
- **细线** (`{colors.hairline}` — `#ebebeb`): 1 px 分隔线 — 表格行、卡片边框、输入框边框。
- **细线加强** (`{colors.hairline-strong}` — `#a1a1a1`): 500 级灰度，用于浅色带上的稍强分隔线，以及弱化文本颜色。

### 文字
- **墨色** (`{colors.ink}` — `#171717`): 所有轻色背景上的标题和正文段落。
- **正文** (`{colors.body}` — `#4d4d4d`): 次级文本 — 副标题、正文小字、导航链接非激活状态文本、页脚列正文。
- **弱色** (`{colors.mute}` — `#888888`): 最低优先级文本 — 占位文本、细小说明、低调标签。
- **主色上的文字** (`{colors.on-primary}` — `#ffffff`): 所有在 `{colors.primary}` 背景上的文字。

### 语义色
- **成功 / 链接** (`{colors.success}` — `#0070f3`): 品牌原有的成功指示色同时作为主要链接颜色。对于内联正文链接，悬停时显示可见下划线。
- **链接深色** (`{colors.link-deep}` — `#0761d1`): 内联链接的按下/已访问状态颜色。
- **Link Bg Soft** (`{colors.link-bg-soft}` — `#d3e5ff`): 用于“最新动态”胶囊式横幅和信息徽章的柔和粉蓝填充。
- **Error** (`{colors.error}` — `#ee0000`): 用于破坏性操作和表单错误的验证红色。
- **Error Soft** (`{colors.error-soft}` — `#f7d4d6`): 用于破坏性状态背景的柔和粉红填充。
- **Error Deep** (`{colors.error-deep}` — `#c50000`): 按下/深色破坏性状态。
- **Warning** (`{colors.warning}` — `#f5a623`): 警告/待处理状态指示。
- **Warning Soft** (`{colors.warning-soft}` — `#ffefcf`) / **Warning Deep** (`{colors.warning-deep}` — `#ab570a`): 背景与按下状态变体。

### 品牌渐变
品牌标志性装饰是一个三组渐变叠加：
- **Develop** (`{colors.gradient-develop-start}` `#007cf0` → `{colors.gradient-develop-end}` `#00dfd8`) — 用于标记“部署”/“开发”节奏的蓝到青色组合。
- **Preview** (`{colors.gradient-preview-start}` `#7928ca` → `{colors.gradient-preview-end}` `#ff0080`) — 用于“预览”表面的紫到粉组合。
- **Ship** (`{colors.gradient-ship-start}` `#ff4d4d` → `{colors.gradient-ship-end}` `#f9cb28`) — 用于“发布”表面的珊瑚到琥珀色组合。

当作为首屏氛围背景使用时，三组渐变会合并为一个单色多色网格渐变。将渐变视为一个整体对象——不得裁剪为单一颜色，不得重新排列色阶，不得缩小尺寸。仅用于首屏尺度。

## 字体排版

> **中文导读**　标题样张使用 `Geist, Inter, system-ui, -apple-system, sans-serif`，字号 `48px`，字重 `600`，行高 `48px`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `Geist, Inter, system-ui, -apple-system, sans-serif` | `48px` | `600` | `48px` | `-2.4px` |
| `display-lg` | `Geist, Inter, system-ui, -apple-system, sans-serif` | `32px` | `600` | `40px` | `-1.28px` |
| `display-md` | `Geist, Inter, system-ui, -apple-system, sans-serif` | `24px` | `600` | `32px` | `-0.96px` |
| `display-sm` | `Geist, Inter, system-ui, -apple-system, sans-serif` | `20px` | `600` | `28px` | `-0.6px` |
| `body-lg` | `Geist, Inter, system-ui, -apple-system, sans-serif` | `18px` | `400` | `28px` | `0px` |
| `body-md` | `Geist, Inter, system-ui, -apple-system, sans-serif` | `16px` | `400` | `24px` | `未指定` |
| `body-md-strong` | `Geist, Inter, system-ui, -apple-system, sans-serif` | `16px` | `500` | `24px` | `未指定` |
| `body-sm` | `Geist, Inter, system-ui, -apple-system, sans-serif` | `14px` | `400` | `20px` | `-0.28px` |
| `body-sm-strong` | `Geist, Inter, system-ui, -apple-system, sans-serif` | `14px` | `500` | `20px` | `-0.28px` |
| `caption` | `Geist, Inter, system-ui, -apple-system, sans-serif` | `12px` | `400` | `16px` | `未指定` |
| `caption-mono` | `Geist Mono, ui-monospace, SFMono-Regular, Menlo, Monaco, monospace` | `12px` | `400` | `16px` | `未指定` |
| `code` | `Geist Mono, ui-monospace, SFMono-Regular, Menlo, Monaco, monospace` | `13px` | `400` | `20px` | `未指定` |
| `button-md` | `Geist, Inter, system-ui, -apple-system, sans-serif` | `14px` | `500` | `20px` | `未指定` |
| `button-lg` | `Geist, Inter, system-ui, -apple-system, sans-serif` | `16px` | `500` | `24px` | `未指定` |

### 字体族
系统采用两种定制字体：

1. **一种定制的几何无衬线字体**（提取为 `Geist`）用于所有显示、正文、按钮、链接和标签。字重 400 / 500 / 600 为工作集；该字体从不出现在 700 或更重的字重中。显示尺寸采用强烈的负字距（`-2.4 px` 在 48 px 首屏，`-1.28 px` 在 32 px 段落）；正文保持中性或略负字距。
2. **一种定制的等宽字体**（提取为 `Geist Mono`）用于终端模拟、代码块和小型等宽标签——任何需要表达“技术性”的场景。仅在 400 字重下，12 至 13 px 范围内使用。字距中性。

一种紧凑型显示无衬线字体（`Space Grotesk`）作为第三种字体用于偶尔的编辑场景，但不会在任何捕获的界面中作为主要字体呈现。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 48px | 600 | 48px | -2.4px | 首屏标题（“在 AI 云上构建并部署。”）。|
| `{typography.display-lg}` | 32px | 600 | 40px | -1.28px | 段落标题（“你的前端已交付。”，“适用于所有工作负载的计算模型。”）。|
| `{typography.display-md}` | 24px | 600 | 32px | -0.96px | 卡片组标题、定价层级名称。|
| `{typography.display-sm}` | 20px | 600 | 28px | -0.6px | 行内显示的小标题。|
| `{typography.body-lg}` | 18px | 400 | 28px | 0 | 段落标题下方的引导段落。|
| `{typography.body-md}` | 16px | 400 | 24px | 0 | 正文段落。|
| `{typography.body-md-strong}` | 16px | 500 | 24px | 0 | 加粗的行内正文。|
| `{typography.body-sm}` | 14px | 400 | 20px | -0.28px | 次级正文、导航链接文字、按钮-md 标签。|
| `{typography.body-sm-strong}` | 14px | 500 | 20px | -0.28px | 导航 CTA 标签、表格行强调。|
| `{typography.caption}` | 12px | 400 | 16px | 0 | 页脚次级线条、徽章标签。|
| `{typography.caption-mono}` | 12px | 400 | 16px | 0 | 段落标题和标签说明需要技术语气的。|
| `{typography.code}` | 13px | 400 | 20px | 0 | 行内代码、终端模拟图、命令片段。|
| `{typography.button-md}` | 14px | 500 | 20px | 0 | 小尺寸 / 导航层级按钮标签。|
| `{typography.button-lg}` | 16px | 500 | 24px | 0 | 市场层级胶囊按钮标签。|

### 排版原则
- **负字距是品牌语调的一部分。** 屏幕尺寸使用激进的 `-2.4` 到 `-0.6` px 字距。恢复默认字距会破坏品牌一致性。
- **标题采用句首大写，句末加句号。** 例如“Build and deploy on the AI Cloud.”特意保留了末尾的句号，这也是品牌语气的一部分。
- **等宽字体仅用于技术层级。** 标题栏、代码块、终端模拟图。正文段落绝不使用等宽字体。
- **字重 600 是显示上限。** 几何无衬线字体从未达到 700 / 800。由于这一点，品牌呈现出更沉稳的系统感。

### 关于字体替代方案
两个主要字体为专有字体（专为品牌定制切割）。开源替代方案：
- **无衬线几何字体** — *Inter* (400 / 500 / 600) 在风格上最接近；`font-feature-settings: "ss01", "ss02"` 可启用几何变体。*Satoshi* 是可接受的次选。
- **等宽字体** — *JetBrains Mono* (400) 在 12 – 13 px 时匹配技术语调。*IBM Plex Mono* 是次佳选择。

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
| `2xl` | `40px` |
| `3xl` | `48px` |
| `4xl` | `64px` |
| `5xl` | `96px` |
| `6xl` | `128px` |
| `section` | `192px` |

### 间距系统
- **基础单位**：4 px。品牌的 `--geist-space` 令牌恰好为 4 px，所有捕获的值均为 4 的倍数。
- **令牌**：`{spacing.xxs}` 4 px · `{spacing.xs}` 8 px · `{spacing.sm}` 12 px · `{spacing.md}` 16 px · `{spacing.lg}` 24 px · `{spacing.xl}` 32 px · `{spacing.2xl}` 40 px · `{spacing.3xl}` 48 px · `{spacing.4xl}` 64 px · `{spacing.5xl}` 96 px · `{spacing.6xl}` 128 px · `{spacing.section}` 192 px。
- **节段内边距**：营销模块使用 `{spacing.4xl}` 到 `{spacing.5xl}` 的上/下边距。首屏模块扩展至 `{spacing.section}`，以给网格渐变留出空间。
- **卡片内部边距**：营销卡片位于 `{spacing.lg}` 到 `{spacing.xl}`；模板网格卡片保持更紧凑的 `{spacing.md}`，因为其处于更密集的网格中。
- **行内间距**：按钮行、导航行和标签行在兄弟元素之间使用 `{spacing.sm}` 到 `{spacing.md}`。品牌的 `--geist-gap` 恰好为 24 px。

### 网格与容器
- **最大宽度**：约 1400 px（`--ds-page-width`）；旧版 `--geist-page-width` 为 1200 px，仍出现在部分营销场景中。内容在桌面端水平间距为 `{spacing.lg}` 24 px，移动端为 `{spacing.md}` 16 px。
- **列模式**：
  - 三项功能介绍：桌面端 3 列，移动端 1 列，例如“网页应用、可组合商务、多租户平台”。
  - 胶囊标签栏：居中排成 5 列，共 `tab-ghost` 个胶囊标签。
  - 模板网格：桌面端 5 列，移动端调整为 1 列。
  - 定价方案：桌面端 3 列，中间方案采用反色。
  - 标识栏：单行排列，约可容纳 5 个标识。

### 空白空间设计哲学
网格渐变承担了大部分装饰作用；空白区域分隔各色带。节段间距充足——色带之间间距为 `{spacing.4xl}` 到 `{spacing.5xl}`，让渐变有呼吸空间。在卡片内，标题/段落堆叠紧凑（间距 `{spacing.xs}` 8 px），随后在 CTA 集群前留出更宽的间距。页面整体呈现精心设计的结构——大间距与紧凑内部并存，从不颠倒。

### 响应式策略

#### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 600px | 首屏主视觉堆叠；导航折叠为汉堡菜单；3及以上屏幕特征网格下移至 1列；标签胶囊行支持横向滚动。|
| 平板 | 600–959px | 3列网格下移至 2列；导航仍保持横向布局。|
| 台式机 | 960–1199px | 全部 3列网格布局；定价内容 3列显示。|
| 宽屏 | 1200–1399px | 容器内容宽度限制在 1400 px。|
| 超宽屏 | ≥ 1400px | 内容保持在 1400 px 中心对齐；色彩条从边缘到边缘延伸，但内容仍保持最大宽度。|

#### 触摸目标
`button-primary` 胶囊形按钮在导航场景下高度为 ~32 px，在营销场景下高度为 ~48 px。营销 CTA 在所有断点均满足 WCAG AAA 标准；导航按钮在移动端通过 `{spacing.xs}` 内边距扩大触控区域，以达到 44 × 44 px 的最小触控面积要求。

#### 压缩策略
- **导航**：桌面端显示完整的链接行，包含“询问 AI / 登录 / 注册”胶囊按钮。移动端折叠为 logo + 汉堡菜单，菜单以全屏覆盖形式展开。
- **首屏主视觉**：网格渐变保持居中；标题与正文在所有断点处垂直堆叠（该品牌不使用分屏主视觉模式）。
- **三功能行**：3列 → 2列 → 1列在上述断点处切换；卡片在所有视口下保持其 `{rounded.md}` 8 px 的形状。
- **定价卡片网格**：桌面端 3 列以上，移动端垂直堆叠，`pricing-card-featured` 始终居中。
- **模板网格**：5 列 → 3 列 → 2 列 → 1 列。每个 `template-card` 保持其 16:9 的宽高比。

#### 图片行为
- **网格渐变**：以内联 SVG 或画布绘制的渐变呈现；随首屏容器流畅缩放；永不裁剪，永不平铺。
- **客户Logo**：在Logo条中以单色SVG形式呈现；高度一致为 24 px。
- **代码编辑器示意图**：深色 `{colors.primary}` 矩形，内部渲染等宽文本；在布局层级中视为图像。
- **模板缩略图**：16:9 横向图在 `{rounded.md}` 卡片边框内；懒加载；占位状态保持一致的灰度色系。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 级别 0 — 平面 | 无阴影，无边框。 | 首屏带满屏显示，且深色区域反向呈现。 |
| 级别 1 — 内嵌细线 | `0 0 0 1px #00000014` 内嵌 1 px 边框。 | 默认卡片边框 — 品牌的通用“你可以看到这张卡片”的提示。 |
| 级别 2 — 轻微下压 | `0px 1px 1px #00000005, 0px 2px 2px #0000000a` 加上内嵌细线。 | 略微抬升的卡片（模板网格、营销卡片）。 |
| 级别 3 — 轻柔堆叠 | `0px 2px 2px #0000000a, 0px 8px 8px -8px #0000000a` 加上内嵌细线。 | “中等”层级的抬升效果 — 特性网格卡片。 |
| 等级 4 — 浮动堆叠 | `0px 2px 2px #0000000a, 0px 8px 16px -4px #0000000a` 加内嵌细线。| "大型" 层级 — 价格卡片、提示面板。|
| 等级 5 — 模态框 | `0px 1px 1px #00000005, 0px 8px 16px -4px #0000000a, 0px 24px 32px -8px #0000000f` 加内嵌细线。| 模态框/对话框表面及下拉菜单。|

该品牌使用 STACKED 阴影——多个小偏移层叠，以模拟自然光照——从未使用单一 8-px-模糊的通用下投阴影。始终添加内嵌的细线环，以确保卡片边缘清晰。

### 装饰性深度
- **网格渐变作为氛围深度**：首屏多停渐变是该品牌唯一的“氛围”效果——以平面 2-D 背景呈现，而非 3-D 图形。
- **极性反转的深色带作为节段深度**：将表面从 `{colors.canvas-soft}` 更改为 `{colors.primary}`（深墨色）是品牌在带之间最主要的深度提示。
- **内阴影 + 投影组合**：卡片结合内嵌 1 px 边框与多段式投影，产生“卡片置于页面上”的视觉效果，却不会显得材质厚重。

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
| `pill-sm` | `64px` |
| `pill` | `100px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 全屏覆盖的首屏/页脚带。|
| `{rounded.xs}` | 4px | 最紧凑的内嵌按钮 — `nav-cta-signup` 6-px-圆角按钮（映射至 `xs/sm`）。|
| `{rounded.sm}` | 6px | 品牌的 `--geist-radius` 令牌 — 应用内按钮、表单输入、下拉菜单的基础 UI 圆角。|
| `{rounded.md}` | 8px | 品牌的 `--geist-marketing-radius` 颜色令牌 — 用于功能卡片、模板卡片。|
| `{rounded.lg}` | 12px | 稍大的卡片边框（适用于定价卡片变体）。|
| `{rounded.xl}` | 16px | 最大的卡片边框 — 当卡片包含首屏大图时。|
| `{rounded.pill-sm}` | 64px | “AI Apps / Web Apps / Ecommerce / Marketing / Platforms” 行内的选项卡幽灵胶囊。|
| `{rounded.pill}` | 100px | 营销 CTA 胶囊 — `button-primary`、`button-secondary`、"开始部署" 胶囊。|
| `{rounded.full}` | 9999px | 图标按钮的圆形容器，导航链接的幽灵胶囊。|

### 摄影几何
- **网格渐变**：全铺 2-D 大气背景，永不裁剪至边框；被视为页面的壁纸。
- **客户Logo**：单色SVG，flex行中保持一致 24 px 高度。
- **代码编辑器示意图**：16:10 深色矩形，`{rounded.md}` 角。
- **模板缩略图**：16:9 横向内容置于 `{rounded.md}` 边框内。
- **主视觉图片**：2:1 或 16:9 放置在 `{rounded.lg}` 内，以 `{rounded.xl}` 铬色呈现，并带有堆叠阴影。

## 组件与状态

> **中文导读**　以 `nav-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“部署并检查构建结果”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `nav-bar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 高度 64px · 内边距 {spacing.sm} {spacing.lg}` |
| `nav-link` | `文字色 {colors.body} · 排版 {typography.body-sm} · 圆角 {rounded.full} · 内边距 {spacing.xs} {spacing.sm}` |
| `nav-cta-signup` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.body-sm-strong} · 圆角 {rounded.sm} · 内边距 0px {spacing.xs} · 高度 28px` |
| `nav-cta-login` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm-strong} · 圆角 {rounded.sm} · 内边距 0px {spacing.xs} · 高度 28px` |
| `nav-cta-ask-ai` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-sm-strong} · 圆角 {rounded.sm} · 内边距 0px {spacing.xs} · 高度 28px` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-lg} · 圆角 {rounded.pill} · 内边距 0px {spacing.sm}` |
| `button-secondary` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-lg} · 圆角 {rounded.pill} · 内边距 0px {spacing.sm}` |
| `button-primary-sm` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.pill} · 内边距 0px {spacing.xs}` |
| `button-secondary-sm` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.pill} · 内边距 0px {spacing.xs}` |
| `tab-ghost` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.pill-sm} · 内边距 0px {spacing.md}` |
| `icon-button-circular` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.full}` |
| `card-marketing` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.lg}` |
| `card-marketing-large` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `card-soft` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.lg}` |
| `template-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.md}` |
| `code-editor-mockup` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.code} · 圆角 {rounded.md} · 内边距 {spacing.lg}` |
| `form-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-sm} · 圆角 {rounded.sm} · 内边距 0px {spacing.sm} · 高度 40px` |
| `form-input-sm` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-sm} · 圆角 {rounded.sm} · 内边距 0px {spacing.sm} · 高度 32px` |
| `form-input-lg` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 0px {spacing.sm} · 高度 48px` |
| `badge-secondary` | `背景色 {colors.canvas-soft} · 文字色 {colors.body} · 排版 {typography.caption} · 圆角 {rounded.full} · 内边距 0px {spacing.xs}` |
| `pricing-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `pricing-card-featured` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `logo-strip` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-sm} · 内边距 {spacing.lg} {spacing.xl}` |
| `hero-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-xl} · 内边距 {spacing.4xl} {spacing.lg}` |
| `feature-mesh-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-lg} · 内边距 {spacing.5xl} {spacing.lg}` |
| `showcase-band-light` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.display-lg} · 内边距 {spacing.5xl} {spacing.lg}` |
| `showcase-band-dark` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.display-lg} · 内边距 {spacing.5xl} {spacing.lg}` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-sm} · 内边距 {spacing.4xl} {spacing.lg}` |
| `link-inline` | `文字色 {colors.link} · 排版 {typography.body-md}` |
| `banner-marketing` | `背景色 {colors.canvas-soft} · 文字色 {colors.body} · 排版 {typography.body-sm} · 圆角 {rounded.full} · 内边距 {spacing.xs} {spacing.sm}` |
| `ex-pricing-tier` | `description Default tier card. Mirrors pricing-card chrome on canvas-soft surface with a hairline border. · 背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-pricing-tier-featured` | `description Featured tier — polarity-flipped to ink primary with white text and white CTA. · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-product-selector` | `description What's Included summary card — repurposed for the brand's GPU / inference / Pro feature tiers. · 背景色 {colors.canvas-soft} · 圆角 {rounded.md} · 内边距 {spacing.lg}` |
| `ex-cart-drawer` | `description Subscription summary — line items per add-on (NOT a literal e-commerce cart). · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.lg} · item-divider {colors.hairline}` |
| `ex-app-shell-row` | `description Sidebar nav row. Active state uses brand primary as a left-edge indicator bar. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.sm} · 内边距 {spacing.xs} {spacing.sm}` |
| `ex-data-table-cell` | `description Mirrors the brand's table chrome. Header uses caption-mono uppercase mono; body uses body-sm. · headerBackground {colors.canvas-soft} · 表头排版 {typography.caption-mono} · 正文排版 {typography.body-sm} · cellPadding {spacing.xs} {spacing.sm} · rowBorder {colors.hairline}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Mirrors card-marketing-large chrome with form-input primitives inside. · 背景色 {colors.canvas-soft} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as card-marketing-large with Level 5 modal shadow. · 背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `ex-empty-state-card` | `description Empty-state illustration frame. Generous padding on canvas-soft. · 背景色 {colors.canvas-soft} · 圆角 {rounded.lg} · 内边距 {spacing.3xl} · 图注排版 {typography.body-md}` |
| `ex-toast` | `description Toast notification surface — flat-cornered card-marketing chrome with Level 4 shadow. · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md} · 排版 {typography.body-sm}` |

### 按钮

**`button-primary`** — 标准的 100-px 半径黑色胶囊，营销尺寸。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，标签设置在 `{typography.button-lg}`，内边距 `0px {spacing.sm}` 12 px，形状 `{rounded.pill}` 100 px。在搭配营销 flex 布局时，高度约为 48 px。

**`button-secondary`** — 白色胶囊与黑色主色搭配，用于营销带内。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，与 `button-primary` 相同的字体 + 内边距，形状 `{rounded.pill}`。

**`button-primary-sm`** — 用于导航和定价卡片 CTA 中的较小规模主色胶囊。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，标签使用 `{typography.button-md}`（14 px / 500），形状 `{rounded.pill}`。

**`button-secondary-sm`** — 较小规模的白色胶囊，搭配 `button-primary-sm`。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，与 `button-primary-sm` 相同的字体 + 形状。

**`tab-ghost`** — 中心对齐的标签胶囊（“AI Apps / Web Apps / Ecommerce / Marketing / Platforms”）。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，标签使用 `{typography.body-sm}`，内边距 `0px {spacing.md}`，形状 `{rounded.pill-sm}` 64 px。

**`icon-button-circular`** — 圆形图标容器（通常包含 "?" 或箭头）。
- 背景 `{colors.canvas}`，深色图标，1 px 实线细边框，形状 `{rounded.full}`。

**导航 CTA：**

**`nav-cta-signup`** — 导航行中的小黑色“注册”按钮。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，标签 `{typography.body-sm-strong}`，内边距 `0px {spacing.xs}`，高度 28 px，形状 `{rounded.sm}` 6 px（品牌方的 `--geist-radius`）。

**`nav-cta-login`** — 导航中的白色“登录”按钮。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，与 `nav-cta-signup` 相同的字体 / 高度 / 形状。

**`nav-cta-ask-ai`** — 带轻微边框的小“询问 AI”按钮。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线 `{colors.hairline}` 边框（提取为 `0px solid rgb(235, 235, 235)`），字体、高度、形状一致。

### 卡片与容器

**`card-marketing`** — 标准营销功能卡片（3 列以上部分卡片）。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.lg}` 24 px，形状为 `{rounded.md}` 8 px（即 `--geist-marketing-radius`）。带有 Level 3 软堆叠阴影。

**`card-marketing-large`** — 用于“计算模型”/“AI 网关”提示的较大营销卡片。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.xl}`，形状为 `{rounded.lg}` 12 px。带有 Level 4 浮动堆叠阴影。

**`card-soft`** — 用于集群组内部的柔和色调卡片（比 canvas-soft 更浅）。
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，内边距 `{spacing.lg}`，形状 `{rounded.md}`。

**`template-card`** — “部署您的第一个应用”网格中的部署模板卡片。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.md}` 16 px，形状 `{rounded.md}` 8 px。顶部包含一个 16:9 的缩略图。

**`code-editor-mockup`** — 营销区块内用于显示暗色代码预览的表面。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，正文使用 `{typography.code}`（13 px / Geist Mono），内边距 `{spacing.lg}` 24 px，形状 `{rounded.md}` 8 px。

**`pricing-card`** — 默认定价层级卡片。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.xl}` 32 px，形状 `{rounded.lg}` 12 px。内部：层级名称使用 `{typography.display-md}`，价格使用 `{typography.display-xl}`，功能列表使用 `{typography.body-md}` 行，底部为 CTA。

**`pricing-card-featured`** — 极性反转的“Pro”层级卡片。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，形状和内边距与 `pricing-card` 相同。CTA 反转为 `button-secondary-sm`（白色胶囊按钮在黑色卡片上）。

### 输入与表单

**`form-input`** — 标准的文本输入框。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线 `{colors.hairline}` 边框，正文使用 `{typography.body-sm}`（14 px），内边距 `0px {spacing.sm}`，高度 40 px（品牌方的 `--geist-form-height`），形状 `{rounded.sm}` 6 px。

**`form-input-sm`** — 小高度变体（32 px 高），适用于紧凑表单。
- 与 `form-input` 相同，但高度为 32 px（即 `--geist-form-small-height`）。

**`form-input-lg`** — 大高度变体（48 px 高），适用于首屏CTA。
- 与 `form-input` 相同，但高度为 48 px（即 `--geist-form-large-height`）；正文使用 `{typography.body-md}` 16 px。

### 导航

**`nav-bar`** — 固定在顶部的导航栏。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，高度 64 px（品牌方的 `--header-height`），内边距 `{spacing.sm} {spacing.lg}`。布局：Logo 左对齐，链接行居中，“Ask AI / Log In / Sign Up”集群右对齐。

**`nav-link`** — 位于 `nav-bar` 内部的居中链接行。
- 文字 `{colors.body}`，使用 `{typography.body-sm}` 字体，内边距 `{spacing.xs} {spacing.sm}`，形状 `{rounded.full}`（幽灵胶囊——仅在悬停或激活时可见，但圆角已文档化）。

**`footer`** — 底部 4 列导航。
- 背景 `{colors.canvas}`，文字 `{colors.body}`，内边距 `{spacing.4xl} {spacing.lg}`。标题列标签使用 `{typography.caption-mono}`（大写等宽字体效果）；链接行使用 `{typography.body-sm}`。

### 标志性组件

**`hero-band`** — 白色首屏搭配网状渐变背景。
- 背景 `{colors.canvas}`（或在某些界面中为 `{colors.canvas-soft}`），文字 `{colors.ink}`，内边距 `{spacing.4xl} {spacing.lg}`。内部：头标上方有一个小等宽徽章，头标使用 `{typography.display-xl}`（句子大小写，句末带句号），正文引导语使用 `{typography.body-lg}`，然后是一行 CTA，包含 `button-primary` 和 `button-secondary`。网格渐变背景位于其后，缩放以占据带状区域的约上半部分。

**`feature-mesh-band`** — 次级部分，包含一个网格渐变氛围背景，其上叠加功能文案。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.5xl} {spacing.lg}`。部分标题使用 `{typography.display-lg}`；辅助正文使用 `{typography.body-md}`。

**`showcase-band-light`** — 一个柔和的画布区域（“几秒钟即可部署您的首个应用”）。
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，内边距 `{spacing.5xl} {spacing.lg}`。

**`showcase-band-dark`** — 极性反转的深色带（“适用于所有工作负载的计算模型”）。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，内边距 `{spacing.5xl} {spacing.lg}`。部分标题使用 `{typography.display-lg}`（黑色背景上白色文字）。通常包含一个与带状区域齐平的 `code-editor-mockup`。

**`logo-strip`** — 页面顶部附近的一个客户Logo包裹行。
- 背景 `{colors.canvas}`，文字 `{colors.body}`，内边距 `{spacing.lg} {spacing.xl}`。Logo 以一致高度渲染为单色 SVG 图标。

**`badge-secondary`** — 一个小型内联元数据胶囊（“新”、“Beta”、“上线”）。
- 背景 `{colors.canvas-soft}`，文字 `{colors.body}`，正文使用 `{typography.caption}`，内边距 `0px {spacing.xs}`，形状 `{rounded.full}`。

**`banner-marketing`** — 首屏顶部的“推出 X”宣传胶囊按钮。
- 背景 `{colors.canvas-soft}`，文字 `{colors.body}`，正文使用 `{typography.body-sm}`，内边距 `{spacing.xs} {spacing.sm}`，形状 `{rounded.full}`。

**`link-inline`** — 正文中的内链链接。
- 文字 `{colors.link}`（`#0070f3`），正文使用 `{typography.body-md}`，加下划线。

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

> **中文导读**　应用到部署服务时，保持“黑白细线工程网格”的视觉层次。用于手作市集前，先复核信息密度与主操作的可见性。

### 做
- 将 `{colors.primary}`（`#171717`）保留用于页面中的主操作按钮。黑墨水是转化目标。
- 所有营销级 CTA 使用 `{rounded.pill}` 100 px，导航级按钮使用 `{rounded.sm}` 6 px。两种胶囊尺寸刻意共存。
- 所有标题使用 `{typography.display-*}` 字重 600，句子大小写，常以句号结尾。强烈的负字距是品牌语调的一部分。
- 仅在首屏主视觉尺度使用品牌网格渐变作为氛围装饰——绝不将其缩小为图标，绝不简化为单一颜色。
- 使用叠加的阴影层（多个小偏移量，内嵌细线）而非单一厚重阴影。品牌的层级感比 Material 更平静。
- 页面背景在 `{colors.canvas-soft}` → `{colors.canvas}` → `{colors.primary}` 之间循环，极性翻转的带状区域；深色带是深度提示。
- 所有代码块和技术标题使用 `{typography.code}` / `{typography.caption-mono}`。等宽字体是平台的语调。

### 不做
- 不引入第六种强调色。品牌仅使用墨色 + 灰色 + 四组渐变色板；新增强调色会削弱品牌语调。
- 不将标题渲染为全大写。句子大小写 + 负字距是不可协商的。
- 不在卡片上添加单一厚重的阴影。品牌的层级效果由叠加的微小偏移 + 内嵌细线环构成。
- 不在图标尺寸或单色简化形式中渲染品牌渐变。渐变仅存在于首屏主视觉尺寸中。
- 不将几何无衬线字体提升至 700 字重。品牌的显示上限为 600。
- 不将营销 100-px 胶囊形 CTA 形状与 6-px 导航圆角在同一页面配对——选择一个尺寸并保持一致。
- 不将正文段落设置在等宽字体中。等宽字体仅用于代码和技术标签。

## 设计词元原值

```yaml
---
version: alpha
name: Vercel-Inspired-design-analysis
description: An inspired interpretation of Vercel's design language — a developer-platform brand whose surface is a stark black-and-ink duet on near-white canvas, broken at hero scale by a multi-color mesh gradient (cyan / blue / magenta / amber) that acts as the entire decorative system, paired with a custom geometric sans for headlines and a monospaced caption face for technical labels.

colors:
  primary: "#171717"
  on-primary: "#ffffff"
  ink: "#171717"
  body: "#4d4d4d"
  mute: "#888888"
  hairline: "#ebebeb"
  hairline-strong: "#a1a1a1"
  canvas: "#ffffff"
  canvas-soft: "#fafafa"
  canvas-soft-2: "#f5f5f5"
  link: "#0070f3"
  link-deep: "#0761d1"
  link-bg-soft: "#d3e5ff"
  success: "#0070f3"
  error: "#ee0000"
  error-soft: "#f7d4d6"
  error-deep: "#c50000"
  warning: "#f5a623"
  warning-soft: "#ffefcf"
  warning-deep: "#ab570a"
  violet: "#7928ca"
  violet-soft: "#d8ccf1"
  violet-deep: "#4c2889"
  cyan: "#50e3c2"
  cyan-soft: "#aaffec"
  cyan-deep: "#29bc9b"
  highlight-pink: "#ff0080"
  highlight-magenta: "#eb367f"
  gradient-develop-start: "#007cf0"
  gradient-develop-end: "#00dfd8"
  gradient-preview-start: "#7928ca"
  gradient-preview-end: "#ff0080"
  gradient-ship-start: "#ff4d4d"
  gradient-ship-end: "#f9cb28"
  selection-bg: "#171717"
  selection-fg: "#f2f2f2"

typography:
  display-xl:
    fontFamily: Geist, Inter, system-ui, -apple-system, sans-serif
    fontSize: 48px
    fontWeight: 600
    lineHeight: 48px
    letterSpacing: -2.4px
  display-lg:
    fontFamily: Geist, Inter, system-ui, -apple-system, sans-serif
    fontSize: 32px
    fontWeight: 600
    lineHeight: 40px
    letterSpacing: -1.28px
  display-md:
    fontFamily: Geist, Inter, system-ui, -apple-system, sans-serif
    fontSize: 24px
    fontWeight: 600
    lineHeight: 32px
    letterSpacing: -0.96px
  display-sm:
    fontFamily: Geist, Inter, system-ui, -apple-system, sans-serif
    fontSize: 20px
    fontWeight: 600
    lineHeight: 28px
    letterSpacing: -0.6px
  body-lg:
    fontFamily: Geist, Inter, system-ui, -apple-system, sans-serif
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28px
    letterSpacing: 0px
  body-md:
    fontFamily: Geist, Inter, system-ui, -apple-system, sans-serif
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  body-md-strong:
    fontFamily: Geist, Inter, system-ui, -apple-system, sans-serif
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  body-sm:
    fontFamily: Geist, Inter, system-ui, -apple-system, sans-serif
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: -0.28px
  body-sm-strong:
    fontFamily: Geist, Inter, system-ui, -apple-system, sans-serif
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
    letterSpacing: -0.28px
  caption:
    fontFamily: Geist, Inter, system-ui, -apple-system, sans-serif
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
  caption-mono:
    fontFamily: Geist Mono, ui-monospace, SFMono-Regular, Menlo, Monaco, monospace
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
  code:
    fontFamily: Geist Mono, ui-monospace, SFMono-Regular, Menlo, Monaco, monospace
    fontSize: 13px
    fontWeight: 400
    lineHeight: 20px
  button-md:
    fontFamily: Geist, Inter, system-ui, -apple-system, sans-serif
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  button-lg:
    fontFamily: Geist, Inter, system-ui, -apple-system, sans-serif
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px

rounded:
  none: 0px
  xs: 4px
  sm: 6px
  md: 8px
  lg: 12px
  xl: 16px
  pill-sm: 64px
  pill: 100px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  2xl: 40px
  3xl: 48px
  4xl: 64px
  5xl: 96px
  6xl: 128px
  section: 192px

components:
  nav-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    height: 64px
    padding: "{spacing.sm} {spacing.lg}"
  nav-link:
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.full}"
    padding: "{spacing.xs} {spacing.sm}"
  nav-cta-signup:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-sm-strong}"
    rounded: "{rounded.sm}"
    padding: "0px {spacing.xs}"
    height: 28px
  nav-cta-login:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm-strong}"
    rounded: "{rounded.sm}"
    padding: "0px {spacing.xs}"
    height: 28px
  nav-cta-ask-ai:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-sm-strong}"
    rounded: "{rounded.sm}"
    padding: "0px {spacing.xs}"
    height: 28px
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-lg}"
    rounded: "{rounded.pill}"
    padding: "0px {spacing.sm}"
  button-secondary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-lg}"
    rounded: "{rounded.pill}"
    padding: "0px {spacing.sm}"
  button-primary-sm:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.pill}"
    padding: "0px {spacing.xs}"
  button-secondary-sm:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.pill}"
    padding: "0px {spacing.xs}"
  tab-ghost:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.pill-sm}"
    padding: "0px {spacing.md}"
  icon-button-circular:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.full}"
  card-marketing:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.lg}"
  card-marketing-large:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  card-soft:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.lg}"
  template-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.md}"
  code-editor-mockup:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.code}"
    rounded: "{rounded.md}"
    padding: "{spacing.lg}"
  form-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.sm}"
    padding: "0px {spacing.sm}"
    height: 40px
  form-input-sm:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.sm}"
    padding: "0px {spacing.sm}"
    height: 32px
  form-input-lg:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: "0px {spacing.sm}"
    height: 48px
  badge-secondary:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.body}"
    typography: "{typography.caption}"
    rounded: "{rounded.full}"
    padding: "0px {spacing.xs}"
  pricing-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  pricing-card-featured:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  logo-strip:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
    padding: "{spacing.lg} {spacing.xl}"
  hero-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-xl}"
    padding: "{spacing.4xl} {spacing.lg}"
  feature-mesh-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-lg}"
    padding: "{spacing.5xl} {spacing.lg}"
  showcase-band-light:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.display-lg}"
    padding: "{spacing.5xl} {spacing.lg}"
  showcase-band-dark:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.display-lg}"
    padding: "{spacing.5xl} {spacing.lg}"
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
    padding: "{spacing.4xl} {spacing.lg}"
  link-inline:
    textColor: "{colors.link}"
    typography: "{typography.body-md}"
  banner-marketing:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.full}"
    padding: "{spacing.xs} {spacing.sm}"

  # ─── Examples (illustrative) — auto-derived; resolve any TO_FILL markers below ───
  ex-pricing-tier:
    description: "Default tier card. Mirrors pricing-card chrome on canvas-soft surface with a hairline border."
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-pricing-tier-featured:
    description: "Featured tier — polarity-flipped to ink primary with white text and white CTA."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-product-selector:
    description: "What's Included summary card — repurposed for the brand's GPU / inference / Pro feature tiers."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.md}"
    padding: "{spacing.lg}"
  ex-cart-drawer:
    description: "Subscription summary — line items per add-on (NOT a literal e-commerce cart)."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.lg}"
    item-divider: "{colors.hairline}"
  ex-app-shell-row:
    description: "Sidebar nav row. Active state uses brand primary as a left-edge indicator bar."
    backgroundColor: "{colors.canvas}"
    activeIndicator: "{colors.primary}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xs} {spacing.sm}"
  ex-data-table-cell:
    description: "Mirrors the brand's table chrome. Header uses caption-mono uppercase mono; body uses body-sm."
    headerBackground: "{colors.canvas-soft}"
    headerTypography: "{typography.caption-mono}"
    bodyTypography: "{typography.body-sm}"
    cellPadding: "{spacing.xs} {spacing.sm}"
    rowBorder: "{colors.hairline}"
  ex-auth-form-card:
    description: "Sign-in / sign-up card. Mirrors card-marketing-large chrome with form-input primitives inside."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as card-marketing-large with Level 5 modal shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  ex-empty-state-card:
    description: "Empty-state illustration frame. Generous padding on canvas-soft."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.lg}"
    padding: "{spacing.3xl}"
    captionTypography: "{typography.body-md}"
  ex-toast:
    description: "Toast notification surface — flat-cornered card-marketing chrome with Level 4 shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm} {spacing.md}"
    typography: "{typography.body-sm}"

---
```
