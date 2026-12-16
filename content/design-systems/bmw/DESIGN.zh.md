# BMW · 设计规范

**中文导读与初译**　按主题对应英文主稿。技术字面量、表格和难以确认的段落保留英文。译文待人工校订。

## 概览

> **中文导读**　白底车型信息与实景图分栏排列，用蓝色操作键引导比较和预约。



**中文初译与保留英文 · 待复核**

BMW's corporate site carries a far more **measured, corporate-automotive** interface than its motorsport-bombastic cousin BMW M. The atmosphere is light: `{colors.canvas}` (#ffffff) is the base surface, `{colors.surface-card}` (#fafafa) carries the soft-grey card plates, and dark navy `{colors.surface-dark}` (#1a2129) appears only inside hero bands — one per page, framing the lead model render.

Type runs BMW's licensed **BMW Type Next Latin** at two weights: heavy 700 (display + button + nav) and Light 300 (body + secondary copy). That contrast — heavy display next to thin paragraph — is the editorial signature, channeling the brand's "European-engineered" voice. Weight 500 is deliberately absent; weight 400 only appears on caption and nav-link in neutral utility contexts.

The brand action color, **BMW corporate blue** (`{colors.primary}` — #1c69d4), works alone across every primary CTA — buttons are **rectangular, 0px corner**, with white type. The site rotates a blue-button + dark-navy-hero combination across page rhythm. The M tricolor stripe (`{colors.m-blue-light}` → `{colors.m-blue-dark}` → `{colors.m-red}`) only appears in motorsport contexts and as M-model badges/dividers — never in the corporate site's main language.

配置和预留流在同一系统之上增加了一个经销商-侧式存货UI——滤镜芯片,模版卡,价格表,但打字和颜色保持不变;只有密度上升.

**关键特征 :**
- Light `{colors.canvas}` is the base surface; dark navy `{colors.surface-dark}` appears only inside hero bands — page rhythm relies on contrast.
- BMW corporate blue (`{colors.primary}` — #1c69d4) acts as the single primary action color.
- BMW Type Next Latin: 字重 700 显示与字重 300 身体是签名。
- 按钮是 **长方形, 0px 半径** ——企业方言,与M's sportier radi相区别.
- 模式牌以 4- 上层或 5- 上网格无细边线边界或仅最小边框——仅白板+照片+标题.
- 摄影(模型制作)坐落在环境里,没有影子——深度完全来自颜色-块对比.
- 红色 stripe 仅出现在M型模式背景下,而不是公司语言的一部分。
- Section rhythm holds at `{spacing.section}` (80px) for every major band.

## 配色

> **中文导读**　先看主色 `#1c69d4`，再对照以下色值在背景、文字和操作中的分工。`primary`（#1c69d4）、`primary-active`（#0653b6）、`primary-disabled`（#d6d6d6）、`ink`（#262626）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#1c69d4` | `主要操作` |
| `primary-active` | `#0653b6` | `主要操作` |
| `primary-disabled` | `#d6d6d6` | `主要操作` |
| `ink` | `#262626` | `文字与图形` |
| `body` | `#3c3c3c` | `正文` |
| `body-strong` | `#1a1a1a` | `正文` |
| `muted` | `#6b6b6b` | `次要信息` |
| `muted-soft` | `#9a9a9a` | `次要信息` |
| `hairline` | `#e6e6e6` | `细边线` |
| `hairline-strong` | `#cccccc` | `细边线` |
| `canvas` | `#ffffff` | `画布` |
| `surface-soft` | `#f7f7f7` | `界面表面` |
| `surface-card` | `#fafafa` | `界面表面` |
| `surface-strong` | `#ebebeb` | `界面表面` |
| `surface-dark` | `#1a2129` | `界面表面` |
| `surface-dark-elevated` | `#262e38` | `界面表面` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-dark-soft` | `#bbbbbb` | `对应背景上的前景色` |
| `m-blue-light` | `#0066b1` | `专用色，参照下文` |
| `m-blue-dark` | `#1c69d4` | `专用色，参照下文` |
| `m-red` | `#e22718` | `专用色，参照下文` |
| `success` | `#22c55e` | `成功` |
| `warning` | `#f59e0b` | `警告` |
| `error` | `#dc2626` | `错误` |

**中文初译与保留英文 · 待复核**

### 品牌色与强调色
- **BMW 蓝色( 初级)** (`{colors.primary}` — #1c69d4: 单品牌动作颜色. 全部主CTA,"Learn More"链接前缀(蓝色文本),. nav-link 状态。按下 转换为 `{colors.primary-active}` (#0653b6).
- **M 蓝光** (`{colors.m-blue-light}` — #0066b1) + **M 蓝色暗色** (`{colors.m-blue-dark}` — #1c69d4) + **M 红色** (`{colors.m-red}` — #e22718: M 彩色调 stripe ——只出现在公司网站的M型版面和"M"徽章上,从未作为CTA的颜色.

### 界面表面
- **页面底色** (`{colors.canvas}` — #ffffff:默认页面表面.
- **表面软** (`{colors.surface-soft}` — #f7f7f7:脚步和子导航带的软灰色.
- **表面卡片** (`{colors.surface-card}` — #fafafa: 样卡照片块后面的灯牌.
- **表面坚固** (`{colors.surface-strong}` — #ebebeb:一种稍重的灰色用作分区分解器.
- **表面暗色( T)** (`{colors.surface-dark}` — #1a2129: 暗海军为首屏乐队和大型暗CTA. 并非纯黑色——携带暖气底质.
- **表面暗线** (`{colors.surface-dark-elevated}` — #262e38:一步轻一点,用于暗首屏顶上嵌入的牌.

### Hairlines
- **Hairline** (`{colors.hairline}` — #e6e6e6): The 1px divider — input outline, configurator card outline, table separator.
- **Hairline Strong** (`{colors.hairline-strong}` — #cccccc): A more visible 1px outline — disabled secondary buttons, emphasized table border.

### 文字颜色
- **墨水( 墨水 )** (`{colors.ink}` — #262626:所有显示和主文本,不纯黑色——柔软的反对摄影.
- **体质** (`{colors.body}` — #3c3c3c: 默认运行的文本.
- **强体** (`{colors.body-strong}` — #1a1a1a:强调段落和主文。
- **静音** (`{colors.muted}` — #6b6b6b:页脚链接,面包屑,标题.
- **静音软体** (`{colors.muted-soft}` — #9a9a9a: 已禁用文本, fine-print 法律上说。
- **小学** (`{colors.on-primary}` — #ffffff:蓝色按钮上的白色文字.
- **黑暗时** (`{colors.on-dark}` — #ffffff: 黑首屏乐队的白文本.
- **暗软** (`{colors.on-dark-soft}` — #bbbbbb: 暗带上稍微微微声的白文本的二次文本.

### 语义色
- **成功** (`{colors.success}` — #22c55e:确认消息和"可用"指标.
- **Warning** (`{colors.warning}` — #f59e0b): Warning callouts.
- **错误** (`{colors.error}` — #dc2626:验证错误.

## 字体排版

> **中文导读**　标题样张使用 `'BMW Type Next Latin', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif`，字号 `64px`，字重 `700`，行高 `1.05`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `'BMW Type Next Latin', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif` | `64px` | `700` | `1.05` | `0` |
| `display-lg` | `'BMW Type Next Latin', sans-serif` | `48px` | `700` | `1.1` | `0` |
| `display-md` | `'BMW Type Next Latin', sans-serif` | `32px` | `700` | `1.15` | `0` |
| `display-sm` | `'BMW Type Next Latin', sans-serif` | `24px` | `700` | `1.25` | `0` |
| `title-lg` | `'BMW Type Next Latin', sans-serif` | `20px` | `700` | `1.3` | `0` |
| `title-md` | `'BMW Type Next Latin', sans-serif` | `18px` | `700` | `1.4` | `0` |
| `title-sm` | `'BMW Type Next Latin', sans-serif` | `16px` | `700` | `1.4` | `0` |
| `body-md` | `'BMW Type Next Latin', sans-serif` | `16px` | `300` | `1.55` | `0` |
| `body-sm` | `'BMW Type Next Latin', sans-serif` | `14px` | `300` | `1.55` | `0` |
| `caption` | `'BMW Type Next Latin', sans-serif` | `12px` | `400` | `1.4` | `0.5px` |
| `label-uppercase` | `'BMW Type Next Latin', sans-serif` | `13px` | `700` | `1.3` | `1.5px` |
| `button` | `'BMW Type Next Latin', sans-serif` | `14px` | `700` | `1.0` | `0.5px` |
| `nav-link` | `'BMW Type Next Latin', sans-serif` | `14px` | `400` | `1.4` | `0.3px` |

**中文初译与保留英文 · 待复核**

### 字体族
系统运行 **BMW Type Next Latin** 中,两个切数:正则(显示 + UI 标签)和 **BMW Type Next Latin 光线** (body + 二次复制) 倒数堆叠 : `system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif`.

显示/ 身体分割功能 :
- BMW Type Next Latin (700) 显示头条、按钮标签、导航链接
- BMW Type Next Latin 轻( L)300) 段落,说明性副本
- BMW Type Next Latin (400——标题,中性 nav-link 语境

This three-way split mirrors BMW M's — corporate and the M sub-brand share the same typographic DNA; only the weight/size ratios differ.

### 字号层级

| Token | Size | Weight | Line Height | Letter Spacing | Use |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 64px | 700 | 1.05 | 0 | Hero h1 ("iX3", model name) |
| `{typography.display-lg}` | 48px | 700 | 1.1 | 0 | Section heads |
| `{typography.display-md}` | 32px | 700 | 1.15 | 0 | Sub-section heads |
| `{typography.display-sm}` | 24px | 700 | 1.25 | 0 | CTA-band headlines |
| `{typography.title-lg}` | 20px | 700 | 1.3 | 0 | Card group titles |
| `{typography.title-md}` | 18px | 700 | 1.4 | 0 | Model card title, intro paragraphs |
| `{typography.title-sm}` | 16px | 700 | 1.4 | 0 | Inventory card title, list label |
| `{typography.body-md}` | 16px | 300 (Light) | 1.55 | 0 | Default body — BMW Type Next Latin Light |
| `{typography.body-sm}` | 14px | 300 (Light) | 1.55 | 0 | Footer body, fine-print |
| `{typography.caption}` | 12px | 400 | 1.4 | 0.5px | Photo captions, meta |
| `{typography.label-uppercase}` | 13px | 700 | 1.3 | 1.5px | "LEARN MORE" inline links, category tabs |
| `{typography.button}` | 14px | 700 | 1.0 | 0.5px | Standard CTA button label |
| `{typography.nav-link}` | 14px | 400 | 1.4 | 0.3px | Top-nav menu items |

### 原则
- The **700/300 contrast** is the editorial signature. Weight 500 is absent from the system.
- **No negative letter-spacing** — BMW Type Next Latin works on a wide body, so tracking stays at default. Apple/Cal.com-style tightening reads off-brand here.
- **UPPERCASE 内置链接** ——"LEARN More"风格的CTA运行大写与 1.5px 追踪,"机器精度"的声音
- **字重 400 住在一条狭窄的路** - 仅说明和 nav-link,两个中性效用角色。

### 替代字体
BMW Type Next Latin 是一个许可的 BMW 类型。开源选项 :
- **Inter** (variable) — close match at weight 700/300. Leave letter-spacing at 0.0em.
- **萨伊拉凝固** - 稍微压缩一点 BMW 类型感觉。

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
| `section` | `80px` |

**中文初译与保留英文 · 待复核**

### 间距系统
- **基部单位:** 8px.
- **脚本 :** `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 24px · `{spacing.xl}` 32px · `{spacing.xxl}` 48px · `{spacing.section}` 80px.
- **Section padding:** `{spacing.section}` (80px) for every major editorial band.
- **内部卡片 padding:** `{spacing.lg}` (24px),用于模型和特征卡.

### 网格与容器
- **最大内容 width:** ~1440px center-aligned.
- **编辑机构:** 单人 12- 列网格 - 列网格 - Colind grade.
- **Model card grids:** 4-up or 5-up at desktop, 2-up at tablet, 1-up on mobile.
- **配置目录网格 :** 3- 上滤波器行+ 4- 车卡,密集布局。

### 留白规则
BMW白空间策略比 BMW M运动-动力-格伦迪耶——公司方面更受公用事业驱动。 80px (不是M的吗? 96px。卡片贴纸是 24px (不是M的吗? 32px。页面密度较大,更能发挥经销商的作用。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。



**中文初译与保留英文 · 待复核**

| Level | Treatment | Use |
|---|---|---|
| Flat | No shadow, no border | Body, top nav, footer, hero bands |
| Soft hairline | 1px `{colors.hairline}` border | Configurator option tile, table divider |
| Card surface | `{colors.surface-card}` background — no shadow | Model card photo plate |
| Photographic | Edge-to-edge photography | Hero band, model renders |

系统从未使用投影. 深度完全来自(a)色块对比(浅页面底色对暗首屏)和(b)摄影主题+照明.

### 装饰性深度
- **`m-stripe-divider`** — a 4px- 全部水平三色 stripe (`{colors.m-blue-light}` → `{colors.m-blue-dark}` → `{colors.m-red}`),仅在M型型背景,运动徽章,或作为M型相关区块划分器,不参与主要企业流.
- **Photographic depth** — full-bleed vehicle photography (lighting + subject) does the work chrome would otherwise do.

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（2px）、`sm`（4px）、`md`（8px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `2px` |
| `sm` | `4px` |
| `md` | `8px` |
| `lg` | `12px` |
| `pill` | `9999px` |
| `full` | `9999px` |

**中文初译与保留英文 · 待复核**

### 圆角层级

| Token | Value | Use |
|---|---|---|
| `{rounded.none}` | 0px | Every button, card, input, configurator chip — the dominant radius |
| `{rounded.xs}` | 2px | Very small badges, very rare |
| `{rounded.sm}` | 4px | Small inline button (rare) |
| `{rounded.md}` | 8px | Mobile-only collapse cards (rare) |
| `{rounded.lg}` | 12px | Very rare — modal/dialog corners |
| `{rounded.pill}` | 9999px | Filter chips in some contexts (rare) |
| `{rounded.full}` | 9999px / 50% | Avatar, circular icon button |

半径等级为二进制 : **长方形的,所有的一切, circular 仅用于图标按钮。** 明显偏离了柔软的萨阿斯方言 Apple 或 Cal.com - 更接近于 BMW 企业-自主化的"工程精度"语音.

### 图片形状
- 首屏摄影在 16:9 或 21:9 电影比例。
- 模特卡片照片坐着 16:10,边缘对边缘 `{rounded.none}` 转角
- 配置车让坐落在白色的工作室背景上,全色的硅光可见.

## 组件与状态

> **中文导读**　以 `top-nav` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“预约试驾”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `top-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.nav-link} · 高度 64px` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.none} · 内边距 14px 32px · 高度 48px` |
| `button-primary-active` | `背景色 {colors.primary-active} · 文字色 {colors.on-primary} · 圆角 {rounded.none}` |
| `button-primary-disabled` | `背景色 {colors.primary-disabled} · 文字色 {colors.muted} · 圆角 {rounded.none}` |
| `button-secondary` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.none} · 内边距 13px 31px · 高度 48px` |
| `button-secondary-on-dark` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.button} · 圆角 {rounded.none} · 内边距 13px 31px` |
| `button-text-link` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.label-uppercase}` |
| `text-link` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.body-md}` |
| `hero-band-dark` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.display-xl} · 内边距 80px` |
| `hero-photo-band` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-lg} · 内边距 80px` |
| `model-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.title-md} · 圆角 {rounded.none} · 内边距 24px` |
| `model-card-photo` | `背景色 {colors.surface-card} · 圆角 {rounded.none}` |
| `feature-photo-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.title-md} · 圆角 {rounded.none} · 内边距 24px` |
| `spec-cell` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.display-sm} · 圆角 {rounded.none} · 内边距 24px` |
| `inventory-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.title-sm} · 圆角 {rounded.none} · 内边距 16px` |
| `filter-chip` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.caption} · 圆角 {rounded.none} · 内边距 8px 14px` |
| `filter-chip-active` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 圆角 {rounded.none}` |
| `configurator-option-tile` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.none} · 内边距 16px 24px` |
| `configurator-option-tile-selected` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.none} · 内边距 15px 23px` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.none} · 内边距 14px 16px · 高度 48px` |
| `cookie-consent-card` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.body-sm} · 圆角 {rounded.none} · 内边距 24px` |
| `category-tab` | `背景色 transparent · 文字色 {colors.muted} · 排版 {typography.label-uppercase} · 圆角 {rounded.none}` |
| `category-tab-active` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.label-uppercase} · 圆角 {rounded.none}` |
| `m-stripe-divider` | `背景色 transparent · 圆角 {rounded.none}` |
| `cta-band-photo` | `背景色 {colors.surface-dark} · 文字色 {colors.on-dark} · 排版 {typography.display-md} · 内边距 80px` |
| `footer` | `背景色 {colors.surface-soft} · 文字色 {colors.body} · 排版 {typography.body-sm} · 内边距 64px` |

**中文初译与保留英文 · 待复核**

### 顶端导航

**`top-nav`** — A white sticky nav bar pinned to the top of the page. 64px tall, `{colors.canvas}` background. Left: BMW circular badge logo; center: primary horizontal menu (Models, Next Generation, Pre-Owned, Dealers, Test Drive); right: cart icon, language picker, profile. Menu items render in `{typography.nav-link}` (14px / 400 / 0.3px tracking).

### 按钮

**`button-primary`** — The signature primary CTA. Background `{colors.primary}` (BMW Blue #1c69d4), text `{colors.on-primary}`, type `{typography.button}` (BMW Type Next Latin 14px / 700 / 0.5px tracking), padding 14px × 32px, height 48px, rounded `{rounded.none}` (0px — rectangular). Press state: `button-primary-active` shifts to `{colors.primary-active}`.

**`button-secondary`** ——带有细边线大纲的白色按钮。背景 `{colors.canvas}`文本中,请输入 `{colors.ink}`, 1px `{colors.hairline-strong}` 边框,同一加载+高度+半径。

**`button-secondary-on-dark`** — Used over a dark hero band. Background transparent, text `{colors.on-dark}`, 1px `{colors.on-dark}` border, same rectangular shape.

**`button-text-link`** 中, 包含 UPPERCASE 字母间距链接。没有背景、 文本 `{colors.ink}`类型 `{typography.label-uppercase}` (13px / 700 / 1.5px 。读作“LEARN More”,终止于 `›` 谢夫龙.

**`text-link`** ——内线链接 内线复制体. `{colors.ink}` 文本,默认时不下划线;下划线。

### 卡片与容器

**`hero-band-dark`** — Full-width dark navy hero. Background `{colors.surface-dark}`, text `{colors.on-dark}`, vertical padding `{spacing.section}` (80px). Centered: model name in `{typography.display-xl}` (64px / 700) + sub-headline + vehicle render (right-aligned or below). A single `{component.button-primary}` (blue) or `{component.button-secondary-on-dark}`.

**`hero-photo-band`** - 轻彩画模型展示乐队。 `{colors.canvas}`文本中,请输入 `{colors.ink}`。车辆渲染取宽度;右或下方,一个头条+两个链接CTA+子塔格。

**`model-card`** — Used in 4-up or 5-up model card grids on the homepage ("BMW iX3", "BMW iX", "BMW 5 Series"). Background `{colors.canvas}`, rounded `{rounded.none}`, padding `{spacing.lg}` (24px). Contents: model render at the top (`{component.model-card-photo}` on `{colors.surface-card}`), model name in `{typography.title-md}` (18px / 700) below, a one-line tagline in `{typography.body-sm}` (14px / 300), and a `{component.button-text-link}` ("LEARN MORE ›").

**`model-card-photo`** — The card's photo plate. Background `{colors.surface-card}` (#fafafa — soft grey), rounded `{rounded.none}`, vehicle render in full silhouette. Zero padding — the photo runs edge-to-edge.

**`feature-photo-card`** ——一张特色/生活方式卡。 `{colors.canvas}`, 编译 `{spacing.lg}`. 16:9 照片在顶部, `{typography.title-md}` 头条+身体摘录如下.

**`spec-cell`** — A technical spec cell (model detail page). Transparent background, separated by hairline dividers. Value on top (`{typography.display-sm}` 24px / 700), label below (`{typography.label-uppercase}`).

### 库存配置( C)

**`inventory-card`** ——每辆车一张卡,在经销商库存页上。 `{colors.canvas}`, 编译 `{spacing.md}` (16px),四舍五入 `{rounded.none}`,车顶上方的车辆照片,型号+变种名称+价格+下面的"维尤"链接.

**`filter-chip`** + **`filter-chip-active`** — Inventory filter chips (model, year, price range). Inactive: background `{colors.canvas}`, 1px `{colors.hairline-strong}` border, text `{colors.ink}`, type `{typography.caption}`. Active: background `{colors.ink}`, text `{colors.on-dark}`. Padding 8px × 14px, radius `{rounded.none}`.

**`configurator-option-tile`** + **`configurator-option-tile-selected`** — Configurator selection cell (color, wheels, upholstery). Inactive: background `{colors.canvas}`, 1px hairline. Selected: 2px `{colors.primary}` border. Padding 16px × 24px, radius `{rounded.none}`.

### 输入框与表单

**`text-input`** ——标准文本输入。背景 `{colors.canvas}`文本中,请输入 `{colors.ink}`类型 `{typography.body-md}`,四舍五入 `{rounded.none}` (0px), 贴 14px × 16px高度( 高度) 48px, 1px 细边线边界,在焦点上,边界厚至墨水.

**`cookie-consent-card`** — Cookie banner. Background `{colors.canvas}`, 1px hairline, padding `{spacing.lg}` (24px), `{typography.body-sm}` (14px / 300 — Light even in legal copy).

### 标签/ 标签

**`category-tab`** + **`category-tab-active`** - 类别 sub-nav。不活动 : transparent + `{colors.muted}` UPPERCASE标签。 transparent + `{colors.ink}` 上层标签 + 2px 墨水下划线 12px 垂直粘贴,无水平半径。

### 品牌签名

**`m-stripe-divider`** — A 4px- 全部水平三色 stripe (`{colors.m-blue-light}` → `{colors.m-blue-dark}` → `{colors.m-red}`),仅在M型模式背景,运动徽章,或作为M型相关区块划分器中,没有来自公司主流;在M型模式细节页和M型性能徽章中,它扮演着内在划分器的角色.

### 中导/页脚

**`cta-band-photo`** — A pre-footer "Discover the New iX3"-style band. Background `{colors.surface-dark}` with a full-bleed vehicle photo. Centered headline in `{typography.display-md}` (32px / 700) + a single `{component.button-secondary-on-dark}`. 80px padding.

**`footer`** ——收尾软灰色页脚。背景 `{colors.surface-soft}` (#f7f7f7 ——不是纯白——软灰色),文本 `{colors.body}`. A 4-列链接列表:模型/服务/交易商/左右。垂直编目 64px。下面,一个版权线,在 `{typography.body-sm}` 配合 `{colors.muted}`.

## 设计建议与禁忌

> **中文导读**　应用到车型目录时，保持“蓝白分栏汽车画册”的视觉层次。用于密集日志前，先复核信息密度与主操作的可见性。



**中文初译与保留英文 · 待复核**

### 建议做法
- 每一页都坐着 `{colors.canvas}` (纯白色); 储备 `{colors.surface-dark}` 仅限首屏乐队
- 与初级CTA对等 `{colors.primary}` (BMW 蓝色)+ `{colors.on-primary}` 白文本 + 颜色 `{rounded.none}` 0px 角——公司签名.
- 设置显示头条 BMW Type Next Latin 700 和身体在光线中 300。对比是不容谈判的。
- 使用UPPERCASE字母空格链接,如"LEARN More"作为内置的CTA.
- 将模范卡片的照片放在上面 `{colors.surface-card}` 标题下方——标准 BMW 公司模式。
- 节奏保持在 `{spacing.section}` (80px) ——比 BMW M's 96px.
- 保留 M 三角色 stripe 用于M型型环境与运动运动分机.

### 应避免的做法
- Don't add a brand color other than blue — BMW Blue is the only primary action color.
- Don't use pill or rounded buttons — `{rounded.none}` (0px) rectangular IS the brand button.
- Don't drop display weight to 500 — the system uses 700 / 400 / 300; 500 is absent.
- Don't bold body type — Light 300 is the BMW corporate editorial voice.
- Don't add drop shadows to cards — depth comes from photo + color-block contrast.
- 光线-暗首屏_光线特性_深CTA_轻脚旋转需要通过连续两个波段重复相同的表面模式.
- Don't use the M tricolor stripe as a CTA fill — divider/accent role only.
- Don't mix languages in a single page — UI language must stay consistent.

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。



**中文初译与保留英文 · 待复核**

### 断点

| Name | Width | Key Changes |
|---|---|---|
| Mobile | < 768px | Hamburger nav; hero h1 64→40px; model card grid 1-up; configurator filter chips 2-up; footer 4 col → 1 col |
| Tablet | 768–1024px | Top nav narrows, secondary menu hides under "More"; model card 2-up; inventory 2-up |
| Desktop | 1024–1440px | Full top-nav; 4-up or 5-up model card grid; inventory 3-up; full configurator UI |
| Wide | > 1440px | Same as desktop, content fixed at 1440px; gutters absorb the rest |

### 触控区域
- `{component.button-primary}` minimum 48 × 48px — above WCAG AAA (44 × 44).
- `{component.text-input}` 高度( E) 48px.
- 分类标签运行 12px 垂直粘贴, 给出有效的水龙头区域 > 44px.

### 窄屏布局调整
- 顶部的导航崩溃到下面的汉堡 768px;菜单作为全屏工作表打开。
- 首屏乐队的内部布局降为单列.
- Model card grid 4-up/5-up → 2-up → 1-up.
- 配置器过滤芯片行在移动上横向滚动.
- M 彩色调 stripe 留在原点 4px 高度跨越每一个断点。

### 图片适配
- 模型在每个断点都使尺度保持原生的侧面比率。
- 首屏摄影可能转向移动上更垂直的作物(艺术方向).
- 车辆库存照片可能从 16:9 改为: 4:3 手机上,我刚从电话里找到的

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。



**中文初译与保留英文 · 待复核**

1. 聚焦于单个组件。 直接引用其 YAML 密钥( Q)`{component.model-card}`, `{component.button-primary}`).
2. New components default to `{rounded.none}` (0px). Use `{rounded.full}` only for circular icon buttons.
3. 备选案文(`-active`, `-disabled`, `-selected`) 以单独条目的形式在 `components:` 块。
4. `{token.refs}` 到处都是,从不内含六分法。
5. Hover state is never documented. Only Default and Active/Pressed states.
6. Display headlines stay BMW Type Next Latin 700; body stays Light 300; the trio is fixed.
7. 将UI字符串保持为单一语言——匹配页面的语境.

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。



**中文初译与保留英文 · 待复核**

- BMW Type Next Latin 已获得许可的 BMW 而不作为公共网页字体发布; Inter 重量 700/300 以替代方式记录。
- 动画和过渡时间(配置色交换,模型卡悬浮-回光)在此不在范围.
- 表格验证状态超出 `{component.text-input}` 焦点没有被提取——错误/成功状态需要专用的表格页。
- 经销商盘点子域与主要公司网站共享打字和颜色;只有UI密度上升(过滤器,表格,价格).
- 饼干同意覆覆可以吞噬部分首屏——主角乐队内容可能没有完全捕捉到.
- M 彩色调 stripe 公司网站似乎很少出现; 整个运动场环境都存在于 BMW M 网站。

## 设计词元原值

```yaml
---
version: alpha
name: BMW-design-analysis
description: BMW's corporate site — distinct from BMW M's motorsport-bombastic variant, this is a measured and settled corporate-automotive interface. On a light (cream-tinted white) canvas, BMW corporate blue (#1c69d4) carries every primary CTA; dark navy hero bands frame model photography. BMW Type Next Latin sets the entire hierarchy on two weights — heavy 700 display and Light 300 body. Configuration and reservation flows ride a card-based 4-up grid, where each card holds a model render, a name, and a "Learn More" link.

colors:
  primary: "#1c69d4"
  primary-active: "#0653b6"
  primary-disabled: "#d6d6d6"
  ink: "#262626"
  body: "#3c3c3c"
  body-strong: "#1a1a1a"
  muted: "#6b6b6b"
  muted-soft: "#9a9a9a"
  hairline: "#e6e6e6"
  hairline-strong: "#cccccc"
  canvas: "#ffffff"
  surface-soft: "#f7f7f7"
  surface-card: "#fafafa"
  surface-strong: "#ebebeb"
  surface-dark: "#1a2129"
  surface-dark-elevated: "#262e38"
  on-primary: "#ffffff"
  on-dark: "#ffffff"
  on-dark-soft: "#bbbbbb"
  m-blue-light: "#0066b1"
  m-blue-dark: "#1c69d4"
  m-red: "#e22718"
  success: "#22c55e"
  warning: "#f59e0b"
  error: "#dc2626"

typography:
  display-xl:
    fontFamily: "'BMW Type Next Latin', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"
    fontSize: 64px
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: 0
  display-lg:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 48px
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: 0
  display-md:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 32px
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: 0
  display-sm:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: 0
  title-lg:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 20px
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: 0
  title-md:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.4
    letterSpacing: 0
  title-sm:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.4
    letterSpacing: 0
  body-md:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 16px
    fontWeight: 300
    lineHeight: 1.55
    letterSpacing: 0
  body-sm:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 14px
    fontWeight: 300
    lineHeight: 1.55
    letterSpacing: 0
  caption:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0.5px
  label-uppercase:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 13px
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: 1.5px
    textTransform: uppercase
  button:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: 0.5px
  nav-link:
    fontFamily: "'BMW Type Next Latin', sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0.3px

rounded:
  none: 0px
  xs: 2px
  sm: 4px
  md: 8px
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
  section: 80px

components:
  top-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.nav-link}"
    height: 64px
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 14px 32px
    height: 48px
  button-primary-active:
    backgroundColor: "{colors.primary-active}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.none}"
  button-primary-disabled:
    backgroundColor: "{colors.primary-disabled}"
    textColor: "{colors.muted}"
    rounded: "{rounded.none}"
  button-secondary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 13px 31px
    height: 48px
  button-secondary-on-dark:
    backgroundColor: transparent
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 13px 31px
  button-text-link:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.label-uppercase}"
  text-link:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
  hero-band-dark:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-xl}"
    padding: 80px
  hero-photo-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-lg}"
    padding: 80px
  model-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.title-md}"
    rounded: "{rounded.none}"
    padding: 24px
  model-card-photo:
    backgroundColor: "{colors.surface-card}"
    rounded: "{rounded.none}"
  feature-photo-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.title-md}"
    rounded: "{rounded.none}"
    padding: 24px
  spec-cell:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.display-sm}"
    rounded: "{rounded.none}"
    padding: 24px
  inventory-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.title-sm}"
    rounded: "{rounded.none}"
    padding: 16px
  filter-chip:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    rounded: "{rounded.none}"
    padding: 8px 14px
  filter-chip-active:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.none}"
  configurator-option-tile:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"
    padding: 16px 24px
  configurator-option-tile-selected:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: 15px 23px
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"
    padding: 14px 16px
    height: 48px
  cookie-consent-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"
    padding: 24px
  category-tab:
    backgroundColor: transparent
    textColor: "{colors.muted}"
    typography: "{typography.label-uppercase}"
    rounded: "{rounded.none}"
  category-tab-active:
    backgroundColor: transparent
    textColor: "{colors.ink}"
    typography: "{typography.label-uppercase}"
    rounded: "{rounded.none}"
  m-stripe-divider:
    backgroundColor: transparent
    rounded: "{rounded.none}"
  cta-band-photo:
    backgroundColor: "{colors.surface-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-md}"
    padding: 80px
  footer:
    backgroundColor: "{colors.surface-soft}"
    textColor: "{colors.body}"
    typography: "{typography.body-sm}"
    padding: 64px
---
```
