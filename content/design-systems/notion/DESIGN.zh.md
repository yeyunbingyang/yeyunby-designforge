# Notion · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　纸白背景与黑色正文保持内容优先，少量彩色贴纸标记文档类型和状态。

Notion 以自信且充满插画元素的品牌语调，呈现其作为一站式工作空间的定位。首屏以“**迎接夜班**”为中心文字，置于深蓝色背景的首屏区域（{colors.brand-navy}）中，背景点缀着品牌色便签点及网状导线插画，均匀散布于标题周围。标志性的**紫色圆角矩形主操作按钮**（{colors.primary}）“免费试用 Notion”位于视觉中心，搭配一个带描边的“请求演示”次级按钮。按钮下方，一个真实的 Notion 工作区界面预览卡片（“Ramp HQ”看板）从首屏区域中突出，呈现出深色柔和的投影阴影。

在首屏之下，页面依次呈现一组独特功能模块：一个密集的便签式面板“Keep work moving 24/7”，配以红/蓝/绿/紫/青色状态图标；一个**粗体黄色** ({colors.card-tint-yellow-bold}) 的“Ask your on-demand assistants”横幅卡片，两侧配有橙色/玫瑰色/薄荷色柔和功能小卡片，展示助手界面模拟图；以及一个“Bring all your work together” 3 列网格，包含品牌色模拟图（天空蓝色教程卡片、浅色 Notion 日历、棕色/红褐色用户评价面板）。定价页面以水平方式呈现 4 个层级（Free / Plus / Business / Enterprise），其中一项层级被突出显示（紫色边框），下方还配有密集的功能对比表格。

系统在所有UI界面中采用Notion-Sans字体（基于Inter设计）——一种人文几何风格的字体，与色彩丰富的插图自然搭配。按钮为`{rounded.md}`（8px）矩形，而非胶囊形——明确区分Notion简洁的矩形几何形态，与竞争对手普遍使用胶囊形按钮形成对比。卡片统一采用`{rounded.lg}`（12px）。

**关键特性：**
- 深海军蓝色首屏条带（{colors.brand-navy}），点缀着散落的便签点 + 网格线装饰插图
- **签名紫色按钮** ({colors.primary}) 主操作按钮 — Notion 的标志性“免费试用 Notion”按钮颜色
- 实际的 Notion 工作区 UI 模板卡片嵌入首屏，带有深阴影效果
- 粗体黄色功能横幅 ({colors.card-tint-yellow-bold}) 用于强调重要内容区域
- 轻柔色调的功能卡片配色（桃色、玫瑰色、薄荷绿、薰衣草紫、天蓝色、黄色）呼应产品数据库属性
- Notion-Sans（基于 Inter）应用于所有 UI 表面
- 8px 圆角按钮（非胶囊形），12px 圆角卡片 — 简洁的编辑类几何形态
- 4 级别定价对比，搭配密集的功能表格
- 首屏居中布局（不同于大多数 B2B SaaS 产品常见的左对齐）

## 配色

> **中文导读**　先看主色 `#5645d4`，再对照以下色值在背景、文字和操作中的分工。`primary`（#5645d4）、`primary-pressed`（#4534b3）、`primary-deep`（#3a2a99）、`on-primary`（#ffffff）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#5645d4` | `主要操作` |
| `primary-pressed` | `#4534b3` | `主要操作` |
| `primary-deep` | `#3a2a99` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `brand-navy` | `#0a1530` | `品牌色` |
| `brand-navy-deep` | `#070f24` | `品牌色` |
| `brand-navy-mid` | `#1a2a52` | `品牌色` |
| `link-blue` | `#0075de` | `链接` |
| `link-blue-pressed` | `#005bab` | `链接` |
| `brand-orange` | `#dd5b00` | `品牌色` |
| `brand-orange-deep` | `#793400` | `品牌色` |
| `brand-pink` | `#ff64c8` | `品牌色` |
| `brand-pink-deep` | `#a02e6d` | `品牌色` |
| `brand-purple` | `#7b3ff2` | `品牌色` |
| `brand-purple-300` | `#d6b6f6` | `品牌色` |
| `brand-purple-800` | `#391c57` | `品牌色` |
| `brand-teal` | `#2a9d99` | `品牌色` |
| `brand-green` | `#1aae39` | `品牌色` |
| `brand-yellow` | `#f5d75e` | `品牌色` |
| `brand-brown` | `#523410` | `品牌色` |
| `card-tint-peach` | `#ffe8d4` | `卡片` |
| `card-tint-rose` | `#fde0ec` | `卡片` |
| `card-tint-mint` | `#d9f3e1` | `卡片` |
| `card-tint-lavender` | `#e6e0f5` | `卡片` |
| `card-tint-sky` | `#dcecfa` | `卡片` |
| `card-tint-yellow` | `#fef7d6` | `卡片` |
| `card-tint-yellow-bold` | `#f9e79f` | `卡片` |
| `card-tint-cream` | `#f8f5e8` | `卡片` |
| `card-tint-gray` | `#f0eeec` | `卡片` |
| `canvas` | `#ffffff` | `画布` |
| `surface` | `#f6f5f4` | `界面表面` |
| `surface-soft` | `#fafaf9` | `界面表面` |
| `hairline` | `#e5e3df` | `细边线` |
| `hairline-soft` | `#ede9e4` | `细边线` |
| `hairline-strong` | `#c8c4be` | `细边线` |
| `ink-deep` | `#000000` | `文字与图形` |
| `ink` | `#1a1a1a` | `文字与图形` |
| `charcoal` | `#37352f` | `专用色，参照下文` |
| `slate` | `#5d5b54` | `专用色，参照下文` |
| `steel` | `#787671` | `专用色，参照下文` |
| `stone` | `#a4a097` | `专用色，参照下文` |
| `muted` | `#bbb8b1` | `次要信息` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `on-dark-muted` | `#a4a097` | `对应背景上的前景色` |
| `semantic-success` | `#1aae39` | `语义状态` |
| `semantic-warning` | `#dd5b00` | `语义状态` |
| `semantic-error` | `#e03131` | `语义状态` |

> 来源页面：notion.com/（首页）、/enterprise、/product/ai、/product/agents、/startups、/pricing。六页的组件覆盖完全一致

### 品牌与主色
- **Notion 紫色** ({colors.primary})：标志性主操作按钮颜色 — 不可忽视的“免费试用 Notion”圆形矩形按钮，仅用于主 CTA
- **紫色按下态** ({colors.primary-pressed})：按下状态变体
- **紫色深色** ({colors.primary-deep})：更深的变体用于强调
- **品牌海军蓝** ({colors.brand-navy})：首屏顶部背景色 — 深海军蓝
- **品牌深蓝** ({colors.brand-navy-deep}): 促销横幅使用更深的深蓝
- **品牌中蓝** ({colors.brand-navy-mid}): 中段波段的深蓝
- **链接蓝** ({colors.link-blue}): 行内文本链接蓝色（非主操作按钮）
- **链接蓝按下态** ({colors.link-blue-pressed}): 按下状态的链接蓝色

### 品牌色彩谱系（呼应产品数据库属性）
- **品牌粉** ({colors.brand-pink}): 粉色强调色
- **品牌深粉** ({colors.brand-pink-deep}): 更深的粉色
- **品牌橙** ({colors.brand-orange}): 橙色强调色
- **品牌深橙** ({colors.brand-orange-deep}): 更深的橙红色调
- **品牌紫** ({colors.brand-purple}): 紫色强调色变体
- **品牌紫 300** ({colors.brand-purple-300}): 浅紫色
- **品牌紫 800** ({colors.brand-purple-800}): 深紫色用于标签文本
- **品牌青** ({colors.brand-teal}): 青色强调色
- **品牌绿** ({colors.brand-green}): 明亮绿色
- **品牌黄** ({colors.brand-yellow}): 温和的黄色
- **品牌棕** ({colors.brand-brown}): 品牌棕色用于“自然”色调

### 卡片渐变色（柔和风格特征卡片背景）
- **渐变桃色** ({colors.card-tint-peach}): 浅桃色
- **渐变玫瑰** ({colors.card-tint-rose}): 浅玫瑰粉
- **渐变薄荷** ({colors.card-tint-mint}): 浅薄荷绿
- **渐变薰衣草** ({colors.card-tint-lavender}): 浅薰衣草色
- **渐变天空蓝** ({colors.card-tint-sky}): 浅天蓝色
- **渐变黄色** ({colors.card-tint-yellow}): 浅黄色
- **渐变黄色加粗** ({colors.card-tint-yellow-bold}): 加粗黄色，用于高强调特征横幅（“询问您的按需助手”）
- **渐变米色** ({colors.card-tint-cream}): 米色渐变
- **渐变灰色** ({colors.card-tint-gray}): 中性背景色

### 界面底色
- **画布白色** ({colors.canvas}): 页面背景和主卡片底色
- **界面底色** ({colors.surface}): 轻微分段背景、搜索胶囊静止状态、特色定价层级
- **界面底色浅** ({colors.surface-soft}): 更安静的区域分隔
- **细线** ({colors.hairline}): 1px 边框和主要分隔线
- **Hairline Soft** ({colors.hairline-soft}): 更安静的分隔线
- **细线强** ({colors.hairline-strong}): 输入框中更强的 1px 边框

### 文字
- **深黑** ({colors.ink-deep}): 纯黑色，用于强调
- **墨色** ({colors.ink}): 主标题和正文文本
- **炭黑** ({colors.charcoal}): 正文强调（Notion 的标志性暖炭黑）
- **Slate** ({colors.slate}): 次级文本
- **钢色** ({colors.steel}): 次级，页脚链接
- **Stone** ({colors.stone}): 淡化标签
- **Muted** ({colors.muted}): 禁用状态、占位符文本
- **深色背景上** ({colors.on-dark}): 白色文字在深色背景上
- **On Dark Muted** ({colors.on-dark-muted}): 透明度降低的白色

### 语义色
- **成功色** ({colors.semantic-success}): 确认绿色
- **警告色** ({colors.semantic-warning}): 中优先级提醒（橙色）
- **错误** ({colors.semantic-error}): 验证错误（红色）

## 字体排版

> **中文导读**　标题样张使用 `Notion Sans`，字号 `80px`，字重 `600`，行高 `1.05`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `hero-display` | `Notion Sans` | `80px` | `600` | `1.05` | `-2px` |
| `display-lg` | `Notion Sans` | `56px` | `600` | `1.1` | `-1px` |
| `heading-1` | `Notion Sans` | `48px` | `600` | `1.15` | `-0.5px` |
| `heading-2` | `Notion Sans` | `36px` | `600` | `1.2` | `-0.5px` |
| `heading-3` | `Notion Sans` | `28px` | `600` | `1.25` | `未指定` |
| `heading-4` | `Notion Sans` | `22px` | `600` | `1.3` | `未指定` |
| `heading-5` | `Notion Sans` | `18px` | `600` | `1.4` | `未指定` |
| `subtitle` | `Notion Sans` | `18px` | `400` | `1.5` | `未指定` |
| `body-md` | `Notion Sans` | `16px` | `400` | `1.55` | `未指定` |
| `body-md-medium` | `Notion Sans` | `16px` | `500` | `1.55` | `未指定` |
| `body-sm` | `Notion Sans` | `14px` | `400` | `1.5` | `未指定` |
| `body-sm-medium` | `Notion Sans` | `14px` | `500` | `1.5` | `未指定` |
| `caption` | `Notion Sans` | `13px` | `400` | `1.4` | `未指定` |
| `caption-bold` | `Notion Sans` | `13px` | `600` | `1.4` | `未指定` |
| `micro` | `Notion Sans` | `12px` | `500` | `1.4` | `未指定` |
| `micro-uppercase` | `Notion Sans` | `11px` | `600` | `1.4` | `1px` |
| `button-md` | `Notion Sans` | `14px` | `500` | `1.3` | `未指定` |

### 字体族
**Notion Sans**（主字体）：Notion 自定义的基于 Inter 的可变字体。备用字体：Inter，-apple-system，system-ui，'Segoe UI'，Helvetica，sans-serif。所有 UI 表面均使用人道主义几何字符。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.hero-display}` | 80px | 600 | 1.05 | -2px | 首屏主视觉（“认识夜班团队”）|
| `{typography.display-lg}` | 56px | 600 | 1.10 | -1px | 页面打开提示 |
| `{typography.heading-1}` | 48px | 600 | 1.15 | -0.5px | 页面级标题（“免费试用”）|
| `{typography.heading-2}` | 36px | 600 | 1.20 | -0.5px | 子章节标题（“保持工作持续进行 24/7”）|
| `{typography.heading-3}` | 28px | 600 | 1.25 | 0 | 卡片标题 |
| `{typography.heading-4}` | 22px | 600 | 1.30 | 0 | 功能模块标题 |
| `{typography.heading-5}` | 18px | 600 | 1.40 | 0 | 常见问题提问 |
| `{typography.subtitle}` | 18px | 400 | 1.50 | 0 | 首屏副标题 |
| `{typography.body-md}` | 16px | 400 | 1.55 | 0 | 主要正文内容 |
| `{typography.body-md-medium}` | 16px | 500 | 1.55 | 0 | 正文强调 |
| `{typography.body-sm}` | 14px | 400 | 1.50 | 0 | 次要正文 |
| `{typography.body-sm-medium}` | 14px | 500 | 1.50 | 0 | 激活的侧边栏、按钮标签 |
| `{typography.caption-bold}` | 13px | 600 | 1.40 | 0 | 标签标签 |
| `{typography.button-md}` | 14px | 500 | 1.30 | 0 | 按钮标签 |

### 排版原则
- 首屏主视觉行高紧凑（1.05）在 80px 字体显示尺寸上
- 显示尺寸上（-2px 到 -0.5px）负字距
- 正文行高宽松（1.55），以提升文档可读性
- 标题使用 600 字重，按钮使用 500 字重；正文使用 400 字重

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
- **令牌**: `{spacing.xxs}` (4px) 至 `{spacing.hero}` (120px)
- **节段节奏**: 营销页面使用 `{spacing.section-lg}` (96px); 价格部分收紧至 `{spacing.section}` (64px)

### 网格与容器
- 1280px 最大宽度，搭配 32px 栏间距
- 价格：桌面端显示 4 级别卡片行，搭配紧凑的对比表格
- 首页：中心对齐的首屏主视觉，下方配有工作区示意图按钮；交替出现的彩色功能卡片区域

### 空白空间设计哲学
营销界面在功能卡片组之间留出充足的空白空间。首屏工作区示意图卡片采用全宽布局，并带有深色外扩阴影

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0（扁平）| 无阴影；`{colors.hairline}` 边框 | 默认卡片、表格行 |
| 1（微妙） | `rgba(15, 15, 15, 0.04) 0px 1px 2px 0px` | 悬停抬升的卡片 |
| 2（卡片） | `rgba(15, 15, 15, 0.08) 0px 4px 12px 0px` | 功能卡片 |
| 3（示意图） | `rgba(15, 15, 15, 0.20) 0px 24px 48px -8px` | 首屏工作区示意图卡片 |
| 4（弹窗） | `rgba(15, 15, 15, 0.16) 0px 16px 48px -8px` | 弹窗、下拉菜单 |

### 装饰性深度
- 首屏工作区示意图卡片使用深色扩散阴影（层级 3）—— 显著抬升于深蓝色背景条之上
- 轻柔色调的功能卡片通过 tint 背景赋予自身视觉重量
- 粘贴笔记圆点插画和网状导线为深蓝色首屏增添氛围装饰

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
| `xxxl` | `24px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 4px | 标签芯片 |
| `{rounded.sm}` | 6px | 类型徽章 |
| `{rounded.md}` | 8px | 按钮、输入框、搜索胶囊 |
| `{rounded.lg}` | 12px | 卡片、定价层级、代理卡片、工作区示意图 |
| `{rounded.xl}` | 16px | 更大的功能面板 |
| `{rounded.xxl}` | 20px | 精选产品展示 |
| `{rounded.xxxl}` | 24px | 更大的功能卡片 |
| `{rounded.full}` | 9999px | 状态徽章，胶囊形标签（非常规按钮）|

Notion 的几何风格是沉稳的编辑风格——`{rounded.md}` (8px) 按钮使其区别于到处都是胶囊按钮的品牌。

## 组件与状态

> **中文导读**　以 `button-primary` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“把笔记变成任务块”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 10px 18px` |
| `button-primary-pressed` | `背景色 {colors.primary-pressed} · 文字色 {colors.on-primary}` |
| `button-primary-disabled` | `背景色 {colors.hairline} · 文字色 {colors.muted}` |
| `button-dark` | `背景色 {colors.ink-deep} · 文字色 {colors.on-dark} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 10px 18px` |
| `button-secondary` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 10px 18px · 边框 1px solid {colors.hairline-strong}` |
| `button-on-dark` | `背景色 {colors.on-dark} · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 10px 18px` |
| `button-secondary-on-dark` | `背景色 transparent · 文字色 {colors.on-dark} · 排版 {typography.button-md} · 圆角 {rounded.md} · 内边距 10px 18px · 边框 1px solid {colors.on-dark-muted}` |
| `button-ghost` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.button-md} · 圆角 {rounded.sm} · 内边距 8px 12px` |
| `button-link` | `背景色 transparent · 文字色 {colors.link-blue} · 排版 {typography.body-sm-medium} · 内边距 0` |
| `card-base` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline}` |
| `card-feature` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 1px solid {colors.hairline}` |
| `card-feature-yellow-bold` | `背景色 {colors.card-tint-yellow-bold} · 文字色 {colors.charcoal} · 圆角 {rounded.lg} · 内边距 {spacing.xxl}` |
| `card-feature-peach` | `背景色 {colors.card-tint-peach} · 文字色 {colors.charcoal} · 圆角 {rounded.lg} · 内边距 {spacing.xxl}` |
| `card-feature-rose` | `背景色 {colors.card-tint-rose} · 文字色 {colors.charcoal} · 圆角 {rounded.lg} · 内边距 {spacing.xxl}` |
| `card-feature-mint` | `背景色 {colors.card-tint-mint} · 文字色 {colors.charcoal} · 圆角 {rounded.lg} · 内边距 {spacing.xxl}` |
| `card-feature-sky` | `背景色 {colors.card-tint-sky} · 文字色 {colors.charcoal} · 圆角 {rounded.lg} · 内边距 {spacing.xxl}` |
| `card-feature-lavender` | `背景色 {colors.card-tint-lavender} · 文字色 {colors.charcoal} · 圆角 {rounded.lg} · 内边距 {spacing.xxl}` |
| `card-feature-yellow` | `背景色 {colors.card-tint-yellow} · 文字色 {colors.charcoal} · 圆角 {rounded.lg} · 内边距 {spacing.xxl}` |
| `card-feature-cream` | `背景色 {colors.card-tint-cream} · 文字色 {colors.charcoal} · 圆角 {rounded.lg} · 内边距 {spacing.xxl}` |
| `card-agent-tile` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline}` |
| `card-template` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.lg} · 边框 1px solid {colors.hairline}` |
| `card-startup-perk` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xl} · 边框 1px solid {colors.hairline}` |
| `pricing-card` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 1px solid {colors.hairline}` |
| `pricing-card-featured` | `背景色 {colors.surface} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 2px solid {colors.primary}` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md} · 边框 1px solid {colors.hairline-strong} · 高度 44px` |
| `text-input-focused` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框 2px solid {colors.primary}` |
| `search-pill` | `背景色 {colors.surface} · 文字色 {colors.steel} · 排版 {typography.body-md} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md} · 高度 44px · 边框 1px solid {colors.hairline}` |
| `pill-tab` | `背景色 transparent · 文字色 {colors.steel} · 排版 {typography.body-sm-medium} · 圆角 {rounded.full} · 内边距 {spacing.xs} {spacing.md} · 边框 1px solid {colors.hairline}` |
| `pill-tab-active` | `背景色 {colors.ink-deep} · 文字色 {colors.on-dark} · 圆角 {rounded.full} · 边框 1px solid {colors.ink-deep}` |
| `segmented-tab` | `背景色 transparent · 文字色 {colors.steel} · 排版 {typography.body-sm-medium} · 内边距 {spacing.sm} {spacing.md} · 边框 0 0 2px transparent solid` |
| `segmented-tab-active` | `背景色 transparent · 文字色 {colors.ink} · 排版 {typography.body-sm-medium} · 边框 0 0 2px {colors.ink} solid` |
| `badge-purple` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `badge-pink` | `背景色 {colors.brand-pink} · 文字色 {colors.on-primary} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `badge-orange` | `背景色 {colors.brand-orange} · 文字色 {colors.on-primary} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `badge-tag-purple` | `背景色 {colors.card-tint-lavender} · 文字色 {colors.brand-purple-800} · 排版 {typography.caption-bold} · 圆角 {rounded.sm} · 内边距 2px 8px` |
| `badge-tag-orange` | `背景色 {colors.card-tint-peach} · 文字色 {colors.brand-orange-deep} · 排版 {typography.caption-bold} · 圆角 {rounded.sm} · 内边距 2px 8px` |
| `badge-tag-green` | `背景色 {colors.card-tint-mint} · 文字色 {colors.brand-green} · 排版 {typography.caption-bold} · 圆角 {rounded.sm} · 内边距 2px 8px` |
| `badge-popular` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.caption-bold} · 圆角 {rounded.full} · 内边距 4px 10px` |
| `promo-banner` | `背景色 {colors.surface} · 文字色 {colors.ink} · 排版 {typography.body-sm-medium} · 内边距 {spacing.sm} {spacing.md}` |
| `hero-band-dark` | `背景色 {colors.brand-navy} · 文字色 {colors.on-dark} · 圆角 0 · 内边距 {spacing.hero}` |
| `workspace-mockup-card` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 0 · 边框 1px solid {colors.hairline} · 阴影 rgba(15, 15, 15, 0.2) 0px 24px 48px -8px` |
| `cta-banner-light` | `背景色 {colors.surface} · 文字色 {colors.ink} · 圆角 {rounded.lg} · 内边距 {spacing.section}` |
| `comparison-table` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-sm} · 圆角 {rounded.md} · 边框 1px solid {colors.hairline}` |
| `comparison-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 内边距 {spacing.md} {spacing.lg} · 边框 0 0 1px {colors.hairline-soft} solid` |
| `testimonial-card` | `背景色 {colors.canvas} · 圆角 {rounded.lg} · 内边距 {spacing.xxl} · 边框 1px solid {colors.hairline}` |
| `logo-wall-item` | `背景色 transparent · 文字色 {colors.steel} · 排版 {typography.body-md-medium} · 内边距 {spacing.lg}` |
| `faq-accordion-item` | `背景色 {colors.canvas} · 圆角 {rounded.md} · 内边距 {spacing.xl} · 边框 0 0 1px {colors.hairline} solid` |
| `stat-row` | `背景色 {colors.surface} · 文字色 {colors.ink} · 圆角 {rounded.lg} · 内边距 {spacing.section-sm}` |
| `footer-region` | `背景色 {colors.canvas} · 文字色 {colors.charcoal} · 排版 {typography.body-sm} · 内边距 {spacing.section} {spacing.xxl} · 边框 1px solid {colors.hairline}` |
| `footer-link` | `背景色 transparent · 文字色 {colors.steel} · 排版 {typography.body-sm} · 内边距 {spacing.xxs} 0` |

> 根据无悬停政策，悬停状态未被记录。

### 按钮

**`button-primary`** — 标志性的紫色矩形主操作按钮，为主要行动。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体 `{typography.button-md}`，内边距 `10px 18px`，圆角 `{rounded.md}`。
- 按下状态 `button-primary-pressed` 变为 `{colors.primary-pressed}`。
- 禁用状态使用 `{colors.hairline}` 背景。

**`button-dark`** — 黑色矩形按钮，用于浅色背景。
- 背景 `{colors.ink-deep}`，文字 `{colors.on-dark}`，字体 `{typography.button-md}`，内边距 `10px 18px`，圆角 `{rounded.md}`。

**`button-secondary`** — 轻描边矩形，用于次要操作（“请求演示”）。
- 背景透明，文字 `{colors.ink}`，边框 `1px solid {colors.hairline-strong}`，字体 `{typography.button-md}`，内边距 `10px 18px`，圆角 `{rounded.md}`。

**`button-on-dark`** — 深色首屏带上的白色按钮。
- 背景 `{colors.on-dark}`，文字 `{colors.ink}`，字体 `{typography.button-md}`，内边距 `10px 18px`，圆角 `{rounded.md}`。

**`button-secondary-on-dark`** — 深色背景上的描边按钮。
- 背景透明，文字 `{colors.on-dark}`，边框 `1px solid {colors.on-dark-muted}`，字体 `{typography.button-md}`，内边距 `10px 18px`，圆角 `{rounded.md}`。

**`button-ghost`** — 更低调的透明按钮。
- 背景透明，文字 `{colors.ink}`，字体 `{typography.button-md}`，内边距 `8px 12px`，圆角 `{rounded.sm}`。

**`button-link`** — 行内蓝色文本链接（非主要紫色）
- 背景透明，文本 `{colors.link-blue}`，字体 `{typography.body-sm-medium}`，内边距 `0`

### 卡片与容器

**`card-base`** — 标准内容卡片。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xl}`，边框 `1px solid {colors.hairline}`。

**`card-feature`** — 特性卡片，内边距更大。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`，边框 `1px solid {colors.hairline}`。

**`card-feature-yellow-bold`** — 加粗黄色特性横幅，用于强调内容（“向你的按需助手提问”）
- 背景 `{colors.card-tint-yellow-bold}`，文本 `{colors.charcoal}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`

**`card-feature-peach`** + **`card-feature-rose`** + **`card-feature-mint`** + **`card-feature-sky`** + **`card-feature-lavender`** + **`card-feature-yellow`** + **`card-feature-cream`** — 粉色调的特性卡片
- 每个变体使用对应的 `card-tint-*` 颜色作为背景，文本 `{colors.charcoal}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`

**`card-agent-tile`** — 助手卡片
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xl}`，边框 `1px solid {colors.hairline}`。

**`card-template`** — 模板缩略图卡片
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.lg}`，边框 `1px solid {colors.hairline}`。

**`card-startup-perk`** — 启动程序福利网格项
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xl}`，边框 `1px solid {colors.hairline}`。

**`pricing-card`** — 标准定价层级卡片。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`，边框 `1px solid {colors.hairline}`。

**`pricing-card-featured`** — 推荐定价层级（Plus 或 Business — 紫色边框）
- 背景 `{colors.surface}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`，边框 `2px solid {colors.primary}`

### 输入与表单

**`text-input`** — 标准文本输入框。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，边框 `1px solid {colors.hairline-strong}`，圆角 `{rounded.md}`，内边距 `{spacing.sm} {spacing.md}`，高度 44px。

**`text-input-focused`** — 已激活状态。
- 边框切换为 `2px solid {colors.primary}`（紫色）

**`search-pill`** — 搜索栏。
- 背景 `{colors.surface}`，文本 `{colors.steel}`，字体 `{typography.body-md}`，圆角 `{rounded.md}`，高度 44px，边框 `1px solid {colors.hairline}`

### 选项卡

**`pill-tab`** + **`pill-tab-active`** — 胶囊式标签导航，用于一级切换
- 未激活状态：文字 `{colors.steel}`，边框 `1px solid {colors.hairline}`，内边距 `{spacing.xs} {spacing.md}`，圆角 `{rounded.full}`。
- 激活状态：背景 `{colors.ink-deep}`，文本 `{colors.on-dark}`

**`segmented-tab`** + **`segmented-tab-active`** — 下划线式标签导航。
- 未激活状态：文本 `{colors.steel}`，无边框；激活状态：文本 `{colors.ink}`，底部边框为 2px，颜色 `{colors.ink}`

### 标签与状态

**`badge-purple`** — 紫色状态徽章（与主操作按钮颜色一致）。
- 背景 `{colors.primary}`，文本 `{colors.on-primary}`，字体 `{typography.caption-bold}`，圆角 `{rounded.full}`，内边距 `4px 10px`

**`badge-pink`** — 粉色强调徽章。
- 背景 `{colors.brand-pink}`，文字 `{colors.on-primary}`，字体 `{typography.caption-bold}`，圆角 `{rounded.full}`，内边距 `4px 10px`。

**`badge-orange`** — 橙色强调徽章。
- 背景 `{colors.brand-orange}`，文字 `{colors.on-primary}`，字体 `{typography.caption-bold}`，圆角 `{rounded.full}`，内边距 `4px 10px`。

**`badge-tag-purple`** — 浅紫色功能标签芯片。
- 背景 `{colors.card-tint-lavender}`，文字 `{colors.brand-purple-800}`，字体 `{typography.caption-bold}`，圆角 `{rounded.sm}`，内边距 `2px 8px`。

**`badge-tag-orange`** — 浅橙色功能标签。
- 背景 `{colors.card-tint-peach}`，文字 `{colors.brand-orange-deep}`，字体 `{typography.caption-bold}`，圆角 `{rounded.sm}`，内边距 `2px 8px`。

**`badge-tag-green`** — 浅薄荷色功能标签。
- 背景 `{colors.card-tint-mint}`，文字 `{colors.brand-green}`，字体 `{typography.caption-bold}`，圆角 `{rounded.sm}`，内边距 `2px 8px`。

**`badge-popular`** — “最受欢迎”层级指示器。
- 背景 `{colors.primary}`，文本 `{colors.on-primary}`，字体 `{typography.caption-bold}`，圆角 `{rounded.full}`，内边距 `4px 10px`

**`promo-banner`** — 浅色界面促销条，位于顶部导航条上方。
- 背景 `{colors.surface}`，文本 `{colors.ink}`，字体 `{typography.body-sm-medium}`，内边距 `{spacing.sm} {spacing.md}`。 (“开发者：五月 13 日率先体验我们的全新开发者平台。”）

### 表格

**`comparison-table`** — 价格功能对比表格。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-sm}`，圆角 `{rounded.md}`，边框 `1px solid {colors.hairline}`。

**`comparison-row`** — 单个功能行。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.md} {spacing.lg}`，底部边框 `1px solid {colors.hairline-soft}`。

### 文档组件

**`workspace-mockup-card`** — 首屏带内嵌 Notion 工作区 UI 模拟（“Ramp HQ”看板）。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，边框 `1px solid {colors.hairline}`，深阴影 `rgba(15, 15, 15, 0.20) 0px 24px 48px -8px`。 实际包含 Notion 产品 UI 模拟。

**`testimonial-card`** — 客户评价卡片。
- 背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.xxl}`，边框 `1px solid {colors.hairline}`。

**`logo-wall-item`** — 客户Logo文字标识单元格。
- 背景透明，文字 `{colors.steel}`，字体 `{typography.body-md-medium}`，内边距 `{spacing.lg}`

**`faq-accordion-item`** — 常见问题面板。
- 背景 `{colors.canvas}`，圆角 `{rounded.md}`，内边距 `{spacing.xl}`，底部边框 `1px solid {colors.hairline}`。

**`stat-row`** — 数据条带搭配柱状图可视化（“更高效率，更少工具。”）。
- 背景 `{colors.surface}`，文字 `{colors.ink}`，圆角 `{rounded.lg}`，内边距 `{spacing.section-sm}`。

**`cta-banner-light`** — 浅色背景的主行动Banner。
- 背景 `{colors.surface}`，文字 `{colors.ink}`，圆角 `{rounded.lg}`，内边距 `{spacing.section}`。

### 导航

**顶部导航（营销）** — 固定白色栏。
- 背景 `{colors.canvas}`，高度 ~64px，底部边框 `1px solid {colors.hairline}`
- 左侧：Notion "N" 标志 + “Product / AI / Solutions / Resources / Enterprise / Pricing / Request a demo” 链接。
- 右侧：“免费试用 Notion” 紫色按钮 + “登录” 链接。

### 标志性组件

**`hero-band-dark`** — 深海军蓝色首屏带，内嵌工作空间示意图及装饰性圆点/线网。
- 背景 `{colors.brand-navy}`，文字 `{colors.on-dark}`，内边距 `{spacing.hero}`。
- 布局：居中主标题 `{typography.hero-display}`，副标题，按钮行（`button-primary` 紫色 + `button-secondary-on-dark`），`workspace-mockup-card` 位于下方。
- 氛围装饰：首屏内容周围散落的彩色便签点和网格线插画（并非实际图案填充 — 每页通过 SVG/插画单独处理）。

**`footer-region`** — 多列浅色页脚。
- 背景 `{colors.canvas}`，内边距 `{spacing.section} {spacing.xxl}`，顶部边框 `1px solid {colors.hairline}`。
- 6 列链接网格（Product / Download / Resources / Notion for / Company / Legal）。

**`footer-link`** — 个体页脚链接
- 背景透明，文字 `{colors.steel}`，字体 `{typography.body-sm}`，内边距 `{spacing.xxs} 0`

## 设计建议与禁忌

> **中文导读**　应用到知识工作台时，保持“白纸彩色贴纸风”的视觉层次。用于工控监测前，先复核信息密度与主操作的可见性。

### 做
- 全场景使用 `{colors.primary}`（紫色）作为主操作 —— 这是品牌的标志性识别元素
- 用深海军蓝首屏主视觉带 ({colors.brand-navy}) 配合紫色按钮加上装饰性便签点
- 大量使用柔和色特征卡片底色（桃色、玫瑰色、薄荷绿、薰衣草紫、天空蓝、黄色）
- 使用 `{colors.card-tint-yellow-bold}` 作为高强调的“向助手提问”式横幅卡片
- 一致地将 `{rounded.md}` (8px) 应用于按钮——Notion 使用矩形，而非胶囊形
- 将 `{rounded.lg}` (12px) 应用于所有卡片家族
- 在每个 UI 表面保持 Notion-Sans 字体
- 使用工作区预览卡片在首屏主视觉中展示真实产品界面

### 不做
- 不要在正文文本或大面积背景表面使用紫色
- 不使用胶囊形按钮；Notion 的几何形态是矩形且庄重
- 不要将链接蓝 ({colors.link-blue}) 与主色紫 ({colors.primary}) 混合使用——它们有明确的角色区分
- 不要在平铺的文档卡片上使用厚重阴影
- 不要将 Notion-Sans 替换为通用的 Inter 字体

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点
| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端（小） | < 480px | 单列布局。首屏 36px。定价 1 及以上。|
| 移动端（大） | 480 – 767px | 特色卡片 2 及以上。首屏 48px。|
| 平板 | 768 – 1023px | 2 列功能网格。首屏区 56px。|
| 台式机 | 1024 – 1279px | 4 级定价卡片行。首屏 72px。|
| 宽屏台式机 | ≥ 1280px | 全屏 80px 首屏展示。|

### 触摸目标
- 按钮的高度以 40 至 44px 为有效高度
- 表单输入框的高度为 44px
- 胶囊标签在移动端的切换高度为 ~32px → 44px

### 压缩策略
- **促销横幅** 保持全宽；在 < 480px 时截断
- **顶部导航** 在低于 1024px 时收起为汉堡菜单
- **首屏主视觉**：在移动端，工作区示意图卡片位于文本/按钮之下
- **定价层级**：4列 → 2列平板 → 1列移动端
- **功能卡片**：3及以上桌面 → 2及以上平板 → 1及以上移动端
- **首屏字体**：80px → 56px → 48px → 36px
- **页脚**：6列桌面 → 3列平板 → 折叠式移动端

### 图片行为
- 工作区模拟卡片保持宽高比
- 图例卡片内的柔和插画按比例缩放
- 客户Logo墙：文字标志高度保持一致的 60–80px

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件
2. 直接引用组件名称和令牌
3. 编辑后运行 `npx @google/design.md lint DESIGN.md`
4. 新增变体作为独立的 `components:` 条目
5. 正文默认使用 `{typography.body-md}`
6. 保持 `{colors.primary}`（紫色）作为主操作按钮 —— 与 `{colors.link-blue}` 区分用于内联链接
7. 按钮（矩形）使用 `{rounded.md}`，卡片使用 `{rounded.lg}`，胶囊形标签/徽章仅使用 `{rounded.full}`

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- 深色模式下的特定 token 值仅在首屏主视觉中展示
- 动画/过渡时长未提取；建议使用 150–200ms ease
- 表单验证成功状态未明确体现
- 柔和色调映射（哪个功能使用哪种色调）基于观察结果 —— 实际品牌库可能包含更多条目

## 设计词元原值

```yaml
---
version: alpha
name: Notion-design-analysis
description: Notion presents itself as the all-in-one workspace through a confident, illustration-rich brand voice — anchored by a deep navy hero band ({colors.brand-navy}) decorated with brand-colored sticky-note dots and mesh wire illustrations, a signature purple rounded rectangular primary CTA ({colors.primary}), and a rich palette of pastel-tinted feature cards that echo the colorful database properties of the live product. The system uses a Notion-Sans (Inter-based) typeface across every UI surface, anchors a 4-tier pricing comparison (Free / Plus / Business / Enterprise), and presents the live workspace UI mockup directly inside the hero band. Coverage spans homepage, Enterprise, Product AI, Product Agents, Startups, and Pricing surfaces.

colors:
  primary: "#5645d4"
  primary-pressed: "#4534b3"
  primary-deep: "#3a2a99"
  on-primary: "#ffffff"
  brand-navy: "#0a1530"
  brand-navy-deep: "#070f24"
  brand-navy-mid: "#1a2a52"
  link-blue: "#0075de"
  link-blue-pressed: "#005bab"
  brand-orange: "#dd5b00"
  brand-orange-deep: "#793400"
  brand-pink: "#ff64c8"
  brand-pink-deep: "#a02e6d"
  brand-purple: "#7b3ff2"
  brand-purple-300: "#d6b6f6"
  brand-purple-800: "#391c57"
  brand-teal: "#2a9d99"
  brand-green: "#1aae39"
  brand-yellow: "#f5d75e"
  brand-brown: "#523410"
  card-tint-peach: "#ffe8d4"
  card-tint-rose: "#fde0ec"
  card-tint-mint: "#d9f3e1"
  card-tint-lavender: "#e6e0f5"
  card-tint-sky: "#dcecfa"
  card-tint-yellow: "#fef7d6"
  card-tint-yellow-bold: "#f9e79f"
  card-tint-cream: "#f8f5e8"
  card-tint-gray: "#f0eeec"
  canvas: "#ffffff"
  surface: "#f6f5f4"
  surface-soft: "#fafaf9"
  hairline: "#e5e3df"
  hairline-soft: "#ede9e4"
  hairline-strong: "#c8c4be"
  ink-deep: "#000000"
  ink: "#1a1a1a"
  charcoal: "#37352f"
  slate: "#5d5b54"
  steel: "#787671"
  stone: "#a4a097"
  muted: "#bbb8b1"
  on-dark: "#ffffff"
  on-dark-muted: "#a4a097"
  semantic-success: "#1aae39"
  semantic-warning: "#dd5b00"
  semantic-error: "#e03131"

typography:
  hero-display:
    fontFamily: Notion Sans
    fontSize: 80px
    fontWeight: 600
    lineHeight: 1.05
    letterSpacing: -2px
  display-lg:
    fontFamily: Notion Sans
    fontSize: 56px
    fontWeight: 600
    lineHeight: 1.10
    letterSpacing: -1px
  heading-1:
    fontFamily: Notion Sans
    fontSize: 48px
    fontWeight: 600
    lineHeight: 1.15
    letterSpacing: -0.5px
  heading-2:
    fontFamily: Notion Sans
    fontSize: 36px
    fontWeight: 600
    lineHeight: 1.20
    letterSpacing: -0.5px
  heading-3:
    fontFamily: Notion Sans
    fontSize: 28px
    fontWeight: 600
    lineHeight: 1.25
  heading-4:
    fontFamily: Notion Sans
    fontSize: 22px
    fontWeight: 600
    lineHeight: 1.30
  heading-5:
    fontFamily: Notion Sans
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.40
  subtitle:
    fontFamily: Notion Sans
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.50
  body-md:
    fontFamily: Notion Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.55
  body-md-medium:
    fontFamily: Notion Sans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.55
  body-sm:
    fontFamily: Notion Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.50
  body-sm-medium:
    fontFamily: Notion Sans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.50
  caption:
    fontFamily: Notion Sans
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.40
  caption-bold:
    fontFamily: Notion Sans
    fontSize: 13px
    fontWeight: 600
    lineHeight: 1.40
  micro:
    fontFamily: Notion Sans
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.40
  micro-uppercase:
    fontFamily: Notion Sans
    fontSize: 11px
    fontWeight: 600
    lineHeight: 1.40
    letterSpacing: 1px
  button-md:
    fontFamily: Notion Sans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.30

rounded:
  xs: 4px
  sm: 6px
  md: 8px
  lg: 12px
  xl: 16px
  xxl: 20px
  xxxl: 24px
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
    rounded: "{rounded.md}"
    padding: "10px 18px"
  button-primary-pressed:
    backgroundColor: "{colors.primary-pressed}"
    textColor: "{colors.on-primary}"
  button-primary-disabled:
    backgroundColor: "{colors.hairline}"
    textColor: "{colors.muted}"
  button-dark:
    backgroundColor: "{colors.ink-deep}"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: "10px 18px"
  button-secondary:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: "10px 18px"
    border: "1px solid {colors.hairline-strong}"
  button-on-dark:
    backgroundColor: "{colors.on-dark}"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: "10px 18px"
  button-secondary-on-dark:
    backgroundColor: "transparent"
    textColor: "{colors.on-dark}"
    typography: "{typography.button-md}"
    rounded: "{rounded.md}"
    padding: "10px 18px"
    border: "1px solid {colors.on-dark-muted}"
  button-ghost:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.button-md}"
    rounded: "{rounded.sm}"
    padding: "8px 12px"
  button-link:
    backgroundColor: "transparent"
    textColor: "{colors.link-blue}"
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
  card-feature-yellow-bold:
    backgroundColor: "{colors.card-tint-yellow-bold}"
    textColor: "{colors.charcoal}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
  card-feature-peach:
    backgroundColor: "{colors.card-tint-peach}"
    textColor: "{colors.charcoal}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
  card-feature-rose:
    backgroundColor: "{colors.card-tint-rose}"
    textColor: "{colors.charcoal}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
  card-feature-mint:
    backgroundColor: "{colors.card-tint-mint}"
    textColor: "{colors.charcoal}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
  card-feature-sky:
    backgroundColor: "{colors.card-tint-sky}"
    textColor: "{colors.charcoal}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
  card-feature-lavender:
    backgroundColor: "{colors.card-tint-lavender}"
    textColor: "{colors.charcoal}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
  card-feature-yellow:
    backgroundColor: "{colors.card-tint-yellow}"
    textColor: "{colors.charcoal}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
  card-feature-cream:
    backgroundColor: "{colors.card-tint-cream}"
    textColor: "{colors.charcoal}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
  card-agent-tile:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
    border: "1px solid {colors.hairline}"
  card-template:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
    border: "1px solid {colors.hairline}"
  card-startup-perk:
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
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xxl}"
    border: "2px solid {colors.primary}"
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
    border: "2px solid {colors.primary}"
  search-pill:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.steel}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm} {spacing.md}"
    height: 44px
    border: "1px solid {colors.hairline}"
  pill-tab:
    backgroundColor: "transparent"
    textColor: "{colors.steel}"
    typography: "{typography.body-sm-medium}"
    rounded: "{rounded.full}"
    padding: "{spacing.xs} {spacing.md}"
    border: "1px solid {colors.hairline}"
  pill-tab-active:
    backgroundColor: "{colors.ink-deep}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.full}"
    border: "1px solid {colors.ink-deep}"
  segmented-tab:
    backgroundColor: "transparent"
    textColor: "{colors.steel}"
    typography: "{typography.body-sm-medium}"
    padding: "{spacing.sm} {spacing.md}"
    border: "0 0 2px transparent solid"
  segmented-tab-active:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm-medium}"
    border: "0 0 2px {colors.ink} solid"
  badge-purple:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  badge-pink:
    backgroundColor: "{colors.brand-pink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  badge-orange:
    backgroundColor: "{colors.brand-orange}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  badge-tag-purple:
    backgroundColor: "{colors.card-tint-lavender}"
    textColor: "{colors.brand-purple-800}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.sm}"
    padding: "2px 8px"
  badge-tag-orange:
    backgroundColor: "{colors.card-tint-peach}"
    textColor: "{colors.brand-orange-deep}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.sm}"
    padding: "2px 8px"
  badge-tag-green:
    backgroundColor: "{colors.card-tint-mint}"
    textColor: "{colors.brand-green}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.sm}"
    padding: "2px 8px"
  badge-popular:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption-bold}"
    rounded: "{rounded.full}"
    padding: "4px 10px"
  promo-banner:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm-medium}"
    padding: "{spacing.sm} {spacing.md}"
  hero-band-dark:
    backgroundColor: "{colors.brand-navy}"
    textColor: "{colors.on-dark}"
    rounded: "0"
    padding: "{spacing.hero}"
  workspace-mockup-card:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.lg}"
    padding: "0"
    border: "1px solid {colors.hairline}"
    shadow: "rgba(15, 15, 15, 0.2) 0px 24px 48px -8px"
  cta-banner-light:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
    padding: "{spacing.section}"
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
  testimonial-card:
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
  stat-row:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
    padding: "{spacing.section-sm}"
  footer-region:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.charcoal}"
    typography: "{typography.body-sm}"
    padding: "{spacing.section} {spacing.xxl}"
    border: "1px solid {colors.hairline}"
  footer-link:
    backgroundColor: "transparent"
    textColor: "{colors.steel}"
    typography: "{typography.body-sm}"
    padding: "{spacing.xxs} 0"
---
```
