# Miro · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　以明黄和浅色便签区分讨论区域，细网格给自由排列的对象提供对齐参考。

Miro 通过自信且略带俏皮的品牌语调，定位为 AI 驱动的可视化工作空间。首页以一块纯白色画布开场，左上角锚定一个小型的橙黄色 Miro 标识，搭配一个黑色胶囊形的主操作按钮“免费开始”以及一个“预约演示”的轮廓胶囊按钮，随后通过极具冲击力的真 Miro 白板模拟图像（便签、看板、思维导图）承担视觉主体。在更深层的界面中，系统展开呈现：柔和的特性卡片（玫瑰色、青绿色、珊瑚色、黄色）呼应了实际白板产品中便签的颜色调性，客户故事卡片则复用这些色调以区分品牌场景

Roobert PRO — Miro 自定义显示字体 — 从 80px 首屏主视觉到 11px 微标签，锚定每一个排版表面。该字体略带圆润的几何风格，与活泼的产品摄影和亲和力强的产品定位自然契合。黑色胶囊形主操作按钮（`{rounded.full}`）主导营销的行动号召；品牌色、标志性柠檬黄（{colors.brand-yellow}）仅用于品牌标识、顶部促销横幅以及“黄色标签”功能胶囊，绝不作为主行动号召。4 级别定价对比（免费 / 入门版 / 企业版 / 企业版）引出系统中最密集的表面：一个跨越多个板块分隔线、深度约 80 行的特性对比表格。

**关键特性：**
- 纯白画布 + Miro 品牌标识以柠檬黄（{colors.brand-yellow}）呈现，作为可识别的开篇标志
- 黑色胶囊形主行动号召（{colors.primary} + `{rounded.full}`）作为主导交互元素
- 轻柔色调的功能卡片（黄色、玫瑰色、珊瑚色、青绿色、薄荷绿），呼应实际便签板的配色方案
- Roobert PRO 应用于所有 UI 表面；几何风格、略带圆润的字符
- 使用真实的 Miro 板件示意图作为功能图示
- 4 级别定价卡片网格 + 密集特性对比表格
- 巨大的深色页脚 ({colors.footer-bg})，包含多列链接 + 应用商店徽标

## 配色

> **中文导读**　先看主色 `#1c1c1e`，再对照以下色值在背景、文字和操作中的分工。`primary`（#1c1c1e）、`on-primary`（#ffffff）、`brand-yellow`（#ffd02f）、`brand-yellow-deep`（#fcb900）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#1c1c1e` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `brand-yellow` | `#ffd02f` | `品牌色` |
| `brand-yellow-deep` | `#fcb900` | `品牌色` |
| `yellow-light` | `#fff4c4` | `专用色，参照下文` |
| `yellow-dark` | `#746019` | `专用色，参照下文` |
| `brand-blue` | `#4262ff` | `品牌色` |
| `blue-450` | `#5b76fe` | `专用色，参照下文` |
| `blue-pressed` | `#2a41b6` | `专用色，参照下文` |
| `brand-coral` | `#ff9999` | `品牌色` |
| `coral-light` | `#ffc6c6` | `专用色，参照下文` |
| `coral-dark` | `#600000` | `专用色，参照下文` |
| `brand-rose` | `#ffd8f4` | `品牌色` |
| `rose-light` | `#fde0f0` | `专用色，参照下文` |
| `brand-pink` | `#fde0f0` | `品牌色` |
| `brand-teal` | `#0fbcb0` | `品牌色` |
| `teal-light` | `#c3faf5` | `专用色，参照下文` |
| `moss-dark` | `#187574` | `专用色，参照下文` |
| `brand-orange-light` | `#ffe6cd` | `品牌色` |
| `brand-red` | `#fbd4d4` | `品牌色` |
| `brand-red-dark` | `#e3c5c5` | `品牌色` |
| `success-accent` | `#00b473` | `成功` |
| `canvas` | `#ffffff` | `画布` |
| `surface` | `#f7f8fa` | `界面表面` |
| `surface-soft` | `#fafbfc` | `界面表面` |
| `surface-yellow` | `#fff8e0` | `界面表面` |
| `surface-pricing-featured` | `#f5f3ff` | `界面表面` |
| `hairline` | `#e0e2e8` | `细边线` |
| `hairline-soft` | `#eef0f3` | `细边线` |
| `hairline-strong` | `#c7cad5` | `细边线` |
| `ink-deep` | `#050038` | `文字与图形` |
| `ink` | `#1c1c1e` | `文字与图形` |
| `charcoal` | `#2c2c34` | `专用色，参照下文` |
| `slate` | `#555a6a` | `专用色，参照下文` |
| `steel` | `#6b6f7e` | `专用色，参照下文` |
| `stone` | `#8e91a0` | `专用色，参照下文` |
| `muted` | `#a5a8b5` | `次要信息` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-dark-muted` | `#a5a8b5` | `对应背景上的前景色` |
| `footer-bg` | `#1c1c1e` | `专用色，参照下文` |

> 源页面：miro.com/（首页），/pricing/（4 等级对比），/products/ai-workflows/（AI 产品），/agile/（垂直落地页），/customers/（案例目录）。五个页面的 Token 覆盖完全一致。

### 品牌与强调色
- **Miro 黄色** ({colors.brand-yellow})：品牌的标志性黄油色——标志文字颜色、顶部促销横幅、"黄色标签"胶囊按钮
- **黄色深色** ({colors.brand-yellow-deep})：用于悬停状态和强调的深色变体
- **黄色浅色** ({colors.yellow-light})：浅黄色背景色调用于标签芯片
- **黄色深色** ({colors.yellow-dark})：标签文字颜色（深橄榄色）用于芯片前景
- **品牌蓝色** ({colors.brand-blue})：用于内联链接和重点定价层级边框的行动蓝色
- **蓝色按下态** ({colors.blue-pressed})：按钮被按下时的蓝色状态
- **品牌珊瑚色** ({colors.brand-coral})：用于温暖提示的珊瑚色强调色
- **珊瑚浅色** ({colors.coral-light})：用于功能卡片背景的浅珊瑚色
- **珊瑚深色** ({colors.coral-dark})：珊瑚标签文字颜色（深酒红）
- **品牌玫瑰色** ({colors.brand-rose})：用于功能卡片变体的柔和玫瑰粉
- **品牌青色** ({colors.brand-teal})：品牌青色
- **青色浅色** ({colors.teal-light})：用于功能卡片背景的浅青色
- **苔藓深色** ({colors.moss-dark})：深青绿色文字颜色
- **品牌粉** ({colors.brand-pink}): 浅粉色用于柔和的提示信息
- **品牌橙色浅** ({colors.brand-orange-light}): 浅橙色用于功能卡片背景

### 界面底色
- **画布白色** ({colors.canvas}): 页面背景和主卡片底色
- **界面底色** ({colors.surface}): 轻微的区域背景、搜索胶囊的默认状态
- **界面底色浅** ({colors.surface-soft}): 更安静的区域分隔
- **界面底色黄** ({colors.surface-yellow}): 带浅黄色调的界面底色用于标签芯片
- **界面底色定价突出** ({colors.surface-pricing-featured}): 浅薰衣草色用于突出的定价层级
- **细线** ({colors.hairline}): 1px 边框和主要分隔线
- **细线浅** ({colors.hairline-soft}): 更安静的表格行分隔线
- **细线强** ({colors.hairline-strong}): 输入框中更强的 1px 边框

### 文字
- **深墨色** ({colors.ink-deep}): 较浅功能卡片中的标题
- **墨色** ({colors.ink}): 主标题和正文文本
- **炭色** ({colors.charcoal}): 正文强调文本
- **灰石色** ({colors.slate}): 次级文本、元数据
- **钢色** ({colors.steel}): 三级文本、页脚链接
- **石色** ({colors.stone}): 标题说明、弱化标签
- **灰化** ({colors.muted}): 禁用标签，输入框占位符
- **深色背景上** ({colors.on-dark}): 白色文字在深色背景上
- **深色背景灰化** ({colors.on-dark-muted}): 在深色背景下使用降低透明度的白色

### 语义色
- **成功强调色** ({colors.success-accent}): 确认/成功提示的绿色
- **品牌红色** ({colors.brand-red}): 错误背景使用柔和的红色
- **品牌红色深色** ({colors.brand-red-dark}): 错误边框使用更强烈的红色

## 字体排版

> **中文导读**　标题样张使用 `Roobert PRO`，字号 `80px`，字重 `500`，行高 `1.05`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `hero-display` | `Roobert PRO` | `80px` | `500` | `1.05` | `-2px` |
| `display-lg` | `Roobert PRO` | `60px` | `500` | `1.1` | `-1.5px` |
| `heading-1` | `Roobert PRO` | `48px` | `500` | `1.15` | `-1px` |
| `heading-2` | `Roobert PRO` | `36px` | `500` | `1.2` | `-0.5px` |
| `heading-3` | `Roobert PRO` | `28px` | `500` | `1.25` | `未指定` |
| `heading-4` | `Roobert PRO` | `22px` | `500` | `1.3` | `未指定` |
| `heading-5` | `Roobert PRO` | `18px` | `500` | `1.4` | `未指定` |
| `subtitle` | `Roobert PRO` | `18px` | `400` | `1.5` | `未指定` |
| `body-md` | `Roobert PRO` | `16px` | `400` | `1.5` | `未指定` |
| `body-md-medium` | `Roobert PRO` | `16px` | `500` | `1.5` | `未指定` |
| `body-sm` | `Roobert PRO` | `14px` | `400` | `1.5` | `未指定` |
| `body-sm-medium` | `Roobert PRO` | `14px` | `500` | `1.5` | `未指定` |
| `caption` | `Roobert PRO` | `13px` | `400` | `1.4` | `未指定` |
| `caption-bold` | `Roobert PRO` | `13px` | `600` | `1.4` | `未指定` |
| `micro` | `Roobert PRO` | `12px` | `500` | `1.4` | `未指定` |
| `micro-uppercase` | `Roobert PRO` | `11px` | `600` | `1.4` | `0.5px` |
| `button-md` | `Roobert PRO` | `14px` | `500` | `1.3` | `未指定` |
| `stat-display` | `Roobert PRO` | `64px` | `500` | `1.1` | `-1.5px` |

### 字体族
**Roobert PRO** (主色): Miro 的自定义几何无衬线字体。应用于所有 UI 表面，从超大 80px 首屏主视觉到 11px 微标签。该字体具有轻微圆润、友好的特征，与品牌活泼的产品定位相匹配。备用字体：Noto Sans, -apple-system, BlinkMacSystemFont, sans-serif。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.hero-display}` | 80px | 500 | 1.05 | -2px | 市场首屏（“看看团队如何用 Miro 高效完成工作”） |
| `{typography.display-lg}` | 60px | 500 | 1.10 | -1.5px | 主要部分的开启标题 |
| `{typography.heading-1}` | 48px | 500 | 1.15 | -1px | 页面级标题 |
| `{typography.heading-2}` | 36px | 500 | 1.20 | -0.5px | 子部分标题 |
| `{typography.heading-3}` | 28px | 500 | 1.25 | 0 | 卡片标题 |
| `{typography.heading-4}` | 22px | 500 | 1.30 | 0 | 功能卡片标题 |
| `{typography.heading-5}` | 18px | 500 | 1.40 | 0 | 常见问题列表，较小的卡片 |
| `{typography.subtitle}` | 18px | 400 | 1.50 | 0 | 首屏副标题 |
| `{typography.body-md}` | 16px | 400 | 1.50 | 0 | 主要正文文本 |
| `{typography.body-md-medium}` | 16px | 500 | 1.50 | 0 | 标志墙标签 |
| `{typography.body-sm}` | 14px | 400 | 1.50 | 0 | 次级正文，表格单元格 |
| `{typography.body-sm-medium}` | 14px | 500 | 1.50 | 0 | 过滤下拉菜单，按钮标签 |
| `{typography.caption}` | 13px | 400 | 1.40 | 0 | 辅助文本 |
| `{typography.caption-bold}` | 13px | 600 | 1.40 | 0 | 标签标签，标签芯片 |
| `{typography.micro}` | 12px | 500 | 1.40 | 0 | 页脚细小文字 |
| `{typography.micro-uppercase}` | 11px | 600 | 1.40 | 0.5px | 表格中的分隔线 |
| `{typography.button-md}` | 14px | 500 | 1.30 | 0 | 胶囊按钮标签 |
| `{typography.stat-display}` | 64px | 500 | 1.10 | -1.5px | “100M+ 用户”统计数据提示 |

### 排版原则
- **紧凑首屏行高** (1.05) 在 80px 首屏上形成杂志级展示标题
- **负字距渐变** — 显示尺寸使用 -2px 到 -1.5px；较小标题放松至 0
- **统计显示令牌** (64px / 500) 用于营销统计数据提示
- **单字重体系** — 400（正文），500（中等强调 + 标题），600（标签和大写）。Roobert PRO 在此系统中不使用 700

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（4px）、`xs`（8px）、`sm`（12px）、`md`（16px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `4px` |
| `xs` | `8px` |
| `sm` | `12px` |
| `md` | `16px` |
| `lg` | `20px` |
| `xl` | `24px` |
| `xxl` | `32px` |
| `xxxl` | `40px` |
| `section-sm` | `48px` |
| `section` | `64px` |
| `section-lg` | `96px` |
| `hero` | `120px` |

### 间距系统
- **基础单位**：4px（8px 主要增量）
- **设计令牌**：`{spacing.xxs}`（4px）· `{spacing.xs}`（8px）· `{spacing.sm}`（12px）· `{spacing.md}`（16px）· `{spacing.lg}`（20px）· `{spacing.xl}`（24px）· `{spacing.xxl}`（32px）· `{spacing.xxxl}`（40px）· `{spacing.section-sm}`（48px）· `{spacing.section}`（64px）· `{spacing.section-lg}`（96px）· `{spacing.hero}`（120px）
- **板块节奏**：营销页面使用 `{spacing.section-lg}`（96px）；价格对比页面收紧至 `{spacing.section}`（64px）；客户故事堆叠使用 `{spacing.xxl}`（32px）
- **卡片内部内边距**：紧凑卡片使用 `{spacing.xl}`（24px）；功能面板使用 `{spacing.xxl}`（32px）

### 网格与容器
- 营销页面使用 1280px 最大宽度，搭配 32px 栏间距
- 价格页在桌面端展示 4 级别卡片行（免费 / 入门 / 企业 / 高级）
- 客户故事页使用 2 列网格，并搭配筛选下拉菜单
- AI 工作流页使用 2 列主视觉，随后为 3 列以上特性网格

### 空白空间设计哲学
市场触点内容留出充足空间 —— `{spacing.hero}`（120px）主视觉内边距为小字标牌提供了呼吸空间。价格页面则空间大幅收紧。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

系统整体以扁平化为主，仅在主视觉 Mockup 上加入策略性深度。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0（扁平） | 无阴影；`{colors.hairline-soft}` 边框 | 默认卡片、表格行、表单输入项 |
| 1（轻微） | `rgba(5, 0, 56, 0.04) 0px 1px 2px 0px` | 轻微悬停抬升的卡片 |
| 2（卡片） | `rgba(5, 0, 56, 0.06) 0px 4px 12px 0px` | 标准特性卡片 |
| 3（Mockup） | `rgba(5, 0, 56, 0.08) 0px 12px 32px -4px` | 主视觉白板 Mockup 框架 |
| 4（弹窗） | `rgba(5, 0, 56, 0.12) 0px 16px 48px -8px` | 弹窗、下拉菜单 |

### 装饰性深度
- Miro 主视觉的氛围深度来自动态产品白板 Mockup 图示 —— 粘贴笔记以 z 偏移层叠，白板框架后方使用色块渐变
- 软调特性卡片通过饱和背景色自带视觉重量
- 客户故事卡片将深色摄影内容与叠加遮罩层结合

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（4px）、`sm`（6px）、`md`（8px）、`lg`（12px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `4px` |
| `sm` | `6px` |
| `md` | `8px` |
| `lg` | `12px` |
| `xl` | `16px` |
| `xxl` | `20px` |
| `xxxl` | `28px` |
| `feature` | `32px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 4px | 小型标签、微控件 |
| `{rounded.sm}` | 6px | 优惠标签 |
| `{rounded.md}` | 8px | 输入框，搜索胶囊 |
| `{rounded.lg}` | 12px | 标准卡片，表格容器 |
| `{rounded.xl}` | 16px | 价格卡片，功能面板 |
| `{rounded.xxl}` | 20px | 更大的功能卡片 |
| `{rounded.xxxl}` | 28px | 浅色功能卡片（黄色、玫瑰色、珊瑚色、青绿色） |
| `{rounded.feature}` | 32px | 首屏CTA横幅卡片 |
| `{rounded.full}` | 9999px | 所有按钮、胶囊标签、徽章 |

### 摄影几何
- 实际 Miro 白板 mockup 使用 `{rounded.xl}` (16px) 圆角和轻微阴影效果
- 客户故事卡片使用 `{rounded.xxxl}` (28px) 圆角并采用全屏摄影
- 模板卡片缩略图使用 `{rounded.xl}` (16px) 并包含摄影内容
- 客户Logo墙以一致的 100px 高度将文字标志并列呈现

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“排列工作坊便签”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 12px 24px` |
| `button-primary-pressed` | `背景色 {colors.charcoal} · 文字色 {colors.on-primary}` |
| `button-primary-disabled` | `背景色 {colors.hairline} · 文字色 {colors.muted}` |
| `button-yellow` | `背景色 {colors.brand-yellow} · 文字色 {colors.primary} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 12px 24px` |
| `button-blue` | `背景色 {colors.brand-blue} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 12px 24px` |
| `button-secondary` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 12px 24px · 边框 1px solid {colors.hairline-strong}` |
| `button-on-dark` | `背景色 {colors.on-dark} · 文字色 {colors.primary} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 12px 24px` |
| `button-ghost` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 8px 12px` |
| `button-link` | `背景色 transparent · 文字色 {colors.brand-blue} · 排版 {typography.body-sm-medium} · 内边距 0` |
| `button-icon-circular` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.full} · size 36px · 边框 1px solid {colors.hairline}` |
| `card-base` | `背景色 {colors.canvas} · 圆角 {rounded.xl} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline-soft}` |
| `card-feature` | `背景色 {colors.canvas} · 圆角 {rounded.xxxl} · 内边距 {spacing.xxl} · 边框 1px solid {colors.hairline-soft}` |
| `card-feature-yellow` | `背景色 {colors.brand-yellow} · 文字色 {colors.primary} · 圆角 {rounded.xxxl} · 内边距 {spacing.xxl}` |
| `card-feature-coral` | `背景色 {colors.coral-light} · 文字色 {colors.primary} · 圆角 {rounded.xxxl} · 内边距 {spacing.xxl}` |
| `card-feature-teal` | `背景色 {colors.teal-light} · 文字色 {colors.primary} · 圆角 {rounded.xxxl} · 内边距 {spacing.xxl}` |
| `card-feature-rose` | `背景色 {colors.rose-light} · 文字色 {colors.primary} · 圆角 {rounded.xxxl} · 内边距 {spacing.xxl}` |
| `card-customer-story` | `背景色 {colors.canvas} · 圆角 {rounded.xxxl} · 内边距 0 · 边框 1px solid {colors.hairline-soft}` |
| `card-stat` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.stat-display} · 内边距 {spacing.lg}` |
| `pricing-card` | `背景色 {colors.canvas} · 圆角 {rounded.xl} · 内边距 {spacing.xxl} · 边框 1px solid {colors.hairline}` |
| `pricing-card-featured` | `背景色 {colors.surface-pricing-featured} · 圆角 {rounded.xl} · 内边距 {spacing.xxl} · 边框 2px solid {colors.brand-blue}` |
| `pricing-card-enterprise` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 圆角 {rounded.xl} · 内边距 {spacing.xxl}` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md} · 边框 1px solid {colors.hairline-strong} · 高度 44px` |
| `text-input-focused` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框 2px solid {colors.brand-blue}` |
| `search-pill` | `背景色 {colors.surface} · 文字色 {colors.steel} · 排版 {typography.body-sm} · 圆角 {rounded.md} · 内边距 {spacing.xs} {spacing.md} · 高度 40px · 边框 1px solid {colors.hairline}` |
| `filter-dropdown` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm-medium} · 圆角 {rounded.full} · 内边距 {spacing.xs} {spacing.md} · 边框 1px solid {colors.hairline-strong}` |
| `pill-tab` | `背景色 {colors.canvas} · 文字色 {colors.steel} · 排版 {typography.body-sm-medium} · 圆角 {rounded.full} · 内边距 {spacing.xs} {spacing.md} · 边框 1px solid {colors.hairline}` |
| `pill-tab-active` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 圆角 {rounded.full} · 边框 1px solid {colors.primary}` |
| `toggle-monthly-yearly` | `背景色 {colors.surface} · 文字色 {colors.ink} · 圆角 {rounded.full} · 内边距 4px` |
| `badge-promo` | `背景色 {colors.brand-yellow} · 文字色 {colors.primary} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `badge-tag-yellow` | `背景色 {colors.surface-yellow} · 文字色 {colors.yellow-dark} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `badge-tag-purple` | `背景色 {colors.surface-pricing-featured} · 文字色 {colors.brand-blue} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `badge-tag-coral` | `背景色 {colors.coral-light} · 文字色 {colors.coral-dark} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `badge-success` | `背景色 {colors.success-accent} · 文字色 {colors.on-primary} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `badge-discount` | `背景色 {colors.brand-yellow} · 文字色 {colors.primary} · 排版 {typography.caption-bold} · 圆角 {rounded.sm} · 内边距 2px 6px` |
| `promo-banner` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.body-sm-medium} · 内边距 {spacing.sm} {spacing.md}` |
| `comparison-table` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.md} · 边框 1px solid {colors.hairline}` |
| `comparison-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 内边距 {spacing.md} {spacing.lg} · 边框 0 0 1px {colors.hairline-soft} solid` |
| `template-card` | `背景色 {colors.canvas} · 圆角 {rounded.xl} · 内边距 {spacing.md} · 边框 1px solid {colors.hairline}` |
| `whiteboard-mockup` | `背景色 {colors.canvas} · 圆角 {rounded.xl} · 内边距 0 · 边框 1px solid {colors.hairline-soft} · 阴影 rgba(5, 0, 56, 0.08) 0px 12px 32px -4px` |
| `faq-accordion-item` | `背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.xl} · 边框 0 0 1px {colors.hairline} solid` |
| `logo-wall-item` | `背景色 transparent · 文字色 {colors.steel} · 排版 {typography.body-md-medium} · 内边距 {spacing.lg}` |
| `hero-band-marketing` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.hero-display} · 圆角 0 · 内边距 {spacing.hero}` |
| `cta-banner-dark` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 圆角 {rounded.feature} · 内边距 {spacing.section}` |
| `industry-tile` | `背景色 {colors.canvas} · 圆角 {rounded.xl} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline-soft}` |
| `capterra-badge` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.caption} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md} · 边框 1px solid {colors.hairline}` |
| `footer-region` | `背景色 {colors.footer-bg} · 文字色 {colors.on-dark} · 排版 {typography.body-sm} · 内边距 {spacing.section} {spacing.xxl}` |
| `footer-link` | `背景色 transparent · 文字色 {colors.on-dark-muted} · 排版 {typography.body-sm} · 内边距 {spacing.xxs} 0` |
| `app-store-badge` | `背景色 {colors.canvas} · 文字色 {colors.primary} · 排版 {typography.caption-bold} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md}` |

> 根据无悬停政策，悬停状态未作文档。仅保留默认和按下/激活状态。

### 按钮

**`button-primary`** — 黑色胶囊主CTA，主要行动（“免费开始”）。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体 `{typography.button-md}`，内边距 `12px 24px`，圆角 `{rounded.full}`。
- 按下状态 `button-primary-pressed` 会抬升至 `{colors.charcoal}`。
- 禁用状态 `button-primary-disabled` 使用 `{colors.hairline}` 背景和 `{colors.muted}` 文字。

**`button-yellow`** — 品牌黄色胶囊，用于品牌强调时刻。
- 背景 `{colors.brand-yellow}`，文字 `{colors.primary}`，字体 `{typography.button-md}`，内边距 `12px 24px`，圆角 `{rounded.full}`。

**`button-blue`** — 品牌蓝色胶囊，用于行内行动提示。
- 背景 `{colors.brand-blue}`，文字 `{colors.on-primary}`，字体 `{typography.button-md}`，内边距 `12px 24px`，圆角 `{rounded.full}`。

**`button-secondary`** — 虚线胶囊按钮用于次要操作（“预约演示”）。
- 背景透明，文字 `{colors.ink}`，边框 `1px solid {colors.hairline-strong}`，字体 `{typography.button-md}`，内边距 `12px 24px`，圆角 `{rounded.full}`。

**`button-on-dark`** — 白色胶囊按钮用于深色CTA横幅。
- 背景 `{colors.on-dark}`，文字 `{colors.primary}`，字体 `{typography.button-md}`，内边距 `12px 24px`，圆角 `{rounded.full}`。

**`button-ghost`** — 更安静的矩形透明按钮。
- 背景透明，文字 `{colors.ink}`，字体 `{typography.button-md}`，内边距 `8px 12px`，圆角 `{rounded.md}`。

**`button-link`** — 行内文本链接。
- 背景透明，文字 `{colors.brand-blue}`，字体 `{typography.body-sm-medium}`，内边距 `0`。

**`button-icon-circular`** — 36×36px 的圆形工具按钮。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，边框 `1px solid {colors.hairline}`，圆角 `{rounded.full}`。

### 卡片与容器

**`card-base`** — 标准内容卡片。
- 背景 `{colors.canvas}`，圆角 `{rounded.xl}`，内边距 `{spacing.xl}`，边框 `1px solid {colors.hairline-soft}`。

**`card-feature`** — 白色特性卡片，拥有更大的 28px 圆角。
- 背景 `{colors.canvas}`，圆角 `{rounded.xxxl}`，内边距 `{spacing.xxl}`，边框 `1px solid {colors.hairline-soft}`。

**`card-feature-yellow`** — 水彩黄色特性卡片。
- 背景 `{colors.brand-yellow}`，文字 `{colors.primary}`，圆角 `{rounded.xxxl}`，内边距 `{spacing.xxl}`。

**`card-feature-coral`** — 水彩珊瑚色特性卡片变体。
- 背景 `{colors.coral-light}`，文字 `{colors.primary}`，圆角 `{rounded.xxxl}`，内边距 `{spacing.xxl}`。

**`card-feature-teal`** — 水彩青色特性卡片变体。
- 背景 `{colors.teal-light}`，文字 `{colors.primary}`，圆角 `{rounded.xxxl}`，内边距 `{spacing.xxl}`。

**`card-feature-rose`** — 轻粉玫瑰色特征卡片变体。
- 背景 `{colors.rose-light}`，文字 `{colors.primary}`，圆角 `{rounded.xxxl}`，内边距 `{spacing.xxl}`。

**`card-customer-story`** — 客户故事卡片。
- 背景 `{colors.canvas}`，圆角 `{rounded.xxxl}`，内边距 `0`（图片填满卡片），边框 `1px solid {colors.hairline-soft}`。

**`card-stat`** — “100M+ 用户” 的统计行单元格。
- 背景透明，文字 `{colors.ink}`，字体 `{typography.stat-display}`，内边距 `{spacing.lg}`。

**`pricing-card`** — 标准定价层级卡片。
- 背景 `{colors.canvas}`，圆角 `{rounded.xl}`，内边距 `{spacing.xxl}`，边框 `1px solid {colors.hairline}`。

**`pricing-card-featured`** — 精选定价层级（企业版 — 紫罗兰背景 + 蓝色边框）。
- 背景 `{colors.surface-pricing-featured}`，圆角 `{rounded.xl}`，内边距 `{spacing.xxl}`，边框 `2px solid {colors.brand-blue}`。

**`pricing-card-enterprise`** — 深色画布企业版卡片。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，圆角 `{rounded.xl}`，内边距 `{spacing.xxl}`。

### 输入与表单

**`text-input`** — 标准文本输入框。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，边框 `1px solid {colors.hairline-strong}`，圆角 `{rounded.md}`，内边距 `{spacing.sm} {spacing.md}`，高度 44px。

**`text-input-focused`** — 已激活状态。
- 边框切换为 `2px solid {colors.brand-blue}`。

**`search-pill`** — 搜索栏。
- 背景 `{colors.surface}`，文字 `{colors.steel}`，字体 `{typography.body-sm}`，圆角 `{rounded.md}`，高度 40px，边框 `1px solid {colors.hairline}`。

**`filter-dropdown`** — 胶囊形筛选下拉菜单（“公司用途” / “行业” / “使用场景”）。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-sm-medium}`，圆角 `{rounded.full}`，内边距 `{spacing.xs} {spacing.md}`，边框 `1px solid {colors.hairline-strong}`。

### 选项卡

**`pill-tab`** + **`pill-tab-active`** — 胶囊式标签导航。
- 未激活状态：背景 `{colors.canvas}`，文字 `{colors.steel}`，边框 `1px solid {colors.hairline}`，内边距 `{spacing.xs} {spacing.md}`，圆角 `{rounded.full}`。
- 激活状态：背景 `{colors.primary}`，文字 `{colors.on-primary}`。

**`toggle-monthly-yearly`** — 二状态胶囊开关（定价页的月付 / 年付）。
- 背景 `{colors.surface}`，圆角 `{rounded.full}`，内边距 `4px`。

### 标签与状态

**`badge-promo`** — 黄色促销横幅徽章。
- 背景 `{colors.brand-yellow}`，文字 `{colors.primary}`，字体 `{typography.caption-bold}`，圆角 `{rounded.full}`，内边距 `4px 10px`。

**`badge-tag-yellow`** — 浅黄色功能标签芯片（AI工作流页面的“黄色”标签）。
- 背景 `{colors.surface-yellow}`，文字 `{colors.yellow-dark}`，字体 `{typography.caption-bold}`，圆角 `{rounded.full}`，内边距 `4px 10px`。

**`badge-tag-purple`** — 紫罗兰色功能标签芯片（“AI代理”标签）。
- 背景 `{colors.surface-pricing-featured}`，文字 `{colors.brand-blue}`，字体 `{typography.caption-bold}`，圆角 `{rounded.full}`，内边距 `4px 10px`。

**`badge-tag-coral`** — 珊瑚色功能标签芯片变体。
- 背景 `{colors.coral-light}`，文字 `{colors.coral-dark}`，字体 `{typography.caption-bold}`，圆角 `{rounded.full}`，内边距 `4px 10px`。

**`badge-success`** — 绿色成功提示。
- 背景 `{colors.success-accent}`，文字 `{colors.on-primary}`，字体 `{typography.caption-bold}`，圆角 `{rounded.full}`，内边距 `4px 10px`。

**`badge-discount`** — 黄色矩形折扣胶囊（“节省 15%”）。
- 背景 `{colors.brand-yellow}`，文字 `{colors.primary}`，字体 `{typography.caption-bold}`，圆角 `{rounded.sm}`，内边距 `2px 6px`。

**`promo-banner`** — 粘性黑色促销条，位于顶部导航条上方。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体 `{typography.body-sm-medium}`，内边距 `{spacing.sm} {spacing.md}`。包含行内黄色“获取你的名额”胶囊按钮。

### 表格

**`comparison-table`** — 价格功能对比表格。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-sm}`，圆角 `{rounded.md}`，边框 `1px solid {colors.hairline}`。

**`comparison-row`** — 单个功能行。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.md} {spacing.lg}`，底部边框 `1px solid {colors.hairline-soft}`。

### 文档组件

**`whiteboard-mockup`** — 实际 Miro 白板界面渲染为功能示意图。
- 背景 `{colors.canvas}`，圆角 `{rounded.xl}`，边框 `1px solid {colors.hairline-soft}`，阴影 `rgba(5, 0, 56, 0.08) 0px 12px 32px -4px`。

**`template-card`** — 模板缩略图卡片。
- 背景 `{colors.canvas}`，圆角 `{rounded.xl}`，内边距 `{spacing.md}`，边框 `1px solid {colors.hairline}`。

**`industry-tile`** — 行业垂直方向标签。
- 背景 `{colors.canvas}`，圆角 `{rounded.xl}`，内边距 `{spacing.xl}`，边框 `1px solid {colors.hairline-soft}`。

**`faq-accordion-item`** — 常见问题面板项。
- 背景 `{colors.canvas}`，圆角 `{rounded.md}`，内边距 `{spacing.xl}`，底部边框 `1px solid {colors.hairline}`。

**`logo-wall-item`** — 客户Logo文字标识单元格。
- 背景透明，文字 `{colors.steel}`，字体 `{typography.body-md-medium}`，内边距 `{spacing.lg}`

**`capterra-badge`** — 页脚中的评价/评分徽章。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.caption}`，圆角 `{rounded.md}`，内边距 `{spacing.sm} {spacing.md}`，边框 `1px solid {colors.hairline}`。

**`app-store-badge`** — App Store / Google Play 下载胶囊按钮。
- 背景 `{colors.canvas}`，文字 `{colors.primary}`，字体 `{typography.caption-bold}`，圆角 `{rounded.md}`，内边距 `{spacing.sm} {spacing.md}`。

### 导航

**顶部导航（营销）** — 固定白色栏，带有黄色 Miro 标识 + 水平链接 + 右侧 CTA。
- 背景 `{colors.canvas}`，高度 ~64px。
- 左侧：黄色正方形 Miro 标识 + 水平链接列表（产品、解决方案、资源）。
- 右侧：“登录 / 价格 / 联系销售”链接 + 黑色胶囊“免费开始”。

### 标志性组件

**`hero-band-marketing`** — 营销首屏主视觉带。
- 背景 `{colors.canvas}`，内边距 `{spacing.hero}`。
- 布局：居中标题在 `{typography.hero-display}`，居中副标题，居中按钮行，下方为白板示意图。

**`cta-banner-dark`** — 特性页面底部的深色 CTA 广告栏。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，圆角 `{rounded.feature}`，内边距 `{spacing.section}`。居中标题 + 副标题 + `button-on-dark` “免费开始”。

**`footer-region`** — 巨大的多列深色页脚。
- 背景 `{colors.footer-bg}`，内边距 `{spacing.section} {spacing.xxl}`。
- 6 列链接网格（产品 / 解决方案 / 工具 / 资源 / 公司 / 计划与价格）。
- 小节标题使用 `{typography.body-md-medium}` `{colors.on-dark}`。

**`footer-link`** — 页脚中的单个链接。
- 背景透明，文字 `{colors.on-dark-muted}`，字体 `{typography.body-sm}`，内边距 `{spacing.xxs} 0`。

## 设计建议与禁忌

> **中文导读**　应用到协作白板时，保持“亮黄协作白板风”的视觉层次。用于严肃报告前，先复核信息密度与主操作的可见性。

### 做
- 保留 `{colors.brand-yellow}` 用于品牌标识、顶部促销横幅以及“黄色标签”芯片
- 在所有界面中使用 `{colors.primary}`（黑色）作为主要的 CTA（行动按钮）
- 将柔和色系的特征卡片（黄色、玫瑰色、珊瑚色、青绿色）与白色特征卡片在同一视口内搭配使用
- 将 `{rounded.full}` 应用于每一个按钮、每一个胶囊标签选项卡、每一个状态徽章
- 将 `{rounded.xxxl}`（28px）应用于柔和色系的特征卡片
- 使用真实的 Miro 平台板面 mockup 作为特征插图
- 在所有 UI 表面中保持 Roobert PRO 字体

### 不做
- 不在标准 CTA 或大面积背景上使用 `{colors.brand-yellow}`
- 不引入除黄色和品牌柔和色之外的其他强调色
- 不对按钮圆角进行软化；胶囊形是品牌标志性设计
- 不将首屏行距减少至低于 1.05
- 不在平铺文档卡片上使用重阴影；仅在白板 mockup 上保留层级效果
- 不使用库存照片——展示真实的产板 UI

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点
| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端（小屏） | < 480px | 单列布局。首屏内容缩放至 36px。胶囊导航折叠为汉堡菜单。价格层级堆叠 1-up。 |
| 移动端（大屏） | 480 – 767px | 特色卡片 2-up。首屏内容缩放至 48px。 |
| 平板 | 768 – 1023px | 2列特性网格。胶囊式标签导航返回。|
| 台式机 | 1024 – 1279px | 4级定价卡片行。客户故事网格 2列以上。首屏主视觉位于 64px。|
| 宽屏台式机 | ≥ 1280px | 全屏主视觉展示，80px 主视觉显示。|

### 触摸目标
- 胶囊形按钮的高度为 40–44px，达到 WCAG AAA 的最低标准
- 圆形图标按钮：36×36px 桌面端 → 44×44px 移动端
- 表单输入框的高度为 44px
- 过滤下拉菜单的高度为 ~36px，在移动端提升至 44px

### 压缩策略
- **促销横幅** 保持全宽；在 < 480px 时截断
- **顶部导航** 在低于 1024px 时收起为汉堡菜单
- **首屏带状区域**：2列首屏在 < 1024px 时坍缩为堆叠布局
- **定价对比**：4列层级 → 2列平板 → 1列移动端；对比表格变为横向滚动
- **客户故事网格**：2列 → 1列在 < 768px 时切换
- **首屏字体**：80px → 60px 平板 → 48px 移动大屏 → 36px 移动小屏
- **页脚**：6列桌面 → 3列平板 → 2列移动端 → 小屏移动端切换为折叠面板

### 图片行为
- 白板草图保持长宽比；折叠部分懒加载
- 客户故事摄影采用 16:9 比例，并实现满屏扩展
- 标志墙以一致的 100px 高度呈现文字标志

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件
2. 直接引用组件名称和令牌
3. 编辑后运行 `npx @google/design.md lint DESIGN.md`
4. 新增变体作为独立的 `components:` 条目
5. 正文默认使用 `{typography.body-md}`，强调内容使用 `{typography.subtitle}`
6. 将 `{colors.brand-yellow}` 限制在标志文字、促销横幅和黄色标签芯片中
7. 按钮始终为胶囊形（`{rounded.full}`）
8. 展示产品时，使用真实的 Miro-板 mockup，并带有便签标签的颜色色调

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- 深色模式的特定令牌值未展示
- 动画/过渡时长未提取；建议使用 150–200ms ease
- 表单验证成功状态除默认外未明确捕获
- 实际白板产品内部的便签颜色色调比营销展示中捕捉到的更丰富

## 设计词元原值

```yaml
---
version: alpha
name: Miro-design-analysis
description: Miro presents itself as the AI-powered visual workspace through a confident, almost playful brand voice — anchored by its signature canary yellow ({colors.brand-yellow}) wordmark over white canvas, broken open by colorful pastel feature tints (rose, teal, coral, orange, mint) that echo the actual sticky-note color palette used on the live whiteboard. Black-pill primary buttons dominate marketing, real Miro-board mockups serve as feature illustrations, and a 4-tier pricing grid leads into a dense comparison table. Roobert PRO carries display headlines; the system supports homepage, pricing, AI Workflows product page, agile vertical, and customer stories surfaces.

colors:
  primary: "#1c1c1e"
  on-primary: "#ffffff"
  brand-yellow: "#ffd02f"
  brand-yellow-deep: "#fcb900"
  yellow-light: "#fff4c4"
  yellow-dark: "#746019"
  brand-blue: "#4262ff"
  blue-450: "#5b76fe"
  blue-pressed: "#2a41b6"
  brand-coral: "#ff9999"
  coral-light: "#ffc6c6"
  coral-dark: "#600000"
  brand-rose: "#ffd8f4"
  rose-light: "#fde0f0"
  brand-pink: "#fde0f0"
  brand-teal: "#0fbcb0"
  teal-light: "#c3faf5"
  moss-dark: "#187574"
  brand-orange-light: "#ffe6cd"
  brand-red: "#fbd4d4"
  brand-red-dark: "#e3c5c5"
  success-accent: "#00b473"
  canvas: "#ffffff"
  surface: "#f7f8fa"
  surface-soft: "#fafbfc"
  surface-yellow: "#fff8e0"
  surface-pricing-featured: "#f5f3ff"
  hairline: "#e0e2e8"
  hairline-soft: "#eef0f3"
  hairline-strong: "#c7cad5"
  ink-deep: "#050038"
  ink: "#1c1c1e"
  charcoal: "#2c2c34"
  slate: "#555a6a"
  steel: "#6b6f7e"
  stone: "#8e91a0"
  muted: "#a5a8b5"
  on-dark: "#ffffff"
  on-dark-muted: "#a5a8b5"
  footer-bg: "#1c1c1e"

typography:
  hero-display:
    fontFamily: Roobert PRO
    fontSize: 80px
    fontWeight: 500
    lineHeight: 1.05
    letterSpacing: -2px
  display-lg:
    fontFamily: Roobert PRO
    fontSize: 60px
    fontWeight: 500
    lineHeight: 1.10
    letterSpacing: -1.5px
  heading-1:
    fontFamily: Roobert PRO
    fontSize: 48px
    fontWeight: 500
    lineHeight: 1.15
    letterSpacing: -1px
  heading-2:
    fontFamily: Roobert PRO
    fontSize: 36px
    fontWeight: 500
    lineHeight: 1.20
    letterSpacing: -0.5px
  heading-3:
    fontFamily: Roobert PRO
    fontSize: 28px
    fontWeight: 500
    lineHeight: 1.25
  heading-4:
    fontFamily: Roobert PRO
    fontSize: 22px
    fontWeight: 500
    lineHeight: 1.30
  heading-5:
    fontFamily: Roobert PRO
    fontSize: 18px
    fontWeight: 500
    lineHeight: 1.40
  subtitle:
    fontFamily: Roobert PRO
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.50
  body-md:
    fontFamily: Roobert PRO
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.50
  body-md-medium:
    fontFamily: Roobert PRO
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.50
  body-sm:
    fontFamily: Roobert PRO
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.50
  body-sm-medium:
    fontFamily: Roobert PRO
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.50
  caption:
    fontFamily: Roobert PRO
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.40
  caption-bold:
    fontFamily: Roobert PRO
    fontSize: 13px
    fontWeight: 600
    lineHeight: 1.40
  micro:
    fontFamily: Roobert PRO
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.40
  micro-uppercase:
    fontFamily: Roobert PRO
    fontSize: 11px
    fontWeight: 600
    lineHeight: 1.40
    letterSpacing: 0.5px
  button-md:
    fontFamily: Roobert PRO
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.30
  stat-display:
    fontFamily: Roobert PRO
    fontSize: 64px
    fontWeight: 500
    lineHeight: 1.10
    letterSpacing: -1.5px

rounded:
  xs: 4px
  sm: 6px
  md: 8px
  lg: 12px
  xl: 16px
  xxl: 20px
  xxxl: 28px
  feature: 32px
  full: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 20px
  xl: 24px
  xxl: 32px
  xxxl: 40px
  section-sm: 48px
  section: 64px
  section-lg: 96px
  hero: 120px

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "12px 24px"
  button-primary-pressed:
    backgroundColor: "{colors.charcoal}"
    textColor: "{colors.on-primary}"
  button-primary-disabled:
    backgroundColor: "{colors.hairline}"
    textColor: "{colors.muted}"
  button-yellow:
    backgroundColor: "{colors.brand-yellow}"
    textColor: "{colors.primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "12px 24px"
  button-blue:
    backgroundColor: "{colors.brand-blue}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "12px 24px"
  button-secondary:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "12px 24px"
    border: "1px solid {colors.hairline-strong}"
  button-on-dark:
    backgroundColor: "{colors.on-dark}"
    textColor: "{colors.primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "12px 24px"
  button-ghost:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: "8px 12px"
  button-link:
    backgroundColor: "transparent"
    textColor: "{colors.brand-blue}"
    typography: "{typography.body-sm-medium}"
    padding: "0"
  button-icon-circular:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    size: 36px
    border: "1px solid {colors.hairline}"
  card-base:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xl}"
    border: "1px solid {colors.hairline-soft}"
  card-feature:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xxxl}"
    padding: "{spacing.xxl}"
    border: "1px solid {colors.hairline-soft}"
  card-feature-yellow:
    backgroundColor: "{colors.brand-yellow}"
    textColor: "{colors.primary}"
    rounded: "{rounded.xxxl}"
    padding: "{spacing.xxl}"
  card-feature-coral:
    backgroundColor: "{colors.coral-light}"
    textColor: "{colors.primary}"
    rounded: "{rounded.xxxl}"
    padding: "{spacing.xxl}"
  card-feature-teal:
    backgroundColor: "{colors.teal-light}"
    textColor: "{colors.primary}"
    rounded: "{rounded.xxxl}"
    padding: "{spacing.xxl}"
  card-feature-rose:
    backgroundColor: "{colors.rose-light}"
    textColor: "{colors.primary}"
    rounded: "{rounded.xxxl}"
    padding: "{spacing.xxl}"
  card-customer-story:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xxxl}"
    padding: "0"
    border: "1px solid {colors.hairline-soft}"
  card-stat:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.stat-display}"
    padding: "{spacing.lg}"
  pricing-card:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xxl}"
    border: "1px solid {colors.hairline}"
  pricing-card-featured:
    backgroundColor: "{colors.surface-pricing-featured}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xxl}"
    border: "2px solid {colors.brand-blue}"
  pricing-card-enterprise:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xxl}"
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm} {spacing.md}"
    border: "1px solid {colors.hairline-strong}"
    height: 44px
  text-input-focused:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    border: "2px solid {colors.brand-blue}"
  search-pill:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.steel}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
    padding: "{spacing.xs} {spacing.md}"
    height: 40px
    border: "1px solid {colors.hairline}"
  filter-dropdown:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm-medium}"
    rounded: "{rounded.full}"
    padding: "{spacing.xs} {spacing.md}"
    border: "1px solid {colors.hairline-strong}"
  pill-tab:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.steel}"
    typography: "{typography.body-sm-medium}"
    rounded: "{rounded.full}"
    padding: "{spacing.xs} {spacing.md}"
    border: "1px solid {colors.hairline}"
  pill-tab-active:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.full}"
    border: "1px solid {colors.primary}"
  toggle-monthly-yearly:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.full}"
    padding: "4px"
  badge-promo:
    backgroundColor: "{colors.brand-yellow}"
    textColor: "{colors.primary}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  badge-tag-yellow:
    backgroundColor: "{colors.surface-yellow}"
    textColor: "{colors.yellow-dark}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  badge-tag-purple:
    backgroundColor: "{colors.surface-pricing-featured}"
    textColor: "{colors.brand-blue}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  badge-tag-coral:
    backgroundColor: "{colors.coral-light}"
    textColor: "{colors.coral-dark}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  badge-success:
    backgroundColor: "{colors.success-accent}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  badge-discount:
    backgroundColor: "{colors.brand-yellow}"
    textColor: "{colors.primary}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.sm}"
    padding: "2px 6px"
  promo-banner:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-sm-medium}"
    padding: "{spacing.sm} {spacing.md}"
  comparison-table:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
    border: "1px solid {colors.hairline}"
  comparison-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    padding: "{spacing.md} {spacing.lg}"
    border: "0 0 1px {colors.hairline-soft} solid"
  template-card:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xl}"
    padding: "{spacing.md}"
    border: "1px solid {colors.hairline}"
  whiteboard-mockup:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xl}"
    padding: "0"
    border: "1px solid {colors.hairline-soft}"
    shadow: "rgba(5, 0, 56, 0.08) 0px 12px 32px -4px"
  faq-accordion-item:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
    border: "0 0 1px {colors.hairline} solid"
  logo-wall-item:
    backgroundColor: "transparent"
    textColor: "{colors.steel}"
    typography: "{typography.body-md-medium}"
    padding: "{spacing.lg}"
  hero-band-marketing:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.hero-display}"
    rounded: "0"
    padding: "{spacing.hero}"
  cta-banner-dark:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.feature}"
    padding: "{spacing.section}"
  industry-tile:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xl}"
    border: "1px solid {colors.hairline-soft}"
  capterra-badge:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm} {spacing.md}"
    border: "1px solid {colors.hairline}"
  footer-region:
    backgroundColor: "{colors.footer-bg}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm}"
    padding: "{spacing.section} {spacing.xxl}"
  footer-link:
    backgroundColor: "transparent"
    textColor: "{colors.on-dark-muted}"
    typography: "{typography.body-sm}"
    padding: "{spacing.xxs} 0"
  app-store-badge:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm} {spacing.md}"
---
```
