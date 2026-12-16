# MongoDB · 设计规范

**中文导读与初译**　按主题对应英文主稿。技术字面量、表格和难以确认的段落保留英文。译文待人工校订。

## 概览

> **中文导读**　深海蓝和荧绿色形成强对比。文档字段、键值与查询条件用等宽字体排列。



**中文初译与保留英文 · 待复核**

MongoDB carries a strong dual-mode visual identity — dark deep-teal hero bands with the unmistakable bright MongoDB green ({colors.brand-green}) CTA pill paired with stark white documentation and pricing surfaces. The homepage opens with "One data platform. Unlimited AI potential." headline over a deep navy hero, the green pill sitting at the visual center as the primary CTA. Lower on the page, embedded code mockup cards (terminal-aesthetic) sit on the dark hero band, breaking out into white feature cards below. The pricing page renders a 3-tier comparison (Free / Flex / Dedicated) with a featured tier highlighted in soft mint background and bright green border. The MongoDB University page presents a course catalog grid where each tile carries a colored category tag (orange, purple, green, teal) — these are MongoDB's category-encoding accent colors and are the only place outside the brand green where saturated color appears.

The system uses Euclid Circular A as its display face. The face is contemporary geometric — confident but not overly playful — and pairs naturally with both the developer-tool aesthetic of the database product and the educational positioning of the learning surfaces. Cards use `{rounded.lg}` (12px) corners; buttons use `{rounded.full}` pills universally. The brand-teal palette ({colors.brand-teal-deep}) anchors hero bands, footer, code mockups, and the dark CTA banners.

**关键特征 :**
- Deep navy/teal hero bands ({colors.brand-teal-deep}) with bright MongoDB green ({colors.brand-green}) CTA pills
- Stark white pricing/documentation surfaces with colored category tags for course tiles (purple, orange, green, teal)
- Euclid Circular A 跨越每个UI表面
- 胶囊形形状的按钮( ${rounded.full}和 (中文(简体) ). 12px- 圆形牌
- 3- 与显式薄荷突出层进行一级定价比较(自由/弹性/专用)
- 带有终端美学暗页面底色的代码模拟卡

## 配色

> **中文导读**　先看主色 `#00ed64`，再对照以下色值在背景、文字和操作中的分工。`primary`（#00ed64）、`primary-deep`（#00b545）、`primary-pressed`（#008c34）、`on-primary`（#001e2b）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#00ed64` | `主要操作` |
| `primary-deep` | `#00b545` | `主要操作` |
| `primary-pressed` | `#008c34` | `主要操作` |
| `on-primary` | `#001e2b` | `对应背景上的前景色` |
| `brand-green` | `#00ed64` | `品牌色` |
| `brand-green-dark` | `#00684a` | `品牌色` |
| `brand-green-mid` | `#00a35c` | `品牌色` |
| `brand-green-soft` | `#c3f0d2` | `品牌色` |
| `brand-teal-deep` | `#001e2b` | `品牌色` |
| `brand-teal` | `#003d4f` | `品牌色` |
| `brand-teal-mid` | `#00684a` | `品牌色` |
| `accent-purple` | `#7b3ff2` | `强调` |
| `accent-orange` | `#fa6e39` | `强调` |
| `accent-pink` | `#f06bb8` | `强调` |
| `accent-blue` | `#3d4f9f` | `强调` |
| `semantic-warning-bg` | `#fff8e0` | `语义状态` |
| `semantic-warning-text` | `#946f3f` | `语义状态` |
| `canvas` | `#ffffff` | `画布` |
| `canvas-dark` | `#001e2b` | `画布` |
| `surface` | `#f9fbfa` | `界面表面` |
| `surface-soft` | `#f4f7f6` | `界面表面` |
| `surface-feature` | `#e3fcef` | `界面表面` |
| `hairline` | `#e1e5e8` | `细边线` |
| `hairline-soft` | `#eceff1` | `细边线` |
| `hairline-strong` | `#c1ccd6` | `细边线` |
| `hairline-dark` | `#1c2d38` | `细边线` |
| `ink` | `#001e2b` | `文字与图形` |
| `charcoal` | `#1c2d38` | `专用色，参照下文` |
| `slate` | `#3d4f5b` | `专用色，参照下文` |
| `steel` | `#5c6c7a` | `专用色，参照下文` |
| `stone` | `#7c8c9a` | `专用色，参照下文` |
| `muted` | `#a8b3bc` | `次要信息` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-dark-muted` | `#a8b3bc` | `对应背景上的前景色` |

**中文初译与保留英文 · 待复核**

> Source pages: mongodb.com/ (homepage), /products/platform/atlas-database (Atlas product), /products/self-managed/community-edition, learn.mongodb.com/ (MongoDB University), /solutions/use-cases/artificial-intelligence (AI), /pricing (3-tier comparison). Token coverage was identical across all six pages.

### 品牌色与强调色
- **MongoDB 绿色** ({colors.brand-green}:品牌最可识别的信号——亮胶囊形-CTA颜色
- **Green Dark** ({colors.brand-green-dark}): Inline link color, secondary green
- **绿色中间** ({colors.brand-green-mid}: 大气锡的中色谱绿色
- **绿色软** ({colors.brand-green-soft}: 成功徽章和特色定价等级的淡薄薄薄薄底锡
- **品牌Teal深处** ({colors.brand-teal-deep}:深海军为首屏乐队,脚步
- **品牌提尔** ({colors.brand-teal}: 中谱纹
- **品牌 Teal 中间** ({colors.brand-teal-mid}: 首屏平台卡的轻质图案

### 类别 : 分类 :
- **紫色铜色** ({colors.accent-purple}: “数据库和安全”课程标签
- **亚青橙** ({colors.accent-orange}: 搜索的航线标记
- **粉红色** ({colors.accent-pink}: 课程标签变体
- **蓝天** ({colors.accent-blue}:地图集/云层专题的路线标记变体

### 界面表面
- **Canvas White** ({colors.canvas}): Page background and primary card surface
- **暗色画** ({colors.canvas-dark}): Code-block 黑底模布,背景
- **界面表面** ({colors.surface}: 细小的一节背景, search-pill 休息时间
- **表面软** ({colors.surface-soft}: 静静分科
- **表面特性** ({colors.surface-feature}: 显式定价等级的淡薄荷背景
- **细边线** ({colors.hairline}): 1px 边界和主要分隔
- **柔软的细边线** ({colors.hairline-soft}: 静者
- **发条坚固** ({colors.hairline-strong}: 强壮 1px 输入边框
- **细边线暗** ({colors.hairline-dark}: 暗面的边框

### 文字颜色
- **墨水( 墨水 )** ({colors.ink}:主要头条和正文(深海军-舰队)
- **木炭矿** ({colors.charcoal}:机构重点
- **标 题** ({colors.slate}: 副文本
- **Steel** ({colors.steel}): Tertiary text, captions
- **石头** ({colors.stone}: 哑标签
- **静音** ({colors.muted}: 残疾、占位符
- **黑暗时** ({colors.on-dark}: 暗面的白文本
- **黑暗的静音** ({colors.on-dark-muted}: 减少不透明度的白色

### 语义色
- **Warning Background** ({colors.semantic-warning-bg}): Pale yellow callout bg
- **警告文本** ({colors.semantic-warning-text}: 警告状态副本颜色

## 字体排版

> **中文导读**　标题样张使用 `Euclid Circular A`，字号 `72px`，字重 `500`，行高 `1.1`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `hero-display` | `Euclid Circular A` | `72px` | `500` | `1.1` | `-1.5px` |
| `display-lg` | `Euclid Circular A` | `56px` | `500` | `1.15` | `-1px` |
| `heading-1` | `Euclid Circular A` | `48px` | `500` | `1.2` | `-0.5px` |
| `heading-2` | `Euclid Circular A` | `36px` | `500` | `1.25` | `-0.5px` |
| `heading-3` | `Euclid Circular A` | `28px` | `500` | `1.3` | `未指定` |
| `heading-4` | `Euclid Circular A` | `22px` | `500` | `1.35` | `未指定` |
| `heading-5` | `Euclid Circular A` | `18px` | `600` | `1.4` | `未指定` |
| `subtitle` | `Euclid Circular A` | `18px` | `400` | `1.5` | `未指定` |
| `body-md` | `Euclid Circular A` | `16px` | `400` | `1.55` | `未指定` |
| `body-md-medium` | `Euclid Circular A` | `16px` | `500` | `1.55` | `未指定` |
| `body-sm` | `Euclid Circular A` | `14px` | `400` | `1.5` | `未指定` |
| `body-sm-medium` | `Euclid Circular A` | `14px` | `500` | `1.5` | `未指定` |
| `caption` | `Euclid Circular A` | `13px` | `400` | `1.4` | `未指定` |
| `caption-bold` | `Euclid Circular A` | `13px` | `600` | `1.4` | `未指定` |
| `micro` | `Euclid Circular A` | `12px` | `500` | `1.4` | `未指定` |
| `micro-uppercase` | `Euclid Circular A` | `11px` | `600` | `1.4` | `1px` |
| `button-md` | `Euclid Circular A` | `14px` | `600` | `1.3` | `未指定` |
| `code-md` | `Source Code Pro` | `14px` | `400` | `1.55` | `未指定` |

**中文初译与保留英文 · 待复核**

### 字体族
**Euclid Circular A** (primary): MongoDB's geometric sans-serif. Fallbacks: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif.
**Source Code Pro** (代码): Monospace 用于代码模型。退后: 'SF Mono', Menlo, Consolas, monospace.

### 字号层级

| Token | Size | Weight | Line Height | Letter Spacing | Use |
|---|---|---|---|---|---|
| `{typography.hero-display}` | 72px | 500 | 1.10 | -1.5px | Hero ("One data platform") |
| `{typography.display-lg}` | 56px | 500 | 1.15 | -1px | Major section openers |
| `{typography.heading-1}` | 48px | 500 | 1.20 | -0.5px | Page-level headlines |
| `{typography.heading-2}` | 36px | 500 | 1.25 | -0.5px | Subsection headlines |
| `{typography.heading-3}` | 28px | 500 | 1.30 | 0 | Card titles |
| `{typography.heading-4}` | 22px | 500 | 1.35 | 0 | Feature tile titles |
| `{typography.heading-5}` | 18px | 600 | 1.40 | 0 | Smaller card titles, FAQ questions |
| `{typography.subtitle}` | 18px | 400 | 1.50 | 0 | Hero subtitle, lead body |
| `{typography.body-md}` | 16px | 400 | 1.55 | 0 | Primary body text |
| `{typography.body-sm}` | 14px | 400 | 1.50 | 0 | Secondary body, table cells |
| `{typography.body-sm-medium}` | 14px | 500 | 1.50 | 0 | Active sidebar, button labels |
| `{typography.caption-bold}` | 13px | 600 | 1.40 | 0 | Badge labels |
| `{typography.micro-uppercase}` | 11px | 600 | 1.40 | 1px | Section eyebrows, course category tags |
| `{typography.button-md}` | 14px | 600 | 1.30 | 0 | Pill button labels |
| `{typography.code-md}` | 14px | 400 | 1.55 | 0 | Code mockups |

### 原则
- Tight hero leading (1.10) on 72px display
- 负数 letter-spacing 显示大小( R)-1.5px 改为: -0.5px)
- 600 按钮和小强调(FAQ标题、徽章)的字重
- Generous body leading (1.55) for technical documentation readability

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

**中文初译与保留英文 · 待复核**

### 间距系统
- **基地单位**: 4px (8px 小学加薪)
- **脚本**: `{spacing.xxs}` (4px)通过 `{spacing.hero}` (120px)
- **节奏**: 销售页面使用 `{spacing.section-lg}` (96px),定价收紧到 `{spacing.section}` (64px)

### 网格与容器
- 1280px max-width 配合 32px 沟槽
- 定价 : 3- 等级牌行, 密度特性比较表下方
- 学习目录 : 3- 上层的砖块网格, 4- 上层认证网格
- AI 使用案例 : 2- 柱式首屏,带有大气插图

### 留白规则
Marketing surfaces give content generous breathing room — `{spacing.hero}` (120px) hero padding for deep teal bands. Pricing/learn surfaces tighten dramatically.

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。



**中文初译与保留英文 · 待复核**

| Level | Treatment | Use |
|---|---|---|
| 0 (flat) | No shadow; `{colors.hairline}` border | Default cards, table rows |
| 1 (subtle) | `rgba(0, 30, 43, 0.04) 0px 1px 2px 0px` | Hover-elevated tiles |
| 2 (card) | `rgba(0, 30, 43, 0.08) 0px 4px 12px 0px` | Feature cards |
| 3 (mockup) | `rgba(0, 30, 43, 0.12) 0px 12px 24px -4px` | Code mockup over hero |
| 4 (modal) | `rgba(0, 30, 43, 0.16) 0px 16px 48px -8px` | Modals, dropdowns |

### 装饰性深度
- 深层首屏带带带 带有大气梯度深度
- 首屏使用的代码模拟卡 canvas-dark 表面带有终端美学
- 薄荷定价- 地貌级使用品牌特制阴影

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
| `full` | `9999px` |

**中文初译与保留英文 · 待复核**

### 圆角层级

| Token | Value | Use |
|---|---|---|
| `{rounded.xs}` | 4px | Course category tags |
| `{rounded.sm}` | 6px | Type badges, code chips |
| `{rounded.md}` | 8px | Inputs, search-pill, code blocks |
| `{rounded.lg}` | 12px | Cards, pricing tiers, course tiles |
| `{rounded.xl}` | 16px | Larger feature panels |
| `{rounded.xxl}` | 24px | Featured product showcases |
| `{rounded.full}` | 9999px | All buttons, status badges |

### 图片形状
- 首屏插画坐落在满腔血色的黑暗背景
- 使用图案缩略图 `{rounded.lg}` 角点
- 客户标识墙: 一致的字签 60–80px 高度( E)

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“查询文档集合”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.brand-green} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 10px 22px` |
| `button-primary-pressed` | `背景色 {colors.primary-pressed} · 文字色 {colors.on-primary}` |
| `button-primary-disabled` | `背景色 {colors.hairline} · 文字色 {colors.muted}` |
| `button-secondary` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 10px 22px · 边框 1px solid {colors.hairline-strong}` |
| `button-on-dark` | `背景色 {colors.brand-green} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 10px 22px` |
| `button-secondary-on-dark` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.button-md} · 圆角 {rounded.full} · 内边距 10px 22px · 边框 1px solid {colors.hairline-dark}` |
| `button-ghost` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 8px 12px` |
| `button-link` | `背景色 transparent · 文字色 {colors.brand-green-dark} · 排版 {typography.body-sm-medium} · 内边距 0` |
| `card-base` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline}` |
| `card-feature` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 1px solid {colors.hairline}` |
| `card-product-deploy` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 1px solid {colors.hairline}` |
| `card-feature-dark` | `背景色 {colors.brand-teal-deep} · 文字色 {colors.on-dark} · 圆角 {rounded.lg} · 内边距 {spacing.xxl}` |
| `card-course` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline}` |
| `card-cert` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline}` |
| `pricing-card` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 1px solid {colors.hairline}` |
| `pricing-card-featured` | `背景色 {colors.surface-feature} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 2px solid {colors.brand-green}` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md} · 边框 1px solid {colors.hairline-strong} · 高度 44px` |
| `text-input-focused` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框 2px solid {colors.brand-green-dark}` |
| `search-pill` | `背景色 {colors.surface} · 文字色 {colors.steel} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md} · 高度 44px · 边框 1px solid {colors.hairline-strong}` |
| `search-pill-large` | `背景色 {colors.canvas} · 文字色 {colors.steel} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.md} · 高度 56px · 边框 1px solid {colors.hairline-strong}` |
| `pill-tab` | `背景色 transparent · 文字色 {colors.steel} · 排版 {typography.body-sm-medium} · 圆角 {rounded.full} · 内边距 {spacing.xs} {spacing.md} · 边框 1px solid {colors.hairline}` |
| `pill-tab-active` | `背景色 {colors.ink} · 文字色 {colors.on-dark} · 圆角 {rounded.full} · 边框 1px solid {colors.ink}` |
| `segmented-tab` | `背景色 transparent · 文字色 {colors.steel} · 排版 {typography.body-sm-medium} · 内边距 {spacing.sm} {spacing.md} · 边框 0 0 2px transparent solid` |
| `segmented-tab-active` | `背景色 transparent · 文字色 {colors.brand-green-dark} · 排版 {typography.body-sm-medium} · 边框 0 0 2px {colors.brand-green-dark} solid` |
| `badge-green` | `背景色 {colors.brand-green} · 文字色 {colors.on-primary} · 排版 {typography.caption-bold} · 圆角 {rounded.sm} · 内边距 2px 8px` |
| `badge-green-soft` | `背景色 {colors.brand-green-soft} · 文字色 {colors.brand-green-dark} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `badge-purple` | `背景色 {colors.accent-purple} · 文字色 {colors.on-dark} · 排版 {typography.caption-bold} · 圆角 {rounded.sm} · 内边距 2px 8px` |
| `badge-orange` | `背景色 {colors.accent-orange} · 文字色 {colors.on-dark} · 排版 {typography.caption-bold} · 圆角 {rounded.sm} · 内边距 2px 8px` |
| `badge-popular` | `背景色 {colors.brand-teal-deep} · 文字色 {colors.brand-green} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `promo-banner` | `背景色 {colors.brand-teal-deep} · 文字色 {colors.on-dark} · 排版 {typography.body-sm-medium} · 内边距 {spacing.sm} {spacing.md}` |
| `hero-band-dark` | `背景色 {colors.brand-teal-deep} · 文字色 {colors.on-dark} · 圆角 0 · 内边距 {spacing.hero}` |
| `hero-platform-card` | `背景色 {colors.brand-teal-mid} · 文字色 {colors.on-dark} · 圆角 {rounded.xl} · 内边距 {spacing.xxl}` |
| `cta-banner-dark` | `背景色 {colors.brand-teal-deep} · 文字色 {colors.on-dark} · 圆角 {rounded.lg} · 内边距 {spacing.section}` |
| `code-block` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 排版 {typography.code-md} · 圆角 {rounded.md} · 内边距 {spacing.md}` |
| `code-mockup-card` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 圆角 {rounded.lg} · 内边距 {spacing.lg}` |
| `comparison-table` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.md} · 边框 1px solid {colors.hairline}` |
| `comparison-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 内边距 {spacing.md} {spacing.lg} · 边框 0 0 1px {colors.hairline-soft} solid` |
| `service-tile` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline}` |
| `why-card` | `背景色 {colors.surface} · 圆角 {rounded.lg} · 内边距 {spacing.xl}` |
| `customer-testimonial-card` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 1px solid {colors.hairline}` |
| `logo-wall-item` | `背景色 transparent · 文字色 {colors.steel} · 排版 {typography.body-md-medium} · 内边距 {spacing.lg}` |
| `faq-accordion-item` | `背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.xl} · 边框 0 0 1px {colors.hairline} solid` |
| `footer-region` | `背景色 {colors.brand-teal-deep} · 文字色 {colors.on-dark} · 排版 {typography.body-sm} · 内边距 {spacing.section} {spacing.xxl}` |
| `footer-link` | `背景色 transparent · 文字色 {colors.on-dark-muted} · 排版 {typography.body-sm} · 内边距 {spacing.xxs} 0` |

**中文初译与保留英文 · 待复核**

> Per the no-hover policy, hover states are NOT documented. Default and pressed/active states only.

### 按钮

**`button-primary`** - 明亮的 - 明亮的 - 明亮的 MongoDB 绿色胶囊形 主要的CTA, 主导动作。
- Background `{colors.brand-green}`, text `{colors.on-primary}` (deep navy), typography `{typography.button-md}`, padding `10px 22px`, rounded `{rounded.full}`.
- Pressed state `button-primary-pressed` deepens to `{colors.primary-pressed}`.
- Disabled state `button-primary-disabled` uses `{colors.hairline}` background.

**`button-secondary`** 二级手术的避孕药。
- Background transparent, text `{colors.ink}`, border `1px solid {colors.hairline-strong}`, typography `{typography.button-md}`, padding `10px 22px`, rounded `{rounded.full}`.

**`button-on-dark`** —— 深色首屏乐队上的亮绿色胶囊形.
- Background `{colors.brand-green}`, text `{colors.on-primary}`, typography `{typography.button-md}`, padding `10px 22px`, rounded `{rounded.full}`.

**`button-secondary-on-dark`** —— 浅述暗色背景的胶囊形.
- Background transparent, text `{colors.on-dark}`, border `1px solid {colors.hairline-dark}`, typography `{typography.button-md}`, padding `10px 22px`, rounded `{rounded.full}`.

**`button-ghost`** ——静静的长方形鬼按键.
- Background transparent, text `{colors.ink}`, typography `{typography.button-md}`, padding `8px 12px`, rounded `{rounded.md}`.

**`button-link`** ——内含绿色文本链接.
- Background transparent, text `{colors.brand-green-dark}`, typography `{typography.body-sm-medium}`, padding `0`.

### 卡片与容器

**`card-base`** ——标准内容卡.
- Background `{colors.canvas}`, rounded `{rounded.lg}`, padding `{spacing.xl}`, border `1px solid {colors.hairline}`.

**`card-feature`** ——特色卡带较大垫片.
- Background `{colors.canvas}`, rounded `{rounded.lg}`, padding `{spacing.xxl}`, border `1px solid {colors.hairline}`.

**`card-product-deploy`** ——产品部署卡(").MongoDB 地图集/社区").
- Background `{colors.canvas}`, rounded `{rounded.lg}`, padding `{spacing.xxl}`, border `1px solid {colors.hairline}`.

**`card-feature-dark`** ——首屏乐队的暗色特写卡.
- Background `{colors.brand-teal-deep}`, text `{colors.on-dark}`, rounded `{rounded.lg}`, padding `{spacing.xxl}`.

**`card-course`** — MongoDB 大学课程瓦片.
- Background `{colors.canvas}`, rounded `{rounded.lg}`, padding `{spacing.xl}`, border `1px solid {colors.hairline}`.
- Top: colored category tag. Below: title `{typography.heading-5}`, description `{typography.body-sm}`, "Get Started →" link.

**`card-cert`** ——证书.
- Background `{colors.canvas}`, rounded `{rounded.lg}`, padding `{spacing.xl}`, border `1px solid {colors.hairline}`.

**`pricing-card`** ——标准定价等级卡.
- Background `{colors.canvas}`, rounded `{rounded.lg}`, padding `{spacing.xxl}`, border `1px solid {colors.hairline}`.

**`pricing-card-featured`** ——特色定价等级(Flex等级,薄荷背景+绿色边框).
- Background `{colors.surface-feature}`, rounded `{rounded.lg}`, padding `{spacing.xxl}`, border `2px solid {colors.brand-green}`.

### 输入框与表单

**`text-input`** ——标准文本字段.
- Background `{colors.canvas}`, text `{colors.ink}`, border `1px solid {colors.hairline-strong}`, rounded `{rounded.md}`, padding `{spacing.sm} {spacing.md}`, height 44px.

**`text-input-focused`** ——启动状态.
- 边框切换到 `2px solid {colors.brand-green-dark}`.

**`search-pill`** - 标准 44px 搜索栏。
- Background `{colors.surface}`, text `{colors.steel}`, typography `{typography.body-md}`, rounded `{rounded.md}`, height 44px, border `1px solid {colors.hairline-strong}`.

**`search-pill-large`** - 大型项目 56px 搜索栏( 上边) MongoDB 大学目录.
- Background `{colors.canvas}`, text `{colors.steel}`, typography `{typography.body-md}`, rounded `{rounded.md}`, height 56px, border `1px solid {colors.hairline-strong}`.

### 标签

**`pill-tab`** + **`pill-tab-active`** ——胶囊形式标签导航(最高价: "MongoDB Atlas / 企业高级").
- Inactive: text `{colors.steel}`, border `1px solid {colors.hairline}`, padding `{spacing.xs} {spacing.md}`, rounded `{rounded.full}`.
- 活动:背景 `{colors.ink}`文本中,请输入 `{colors.on-dark}`.

**`segmented-tab`** + **`segmented-tab-active`** ——底线式标签导航.
- Inactive: text `{colors.steel}`, no border. Active: text `{colors.brand-green-dark}`, 2px bottom border in `{colors.brand-green-dark}`.

### 徽章状态( S)

**`badge-green`** ——新产品亮点亮绿色徽章.
- Background `{colors.brand-green}`, text `{colors.on-primary}`, typography `{typography.caption-bold}`, rounded `{rounded.sm}`, padding `2px 8px`.

**`badge-green-soft`** ——淡薄荷胶囊形成功/无指标.
- Background `{colors.brand-green-soft}`, text `{colors.brand-green-dark}`, typography `{typography.caption-bold}`, rounded `{rounded.full}`, padding `4px 10px`.

**`badge-purple`** 紫色课程分类标签。
- Background `{colors.accent-purple}`, text `{colors.on-dark}`, typography `{typography.caption-bold}`, rounded `{rounded.sm}`, padding `2px 8px`.

**`badge-orange`** - 橙色课程分类标签。
- Background `{colors.accent-orange}`, text `{colors.on-dark}`, typography `{typography.caption-bold}`, rounded `{rounded.sm}`, padding `2px 8px`.

**`badge-popular`** ——"最受欢迎"级指标(带有绿色文字的暗色舌丸).
- Background `{colors.brand-teal-deep}`, text `{colors.brand-green}`, typography `{typography.caption-bold}`, rounded `{rounded.full}`, padding `4px 10px`.

**`promo-banner`** - 暗色的纹章 sticky 宣传带 ABOVE顶端导航。
- Background `{colors.brand-teal-deep}`, text `{colors.on-dark}`, typography `{typography.body-sm-medium}`, padding `{spacing.sm} {spacing.md}`.

### 代码

**`code-block`** - 密码容器。
- Background `{colors.canvas-dark}`, text `{colors.on-dark}`, typography `{typography.code-md}`, rounded `{rounded.md}`, padding `{spacing.md}`.

**`code-mockup-card`** 首屏乐队的内置密码模型
- Background `{colors.canvas-dark}`, text `{colors.on-dark}`, rounded `{rounded.lg}`, padding `{spacing.lg}`. Carries terminal-aesthetic code snippet.

### 表格

**`comparison-table`** ——定价特征比较表.
- Background `{colors.canvas}`, text `{colors.ink}`, typography `{typography.body-sm}`, rounded `{rounded.md}`, border `1px solid {colors.hairline}`.

**`comparison-row`** ——个人特色栏目.
- Background `{colors.canvas}`, text `{colors.ink}`, padding `{spacing.md} {spacing.lg}`, bottom border `1px solid {colors.hairline-soft}`.

### Documentation Components

**`service-tile`** ——"自觉部署"中标注. 6- 电网上
- Background `{colors.canvas}`, rounded `{rounded.lg}`, padding `{spacing.xl}`, border `1px solid {colors.hairline}`.

**`why-card`** ——"被建筑师喜爱"特色卡.
- Background `{colors.surface}`, rounded `{rounded.lg}`, padding `{spacing.xl}`.

**`customer-testimonial-card`** - 客户报价卡。
- Background `{colors.canvas}`, rounded `{rounded.lg}`, padding `{spacing.xxl}`, border `1px solid {colors.hairline}`.

**`logo-wall-item`** ——客户标识文字标记单元格.
- Background transparent, text `{colors.steel}`, typography `{typography.body-md-medium}`, padding `{spacing.lg}`.

**`faq-accordion-item`** - 足协小组
- Background `{colors.canvas}`, rounded `{rounded.md}`, padding `{spacing.xl}`, bottom border `1px solid {colors.hairline}`.

### 导航

**顶端导航( 市场营销)** — Sticky 白条.
- Background `{colors.canvas}`, height ~64px, bottom border `1px solid {colors.hairline}`.
- 左边 : MongoDB 叶徽+"流经/资源/公司/定价"链接.
- 右:"签入"链接+亮绿丸 "试自由"CTA.

### 标志性组件

**`hero-band-dark`** ——深塔首屏乐队,内嵌代码模拟.
- Background `{colors.brand-teal-deep}`, text `{colors.on-dark}`, padding `{spacing.hero}`.
- Layout: centered headline `{typography.hero-display}`, subtitle, button row, `code-mockup-card` below.

**`hero-platform-card`** ——浅色腾讯平台展示卡片亮相黑暗首屏.
- Background `{colors.brand-teal-mid}`, text `{colors.on-dark}`, rounded `{rounded.xl}`, padding `{spacing.xxl}`.

**`cta-banner-dark`** —— 功能页底部的暗CTA旗.
- Background `{colors.brand-teal-deep}`, text `{colors.on-dark}`, rounded `{rounded.lg}`, padding `{spacing.section}`.

**`footer-region`** ——暗纹多柱脚.
- Background `{colors.brand-teal-deep}`, padding `{spacing.section} {spacing.xxl}`.
- 6- 柱状链接网格。
- 节标题 `{typography.body-sm-medium}` `{colors.on-dark}`.

**`footer-link`** ——个人页脚链接.
- Background transparent, text `{colors.on-dark-muted}`, typography `{typography.body-sm}`, padding `{spacing.xxs} 0`.

## 设计建议与禁忌

> **中文导读**　应用到数据库服务时，保持“深海蓝荧绿技术风”的视觉层次。用于生活杂志前，先复核信息密度与主操作的可见性。



**中文初译与保留英文 · 待复核**

### 建议做法
- 使用 `{colors.brand-green}` (轻声) MongoDB 绿色),用于各地初级CTA
- 配上亮绿色的CTA胶囊形的深色首屏乐队
- 应用 `{rounded.full}` 切换到每个按钮,每个状态徽章
- 应用 `{rounded.lg}` (12px) 一直使用牌
- 仅用于课程标记的类别强调色颜色( 纯色、 橙色、 绿色、 色调)
- 维护 Euclid Circular A 跨越每个UI表面
- 产品展示使用带有终端美学内容的代码模拟卡

### 应避免的做法
- 身体文字或大表面不要用亮绿色
- 品牌绿色和分类编码调色板之外,不要增加其他强调色颜色
- Don't soften corners on buttons; the pill is a brand signature
- Don't replace deep teal hero bands with white hero bands
- 平面文档卡上不要使用重阴影; 保留高架用于代码模型
- Don't use Source Code Pro for prose

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。



**中文初译与保留英文 · 待复核**

### 断点
| Name | Width | Key Changes |
|---|---|---|
| Mobile (small) | < 480px | Single column. Hero 36px. Pricing 1-up. Course catalog 1-up. |
| Mobile (large) | 480 – 767px | Course tiles 2-up. Hero 48px. |
| Tablet | 768 – 1023px | 2-column feature grids. Hero 56px. |
| Desktop | 1024 – 1279px | 3-tier pricing card row. 3-up course catalog. Hero 64px. |
| Wide Desktop | ≥ 1280px | Full 72px hero presentation. |

### 触控区域
- 胶囊形按钮渲染到 40–44px 有效高度
- 格式输入提供时间 44px 高度( E)
- Search pill (large) renders at 56px
- 胶囊形标签 ~32px → 44px 移动

### 窄屏布局调整
- **宣传旗** 保持全宽; 切换到 < 480px
- **顶端导航** 下级 1024px 倒塌到汉堡
- **首屏乐队**: 代码模拟卡移动到手机文本以下
- **定价等级**: 3-栏目 – 2-柱状石板 - 柱状石板 - 柱状石板 1- 列移动
- **Course catalog**: 3-up → 2-up tablet → 1-up mobile
- **首屏打字技术**: 72px → 56px → 48px → 36px
- **Footer**: 6-column desktop → 3-column tablet → accordion mobile

### 图片适配
- Atmospheric AI imagery uses 16:9 ratio with full-bleed scaling
- 代码模拟卡内容仍可读取,可跨断点
- 客户标识墙: 一致的字标记 60–80px 高度( E)

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。



**中文初译与保留英文 · 待复核**

1. 一次集中关注一个部分
2. 直接引用组件名称和符号
3. 运行 `npx @google/design.md lint DESIGN.md` 编辑后
4. 添加新的变体作为单独的 `components:` 条目
5. 默认为 `{typography.body-md}` 用于身体
6. Keep `{colors.brand-green}` as the primary CTA across all surfaces
7. 胶囊形形状的按钮( $`{rounded.full}`总是
8. 暗纹首屏乐队框架主 CTAs

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。



**中文初译与保留英文 · 待复核**

- 页面底色/表面超过首屏带的特定暗模符值未浮出水面
- Animation/transition timings not extracted; recommend 150–200ms ease
- Form validation success state not explicitly captured
- 课程砖类别颜色图谱以观测为主

## 设计词元原值

```yaml
---
version: alpha
name: MongoDB-design-analysis
description: MongoDB carries a strong dual-mode visual identity — dark deep-teal hero bands with bright MongoDB green ({colors.brand-green}) CTAs paired with stark white documentation surfaces. The signature green pill button is unmistakable across product, pricing, learning, and AI use-case surfaces. The system uses Euclid Circular A as its display face, anchors a 3-tier pricing comparison (Free / Flex / Dedicated), and presents extensive course catalogs in card grids with colored category tags. Coverage spans homepage, Atlas product page, Community Edition, MongoDB University, AI use cases, and pricing.

colors:
  primary: "#00ed64"
  primary-deep: "#00b545"
  primary-pressed: "#008c34"
  on-primary: "#001e2b"
  brand-green: "#00ed64"
  brand-green-dark: "#00684a"
  brand-green-mid: "#00a35c"
  brand-green-soft: "#c3f0d2"
  brand-teal-deep: "#001e2b"
  brand-teal: "#003d4f"
  brand-teal-mid: "#00684a"
  accent-purple: "#7b3ff2"
  accent-orange: "#fa6e39"
  accent-pink: "#f06bb8"
  accent-blue: "#3d4f9f"
  semantic-warning-bg: "#fff8e0"
  semantic-warning-text: "#946f3f"
  canvas: "#ffffff"
  canvas-dark: "#001e2b"
  surface: "#f9fbfa"
  surface-soft: "#f4f7f6"
  surface-feature: "#e3fcef"
  hairline: "#e1e5e8"
  hairline-soft: "#eceff1"
  hairline-strong: "#c1ccd6"
  hairline-dark: "#1c2d38"
  ink: "#001e2b"
  charcoal: "#1c2d38"
  slate: "#3d4f5b"
  steel: "#5c6c7a"
  stone: "#7c8c9a"
  muted: "#a8b3bc"
  on-dark: "#ffffff"
  on-dark-muted: "#a8b3bc"

typography:
  hero-display:
    fontFamily: Euclid Circular A
    fontSize: 72px
    fontWeight: 500
    lineHeight: 1.10
    letterSpacing: -1.5px
  display-lg:
    fontFamily: Euclid Circular A
    fontSize: 56px
    fontWeight: 500
    lineHeight: 1.15
    letterSpacing: -1px
  heading-1:
    fontFamily: Euclid Circular A
    fontSize: 48px
    fontWeight: 500
    lineHeight: 1.20
    letterSpacing: -0.5px
  heading-2:
    fontFamily: Euclid Circular A
    fontSize: 36px
    fontWeight: 500
    lineHeight: 1.25
    letterSpacing: -0.5px
  heading-3:
    fontFamily: Euclid Circular A
    fontSize: 28px
    fontWeight: 500
    lineHeight: 1.30
  heading-4:
    fontFamily: Euclid Circular A
    fontSize: 22px
    fontWeight: 500
    lineHeight: 1.35
  heading-5:
    fontFamily: Euclid Circular A
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.40
  subtitle:
    fontFamily: Euclid Circular A
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.50
  body-md:
    fontFamily: Euclid Circular A
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.55
  body-md-medium:
    fontFamily: Euclid Circular A
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.55
  body-sm:
    fontFamily: Euclid Circular A
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.50
  body-sm-medium:
    fontFamily: Euclid Circular A
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.50
  caption:
    fontFamily: Euclid Circular A
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.40
  caption-bold:
    fontFamily: Euclid Circular A
    fontSize: 13px
    fontWeight: 600
    lineHeight: 1.40
  micro:
    fontFamily: Euclid Circular A
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.40
  micro-uppercase:
    fontFamily: Euclid Circular A
    fontSize: 11px
    fontWeight: 600
    lineHeight: 1.40
    letterSpacing: 1px
  button-md:
    fontFamily: Euclid Circular A
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.30
  code-md:
    fontFamily: Source Code Pro
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.55

rounded:
  xs: 4px
  sm: 6px
  md: 8px
  lg: 12px
  xl: 16px
  xxl: 24px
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
    backgroundColor: "{colors.brand-green}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "10px 22px"
  button-primary-pressed:
    backgroundColor: "{colors.primary-pressed}"
    textColor: "{colors.on-primary}"
  button-primary-disabled:
    backgroundColor: "{colors.hairline}"
    textColor: "{colors.muted}"
  button-secondary:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "10px 22px"
    border: "1px solid {colors.hairline-strong}"
  button-on-dark:
    backgroundColor: "{colors.brand-green}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "10px 22px"
  button-secondary-on-dark:
    backgroundColor: "transparent"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    padding: "10px 22px"
    border: "1px solid {colors.hairline-dark}"
  button-ghost:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: "8px 12px"
  button-link:
    backgroundColor: "transparent"
    textColor: "{colors.brand-green-dark}"
    typography: "{typography.body-sm-medium}"
    padding: "0"
  card-base:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
    border: "1px solid {colors.hairline}"
  card-feature:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    border: "1px solid {colors.hairline}"
  card-product-deploy:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    border: "1px solid {colors.hairline}"
  card-feature-dark:
    backgroundColor: "{colors.brand-teal-deep}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
  card-course:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
    border: "1px solid {colors.hairline}"
  card-cert:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
    border: "1px solid {colors.hairline}"
  pricing-card:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    border: "1px solid {colors.hairline}"
  pricing-card-featured:
    backgroundColor: "{colors.surface-feature}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    border: "2px solid {colors.brand-green}"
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
    border: "2px solid {colors.brand-green-dark}"
  search-pill:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.steel}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm} {spacing.md}"
    height: 44px
    border: "1px solid {colors.hairline-strong}"
  search-pill-large:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.steel}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.md}"
    height: 56px
    border: "1px solid {colors.hairline-strong}"
  pill-tab:
    backgroundColor: "transparent"
    textColor: "{colors.steel}"
    typography: "{typography.body-sm-medium}"
    rounded: "{rounded.full}"
    padding: "{spacing.xs} {spacing.md}"
    border: "1px solid {colors.hairline}"
  pill-tab-active:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.full}"
    border: "1px solid {colors.ink}"
  segmented-tab:
    backgroundColor: "transparent"
    textColor: "{colors.steel}"
    typography: "{typography.body-sm-medium}"
    padding: "{spacing.sm} {spacing.md}"
    border: "0 0 2px transparent solid"
  segmented-tab-active:
    backgroundColor: "transparent"
    textColor: "{colors.brand-green-dark}"
    typography: "{typography.body-sm-medium}"
    border: "0 0 2px {colors.brand-green-dark} solid"
  badge-green:
    backgroundColor: "{colors.brand-green}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.sm}"
    padding: "2px 8px"
  badge-green-soft:
    backgroundColor: "{colors.brand-green-soft}"
    textColor: "{colors.brand-green-dark}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  badge-purple:
    backgroundColor: "{colors.accent-purple}"
    textColor: "{colors.on-dark}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.sm}"
    padding: "2px 8px"
  badge-orange:
    backgroundColor: "{colors.accent-orange}"
    textColor: "{colors.on-dark}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.sm}"
    padding: "2px 8px"
  badge-popular:
    backgroundColor: "{colors.brand-teal-deep}"
    textColor: "{colors.brand-green}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  promo-banner:
    backgroundColor: "{colors.brand-teal-deep}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm-medium}"
    padding: "{spacing.sm} {spacing.md}"
  hero-band-dark:
    backgroundColor: "{colors.brand-teal-deep}"
    textColor: "{colors.on-dark}"
    rounded: "0"
    padding: "{spacing.hero}"
  hero-platform-card:
    backgroundColor: "{colors.brand-teal-mid}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xxl}"
  cta-banner-dark:
    backgroundColor: "{colors.brand-teal-deep}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.lg}"
    padding: "{spacing.section}"
  code-block:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.code-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.md}"
  code-mockup-card:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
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
  service-tile:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
    border: "1px solid {colors.hairline}"
  why-card:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  customer-testimonial-card:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    border: "1px solid {colors.hairline}"
  logo-wall-item:
    backgroundColor: "transparent"
    textColor: "{colors.steel}"
    typography: "{typography.body-md-medium}"
    padding: "{spacing.lg}"
  faq-accordion-item:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
    padding: "{spacing.xl}"
    border: "0 0 1px {colors.hairline} solid"
  footer-region:
    backgroundColor: "{colors.brand-teal-deep}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-sm}"
    padding: "{spacing.section} {spacing.xxl}"
  footer-link:
    backgroundColor: "transparent"
    textColor: "{colors.on-dark-muted}"
    typography: "{typography.body-sm}"
    padding: "{spacing.xxs} 0"
---
```
