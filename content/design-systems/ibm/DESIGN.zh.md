# IBM · 设计规范

**中文导读与初译**　按主题对应英文主稿。技术字面量、表格和难以确认的段落保留英文。译文待人工校订。

## 概览

> **中文导读**　直角网格和蓝色操作块构成稳定的企业界面，单元格边缘对齐以承载多列数据。



**中文初译与保留英文 · 待复核**

IBM's marketing system is a faithful application of **Carbon Design System** — IBM's open-source enterprise design system. The dominant surface is `{colors.canvas}` pure white with `{colors.surface-1}` light gray for elevation, charcoal `{colors.ink}` (#161616) for text, and IBM Blue `{colors.primary}` (#0f62fe) as the single brand accent.

The defining choice is **flat geometry**: every CTA, every card, every input, every container uses square corners (`{rounded.none}` 0px) with thin 1px borders. There are no rounded pills, no soft shadows, no atmospheric gradients. The system is engineered, not stylized.

**IBM Plex Sans** carries the entire type hierarchy. Display sizes (76 / 60 / 42px) run at weight **300** — IBM's signature light display treatment that makes 76px feel calmer than competing brands' 700-weight display. Body type sits at weight 400 with `letter-spacing: 0.16px` (a Carbon precision detail) and line-height 1.50. The voice reads as careful, technical, and trustworthy.

The system reaches for color rarely — IBM Blue marks links, primary CTAs, and the rare full-bleed CTA banner. Charcoal carries every other surface that isn't white. The result is enterprise gravitas without the enterprise stiffness: rigorous, light-weighted, and intentionally restrained.

**关键特征 :**
- **碳设计系统** — IBM开销界面框架 碳。按钮是方的,输入是方的, 与下方规则一致,角留在 0px.
- **轻量级显示类型**: 重磅Plex Sans 键 300 资源 42–76px 头条是品牌的打印签名。
- **One accent color**: `{colors.primary}` IBM Blue carries every link, primary CTA, and CTA banner. There is no second brand color.
- White canvas + light gray (`{colors.surface-1}`) + charcoal (`{colors.ink}`) cover 95% of surfaces.
- Footer inverts to charcoal (`{colors.inverse-canvas}` #161616) — the only dark surface above the page break.
- Card hierarchy is carried by 1px hairlines and surface change, never by drop shadow.
- `letter-spacing: 0.16px` 身体上是碳精度细节——小正轨是品牌声音的一部分.
- 页面节奏:公用事业栏 上行导航 = 首屏轻量级头条 = 特征卡网格 = 客户标识 Marquee = 企业特色栏 = 培训部分 = 通讯 / 签入CTA = 暗脚.

## 配色

> **中文导读**　先看主色 `#0f62fe`，再对照以下色值在背景、文字和操作中的分工。`primary`（#0f62fe）、`on-primary`（#ffffff）、`ink`（#161616）、`ink-muted`（#525252）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#0f62fe` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `ink` | `#161616` | `文字与图形` |
| `ink-muted` | `#525252` | `文字与图形` |
| `ink-subtle` | `#8c8c8c` | `文字与图形` |
| `canvas` | `#ffffff` | `画布` |
| `surface-1` | `#f4f4f4` | `界面表面` |
| `surface-2` | `#e0e0e0` | `界面表面` |
| `inverse-canvas` | `#161616` | `反色` |
| `inverse-surface-1` | `#262626` | `反色` |
| `inverse-ink` | `#ffffff` | `反色` |
| `inverse-ink-muted` | `#c6c6c6` | `反色` |
| `hairline` | `#e0e0e0` | `细边线` |
| `hairline-strong` | `#161616` | `细边线` |
| `blue-60` | `#0043ce` | `专用色，参照下文` |
| `blue-80` | `#002d9c` | `专用色，参照下文` |
| `blue-hover` | `#0050e6` | `专用色，参照下文` |
| `semantic-success` | `#24a148` | `语义状态` |
| `semantic-warning` | `#f1c21b` | `语义状态` |
| `semantic-error` | `#da1e28` | `语义状态` |
| `semantic-info` | `#0f62fe` | `语义状态` |

**中文初译与保留英文 · 待复核**

> Source pages: ibm.com (home), /software/ai-productivity, /consulting, /products/cloud-pak-for-aiops, /products/bare-metal-servers, community.ibm.com.

### 品牌色与强调色
- **IBM 蓝色** ({colors.primary}:单品牌强调色 链接 初级CTA CTA旗下背景 焦点环.
- **蓝色 60** ({colors.blue-60}: 内侧链接状态.
- **蓝色 80** ({colors.blue-80}:按下主按钮.
- **Blue Hover** ({colors.blue-hover}): Hover state for primary buttons.

### 界面表面
- **页面底色** ({colors.canvas}: 默认页面背景.
- **Surface 1** ({colors.surface-1}): Light gray (#f4f4f4) — input fields, alternate-row stripes, subtle section bands.
- **界面表面 2** ({colors.surface-2}: 稍暗的灰色( )#e0e0e0)——残田,隔离人员补发.
- **细边线** ({colors.hairline}): 1px 边框上,在卡片,输入,分割符上。
- **发条坚固** ({colors.hairline-strong}): 1px 木炭强调重点投入(Carbon的特征重点处理)。
- **反向画廊** ({colors.inverse-canvas}: 炭类 #161616 -脚踏实地
- **反面表面 1** ({colors.inverse-surface-1}: 一步比反向页面底色轻——页脚柱分机,盘旋页脚项目.

### 文字颜色
- **墨水( 墨水 )** ({colors.ink}:所有头条和强调的体型——木炭 #161616.
- **墨水静音** ({colors.ink-muted}: 二级类型 #525252 — meta,小标题,脚部。
- **Ink Subtle** ({colors.ink-subtle}): Tertiary type at #8c8c8c — disabled, helper text, captions.
- **反向墨水** ({colors.inverse-ink}:木炭上为白色——页脚标题.
- **反向墨水静音** ({colors.inverse-ink-muted}: 木炭上浅灰色——脚部身体.

### 语义色
- **Success Green** ({colors.semantic-success}): Carbon green-50 — success states.
- **警告黄色** ({colors.semantic-warning}:碳黄-30 - 警告状态。
- **Error Red** ({colors.semantic-error}): Carbon red-60 — error states; danger button background.
- **信息蓝** ({colors.semantic-info}:与初等同——信息徽章.

## 字体排版

> **中文导读**　标题样张使用 `IBM Plex Sans`，字号 `76px`，字重 `300`，行高 `1.17`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `IBM Plex Sans` | `76px` | `300` | `1.17` | `-0.5px` |
| `display-lg` | `IBM Plex Sans` | `60px` | `300` | `1.17` | `-0.4px` |
| `display-md` | `IBM Plex Sans` | `42px` | `300` | `1.2` | `0` |
| `headline` | `IBM Plex Sans` | `32px` | `400` | `1.25` | `0` |
| `card-title` | `IBM Plex Sans` | `24px` | `400` | `1.33` | `0` |
| `subhead` | `IBM Plex Sans` | `20px` | `400` | `1.4` | `0` |
| `body-lg` | `IBM Plex Sans` | `18px` | `400` | `1.5` | `0` |
| `body` | `IBM Plex Sans` | `16px` | `400` | `1.5` | `0.16px` |
| `body-sm` | `IBM Plex Sans` | `14px` | `400` | `1.29` | `0.16px` |
| `body-emphasis` | `IBM Plex Sans` | `14px` | `600` | `1.29` | `0.16px` |
| `caption` | `IBM Plex Sans` | `12px` | `400` | `1.33` | `0.32px` |
| `button` | `IBM Plex Sans` | `14px` | `400` | `1.29` | `0.16px` |
| `eyebrow` | `IBM Plex Sans` | `14px` | `400` | `1.29` | `0.16px` |

**中文初译与保留英文 · 待复核**

### 字体族

- **IBM Plex Sans** — IBM开源专有型面( 任何用途都可以免费) 。 几何, 略为人文主义, 专门为企业 UI 设计 。 Fallback : `Helvetica Neue, Arial, sans-serif`.

同一家族携带显示器、身体和字幕——没有显示器+身体对称。 **大小 + 字重** 而不是通过家庭改变. Plex Sans 也是在SIL Open Font License下的自由/开源——使其成为本列表中最简单的自定义面,以替代执行.

### 字号层级

| Token | Size | Weight | Line Height | Letter Spacing | Use |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 76px | 300 | 1.17 | -0.5px | Largest hero headline |
| `{typography.display-lg}` | 60px | 300 | 1.17 | -0.4px | Section opener headlines |
| `{typography.display-md}` | 42px | 300 | 1.20 | 0 | Sub-section headlines, hero card title |
| `{typography.headline}` | 32px | 400 | 1.25 | 0 | Card collection heading, FAQ category |
| `{typography.card-title}` | 24px | 400 | 1.33 | 0 | Feature card title |
| `{typography.subhead}` | 20px | 400 | 1.40 | 0 | Lead body next to display headlines |
| `{typography.body-lg}` | 18px | 400 | 1.50 | 0 | Hero subhead, lead paragraphs |
| `{typography.body}` | 16px | 400 | 1.50 | 0.16px | Default body |
| `{typography.body-sm}` | 14px | 400 | 1.29 | 0.16px | Card body, footer columns |
| `{typography.body-emphasis}` | 14px | 600 | 1.29 | 0.16px | Selected tab label, emphasized body line |
| `{typography.caption}` | 12px | 400 | 1.33 | 0.32px | Captions, meta, utility bar |
| `{typography.button}` | 14px | 400 | 1.29 | 0.16px | All button labels |
| `{typography.eyebrow}` | 14px | 400 | 1.29 | 0.16px | Section eyebrows (Carbon avoids strong eyebrows; uses sentence case 14px) |

### 原则

- **轻量级显示器是品牌声音.** 重磅时的Plex Sans 300 资源 76px 头条读作悄悄权威——切换到 700 让它看起来像其他企业网站
- **碳的吗? `letter-spacing: 0.16px`** 身体尺寸是精确的细节,不要去掉
- **No mono** on marketing surfaces (Plex Mono exists but lives in product surfaces only).
- **Eyebrow typography uses sentence case 14px** — Carbon resists the all-caps tracked eyebrow common to other enterprise brands.
- **行高紧的显示,放松的身体**: 1.17 时 间 display-xl, 1.50 体型——与体积成正比。

### 替代字体

IBM Plex Sans is **free and open-source** (SIL OFL license) and available on Google Fonts. It is the recommended implementation. The Plex family also includes Plex Mono and Plex Serif if expanded typographic needs arise.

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

**中文初译与保留英文 · 待复核**

### 间距系统

- **基地单位**: 4px (卡尔本的签名) 4-像素网格 -是的 -pixel grade.
- **托肯斯(前题)**: `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 24px · `{spacing.xl}` 32px · `{spacing.xxl}` 48px · `{spacing.section}` 96px.
- 纸牌内部 padding: `{spacing.lg}` 24px 特性卡; `{spacing.xl}` 32px 产品卡; `{spacing.xxl}` 48px 首屏卡和CTA的旗号
- 按钮 padding: 12px vertical · 16px horizontal — Carbon spec.
- 格式输入 padding: 11px vertical · 16px horizontal.

### 网格与容器

- 碳的吗? 16- 桌面上的列网格,缩放到 8 / 4 平板电脑/移动式的列。
- 最大内容宽度左右 1584px (Carbon的最大网格断点).
- Card grids are 4-up at desktop, 2-up at tablet, 1-up at mobile.
- 顾客标志marquee在弹性行中采用固定的宽瓦,在较小的视门上横向滚动.

### 留白规则

碳使用精确对齐a 4-像素网格作为其白空间系统。`{colors.surface-1}`内容因设计而密集—— IBM顾客期望看到很多页面,而不是很多的空气.

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。



**中文初译与保留英文 · 待复核**

| Level | Treatment | Use |
|---|---|---|
| 0 (flat) | No shadow, no border | Default for body type, hero text, footer body |
| 1 (hairline) | 1px `{colors.hairline}` border on canvas | Feature cards, inputs, list items |
| 2 (surface lift) | `{colors.surface-1}` background on canvas | Alternate-row banners, hovered cards |
| 3 (focus ring) | 2px `{colors.primary}` outline + 1px `{colors.hairline-strong}` underline | Focused input, focused button |

Carbon resists drop shadows on marketing — depth is carried by surface change and 1px hairlines. The exception is product / app surfaces (Carbon documents shadow tokens for elevated panels), but the marketing site barely uses them.

### 装饰性深度

- **柔软的蓝色梯度背景** 出现在一些首屏插图的后面——一个微弱的蓝白相间的洗涤,可以温暖页面底色而不与头条竞争.
- **No atmospheric depth.** No spotlight cards, no pastel section blocks, no gradient panels.

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（2px）、`sm`（4px）、`md`（6px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `2px` |
| `sm` | `4px` |
| `md` | `6px` |
| `lg` | `8px` |
| `pill` | `9999px` |
| `full` | `9999px` |

**中文初译与保留英文 · 待复核**

### 圆角层级

| Token | Value | Use |
|---|---|---|
| `{rounded.none}` | 0px | Default — every button, card, input, container |
| `{rounded.xs}` | 2px | Small badges (rare exception) |
| `{rounded.sm}` | 4px | Avatar circles squared, dropdown menus |
| `{rounded.md}` | 6px | (Used rarely; documented for completeness) |
| `{rounded.lg}` | 8px | (Used rarely; documented for completeness) |
| `{rounded.pill}` | 9999px | Status pills, badges in product UI (rare on marketing) |

The brand commits to flat 0px corners. The other tokens exist for product / mobile surfaces but rarely surface on marketing.

### 摄影和图像几何

- IBM 使用摄影(人,硬件,运动车)和抽象插图(几何网格,点纹图案)可互换.
- 图像框平坦——没有圆角.
- 客户标志牌坐着 `{rounded.none}` 0px 薄片瓦片 1px 边框。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“分配企业工单”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.none} · 内边距 12px 16px` |
| `button-primary-pressed` | `背景色 {colors.blue-80} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.none}` |
| `button-secondary` | `背景色 {colors.ink} · 文字色 {colors.inverse-ink} · 排版 {typography.button} · 圆角 {rounded.none} · 内边距 12px 16px` |
| `button-tertiary` | `背景色 {colors.canvas} · 文字色 {colors.primary} · 排版 {typography.button} · 圆角 {rounded.none} · 内边距 12px 16px` |
| `button-ghost` | `背景色 {colors.canvas} · 文字色 {colors.primary} · 排版 {typography.button} · 圆角 {rounded.none} · 内边距 12px 16px` |
| `button-danger` | `背景色 {colors.semantic-error} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.none} · 内边距 12px 16px` |
| `feature-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none} · 内边距 24px` |
| `feature-card-elevated` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none} · 内边距 24px` |
| `product-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none} · 内边距 32px` |
| `hero-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-md} · 圆角 {rounded.none} · 内边距 48px` |
| `cta-banner` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.headline} · 圆角 {rounded.none} · 内边距 48px` |
| `text-input` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none} · 内边距 11px 16px` |
| `text-input-focused` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none} · 内边距 11px 16px` |
| `text-input-error` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none} · 内边距 11px 16px` |
| `newsletter-input` | `背景色 {colors.surface-1} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none} · 内边距 11px 16px` |
| `product-tab` | `背景色 {colors.canvas} · 文字色 {colors.ink-muted} · 排版 {typography.body-sm} · 圆角 {rounded.none} · 内边距 16px 20px` |
| `product-tab-selected` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-emphasis} · 圆角 {rounded.none} · 内边距 16px 20px` |
| `resource-tile` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.none} · 内边距 16px` |
| `customer-logo-tile` | `背景色 {colors.canvas} · 文字色 {colors.ink-muted} · 排版 {typography.caption} · 圆角 {rounded.none} · 内边距 24px` |
| `top-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.none} · 高度 48px` |
| `utility-bar` | `背景色 {colors.surface-1} · 文字色 {colors.ink-muted} · 排版 {typography.caption} · 圆角 {rounded.none} · 高度 32px` |
| `footer` | `背景色 {colors.inverse-canvas} · 文字色 {colors.inverse-ink-muted} · 排版 {typography.body-sm} · 圆角 {rounded.none} · 内边距 64px 32px` |

**中文初译与保留英文 · 待复核**

### 按钮

**`button-primary`** 蓝色固态CTA,默认主机横跨所有页面.
- Background `{colors.primary}`, text `{colors.on-primary}`, type `{typography.button}`, padding 12px 16px, rounded `{rounded.none}`.
- 国家住在这里 `button-primary-pressed` (背景变化至 `{colors.blue-80}`).

**`button-secondary`** ——炭固键 碳的"二级"处理.
- Background `{colors.ink}`, text `{colors.inverse-ink}`, type `{typography.button}`, padding 12px 16px, rounded `{rounded.none}`.

**`button-tertiary`** - 白色按钮加蓝色 1px 边框 + 蓝色文本。用于三级CTA。
- Background `{colors.canvas}`, text `{colors.primary}`, type `{typography.button}`, rounded `{rounded.none}`, padding 12px 16px. (Border in implementation: 1px `{colors.primary}`.)

**`button-ghost`** —— 普通文本+chevron, 只有在徘徊时才有背景.
- Background `{colors.canvas}`, text `{colors.primary}`, type `{typography.button}`, rounded `{rounded.none}`, padding 12px 16px.

**`button-danger`** ——碳的破坏性变体.
- Background `{colors.semantic-error}`, text `{colors.on-primary}`, type `{typography.button}`, rounded `{rounded.none}`, padding 12px 16px.

### 卡片与容器

**`feature-card`** ——默认功能突出显示在主页和产品页上的瓷砖.
- Background `{colors.canvas}`, text `{colors.ink}`, type `{typography.body}`, rounded `{rounded.none}`, padding 24px. Stroked with 1px `{colors.hairline}`.

**`feature-card-elevated`** - 形状相同 `{colors.surface-1}` 地面——用于最新内容的旋转木马中的"推荐"卡片.
- Background `{colors.surface-1}`, otherwise identical structure.

**`product-card`** ——更大产品展示瓷砖.
- Background `{colors.canvas}`, text `{colors.ink}`, type `{typography.body}`, rounded `{rounded.none}`, padding 32px.

**`hero-card`** ——首屏配料卡,有轻量级头衔,身体,以及CTA.
- Background `{colors.canvas}`, text `{colors.ink}`, type `{typography.display-md}`, rounded `{rounded.none}`, padding 48px.

**`cta-banner`** ——全宽蓝色的CTA面板靠近页面底部.
- Background `{colors.primary}`, text `{colors.on-primary}`, type `{typography.headline}`, rounded `{rounded.none}`, padding 48px.

**`resource-tile`** ——小文章/个案研究瓦片.
- Background `{colors.canvas}`, text `{colors.ink}`, type `{typography.body-sm}`, rounded `{rounded.none}`, padding 16px.

**`customer-logo-tile`** ——主页上客户马奎的单瓦(Ferrari,辉瑞等).
- Background `{colors.canvas}`, text `{colors.ink-muted}`, type `{typography.caption}`, rounded `{rounded.none}`, padding 24px. 1px hairline border.

### 输入框与表单

**`text-input`** + **`text-input-focused`** + **`text-input-error`** ——碳的输入界面框架.
- Background `{colors.surface-1}`, text `{colors.ink}`, type `{typography.body}`, rounded `{rounded.none}`, padding 11px 16px.
- 焦点状态替换底部 1px 细边线带a 2px `{colors.primary}` 下划线(Carbon的签名焦点处理)。
- 错误状态添加 2px `{colors.semantic-error}` 下划线 。

**`newsletter-input`** ——主页上"保持连接"通讯抓图.
- Background `{colors.surface-1}`, text `{colors.ink}`, type `{typography.body}`, rounded `{rounded.none}`, padding 11px 16px. Adjacent submit is `button-primary`.

### 标签

**`product-tab`** + **`product-tab-selected`** ——产品页上横向制表条和家用"推荐"木马.
- Default: `{colors.canvas}` background, `{colors.ink-muted}` text, rounded `{rounded.none}`, padding 16px 20px. Bottom 1px hairline.
- Selected: `{colors.canvas}` background, `{colors.ink}` text, `{typography.body-emphasis}` weight, bottom 2px `{colors.primary}` underline. Same padding / rounding.

### 导航

**`top-nav`** — Sticky 白色条形 IBM 左标记, 导航分类中心, 和搜索 / 签名图标右侧。
- Background `{colors.canvas}`, text `{colors.ink}`, type `{typography.body-sm}`, height 48px. 1px bottom hairline.

**`utility-bar`** ——上方导航上方的斯林灰色丝带,带有位置切换,接触,搜索快捷键.
- Background `{colors.surface-1}`, text `{colors.ink-muted}`, type `{typography.caption}`, height 32px.

### Footer

**`footer`** ——炭脚(`{colors.inverse-canvas}`与 IBM 左侧的字标记和 5–6 标题大小链接的列。页间歇页上唯一反转的表面。
- Background `{colors.inverse-canvas}`, text `{colors.inverse-ink-muted}`, type `{typography.body-sm}`, padding 64px 32px.

## 设计建议与禁忌

> **中文导读**　应用到企业软件时，保持“企业蓝直角网格”的视觉层次。用于自由拼贴前，先复核信息密度与主操作的可见性。



**中文初译与保留英文 · 待复核**

### 建议做法

- 使用 `{rounded.none}` 0px 每一个CTA,卡片,输入和容器,平方美学就是品牌.
- Pair Plex Sans weight 300 for display sizes (42px+) with weight 400 for body. Resist the urge to bold the headline.
- Reserve `{colors.primary}` IBM Blue for primary CTAs, links, focused-input underlines, and CTA banner. Do not use it as a card background or eyebrow color.
- 应用 `letter-spacing: 0.16px` 以至体积。这是碳精度的细节和印刷声的一部分。
- Use surface change (`canvas` → `surface-1`) and 1px hairlines for card hierarchy. Skip drop shadows.
- 坚持眉毛和部分标签的判案——碳电阻全头盖跟踪.
- 倒转到 `{colors.inverse-canvas}` 仅位于页脚;其余页面保持淡化.

### 应避免的做法

- Don't round corners on buttons, cards, or inputs. Even 4px rounded corners break the Carbon look.
- Don't bold display headlines. Plex Sans at weight 300 is the brand voice; weight 700 makes it look generic.
- Don't add atmospheric depth (gradient backdrops, drop shadows, atmospheric overlays) outside the documented soft-blue hero gradient.
- Don't introduce a second brand color. IBM Blue is the only chromatic accent; status semantics use the documented green / yellow / red.
- Don't replace IBM Plex Sans with Inter or Helvetica without preserving the `letter-spacing: 0.16px` and weight-300 display treatment.
- Don't use pill-shaped buttons. Carbon uses square corners; pills read as a different brand.
- Don't write all-caps tracked eyebrows. Carbon's eyebrows are sentence case at 14px.

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。



**中文初译与保留英文 · 待复核**

### 断点

| Name | Width | Key Changes |
|---|---|---|
| Max | 1584px | Carbon max grid; gutters expand |
| Desktop-XL | 1312px | Default desktop layout |
| Desktop | 1056px | Card grid 4-up maintained |
| Tablet | 672px | Card grid 4-up → 2-up; nav becomes hamburger |
| Mobile | 320px | Single-column; display-xl scales 76px → ~32px |

### 触控区域

- 碳谱 : 48px 最小水龙头目标。按钮和输入符已锁定 48px 触摸视点
- Top-nav links grow from 36px to 48px tap height on touch.
- 标签条列 48px 高音调音高。

### 窄屏布局调整

- **顶端导航**: 连接到下面的汉堡包覆盖 672px。日志和搜索图标留在栏上。
- **工具栏**: 隐藏在下面 672px 以回收垂直空间。
- **Card grid**: 4-up → 2-up at 1056px → 1-up below 672px.
- **Display type**: `{typography.display-xl}` 76px scales toward 42px on mobile while preserving the weight-300 treatment.
- **Footer**: 6-column link grid → 3-column at tablet → 1-column at mobile.

### 图片适配

- marquee中的客户标识保持宽度比,并可能崩溃到 2- 下方滚动 672px.
- 首屏插图比例; 下 672px 可能堆在头条上方 而不是坐在头条旁边

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。



**中文初译与保留英文 · 待复核**

1. 一次集中关注一个部分,并按其 `components:` 符号名称。
2. Default body to `{typography.body}` at weight 400 with `letter-spacing: 0.16px`. Don't remove the tracking.
3. 介绍新章节时,请决定是否在 `{colors.canvas}` (违约)或 `{colors.surface-1}` (变调乐队),双面的节奏是节奏.
4. 运行 `npx @google/design.md lint DESIGN.md` 编辑后。
5. 添加新的变体作为单独的组件条目( Q)`button-primary-pressed`, `text-input-error`, `text-input-focused`).
6. 处理 IBM 蓝色如稀有:链接、主要CTA、CTA旗帜、焦点下划线。超出此段的任何东西都是漂移的。
7. 坚守圆角,如果设计师逼迫 4px 圆形,品牌正在从Carbon转移.

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。



**中文初译与保留英文 · 待复核**

- IBM产品表面(云板,瓦森,数据封面)具有丰富的碳元件使用量(数据表,图细胞,面包屑,背景菜单),这些内容没有出现在被检查的营销页面上——这些组件生活在碳的文档中,而不是在营销提取中.
- Form-field 错误和验证样式在Carbon docs中记录;被检查的页面没有使错误状态发生.
- 暗模式在Carbon中被记录为灰色-100 主题,但并没有在这些营销页面上曝光——只有页脚反转。整个黑暗主题是一个单独的碳调色板,没有在这里提取。
- The community.ibm.com sub-domain uses a different chrome (community-platform white-label) that approximates Carbon but isn't strict — the documented system applies to ibm.com proper.

## 设计词元原值

```yaml
---
version: alpha
name: IBM-design-analysis
description: "An enterprise-marketing canvas faithful to Carbon Design System: white surfaces, charcoal type, IBM Blue (#0f62fe) as the single confident accent, and a deliberately flat-square aesthetic where corners stay at 0–4px. Type runs IBM Plex Sans at light weight 300 for display sizes (a brand signature) and 400/600 for body and emphasis. Cards live as thin-bordered tiles with no shadow; sections separate via subtle gray rows. The chrome is square, the typography is light, and the only color in the system is one assertive blue — the result reads as old-world enterprise gravitas reframed for the cloud era."

colors:
  primary: "#0f62fe"
  on-primary: "#ffffff"
  ink: "#161616"
  ink-muted: "#525252"
  ink-subtle: "#8c8c8c"
  canvas: "#ffffff"
  surface-1: "#f4f4f4"
  surface-2: "#e0e0e0"
  inverse-canvas: "#161616"
  inverse-surface-1: "#262626"
  inverse-ink: "#ffffff"
  inverse-ink-muted: "#c6c6c6"
  hairline: "#e0e0e0"
  hairline-strong: "#161616"
  blue-60: "#0043ce"
  blue-80: "#002d9c"
  blue-hover: "#0050e6"
  semantic-success: "#24a148"
  semantic-warning: "#f1c21b"
  semantic-error: "#da1e28"
  semantic-info: "#0f62fe"

typography:
  display-xl:
    fontFamily: IBM Plex Sans
    fontSize: 76px
    fontWeight: 300
    lineHeight: 1.17
    letterSpacing: -0.5px
  display-lg:
    fontFamily: IBM Plex Sans
    fontSize: 60px
    fontWeight: 300
    lineHeight: 1.17
    letterSpacing: -0.4px
  display-md:
    fontFamily: IBM Plex Sans
    fontSize: 42px
    fontWeight: 300
    lineHeight: 1.20
    letterSpacing: 0
  headline:
    fontFamily: IBM Plex Sans
    fontSize: 32px
    fontWeight: 400
    lineHeight: 1.25
    letterSpacing: 0
  card-title:
    fontFamily: IBM Plex Sans
    fontSize: 24px
    fontWeight: 400
    lineHeight: 1.33
    letterSpacing: 0
  subhead:
    fontFamily: IBM Plex Sans
    fontSize: 20px
    fontWeight: 400
    lineHeight: 1.40
    letterSpacing: 0
  body-lg:
    fontFamily: IBM Plex Sans
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.50
    letterSpacing: 0
  body:
    fontFamily: IBM Plex Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.50
    letterSpacing: 0.16px
  body-sm:
    fontFamily: IBM Plex Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.29
    letterSpacing: 0.16px
  body-emphasis:
    fontFamily: IBM Plex Sans
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.29
    letterSpacing: 0.16px
  caption:
    fontFamily: IBM Plex Sans
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.33
    letterSpacing: 0.32px
  button:
    fontFamily: IBM Plex Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.29
    letterSpacing: 0.16px
  eyebrow:
    fontFamily: IBM Plex Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.29
    letterSpacing: 0.16px

rounded:
  none: 0px
  xs: 2px
  sm: 4px
  md: 6px
  lg: 8px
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
    rounded: "{rounded.none}"
    padding: 12px 16px
  button-primary-pressed:
    backgroundColor: "{colors.blue-80}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
  button-secondary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.inverse-ink}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 12px 16px
  button-tertiary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 12px 16px
  button-ghost:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.primary}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 12px 16px
  button-danger:
    backgroundColor: "{colors.semantic-error}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 12px 16px
  feature-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 24px
  feature-card-elevated:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 24px
  product-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 32px
  hero-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-md}"
    rounded: "{rounded.none}"
    padding: 48px
  cta-banner:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.headline}"
    rounded: "{rounded.none}"
    padding: 48px
  text-input:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 11px 16px
  text-input-focused:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 11px 16px
  text-input-error:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 11px 16px
  newsletter-input:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 11px 16px
  product-tab:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-muted}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"
    padding: 16px 20px
  product-tab-selected:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-emphasis}"
    rounded: "{rounded.none}"
    padding: 16px 20px
  resource-tile:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"
    padding: 16px
  customer-logo-tile:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink-muted}"
    typography: "{typography.caption}"
    rounded: "{rounded.none}"
    padding: 24px
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"
    height: 48px
  utility-bar:
    backgroundColor: "{colors.surface-1}"
    textColor: "{colors.ink-muted}"
    typography: "{typography.caption}"
    rounded: "{rounded.none}"
    height: 32px
  footer:
    backgroundColor: "{colors.inverse-canvas}"
    textColor: "{colors.inverse-ink-muted}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"
    padding: 64px 32px
---
```
