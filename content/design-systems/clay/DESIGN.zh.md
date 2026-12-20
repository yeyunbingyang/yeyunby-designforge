# Clay · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　奶油底色和柔软的几何图形弱化工具感。公司名称与状态分层，让补全结果容易识别。

Clay.com 是 GTM-数据类 B2B SaaS 产品中最具趣味性的界面。整体氛围是 **奶油调白底**（`{colors.canvas}` — #fffaf0），搭配深藏蓝墨色文字和 **3D 渲染的黏土动画插图**（山脉、吉祥物角色、桃色/赭石色/薰衣草色风景），构成品牌的核心张力。相较大多数数据平台品牌以网格与渐变营造冷静感，Clay 坚决采用手绘风格的 3D 插画和高饱和度单色功能卡片。

字体使用 **Plain Black**（或替换为 Inter 字重 500-600）—— 一种专为超大尺寸（72px 首屏主视觉）设计的圆角显示字体，具有负字距。正文部分使用标准字重的 Inter 字体。显示字重保持在 500，绝不加粗——字体的圆润特性赋予其温暖感，无需依赖字重增强。

组件电压来自 **饱和单色特征卡片**，采用 6 种颜色调色板：亮粉、深青、薰衣草紫、桃色、赭石色和奶油色卡片。每张卡片以小规模展示产品 UI 片段——Claygent 代理运行、序列器流程、CRM 数据增强输出。彩色卡片是每个长滚动页面的主视觉元素。

**关键特性：**
- 带奶油色调的白色画布（`{colors.canvas}` — #fffaf0）。这种暖色调使 Clay 与冷灰色的竞争对手网站形成区别。
- 深海军蓝/黑色主操作按钮（`{colors.primary}` — #0a0a0a）。按钮圆角为 `{rounded.md}`（12px）—— 现代友好的设计，但不采用胶囊形。
- 6 种饱和特征卡片配色：`{colors.brand-pink}`、`{colors.brand-teal}`、`{colors.brand-lavender}`、`{colors.brand-peach}`、`{colors.brand-ochre}`、`{colors.surface-card}`（奶油色）。
- 3D 的 Claymation 动画插图（山脉、人物、抽象形状）作为全屏主视觉元素——品牌最具识别度的视觉元素。
- 自定义圆角的纯黑色显示字体，字重 500，字间距 -1 到 -2.5px，适用于显示尺寸。
- 圆角较为宽松：按钮和输入框为 `{rounded.md}`（12px），内容卡片为 `{rounded.lg}`（16px），功能卡片为 `{rounded.xl}`（24px）。更大的圆角与圆润显示字体的特征相匹配。
- 将产品 UI 组件以小规模嵌入彩色卡片中 —— 包括代理运行日志、序列化流程、数据增强结果。
- 主要区块之间的节律间距为 `{spacing.section}`（96px）。
- 底部为奶油色调（`{colors.surface-soft}`）—— Clay 不使用深色底部。即使结尾区块也保持温暖的浅色。

## 配色

> **中文导读**　先看主色 `#0a0a0a`，再对照以下色值在背景、文字和操作中的分工。`primary`（#0a0a0a）、`primary-active`（#1f1f1f）、`primary-disabled`（#e5e5e5）、`ink`（#0a0a0a）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#0a0a0a` | `主要操作` |
| `primary-active` | `#1f1f1f` | `主要操作` |
| `primary-disabled` | `#e5e5e5` | `主要操作` |
| `ink` | `#0a0a0a` | `文字与图形` |
| `body` | `#3a3a3a` | `正文` |
| `body-strong` | `#1a1a1a` | `正文` |
| `muted` | `#6a6a6a` | `次要信息` |
| `muted-soft` | `#9a9a9a` | `次要信息` |
| `hairline` | `#e5e5e5` | `细边线` |
| `hairline-soft` | `#f0f0f0` | `细边线` |
| `canvas` | `#fffaf0` | `画布` |
| `surface-soft` | `#faf5e8` | `界面表面` |
| `surface-card` | `#f5f0e0` | `界面表面` |
| `surface-strong` | `#ebe6d6` | `界面表面` |
| `surface-dark` | `#0a1a1a` | `界面表面` |
| `surface-dark-elevated` | `#1a2a2a` | `界面表面` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-dark-soft` | `#a0a0a0` | `对应背景上的前景色` |
| `brand-pink` | `#ff4d8b` | `品牌色` |
| `brand-teal` | `#1a3a3a` | `品牌色` |
| `brand-lavender` | `#b8a4ed` | `品牌色` |
| `brand-peach` | `#ffb084` | `品牌色` |
| `brand-ochre` | `#e8b94a` | `品牌色` |
| `brand-mint` | `#a4d4c5` | `品牌色` |
| `brand-coral` | `#ff6b5a` | `品牌色` |
| `success` | `#22c55e` | `成功` |
| `warning` | `#f59e0b` | `警告` |
| `error` | `#ef4444` | `错误` |

### 品牌与强调色
- **主要色**（`{colors.primary}` — #0a0a0a）：所有主要 CTA 按钮、h1/h2 文字类型。接近黑色，略带暖意。
- **品牌粉红**（`{colors.brand-pink}` — #ff4d8b）：热粉色功能卡片背景。用于序列化/外发功能页面。
- **品牌青绿**（`{colors.brand-teal}` — #1a3a3a）：深青绿色功能卡片。通常为突出的定价层级。
- **品牌薰衣草**（`{colors.brand-lavender}` — #b8a4ed）：柔和的薰衣草色功能卡片。
- **品牌桃色**（`{colors.brand-peach}` — #ffb084）：温暖的桃色功能卡片。
- **品牌赭石**（`{colors.brand-ochre}` — #e8b94a）：芥末色/赭石色功能卡片及插图点缀。
- **品牌薄荷**（`{colors.brand-mint}` — #a4d4c5）：薄荷色用于插图和小徽章点缀。
- **品牌珊瑚** (`{colors.brand-coral}` — #ff6b5a): 珊瑚色强调色，用于高亮。

### 界面底色
- **画布** (`{colors.canvas}` — #fffaf0): 默认页面底色。带奶油色调的白色。
- **底色柔和** (`{colors.surface-soft}` — #faf5e8): 页脚和CTA区域背景。
- **卡片底色** (`{colors.surface-card}` — #f5f0e0): 奶油色特性卡片、评价卡片。
- **底色强烈** (`{colors.surface-strong}` — #ebe6d6): 更浓郁的奶油色，用于强调区域。
- **深色底色** (`{colors.surface-dark}` — #0a1a1a): 带深青色调的近黑色，偶尔用于深色卡片（罕见）。
- **深色提升** (`{colors.surface-dark-elevated}` — #1a2a2a): 提升层级的深色卡片。
- **极细线**（`{colors.hairline}` — #e5e5e5）：1px 用于卡片和输入框的边框。

### 文字
- **墨色** (`{colors.ink}` — #0a0a0a): 标题和主要正文。
- **正文强烈** (`{colors.body-strong}` — #1a1a1a): 强调正文，首段段落。
- **正文** (`{colors.body}` — #3a3a3a): 默认的连续文本。
- **弱化色** (`{colors.muted}` — #6a6a6a): 副标题、面包屑导航、页脚正文。
- **弱化柔和** (`{colors.muted-soft}` — #9a9a9a): 标注、小字说明。
- **在主色 / 在深色上** (`{colors.on-primary}` — #ffffff): 主按钮和深色特性卡片上的文字（青色）。

### 语义色
- **成功状态** (`{colors.success}` — #22c55e): 成功状态。
- **警告** (`{colors.warning}` — #f59e0b): 警告提示。
- **错误状态** (`{colors.error}` — #ef4444): 表单验证错误。

## 字体排版

> **中文导读**　标题样张使用 `Plain Black, Inter, sans-serif`，字号 `72px`，字重 `500`，行高 `1`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `Plain Black, Inter, sans-serif` | `72px` | `500` | `1` | `-2.5px` |
| `display-lg` | `Plain Black, Inter, sans-serif` | `56px` | `500` | `1.05` | `-2px` |
| `display-md` | `Plain Black, Inter, sans-serif` | `40px` | `500` | `1.1` | `-1px` |
| `display-sm` | `Plain Black, Inter, sans-serif` | `32px` | `500` | `1.15` | `-0.5px` |
| `title-lg` | `Inter, sans-serif` | `24px` | `600` | `1.3` | `-0.3px` |
| `title-md` | `Inter, sans-serif` | `18px` | `600` | `1.4` | `0` |
| `title-sm` | `Inter, sans-serif` | `16px` | `600` | `1.4` | `0` |
| `body-md` | `Inter, sans-serif` | `16px` | `400` | `1.55` | `0` |
| `body-sm` | `Inter, sans-serif` | `14px` | `400` | `1.55` | `0` |
| `caption` | `Inter, sans-serif` | `13px` | `500` | `1.4` | `0` |
| `caption-uppercase` | `Inter, sans-serif` | `12px` | `600` | `1.4` | `1.5px` |
| `button` | `Inter, sans-serif` | `14px` | `600` | `1` | `0` |
| `nav-link` | `Inter, sans-serif` | `14px` | `500` | `1.4` | `0` |

### 字体族
系统在标题中使用 **Plain Black**（一款定制的圆角显示字体），正文、导航和 UI 中使用 **Inter**。重量为 500 的 Plain Black 配合负字距处理所有显示标题；Inter 负责其余内容。备用字体堆栈在 `Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif` 处进行 fallback。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 72px | 500 | 1.0 | -2.5px | 首页 h1（“用独特数据进入市场”）—— Plain Black |
| `{typography.display-lg}` | 56px | 500 | 1.05 | -2px | 小节标题 — Plain Black |
| `{typography.display-md}` | 40px | 500 | 1.1 | -1px | 子小节标题、产品名称 |
| `{typography.display-sm}` | 32px | 500 | 1.15 | -0.5px | CTA 区域标题、功能卡片标题 |
| `{typography.title-lg}` | 24px | 600 | 1.3 | -0.3px | 价格计划名称、较大功能标题 |
| `{typography.title-md}` | 18px | 600 | 1.4 | 0 | 卡片标题、引言段落 |
| `{typography.title-sm}` | 16px | 600 | 1.4 | 0 | 小型卡片标题，列表标签 |
| `{typography.body-md}` | 16px | 400 | 1.55 | 0 | 默认运行文本 |
| `{typography.body-sm}` | 14px | 400 | 1.55 | 0 | 尾部正文，细小字脚注 |
| `{typography.caption}` | 13px | 500 | 1.4 | 0 | 标签文字，图注 |
| `{typography.caption-uppercase}` | 12px | 600 | 1.4 | 1.5px | 小节标签、"FEATURED" 标签 |
| `{typography.button}` | 14px | 600 | 1.0 | 0 | 普通按钮标签 |
| `{typography.nav-link}` | 14px | 500 | 1.4 | 0 | 顶部导航菜单项 |

### 排版原则
重量为 500 的 Plain Black 加负字距是品牌语调。转为重量 700 会显得夸张；该字体的圆润造型增添了温暖感，而更粗的字重则会使其失去这种温度。

首屏主视觉的正文与显示内容划分是功能性的：纯黑用于纯黑时刻（标题），Inter 用于其余所有内容（正文、UI、按钮）。混合使用属于系统违规。

### 关于字体替代方案
如果纯黑不可用，**Inter** 字重 500，字距 -0.05em 是可使用的近似方案。**Söhne Breit** 字重 Buch 是已授权的替代方案。**Recoleta** 字重 500 具有相似的圆润显示温暖感。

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
- **基线单位：** 4px。
- **令牌：** `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 24px · `{spacing.xl}` 32px · `{spacing.xxl}` 48px · `{spacing.section}` 96px。
- **板块内边距：** `{spacing.section}` (96px) 用于主要编辑板块之间。
- **卡片内部边距：** `{spacing.xl}` (32px) 用于特色卡片和定价层级；`{spacing.lg}` (24px) 用于评价和产品示意图卡片。

### 网格与容器
- **最大内容宽度：** 约 1280px，居中对齐。
- **编辑正文：** 单列 12 网格；首屏常采用 7/5 分栏（标题左，插图右）。
- **特性卡片网格：** 桌面端 3 列以上，平板端 2 列以上，移动端 1 列以上。
- **定价网格：** 桌面端为 3-4，移动端为 1 及以上。

### 空白空间设计哲学
Clay 在大圆润显示标题和饱和特征卡片周围使用充足的留白。奶油底色 + 色彩卡片 + 3D 插图营造出活泼的温暖感，这是其他数据平台网站所缺乏的。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 平面 | 无阴影，无边框 | 正文区域、顶部导航、首屏 |
| 软细线 | 1px `{colors.hairline}` 边框 | 输入框、小型内容卡片 |
| 饱和卡片 | 品牌粉/青/薰衣草/桃/赭石填充 — 无阴影 | 特性卡片 |
| 奶油色卡片 | `{colors.surface-card}` 背景 — 无阴影 | 用户评价、次要卡片 |
| 轻微投影阴影 | 低透明度的浅阴影 | 悬停提升状态（罕见） |

系统不使用厚重阴影。深度来源于奶油底色与明亮特性卡片之间的饱和色对比。

### 装饰性深度
- **3D 动画插画** — 山脉、人物、吉祥物采用手工绘制的 3D 风格呈现。品牌最具识别度的深度元素。并非图标 — 这些是插画资产。
- **吉祥物角色** 以内联图示形式出现在功能卡片和主操作按钮中。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（6px）、`sm`（8px）、`md`（12px）、`lg`（16px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `6px` |
| `sm` | `8px` |
| `md` | `12px` |
| `lg` | `16px` |
| `xl` | `24px` |
| `pill` | `9999px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 6px | 小徽章、下拉菜单项 |
| `{rounded.sm}` | 8px | 小按钮、细边线装饰 |
| `{rounded.md}` | 12px | 标准主操作按钮、文本输入框 |
| `{rounded.lg}` | 16px | 内容卡片、用户评价卡片、定价层级 |
| `{rounded.xl}` | 24px | 特性卡片（饱和的品牌色卡片） |
| `{rounded.pill}` | 9999px | 分类标签、徽章胶囊形按钮 |
| `{rounded.full}` | 9999px / 50% | 头像、图标按钮 |

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“补全线索并分组”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 12px 20px · 高度 44px` |
| `button-primary-active` | `背景色 {colors.primary-active} · 文字色 {colors.on-primary} · 圆角 {rounded.md}` |
| `button-primary-disabled` | `背景色 {colors.primary-disabled} · 文字色 {colors.muted} · 圆角 {rounded.md}` |
| `button-secondary` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 12px 20px · 高度 44px` |
| `button-on-color` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.md} · 内边距 12px 20px · 高度 44px` |
| `button-text-link` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button}` |
| `text-link` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.body-md}` |
| `top-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.nav-link} · 高度 64px` |
| `hero-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-xl} · 内边距 96px` |
| `hero-illustration-card` | `背景色 {colors.surface-soft} · 文字色 {colors.ink} · 圆角 {rounded.xl}` |
| `feature-card-pink` | `背景色 {colors.brand-pink} · 文字色 {colors.on-primary} · 排版 {typography.title-md} · 圆角 {rounded.xl} · 内边距 32px` |
| `feature-card-teal` | `背景色 {colors.brand-teal} · 文字色 {colors.on-dark} · 排版 {typography.title-md} · 圆角 {rounded.xl} · 内边距 32px` |
| `feature-card-lavender` | `背景色 {colors.brand-lavender} · 文字色 {colors.ink} · 排版 {typography.title-md} · 圆角 {rounded.xl} · 内边距 32px` |
| `feature-card-peach` | `背景色 {colors.brand-peach} · 文字色 {colors.ink} · 排版 {typography.title-md} · 圆角 {rounded.xl} · 内边距 32px` |
| `feature-card-ochre` | `背景色 {colors.brand-ochre} · 文字色 {colors.ink} · 排版 {typography.title-md} · 圆角 {rounded.xl} · 内边距 32px` |
| `feature-card-cream` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.title-md} · 圆角 {rounded.xl} · 内边距 32px` |
| `product-mockup-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.title-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `testimonial-card` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `pricing-tier-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.title-lg} · 圆角 {rounded.lg} · 内边距 32px` |
| `pricing-tier-card-featured` | `背景色 {colors.brand-teal} · 文字色 {colors.on-dark} · 排版 {typography.title-lg} · 圆角 {rounded.lg} · 内边距 32px` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 12px 16px · 高度 44px` |
| `text-input-focused` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.md}` |
| `category-tab` | `背景色 transparent · 文字色 {colors.muted} · 排版 {typography.nav-link} · 圆角 {rounded.pill} · 内边距 8px 16px` |
| `category-tab-active` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.nav-link} · 圆角 {rounded.pill}` |
| `badge-pill` | `背景色 {colors.surface-card} · 文字色 {colors.ink} · 排版 {typography.caption} · 圆角 {rounded.pill} · 内边距 4px 12px` |
| `expert-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.title-md} · 圆角 {rounded.lg} · 内边距 24px` |
| `cta-band-illustrated` | `背景色 {colors.surface-soft} · 文字色 {colors.ink} · 排版 {typography.display-md} · 圆角 {rounded.xl} · 内边距 80px` |
| `footer` | `背景色 {colors.surface-soft} · 文字色 {colors.body} · 排版 {typography.body-sm} · 内边距 80px` |

### 顶部导航

**`top-nav`** — 浅奶油色导航栏固定在顶部。64px 高，`{colors.canvas}` 背景。左侧包含 Clay 标志和文字标识，中间为水平主菜单（产品、解决方案、资源、定价、客户），右侧为“登录”+“免费试用”`{component.button-primary}`。菜单项使用 `{typography.nav-link}`（Inter 14px / 500）。

### 按钮

**`button-primary`** — 背景 `{colors.primary}`（近黑色），文字 `{colors.on-primary}`（白色），字体 `{typography.button}`（Inter 14px / 600），内边距 12px × 20px，高度 44px，圆角 `{rounded.md}`（12px）。

**`button-secondary`** — 浅奶油色按钮，带有细线边框。背景 `{colors.canvas}`，文字 `{colors.ink}`，1px 细线边框。

**`button-on-color`** — 白色按钮，用于在饱和品牌色特征卡片上使用。形状与主按钮相同但反向（白色背景，黑色文字）。

**`button-text-link`** — 行内文本按钮，无背景。用于“登录”及行内链接型 CTA。

**`text-link`** — 行内正文链接使用 `{colors.ink}`，带下划线。

### 卡片与容器

**`hero-band`** — 浅奶油色画布首屏，7-5 网格布局：左侧为 h1 + 副标题 + 按钮行，右侧为 3D claymation 图像。垂直内边距 `{spacing.section}`（96px）。

**`hero-illustration-card`** — 右侧的展示物包含 3D claymation 图像（山脉、吉祥物角色、抽象形状）。背景 `{colors.surface-soft}`，圆角 `{rounded.xl}`（24px）。该图像即为展示物本身。

**`feature-card-pink`** / **`feature-card-teal`** / **`feature-card-lavender`** / **`feature-card-peach`** / **`feature-card-ochre`** — 饱和单色特征卡片。背景根据变体不同而变化；圆角 `{rounded.xl}` (24px)；内边距 `{spacing.xl}` (32px)。每张卡片包含一个 h3 字体为 `{typography.title-md}` 的标题、正文描述，以及产品 UI 片段或吉祥物插图。在粉红色和青色卡片上文字颜色切换为 `{colors.on-dark}`（白色），在薰衣草紫/桃色/赭石色卡片上切换为 `{colors.ink}`（深色）（较浅的饱和度具有足够的对比度以支持深色文字）。

**`feature-card-cream`** — `{colors.surface-card}` 上的低调特征卡片变体。用于强调较弱的特性，无需饱和色。

**`product-mockup-card`** — 展示实际 Clay 产品 UI 的卡片（Claygent 代理运行、序列化流程、CRM 数据增强表格）。背景 `{colors.canvas}`，带有细线边框，圆角 `{rounded.lg}`，内边距 `{spacing.lg}` (24px)。

**`testimonial-card`** — 客户评价卡片。背景 `{colors.surface-card}`（米色），圆角 `{rounded.lg}`，内边距 `{spacing.lg}` (24px)。第一行包含头像 + 姓名 + 职位；下方为以 `{typography.body-md}` 字体呈现的评价。

**`pricing-tier-card`** — 标准层级卡片。背景 `{colors.canvas}`，带有细线边框，圆角 `{rounded.lg}`，内边距 `{spacing.xl}` (32px)。

**`pricing-tier-card-featured`** — 特色层级变为 `{colors.brand-teal}`（深青绿色）。青色背景即为特色信号。

**`expert-card`** — 用于 /experts 页面。背景 `{colors.canvas}`，带有细线，圆角 `{rounded.lg}`，内边距 `{spacing.lg}`。顶部包含头像、专家姓名、专业领域以及“预约会话”链接。

### 输入与表单

**`text-input`** — 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-md}`，圆角 `{rounded.md}`（12px），内边距 12px × 16px，高度 44px。1px 细线边框。

**`text-input-focused`** — 边框加粗至墨色以突出强调。

### 选项卡 / 标签

**`category-tab`** + **`category-tab-active`** — 子导航中的胶囊形选项卡。非激活状态：透明 + 淡化文字。激活状态：奶油色卡片背景 + 墨色文字。内边距 8px × 16px。

**`badge-pill`** — 小型奶油填充的胶囊标签，位于 `{typography.caption}`（13px / 500），圆角 `{rounded.pill}`。

### CTA / 页脚

**`cta-band-illustrated`** — 位于页脚之前的“将你的成长想法变为现实”横幅。背景 `{colors.surface-soft}`，圆角 `{rounded.xl}`，内边距 80px。包含一个 `{typography.display-md}` 字体的 h2、副文本以及一个 `{component.button-primary}` —— 通常搭配一个 3D 的吉祥物或场景插图。

**`footer`** — 带奶油色调的页脚（不同于大多数 SaaS 网站的深海军蓝）。背景 `{colors.surface-soft}`，文字 `{colors.body}`。4 列链接列表。垂直内边距 80px。通常在最底部包含一种地平线风格的 3D 山景插图 —— Clay 的标志性页脚山景。

## 设计建议与禁忌

> **中文导读**　应用到工具导览时，保持“奶油底黏土插画风”的视觉层次。用于高频交易前，先复核信息密度与主操作的可见性。

### 做
- 每个页面均锚定在奶油色画布上（`{colors.canvas}` — #fffaf0）。暖色调使 Clay 与冷灰色的数据类网站区分开来。
- 使用 3D 动画泥塑插画作为首屏视觉元素。手工打造的 3D 角色与山脉就是品牌本身。
- 在页面上循环展示饱和度高的功能卡片——粉红 → 青色 → 紫罗兰 → 桃色 → 橄榄色 → 米色。连续两次使用相同颜色会显得节奏失衡。
- 所有展示标题均使用 Plain Black 字重 500，并添加负字间距。
- 在饱和度高的功能卡片中展示产品界面片段。品牌的能量源自产品，而非抽象概念。
- 使用米色页脚（而非深色）。泥塑设计刻意以温暖的米色收尾页面，而非标准的深色页脚 SaaS 模板。
- 每个模块均以 `{spacing.section}`（96px）的垂直节奏为基准对齐。

### 不做
- 不使用冷灰色作为背景。米色调是不可更改的。
- 不使用第 7 种品牌色卡片。6 色调的饱和度已足够。
- 不将展示字重加粗超过 500。Plain Black 在 700 字重下显得过于张扬。
- 不连续两次使用相同的品牌色卡片。
- 不用扁平矢量艺术替代泥塑插画。手工打造的 3D 角色就是品牌的声音。
- 不使用深色页脚。米色页脚是系统整体温暖节奏的一部分。
- 不在系统已编码的范围内添加悬停状态样式。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 768px | 汉堡菜单导航；首屏 h1 72→36px；首屏插图卡片位于下方；特性网格 1及以上显示；定价 1及以上显示 |
| 平板端 | 768–1024px | 顶部导航更紧凑；特性卡片 2及以上显示；定价 2及以上显示 |
| 台式机端 | 1024–1440px | 完整顶部导航；3及以上特性卡片显示；3及以上定价层级显示 |
| 宽屏 | > 1440px | 与台式机相同，但留有更多空间；最大内容 1280px |

### 触摸目标
- `{component.button-primary}` 最小尺寸为 44 × 44px（符合 WCAG AAA 标准）。
- `{component.text-input}` 的高度是 44px。

### 压缩策略
- 顶部导航在 < 768px 时折叠为汉堡菜单。
- 首屏 7-5 网格在移动端变为单列。
- 特性卡片网格减少列数，而非缩放。
- 饱和色特性卡片在所有断点处保留其彩色填充。
- 定价层级卡片在 4 → 2 → 1 时折叠。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 每次只聚焦一个组件。参考其 YAML 键名（`{component.feature-card-pink}`, `{component.pricing-tier-card-featured}`）。
2. 为特性选择合适的品牌色卡片：外出/序列化功能用粉色，企业/推荐功能用青色，AI代理产品用薰衣草色，通用 SaaS 用桃色，社区/专家功能用赭石色。
3. 同一组件的变体（`-active`, `-disabled`）作为独立条目存在。
4. 统一使用 `{token.refs}`，不直接写入十六进制色值。
5. 从未记录悬停状态。
6. 标题保持普通黑色 500，负字间距；正文保持 Inter 400。
7. 奶油色主题配色是一套系统规范——不要添加深色页脚。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- 平黑（Plain Black）由 Clay 授权使用，不可作为公开网页字体；Inter 字重 500 配负字距是最近的替代方案。
- 3D claymation 动画插画为委托资产，不属于系统令牌——它们是按页面渲染的。
- 马克西姆角色（在网站中反复出现的命名角色）为插画资产；其具体血缘关系和命名规范未在令牌中正式化。
- 动画与过渡时长（3D 插画滚动错位效果、功能卡片入场动画）不在范围内。
- 超出 `{component.text-input-focused}` 的表单验证状态未被提取。
- 实际 Clay 产品界面（应用内数据表格、公式编辑器、代理构建器）与营销网站共享部分令牌，但增加了许多产品专属组件，这些内容超出范围。

## 设计词元原值

```yaml
---
version: alpha
name: Clay-design-analysis
description: A vibrant claymation-meets-data interface for Clay.com (GTM data-orchestration platform). Anchors on white canvas with dark-navy primary CTAs, custom rounded display type, and saturated single-color feature cards — hot pink, deep teal, lavender, peach, ochre — that punctuate long-scroll explainer pages. Brand voltage comes from 3D-rendered claymation illustrations (mountains, characters, mascots) used as full-bleed hero artifacts and the bright multi-color card surfaces showing product UI fragments.

colors:
  primary: "#0a0a0a"
  primary-active: "#1f1f1f"
  primary-disabled: "#e5e5e5"
  ink: "#0a0a0a"
  body: "#3a3a3a"
  body-strong: "#1a1a1a"
  muted: "#6a6a6a"
  muted-soft: "#9a9a9a"
  hairline: "#e5e5e5"
  hairline-soft: "#f0f0f0"
  canvas: "#fffaf0"
  surface-soft: "#faf5e8"
  surface-card: "#f5f0e0"
  surface-strong: "#ebe6d6"
  surface-dark: "#0a1a1a"
  surface-dark-elevated: "#1a2a2a"
  on-primary: "#ffffff"
  on-dark: "#ffffff"
  on-dark-soft: "#a0a0a0"
  brand-pink: "#ff4d8b"
  brand-teal: "#1a3a3a"
  brand-lavender: "#b8a4ed"
  brand-peach: "#ffb084"
  brand-ochre: "#e8b94a"
  brand-mint: "#a4d4c5"
  brand-coral: "#ff6b5a"
  success: "#22c55e"
  warning: "#f59e0b"
  error: "#ef4444"

typography:
  display-xl:
    fontFamily: "Plain Black, Inter, sans-serif"
    fontSize: 72px
    fontWeight: 500
    lineHeight: 1
    letterSpacing: -2.5px
  display-lg:
    fontFamily: "Plain Black, Inter, sans-serif"
    fontSize: 56px
    fontWeight: 500
    lineHeight: 1.05
    letterSpacing: -2px
  display-md:
    fontFamily: "Plain Black, Inter, sans-serif"
    fontSize: 40px
    fontWeight: 500
    lineHeight: 1.1
    letterSpacing: -1px
  display-sm:
    fontFamily: "Plain Black, Inter, sans-serif"
    fontSize: 32px
    fontWeight: 500
    lineHeight: 1.15
    letterSpacing: -0.5px
  title-lg:
    fontFamily: "Inter, sans-serif"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: -0.3px
  title-md:
    fontFamily: "Inter, sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  title-sm:
    fontFamily: "Inter, sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  body-md:
    fontFamily: "Inter, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: 0
  body-sm:
    fontFamily: "Inter, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: 0
  caption:
    fontFamily: "Inter, sans-serif"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  caption-uppercase:
    fontFamily: "Inter, sans-serif"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 1.5px
  button:
    fontFamily: "Inter, sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1
    letterSpacing: 0
  nav-link:
    fontFamily: "Inter, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0

rounded:
  xs: 6px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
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
    padding: 12px 20px
    height: 44px
  button-primary-active:
    backgroundColor: "{colors.primary-active}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
  button-primary-disabled:
    backgroundColor: "{colors.primary-disabled}"
    textColor: "{colors.muted}"
    rounded: "{rounded.md}"
  button-secondary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 12px 20px
    height: 44px
  button-on-color:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: 12px 20px
    height: 44px
  button-text-link:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.button}"
  text-link:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.nav-link}"
    height: 64px
  hero-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-xl}"
    padding: 96px
  hero-illustration-card:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
  feature-card-pink:
    backgroundColor: "{colors.brand-pink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.title-md}"
    rounded: "{rounded.xl}"
    padding: 32px
  feature-card-teal:
    backgroundColor: "{colors.brand-teal}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-md}"
    rounded: "{rounded.xl}"
    padding: 32px
  feature-card-lavender:
    backgroundColor: "{colors.brand-lavender}"
    textColor: "{colors.ink}"
    typography: "{typography.title-md}"
    rounded: "{rounded.xl}"
    padding: 32px
  feature-card-peach:
    backgroundColor: "{colors.brand-peach}"
    textColor: "{colors.ink}"
    typography: "{typography.title-md}"
    rounded: "{rounded.xl}"
    padding: 32px
  feature-card-ochre:
    backgroundColor: "{colors.brand-ochre}"
    textColor: "{colors.ink}"
    typography: "{typography.title-md}"
    rounded: "{rounded.xl}"
    padding: 32px
  feature-card-cream:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.title-md}"
    rounded: "{rounded.xl}"
    padding: 32px
  product-mockup-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.title-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  testimonial-card:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  pricing-tier-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.title-lg}"
    rounded: "{rounded.lg}"
    padding: 32px
  pricing-tier-card-featured:
    backgroundColor: "{colors.brand-teal}"
    textColor: "{colors.on-dark}"
    typography: "{typography.title-lg}"
    rounded: "{rounded.lg}"
    padding: 32px
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 12px 16px
    height: 44px
  text-input-focused:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
  category-tab:
    backgroundColor: transparent
    textColor: "{colors.muted}"
    typography: "{typography.nav-link}"
    rounded: "{rounded.pill}"
    padding: 8px 16px
  category-tab-active:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.nav-link}"
    rounded: "{rounded.pill}"
  badge-pill:
    backgroundColor: "{colors.surface-card}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    rounded: "{rounded.pill}"
    padding: 4px 12px
  expert-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.title-md}"
    rounded: "{rounded.lg}"
    padding: 24px
  cta-band-illustrated:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.display-md}"
    rounded: "{rounded.xl}"
    padding: 80px
  footer:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
    padding: 80px
---
```
