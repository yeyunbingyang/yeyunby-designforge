# Linear · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

Linear 的营销画布是本系列中最深的暗色背景 — `{colors.canvas}` 是 #010102，本质上是纯黑带微弱的蓝色色调。其上叠加了一个四步级的表面阶梯（`{colors.surface-1}` 至 `{colors.surface-4}`），用于卡片、面板和浮起的瓷砖，从 `{colors.hairline}`（#23252a）延伸至 `{colors.hairline-strong}` 和 `{colors.hairline-tertiary}` 的细线边框。浅灰色文字（`{colors.ink}` #f7f8f8）承载正文和标题。

唯一的色彩强调是 **Linear 薰衣草蓝** `{colors.primary}`（#5e6ad2）—— 用于品牌标志、聚焦环以及主操作按钮。轻度悬停状态（`{colors.primary-hover}` #828fff）和聚焦染色变体（`{colors.primary-focus}` #5e69d1）延续了相同的色调。Linear 在营销画布上避免使用饱和的绿色、橙色、红色等——唯一的语义色彩是 `{colors.semantic-success}`（#27a644），用于状态胶囊和罕见的成功指示器。

字体类型采用 Linear 的定制无衬线字体（`SF Pro Display` 作为备用字体），字重为 500 至 700，字间距按负值从 -3.0px（80px）缩放至 0（正文）。正文系列采用 Linear 的文本切割字体，产品截图中的代码片段则专用于 Linear Mono。

首屏节奏是**密集的产品截图**——Linear的营销以高保真度的产品UI截图（问题列表、项目视图、仪表盘）为核心，置于`{colors.surface-1}`面板中，圆角为`{rounded.xl}` 16px。边框刻意保持极简，以便产品截图承担主要视觉表现。

**关键特性：**
- **深色画布营销系统**——`{colors.canvas}` (#010102) 是本系列中最深的深色。
- **薰衣草蓝品牌强调色**（`{colors.primary}` #5e6ad2）——仅用于品牌标志、焦点区域和主操作按钮。
- 四级界面底色层级（画布 → surface-1 → surface-2 → surface-3 → surface-4）承载层级关系，无需阴影。
- 字体显示字距向负方向强烈拉伸（-3.0px 在 80px）；正文字距保持在 -0.05px。
- 卡片采用 `{rounded.lg}` 12px 圆角，搭配 1px 的细线边框——永不采用胶囊形，极少使用 16px。
- **产品UI截图**主导页面。营销边框仅作为产品应用的深色边框。
- 无第二种色彩。无大气渐变。无聚光灯卡片。

## 配色

> 来源页面：linear.app（首页），/intake，/pricing，/contact/sales，/build。

### 品牌与强调色
- **薰衣草蓝**（{colors.primary}）：Linear的标志性强调色——主操作按钮、品牌标志、链接重点突出。
- **薰衣草悬停** ({colors.primary-hover}): 更浅的薰衣草色 (#828fff) — 主操作按钮的悬停状态。
- **薰衣草聚焦** ({colors.primary-focus}): 聚焦环色调 (#5e69d1) — 聚焦的输入框、聚焦的按钮。
- **品牌安全** ({colors.brand-secure}): 淡薰衣草灰 (#7a7fad) — 用于“Linear Security”界面底色。

### 界面底色
- **画布** ({colors.canvas}): 默认页面背景 — #010102，接近纯黑，带有微弱的蓝色色调。
- **界面底色 1** ({colors.surface-1}): 比画布高一级 — 特性卡片、定价卡片、产品截图面板。
- **界面底色 2** ({colors.surface-2}): 比画布高二级 — 主推定价卡片、悬停卡片。
- **界面底色 3** ({colors.surface-3}): 比画布高三级 — 线条三级背景、子导航。
- **界面底色 4**（{colors.surface-4}）：比基础背景高四级，对应 bg-level-3，用于抬升幅度最大的表面。
- **细线** ({colors.hairline}): 卡片和分隔线的 1px 边框。
- **细线强** ({colors.hairline-strong}): 更强的 1px 边框 — 输入框聚焦环。
- **细线三级** ({colors.hairline-tertiary}): 用于嵌套界面的三级边框。
- **反向画布** ({colors.inverse-canvas}): 纯白色 — 少量节段开启器上反向胶囊按钮的底色。
- **反向界面底色 1** ({colors.inverse-surface-1}): 比反向画布高一级。
- **反向界面底色 2** ({colors.inverse-surface-2}): 比反向画布高二级。

### 文字
- **墨色** ({colors.ink}): 所有标题和强调正文字重 — 浅灰 #f7f8f8。
- **墨色淡化** ({colors.ink-muted}): 次级字重 #d0d6e0 — 首屏面板中的元信息。
- **墨色细微** ({colors.ink-subtle}): 三级字重 #8a8f98 — 未选中的定价标签、页脚列。
- **墨色三级** ({colors.ink-tertiary}): 四级字重 #62666d — 禁用状态、脚注。

### 语义色
- **成功绿色** ({colors.semantic-success}): 状态胶囊、成功指示器。营销场景中唯一的语义色。
- **覆盖层** ({colors.semantic-overlay}): 用于模态的纯黑色覆盖层。

## 字体排版

### 字体族

- **线性显示** — 线性自定义的无衬线字体；降级 `SF Pro Display, -apple-system, system-ui, Segoe UI, Roboto`。承载 display-xl 至副标题。
- **线性文本** — 线性自定义的无衬线文本字体（针对正文尺寸微调的切口）；相同降级方案。承载正文尺寸、按钮标签、副标题。
- **线性等宽** — 线性自定义的等宽字体；降级 `ui-monospace, SF Mono, Menlo`。用于产品截图中的代码片段以及状态/ID令牌。

营销界面将显示和文本视为一个连贯的声音；字体族的变更是静默的。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 80px | 600 | 1.05 | -3.0px | 最大首屏标题 |
| `{typography.display-lg}` | 56px | 600 | 1.10 | -1.8px | 小节开头标题 |
| `{typography.display-md}` | 40px | 600 | 1.15 | -1.0px | 子小节标题 |
| `{typography.headline}` | 28px | 600 | 1.20 | -0.6px | 价格层级标题，CTA横幅标题 |
| `{typography.card-title}` | 22px | 500 | 1.25 | -0.4px | 特性卡片标题 |
| `{typography.subhead}` | 20px | 400 | 1.40 | -0.2px | 引导正文，引言段落 |
| `{typography.body-lg}` | 18px | 400 | 1.50 | -0.1px | 首屏副标题，引导段落 |
| `{typography.body}` | 16px | 400 | 1.50 | -0.05px | 默认正文 |
| `{typography.body-sm}` | 14px | 400 | 1.50 | 0 | 卡片正文，页脚列内容 |
| `{typography.caption}` | 12px | 400 | 1.40 | 0 | 标注、元信息、状态 |
| `{typography.button}` | 14px | 500 | 1.20 | 0 | 所有按钮标签 |
| `{typography.eyebrow}` | 13px | 500 | 1.30 | 0.4px | 小标题（轻微正字距） |
| `{typography.mono}` | 13px | 400 | 1.50 | 0 | 产品截图中的代码使用 Linear Mono 字体 |

### 排版原则

- **在显示层级上采用激进的负字距**（-3.0px 在 80px ≈ 4% 的尺寸）。
- **从显示到正文保持单一字体系列**。Display-xl 在 600 → 正文在 400 —— 同一字体族，更窄的字重。
- **小标题采用正字距**（+0.4px）—— 与负字距的显示文字形成对比，突出小标题作为分类层级的属性。
- **仅在代码场景中使用等宽字体**。Linear Mono 仅存在于产品截图中 —— 不用于营销界面。

### 关于字体替代方案

Linear 的自定义字体未公开分发；文档中列出的备用字体 `SF Pro Display, -apple-system, system-ui` 是 macOS 上的推荐替代方案。在跨平台实现中，**Inter** 字重 500 / 600 / 700 是最接近的免费替代方案。**Geist Sans** 也具有可行性。对于等宽字体，**JetBrains Mono** 或 **Geist Mono** 字重 400 能很好地模拟 Linear Mono。

## 布局

### 间距系统

- **基础单位**：4px。
- **令牌（前言部分）**：`{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 24px · `{spacing.xl}` 32px · `{spacing.xxl}` 48px · `{spacing.section}` 96px。
- 卡片内部内边距：在功能/定价卡片上为 `{spacing.lg}` 24px；在评价卡片上为 `{spacing.xl}` 32px；在 CTA 广告栏上为 `{spacing.xxl}` 48px。
- 胶囊按钮内边距：8px 垂直 · 14px 水平 —— Linear 的紧凑按钮规范。
- 表单输入框内边距：8px 垂直 · 12px 水平。

### 网格与容器

- 内容最大宽度约为 1280px。
- 卡片网格在桌面端为 3 列，平板端为 2 列，移动端为 1 列。
- 定价层级网格为 3 列；下方的对比条显示各层级的勾选标记。
- 产品截图面板覆盖完整内容宽度 —— 它们是核心主体。

### 空白空间设计哲学

深色画布就是空白区域。各部分通过抬升到表面-1 卡片上实现分隔，而非通过白色间隙。在卡片内，内容区块之间留有充足的 `{spacing.lg}` 24px 间距；各部分之间留有 `{spacing.section}` 96px 间距。

## 层次与深度

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0（平铺） | 无阴影，无边框 | 用于正文、首屏文字、页脚 |
| 1（炭灰抬升） | `{colors.surface-1}` 背景在画布上，1px `{colors.hairline}` | 默认卡片、产品面板 |
| 2（表面-2 抬升） | `{colors.surface-2}` 背景，1px `{colors.hairline-strong}` | 价格突出卡片、悬停卡片 |
| 3（表面-3 抬升） | `{colors.surface-3}` 背景 | 二级导航、下拉菜单 |
| 4（聚焦环） | 2px `{colors.primary-focus}` 边框，在 50% 透明度处 | 聚焦输入框、聚焦按钮 |

Linear 的深度由表面层级 + 细线边框承载。品牌几乎完全避免在深色背景下使用阴影。

### 装饰性深度

- **产品 UI 截图** 作为装饰性深度的主导元素。
- **无大气渐变，无聚光灯卡片。**
- **抬升卡片顶部边缘有细微的白色边框高光** —— 给深色表面带来淡淡的“像素渲染”感。

## 形状

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 4px | 小型标签、状态徽章 |
| `{rounded.sm}` | 6px | 行内标签 |
| `{rounded.md}` | 8px | 所有按钮、表单输入项 |
| `{rounded.lg}` | 12px | 价格卡片、功能卡片、客户评价卡片 |
| `{rounded.xl}` | 16px | 产品截图面板 |
| `{rounded.xxl}` | 24px | 大尺寸CTA横幅（罕见） |
| `{rounded.pill}` | 9999px | 价格标签切换按钮、状态胶囊 |
| `{rounded.full}` | 9999px | 头像圆圈 |

### 摄影与插图的几何规则

- 产品界面截图是视觉主体。容器圆角使用 `{rounded.xl}`（16px），外层内边距为 `{spacing.lg}`（24px）。
- 客户标识以小尺寸呈现（高度约 24px），直接置于 `{colors.canvas}` 上，不加边框。
- 用户评价卡片中的圆形头像使用 `{rounded.full}`，尺寸为 32–40px。

## 组件

### 按钮

**`button-primary`** — 淡紫色按钮，所有页面默认采用这一主操作样式。
- 背景 `{colors.primary}`，文字颜色 `{colors.on-primary}`，排版 `{typography.button}`，内边距 8px 14px，圆角 `{rounded.md}`。
- 按下状态见 `button-primary-pressed`，背景切换为 `{colors.primary-focus}`。
- 悬停状态见 `button-primary-hover`，背景切换为更浅的淡紫色 `{colors.primary-hover}`。

**`button-secondary`** — 炭灰色按钮，用于“登录”“阅读更新日志”等次要操作。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.button}`，内边距 8px 14px，圆角 `{rounded.md}`。边框为 1px `{colors.hairline}`。

**`button-tertiary`** — 普通文本按钮。
- 背景 `{colors.canvas}`，文字颜色 `{colors.ink}`，排版 `{typography.button}`，圆角 `{rounded.md}`，内边距 8px 14px。

**`button-inverse`** — 白色背景深色文字反向操作按钮。
- 背景 `{colors.inverse-canvas}`，文字颜色 `{colors.inverse-ink}`，排版 `{typography.button}`，圆角 `{rounded.md}`，内边距 8px 14px。

### 价格标签切换卡

**`pricing-tab-default`** + **`pricing-tab-selected`** — 在 `/pricing` 上的胶囊切换。
- 默认：背景 `{colors.canvas}`，文字 `{colors.ink-subtle}`，圆角 `{rounded.pill}`，内边距 6px 14px。
- 选中：背景 `{colors.surface-2}`，文字 `{colors.ink}` — 选中 = 底层抬升。

### 卡片与容器

**`pricing-card`** — 每个层级在 `/pricing` 上。
- 背景 `{colors.surface-1}`，文字 `{colors.ink}`，类型 `{typography.body}`，圆角 `{rounded.lg}`，内边距 24px。1px `{colors.hairline}` 边框。

**`pricing-card-featured`** — 推荐层级 — 底层抬升至 surface-2。
- 背景 `{colors.surface-2}`，其余结构相同。

**`feature-card`** — 通用功能高亮卡片。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.body}`，圆角 `{rounded.lg}`，内边距 24px。

**`product-screenshot-card`** — 主要卡片类型 — 包含高保真线性应用 UI 截图。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.body}`，圆角 `{rounded.xl}`，内边距 24px。

**`testimonial-card`** — 客户引言，包含头像 + 名字 + 职位。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.body-lg}`，圆角 `{rounded.lg}`，内边距 32px。

**`customer-logo-tile`** — 客户滚动条中的小卡片。
- 背景 `{colors.canvas}`，文字颜色 `{colors.ink-subtle}`，排版 `{typography.caption}`，圆角 `{rounded.xs}`，内边距 16px。

**`cta-banner`** — 页脚附近的位置关闭 CTA 区域。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.headline}`，圆角 `{rounded.lg}`，内边距 48px。

### 输入与表单

**`text-input`** + **`text-input-focused`** — `/contact/sales` 页面及注册弹窗中的表单字段。
- 背景 `{colors.surface-1}`，文字颜色 `{colors.ink}`，排版 `{typography.body}`，圆角 `{rounded.md}`，内边距 8px 12px。
- 聚焦时底色不变。焦点环采用 2px `{colors.primary-focus}` 轮廓线，不透明度为 50%。

### 状态与构建页面

**`changelog-row`** — `/build`（变更日志页面）中每行记录版本、日期和变更内容。
- 背景 `{colors.canvas}`，文字颜色 `{colors.ink}`，排版 `{typography.body}`，圆角 `{rounded.xs}`，内边距 24px 0。底部分隔线为 1px `{colors.hairline}`。

**`status-badge`** — 小型状态胶囊。
- 背景 `{colors.surface-2}`，文字颜色 `{colors.ink-muted}`，排版 `{typography.caption}`，圆角 `{rounded.pill}`，内边距 2px 8px。

### 导航

**`top-nav`** — 固定在顶部的深色栏，左侧为 Linear 品牌标识，中间居中排列主导航链接，右侧为 `button-secondary`（“登录”）+ `button-primary`（“开始使用”）的组合。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-sm}`，高度 56px。

### 页脚

**`footer`** — 在 `{colors.canvas}` 上呈现密集的链接网格，左侧为 Linear 品牌标识。
- 背景 `{colors.canvas}`，文字 `{colors.ink-subtle}`，字体 `{typography.caption}`，内边距 64px 32px。

## 设计建议与禁忌

### 做

- 将 `{colors.canvas}`（#010102）作为系统的锚定界面底色 —— 浅蓝色调是刻意设计的。
- 仅将 `{colors.primary}` 淡紫色用于：品牌标识、主操作按钮、聚焦环、链接强调。
- 使用四级界面层级结构来体现层级关系。避免跳过层级。
- 将显示字重 600 与正文字重 400 配对 —— Linear 不支持 700 及以上显示字重。
- 在显示文本上强烈应用负字距。
- 每个部分都以产品 UI 截图作为主角。
- 将 CTA 设计为 `{rounded.md}` 8px 圆角。

### 不做

- 不要发布一个浅色模式的营销页面。
- 不要将淡紫色用于部分背景或卡片填充。
- 不引入第二个色相强调（营销使用橙色、粉色、绿色）
- 不添加氛围渐变或聚光灯卡片
- 不使用胶囊形主操作按钮
- 不使用 `#000000` 真黑色作为画布
- 不在产品截图草图中组合多个明亮强调色

## 响应式布局

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 桌面-XL | 1440px | 默认桌面布局 |
| 桌面 | 1280px | 卡片网格保持 3 列布局 |
| 平板 | 1024px | 卡片网格 3 列 → 2 列 |
| 移动端-Lg | 768px | 价格对比变为折叠面板；导航使用汉堡菜单 |
| 移动端 | 480px | 单列布局；display-xl 尺寸缩放 80px → ~36px |

### 触摸目标

- 所有 CTA 在各视口下保持 ≥40px 的点击高度
- 价格标签胶囊按钮保持 ≥36px 的点击高度；触控视口扩展至 ≥44px
- 表单输入在触控下保持 ≥44px 的点击目标尺寸

### 压缩策略

- **顶部导航**：链接在 768px 以下折叠为汉堡菜单
- **卡片网格**：3 列 → 2 列在 1024px 处，低于 768px 时变为 1 列
- **价格对比**：下方 768px 处为分层级的折叠卡片。
- **显示类型**：`{typography.display-xl}` 80px 在移动端向 `{typography.display-md}` 40px 缩放。

### 图片行为

- 产品 UI 截图保持宽高比，永不裁剪。
- 滚动条中的客户Logo在 6 及以上屏幕尺寸下可能收缩至 3 及以上尺寸以下 768px。

## 迭代指南

1. 一次只聚焦一个组件，并以其 `components:` 标记名称引用。
2. 在引入一个部分时，首先决定该表面提升作用于哪个表面层级。
3. 默认正文使用 `{typography.body}` 字重 400。
4. 编辑完成后运行 `npx @google/design.md lint DESIGN.md`。
5. 新增变体作为独立组件条目添加。
6. 将薰衣草视为稀缺元素：品牌标志、主操作按钮、焦点、链接强调。
7. 每个部分开头均以产品 UI 截图引入。

## 已知缺口

- 四步表面层级值直接来自 Linear 的 `--color-bg-level-3`、`--color-line-tint` 等 CSS 变量；它们是 Linear 的标准表面规范。
- 表单字段的错误和验证样式在检查页面上不可见。
- 未记录浅色模式，因为营销站点不提供浅色主题。
- 线性产品的实际 UI 使用更丰富的颜色标签配色（红色、橙色、黄色、绿色、蓝色、紫色）来表示问题优先级和项目标签——这些颜色存在于产品内部界面中，如原型图所示。
- 自定义显示字体、文本字体和等宽字体系列为专有产权；可接受开源替代方案。

## 设计词元原值

```yaml
---
version: alpha
name: Linear-design-analysis
description: "A near-black product-focused marketing canvas built around #010102 (the deepest dark surface of any tool in this collection), light gray text (#f7f8f8), and the signature Linear lavender-blue (#5e6ad2) used as the single chromatic accent. The system reads as software-craft documentation: dense, technical, and quietly luxurious. Display type is set in the Linear custom sans (SF Pro Display fallback) at 500–700 with measured negative tracking. Cards live as charcoal panels (#0f1011) with hairline borders. The accent lavender appears on the brand mark, focus rings, and a few intentional CTAs — never decoratively. Page rhythm leans on product UI screenshots framed in dark panels rather than atmospheric color."

colors:
  primary: "#5e6ad2"
  on-primary: "#ffffff"
  primary-hover: "#828fff"
  primary-focus: "#5e69d1"
  ink: "#f7f8f8"
  ink-muted: "#d0d6e0"
  ink-subtle: "#8a8f98"
  ink-tertiary: "#62666d"
  canvas: "#010102"
  surface-1: "#0f1011"
  surface-2: "#141516"
  surface-3: "#18191a"
  surface-4: "#191a1b"
  hairline: "#23252a"
  hairline-strong: "#34343a"
  hairline-tertiary: "#3e3e44"
  inverse-canvas: "#ffffff"
  inverse-surface-1: "#f5f6f6"
  inverse-surface-2: "#f6f7f7"
  inverse-ink: "#000000"
  brand-secure: "#7a7fad"
  semantic-success: "#27a644"
  semantic-overlay: "#000000"

typography:
  display-xl:
    fontFamily: Linear Display
    fontSize: 80px
    fontWeight: 600
    lineHeight: 1.05
    letterSpacing: -3.0px
  display-lg:
    fontFamily: Linear Display
    fontSize: 56px
    fontWeight: 600
    lineHeight: 1.10
    letterSpacing: -1.8px
  display-md:
    fontFamily: Linear Display
    fontSize: 40px
    fontWeight: 600
    lineHeight: 1.15
    letterSpacing: -1.0px
  headline:
    fontFamily: Linear Display
    fontSize: 28px
    fontWeight: 600
    lineHeight: 1.20
    letterSpacing: -0.6px
  card-title:
    fontFamily: Linear Display
    fontSize: 22px
    fontWeight: 500
    lineHeight: 1.25
    letterSpacing: -0.4px
  subhead:
    fontFamily: Linear Display
    fontSize: 20px
    fontWeight: 400
    lineHeight: 1.40
    letterSpacing: -0.2px
  body-lg:
    fontFamily: Linear Text
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.50
    letterSpacing: -0.1px
  body:
    fontFamily: Linear Text
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.50
    letterSpacing: -0.05px
  body-sm:
    fontFamily: Linear Text
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.50
    letterSpacing: 0
  caption:
    fontFamily: Linear Text
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.40
    letterSpacing: 0
  button:
    fontFamily: Linear Text
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.20
    letterSpacing: 0
  eyebrow:
    fontFamily: Linear Text
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.30
    letterSpacing: 0.4px
  mono:
    fontFamily: Linear Mono
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.50
    letterSpacing: 0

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
    rounded: "{rounded.md}"
    padding: 8px 14px
  button-primary-pressed:
    backgroundColor: "{colors.primary-focus}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
  button-primary-hover:
    backgroundColor: "{colors.primary-hover}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
  button-secondary:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 8px 14px
  button-tertiary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 8px 14px
  button-inverse:
    backgroundColor: "{colors.inverse-canvas}"
    textColor: "{colors.inverse-ink}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 8px 14px
  pricing-card:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: 24px
  pricing-card-featured:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: 24px
  feature-card:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: 24px
  product-screenshot-card:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.xl}"
    padding: 24px
  testimonial-card:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body-lg}"
    rounded: "{rounded.lg}"
    padding: 32px
  customer-logo-tile:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-subtle}"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
    padding: 16px
  text-input:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: 8px 12px
  text-input-focused:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: 8px 12px
  pricing-tab-default:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-subtle}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 6px 14px
  pricing-tab-selected:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 6px 14px
  cta-banner:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.headline}"
    rounded: "{rounded.lg}"
    padding: 48px
  changelog-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.xs}"
    padding: 24px 0
  status-badge:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.ink-muted}"
    typography: "{typography.caption}"
    rounded: "{rounded.pill}"
    padding: 2px 8px
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.xs}"
    height: 56px
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-subtle}"
    typography: "{typography.caption}"
    rounded: "{rounded.xs}"
    padding: 64px 32px
---
```
