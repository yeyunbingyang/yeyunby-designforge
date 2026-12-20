# HashiCorp · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　黑色底板上用不同强调色区分产品和资源。先列变化数量，再说明受影响的节点。

HashiCorp 的营销画布是一个近乎纯黑的底色，用于承载多个产品线，却从未显得千篇一律。主导的底色是 `{colors.canvas}`（纯黑），叠加了 `{colors.surface-1}` 深灰卡片和 1px 透明灰色细线。金属色系是单色的——白色胶囊形按钮（`{components.button-primary}`）、白色文字、灰色次要文字——但系统通过一组**各产品专属的强调色**来标识某个区域属于哪个 HashiCorp 工具：Terraform 紫色、Vault 黄色、Consul 红色、Waypoint 青色、Vagrant 蓝色、Nomad 绿色、Boundary 珊瑚色。

显示类型为 **hashicorpSans**，字重 600/700，字行高紧凑（1.17–1.21）；正文类型为同一字族，字重 500，字行高刻意放松（1.50–1.71）——这种对比呈现出编辑风格，而非企业模板风格。CTA 使用小 `{rounded.md}` 8px 圆角而非胶囊形，使系统整体读感保持开发者导向，而非消费者导向。

核心组件是 **product-card** 家族——每个 HashiCorp 产品在首页和基础设施页面均有专属颜色卡片变体，Terraform 采用紫色底色，Vault 采用黄色，Waypoint 采用青色。这些并非装饰性渐变，而是身份表达表面。读者在滚动页面时，仅凭一眼即可判断某部分内容对应哪个产品。

**关键特性：**
- 黑底营销系统：`{colors.canvas}` 是首屏、正文、定价、对比表格及页脚的统一底色。
- **按产品颜色标识**：Terraform `{colors.product-terraform}`，Vault `{colors.product-vault}`，Waypoint `{colors.product-waypoint}`，Vagrant `{colors.product-vagrant}`，Consul `{colors.product-consul}`，Nomad `{colors.product-nomad}`，Boundary `{colors.product-boundary}`——每个产品均有专属按钮与卡片变体。
- 首屏标题使用 hashicorpSans 600/700 字体，行高 1.17–1.21（紧凑）；正文使用相同字体族，字号 500，字距 1.50–1.71（宽松）——比例间距体现品牌调性。
- CTA 形状为 `{rounded.md}` 8px —— 不是胶囊形 —— 保持系统阅读感为开发者工具而非消费者应用。
- 使用深灰底面抬升（canvas → surface-1 → surface-2）而非阴影驱动的层级。
- 1px 透明灰细线 (`rgba(178,182,189,0.1)`) 定义卡片和分隔线 —— 边界更靠“感知”而非“视觉”呈现。
- 标题字体 (12–13px，600 字重，0.6px 正向字距，大写) 标记每个部分为分类标签。

## 配色

> **中文导读**　先看主色 `#000000`，再对照以下色值在背景、文字和操作中的分工。`primary`（#000000）、`on-primary`（#ffffff）、`accent-blue`（#2b89ff）、`ink`（#ffffff）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#000000` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `accent-blue` | `#2b89ff` | `强调` |
| `ink` | `#ffffff` | `文字与图形` |
| `ink-muted` | `#b2b6bd` | `文字与图形` |
| `ink-subtle` | `#656a76` | `文字与图形` |
| `canvas` | `#000000` | `画布` |
| `surface-1` | `#15181e` | `界面表面` |
| `surface-2` | `#1f232b` | `界面表面` |
| `surface-3` | `#3b3d45` | `界面表面` |
| `hairline` | `#3b3d45` | `细边线` |
| `hairline-soft` | `#252830` | `细边线` |
| `inverse-canvas` | `#ffffff` | `反色` |
| `inverse-ink` | `#000000` | `反色` |
| `product-terraform` | `#7b42bc` | `专用色，参照下文` |
| `product-terraform-bright` | `#911ced` | `专用色，参照下文` |
| `product-vault` | `#ffcf25` | `专用色，参照下文` |
| `product-consul` | `#e62b1e` | `专用色，参照下文` |
| `product-waypoint` | `#14c6cb` | `专用色，参照下文` |
| `product-waypoint-deep` | `#12b6bb` | `专用色，参照下文` |
| `product-vagrant` | `#1868f2` | `专用色，参照下文` |
| `product-nomad` | `#00ca8e` | `专用色，参照下文` |
| `product-boundary` | `#f24c53` | `专用色，参照下文` |
| `amber-100` | `#fbeabf` | `专用色，参照下文` |
| `amber-200` | `#bb5a00` | `专用色，参照下文` |
| `blue-7` | `#101a59` | `专用色，参照下文` |
| `semantic-success` | `#00ca8e` | `语义状态` |
| `semantic-warning` | `#ffcf25` | `语义状态` |
| `semantic-error` | `#e62b1e` | `语义状态` |
| `semantic-visited` | `#a737ff` | `语义状态` |

> 来源页面：hashicorp.com/en（首页），/en/infrastructure-cloud，/en/products/terraform，/en/pricing，/en/resources?contentType=PDF。

### 品牌与强调色
- **黑色** ({colors.primary})：系统主底色。画布、页脚、对比表格、首屏 —— 全部为黑色。
- **白色** ({colors.on-primary})：在黑色背景上反色文字；画布为 `button-primary`。
- **强调蓝** ({colors.accent-blue})：营销界面中的超链接。
- **已访问紫** ({colors.semantic-visited})：已访问链接状态。

### 界面底色
- **画布** ({colors.canvas})：默认页面背景。
- **底面 1** ({colors.surface-1})：深灰，比画布高一级 —— 用于功能卡片、定价卡片、资源图块。
- **界面底色 2** ({colors.surface-2}): 两级之上 — 主视觉定价卡片、次要按钮、悬停产品高光。
- **界面底色 3** ({colors.surface-3}): 三级之上 — 小型芯片、徽章、子导航背景。
- **细线** ({colors.hairline}): 卡片和分隔线的 1px 边框。
- **细线柔和** ({colors.hairline-soft}): 更柔和的分隔线 — 比较表行。
- **反色画布** ({colors.inverse-canvas}): 纯白色 — 仅用于 `button-primary` 的界面底色。

### 文字
- **墨色** ({colors.ink}): 所有标题及强调正文字体 — 纯白色。
- **墨色中性** ({colors.ink-muted}): #b2b6bd 上的二级文字 — 元信息、页脚列。
- **墨色细微** ({colors.ink-subtle}): #656a76 上的三级文字 — 表单辅助文本、时间戳、脚注。

### 产品专属标识（签名）
HashiCorp 的营销并非依靠单一强调色统一，而是通过各产品专属的强调色系统来标识每个工具所属的模块。

- **Terraform 紫色** ({colors.product-terraform}): Terraform 模块、Terraform 主操作按钮、首页主视觉中的紫色 3D 立方体。
- **Terraform 饱和色** ({colors.product-terraform-bright}): 饱和高亮 — Terraform 页面中链接的强调。
- **Vault 黄色** ({colors.product-vault}): Vault 模块及主操作按钮。
- **Consul 红色** ({colors.product-consul}): Consul 模块。
- **Waypoint 青色** ({colors.product-waypoint}): Waypoint 模块，深变体 `{colors.product-waypoint-deep}` 用于悬停/激活状态。
- **Vagrant 蓝色** ({colors.product-vagrant}): Vagrant 模块。
- **Nomad 绿色** ({colors.product-nomad}): Nomad 模块。
- **边界珊瑚** ({colors.product-boundary}): 边界区域。

### 语义色
- **成功** ({colors.semantic-success}): 正向状态（也用作 Nomad 绿色）。
- **警告** ({colors.semantic-warning}): 警告状态（也用作 Vault 黄色）。
- **错误** ({colors.semantic-error}): 错误状态（也用作 Consul 红色）。
- **琥珀 100** ({colors.amber-100}): 温和的暖色高亮 —— 提取但使用极少。
- **琥珀 200** ({colors.amber-200}): 饱和琥珀色用于警示徽章。
- **蓝色 7** ({colors.blue-7}): 深海军蓝，用于统一核心渐变。

## 字体排版

> **中文导读**　标题样张使用 `hashicorpSans`，字号 `80px`，字重 `700`，行高 `1.17`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `hashicorpSans` | `80px` | `700` | `1.17` | `-2.5px` |
| `display-lg` | `hashicorpSans` | `56px` | `700` | `1.18` | `-1.6px` |
| `display-md` | `hashicorpSans` | `40px` | `600` | `1.19` | `-1.0px` |
| `headline` | `hashicorpSans` | `28px` | `600` | `1.21` | `-0.6px` |
| `card-title` | `hashicorpSans` | `22px` | `600` | `1.18` | `-0.4px` |
| `subhead` | `hashicorpSans` | `20px` | `600` | `1.35` | `-0.2px` |
| `body-lg` | `hashicorpSans` | `18px` | `500` | `1.69` | `0` |
| `body` | `hashicorpSans` | `16px` | `500` | `1.5` | `0` |
| `body-sm` | `hashicorpSans` | `14px` | `500` | `1.71` | `0` |
| `caption` | `hashicorpSans` | `13px` | `500` | `1.38` | `0.2px` |
| `button` | `hashicorpSans` | `14px` | `600` | `1.29` | `0` |
| `eyebrow` | `hashicorpSans` | `12px` | `600` | `1.23` | `0.6px` |

### 字体族

- **hashicorpSans** — HashiCorp 自研营销字体。几何化、简洁，略带人文主义。备用字体栈 `__hashicorpSans_Fallback_96f0ca`（系统字体），然后 `-apple-system, BlinkMacSystemFont, Segoe UI, helvetica, arial`。

同一字体族涵盖标题、正文、按钮和副标题 —— 无独立的标题 + 正文组合。层级通过字重（500 正文 / 600 强调 / 700 标题）和刻意的行高对比实现（标题行高紧凑，正文行高宽松）。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 80px | 700 | 1.17 | -2.5px | 最大首屏标题 |
| `{typography.display-lg}` | 56px | 700 | 1.18 | -1.6px | 小节开头标题 |
| `{typography.display-md}` | 40px | 600 | 1.19 | -1.0px | 子小节标题 |
| `{typography.headline}` | 28px | 600 | 1.21 | -0.6px | 价格层级标题、CTA 广告栏标题 |
| `{typography.card-title}` | 22px | 600 | 1.18 | -0.4px | 功能卡片标题 |
| `{typography.subhead}` | 20px | 600 | 1.35 | -0.2px | 长段引言段落 |
| `{typography.body-lg}` | 18px | 500 | 1.69 | 0 | 首屏副标题，引导正文 |
| `{typography.body}` | 16px | 500 | 1.50 | 0 | 默认正文 |
| `{typography.body-sm}` | 14px | 500 | 1.71 | 0 | 卡片正文，页脚列标签 |
| `{typography.caption}` | 13px | 500 | 1.38 | 0.2px | 元数据，对比单元格标签 |
| `{typography.button}` | 14px | 600 | 1.29 | 0 | 胶囊形/方形 CTA 按钮 |
| `{typography.eyebrow}` | 12px | 600 | 1.23 | 0.6px | 大写标题行 |

### 排版原则

- **在显示文本上紧凑，在正文上宽松。** 显示文本行高为 1.17–1.21；正文提升至 1.50–1.71。字号与行高对比体现层级。
- **字重层级较轻。** 500 正文 / 600 强调 / 700 显示。无浅灰或纯黑极端——品牌呈现为工程化设计。
- **标题行采用正向字距大写 12px 作为节标题。** 每个有意义的节都配有标题上方的大写标题行。
- **不使用等宽字体。** 尽管是开发者工具品牌，营销界面不使用等宽字体——代码语调保留于产品内部界面。

### 关于字体替代方案

若未使用 hashicorpSans，合适的开源替代字体包括 **Inter**（几何字符集最接近）、**Geist Sans** 或 **IBM Plex Sans**。Inter 在 500 / 600 / 700 字重下，其比例与 hashicorpSans 接近；预计需手动将行高下调约 ~0.02 以匹配。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `hair`（1px）、`xxs`（4px）、`xs`（8px）、`sm`（12px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `hair` | `1px` |
| `xxs` | `4px` |
| `xs` | `8px` |
| `sm` | `12px` |
| `md` | `16px` |
| `lg` | `24px` |
| `xl` | `32px` |
| `xxl` | `48px` |
| `section` | `96px` |

### 间距系统

- **基线单位**：8px（主要增量为 4 / 8 / 12 / 16 / 24 / 32 / 48）。
- **Tokens（前言部分）**：`{spacing.hair}` 1px · `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 24px · `{spacing.xl}` 32px · `{spacing.xxl}` 48px · `{spacing.section}` 96px。
- 卡片内部内边距：产品卡片为 `{spacing.lg}` 24px；定价卡片为 `{spacing.xl}` 32px；CTA 广告栏为 `{spacing.xxl}` 48px。
- 按钮内边距：10px 垂直 · 18px 水平，适用于 `{components.button-primary}`。
- 全局节奏常量：`{spacing.section}`（96px）为主要部分之间垂直间距。

### 网格与容器

- 最大内容宽度约为 1280px，两侧栏间距在桌面端为 `{spacing.xxl}`，在移动端缩至 `{spacing.lg}`。
- 产品卡片网格在桌面端为 3 列以上，在平板端为 2 列以上，在移动端为 1 列以上。
- 定价层级网格在桌面端为 3 列以上，下方对比表格采用固定宽度左列。
- 资源目录（PDF 库）采用 4 列以上的密集缩略图网格。

### 空白空间设计哲学

深色画布就是空白区域。各部分通过表面抬升（画布 → surface-1）而非通过白色间隙来区分。在同一个区域内，宽裕的 `{spacing.xl}` 32px 间隙分隔卡片；`{spacing.lg}` 24px 间隙分隔行。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0（平铺） | 无阴影，无边框 | 画布-mounted 的显示类型，首屏、页脚 |
| 1（炭灰抬升） | `{colors.surface-1}` 背景 + 1px `rgba(178,182,189,0.1)` 边框 | 默认卡片、资源方块、定价卡片 |
| 2（surface-2 抬升） | `{colors.surface-2}` 背景 + 1px `{colors.hairline}` 边框 | 精选定价卡片、悬停卡片、子导航 |
| 3（产品色相） | 每个产品使用专属强调色背景——Terraform 紫色、Vault 黄色、Waypoint 青色 | 产品展示卡片 |

产品色相层级并非“模态抬升”——它是一种身份标识。Terraform 卡片与特性卡片处于同一 z 平面；区别在于语义，而非深度。

### 装饰性深度

- **3D 产品视觉**——等轴投影的紫色立方体（Terraform）、半透明黄色保险箱（Vault）以及类似产品色调的插图位于首屏区域的右侧列。
- **1px 半透明灰色细线**是主导的边缘——边框可见且不产生竞争。
- **深色模式下无阴影效果。** 卡片通过底色变化实现抬升，从未使用阴影。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（4px）、`sm`（6px）、`md`（8px）、`lg`（12px）。

| 圆角键 | 原值 |
|---|---|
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
| `{rounded.xs}` | 4px | 小型芯片/徽章 |
| `{rounded.sm}` | 6px | 行内标签 |
| `{rounded.md}` | 8px | 所有操作按钮、表单输入项、列表项 |
| `{rounded.lg}` | 12px | 功能卡片、产品卡片、定价卡片 |
| `{rounded.xl}` | 16px | 大型示意图板块 |
| `{rounded.xxl}` | 24px | 操作引导横幅面板 |
| `{rounded.pill}` | 9999px | 眼眉式产品胶囊（小型芯片） |
| `{rounded.full}` | 9999px | 头像圆圈（营销场景中较少出现） |

### 摄影与插图的几何规则

- 产品 3D 图片在容器内采用全 bleed 布局 —— 不使用内嵌圆角遮罩。
- 客户横幅中的 Logo 芯片置于 `{rounded.sm}` 6px 板块上，带有 1px 线宽的边框。
- 资源缩略图使用 `{rounded.lg}` 12px 圆角。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“预览基础设施计划”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.inverse-canvas} · 文字色 {colors.inverse-ink} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 10px 18px` |
| `button-primary-pressed` | `背景色 {colors.inverse-canvas} · 文字色 {colors.inverse-ink} · 排版 {typography.button} · 圆角 {rounded.md}` |
| `button-secondary` | `背景色 {colors.surface-2} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 10px 18px` |
| `button-tertiary` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 10px 18px` |
| `button-product-terraform` | `背景色 {colors.product-terraform} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 10px 18px` |
| `button-product-vault` | `背景色 {colors.product-vault} · 文字色 {colors.inverse-ink} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 10px 18px` |
| `button-product-waypoint` | `背景色 {colors.product-waypoint} · 文字色 {colors.inverse-ink} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 10px 18px` |
| `product-card` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 24px` |
| `product-card-terraform` | `背景色 {colors.product-terraform} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 24px` |
| `product-card-vault` | `背景色 {colors.product-vault} · 文字色 {colors.inverse-ink} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 24px` |
| `product-card-waypoint` | `背景色 {colors.product-waypoint} · 文字色 {colors.inverse-ink} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 24px` |
| `feature-card` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 24px` |
| `pricing-card` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 32px` |
| `pricing-card-featured` | `背景色 {colors.surface-2} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.lg} · 内边距 32px` |
| `resource-card` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.lg} · 内边距 16px` |
| `text-input` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.md} · 内边距 10px 14px` |
| `text-input-focused` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.md} · 内边距 10px 14px` |
| `product-pill` | `背景色 {colors.surface-1} · 文字色 {colors.ink-muted} · 排版 {typography.caption} · 圆角 {rounded.pill} · 内边距 4px 10px` |
| `top-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.xs} · 高度 64px` |
| `comparison-row` | `背景色 {colors.canvas} · 文字色 {colors.ink-muted} · 排版 {typography.body-sm} · 圆角 {rounded.xs}` |
| `cta-banner` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.subhead} · 圆角 {rounded.xxl} · 内边距 48px` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.ink-muted} · 排版 {typography.caption} · 圆角 {rounded.xs} · 内边距 64px 32px` |

### 按钮

**`button-primary`** — 白色圆角矩形 CTA。所有页面均作为主要操作按钮使用。
- 背景 `{colors.inverse-canvas}`，文字颜色 `{colors.inverse-ink}`，排版 `{typography.button}`，内边距 10px 18px，圆角 `{rounded.md}`。
- 按下状态保持在 `button-primary-pressed` 中。

**`button-secondary`** — 深灰圆角矩形。次要操作按钮，“查看文档” / “联系销售”。
- 背景 `{colors.surface-2}`，文字颜色 `{colors.ink}`，排版 `{typography.button}`，圆角 `{rounded.md}`，内边距 10px 18px。

**`button-tertiary`** — 画布上的纯鬼影按钮，仅文字处理。
- 背景 `{colors.canvas}`，文字颜色 `{colors.ink}`，排版 `{typography.button}`，圆角 `{rounded.md}`，内边距 10px 18px。

**`button-product-terraform`** — 在 Terraform 页面上的 Terraform 色调 CTA。
- 背景 `{colors.product-terraform}`，文字颜色 `{colors.ink}`，排版 `{typography.button}`，圆角 `{rounded.md}`，内边距 10px 18px。

**`button-product-vault`** — Vault 黄色 CTA。
- 背景 `{colors.product-vault}`，文字 `{colors.inverse-ink}`（黄色需深色文字），字体 `{typography.button}`，圆角 `{rounded.md}`，内边距 10px 18px。

**`button-product-waypoint`** — Waypoint 青色 CTA。
- 背景 `{colors.product-waypoint}`，文字颜色 `{colors.inverse-ink}`，排版 `{typography.button}`，圆角 `{rounded.md}`，内边距 10px 18px。

（Vagrant 蓝色、Nomad 绿色、Consul 红色、Boundary 腐殖色遵循各自 `{colors.product-*}` token 的模式。）

### 卡片与容器

**`product-card`** — 默认产品展示卡片 — 表面-1 深灰。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.body}`，圆角 `{rounded.lg}`，内边距 24px。

**`product-card-terraform`** — 带 Terraform 紫色底色的产品卡片（用作身份表面，非模态层级）。
- 背景 `{colors.product-terraform}`，文字颜色 `{colors.ink}`，排版 `{typography.body}`，圆角 `{rounded.lg}`，内边距 24px。

**`product-card-vault`** — Vault 黄色底色。
- 背景 `{colors.product-vault}`，文字 `{colors.inverse-ink}`，其余结构相同。

**`product-card-waypoint`** — Waypoint 青色底色。
- 背景 `{colors.product-waypoint}`，文字 `{colors.inverse-ink}`，其余结构相同。

（其他产品变体遵循相同形状，对应各自的产品令牌。）

**`feature-card`** — 在表面-1 上展示的通用功能亮点。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.body}`，圆角 `{rounded.lg}`，内边距 24px。

**`pricing-card`** — 价格层级在 `/en/pricing` 上。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.body}`，圆角 `{rounded.lg}`，内边距 32px。

**`pricing-card-featured`** — 推荐层级（通过表面抬升进行视觉强调）。
- 背景 `{colors.surface-2}`，其余结构相同。

**`resource-card`** — 在资源目录中作为 PDF / 白皮书 / 指南卡片显示。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.body-sm}`，圆角 `{rounded.lg}`，内边距 16px。

### 输入与表单

**`text-input`** + **`text-input-focused`** — 在定价座位数和联系表单中作为表单字段。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.body}`，圆角 `{rounded.md}`，内边距 10px 14px。
- 聚焦状态保持相同的表面；聚焦环为 1px `{colors.accent-blue}` 轮廓。

### 胶囊与薯片

**`product-pill`** — 用于在首屏标题上方及资源卡片上标注内容所属产品的小型产品名称胶囊。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink-muted}`，排版 `{typography.caption}`，圆角 `{rounded.pill}`，内边距 4px 10px。

### 对比表

**`comparison-row`** — 价格对比表中的单行。
- 背景 `{colors.canvas}`，文字 `{colors.ink-muted}`，类型 `{typography.body-sm}`。行分隔线为 `{colors.hairline-soft}`。

### 主操作横幅

**`cta-banner`** — 用于长内容页面底部的大型圆角面板，配有一个关闭操作的主行动按钮。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.subhead}`，圆角 `{rounded.xxl}`，内边距 48px。

### 导航

**`top-nav`** — 固定的黑色条，左侧为 HashiCorp 标志，中心对齐主导航链接，右侧为一对 `button-primary`（“注册”）+ `button-secondary`（“登录”）。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-sm}`，高度 64px。
- 移动端：主导航链接折叠为汉堡菜单；主行动按钮始终可见。

### 页脚

**`footer`** — 在 `{colors.canvas}` 上的密集链接网格，左侧为品牌标志，右侧为 5–6 列的标题字号链接。
- 背景 `{colors.canvas}`，文字 `{colors.ink-muted}`，字体 `{typography.caption}`，内边距 64px 32px。

## 设计建议与禁忌

> **中文导读**　应用到多产品平台时，保持“黑底多色技术分区”的视觉层次。用于单品画廊前，先复核信息密度与主操作的可见性。

### 做

- 将 `{colors.canvas}`（黑色）和 `{colors.surface-1}`（灰黑色）作为系统两大基础底色，页面中的每个区块均使用其中之一。
- 当介绍某个 HashiCorp 产品相关内容时，需一致使用该产品的 `{colors.product-*}` 颜色令牌 —— 用于该部分的胶囊按钮、主行动按钮，以及（视情况）展示卡片的背景色。
- 主行动按钮使用 `{rounded.md}` 8px；HashiCorp 品牌体现为工程化，而非消费级。
- 将紧凑的显示行高（1.17–1.21）与宽松的正文行高（1.50–1.71）搭配使用。这种对比正是品牌调性的体现。
- 每个有意义的板块上方均使用眉线字体（`{typography.eyebrow}`，大写，0.6px 字距）。
- 使用表面抬升（canvas → surface-1 → surface-2）在深色背景下表达层级。
- 保留产品色卡用于产品身份；保持通用功能卡片使用 `{colors.surface-1}`。

### 不做

- 不发布浅色模式的营销页面。HashiCorp 的营销品牌本身就是深色。
- 不在文档规定的 `ink` / `ink-muted` / `ink-subtle` 颜色集之外引入中灰文本。
- 不将 CTA 角度设计为方形 —— 使用 `{rounded.md}` 8px，而非 0px。
- 不在非该产品主题的页面上使用产品强调色作为 CTA。Vault 页面使用 Terraform 紫色属于品牌违规。
- 不在同一视口内混合多个产品强调色 —— 系统声明“本部分属于 THIS 工具”，混合强调色会破坏这一信号。
- 不在深色背景下添加阴影；表面抬升承担层级效果。
- 不用仅用于标题的无衬线字体替换 `hashicorpSans`，也不用不同字体族用于正文。品牌通过全层级统一的字体族保持一致性。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 桌面-XL | 1440px | 默认桌面布局 |
| 桌面端 | 1280px | 价格 3 级及以上网格保持不变 |
| 平板端 | 1024px | 产品卡片网格 3 级 → 2 级 |
| 大屏移动端 | 768px | 价格对比变为按层级展开的折叠面板；导航变为汉堡菜单 |
| 移动端 | 480px | 单列布局；display-xl 在 80px → ~36px 时缩放 |

### 触摸目标

- CTA 按钮（`button-primary`, `button-secondary`）在所有视口下保持 ≥40px 的点击高度。
- 产品胶囊按钮在桌面端为 24px 高，触控视口下增长至 28px。
- 表单输入在触控视口下保持 ≥44px 的点击目标尺寸。

### 压缩策略

- **导航栏**：水平导航，右侧锚定的 CTA 按钮折叠为位于 768px 下方的汉堡菜单，主 CTA 保持在栏内可见。
- **产品卡片网格**：3 列及以上 → 2 列及以上在 1024px 处 → 1 列及以上在 768px 以下。
- **价格对比表**：在 768px 以下折叠为按层级的折叠面板，以避免水平滚动。
- **显示类型**：`{typography.display-xl}` 80px 在移动端向 `{typography.display-md}` 40px 缩放，同时保留负字距百分比。

### 图片行为

- 3D 产品插图（立方体、保险柜等）保持宽高比，永不裁剪；在 768px 以下缩小而非重排。
- 客户Logo滚动条横向缩放，窄宽度下可能换行至第二行。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件，并以其 `components:` 标记名称引用。
2. 在引入一个新板块时，首先需判断它是通用功能类（表面-1）还是产品身份类板块（产品-*颜色）。
3. 正文默认使用`{typography.body}`字号，500字重；仅在CTA横幅和特色卡片中使用`{typography.subhead}`。
4. 编辑完成后运行 `npx @google/design.md lint DESIGN.md`。
5. 新增产品变体作为独立组件条目 (`product-card-nomad`, `button-product-consul` 等)。
6. 将每个产品的配色方案视为身份令牌，而非装饰。一旦在产品上下文之外使用产品颜色，品牌便偏离了方向。
7. 每个部分上方必须有眉标题 —— 忽略它会使部分看起来像是漂浮的。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- 产品颜色的精确十六进制值来自 `--mds-color-*` CSS 变量集，直接提取；这些是 HashiCorp 的官方品牌规范。
- 阴影令牌未被广泛文档化，因为暗色表面系统使用表面抬升而非阴影层级。
- 表单字段的错误和验证样式在检查页面上不可见。
- 暗色模式是唯一的营销模式 —— 光色模式的适配未被文档化。
- Consul、Nomad、Vagrant 和 Boundary 的产品卡片变体遵循已文档化的 Terraform / Vault / Waypoint 模式，但仅在文本中提及；若需要正式条目，可作为 `product-card-consul`、`product-card-nomad` 等添加。

## 设计词元原值

```yaml
---
version: alpha
name: HashiCorp-design-analysis
description: "An enterprise-infrastructure marketing canvas built around a near-black ground (#000000) and a system of per-product accent colors — Terraform purple, Vault yellow, Consul pink, Waypoint cyan, Vagrant blue — that act as identity tokens rather than decorative palette. Display type is hashicorpSans set in 600/700 with tight 1.17–1.21 line-heights; body type runs the same family at 500 weight with relaxed 1.50–1.71 line-heights. Cards live as charcoal surfaces with 1px translucent gray borders; product showcase cards lift into per-product chromatic gradients. The system reads as confident, technical, and intentionally multi-product — every section quietly signals which HashiCorp tool it represents."

colors:
  primary: "#000000"
  on-primary: "#ffffff"
  accent-blue: "#2b89ff"
  ink: "#ffffff"
  ink-muted: "#b2b6bd"
  ink-subtle: "#656a76"
  canvas: "#000000"
  surface-1: "#15181e"
  surface-2: "#1f232b"
  surface-3: "#3b3d45"
  hairline: "#3b3d45"
  hairline-soft: "#252830"
  inverse-canvas: "#ffffff"
  inverse-ink: "#000000"
  product-terraform: "#7b42bc"
  product-terraform-bright: "#911ced"
  product-vault: "#ffcf25"
  product-consul: "#e62b1e"
  product-waypoint: "#14c6cb"
  product-waypoint-deep: "#12b6bb"
  product-vagrant: "#1868f2"
  product-nomad: "#00ca8e"
  product-boundary: "#f24c53"
  amber-100: "#fbeabf"
  amber-200: "#bb5a00"
  blue-7: "#101a59"
  semantic-success: "#00ca8e"
  semantic-warning: "#ffcf25"
  semantic-error: "#e62b1e"
  semantic-visited: "#a737ff"

typography:
  display-xl:
    fontFamily: hashicorpSans
    fontSize: 80px
    fontWeight: 700
    lineHeight: 1.17
    letterSpacing: -2.5px
  display-lg:
    fontFamily: hashicorpSans
    fontSize: 56px
    fontWeight: 700
    lineHeight: 1.18
    letterSpacing: -1.6px
  display-md:
    fontFamily: hashicorpSans
    fontSize: 40px
    fontWeight: 600
    lineHeight: 1.19
    letterSpacing: -1.0px
  headline:
    fontFamily: hashicorpSans
    fontSize: 28px
    fontWeight: 600
    lineHeight: 1.21
    letterSpacing: -0.6px
  card-title:
    fontFamily: hashicorpSans
    fontSize: 22px
    fontWeight: 600
    lineHeight: 1.18
    letterSpacing: -0.4px
  subhead:
    fontFamily: hashicorpSans
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.35
    letterSpacing: -0.2px
  body-lg:
    fontFamily: hashicorpSans
    fontSize: 18px
    fontWeight: 500
    lineHeight: 1.69
    letterSpacing: 0
  body:
    fontFamily: hashicorpSans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.50
    letterSpacing: 0
  body-sm:
    fontFamily: hashicorpSans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.71
    letterSpacing: 0
  caption:
    fontFamily: hashicorpSans
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.38
    letterSpacing: 0.2px
  button:
    fontFamily: hashicorpSans
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.29
    letterSpacing: 0
  eyebrow:
    fontFamily: hashicorpSans
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.23
    letterSpacing: 0.6px

rounded:
  xs: 4px
  sm: 6px
  md: 8px
  lg: 12px
  xl: 16px
  xxl: 24px
  pill: 9999px
  full: 9999px

spacing:
  hair: 1px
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
    backgroundColor: "{colors.inverse-canvas}"
    textColor: "{colors.inverse-ink}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 10px 18px
  button-primary-pressed:
    backgroundColor: "{colors.inverse-canvas}"
    textColor: "{colors.inverse-ink}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
  button-secondary:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 10px 18px
  button-tertiary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 10px 18px
  button-product-terraform:
    backgroundColor: "{colors.product-terraform}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 10px 18px
  button-product-vault:
    backgroundColor: "{colors.product-vault}"
    textColor: "{colors.inverse-ink}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 10px 18px
  button-product-waypoint:
    backgroundColor: "{colors.product-waypoint}"
    textColor: "{colors.inverse-ink}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 10px 18px
  product-card:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: 24px
  product-card-terraform:
    backgroundColor: "{colors.product-terraform}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: 24px
  product-card-vault:
    backgroundColor: "{colors.product-vault}"
    textColor: "{colors.inverse-ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: 24px
  product-card-waypoint:
    backgroundColor: "{colors.product-waypoint}"
    textColor: "{colors.inverse-ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: 24px
  feature-card:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: 24px
  pricing-card:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: 32px
  pricing-card-featured:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: 32px
  resource-card:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.lg}"
    padding: 16px
  text-input:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: 10px 14px
  text-input-focused:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: 10px 14px
  product-pill:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink-muted}"
    typography: "{typography.caption}"
    rounded: "{rounded.pill}"
    padding: 4px 10px
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.xs}"
    height: 64px
  comparison-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-muted}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.xs}"
  cta-banner:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.subhead}"
    rounded: "{rounded.xxl}"
    padding: 48px
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-muted}"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
    padding: 64px 32px
---
```
