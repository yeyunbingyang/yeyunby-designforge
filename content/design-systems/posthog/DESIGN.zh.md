# PostHog · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　暖底图表和手绘风标注减轻分析界面的压迫感，漏斗用同一基线比较各步人数。

PostHog 的营销系统建立在品牌核心的视觉矛盾之上：一个严肃的开源产品分析平台，却呈现出如同友好的工程草图本般的风格。Chrome 以温暖的米色画布（`{colors.canvas}` — `#eeefe9`）呈现——而非白色——每一页都点缀着身穿白大褂、坐在懒人椅上、使用终端或佩戴阅读眼镜的手绘刺猬吉祥物，如同教科书中的旁注，散落在布局各处。文字采用 IBM Plex Sans Variable 字体，正文为橄榄灰（`{colors.body}` — `#4d4f46`），标题为深橄榄黑（`{colors.ink}` — `#23251d`），字重在 400、600、700 和 800 之间紧密递进，以实现层级结构而无需依赖色彩。唯一的饱和亮黄色橙色胶囊形按钮（`{colors.primary}` — `#f7a501`）是品牌中唯一鲜明的色彩表现；其余部分均为米色、橄榄色、白色卡片以及偶尔出现的柔和提示条。

系统拥有独特的**双模式布局结构**：营销页面（首页、工作流、定价页）采用交替的柔和色块提示和白色卡片中的功能模块；文档页面则增加一个粘性 240px 左侧边栏，包含带有圆角图标列表的区域。代码示例为全宽深色区块，置于 `{colors.surface-dark}`（与正文墨色相同的橄榄灰黑，采用反色）的白色文档卡片内，形成系统最鲜明的视觉时刻：一个深色中的深色代码岛屿漂浮在奶油底色背景的白色卡片内，角落处绘有刺猬吉祥物手绘图。

各部分以 `{spacing.section}` (80px) 的节奏堆叠，奶油底色在它们之间无缝延伸至边缘。唯一打破奶油底色的色彩区块是文档文章内嵌入的柔和色调 `{component.banner-tip-blue}` / `-green` / `-red` / `-purple` 提示面板——带有“💡 提示”、“✅ 成功”、“⚠️ 警告”、“📘 信息”等inline注释的浅色方框。系统中无装饰性渐变、无氛围感网状背景，也无全屏深色首屏章节；奶油底色从上至下连续贯穿，刺猬形象构成了整个视觉体系。

**关键特性：**
- 温暖的奶油色画布 (`{colors.canvas}` — #eeefe9) 从头到尾保持一致，各部分之间无界面底色变化——页面是一整张连续的画布
- 单一的黄色橙色主操作按钮（胶囊形）(`{colors.primary}` — #f7a501)，搭配深橄榄色文字 (`{colors.on-primary}`) —— 品牌唯一的饱和色
- 全文所有文本角色均使用 IBM Plex Sans Variable，字重为 400/500/600/700/800 —— 系统中不使用其他字体
- 整体装饰系统采用手绘刺猬吉祥物，散布于布局各处 —— 无渐变、无网格、无氛围背景
- 4–8px 圆角卡片语义：`{rounded.md}` (6px) 用于大多数组件，`{rounded.lg}` (8px) 用于部分容器，胶囊形按钮完全圆角
- 轻柔调色的提示横幅 (`{colors.accent-blue-soft}`, `{colors.accent-green-soft}`, `{colors.accent-red-soft}`, `{colors.accent-purple-soft}`) 用于分割文档正文，搭配柔和色调的侧边栏，用于提示/警告/信息
- 文档页面增加一个固定在顶部的 240px `{component.doc-sidebar}`，包含圆角边框的图标导航区域，以及“向 PostHog AI 提问”的主操作按钮

## 配色

> **中文导读**　先看主色 `#f7a501`，再对照以下色值在背景、文字和操作中的分工。`primary`（#f7a501）、`primary-pressed`（#dd9001）、`primary-active`（#b17816）、`on-primary`（#23251d）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#f7a501` | `主要操作` |
| `primary-pressed` | `#dd9001` | `主要操作` |
| `primary-active` | `#b17816` | `主要操作` |
| `on-primary` | `#23251d` | `对应背景上的前景色` |
| `ink` | `#23251d` | `文字与图形` |
| `body` | `#4d4f46` | `正文` |
| `charcoal` | `#33342d` | `专用色，参照下文` |
| `mute` | `#6c6e63` | `专用色，参照下文` |
| `ash` | `#9b9c92` | `专用色，参照下文` |
| `stone` | `#b6b7af` | `专用色，参照下文` |
| `hairline` | `#bfc1b7` | `细边线` |
| `hairline-soft` | `#dcdfd2` | `细边线` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `canvas` | `#eeefe9` | `画布` |
| `surface-soft` | `#e5e7e0` | `界面表面` |
| `surface-card` | `#ffffff` | `界面表面` |
| `surface-doc` | `#fcfcfa` | `界面表面` |
| `surface-dark` | `#23251d` | `界面表面` |
| `link-blue` | `#1d4ed8` | `链接` |
| `link-teal` | `#1078a3` | `链接` |
| `accent-blue` | `#2c84e0` | `强调` |
| `accent-blue-soft` | `#dceaf6` | `强调` |
| `accent-red` | `#cd4239` | `强调` |
| `accent-red-soft` | `#f7d6d3` | `强调` |
| `accent-green` | `#2c8c66` | `强调` |
| `accent-green-soft` | `#d9eddf` | `强调` |
| `accent-purple` | `#7c44a6` | `强调` |
| `accent-purple-soft` | `#e7d8ee` | `强调` |
| `focus-ring` | `rgba(59,130,246,0.5)` | `专用色，参照下文` |

> **源页面：** `/`（首页），`/pricing`（定价详情页），`/docs/product-analytics`（文档文章页），`/workflows`（产品功能页）。Chrome 色彩方案在四个页面中完全一致——仅文档专属的强调色（提示横幅柔和色、代码块深色底色）出现在文档体验内部

### 品牌与强调色
- **PostHog 黄色** (`{colors.primary}` — `#f7a501`): 首页主视觉的通用主操作按钮。导航栏右上角的粘性“开始使用 — 免费”胶囊按钮、首页CTA、定价层级订阅按钮、页脚注册胶囊按钮。系统中唯一的饱和色时刻。
- **黄色按下状态** (`{colors.primary-pressed}` — `#dd9001`): 主胶囊按钮的按下状态。
- **黄色激活状态** (`{colors.primary-active}` — `#b17816`): 深度按下状态的黄色 + 系统金色边框强调色（表单元素内罕见 1px 金色规则）。

### 界面底色
- **画布色** (`{colors.canvas}` — `#eeefe9`): 温暖的米色页面背景。全页面贯穿使用；品牌最具辨识度的界面底色。
- **柔和底色** (`{colors.surface-soft}` — `#e5e7e0`): 按钮次级填充色、次级导航条背景、内联代码标签背景色。
- **卡片底色** (`{colors.surface-card}` — `#ffffff`): 真正的白色卡片与方块背景，置于米色画布之上。主导卡片底色。
- **文档底色** (`{colors.surface-doc}` — `#fcfcfa`): 在文档文章主体卡片中使用的一种微带米色温暖的白色——比纯白更柔和，以保持页面整体色调统一。
- **深色底色** (`{colors.surface-dark}` — `#23251d`): 采用深橄榄黑反向用于代码块背景。与 `{colors.ink}` 相同的十六进制值——品牌同时使用一种橄榄色近黑色，用于文本和深色代码背景。
- **细线** (`{colors.hairline}` — `#bfc1b7`): 1px 卡片边框，表格分割线，页脚列分隔线。
- **细线柔和** (`{colors.hairline-soft}` — `#dcdfd2`): 卡片内行分隔线，柔和的内嵌分割线。
- **深色背景** (`{colors.on-dark}` — `#ffffff`): `{colors.surface-dark}` 代码块中的主文本。

### 文字
- **墨色** (`{colors.ink}` — `#23251d`): 标题，浅色背景上的按钮文本，主导航链接——深橄榄黑，与奶油背景对比接近黑色。
- **正文** (`{colors.body}` — `#4d4f46`): 默认段落文本，文档文章主体，悬停前的内联链接颜色。品牌最常用的文本颜色。
- **炭黑** (`{colors.charcoal}` — `#33342d`): 当正文颜色过柔和时的强调文本。
- **中性色** (`{colors.mute}` — `#6c6e63`): 元数据，页脚链接文本，列表中的次要注释。
- **灰白** (`{colors.ash}` — `#9b9c92`): 禁用状态文本和最低层级的辅助样式。
- **石色** (`{colors.stone}` — `#b6b7af`): 最低层级的标题文本和禁用图标颜色。

### 语义色
- **链接蓝色** (`{colors.link-blue}` — `#1d4ed8`): 正文中内嵌的锚链接。系统的主要信息性链接颜色。
- **链接青色** (`{colors.link-teal}` — `#1078a3`): 文档文章中的内联链接变体，与正文文本搭配使用。
- **强调蓝色** (`{colors.accent-blue}` — `#2c84e0`) + **强调蓝色柔和** (`{colors.accent-blue-soft}` — `#dceaf6`): 文档内的“💡 提示 / 信息”提示框。
- **Accent Red** (`{colors.accent-red}` — `#cd4239`) + **Accent Red Soft** (`{colors.accent-red-soft}` — `#f7d6d3`): "⚠️ 警告 / 注意" 提示横幅。
- **Accent Green** (`{colors.accent-green}` — `#2c8c66`) + **Accent Green Soft** (`{colors.accent-green-soft}` — `#d9eddf`): "✅ 成功 / 正向" 提示横幅。
- **Accent Purple** (`{colors.accent-purple}` — `#7c44a6`) + **Accent Purple Soft** (`{colors.accent-purple-soft}` — `#e7d8ee`): "📘 注意 / 参考" 提示横幅。
- **Focus Ring** (`{colors.focus-ring}` — `rgba(59,130,246,0.5)`): 交互元素周围透明蓝色浏览器默认聚焦环。

## 字体排版

> **中文导读**　标题样张使用 `IBM Plex Sans Variable`，字号 `36px`，字重 `700`，行高 `1.5`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `IBM Plex Sans Variable` | `36px` | `700` | `1.5` | `0` |
| `display-lg` | `IBM Plex Sans Variable` | `24px` | `800` | `1.33` | `-0.6px` |
| `heading-lg` | `IBM Plex Sans Variable` | `21px` | `700` | `1.4` | `-0.5px` |
| `heading-md` | `IBM Plex Sans Variable` | `20px` | `700` | `1.4` | `0` |
| `heading-sm` | `IBM Plex Sans Variable` | `18px` | `700` | `1.5` | `0` |
| `heading-sm-mixed` | `IBM Plex Sans Variable` | `18px` | `600` | `1.56` | `0` |
| `body-md` | `IBM Plex Sans Variable` | `16px` | `400` | `1.5` | `0` |
| `body-strong` | `IBM Plex Sans Variable` | `16px` | `600` | `1.5` | `0` |
| `body-sm` | `IBM Plex Sans Variable` | `15px` | `400` | `1.71` | `0` |
| `body-sm-strong` | `IBM Plex Sans Variable` | `15px` | `600` | `1.71` | `0` |
| `body-xs` | `IBM Plex Sans Variable` | `14px` | `500` | `1.43` | `0` |
| `caption-md` | `IBM Plex Sans Variable` | `14px` | `700` | `1.71` | `0` |
| `caption-sm` | `IBM Plex Sans Variable` | `13px` | `500` | `1.5` | `0` |
| `caption-xs` | `IBM Plex Sans Variable` | `12px` | `600` | `1.33` | `0` |
| `utility-xs` | `IBM Plex Sans Variable` | `12px` | `700` | `1.33` | `0` |
| `link-md` | `IBM Plex Sans Variable` | `16px` | `400` | `1.5` | `0` |
| `button-md` | `IBM Plex Sans Variable` | `14px` | `700` | `1.5` | `0` |
| `button-sm` | `IBM Plex Sans Variable` | `13px` | `500` | `1` | `0` |
| `code-sm` | `ui-monospace` | `14px` | `400` | `1.43` | `0` |
| `code-xs` | `Source Code Pro` | `14px` | `500` | `1.43` | `0` |

### 字体族
**IBM Plex Sans Variable** 是系统的主字体 —— 用于页面上所有文本角色，字重为 400（常规）、500（中等）、600（半粗）、700（粗）、800（超粗）。依次回退至 `IBM Plex Sans` → `-apple-system` → `system-ui` → 广泛兼容的无衬线字体堆栈。

**ui-monospace** + **Source Code Pro** 用于代码示例和内联代码标签，行高为 14px / 1.43。Source Code Pro 为明确的显示等宽字体；ui-monospace 用于内联 `<code>` 标签。

品牌独有的设计选择是**混合字重阶梯**（400 / 500 / 600 / 700 / 800）——大多数 chrome 居于 400–700 区间，字重 800 专用于首页和定价页中的大尺寸标题。这种设计赋予系统“工程博客”的感觉：层级结构主要通过字重对比而非尺寸差异来构建。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 36px | 700 | 1.5 | 0 | 首屏主标题（“构建产品的全新方式”） |
| `{typography.display-lg}` | 24px | 800 | 1.33 | -0.6px | 小节标题，定价层级名称 |
| `{typography.heading-lg}` | 21px | 700 | 1.4 | -0.5px | 子小节标题，文档或文章 H2 标题 |
| `{typography.heading-md}` | 20px | 700 | 1.4 | 0 | 卡片组标题，网格内的标题 |
| `{typography.heading-sm}` | 18px | 700 | 1.5 | 0（大写）| 小节副标题（“理解产品使用方式”） |
| `{typography.heading-sm-mixed}` | 18px | 600 | 1.56 | 0 | 卡片标题，混合大小写（不进行大写转换） |
| `{typography.body-md}` | 16px | 400 | 1.5 | 0 | 正文内容，默认段落 |
| `{typography.body-strong}` | 16px | 600 | 1.5 | 0 | 行内强调，主要导航链接，卡片内的标签 |
| `{typography.body-sm}` | 15px | 400 | 1.71 | 0 | 文档正文，营销卡片描述 |
| `{typography.body-sm-strong}` | 15px | 600 | 1.71 | 0 | 文档文章内的子小节强调 |
| `{typography.body-xs}` | 14px | 500 | 1.43 | 0 | 文档侧边栏项，元数据，列表中的副标题 |
| `{typography.caption-md}` | 14px | 700 | 1.71 | 0 | 卡片眉饰，链接集群标题 |
| `{typography.caption-sm}` | 13px | 500 | 1.5 | 0 | 紧凑元数据副标题 |
| `{typography.caption-xs}` | 12px | 600 | 1.33 | 0 (大写) | 行内徽章标签 |
| `{typography.utility-xs}` | 12px | 700 | 1.33 | 0 (大写) | 小节眉饰辅助文本，页脚分类标题 |
| `{typography.link-md}` | 16px | 400 | 1.5 | 0 | 行内正文锚点链接 |
| `{typography.button-md}` | 14px | 700 | 1.5 | 0 | 标准主/次操作按钮标签 |
| `{typography.button-sm}` | 13px | 500 | 1 | 0 | 胶囊标签 / 紧凑型 CTA |
| `{typography.code-sm}` | 14px | 400 | 1.43 | 0 | 代码块内容 |
| `{typography.code-xs}` | 14px | 500 | 1.43 | 0 | 行内代码标签 |

### 排版原则
层级明确由字重 + 字号 + 偶尔的大写变换构成 —— 不存在斜体样式，不存在装饰性展示变体，不存在专有字体。最大的展示场景使用字重 800 与 -0.6px 字距，正文则采用 400 字重与 1.5 行高；其余内容均填充在两者之间。小节眉饰（`{typography.heading-sm}` 和 `{typography.utility-xs}`）始终以大写呈现，赋予文档布局类似教科书章节的质感。

### 关于字体替代方案
IBM Plex Sans Variable 是开源字体，并托管于 Google Fonts。无需替代方案——直接加载即可。若确实需要替代字体，**Inter** 在所有五种字重下是最接近的几何匹配；在展示尺寸上，搭配 Inter 的字间距 -0.5 到 -0.6px，可近似模拟 Plex 的显示字距。对于等宽字体，**JetBrains Mono** 在正文尺寸下几乎完美替代 Source Code Pro。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（2px）、`xs`（4px）、`sm`（8px）、`md`（12px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `2px` |
| `xs` | `4px` |
| `sm` | `8px` |
| `md` | `12px` |
| `lg` | `16px` |
| `xl` | `24px` |
| `xxl` | `32px` |
| `section` | `80px` |

### 间距系统
- **基础单位：** 8px（在调用横幅和胶囊按钮等紧凑行内间距中，可使用更细的 2/4/6px 步长）。
- **令牌（前言部分）：** `{spacing.xxs}` (2px) · `{spacing.xs}` (4px) · `{spacing.sm}` (8px) · `{spacing.md}` (12px) · `{spacing.lg}` (16px) · `{spacing.xl}` (24px) · `{spacing.xxl}` (32px) · `{spacing.section}` (80px)。
- **通用节段节奏：** 集合中的每一页均使用 `{spacing.section}` (80px) 作为主要内容区块之间的垂直间距。卡片网格使用 `{spacing.lg}` (16px) 的栏间距；卡片内部填充为产品卡片设置 `{spacing.xl}` (24px)，定价层级卡片设置 `{spacing.xxl}` (32px)。

### 网格与容器
- **最大宽度：** 在桌面端约为 ~1280px 的内容区域，搭配 24px 的栏间距（在超宽屏下约为 ~48px）。文档文章正文最大宽度约为 ~720px，240px 侧边栏将文章列向右推至居中偏右位置。
- **营销卡片网格：** 在桌面端为 4 列以上，在 1024px 端为 3 列以上，在 768px 端为 2 列以上，在 480px 端为 1 列以上。卡片保持固定的 1:1 或 4:3 比例。
- **定价层级网格：** 在桌面端为 3 列以上，左侧有计划信息栏，折叠为 tablet 端的 2 列 + 1，在移动端为 1 列。
- **文档布局：** 桌面端为 240px 固定左侧边栏 + ~720px 文章正文 +（可选）200px 右侧目录栏 = ~1160px 内容宽度。
- **页脚：** 在桌面端为 6 列横向链接网格，在平板端为 3 列，在移动端为 2 列。

### 空白空间设计哲学
营销页面留白充裕，文档页面留白紧凑。首页和工作流页面将功能卡片堆叠，间距为 `{spacing.lg}`（16px）栏间距，内部填充为 24px；文档文章则收紧段落间间距至 `{spacing.md}`（12px），以最大化信息密度。奶油色画布贯穿所有部分——没有装饰性分隔线，也没有阴影区块；仅通过 1px 轻边线位于节标题下方和页脚列线之间来区分内容区块。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 — 平面 | 无边框，无阴影 | 用于画布嵌套区块、首屏文本、正文部分的默认样式 |
| 1 — 薄边框 | 1px 实线 `{colors.hairline}` | 营销卡片、定价层级卡片、文档侧边栏项、页脚列规则 |
| 2 — 软边框 | 1px 实线 `{colors.hairline-soft}` | 卡片内相邻行之间的行分隔线 |
| 3 — 反色深代码块 | `{colors.surface-dark}` 填充 | 文档卡片内的代码示例 —— 系统中唯一的“抬升”表面使用颜色而非阴影 |

系统在营销或产品界面中没有阴影层级，卡片平铺在米色背景上，配有细橄榄色边框。唯一的反色时刻是文档文章体内的深代码块表面。

### 装饰性深度
深度完全来自插画和柔和提示条系统，而非 CSS 效果：
- **手绘刺猬吉祥物** — 各种造型的角色（白大褂、终端、懒人椅、放大镜、吊床、帽子）散落在页面中作为边角注释。始终以平面色彩插画呈现，从不使用照片。
- **柔和提示条** — `{component.banner-tip-blue}` / `-green` / `-red` / `-purple` 软色调侧边栏面板，位于文档文章内部，每个面板前缀一个表情图标（💡 ✅ ⚠️ 📘），并承载提示/警告/备注内容。
- **代码块** — 全宽深橄榄黑面板，置于 `{colors.surface-dark}` 上，白色代码文本。系统最具电影感的界面，用于白底文档卡片内部。
- **边框产品图标** 在文档侧边栏中 — 小型圆角方形迷你插画（图表图标、漏斗图标、会话回放图标）标记每个主要产品部分。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（2px）、`sm`（4px）、`md`（6px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `2px` |
| `sm` | `4px` |
| `md` | `6px` |
| `lg` | `8px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 二级导航条、页脚、文档侧边栏、主导航 — 平面结构表面 |
| `{rounded.xs}` | 2px | 行内 `<code>` 状态标签、微规则高亮 |
| `{rounded.sm}` | 4px | 行内按钮、表单输入框、微状态标签 |
| `{rounded.md}` | 6px | 营销卡片、定价卡片、文档卡片、代码块、所有标准 CTA |
| `{rounded.lg}` | 8px | 选项卡顶部角落（激活选项卡时为 `6px 6px 0 0`），以及少数大型容器 |
| `{rounded.full}` | 9999px | 胶囊状状态标签和胶囊式 CTA（“立即开始 — 免费”粘性导航 CTA） |

圆角术语集群围绕 4–6px 应用于几乎所有元素；唯一完全圆润的元素是胶囊式粘性导航 CTA 和行内胶囊状状态标签。

### 摄影几何
无摄影。视觉元素仅限于：
- **刺猬角色插画** — 平面色彩卡通刺猬，尺寸从约 80px（卡片内吉祥物）到约 240px（首屏插画）。始终保持原生宽高比，从不裁剪至固定边框。
- 文档侧边栏中的**轮廓产品图标** — 20–24px 的圆角方形插图。
- **行内表情** 在 14–16px 处的提示横幅内（💡 ✅ ⚠️ 📘）—— 作为功能性图标而非装饰使用。
- **首页分区插图**：“了解产品使用情况”“培养使用习惯”“上线前测试”等功能介绍各配一幅小型刺猬情景插图。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“诊断转化漏斗”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 8px 16px · 高度 40px` |
| `button-primary-pressed` | `背景色 {colors.primary-pressed} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.md}` |
| `button-secondary` | `背景色 {colors.surface-soft} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 8px 16px · 高度 40px` |
| `button-tertiary` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 8px 12px` |
| `button-disabled` | `背景色 {colors.surface-soft} · 文字色 {colors.ash} · 圆角 {rounded.md}` |
| `text-input` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 8px 12px · 高度 36px` |
| `text-input-focused` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 圆角 {rounded.md}` |
| `search-input` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 8px 12px · 高度 36px` |
| `product-card` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 24px` |
| `doc-card` | `背景色 {colors.surface-doc} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 24px` |
| `feature-tile` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.heading-sm-mixed} · 圆角 {rounded.md} · 内边距 20px` |
| `pricing-tier-card` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 32px` |
| `hedgehog-mascot-card` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 24px` |
| `product-tab` | `背景色 transparent · 文字色 {colors.body} · 排版 {typography.body-strong} · 圆角 {rounded.md} · 内边距 8px 12px` |
| `product-tab-active` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-strong} · 圆角 {rounded.md}` |
| `pill-tab` | `背景色 transparent · 文字色 {colors.body} · 排版 {typography.button-sm} · 圆角 {rounded.full} · 内边距 6px 14px` |
| `pill-tab-active` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 排版 {typography.button-sm} · 圆角 {rounded.full}` |
| `badge-uppercase` | `背景色 transparent · 文字色 {colors.body} · 排版 {typography.utility-xs} · 圆角 {rounded.none}` |
| `badge-promo` | `背景色 {colors.accent-blue-soft} · 文字色 {colors.link-blue} · 排版 {typography.caption-xs} · 圆角 {rounded.full} · 内边距 2px 8px` |
| `banner-tip-blue` | `背景色 {colors.accent-blue-soft} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 16px 20px` |
| `banner-tip-green` | `背景色 {colors.accent-green-soft} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 16px 20px` |
| `banner-tip-red` | `背景色 {colors.accent-red-soft} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 16px 20px` |
| `banner-tip-purple` | `背景色 {colors.accent-purple-soft} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 16px 20px` |
| `code-block` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.code-sm} · 圆角 {rounded.md} · 内边距 16px 20px` |
| `inline-code` | `背景色 {colors.surface-soft} · 文字色 {colors.ink} · 排版 {typography.code-xs} · 圆角 {rounded.xs} · 内边距 2px 6px` |
| `primary-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-strong} · 圆角 {rounded.none} · 高度 56px` |
| `sub-nav-strip` | `背景色 {colors.surface-soft} · 文字色 {colors.body} · 排版 {typography.body-xs} · 圆角 {rounded.none} · 高度 40px` |
| `doc-sidebar` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-xs} · 圆角 {rounded.none} · 宽度 240px` |
| `footer-section` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-xs} · 圆角 {rounded.none} · 内边距 32px 24px` |
| `link-inline` | `文字色 {colors.link-teal} · 排版 {typography.link-md}` |

> **根据系统政策，未记录悬停状态**。每个设计规范仅包含默认状态和激活/按下状态。

### 按钮

**`button-primary`** — PostHog 的通用操作按钮
- 背景 `{colors.primary}`（黄色橙色），文字 `{colors.on-primary}`（深橄榄色），字体 `{typography.button-md}`，内边距 `8px 16px`，高度 `40px`，圆角 `{rounded.md}`。
- 用于“立即开始 — 免费”（固定顶部导航栏的行动号召）、“注册”、“免费试用”、“订阅”—— 所有主要操作。
- 按下状态存在于 `button-primary-pressed` 中 — 背景变为 `{colors.primary-pressed}`。

**`button-secondary`** — 在奶油底色上呈现的柔和替代方案
- 背景 `{colors.surface-soft}`（`#e5e7e0`），文字 `{colors.ink}`，字体 `{typography.button-md}`，内边距 `8px 16px`，高度 `40px`，圆角 `{rounded.md}`。
- “联系销售”、“阅读文档”、“观看演示”—— 与黄色主行动按钮并列的二级操作。

**`button-tertiary`** — 半透明文字按钮
- 背景透明，文字 `{colors.ink}`，字体 `{typography.button-md}`，内边距 `8px 12px`，圆角 `{rounded.md}`。
- 最低优先级的操作：“查看全部文档 →”、“浏览全部功能”。

**`button-disabled`**
- 背景 `{colors.surface-soft}`，文字 `{colors.ash}` — 平面柔和的奶油灰色。

### 选项卡与标签

**`product-tab`** + **`product-tab-active`** — 首屏主视觉标签页
- 默认：透明背景，文字 `{colors.body}`，字体 `{typography.body-strong}`，内边距 `8px 12px`，圆角 `{rounded.md}`。
- 激活状态：背景变为 `{colors.surface-card}`（白色），文字 `{colors.ink}` —— 标签卡片从奶油底色中升起，作为选中状态的视觉信号。

**`pill-tab`** + **`pill-tab-active`** — 紧凑型筛选胶囊
- 默认：透明背景，文字 `{colors.body}`，字体 `{typography.button-sm}`，内边距 `6px 14px`，圆角 `{rounded.full}`。
- 激活状态：背景变为 `{colors.ink}`，文字 `{colors.on-dark}` —— 选中时胶囊完全翻转。

**`badge-uppercase`** — 纯文本辅助标签
- 背景透明，文字 `{colors.body}` 用 `{typography.utility-xs}`（大写）显示 —— 用于列表中的分类前缀（“FEATURE FLAG”、“EXPERIMENT”、“HEATMAP”）。

**`badge-promo`** — 小型内联胶囊
- 背景 `{colors.accent-blue-soft}`，文字 `{colors.link-blue}`，字体 `{typography.caption-xs}`，内边距 `2px 8px`，圆角 `{rounded.full}`。
- “New”、“Beta”、“Coming soon” 胶囊标签叠加在卡片上。

### 输入与表单

**`text-input`** + **`text-input-focused`**
- 默认：背景 `{colors.surface-card}`，文字 `{colors.ink}`，1px 实线 `{colors.hairline}`，字体 `{typography.body-md}`，内边距 `8px 12px`，高度 `36px`，圆角 `{rounded.md}`。
- 聚焦状态：背景相同；2px 实线 `{colors.accent-blue}` 边框替代 1px 细线，并叠加一个半透明 `{colors.focus-ring}` 边框。

**`search-input`** — 帮助搜索框（文档侧边栏，“Ask PostHog AI”）
- 尺寸与 `text-input` 相同，左侧添加一个放大镜图标，颜色为 `{colors.mute}`。

### 卡片与容器

**`product-card`** — 市场推广卡片 / 功能卡片
- 容器：背景 `{colors.surface-card}`（白色），1px 实线 `{colors.hairline}`，内边距 `{spacing.xl}`（24px），圆角 `{rounded.md}`。
- 布局：左上角放置小刺猬插图，`{typography.heading-sm-mixed}` 标题，`{typography.body-sm}` 描述，可选 `{component.button-tertiary}` “了解更多 →” 链接。

**`doc-card`** — 文档文章正文卡片
- 容器：背景 `{colors.surface-doc}`（`#fcfcfa` 暖白色），1px 实线 `{colors.hairline}`，内边距 `{spacing.xl}`（24px），圆角 `{rounded.md}`。
- 包含文档页面内的文章正文部分、代码块、提示横幅和表格。

**`feature-tile`** — 小型营销功能卡片
- 容器：背景 `{colors.surface-card}`，1px 实线 `{colors.hairline}`，内边距 `components.feature-tile.padding`（20px），圆角 `{rounded.md}`。
- 用于首页和工作流页面的 3 列或 4 列网格中 —— 配合一个小图标和一条 1 行描述。

**`pricing-tier-card`** — 价格计划卡片
- 容器：背景 `{colors.surface-card}`，1px 实线 `{colors.hairline}`，内边距 `{spacing.xxl}`（32px），圆角 `{rounded.md}`。
- 布局：层级名称在 `{typography.display-lg}`（24px / 800 / -0.6px），大价格+周期，功能清单带勾选图标项目符号，底部放置主操作按钮或次级操作按钮。

**`hedgehog-mascot-card`** — 带边距锚定刺猬的功能卡片
- 与 `{component.product-card}` 相同的边框样式，但右边距或右上角嵌入手绘刺猬插图 —— 品牌标志性卡片变体。

### 提示横幅

**`banner-tip-blue`** + **`banner-tip-green`** + **`banner-tip-red`** + **`banner-tip-purple`**
- 背景 `{colors.accent-blue-soft}` / `{colors.accent-green-soft}` / `{colors.accent-red-soft}` / `{colors.accent-purple-soft}`，文字 `{colors.ink}`，类型 `{typography.body-md}`，内边距 `16px 20px`，圆角 `{rounded.md}`。
- 每个前缀一个内联表情图标（💡 / ✅ / ⚠️ / 📘），后接内联标签和正文内容。
- 仅出现在文档文章主体内。四种颜色提示框家族是品牌在长篇文档中用于内联提示/警告/信息的信息架构词汇。

### 代码

**`code-block`** — 文档卡片中的深色代码示例
- 容器：背景 `{colors.surface-dark}`（深橄榄黑），文字 `{colors.on-dark}` 使用 `{typography.code-sm}`，内边距 `16px 20px`，圆角 `{rounded.md}`。
- 语法高亮使用柔和的强调色（关键词为蓝色，字符串为绿色，数字为紫色）——绝不使用提示框中常见的明亮强调色。

**`inline-code`** — 小型内联 `<code>` 标签
- 背景 `{colors.surface-soft}`，文字 `{colors.ink}` 使用 `{typography.code-xs}`，内边距 `2px 6px`，圆角 `{rounded.xs}`（2px）。
- 用于正文内容中标记代码片段和标识符。

### 导航

**`primary-nav`**
- 背景 `{colors.canvas}`（米色 — 与页面一致），文字 `{colors.ink}`，高度 `56px`，类型 `{typography.body-strong}`，圆角 `{rounded.none}`。
- 布局（桌面端）：左侧为 PostHog 字样标志 + 蜂巢图标，右侧为导航菜单群组（“定价 · 文档 · 社区 · 公司”），右侧群组包含搜索图标、“登录”链接，以及始终为黄色的 `{component.button-primary}` “立即开始 — 免费”胶囊按钮固定在最右侧。

**`sub-nav-strip`** — 次级导航栏（位于主导航栏之下）
- 背景 `{colors.surface-soft}`，文字 `{colors.body}` 使用 `{typography.body-xs}` 字体，高度 `40px`，圆角 `{rounded.none}`。
- 在工作流页面或产品页面中，直接位于主导航栏下方，包含部分锚点链接，右侧有一个上下文“开始使用 →”链接。

**`doc-sidebar`** — 固定文档页左侧侧边栏
- 背景 `{colors.canvas}`，文字 `{colors.body}` 使用 `{typography.body-xs}` 字体，宽度 `240px`，圆角 `{rounded.none}`。
- 布局：顶部为搜索输入框“询问 PostHog AI”，随后是垂直排列的章节标题，每个标题带有小型圆角轮廓图标小插图，激活标题下则嵌套显示缩进的项目链接。

**顶部导航（移动端）**
- 左侧为汉堡菜单图标，中央为 PostHog 品牌标识加刺猬图标，右侧为搜索功能和固定黄色“开始使用 — 免费”CTA。主导航栏折叠为一个从左侧滑出的全高度抽屉。

### 页脚

**`footer-section`**
- 背景 `{colors.canvas}`，文字 `{colors.body}` 使用 `{typography.body-xs}` 字体，内边距 `32px 24px`，圆角 `{rounded.none}`，顶部带有 1px `{colors.hairline}` 分隔线。
- 布局：6 列横向链接网格（产品 · 资源 · 公司 · 社区 · 价格 · 法律），每列带有 `{typography.utility-xs}`（大写）标题，下方以 `{typography.body-xs}` `{colors.body}` 字体垂直排列链接。
- 底部行：PostHog 品牌标识加小型刺猬插图，版权信息使用 `{typography.caption-xs}` `{colors.mute}` 字体，右侧为社交图标行。

### 行内

**`link-inline`** — 正文段落中的锚点链接
- `{colors.link-teal}` (`#1078a3`) 在正文文字中，默认无下划线；聚焦时出现下划线。品牌的主链接颜色。

## 设计建议与禁忌

> **中文导读**　应用到分析工具时，保持“暖底手绘技术插画”的视觉层次。用于正式公报前，先复核信息密度与主操作的可见性。

### 做
- 使用 `{colors.canvas}`（米色 — `#eeefe9`）作为页面正文背景。绝不以纯白色替代画布。
- 将 `{colors.primary}`（黄色橙色）仅用于主操作按钮胶囊形按钮。"立即开始 — 免费" 是品牌的锚点。
- 将品牌标志与刺猬插图一同呈现，而非单独作为标志。刺猬即是品牌身份。
- 所有文本角色均使用 IBM Plex Sans Variable — 正文 400，强调 600/700，展示 800。
- 内容区块以 `{spacing.section}`（80px）的节奏堆叠，其间无装饰性分隔线；让米色画布连续不间断。
- 仅在文档文章正文内使用 `{component.banner-tip-blue}` / `-green` / `-red` / `-purple` 用于提示/警告/注意面板 — 保持营销元素不进入四色提示家族。
- 每个代码示例均搭配深色 `{component.code-block}` 背景；内联 `<code>` 芯片使用 `{component.inline-code}`（米色背景柔和芯片）。
- 在首页和工作流页面的特征区块边距中固定嵌入刺猬吉祥物插图 — 这是系统的标志性装饰。

### 不做
- 不在卡片上添加阴影效果。卡片平铺于米色背景上，仅带有细窄橄榄色边框。
- 不添加第二个饱和色调的主操作按钮。黄色橙色是系统中唯一的高对比色。
- 不将奶油色背景替换为纯白色或全屏深色首屏带。奶油色是品牌标识。
- 不使用四色提示横幅柔和色（`{colors.accent-blue-soft}`, `-green`, `-red`, `-purple`）作为营销卡片背景。它们仅属于内联文档内容。
- 不用通用图标集替代刺猬插画。角色系统是品牌标识。
- 不在 `{typography.heading-sm}`、`{typography.utility-xs}` 和 `{typography.caption-xs}` 之外使用大写转换。大写仅用于眉栏和页脚分类标题。
- 不在除 `{component.pricing-tier-card}` 外的所有方向为卡片添加 32px+ 内边距。标准卡片内部边距为 24px。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| ultrawide | 1920px+ | 内容最大宽度保持在 1280px；外边距扩展至 ~80px |
| desktop-large | 1440px | 默认 — 4 及以上屏幕显示功能卡片网格，240px 固定文档侧边栏可见 |
| desktop | 1280px | 与桌面大屏相同布局，但外边距更窄 |
| desktop-small | 1024px | 4 及以上屏幕卡片收缩为 3 及以上屏幕；文档侧边栏保持可见 |
| tablet | 768px | 3 及以上屏幕卡片收缩为 2 及以上屏幕；文档侧边栏收缩为顶部折叠面板；主导航变为汉堡菜单 |
| mobile | 480px | 全部内容为单列；首屏 `{typography.display-xl}` 根据屏幕尺寸缩放 36px → ~28px |
| mobile-narrow | 320px | 模块间距收紧至 32px |

### 触摸目标
所有交互元素符合 WCAG AA 标准（≥ 40×40px）。`{component.button-primary}` 和 `{component.button-secondary}` 位于 40px 高度，具有 16px 内边距。`{component.text-input}` 位于 36px（略低于 AAA 但高于 AA 在此尺寸下）。`{component.pill-tab}` 高度约为 32–36px，具有 14px 内边距，延伸至约 44px 可点击区域（通过内边距实现）。文档侧边栏项使用 14px 字体，行高约为 ~32px，垂直内边距为 6px，形成约 44px 的点击行高。

### 压缩策略
- **主导航：** 桌面端水平集群 → 平板端汉堡菜单抽屉在 768px。黄色“立即开始 — 免费”操作按钮在所有断点均保持可见。
- **子导航条：** 桌面端水平锚点行 → 平板端水平滚动 → 移动端下拉选择。
- **营销卡片网格：** 4 及以上 → 3 及以上 → 2 及以上 → 1 及以上在 1024、768 和 480px 处；移动端栏间距从 16px 降至 12px。
- **定价网格：** 3 及以上 → 2+1 → 1 及以上在平板及以下设备中堆叠。
- **文档布局：** 桌面端 240px 侧边栏 + 720px 文章内容 → 平板端侧边栏折叠为顶部折叠面板 → 移动端完全折叠为折叠面板。
- **页脚：** 6 及以上设备为链接列 → 平板端为 3 列 → 移动端为 2 列。
- **节区内边距：** 桌面端 `{spacing.section}`（80px）→ 平板端 64px → 移动端 48px。
- **首屏主标题：** `{typography.display-xl}` (36px) 在桌面端，缩放至移动端约 28px，行高保持为 1.5。

### 图片行为
系统中唯一的“图像”是手绘刺猬插图，以内联 SVG 形式呈现。它们在每个断点处均保持自然比例，并通过 CSS `width: auto; max-width: 100%` 实现缩放。由于没有摄影内容，因此无需响应式图像方向设计。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。提取其 YAML 配置并验证每个属性均能正确解析。
2. 直接引用组件名称和令牌（`{colors.primary}`, `{component.button-primary-pressed}`, `{rounded.md}`）—— 不作同义改写。
3. 编辑后运行 `npx @google/design.md lint DESIGN.md` — `broken-ref`、`contrast-ratio` 和 `orphaned-tokens` 警告自动标记问题。
4. 新增变体作为独立组件条目（`-pressed`, `-disabled`, `-focused`）—— 不将其嵌入正文内容中。
5. 正文默认使用 `{typography.body-md}`（16px / 400 / 1.5）；强调时使用 `{typography.body-strong}`；严格保留 `{typography.display-lg}`（24px / 800）用于营销展示场景。
6. 每个视口内保持 `{colors.primary}` 的稀缺性 — 每个折叠区域最多一个黄色橙色胶囊形按钮。
7. 引入新组件时，先询问是否能用现有卡片 + 6px-圆角 + 米色底板的语汇表达，再决定是否新增组件 token。系统的强项在于几乎无需新增新元素。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- **移动端截图未捕获** — 响应式行为基于桌面端证据和断点堆栈，合成 PostHog 的移动端模式（汉堡菜单、单列网格、文档侧边栏折叠面板）。
- **悬停状态未按系统政策记录**。
- **产品内应用界面元素**（PostHog 控制台、图表、会话回放播放器）未包含在捕获范围内——此处文档的是营销网站，而非产品内的分析界面。
- **认证界面元素**（登录弹窗、账户控制台、账单设置）未包含在捕获页面中。
- **表单验证状态**除聚焦状态输入外的其他状态未出现在捕获的界面中。
- **营销插画集合**——完整的刺猬角色姿态库未在此处列出；特定姿态（白大褂刺猬、终端刺猬、吊床刺猬）在截图中被注明可见，但完整资产库是页面特定的。

## 设计词元原值

```yaml
---
version: alpha
name: PostHog-design-analysis
description: |
  A playful developer-tools system rendered on a warm cream canvas with hand-drawn hedgehog mascots dotted across every page like marginalia in a sketchbook. The chrome reads like a friendly engineering blog: olive-gray ink (#4d4f46) for body, deep olive-charcoal (#23251d) for headlines, IBM Plex Sans Variable typography in tight 1.43-line-height paragraphs, and a single saturated yellow-orange CTA pill (#f7a501) carrying every primary action. The system actively rejects the genre's typical somber dark-tech aesthetic in favor of a creamy, textbook-illustration sensibility — bordered cards stack on the cream canvas with 4–6px radii, doc sidebars use rounded outline-icon mini-illustrations, and the home page leans on cartoon characters (hedgehogs in lab coats, hedgehogs at terminals, hedgehogs in lounge chairs) as its signature decoration. Code samples and product analytics charts live inside white-on-cream cards with thin olive borders; the contrast between the playful illustration and the data-dense product imagery is the brand's signature voice.

colors:
  primary: "#f7a501"
  primary-pressed: "#dd9001"
  primary-active: "#b17816"
  on-primary: "#23251d"
  ink: "#23251d"
  body: "#4d4f46"
  charcoal: "#33342d"
  mute: "#6c6e63"
  ash: "#9b9c92"
  stone: "#b6b7af"
  hairline: "#bfc1b7"
  hairline-soft: "#dcdfd2"
  on-dark: "#ffffff"
  canvas: "#eeefe9"
  surface-soft: "#e5e7e0"
  surface-card: "#ffffff"
  surface-doc: "#fcfcfa"
  surface-dark: "#23251d"
  link-blue: "#1d4ed8"
  link-teal: "#1078a3"
  accent-blue: "#2c84e0"
  accent-blue-soft: "#dceaf6"
  accent-red: "#cd4239"
  accent-red-soft: "#f7d6d3"
  accent-green: "#2c8c66"
  accent-green-soft: "#d9eddf"
  accent-purple: "#7c44a6"
  accent-purple-soft: "#e7d8ee"
  focus-ring: "rgba(59,130,246,0.5)"

typography:
  display-xl:
    fontFamily: IBM Plex Sans Variable
    fontSize: 36px
    fontWeight: 700
    lineHeight: 1.5
    letterSpacing: 0
  display-lg:
    fontFamily: IBM Plex Sans Variable
    fontSize: 24px
    fontWeight: 800
    lineHeight: 1.33
    letterSpacing: -0.6px
  heading-lg:
    fontFamily: IBM Plex Sans Variable
    fontSize: 21px
    fontWeight: 700
    lineHeight: 1.4
    letterSpacing: -0.5px
  heading-md:
    fontFamily: IBM Plex Sans Variable
    fontSize: 20px
    fontWeight: 700
    lineHeight: 1.4
    letterSpacing: 0
  heading-sm:
    fontFamily: IBM Plex Sans Variable
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.5
    letterSpacing: 0
    textTransform: uppercase
  heading-sm-mixed:
    fontFamily: IBM Plex Sans Variable
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.56
    letterSpacing: 0
  body-md:
    fontFamily: IBM Plex Sans Variable
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  body-strong:
    fontFamily: IBM Plex Sans Variable
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.5
    letterSpacing: 0
  body-sm:
    fontFamily: IBM Plex Sans Variable
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.71
    letterSpacing: 0
  body-sm-strong:
    fontFamily: IBM Plex Sans Variable
    fontSize: 15px
    fontWeight: 600
    lineHeight: 1.71
    letterSpacing: 0
  body-xs:
    fontFamily: IBM Plex Sans Variable
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.43
    letterSpacing: 0
  caption-md:
    fontFamily: IBM Plex Sans Variable
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.71
    letterSpacing: 0
  caption-sm:
    fontFamily: IBM Plex Sans Variable
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0
  caption-xs:
    fontFamily: IBM Plex Sans Variable
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.33
    letterSpacing: 0
    textTransform: uppercase
  utility-xs:
    fontFamily: IBM Plex Sans Variable
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1.33
    letterSpacing: 0
    textTransform: uppercase
  link-md:
    fontFamily: IBM Plex Sans Variable
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  button-md:
    fontFamily: IBM Plex Sans Variable
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.5
    letterSpacing: 0
  button-sm:
    fontFamily: IBM Plex Sans Variable
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1
    letterSpacing: 0
  code-sm:
    fontFamily: ui-monospace
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
    letterSpacing: 0
  code-xs:
    fontFamily: Source Code Pro
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.43
    letterSpacing: 0

rounded:
  none: 0px
  xs: 2px
  sm: 4px
  md: 6px
  lg: 8px
  full: 9999px

spacing:
  xxs: 2px
  xs: 4px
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
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 8px 16px
    height: 40px
  button-primary-pressed:
    backgroundColor: "{colors.primary-pressed}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
  button-secondary:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 8px 16px
    height: 40px
  button-tertiary:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: 8px 12px
  button-disabled:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ash}"
    rounded: "{rounded.md}"
  text-input:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 8px 12px
    height: 36px
  text-input-focused:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
  search-input:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 8px 12px
    height: 36px
  product-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 24px
  doc-card:
    backgroundColor: "{colors.surface-doc}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 24px
  feature-tile:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.heading-sm-mixed}"
    rounded: "{rounded.md}"
    padding: 20px
  pricing-tier-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 32px
  hedgehog-mascot-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 24px
  product-tab:
    backgroundColor: "transparent"
    textColor: "{colors.body}"
    typography: "{typography.body-strong}"
    rounded: "{rounded.md}"
    padding: 8px 12px
  product-tab-active:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-strong}"
    rounded: "{rounded.md}"
  pill-tab:
    backgroundColor: "transparent"
    textColor: "{colors.body}"
    typography: "{typography.button-sm}"
    rounded: "{rounded.full}"
    padding: 6px 14px
  pill-tab-active:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-sm}"
    rounded: "{rounded.full}"
  badge-uppercase:
    backgroundColor: "transparent"
    textColor: "{colors.body}"
    typography: "{typography.utility-xs}"
    rounded: "{rounded.none}"
  badge-promo:
    backgroundColor: "{colors.accent-blue-soft}"
    textColor: "{colors.link-blue}"
    typography: "{typography.caption-xs}"
    rounded: "{rounded.full}"
    padding: 2px 8px
  banner-tip-blue:
    backgroundColor: "{colors.accent-blue-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 16px 20px
  banner-tip-green:
    backgroundColor: "{colors.accent-green-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 16px 20px
  banner-tip-red:
    backgroundColor: "{colors.accent-red-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 16px 20px
  banner-tip-purple:
    backgroundColor: "{colors.accent-purple-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 16px 20px
  code-block:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.code-sm}"
    rounded: "{rounded.md}"
    padding: 16px 20px
  inline-code:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.code-xs}"
    rounded: "{rounded.xs}"
    padding: 2px 6px
  primary-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-strong}"
    rounded: "{rounded.none}"
    height: 56px
  sub-nav-strip:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.body}"
    typography: "{typography.body-xs}"
    rounded: "{rounded.none}"
    height: 40px
  doc-sidebar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-xs}"
    rounded: "{rounded.none}"
    width: 240px
  footer-section:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-xs}"
    rounded: "{rounded.none}"
    padding: 32px 24px
  link-inline:
    textColor: "{colors.link-teal}"
    typography: "{typography.link-md}"
---
```
