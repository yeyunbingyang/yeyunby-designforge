# Clay · 设计规范

**中文导读与初译**　按主题对应英文主稿。技术字面量、表格和难以确认的段落保留英文。译文待人工校订。

## 概览

> **中文导读**　奶油底色和柔软的几何图形弱化工具感。公司名称与状态分层，让补全结果容易识别。



**中文初译与保留英文 · 待复核**

Clay.com is the most playful B2B SaaS interface in the GTM-data category. The base atmosphere is **cream-tinted white canvas** (`{colors.canvas}` — #fffaf0) holding dark-navy ink type and **3D-rendered claymation illustrations** (mountains, mascot characters, peach/ochre/lavender landscapes) as the dominant brand voltage. Where most data-platform brands play it cool with grids and gradients, Clay leans hard into hand-crafted-looking 3D illustrations and saturated single-color feature cards.

Type voice runs **Plain Black** (or substituted with Inter weight 500-600) — a custom rounded display face used at very large sizes (72px hero) with negative letter-spacing. Body type uses Inter at standard weights. The display weight stays at 500, never bolder — the rounded character of the typeface gives it warmth without needing weight.

组件电压来自 **饱和的单色特征卡** 中文本 6-color platette:热粉色,深色的色调,薰衣草,桃子,色调,和奶油卡。每张卡片都显示产品UI小尺度的碎片——克莱根特剂运行,测序器流,CMM增富输出. 彩色卡片是每个长卷页上的主要视觉元素.

**关键特征 :**
- Cream-tinted white canvas (`{colors.canvas}` — #fffaf0). The warmth differentiates Clay from cool-gray competitor sites.
- 暗海军/黑色初级CTA(`{colors.primary}` — #0a0a0a。按钮四舍五入 `{rounded.md}` (12px)——友好的现代但并非胶囊形.
- 6- 彩色饱和特性卡调色板 : `{colors.brand-pink}`, `{colors.brand-teal}`, `{colors.brand-lavender}`, `{colors.brand-peach}`, `{colors.brand-ochre}`, `{colors.surface-card}` (尖叫声)
- 3D claymation illustrations (mountains, characters, abstract shapes) as full-bleed hero artifacts — the brand's most-recognized visual element.
- Custom rounded Plain Black display typeface at 500 weight with -1 to -2.5px letter-spacing on display sizes.
- Border radius is generous: `{rounded.md}` (12px) for buttons + inputs, `{rounded.lg}` (16px) for content cards, `{rounded.xl}` (24px) for feature cards. The bigger radius matches the rounded display type's character.
- 产品UI碎片嵌入小尺度的彩色卡片内——代理运行日志,测序器流,浓缩结果.
- 节奏 `{spacing.section}` (96px)在主要乐队之间.
- 页脚是奶油纹(`{colors.surface-soft}`) — Clay 关闭的乐队都保持温暖的光线。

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

**中文初译与保留英文 · 待复核**

### 品牌色与强调色
- **Primary** (`{colors.primary}` — #0a0a0a): All primary CTAs, h1/h2 ink type. Near-black with slight warmth.
- **品牌粉红** (`{colors.brand-pink}` — #ff4d8b:热平克特征卡表面. sequencer / 外传特征页.
- **品牌提尔** (`{colors.brand-teal}` — #1a3a3a:深层绿色特征卡,常见的标价等级.
- **品牌拉风机** (`{colors.brand-lavender}` — #b8a4ed:软薰衣草特征卡.
- **布兰德桃** (`{colors.brand-peach}` — #ffb084:温暖的桃花特征卡.
- **品牌奥克瑞** (`{colors.brand-ochre}` — #e8b94a:芥末 / ochre 特征卡和插图强调色.
- **品牌薄荷** (`{colors.brand-mint}` — #a4d4c5:插图上的薄荷强调色和小徽章.
- **布兰德·珊瑚** (`{colors.brand-coral}` — #ff6b5a:珊瑚强调色用于突出.

### 界面表面
- **页面底色** (`{colors.canvas}` — #fffaf0:默认的页层,奶油丁丁白.
- **Surface Soft** (`{colors.surface-soft}` — #faf5e8): Footer and CTA-band background.
- **表面卡片** (`{colors.surface-card}` — #f5f0e0:奶油特色卡,证照卡.
- **表面坚固** (`{colors.surface-strong}` — #ebe6d6: 强力奶油,用于强调的乐队.
- **表面暗色( T)** (`{colors.surface-dark}` — #0a1a1a:暗纹近黑为偶发暗卡(稀有).
- **表面暗线** (`{colors.surface-dark-elevated}` — #1a2a2a: 高阶暗卡.
- **细边线** (`{colors.hairline}` — #e5e5e5): 1px 将卡片和输入值置入边框。

### 文字颜色
- **墨水( 墨水 )** (`{colors.ink}` — #0a0a0a:标题和主文.
- **Body Strong** (`{colors.body-strong}` — #1a1a1a): Emphasized body, lead paragraphs.
- **体质** (`{colors.body}` — #3a3a3a: 默认的运行文本.
- **静音** (`{colors.muted}` — #6a6a6a:子头,面包屑,脚部.
- **Muted Soft** (`{colors.muted-soft}` — #9a9a9a): Captions, fine-print.
- **On Primary / On Dark** (`{colors.on-primary}` — #ffffff): Text on primary buttons + dark feature cards (teal).

### 语义色
- **成功** (`{colors.success}` — #22c55e:成功州.
- **Warning** (`{colors.warning}` — #f59e0b): Warning callouts.
- **错误** (`{colors.error}` — #ef4444:验证错误.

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

**中文初译与保留英文 · 待复核**

### 字体族
系统运行 **Plain Black** (一个自定义的四舍五入显示面)用于头条和 **Inter** 身体,导航,和UI。 Plain Black 字重 500 负数 letter-spacing 处理每个显示标题; Inter 处理其余的。倒叠堆放 `Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif` 两者皆有

### 字号层级

| Token | Size | Weight | Line Height | Letter Spacing | Use |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 72px | 500 | 1.0 | -2.5px | Homepage h1 ("Go to market with unique data") — Plain Black |
| `{typography.display-lg}` | 56px | 500 | 1.05 | -2px | Section heads — Plain Black |
| `{typography.display-md}` | 40px | 500 | 1.1 | -1px | Sub-section heads, product names |
| `{typography.display-sm}` | 32px | 500 | 1.15 | -0.5px | CTA-band heads, feature card titles |
| `{typography.title-lg}` | 24px | 600 | 1.3 | -0.3px | Pricing plan names, larger feature titles |
| `{typography.title-md}` | 18px | 600 | 1.4 | 0 | Card titles, intro paragraphs |
| `{typography.title-sm}` | 16px | 600 | 1.4 | 0 | Small card titles, list labels |
| `{typography.body-md}` | 16px | 400 | 1.55 | 0 | Default running-text |
| `{typography.body-sm}` | 14px | 400 | 1.55 | 0 | Footer body, fine-print |
| `{typography.caption}` | 13px | 500 | 1.4 | 0 | Badge labels, captions |
| `{typography.caption-uppercase}` | 12px | 600 | 1.4 | 1.5px | Section labels, "FEATURED" badges |
| `{typography.button}` | 14px | 600 | 1.0 | 0 | Standard button labels |
| `{typography.nav-link}` | 14px | 500 | 1.4 | 0 | Top-nav menu items |

### 原则
Plain Black 字重 500 +负 letter-spacing 声音很响,要重磅了 700 读作是弹性; 型面的圆形字符增加了温暖, 更大胆的字重会变平。

身体-vs-显示分拆功能: Plain Black 资源 Plain Black 时刻(标题), Inter 用于其他所有(运行文本、用户界面、按钮)。混合它们是一种系统违规。

### 替代字体
If Plain Black is unavailable, **Inter** at weight 500 with -0.05em letter-spacing is a usable approximation. **Söhne Breit** at weight Buch is an alternative if licensed. **Recoleta** at weight 500 carries similar rounded-display warmth.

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
- **基部单位:** 4px.
- **脚本 :** `{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 24px · `{spacing.xl}` 32px · `{spacing.xxl}` 48px · `{spacing.section}` 96px.
- **科 科 padding:** `{spacing.section}` (96px),主要编辑乐队之间.
- **Card internal padding:** `{spacing.xl}` (32px) for feature cards and pricing tiers; `{spacing.lg}` (24px) for testimonial and product mockup cards.

### 网格与容器
- **最大内容 width:** ~1280px centered.
- **Editorial body:** Single 12-column grid; hero often uses 7/5 split (h1 left, illustration right).
- **Feature card grids:** 3-up at desktop, 2-up at tablet, 1-up at mobile.
- **定价 grid:** 3-4 up at desktop, 1-up at mobile.

### 留白规则
Clay 使用宽大的白空间绕大圆形显示头条和饱和特征卡。 奶油页面底色+彩色卡+ 3D插图创造了一种游戏热度,竞争数据平台网站缺乏这种热度.

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。



**中文初译与保留英文 · 待复核**

| Level | Treatment | Use |
|---|---|---|
| Flat | No shadow, no border | Body sections, top nav, hero |
| Soft hairline | 1px `{colors.hairline}` border | Inputs, small content cards |
| Saturated card | Brand pink/teal/lavender/peach/ochre fill — no shadow | Feature cards |
| Cream card | `{colors.surface-card}` background — no shadow | Testimonial, secondary cards |
| Subtle drop shadow | Faint shadow at low alpha | Hover-elevated states (rare) |

系统使用无重影. 深度来自奶油页面底色和亮度特征卡之间的饱和色对比.

### 装饰性深度
- **3D 粘土图示** 山,人物,吉祥物用手工制作 3D风格,品牌最公认的深度元素,不是象征物——这些是图画资产.
- **吉祥物字符** 显示为特性卡和CTAs中的内含数字。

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

**中文初译与保留英文 · 待复核**

### 圆角层级

| Token | Value | Use |
|---|---|---|
| `{rounded.xs}` | 6px | Small badges, dropdown items |
| `{rounded.sm}` | 8px | Small buttons, hairline-border accent |
| `{rounded.md}` | 12px | Standard CTA buttons, text inputs |
| `{rounded.lg}` | 16px | Content cards, testimonial cards, pricing tiers |
| `{rounded.xl}` | 24px | Feature cards (the saturated brand-color cards) |
| `{rounded.pill}` | 9999px | Category tabs, badge pills |
| `{rounded.full}` | 9999px / 50% | Avatars, icon buttons |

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

**中文初译与保留英文 · 待复核**

### 顶端导航

**`top-nav`** ——凝胶导航棒被钉在顶部. 64px 高个子 `{colors.canvas}` 的背景。 Clay 标志+ 字标记在左,主水平菜单(生产,解决方案,资源,定价,客户)中心,右侧集群,带有"签名"+"Try free" `{component.button-primary}`菜单项目 `{typography.nav-link}` (Inter 14px / 500).

### 按钮

**`button-primary`** — Background `{colors.primary}` (near-black), text `{colors.on-primary}` (white), type `{typography.button}` (Inter 14px / 600), padding 12px × 20px, height 44px, rounded `{rounded.md}` (12px).

**`button-secondary`** ——带有细边线大纲的奶油按钮。背景 `{colors.canvas}`文本中,请输入 `{colors.ink}`, 1px 细边线边界.

**`button-on-color`** ——在饱和的品牌色彩特征卡片上使用白色按钮,形状与主色调相同但反向(白色背景,墨水文本).

**`button-text-link`** ——内置文本按钮,无背景. 用于"签名"和内置链接 CTAs.

**`text-link`** ——内置体链接于 `{colors.ink}` 以下划线表示。

### 卡片与容器

**`hero-band`** 奶油罐头首屏 7-5 grid: h1 + sub-headline + button row on the left, 3D claymation illustration on the right. Vertical padding `{spacing.section}` (96px).

**`hero-illustration-card`** — Right-side artifact holding 3D claymation illustration (mountains, mascot character, abstract shapes). Background `{colors.surface-soft}`, rounded `{rounded.xl}` (24px). The illustration IS the artifact.

**`feature-card-pink`** / **`feature-card-teal`** / **`feature-card-lavender`** / **`feature-card-peach`** / **`feature-card-ochre`** — Saturated single-color feature cards. Background varies per variant; rounded `{rounded.xl}` (24px); padding `{spacing.xl}` (32px). Each card carries an h3 in `{typography.title-md}`, a body description, and a product UI fragment or mascot illustration. Text color flips to `{colors.on-dark}` (white) on pink and teal cards, `{colors.ink}` (dark) on lavender/peach/ochre cards (the lighter saturations have enough contrast for dark text).

**`feature-card-cream`** ——下键特征卡变体在开 `{colors.surface-card}`用于不值得饱和颜色的不太突出的特性。

**`product-mockup-card`** — Card showing actual Clay product UI (Claygent agent runs, sequencer flows, CRM enrichment tables). Background `{colors.canvas}` with hairline border, rounded `{rounded.lg}`, padding `{spacing.lg}` (24px).

**`testimonial-card`** ——客户报价卡。背景 `{colors.surface-card}` (尖叫声),四舍五入 `{rounded.lg}`, 编译 `{spacing.lg}` (24px)顶行有avatar + name + 角色;下面坐着检验器在 `{typography.body-md}`.

**`pricing-tier-card`** ——标准等级卡。背景 `{colors.canvas}` 带细边线,四舍五入 `{rounded.lg}`, 编译 `{spacing.xl}` (32px).

**`pricing-tier-card-featured`** - 显示的级翻转到 `{colors.brand-teal}` 深绿色的,地面是突出的信号

**`expert-card`** ——在/专家网页上使用。 `{colors.canvas}` 带细边线,四舍五入 `{rounded.lg}`, 编译 `{spacing.lg}`. 载着一个顶级的阿凡达,专家名,专业,和一个"书会"链接.

### 输入框与表单

**`text-input`** — Background `{colors.canvas}`, text `{colors.ink}`, type `{typography.body-md}`, rounded `{rounded.md}` (12px), padding 12px × 16px, height 44px. 1px hairline border.

**`text-input-focused`** ——边界厚至墨水以突出.

### 标签/ 徽章

**`category-tab`** + **`category-tab-active`** —— 胶囊形形标签 sub-nav。不活动 : transparent + 调音文本。 活动: 奶油卡背景 + 墨水文本。 铺设 8px × 16px.

**`badge-pill`** · 装有小奶油的胶囊形标签 `{typography.caption}` (13px / 500),四舍五入 `{rounded.pill}`.

### 中导/页脚

**`cta-band-illustrated`** ——前脚手"将成长思想化为现实今天"乐队. `{colors.surface-soft}`,四舍五入 `{rounded.xl}`, 编译 80px. 载h2 输入 `{typography.display-md}`,子线,和 `{component.button-primary}` 通常与一个 3吉祥物或场景的D插图.

**`footer`** — Cream-tinted footer (NOT dark navy unlike most SaaS sites). Background `{colors.surface-soft}`, text `{colors.body}`. 4-column link list. Vertical padding 80px. Often features a horizon-style 3D mountain illustration at the very bottom — Clay's signature footer mountain.

## 设计建议与禁忌

> **中文导读**　应用到工具导览时，保持“奶油底黏土插画风”的视觉层次。用于高频交易前，先复核信息密度与主操作的可见性。



**中文初译与保留英文 · 待复核**

### 建议做法
- 霜布上每一页都锁定`{colors.canvas}` — #fffaf0)温暖的锡矿区别于 Clay 数据站点的
- 使用 3D粘土图案作为首屏文物. 3D人物和山是品牌。
- 循环饱和特征卡横跨页面——粉红色 —— 茶叶 —— 紫色 —— 桃色 —— 黄绿色 —— 奶油 连续重复相同颜色读作脱节.
- 使用 Plain Black 字重 500 负数 letter-spacing 显示标题。
- 显示产品UI碎片在饱和特性卡内,品牌辨识度由产品驱动,而非抽象.
- 使用奶油页脚(NOT 暗色). Clay 故意用温暖的奶油关闭页面,而不是标准深足SaaS模板.
- 锁定每个带 `{spacing.section}` (96px) 垂直节奏.

### 应避免的做法
- Don't use cool grays for canvas. The cream tint is non-negotiable.
- Don't use a 7th brand-color card. The 6-color palette is saturated enough.
- 胆子不要超重 500. Plain Black 时 间 700 读作爆炸性。
- 不得连续重复两次使用同一品牌的彩色卡片.
- 不可用平面矢量艺术来代替粘土插图。 3D角色是品牌声音.
- Don't use a dark footer. The cream footer is part of the system's warm-throughout pacing.
- Don't add hover state styling beyond what the system already encodes.

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。



**中文初译与保留英文 · 待复核**

### 断点

| Name | Width | Key Changes |
|---|---|---|
| Mobile | < 768px | Hamburger nav; hero h1 72→36px; hero-illustration-card stacks below; feature grids 1-up; pricing 1-up |
| Tablet | 768–1024px | Top nav tightens; feature cards 2-up; pricing 2-up |
| Desktop | 1024–1440px | Full top-nav; 3-up feature cards; 3-up pricing tiers |
| Wide | > 1440px | Same as desktop with more breathing room; max content 1280px |

### 触控区域
- `{component.button-primary}` at minimum 44 × 44px (matches WCAG AAA).
- `{component.text-input}` 高度为 44px.

### 窄屏布局调整
- 顶级导航崩溃到汉堡 < 768px.
- 首屏们 7-5 网格 → 移动上的单列.
- 特色卡网格减少列而非缩放.
- 饱和特性卡在每个断点保留其彩色填充.
- 定价等级卡崩溃 4 → 2 → 1.

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。



**中文初译与保留英文 · 待复核**

1. 一次关注一个组件。请参考其 YAML 密钥( Q)`{component.feature-card-pink}`, `{component.pricing-tier-card-featured}`).
2. 选用合适的品牌色卡为特色:粉红色为出界/序列,teal为企业/地产,薰衣草为AI剂产品,桃花为普通SaaS温和,ochre为社区/专家.
3. 现有组成部分的备选案文(第2款)`-active`, `-disabled`)作为单独的条目进行直播.
4. 使用 `{token.refs}` 到处都是,从不内含六分法。
5. 绝不让文件徘徊。
6. 显示标题保留 Plain Black 500 负数 letter-spacing。身体停留状态 Inter 400.
7. 奶油通透调色板是一种系统合同——不要增加一个暗脚.

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。



**中文初译与保留英文 · 待复核**

- Plain Black 已获得许可的 Clay 且不作为公共网页字体提供; Inter 字重 500 负数 letter-spacing 是最接近的替代。
- 3D粘土插图是委托资产,而不是系统符——它们每页都提供.
- 吉祥物字符(在网站各地重复出现的代号字符)是被标注的资产;其确切的血统和命名没有正式化的代号.
- 动画和过渡时间(3卷轴上的D插图参数,特征卡入口动画)不在范围.
- 表格验证状态超出 `{component.text-input-focused}` 不被提取。
- 实际 Clay 产品表面(应用中的数据表,公式编辑器,代理构建器)与营销站点共享一些符号,但添加了许多超出范围的产品特定组件.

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
