# Webflow · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　黑白工具栏包围多色内容画布。设备切换只影响预览区域，网格提供稳定对齐线。

Webflow 定位为视觉化的网页开发平台——其营销内容呈现出专业自信的产品形象，而非科技初创公司。默认页面是一个宽敞的白色画布（`{colors.canvas}`），搭配深近黑色（`{colors.primary}`）（`#080808`）作为品牌主 CTA、字体和墨色。在这一克制的主色基础上，品牌叠加了五级色彩强调系统——`{colors.accent-purple}` `#7a3dff`，`{colors.accent-pink}` `#ed52cb`，`{colors.accent-blue}` `#3b89ff`，`{colors.accent-orange}` `#ff6b00`，`{colors.accent-green}` `#00d722`——每种色彩对应平台的一个产品类别（设计、CMS、托管、电商等）。这些强调色以完整卡片填充的形式出现在产品类别网格中，而非按钮颜色；品牌主 CTA 仍保持为深近黑色。

字体承载着第二重要的表达。专有 `WF Visual Sans Variable` 字体族承担所有展示、正文和标签角色，字重为 500 / 600——品牌从未使用比粗体更重的字重，也从未使用比常规更轻的字重。首屏展示字重为 80 px / 字重 600 / `-0.8 px` 字距——自信但不喧哗。每个章节标题的首字母采用 15 px 字重 500，并带有 `1.5 px` 正向字距标记。

形状系统保持克制。按钮采用紧致的 `{rounded.sm}` 4 px 圆角——既非胶囊形也非方形；品牌呈现出工程感。卡片圆角提升至 `{rounded.md}` 8 px。胶囊形（`{rounded.full}` 9999 px）仅用于圆形图标容器。在重点卡片上叠加层叠式阴影，增加适度层级，但绝不显得材质厚重。

**关键特性：**
- 两色转换层级——`{colors.primary}` 使用近黑色，所有主操作按钮；白色搭配极细边框，所有次级按钮。色彩强调色用于类别卡片的全表面填充，绝不用于按钮背景。
- 品牌标志性特征是其 **五色类别色板**：紫色 / 粉色 / 蓝色 / 橙色 / 绿色，每种颜色与特定产品表面关联。在全饱和度下作为卡片填充使用。
- 首屏字体采用 80 px 字重 600，字距为 `-0.8 px` ——克制而自信，绝不会喧宾夺主。
- WF Visual Sans Variable 为唯一字体族；品牌不使用独立的正文或展示字体。WFVisualSans-Mono / Inconsolata 仅用于技术说明文字。
- 紧凑的 `{rounded.sm}` 4 px 按钮几何结构；卡片圆角为 `{rounded.md}` 8 px。品牌从未使用胶囊形 CTA。
- 重点卡片上采用层叠多偏移阴影——这是品牌唯一的层级提示。

## 配色

> **中文导读**　先看主色 `#080808`，再对照以下色值在背景、文字和操作中的分工。`primary`（#080808）、`on-primary`（#ffffff）、`ink`（#080808）、`ink-strong`（#222222）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#080808` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `ink` | `#080808` | `文字与图形` |
| `ink-strong` | `#222222` | `文字与图形` |
| `body` | `#363636` | `正文` |
| `body-mid` | `#5a5a5a` | `正文` |
| `mute` | `#898989` | `专用色，参照下文` |
| `mute-soft` | `#ababab` | `专用色，参照下文` |
| `hairline` | `#d8d8d8` | `细边线` |
| `canvas` | `#ffffff` | `画布` |
| `accent-purple` | `#7a3dff` | `强调` |
| `accent-pink` | `#ed52cb` | `强调` |
| `accent-blue` | `#3b89ff` | `强调` |
| `accent-blue-deep` | `#006acc` | `强调` |
| `accent-blue-info` | `#146ef5` | `强调` |
| `accent-orange` | `#ff6b00` | `强调` |
| `accent-green` | `#00d722` | `强调` |
| `accent-yellow` | `#ffae13` | `强调` |
| `accent-red` | `#ee1d36` | `强调` |

### 品牌与强调色
- **墨黑** (`{colors.primary}` — `#080808`): 品牌的核心转化色。所有主操作按钮、所有标题、所有文字标志。深于纯黑，以呈现品牌识别感。
- **强调紫** (`{colors.accent-purple}` — `#7a3dff`): 五大色系类别之一 — 用于设计/构建产品表面。
- **强调粉** (`{colors.accent-pink}` — `#ed52cb`): 玫瑰色强调色 — 用于动画/交互产品表面。
- **强调蓝** (`{colors.accent-blue}` — `#3b89ff`): 明亮青蓝色 — 用于SEO/分析产品表面。
- **深蓝强调** (`{colors.accent-blue-deep}` — `#006acc`): 用于强调链接的更深蓝色。
- **信息蓝** (`{colors.accent-blue-info}` — `#146ef5`): 标签信息蓝。
- **强调橙** (`{colors.accent-orange}` — `#ff6b00`): 用于托管/基础设施产品表面。
- **强调绿** (`{colors.accent-green}` — `#00d722`): 用于电商/状态成功表面。
- **强调黄** (`{colors.accent-yellow}` — `#ffae13`): 用于警告/协作产品表面。
- **强调红** (`{colors.accent-red}` — `#ee1d36`): 用于错误/破坏性状态。

### 界面底色
- **画布** (`{colors.canvas}` — `#ffffff`)：页面的默认背景色。
- **细线** (`{colors.hairline}` — `#d8d8d8`): 1 px 实线边框 — 输入框边框、卡片边框、分隔线。

### 文字
- **墨色** (`{colors.ink}` — `#080808`): 默认文本和标题颜色。
- **墨色强** (`{colors.ink-strong}` — `#222222`): 接近黑色的强调色。
- **正文** (`{colors.body}` — `#363636`): 默认正文段落颜色。
- **正文中等** (`{colors.body-mid}` — `#5a5a5a`): 中等强调的次要文本 — 尾部行文、标题说明。
- **静音** (`{colors.mute}` — `#898989`): 优先级较低的文本。
- **静音浅** (`{colors.mute-soft}` — `#ababab`): 最轻的文本角色 — 占位文本、细小印刷。

### 语义色
- **信息蓝** (`{colors.accent-blue-info}` — `#146ef5`): 信息标签 / 通知。
- **成功绿** (`{colors.accent-green}` — `#00d722`): 成功状态指示。
- **警告黄** (`{colors.accent-yellow}` — `#ffae13`): 警告状态。
- **错误红** (`{colors.accent-red}` — `#ee1d36`): 验证 / 破坏性操作。

## 字体排版

> **中文导读**　标题样张使用 `WF Visual Sans Variable, Inter, system-ui, -apple-system, sans-serif`，字号 `80px`，字重 `600`，行高 `83.2px`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xxl` | `WF Visual Sans Variable, Inter, system-ui, -apple-system, sans-serif` | `80px` | `600` | `83.2px` | `-0.8px` |
| `display-xl` | `WF Visual Sans Variable, Inter, system-ui, sans-serif` | `56px` | `600` | `58.24px` | `未指定` |
| `display-lg` | `WF Visual Sans Variable, Inter, system-ui, sans-serif` | `44.8px` | `600` | `46.6px` | `未指定` |
| `display-md` | `WF Visual Sans Variable, Inter, system-ui, sans-serif` | `32px` | `500` | `41.6px` | `未指定` |
| `display-sm` | `WF Visual Sans Variable, Inter, system-ui, sans-serif` | `24px` | `500` | `31.2px` | `未指定` |
| `display-xs` | `WF Visual Sans Variable, Inter, system-ui, sans-serif` | `20px` | `500` | `28px` | `未指定` |
| `eyebrow-uppercase` | `WF Visual Sans Variable, Inter, system-ui, sans-serif` | `15px` | `500` | `19.5px` | `1.5px` |
| `eyebrow-uppercase-sm` | `WF Visual Sans Variable, Inter, system-ui, sans-serif` | `12px` | `500` | `12px` | `0.6px` |
| `body-lg` | `WF Visual Sans Variable, Inter, system-ui, sans-serif` | `28.8px` | `400` | `46.08px` | `-0.288px` |
| `body-md` | `WF Visual Sans Variable, Inter, system-ui, sans-serif` | `16px` | `400` | `25.6px` | `-0.16px` |
| `body-md-strong` | `WF Visual Sans Variable, Inter, system-ui, sans-serif` | `16px` | `500` | `25.6px` | `-0.16px` |
| `body-sm` | `WF Visual Sans Variable, Inter, system-ui, sans-serif` | `14px` | `400` | `22.4px` | `未指定` |
| `body-sm-strong` | `WF Visual Sans Variable, Inter, system-ui, sans-serif` | `14px` | `500` | `22.4px` | `未指定` |
| `caption` | `WF Visual Sans Variable, Inter, system-ui, sans-serif` | `12.8px` | `550` | `15.36px` | `未指定` |
| `caption-mono` | `WFVisualSans-Mono, Inconsolata, ui-monospace, SFMono-Regular, Menlo, monospace` | `12px` | `400` | `18px` | `未指定` |
| `button-md` | `WF Visual Sans Variable, Inter, system-ui, sans-serif` | `16px` | `500` | `25.6px` | `-0.16px` |

### 字体族
一个专有字体族承载所有文本角色：**WF Visual Sans Variable**（系统备用字体为 `Arial`）。字重 400 / 500 / 550 / 600 均存在；品牌从未使用 700 / 800 / 900。一个等宽变体 — **WFVisualSans-Mono**（备用字体为 `Inconsolata`）— 用于处理罕见的技术说明和代码风格标签。等宽变体中启用 OpenType 特性 `"ss02"`、`"ss10"`、`"zero"` 以支持样式零字符。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xxl}` | 80px | 600 | 83.2px | -0.8px | 首屏标题。 |
| `{typography.display-xl}` | 56px | 600 | 58.24px | 0 | 次级首屏展示。 |
| `{typography.display-lg}` | 44.8px | 600 | 46.6px | 0 | 小节标题。 |
| `{typography.display-md}` | 32px | 500 | 41.6px | 0 | 卡片组标题。 |
| `{typography.display-sm}` | 24px | 500 | 31.2px | 0 | 子小节展示。 |
| `{typography.display-xs}` | 20px | 500 | 28px | 0 | 行内显示的微标题。|
| `{typography.eyebrow-uppercase}` | 15px | 500 | 19.5px | 1.5px | 每个部分上方的全大写标题标签。|
| `{typography.eyebrow-uppercase-sm}` | 12px | 500 | 12px | 0.6px | 小型全大写元数据。|
| `{typography.body-lg}` | 28.8px | 400 | 46.08px | -0.288px | 引导段落。|
| `{typography.body-md}` | 16px | 400 | 25.6px | -0.16px | 默认正文。|
| `{typography.body-md-strong}` | 16px | 500 | 25.6px | -0.16px | 加粗的行内正文。|
| `{typography.body-sm}` | 14px | 400 | 22.4px | 0 | 次要正文。|
| `{typography.body-sm-strong}` | 14px | 500 | 22.4px | 0 | 加粗的副标题 / 导航链接。|
| `{typography.caption}` | 12.8px | 550 | 15.36px | 0 | 标签（品牌标志性的 550 字重）。|
| `{typography.caption-mono}` | 12px | 400 | 18px | 0 | 等宽代码副标题。|
| `{typography.button-md}` | 16px | 500 | 25.6px | -0.16px | 按钮标签。|

### 排版原则
- **字重上限为 600。** 品牌从未使用 700+。自信，而非喧闹。
- **在显示尺寸中采用负字距。** `-0.8 px` 在 80 px，持续缩放。紧密字距是品牌语调的一部分。
- **每节标题均以大写斜杠标记。** 15 px / 字重 500 / `1.5 px` 正字距是品牌标志性的标签样式。
- **系统内统一使用单一字体族。** 无独立的显示字体与正文字体之分。变量轴承担起所有工作。

### 关于字体替代方案
WF Visual Sans Variable 为专有字体。开源替代方案：
- **显示 + 正文** — *Inter* 字重 400 / 500 / 600，启用 `font-feature-settings: "ss01"` 后风格匹配度最高。
- **等宽字体** — *Inconsolata*（文档中指定的后备字体）或 *DM Mono*。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（2px）、`xs`（4px）、`sm`（8px）、`md`（12px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `2px` |
| `xs` | `4px` |
| `sm` | `8px` |
| `md` | `12px` |
| `lg` | `16px` |
| `xl` | `20px` |
| `2xl` | `24px` |
| `3xl` | `32px` |

### 间距系统
- **基础单位**：4 px（常用 0.4 / 0.8 的子倍数用于精细的内边距）。
- **设计单元**: `{spacing.xxs}` 2 px · `{spacing.xs}` 4 px · `{spacing.sm}` 8 px · `{spacing.md}` 12 px · `{spacing.lg}` 16 px · `{spacing.xl}` 20 px · `{spacing.2xl}` 24 px · `{spacing.3xl}` 32 px。
- **区块内边距**：首屏 / 内容区块使用 `{spacing.3xl}` 32 px 的栏间距，垂直间距充足。
- **卡片内部内边距**：功能卡片和定价卡片间距为 `{spacing.3xl}` 32 px。

### 网格与容器
- 营销容器宽度较大（实际效果为边缘到边缘，栏间距为 `{spacing.3xl}`）。
- 类别卡片网格：桌面端为 2 / 3 列，混合尺寸（部分大功能卡片跨越 2 列）。
- 定价层级网格：桌面端为 3 列及以上，移动端为 1 列及以上。

### 响应式策略

#### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 479px | 首屏堆叠；所有网格为 1 列及以上。 |
| 移动端大屏 | 479–767px | 与移动端相同。 |
| 平板 | 768–991px | 2 列及以上网格。 |
| 桌面端 | ≥ 992px | 完整的多列网格。 |

#### 触摸目标
按钮尺寸约为 44 px（垂直内边距 12 px + 行高 25.6 px）。符合 WCAG AAA 标准。

#### 压缩策略
- 导航：桌面端为完整链接行；移动端为汉堡菜单。
- 类别卡片网格：桌面端为 2 / 3 / 4 列及以上，移动端降为 1 列及以上。
- 定价层级：桌面端为 3 / 4 列及以上，移动端为 1 列及以上。

#### 图片行为
- 分类卡片：全屏实色填充（不含摄影）
- 产品截图：16:9 放置于 `{rounded.md}` 卡片边框内
- 市场界面中不使用人物图像

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 级别 0 — 平面 | 无阴影，无边框。| 默认条带样式。|
| 级别 1 — 薄边线 | 1 px 实线 `{colors.hairline}` 边框置于 `{colors.canvas}`。| 默认卡片边框和输入框边框。|
| 级别 2 — 分层阴影 | 多级分层阴影，带有微妙的暖色调偏移 — `0 84px 24px rgba(0,0,0,0), 0 54px 22px rgba(0,0,0,0.01), 0 30px 18px rgba(0,0,0,0.04), 0 13px 13px rgba(0,0,0,0.08), 0 3px 7px rgba(0,0,0,0.09)`。| 需要明显立体感的推荐卡片。|
| 级别 3 — 分层阴影强化版 | 比级别 2 更深，最终偏移透明度为 `0.12`。| 价格页或模态层重点强调。|
| 级别 4 — 重模态 | 极其厚重的多级阴影 — `0 24px 24px rgba(0,0,0,0.26), 0 6px 13px rgba(0,0,0,0.29)` 最终停靠层。| 模态框 / 对话框界面。|

### 装饰性深度
- 色彩分类卡片（全饱和度紫色 / 粉色 / 蓝色 / 橙色 / 绿色填充）通过纯色对比在白色背景上形成视觉深度
- 分层阴影配方是品牌独有的真实氛围效果 — 它们是 5-级阴影堆叠，各层透明度极低

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（2px）、`sm`（4px）、`md`（8px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `2px` |
| `sm` | `4px` |
| `md` | `8px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 全屏带状区域。|
| `{rounded.xs}` | 2px | 紧凑的内联胶囊按钮。|
| `{rounded.sm}` | 4px | 品牌标准按钮 + 标签 + 小元素圆角。|
| `{rounded.md}` | 8px | 卡片的 chrome 和功能/分类卡片。|
| `{rounded.full}` | 9999px | 仅圆形图标容器。|

## 组件与状态

> **中文导读**　以 `nav-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“调节网页响应式栅格”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `nav-bar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm-strong} · 内边距 {spacing.lg} {spacing.3xl}` |
| `nav-link` | `文字色 {colors.ink} · 排版 {typography.body-sm-strong}` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.sm} · 内边距 {spacing.md} {spacing.xl}` |
| `button-secondary` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.button-md} · 圆角 {rounded.sm} · 内边距 {spacing.md} {spacing.xl}` |
| `button-text-arrow` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button-md} · 内边距 {spacing.xl} 0` |
| `button-icon-circular` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.full} · 内边距 {spacing.sm}` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 {spacing.md} {spacing.lg}` |
| `badge-info` | `背景色 {colors.accent-blue-info} · 文字色 {colors.on-primary} · 排版 {typography.caption} · 圆角 {rounded.sm} · 内边距 {spacing.xs} {spacing.sm}` |
| `badge-info-soft` | `背景色 {colors.canvas} · 文字色 {colors.accent-blue-info} · 排版 {typography.caption} · 圆角 {rounded.sm} · 内边距 {spacing.xs} {spacing.sm}` |
| `card-feature` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.3xl}` |
| `card-feature-dark` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.3xl}` |
| `card-pricing` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.3xl}` |
| `hero-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-xxl} · 内边距 {spacing.3xl} {spacing.3xl}` |
| `hero-band-dark` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.display-xxl} · 内边距 {spacing.3xl} {spacing.3xl}` |
| `content-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-lg} · 内边距 {spacing.3xl} {spacing.3xl}` |
| `category-card-purple` | `背景色 {colors.accent-purple} · 文字色 {colors.on-primary} · 排版 {typography.display-md} · 圆角 {rounded.md} · 内边距 {spacing.3xl}` |
| `category-card-blue` | `背景色 {colors.accent-blue} · 文字色 {colors.on-primary} · 排版 {typography.display-md} · 圆角 {rounded.md} · 内边距 {spacing.3xl}` |
| `category-card-orange` | `背景色 {colors.accent-orange} · 文字色 {colors.on-primary} · 排版 {typography.display-md} · 圆角 {rounded.md} · 内边距 {spacing.3xl}` |
| `category-card-green` | `背景色 {colors.accent-green} · 文字色 {colors.primary} · 排版 {typography.display-md} · 圆角 {rounded.md} · 内边距 {spacing.3xl}` |
| `category-card-pink` | `背景色 {colors.accent-pink} · 文字色 {colors.on-primary} · 排版 {typography.display-md} · 圆角 {rounded.md} · 内边距 {spacing.3xl}` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.body-mid} · 排版 {typography.body-sm} · 内边距 {spacing.3xl} {spacing.3xl}` |
| `ex-pricing-tier` | `description Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface. · 背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.md} · 内边距 {spacing.3xl}` |
| `ex-pricing-tier-featured` | `description Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode). · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.md} · 内边距 {spacing.3xl}` |
| `ex-product-selector` | `description What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery). · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.3xl}` |
| `ex-cart-drawer` | `description Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart). · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.2xl} · item-divider {colors.hairline}` |
| `ex-app-shell-row` | `description Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.sm} · 内边距 {spacing.md} {spacing.lg}` |
| `ex-data-table-cell` | `description Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm. · headerBackground {colors.canvas} · 表头排版 {typography.caption} · 正文排版 {typography.body-sm} · cellPadding {spacing.md} {spacing.lg} · rowBorder {colors.hairline}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside. · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.3xl}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as feature-card with elevated shadow. · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.3xl}` |
| `ex-empty-state-card` | `description Empty-state illustration frame. · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.3xl} · 图注排版 {typography.body-md}` |
| `ex-toast` | `description Toast notification surface — feature-card shape + medium shadow. · 背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.md} {spacing.lg} · 排版 {typography.body-sm}` |

### 按钮

**`button-primary`** — 标准的近黑色主操作按钮。
- 背景 `{colors.primary}` (`#080808`)，文字 `{colors.on-primary}` 白色，标签 `{typography.button-md}` (16 px 字重 500)，内边距 `{spacing.md} {spacing.xl}`，形状 `{rounded.sm}` 4 px。

**`button-secondary`** — 白色轮廓主操作按钮。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线 `{colors.hairline}` 边框，相同字体样式 + 内边距 + 形状。

**`button-text-arrow`** — 用于长篇内容区的带箭头下划线文本链接主操作按钮。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，无边框，正文使用 `{typography.button-md}`，内边距 `{spacing.xl}` 0。

**`button-icon-circular`** — 用于轮播图控制的圆形图标按钮。
- 背景 `{colors.canvas}`，墨色图标，形状 `{rounded.full}`。

### 卡片与容器

**`card-feature`** — 画布上的标准特性卡片。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线 `{colors.hairline}`，内边距 `{spacing.3xl}`，形状 `{rounded.md}`。当被突出显示时，通常提升至 2 级阴影。

**`card-feature-dark`** — 靠近深黑背景上的极性反转特征卡片。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，内边距 `{spacing.3xl}`，形状 `{rounded.md}`。

**`card-pricing`** — 价格层级卡片。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，细线边框，内边距 `{spacing.3xl}`，形状 `{rounded.md}`。特色层级带有叠加阴影。

### 输入与表单

**`text-input`** — 标准文本输入框。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线 `{colors.hairline}`，正文在 `{typography.body-md}`，内边距 `{spacing.md} {spacing.lg}`，形状 `{rounded.sm}`。

### 导航

**`nav-bar`** — 固定在顶部的导航栏。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.lg} {spacing.3xl}`。

**`nav-link`** — 位于 `nav-bar` 内的链接项。
- 文字 `{colors.ink}`，使用 `{typography.body-sm-strong}` 字体。

**`footer`** — 页脚区域
- 背景 `{colors.canvas}`，文字 `{colors.body-mid}`，内边距 `{spacing.3xl} {spacing.3xl}`。正文在 `{typography.body-sm}`。

### 标志性组件

**`hero-band`** — 白色首屏主视觉带。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.3xl} {spacing.3xl}`。标题在 `{typography.display-xxl}`（80 px 字重 600）。

**`hero-band-dark`** — 极性反转的近黑色首屏主视觉带（用于部分活动页面）。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，相同内边距/标题层级。

**`content-band`** — 画布上的标准内容带。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.3xl} {spacing.3xl}`。小节标题在 `{typography.display-lg}`。

**`category-card-purple`** — 全填充紫色分类卡片。
- 背景 `{colors.accent-purple}`，文字白色，内边距 `{spacing.3xl}`，形状 `{rounded.md}`。

**`category-card-pink`** — 全填充粉色分类卡片。
- 背景 `{colors.accent-pink}`，文字白色，内边距 `{spacing.3xl}`，形状 `{rounded.md}`。

**`category-card-blue`** — 全填充蓝色分类卡片。
- 背景 `{colors.accent-blue}`，文字白色，内边距 `{spacing.3xl}`，形状 `{rounded.md}`。

**`category-card-orange`** — 全填充橙色分类卡片。
- 背景 `{colors.accent-orange}`，文字白色，内边距 `{spacing.3xl}`，形状 `{rounded.md}`。

**`category-card-green`** — 全填充绿色分类卡片（为提升在较浅绿色背景上的可读性，使用墨色文字）。
- 背景 `{colors.accent-green}`，文字 `{colors.primary}`（墨色），内边距 `{spacing.3xl}`，形状 `{rounded.md}`。

**`badge-info`** + **`badge-info-soft`** — 信息标签使用实心蓝色或浅轮廓。
- 填充态：背景 `{colors.accent-blue-info}`，文字白色。柔和态：背景为画布色，文字 `{colors.accent-blue-info}`。两者均在 `{typography.caption}`（12.8 px 字重 550）——品牌的标志性 550 字重标题字。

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

> **中文导读**　应用到建站平台时，保持“黑白骨架多色分区”的视觉层次。用于单色公文前，先复核信息密度与主操作的可见性。

### 做
- 每个主操作按钮、每个标题、每个文字标志均保留 `{colors.primary}`（`#080808`）。近黑色是转化色。
- 使用五种色彩强调色（紫色 / 粉色 / 蓝色 / 橙色 / 绿色）作为完整类卡片填充，而非按钮背景。
- 在首屏主视觉中使用 `{typography.display-xxl}` 字重的 600 字体，字距为 `-0.8 px`。
- 在所有排版角色中搭配专有的 WF Visual Sans 字体族。
- 按钮使用 `{rounded.sm}` 4 px，卡片使用 `{rounded.md}` 8 px。品牌从未使用胶囊形 CTA。
- 在重点卡片上使用分层多段阴影——这是品牌的独特层级配方。

### 不做
- 不将按钮字重提升至 700+。品牌的字重上限为 600。
- 不要将色相变化的强调色用作按钮背景。它们是界面填充色，而非操作动作。
- 不要将 CTA 设计成胶囊形。品牌的按钮几何形状是紧致的 4 px 矩形。
- 不要引入第六种强调色。5 点色相调色板是系统规范。

## 设计词元原值

```yaml
---
version: alpha
name: Webflow-Inspired-design-analysis
description: An inspired interpretation of Webflow's design language — a visual web development platform whose surface contrasts a deep near-black `#080808` primary against a generous white canvas, broken by a five-stop chromatic accent system (purple / pink / blue / orange / green) that maps to the brand's product categories, and anchored by the proprietary WF Visual Sans family used at restrained 500 / 600 weights with negative tracking.

colors:
  primary: "#080808"
  on-primary: "#ffffff"
  ink: "#080808"
  ink-strong: "#222222"
  body: "#363636"
  body-mid: "#5a5a5a"
  mute: "#898989"
  mute-soft: "#ababab"
  hairline: "#d8d8d8"
  canvas: "#ffffff"
  accent-purple: "#7a3dff"
  accent-pink: "#ed52cb"
  accent-blue: "#3b89ff"
  accent-blue-deep: "#006acc"
  accent-blue-info: "#146ef5"
  accent-orange: "#ff6b00"
  accent-green: "#00d722"
  accent-yellow: "#ffae13"
  accent-red: "#ee1d36"

typography:
  display-xxl:
    fontFamily: WF Visual Sans Variable, Inter, system-ui, -apple-system, sans-serif
    fontSize: 80px
    fontWeight: 600
    lineHeight: 83.2px
    letterSpacing: -0.8px
  display-xl:
    fontFamily: WF Visual Sans Variable, Inter, system-ui, sans-serif
    fontSize: 56px
    fontWeight: 600
    lineHeight: 58.24px
  display-lg:
    fontFamily: WF Visual Sans Variable, Inter, system-ui, sans-serif
    fontSize: 44.8px
    fontWeight: 600
    lineHeight: 46.6px
  display-md:
    fontFamily: WF Visual Sans Variable, Inter, system-ui, sans-serif
    fontSize: 32px
    fontWeight: 500
    lineHeight: 41.6px
  display-sm:
    fontFamily: WF Visual Sans Variable, Inter, system-ui, sans-serif
    fontSize: 24px
    fontWeight: 500
    lineHeight: 31.2px
  display-xs:
    fontFamily: WF Visual Sans Variable, Inter, system-ui, sans-serif
    fontSize: 20px
    fontWeight: 500
    lineHeight: 28px
  eyebrow-uppercase:
    fontFamily: WF Visual Sans Variable, Inter, system-ui, sans-serif
    fontSize: 15px
    fontWeight: 500
    lineHeight: 19.5px
    letterSpacing: 1.5px
  eyebrow-uppercase-sm:
    fontFamily: WF Visual Sans Variable, Inter, system-ui, sans-serif
    fontSize: 12px
    fontWeight: 500
    lineHeight: 12px
    letterSpacing: 0.6px
  body-lg:
    fontFamily: WF Visual Sans Variable, Inter, system-ui, sans-serif
    fontSize: 28.8px
    fontWeight: 400
    lineHeight: 46.08px
    letterSpacing: -0.288px
  body-md:
    fontFamily: WF Visual Sans Variable, Inter, system-ui, sans-serif
    fontSize: 16px
    fontWeight: 400
    lineHeight: 25.6px
    letterSpacing: -0.16px
  body-md-strong:
    fontFamily: WF Visual Sans Variable, Inter, system-ui, sans-serif
    fontSize: 16px
    fontWeight: 500
    lineHeight: 25.6px
    letterSpacing: -0.16px
  body-sm:
    fontFamily: WF Visual Sans Variable, Inter, system-ui, sans-serif
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22.4px
  body-sm-strong:
    fontFamily: WF Visual Sans Variable, Inter, system-ui, sans-serif
    fontSize: 14px
    fontWeight: 500
    lineHeight: 22.4px
  caption:
    fontFamily: WF Visual Sans Variable, Inter, system-ui, sans-serif
    fontSize: 12.8px
    fontWeight: 550
    lineHeight: 15.36px
  caption-mono:
    fontFamily: WFVisualSans-Mono, Inconsolata, ui-monospace, SFMono-Regular, Menlo, monospace
    fontSize: 12px
    fontWeight: 400
    lineHeight: 18px
  button-md:
    fontFamily: WF Visual Sans Variable, Inter, system-ui, sans-serif
    fontSize: 16px
    fontWeight: 500
    lineHeight: 25.6px
    letterSpacing: -0.16px

rounded:
  none: 0px
  xs: 2px
  sm: 4px
  md: 8px
  full: 9999px

spacing:
  xxs: 2px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 20px
  2xl: 24px
  3xl: 32px

components:
  nav-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm-strong}"
    padding: "{spacing.lg} {spacing.3xl}"
  nav-link:
    textColor: "{colors.ink}"
    typography: "{typography.body-sm-strong}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md} {spacing.xl}"
  button-secondary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.button-md}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md} {spacing.xl}"
  button-text-arrow:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    padding: "{spacing.xl} 0"
  button-icon-circular:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    padding: "{spacing.sm}"
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md} {spacing.lg}"
  badge-info:
    backgroundColor: "{colors.accent-blue-info}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xs} {spacing.sm}"
  badge-info-soft:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.accent-blue-info}"
    typography: "{typography.caption}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xs} {spacing.sm}"
  card-feature:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.3xl}"
  card-feature-dark:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.3xl}"
  card-pricing:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.3xl}"
  hero-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-xxl}"
    padding: "{spacing.3xl} {spacing.3xl}"
  hero-band-dark:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.display-xxl}"
    padding: "{spacing.3xl} {spacing.3xl}"
  content-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-lg}"
    padding: "{spacing.3xl} {spacing.3xl}"
  category-card-purple:
    backgroundColor: "{colors.accent-purple}"
    textColor: "{colors.on-primary}"
    typography: "{typography.display-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.3xl}"
  category-card-blue:
    backgroundColor: "{colors.accent-blue}"
    textColor: "{colors.on-primary}"
    typography: "{typography.display-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.3xl}"
  category-card-orange:
    backgroundColor: "{colors.accent-orange}"
    textColor: "{colors.on-primary}"
    typography: "{typography.display-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.3xl}"
  category-card-green:
    backgroundColor: "{colors.accent-green}"
    textColor: "{colors.primary}"
    typography: "{typography.display-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.3xl}"
  category-card-pink:
    backgroundColor: "{colors.accent-pink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.display-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.3xl}"
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body-mid}"
    typography: "{typography.body-sm}"
    padding: "{spacing.3xl} {spacing.3xl}"

  # ─── Examples (illustrative) — auto-derived; resolve any TO_FILL markers below ───
  ex-pricing-tier:
    description: "Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface."
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.md}"
    padding: "{spacing.3xl}"
  ex-pricing-tier-featured:
    description: "Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode)."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
    padding: "{spacing.3xl}"
  ex-product-selector:
    description: "What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery)."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.3xl}"
  ex-cart-drawer:
    description: "Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart)."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.2xl}"
    item-divider: "{colors.hairline}"
  ex-app-shell-row:
    description: "Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator."
    backgroundColor: "{colors.canvas}"
    activeIndicator: "{colors.primary}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md} {spacing.lg}"
  ex-data-table-cell:
    description: "Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm."
    headerBackground: "{colors.canvas}"
    headerTypography: "{typography.caption}"
    bodyTypography: "{typography.body-sm}"
    cellPadding: "{spacing.md} {spacing.lg}"
    rowBorder: "{colors.hairline}"
  ex-auth-form-card:
    description: "Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.3xl}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as feature-card with elevated shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.3xl}"
  ex-empty-state-card:
    description: "Empty-state illustration frame."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.3xl}"
    captionTypography: "{typography.body-md}"
  ex-toast:
    description: "Toast notification surface — feature-card shape + medium shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.md} {spacing.lg}"
    typography: "{typography.body-sm}"

---
```
