# Meta · 设计规范

**中文导读与初译**　按主题对应英文主稿。技术字面量、表格和难以确认的段落保留英文。译文待人工校订。

## 概览

> **中文导读**　在明暗交替的区域展示头显轮廓，浅色说明面板与实拍硬件形成对照。



**中文初译与保留英文 · 待复核**

Meta'商业表面(主页,查询配置器,雷班产品细节,处方页)读作自信的硬件商品商. 品牌声音为摄影第一:大型全本产品图像主导于上层房地产,白空间和紧凑的排版结构承载了其余部分. 该系统具有可识别的双CTA模式——一种黑色丸形初级在营销表面转向饱和钴蓝色(英语:Satural cobal blue).{colors.primary})在买入-现在的流中,配以一个概述的鬼按钮进行二次导航.

Optimistic VF — Meta变形显示面孔——锁定整个系统,范围从1到1到1到1到2到2到2到3 64px 首屏显示为 12px 标题,脸 `ss01` 和 `ss02` 风格套装在每一个标题角色之间都被切换,为品牌的略微人文主义,友好的几何特征做出了贡献. 768px 系统崩溃了:首屏堆,胶囊形导航变成汉堡,三叠格的特性网格平整为一列,产品配置器将右侧的电线摘要降低为 sticky 底边栏.

**关键特征 :**
- Stark white canvas ({colors.canvas}) carrying full-bleed product photography with `{rounded.xxxl}` (32px) corner softening on showcase tiles
- 两级主按钮系统:营销CTAs使用 {colors.ink-button} 胶囊形;商业CTA {colors.primary} 买下现在面板内的钴药
- Optimistic VF as the universal display + body face with consistent `ss01, ss02` OpenType features
- 胶囊形形状的按钮( ${rounded.full}和 (中文(简体) ). `{rounded.xxxl}`/`{rounded.feature}` 纸牌作为主要的几何符号
- 饱和宣传旗(黄色) {colors.warning}暗色( 暗色) : {colors.ink-deep})在导航上仅限时间使用,用于有时限的要约
- 照片特征卡没有卡(没有边框,没有阴影)——产品图像是表面处理.

## 配色

> **中文导读**　先看主色 `#0064e0`，再对照以下色值在背景、文字和操作中的分工。`primary`（#0064e0）、`primary-deep`（#0457cb）、`primary-soft`（#0091ff）、`on-primary`（#ffffff）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#0064e0` | `主要操作` |
| `primary-deep` | `#0457cb` | `主要操作` |
| `primary-soft` | `#0091ff` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `ink-button` | `#000000` | `文字与图形` |
| `on-ink-button` | `#ffffff` | `对应背景上的前景色` |
| `fb-blue` | `#1876f2` | `专用色，参照下文` |
| `meta-link` | `#385898` | `专用色，参照下文` |
| `oculus-purple` | `#a121ce` | `专用色，参照下文` |
| `success` | `#31a24c` | `成功` |
| `success-bg` | `#24e400` | `成功` |
| `attention` | `#f2a918` | `专用色，参照下文` |
| `warning` | `#f7b928` | `警告` |
| `warning-bg` | `#ffe200` | `警告` |
| `critical` | `#e41e3f` | `专用色，参照下文` |
| `critical-strong` | `#f0284a` | `专用色，参照下文` |
| `canvas` | `#ffffff` | `画布` |
| `surface-soft` | `#f1f4f7` | `界面表面` |
| `ink-deep` | `#0a1317` | `文字与图形` |
| `ink` | `#1c1e21` | `文字与图形` |
| `charcoal` | `#444950` | `专用色，参照下文` |
| `slate` | `#4b4c4f` | `专用色，参照下文` |
| `steel` | `#5d6c7b` | `专用色，参照下文` |
| `stone` | `#8595a4` | `专用色，参照下文` |
| `hairline` | `#ced0d4` | `细边线` |
| `hairline-soft` | `#dee3e9` | `细边线` |
| `disabled-text` | `#bcc0c4` | `专用色，参照下文` |

**中文初译与保留英文 · 待复核**

> Source pages: meta.com/ (homepage), /ai-glasses/ray-ban-meta-skyler-gen-2/ (PDP), /quest/quest-3s/buy-now/ (configurator), /ai-glasses/prescription/ (lens upsell). Token coverage was identical across all four pages — the design system is genuinely unified.

### 品牌色与强调色
- **钴小学** ({colors.primary}: 买到的现CTA颜色,每"添加到推车","配置","预订购"按钮在商流和右侧的购买面板上使用.
- **深钴** ({colors.primary-deep}: 钴原生物的压态和暗面变体;也为主动链接颜色.
- **软钴** ({colors.primary-soft}: 信息征召的透明背景锡(`{colors.primary-soft}` 时 间 15% 阿尔法).
- **脸书蓝** ({colors.fb-blue}: 选定的无线电/检查框状态和内置形式控制激活颜色.
- **Meta 链接蓝色** ({colors.meta-link}: 保留用于遗留导航和页脚连接的支付费用。
- **紫色奥库卢** ({colors.oculus-purple}: VR产品强调色——用于Quest品牌的表面内部,用于类别强调.

### 界面表面
- **白色页面底色** ({colors.canvas}:页背景和主卡表面.
- **Soft Cloud** ({colors.surface-soft}): Subtle product-thumbnail and warranty-card background; also the search-pill rest state.
- **细边线灰色** ({colors.hairline}): 1px 输入边框和窗体控制分隔符。
- **柔软的细边线** ({colors.hairline-soft}:卡片上使用的静音分机,脚部分隔器,和节间断.

### 文字颜色
- **Deep Ink** ({colors.ink-deep}): Primary headline and body text on light surfaces.
- **墨水( 墨水 )** ({colors.ink}:标准正文和副标题文本.
- **木炭矿** ({colors.charcoal}:三级体文字和形式-按钮标签.
- **标 题** ({colors.slate}: 区长复制及辅助缩微复制.
- **钢** ({colors.steel}: 较静的字幕文本和页脚链接等级.
- **石头** ({colors.stone}: 已停用或不再强调标签.

### 语义色
- **成功** ({colors.success}:"股票","自由回归"确认.
- **注意了,我们得去救救他们** ({colors.attention}:中优先级警报和定时点播.
- **警告** ({colors.warning}: 宣传旗("Get") 25% 关闭...) 和有限时间标记。
- **关键** ({colors.critical}:验证错误,破坏性反馈.
- **关键强** ({colors.critical-strong}: 窗体输入错误边框和内置错误标签.

## 字体排版

> **中文导读**　标题样张使用 `Optimistic VF`，字号 `64px`，字重 `500`，行高 `1.16`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `hero-display` | `Optimistic VF` | `64px` | `500` | `1.16` | `未指定` |
| `display-lg` | `Optimistic VF` | `48px` | `500` | `1.17` | `未指定` |
| `heading-lg` | `Optimistic VF` | `36px` | `500` | `1.28` | `未指定` |
| `heading-md` | `Optimistic VF` | `28px` | `300` | `1.21` | `未指定` |
| `heading-sm` | `Optimistic VF` | `24px` | `500` | `1.25` | `未指定` |
| `subtitle-lg` | `Optimistic VF` | `18px` | `700` | `1.44` | `未指定` |
| `subtitle-md` | `Optimistic VF` | `18px` | `400` | `1.44` | `未指定` |
| `body-md-bold` | `Optimistic VF` | `16px` | `700` | `1.5` | `-0.16px` |
| `body-md` | `Optimistic VF` | `16px` | `400` | `1.5` | `-0.16px` |
| `body-sm-bold` | `Optimistic VF` | `14px` | `700` | `1.43` | `-0.14px` |
| `body-sm` | `Optimistic VF` | `14px` | `400` | `1.43` | `-0.14px` |
| `caption-bold` | `Optimistic VF` | `12px` | `700` | `1.33` | `未指定` |
| `caption` | `Optimistic VF` | `12px` | `400` | `1.33` | `未指定` |
| `button-md` | `Optimistic VF` | `14px` | `700` | `1.43` | `-0.14px` |
| `link-md` | `Optimistic VF` | `16px` | `700` | `1.5` | `-0.16px` |

**中文初译与保留英文 · 待复核**

### 字体族
**Optimistic VF** 谓 Meta专有变量显示面部。 Helvetica, Arial,诺托桑斯。可变轴从 300 (轻) heading-md,用于编辑性头条,如"向前看")通过. 500 (播放,首屏, heading-sm最多为 700 (子标题,身体强调,按钮标签). Stylistic sets. `ss01` 和 `ss02` 被切换到每个标题角色上——它们软化了几何形状,给这种类型一个稍有人性化的呼吸.

中学 Helvetica 倒置链用于技术显微镜(12px) 内侧的光谱表和页脚精细的打印。

### 字号层级

| Token | Size | Weight | Line Height | Letter Spacing | OpenType | Use |
|---|---|---|---|---|---|---|
| `{typography.hero-display}` | 64px | 500 | 1.16 | 0 | ss01, ss02 | Homepage hero ("Get 25% off…", category opener) |
| `{typography.display-lg}` | 48px | 500 | 1.17 | 0 | ss01, ss02 | Section-opener display ("Made for prescriptions. Built for comfort.") |
| `{typography.heading-lg}` | 36px | 500 | 1.28 | 0 | ss01, ss02 | Subsection headlines ("Why buy from Meta", "Tech specs") |
| `{typography.heading-md}` | 28px | 300 | 1.21 | 0 | ss01, ss02 | Editorial subheads in lighter weight ("Look forward", "Built for prescriptions") |
| `{typography.heading-sm}` | 24px | 500 | 1.25 | 0 | ss01, ss02 | Card titles, feature-tile headers |
| `{typography.subtitle-lg}` | 18px | 700 | 1.44 | 0 | — | Bold callouts, FAQ question titles |
| `{typography.subtitle-md}` | 18px | 400 | 1.44 | 0 | — | Body lead and longer-line subtitles |
| `{typography.body-md}` | 16px | 400 | 1.50 | -0.16px | — | Primary body text |
| `{typography.body-md-bold}` | 16px | 700 | 1.50 | -0.16px | — | Body emphasis and link-md |
| `{typography.body-sm}` | 14px | 400 | 1.43 | -0.14px | — | Secondary body, helper text |
| `{typography.body-sm-bold}` | 14px | 700 | 1.43 | -0.14px | — | Pill tab labels, footer headings |
| `{typography.caption-bold}` | 12px | 700 | 1.33 | 0 | — | Badge labels, timestamps |
| `{typography.caption}` | 12px | 400 | 1.33 | 0 | — | Footer fine print, legal microcopy |
| `{typography.button-md}` | 14px | 700 | 1.43 | -0.14px | — | Pill button labels |
| `{typography.link-md}` | 16px | 700 | 1.50 | -0.16px | — | Inline navigation links |

### 原则
- 负数 letter-spacing 作用的衡量标准`-0.14px` 改为: `-0.16px`) 将类型部分收紧—— Optimistic VF 设计为这个柔和但非凝固的设置。
- 编辑小标题使用 300 重度以引入视觉休息 500- 字重级显示头条和 400- 字重, 创造三级视觉节奏。
- All headings carry `ss01, ss02` stylistic sets together — the design treats them as a paired alternates package, never one without the other.
- 按钮、 胶囊形标签和页脚标题共享 `{typography.body-sm-bold}` (14px / 700 / -0.14px),在交互元素之间形成了紧密的视觉关系.

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（4px）、`xs`（8px）、`sm`（10px）、`md`（12px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `4px` |
| `xs` | `8px` |
| `sm` | `10px` |
| `md` | `12px` |
| `base` | `16px` |
| `lg` | `20px` |
| `xl` | `24px` |
| `xxl` | `32px` |
| `xxxl` | `40px` |
| `section-sm` | `48px` |
| `section` | `64px` |
| `section-lg` | `80px` |
| `hero` | `120px` |

**中文初译与保留英文 · 待复核**

### 间距系统
- **Base unit**: 4px increment with 8px as the dominant primary step.
- **脚本**: `{spacing.xxs}` (4px) · `{spacing.xs}` (8px) · `{spacing.sm}` (10px) · `{spacing.md}` (12px) · `{spacing.base}` (16px) · `{spacing.lg}` (20px) · `{spacing.xl}` (24px) · `{spacing.xxl}` (32px) · `{spacing.xxxl}` (40px) · `{spacing.section-sm}` (48px) · `{spacing.section}` (64px) · `{spacing.section-lg}` (80px) · `{spacing.hero}` (120px).
- **节奏**: 销售科,分设于 `{spacing.section-lg}` (80px); 产品细节部分压缩为 `{spacing.section}` (64px); FAQ 堆栈进一步收紧到 `{spacing.xxl}` (32px).
- **Card internal padding**: Standard `{spacing.xxl}` (32px); icon-feature tiles compress to `{spacing.xl}` (24px); promo-strip cards expand to `{spacing.section}` (64px) for hero presence.

### 网格与容器
- 营销页面 max-width 坐在这 1280px 配合 32–48px 沟渠.
- PDP 版式使用 a 2-柱子拆分:首屏画廊(~58% 宽度)+ sticky 购买侧栏(~42%,与 `max-width: 380px` 火车上。
- Three-up feature grids ("Why buy from Meta") use a 24px column gap; six-up product thumbnail rows (color/SKU pickers) use a 12px gap.

### 留白规则
白空间是产品-摄影-第一。首屏部分给出产品图像 50–70% ; 复制后, 将氧气供呼吸 `{spacing.xxl}` 改为: `{spacing.xxxl}` 配置器内部,白空间收紧了 —— 买现在的面板是信息化的, 并且 `{spacing.base}` 改为: `{spacing.lg}` 选项组之间的节奏 。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。



**中文初译与保留英文 · 待复核**

系统主要运行平坦,高度保留在两个交互层:

| Level | Treatment | Use |
|---|---|---|
| 0 (flat) | No shadow; `{rounded.xxxl}` rounding + `{colors.hairline-soft}` border | Default product cards, why-buy tiles |
| 1 (subtle) | `rgba(0, 0, 0, 0.2) 1px 1px 0px 0px` | Pill-tab activation indicator |
| 2 (sticky panel) | `rgba(20, 22, 26, 0.3) 0px 1px 4px 0px` | PDP right-rail purchase summary, sticky mobile checkout bar |

### 装饰性深度
- Photography-as-depth: full-bleed product imagery on `{rounded.xxxl}` cards creates atmospheric layering without shadows.
- 半透明叠加( $`rgba(255, 255, 255, 0.1)` 改为: `rgba(10, 19, 23, 0.12)`)覆盖暗黑首屏摄影,以提升覆盖文本的可辨别性.
- 装饰性面纱在辅料卡片内——软粉色,冰蓝色,薄荷等——在产品剪切后短暂出现,但并未正式作为系统标志(作为照片内容处理).

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `xs`（2px）、`sm`（4px）、`md`（6px）、`lg`（8px）。

| 圆角键 | 原值 |
|---|---|
| `xs` | `2px` |
| `sm` | `4px` |
| `md` | `6px` |
| `lg` | `8px` |
| `xl` | `16px` |
| `xxl` | `24px` |
| `xxxl` | `32px` |
| `feature` | `40px` |
| `full` | `100px` |
| `circle` | `9999px` |

**中文初译与保留英文 · 待复核**

### 圆角层级

| Token | Value | Use |
|---|---|---|
| `{rounded.xs}` | 2px | Inline checkbox marks, fine UI corners |
| `{rounded.sm}` | 4px | Tags, micro-controls |
| `{rounded.md}` | 6px | Square thumbnail rounding |
| `{rounded.lg}` | 8px | Form inputs, radio-option containers |
| `{rounded.xl}` | 16px | Standard feature cards, FAQ accordion items |
| `{rounded.xxl}` | 24px | Warranty / accessory tiles, ghost-style action cards |
| `{rounded.xxxl}` | 32px | Photographic feature cards, big promo strips |
| `{rounded.feature}` | 40px | Accessory hero panels, "Built for prescriptions" cards |
| `{rounded.full}` | 100px | Pill buttons, tab chips, badges |
| `{rounded.circle}` | 50% | Color swatches, circular icon buttons |

### 图片形状
- 产品首屏摄影 `{rounded.xxxl}` (32px)帧比矩形更频繁.
- 彩色/ 材料表是完美的圆圈( Name`{rounded.circle}`, 32px 直径, 2px 选中时为白色边框环 。
- 平方产品缩略图( S)`aspect-ratio: 1/1`使用( ) `{rounded.xl}` 圆相.
- Six-up "color & SKU" picker rows use 1:1 aspect tiles with `{rounded.lg}` (8px) corners — tighter than the hero photography frames to differentiate selection-grid context from showcase context.

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“搭配头显与配件”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.ink-button} · 文字色 {colors.on-ink-button} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 14px 30px` |
| `button-primary-pressed` | `背景色 {colors.charcoal} · 文字色 {colors.on-ink-button}` |
| `button-primary-disabled` | `背景色 {colors.disabled-text} · 文字色 {colors.canvas}` |
| `button-buy-cta` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 14px 30px` |
| `button-buy-cta-pressed` | `背景色 {colors.primary-deep} · 文字色 {colors.on-primary}` |
| `button-secondary` | `背景色 transparent · 文字色 {colors.ink-deep} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 12px 28px · 边框 2px solid {colors.ink-deep}` |
| `button-ghost` | `背景色 transparent · 文字色 {colors.ink-deep} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 10px 22px · 边框 2px solid rgba(10, 19, 23, 0.12)` |
| `button-pill-tab` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm-bold} · 圆角 {rounded.full} · 内边距 8px 16px · 边框 1px solid {colors.hairline}` |
| `button-pill-tab-active` | `背景色 {colors.ink-deep} · 文字色 {colors.canvas}` |
| `button-icon-circular` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.circle} · size 40px` |
| `card-product-feature` | `背景色 {colors.canvas} · 圆角 {rounded.xxxl} · 内边距 {spacing.xxl} · 边框 1px solid {colors.hairline-soft}` |
| `card-feature-photo` | `背景色 {colors.canvas} · 圆角 {rounded.xxxl} · 内边距 0 · 边框 none` |
| `card-promo-strip` | `背景色 {colors.ink-deep} · 文字色 {colors.canvas} · 圆角 {rounded.xxxl} · 内边距 {spacing.section}` |
| `card-icon-feature` | `背景色 {colors.canvas} · 圆角 {rounded.xl} · 内边距 {spacing.xl}` |
| `card-checkout-summary` | `背景色 {colors.canvas} · 圆角 {rounded.xl} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline-soft} · 阴影 rgba(20, 22, 26, 0.3) 0px 1px 4px 0px` |
| `product-thumbnail` | `背景色 {colors.surface-soft} · 圆角 {rounded.xl} · 内边距 {spacing.base} · aspect-ratio 1 / 1` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.lg} · 内边距 {spacing.md} · 边框 1px solid {colors.hairline} · 高度 44px` |
| `text-input-focused` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框 2px solid {colors.fb-blue}` |
| `text-input-error` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框 1px solid {colors.critical-strong}` |
| `search-pill` | `背景色 {colors.surface-soft} · 文字色 {colors.steel} · 排版 {typography.body-sm} · 圆角 {rounded.full} · 内边距 {spacing.md} {spacing.lg} · 高度 40px` |
| `radio-option` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.lg} · 边框 1px solid rgba(10, 19, 23, 0.12)` |
| `radio-option-selected` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 边框 2px solid #0143b5` |
| `color-swatch-circle` | `圆角 {rounded.circle} · size 32px · 边框 2px solid {colors.canvas}` |
| `badge-promo-yellow` | `背景色 {colors.warning} · 文字色 {colors.ink-deep} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `badge-attention` | `背景色 {colors.attention} · 文字色 {colors.canvas} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `badge-success` | `背景色 {colors.success} · 文字色 {colors.canvas} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `badge-critical` | `背景色 {colors.critical} · 文字色 {colors.canvas} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `promo-banner` | `背景色 {colors.ink-deep} · 文字色 {colors.canvas} · 排版 {typography.body-sm-bold} · 内边距 {spacing.md} {spacing.xl}` |
| `faq-accordion-item` | `背景色 {colors.canvas} · 圆角 {rounded.xl} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline-soft}` |
| `why-buy-tile` | `背景色 {colors.canvas} · 圆角 {rounded.xl} · 内边距 {spacing.xxl} {spacing.xl} · 边框 1px solid {colors.hairline-soft}` |
| `warranty-card` | `背景色 {colors.surface-soft} · 圆角 {rounded.xxl} · 内边距 {spacing.xxl}` |
| `footer-region` | `背景色 {colors.canvas} · 文字色 {colors.steel} · 排版 {typography.body-sm} · 内边距 {spacing.section} {spacing.xxl} · 边框 1px solid {colors.hairline-soft}` |
| `hero-band-marketing` | `背景色 {colors.canvas} · 文字色 {colors.canvas} · 排版 {typography.hero-display} · 圆角 {rounded.xxxl} · 内边距 {spacing.section-lg}` |
| `product-gallery-pdp` | `背景色 {colors.canvas} · 圆角 {rounded.xxxl} · 内边距 {spacing.base}` |
| `color-sku-picker-row` | `背景色 {colors.surface-soft} · 圆角 {rounded.lg} · 内边距 {spacing.base}` |
| `feature-icon-row` | `背景色 {colors.canvas} · 圆角 {rounded.xl} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline-soft}` |
| `tech-specs-table` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.lg} · 内边距 {spacing.lg} · 边框 1px solid {colors.hairline-soft}` |
| `testimonial-customer-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xl} · 内边距 {spacing.xxl} · 边框 1px solid {colors.hairline-soft}` |

**中文初译与保留英文 · 待复核**

> Per the no-hover policy, hover states are NOT documented for any component below. Default and pressed/active states only.

### 按钮

**`button-primary`** ——黑丸主服CTA用于营销表面("Shop","前置").
- Background `{colors.ink-button}`, text `{colors.on-ink-button}`, typography `{typography.button-md}`, padding `14px 30px`, rounded `{rounded.full}`.
- Pressed state `button-primary-pressed` flips background to `{colors.charcoal}`.
- Disabled state `button-primary-disabled` uses `{colors.disabled-text}` background.

**`button-buy-cta`** ——钴丸 商流主要CTA("加到车","配置","续").
- Background `{colors.primary}`, text `{colors.on-primary}`, typography `{typography.button-md}`, padding `14px 30px`, rounded `{rounded.full}`.
- Pressed state `button-buy-cta-pressed` deepens background to `{colors.primary-deep}`.
- This variant ONLY appears inside the buy-now configurator and PDP purchase rail. Marketing surfaces use `button-primary` instead.

**`button-secondary`** —— 外形为鬼魂CTA,常与双CTA首屏模式中的主配对.
- Background transparent, text `{colors.ink-deep}`, border `2px solid {colors.ink-deep}`, typography `{typography.button-md}`, padding `12px 28px`, rounded `{rounded.full}`.

**`button-ghost`** ——静态概述用于三级CTA的变体.
- Background transparent, text `{colors.ink-deep}`, border `2px solid rgba(10, 19, 23, 0.12)`, typography `{typography.button-md}`, padding `10px 22px`, rounded `{rounded.full}`.

**`button-pill-tab`** + **`button-pill-tab-active`** — Top-of-page category navigation pills ("Glasses / Quest / Apps").
- Inactive: background `{colors.canvas}`, text `{colors.ink}`, border `1px solid {colors.hairline}`, padding `8px 16px`, rounded `{rounded.full}`.
- 活动:背景 `{colors.ink-deep}`文本中,请输入 `{colors.canvas}`。在活动状态下没有边界——黑填充取代它。

**`button-icon-circular`** — 40×40px circular 工具按钮( 木马箭头、 共享、 最喜欢) 。
- Background `{colors.canvas}`, icon color `{colors.ink}`, rounded `{rounded.circle}`.

### 卡片与容器

**`card-product-feature`** ——带有产品摄影和复制品的白色特征卡(主页"体育指定","先进,内外").
- Background `{colors.canvas}`, rounded `{rounded.xxxl}`, padding `{spacing.xxl}`, border `1px solid {colors.hairline-soft}`.

**`card-feature-photo`** — Edge-to-edge photographic showcase tile with NO chrome (homepage "Built for prescriptions" full-bleed glasses card).
- Background `{colors.canvas}` (visible only at the corners), rounded `{rounded.xxxl}`, no padding, no border. The image fills the card; copy is overlaid bottom-left in white.

**`card-promo-strip`** ——暗全宽宣传卡,内嵌拷贝+CTA(主页).Meta 腾讯带来虚拟现实的魔力"宽条".
- Background `{colors.ink-deep}`, text `{colors.canvas}`, rounded `{rounded.xxxl}`, padding `{spacing.section}`.

**`card-icon-feature`** ——三升特色瓦,带有行图标,头条,以及短副本("Free"). 2- 免费送货) 30- 日回),"无忧无虑的保修","买现在,付以后".
- Background `{colors.canvas}`, rounded `{rounded.xl}`, padding `{spacing.xl}`, border `1px solid {colors.hairline-soft}`.

**`card-checkout-summary`** ——PDP右线 sticky 带有标题、价格、采色器、“添加到推车”按钮的汇总。
- Background `{colors.canvas}`, rounded `{rounded.xl}`, padding `{spacing.xl}`, border `1px solid {colors.hairline-soft}`, shadow `rgba(20, 22, 26, 0.3) 0px 1px 4px 0px`.

**`product-thumbnail`** ——用在彩色/SKU采摘器和"人们也买"行的方块产品图像单元格.
- Background `{colors.surface-soft}`, rounded `{rounded.xl}`, padding `{spacing.base}`, aspect-ratio `1 / 1`.

**`warranty-card`** — Promo callout for warranty + finance offers ("1y Warranty", "Meta Horizon+").
- Background `{colors.surface-soft}`, rounded `{rounded.xxl}`, padding `{spacing.xxl}`. Uses pastel-tinted variants for additional perks.

**`why-buy-tile`** — 4- 下层市场区有砖块
- Background `{colors.canvas}`, rounded `{rounded.xl}`, padding `{spacing.xxl} {spacing.xl}`, border `1px solid {colors.hairline-soft}`. Heading in `{typography.subtitle-lg}`, body in `{typography.body-sm}`.

### 输入框与表单

**`text-input`** ——标准表单字段(fower 电子邮件订阅,支持表单).
- Background `{colors.canvas}`, text `{colors.ink}`, border `1px solid {colors.hairline}`, rounded `{rounded.lg}`, padding `{spacing.md}`, height 44px.

**`text-input-focused`** ——启动状态.
- 边框切换到 `2px solid {colors.fb-blue}`.

**`text-input-error`** ——验证错误状态.
- 边框切换到 `1px solid {colors.critical-strong}`; 错误标签下方 `{colors.critical-strong}` `{typography.body-sm}`.

**`search-pill`** — Top-nav 搜索区域。
- Background `{colors.surface-soft}`, text `{colors.steel}`, typography `{typography.body-sm}`, rounded `{rounded.full}`, height 40px.

**`radio-option`** + **`radio-option-selected`** ——配置选项卡(存储,颜色变体,运算选项).
- Inactive: background `{colors.canvas}`, rounded `{rounded.lg}`, padding `{spacing.lg}`, border `1px solid rgba(10, 19, 23, 0.12)`.
- 选中: 边框切换为 `2px solid #0143b5` (深钴)——钴主题坚持到形式控制选择信号.

**`color-swatch-circle`** ——圆色/材料采摘器(Ray-Ban帧完成,玻璃色).
- 32px 直径, `{rounded.circle}`, `2px solid {colors.canvas}` 以选择表的填充颜色为环。

### 徽章状态( S)

**`badge-promo-yellow`** ——有限时段报价芯片("限时","卖").
- Background `{colors.warning}`, text `{colors.ink-deep}`, typography `{typography.caption-bold}`, rounded `{rounded.full}`, padding `4px 10px`.

**`badge-attention`** ——中优先级状态指标("几乎走光","卖快").
- Background `{colors.attention}`, text `{colors.canvas}`, typography `{typography.caption-bold}`, rounded `{rounded.full}`, padding `4px 10px`.

**`badge-success`** ——肯定地位("股权","已核实","自由航运").
- Background `{colors.success}`, text `{colors.canvas}`, typography `{typography.caption-bold}`, rounded `{rounded.full}`, padding `4px 10px`.

**`badge-critical`** ——紧急/破坏性标签("出股","断续",错误芯片).
- Background `{colors.critical}`, text `{colors.canvas}`, typography `{typography.caption-bold}`, rounded `{rounded.full}`, padding `4px 10px`.

**`promo-banner`** — Sticky full-width promotional strip ABOVE the top nav ("Get 25% off the #1 selling AI glasses").
- Background `{colors.ink-deep}` (or `{colors.warning}` for yellow promo variants), text `{colors.canvas}` (or `{colors.ink-deep}` on yellow), typography `{typography.body-sm-bold}`, padding `{spacing.md} {spacing.xl}`. Carries one-line offer copy plus an inline CTA link.

### 导航

**顶端导航( desktop)** — Sticky 白色酒吧,有类胶囊形标签, 搜索,账户,推车。
- Background `{colors.canvas}`, height ~64px with bottom `1px solid {colors.hairline-soft}`.
- 左边 : Meta 文字标记标识( E)61×14px。中心点 : pill-tab 类别导航。右侧: search-pill + circular 图标按钮(账户,推车)。

**顶端导航( 移动)** ——压缩为标志+汉堡+推车图标. Pill-tab 导航滑入下面的全屏抽屉 768px.

**宣传旗舰** ——全宽条 ABOVE 导航 限时报价.
- Background `{colors.ink-deep}` or `{colors.warning}` (yellow), text `{colors.canvas}` or `{colors.ink-deep}`, typography `{typography.body-sm-bold}`, padding `{spacing.md} {spacing.xl}`. Carries one-line offer copy + inline link.

**Breadcrumb (PDP)** — Inline path above the product hero ("Glasses › Ray-Ban Meta › Skyler (Gen 2)").
- 字体排版 `{typography.body-sm}`,在 `{colors.stone}`叶片中 `{colors.ink}`中,父链接 `{colors.steel}`.

### 标志性组件

**`hero-band-marketing`** — Full-bleed photographic hero with overlaid copy + dual-CTA pair.
- 暗色或照片背景的边际对边产品摄影。 `{typography.hero-display}` 白色,标题下方: 1- 线条字幕输入 `{typography.subtitle-md}` 接下来 `button-primary` + `button-secondary` 双人

**`product-gallery-pdp`** ——产品细节页主首屏: 4- 左侧竖立的缩略图条,大型产品图像中心, sticky 购买侧栏右。
- Thumbnails: 80×80px, `{rounded.lg}`, `{colors.surface-soft}` background, 1px `{colors.hairline-soft}` border (active border switches to `{colors.ink-deep}`).
- Main image area: ~720×720px on desktop, `{rounded.xxxl}` rounding, photographic surface.
- Sticky rail uses `card-checkout-summary`.

**`color-sku-picker-row`** ——六上网格的方形产品变体,名称+价格均低于每方.
- 平铺背景 `{colors.surface-soft}`,四舍五入 `{rounded.lg}`,图像加插 `{spacing.base}`。主动的平板边关机 `2px solid {colors.ink-deep}`。在平板下面:变种名称 `{typography.body-sm-bold}` 价格 `{typography.body-sm}`.

**`feature-icon-row`** ——四项保证福利("免费"). 2- 免费送货) 30- 日回),"无忧无虑的保修","买现在,付以后".
- 4- 柱形网格,每个单元格使用 `card-icon-feature` 界面框架加一个 32px 上行图标,头条 `{typography.subtitle-lg}`, 身体( 身体) `{typography.body-sm}`.

**`faq-accordion`** — Vertical stack of expandable Q&A items.
- Each item uses `faq-accordion-item` chrome. Question in `{typography.subtitle-lg}` left, chevron icon (`{colors.steel}`, 20px) right. Expanded answer drops in `{typography.body-md}` text below with `{spacing.base}` top padding.

**`tech-specs-table`** ——产品规格双栏钥匙/值表.
- Row layout: spec label (`{typography.body-sm-bold}` `{colors.ink}`) left, spec value (`{typography.body-sm}` `{colors.charcoal}`) right. Row separator `1px solid {colors.hairline-soft}`. Section headers in `{typography.heading-sm}` above each spec group.

**`testimonial-customer-card`** ——带有作者+引文+图片的小编辑卡.
- Background `{colors.canvas}`, rounded `{rounded.xl}`, padding `{spacing.xxl}`, border `1px solid {colors.hairline-soft}`. Avatar circle 40px, byline in `{typography.body-sm-bold}`, quote in `{typography.body-md}`.

**`footer-region`** ——腾讯多栏网站页脚.
- Background `{colors.canvas}`, top border `1px solid {colors.hairline-soft}`, padding `{spacing.section} {spacing.xxl}`. Six column groups with section headings in `{typography.body-sm-bold}` `{colors.ink}` and link lists in `{typography.body-sm}` `{colors.steel}`. Bottom row contains language picker, region selector, legal links in `{typography.caption}` `{colors.stone}`.

## 设计建议与禁忌

> **中文导读**　应用到硬件商城时，保持“明暗交替硬件摄影”的视觉层次。用于连续阅读前，先复核信息密度与主操作的可见性。



**中文初译与保留英文 · 待复核**

### 建议做法
- 准备金 `{colors.primary}` (cobalt)仅用于买入-现在的CTA——它的视觉字重之所以有意义,正是因为它没有出现在营销页面上.
- 使用 `{colors.ink-button}` (黑色)用于营销表面初级CTA。 `{colors.button-secondary}` 鬼魂的二次行动大纲
- 应用 `{rounded.full}` 每一个按钮,每一个类胶囊形,每一个徽章,每一个芯片——按钮从不平整 Meta系统
- 应用 `{rounded.xxxl}` 照片产品卡和 `{rounded.xl}` 以图示特性的牌面来维持可见的牌形对比。
- 开机 `ss01, ss02` 用于任何 Optimistic VF 朝向,没有其他的,没有一套风格
- 使用 300- 字重 `{typography.heading-md}` 编辑副标题的——它创造了品牌的标志视觉节奏,以对抗 500- 字重级的展示

### 应避免的做法
- Don't use `{colors.primary}` (cobalt) for marketing-surface primary buttons — it conflicts with Meta's brand-history positioning of black-CTA-on-white-canvas marketing.
- Don't introduce additional accent colors beyond cobalt + Oculus purple. The hardware brand is deliberately monochromatic outside its product photography.
- 药扣的角落别软化 `{rounded.full}`胶囊形是品牌标志
- 切换时不要运行特征卡—— `{rounded.xxxl}` 用于任何照片表面的最小值。
- 少来,少来 `{typography.body-md}` line-height 下级 1.50 - 负数 letter-spacing 已经收紧了度量,任何进一步的压缩中断都可以辨识。
- Don't apply heavy shadows to marketing cards. Elevation is a commerce-flow signal, not a marketing flourish.

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。



**中文初译与保留英文 · 待复核**

### 断点
| Name | Width | Key Changes |
|---|---|---|
| Mobile (small) | < 480px | Single column. Hero text drops to `{typography.display-lg}` or smaller. Pill tabs collapse into hamburger drawer. PDP gallery stacks above purchase rail; rail becomes sticky bottom bar. |
| Mobile (large) | 480 – 767px | Same as small but feature tiles render two-up. |
| Tablet | 768 – 1023px | Two-column feature grids. Pill-tab nav returns. PDP gallery + purchase rail render side-by-side at compressed proportions (~60/40). |
| Desktop | 1024 – 1359px | Full three- and four-up feature grids; full pill-tab category nav; PDP at standard 58/42 split. |
| Wide Desktop | ≥ 1360px | Same as desktop with wider hero gutters and larger product photography. |

### 触控区域
- 胶囊形按钮渲染到 40–44px 有效高度(与 14px 按钮文本 + `14px 30px` 上方为WCAG AAA。 44px 楼层。
- Circular icon buttons are 40×40px — at the AA floor; bumps to 44×44px on mobile via override.
- 彩色监视圆是 32×32px击中AAA,手表携带 12px 周围的清晰打击区(有效打击目标) ~56px).
- 格式输入提供时间 44px 高度与主按钮高度一致。

### 窄屏布局调整
- **宣传旗** 在所有断点上保持全宽; 切换到 ellipsis 使用小型移动,保留内联网支付。
- **Pill-tab 导航** 下级 768px 崩溃后会变成汉堡抽屉; 活动标签会作为封闭导航内的标签来渲染。
- **PDP 版式**: 购买摘要上方的画廊堆栈 < 1024px;摘要变成一个 sticky 底栏,价格+“加推车”按钮,位置为 < 768px。整个摘要仍可滚动于 sticky 栏。
- **特性网格** (3- 起来, 4- 上) 崩溃到 2- 上边 768–1023px 和 1- 上边 < 768px。卡片粘贴压缩从 `{spacing.xxl}` 改为: `{spacing.xl}` 现场 1- 上断点
- **Hero typography**: `{typography.hero-display}` (64px) drops to `{typography.heading-lg}` (36px) at < 768px and `{typography.heading-sm}` (24px) at < 480px.
- **Footer**: 6-column desktop layout reflows to 2-column at tablet and accordion-collapsed groups at mobile.

### 图片适配
- Product photography uses 1:1 (thumbnails, color pickers), 4:3 (PDP gallery), and 16:9 (homepage promo strips) ratios.
- 首屏摄影全能 `{rounded.xxxl}` 角;懒散的叠下.
- 产品变异图像保存 `{rounded.lg}` 缩略图横跨所有断点——它们从不全程移动.

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。



**中文初译与保留英文 · 待复核**

1. 一次关注一个组件,系统内部一致性很高——小精度胜复合.
2. 直接引用组件名称和符号( Q)`{colors.primary}`, `{component-name}-pressed`, `{rounded.full}`)——不要用句子解释.
3. 运行 `npx @google/design.md lint DESIGN.md` 编辑后,可以捕捉断裂的参考文献,对比问题,孤信.
4. Add new variants as separate `components:` entries (`-pressed`, `-disabled`, `-focused`) — do not bury them inside prose.
5. 默认为 `{typography.body-md}` 身体和身体的 `{typography.subtitle-lg}` 标题下移到 `hero-display → display-lg → heading-lg → heading-md → heading-sm`.
6. Keep `{colors.primary}` (cobalt) scarce. If it appears outside the buy-now flow on a viewport, ask whether the surface really needs to look like a checkout panel.
7. 胶囊形形状的按钮( $`{rounded.full}`总是; 平方按钮在此设计语言中表示“ 第三方部件” , 并且应当从任何工作表面过滤出来 。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。



**中文初译与保留英文 · 待复核**

- Selected/checked states for non-button form controls (toggle, multi-select) were not visible on the captured surfaces — implement following the cobalt-on-white pattern from `radio-option-selected`.
- Animation/transition timings are not extracted; recommend 150–250ms ease-out for primary surface transitions and 300ms ease-in-out for accordion expand/collapse.
- 页面底色,表面,墨水,细边线的具体暗模符号值没有定义;品牌没有在这些商业页面上浮出一个已公布的暗模符号集.
- 贴纸装饰性纸币在附属卡片(软粉红,冰蓝,薄荷)内出现视觉,但并未正式化——把它们当作图片内容,而不是系统颜色.

## 设计词元原值

```yaml
---
version: alpha
name: Meta-design-analysis
description: Meta's design system spans hardware commerce (Quest VR, Ray-Ban Meta AI glasses) and brand surfaces with a confident product-merchandising voice. The system pairs a stark white canvas with full-bleed photographic product cards, a confident Optimistic VF wordmark/headline face, dual-CTA hero patterns (black primary + outlined secondary), and a saturated cobalt blue (#0064E0) for in-product purchase actions. Pill-shaped 100px-radius buttons, generous 24-32px card rounding, and tight three-tier text hierarchy carry across homepage, product detail (PDP), buy-now configurator, and accessory subpages.

colors:
  primary: "#0064e0"
  primary-deep: "#0457cb"
  primary-soft: "#0091ff"
  on-primary: "#ffffff"
  ink-button: "#000000"
  on-ink-button: "#ffffff"
  fb-blue: "#1876f2"
  meta-link: "#385898"
  oculus-purple: "#a121ce"
  success: "#31a24c"
  success-bg: "#24e400"
  attention: "#f2a918"
  warning: "#f7b928"
  warning-bg: "#ffe200"
  critical: "#e41e3f"
  critical-strong: "#f0284a"
  canvas: "#ffffff"
  surface-soft: "#f1f4f7"
  ink-deep: "#0a1317"
  ink: "#1c1e21"
  charcoal: "#444950"
  slate: "#4b4c4f"
  steel: "#5d6c7b"
  stone: "#8595a4"
  hairline: "#ced0d4"
  hairline-soft: "#dee3e9"
  disabled-text: "#bcc0c4"

typography:
  hero-display:
    fontFamily: Optimistic VF
    fontSize: 64px
    fontWeight: 500
    lineHeight: 1.16
    fontFeature: "ss01, ss02"
  display-lg:
    fontFamily: Optimistic VF
    fontSize: 48px
    fontWeight: 500
    lineHeight: 1.17
    fontFeature: "ss01, ss02"
  heading-lg:
    fontFamily: Optimistic VF
    fontSize: 36px
    fontWeight: 500
    lineHeight: 1.28
    fontFeature: "ss01, ss02"
  heading-md:
    fontFamily: Optimistic VF
    fontSize: 28px
    fontWeight: 300
    lineHeight: 1.21
    fontFeature: "ss01, ss02"
  heading-sm:
    fontFamily: Optimistic VF
    fontSize: 24px
    fontWeight: 500
    lineHeight: 1.25
    fontFeature: "ss01, ss02"
  subtitle-lg:
    fontFamily: Optimistic VF
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.44
  subtitle-md:
    fontFamily: Optimistic VF
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.44
  body-md-bold:
    fontFamily: Optimistic VF
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.50
    letterSpacing: -0.16px
  body-md:
    fontFamily: Optimistic VF
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.50
    letterSpacing: -0.16px
  body-sm-bold:
    fontFamily: Optimistic VF
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.43
    letterSpacing: -0.14px
  body-sm:
    fontFamily: Optimistic VF
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
    letterSpacing: -0.14px
  caption-bold:
    fontFamily: Optimistic VF
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1.33
  caption:
    fontFamily: Optimistic VF
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.33
  button-md:
    fontFamily: Optimistic VF
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.43
    letterSpacing: -0.14px
  link-md:
    fontFamily: Optimistic VF
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.50
    letterSpacing: -0.16px

rounded:
  xs: 2px
  sm: 4px
  md: 6px
  lg: 8px
  xl: 16px
  xxl: 24px
  xxxl: 32px
  feature: 40px
  full: 100px
  circle: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 10px
  md: 12px
  base: 16px
  lg: 20px
  xl: 24px
  xxl: 32px
  xxxl: 40px
  section-sm: 48px
  section: 64px
  section-lg: 80px
  hero: 120px

components:
  button-primary:
    backgroundColor: "{colors.ink-button}"
    textColor: "{colors.on-ink-button}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "14px 30px"
  button-primary-pressed:
    backgroundColor: "{colors.charcoal}"
    textColor: "{colors.on-ink-button}"
  button-primary-disabled:
    backgroundColor: "{colors.disabled-text}"
    textColor: "{colors.canvas}"
  button-buy-cta:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "14px 30px"
  button-buy-cta-pressed:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.on-primary}"
  button-secondary:
    backgroundColor: "transparent"
    textColor: "{colors.ink-deep}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "12px 28px"
    border: "2px solid {colors.ink-deep}"
  button-ghost:
    backgroundColor: "transparent"
    textColor: "{colors.ink-deep}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "10px 22px"
    border: "2px solid rgba(10, 19, 23, 0.12)"
  button-pill-tab:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm-bold}"
    rounded: "{rounded.full}"
    padding: "8px 16px"
    border: "1px solid {colors.hairline}"
  button-pill-tab-active:
    backgroundColor: "{colors.ink-deep}"
    textColor: "{colors.canvas}"
  button-icon-circular:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.circle}"
    size: 40px
  card-product-feature:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xxxl}"
    padding: "{spacing.xxl}"
    border: "1px solid {colors.hairline-soft}"
  card-feature-photo:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xxxl}"
    padding: "0"
    border: "none"
  card-promo-strip:
    backgroundColor: "{colors.ink-deep}"
    textColor: "{colors.canvas}"
    rounded: "{rounded.xxxl}"
    padding: "{spacing.section}"
  card-icon-feature:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xl}"
  card-checkout-summary:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xl}"
    border: "1px solid {colors.hairline-soft}"
    shadow: "rgba(20, 22, 26, 0.3) 0px 1px 4px 0px"
  product-thumbnail:
    backgroundColor: "{colors.surface-soft}"
    rounded: "{rounded.xl}"
    padding: "{spacing.base}"
    aspect-ratio: "1 / 1"
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.lg}"
    padding: "{spacing.md}"
    border: "1px solid {colors.hairline}"
    height: 44px
  text-input-focused:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    border: "2px solid {colors.fb-blue}"
  text-input-error:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    border: "1px solid {colors.critical-strong}"
  search-pill:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.steel}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.full}"
    padding: "{spacing.md} {spacing.lg}"
    height: 40px
  radio-option:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
    border: "1px solid rgba(10, 19, 23, 0.12)"
  radio-option-selected:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    border: "2px solid #0143b5"
  color-swatch-circle:
    rounded: "{rounded.circle}"
    size: 32px
    border: "2px solid {colors.canvas}"
  badge-promo-yellow:
    backgroundColor: "{colors.warning}"
    textColor: "{colors.ink-deep}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  badge-attention:
    backgroundColor: "{colors.attention}"
    textColor: "{colors.canvas}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  badge-success:
    backgroundColor: "{colors.success}"
    textColor: "{colors.canvas}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  badge-critical:
    backgroundColor: "{colors.critical}"
    textColor: "{colors.canvas}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  promo-banner:
    backgroundColor: "{colors.ink-deep}"
    textColor: "{colors.canvas}"
    typography: "{typography.body-sm-bold}"
    padding: "{spacing.md} {spacing.xl}"
  faq-accordion-item:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xl}"
    border: "1px solid {colors.hairline-soft}"
  why-buy-tile:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xxl} {spacing.xl}"
    border: "1px solid {colors.hairline-soft}"
  warranty-card:
    backgroundColor: "{colors.surface-soft}"
    rounded: "{rounded.xxl}"
    padding: "{spacing.xxl}"
  footer-region:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.steel}"
    typography: "{typography.body-sm}"
    padding: "{spacing.section} {spacing.xxl}"
    border: "1px solid {colors.hairline-soft}"
  hero-band-marketing:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.canvas}"
    typography: "{typography.hero-display}"
    rounded: "{rounded.xxxl}"
    padding: "{spacing.section-lg}"
  product-gallery-pdp:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xxxl}"
    padding: "{spacing.base}"
  color-sku-picker-row:
    backgroundColor: "{colors.surface-soft}"
    rounded: "{rounded.lg}"
    padding: "{spacing.base}"
  feature-icon-row:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xl}"
    border: "1px solid {colors.hairline-soft}"
  tech-specs-table:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
    border: "1px solid {colors.hairline-soft}"
  testimonial-customer-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xxl}"
    border: "1px solid {colors.hairline-soft}"
---
```
