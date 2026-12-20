# Kraken · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　白底上的紫色圆角按钮提供清晰入口。交易数据用浅边界分区，减少装饰性阴影。

Kraken 的网站是一个简洁、可信的加密货币交易所，以紫色作为主导品牌色。设计以白色背景为主，搭配 Kraken Purple（`#7132f5`，`#5741d8`，`#5b1ecf`），形成独特且专业的加密货币品牌形象。专有的 Kraken-Brand 字体用于显示标题，采用粗体（700）字重和负字距，而 Kraken-Product（配备 IBM Plex Sans 降级方案）则作为 UI 的核心组件。

**关键特性：**
- Kraken Purple（`#7132f5`）作为主品牌色，搭配更深的变体（`#5741d8`，`#5b1ecf`）
- Kraken-Brand（显示）+ Kraken-Product（UI）双字体系统
- 接近黑色（`#101114`）的文字搭配冷蓝灰色中性色阶
- 12px 圆角按钮（圆润但非胶囊形）
- 轻微阴影（`rgba(0,0,0,0.03) 0px 4px 24px`）——几乎不可见
- 绿色强调色（`#149e61`）用于正向/成功状态

## 配色

> **中文导读**　先看主色 `#7132f5`，再对照以下色值在背景、文字和操作中的分工。`primary`（#7132f5）、`canvas`（#ffffff）、`ink`（#101114）、`palette-4`（#5741d8）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#7132f5` | `主要操作` |
| `canvas` | `#ffffff` | `画布` |
| `ink` | `#101114` | `文字与图形` |
| `palette-4` | `#5741d8` | `原文色板` |
| `palette-5` | `#5b1ecf` | `原文色板` |
| `palette-6` | `#686b82` | `原文色板` |
| `palette-7` | `#9497a9` | `原文色板` |
| `palette-8` | `#dedee5` | `原文色板` |
| `palette-9` | `#149e61` | `原文色板` |
| `palette-10` | `#026b3f` | `原文色板` |

### 主要颜色
- **Kraken Purple**（`#7132f5`）：主操作按钮（CTA）、品牌强调色、链接
- **Purple Dark**（`#5741d8`）：按钮边框、轮廓样式
- **Purple Deep**（`#5b1ecf`）：最深的紫色
- **Purple Subtle**（`rgba(133,91,251,0.16)`）：紫色在 16% 处的呈现——用于细微的按钮背景
- **近黑** (`#101114`): 主文本

### 中性色
- **冷灰** (`#686b82`): 主中性色，边框透明度为 24%
- **银蓝** (`#9497a9`): 次要文本，弱化元素
- **白色** (`#ffffff`): 主界面底色
- **边框灰** (`#dedee5`): 分隔线边框

### 语义色
- **绿色** (`#149e61`): 成功/正向状态，用于徽章，透明度为 16%
- **深绿** (`#026b3f`): 徽章文本

## 字体排版

> **中文导读**　标题样张使用 `Kraken-Brand`，字号 `48px`，字重 `700`，行高 `1.17`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `heading` | `Kraken-Brand` | `48px` | `700` | `1.17` | `-1px` |

### 字体族
- **展示字体**: `Kraken-Brand`，备用字体: `IBM Plex Sans, Helvetica, Arial`
- **UI/正文字体**: `Kraken-Product`，备用字体: `Helvetica Neue, Helvetica, Arial`

### 层级

| 角色 | 字体 | 字号 | 字重 | 行高 | 字距 |
|------|------|------|--------|-------------|----------------|
| 展示首屏主视觉 | Kraken-Brand | 48px | 700 | 1.17 | -1px |
| 小节标题 | Kraken-Brand | 36px | 700 | 1.22 | -0.5px |
| 副标题 | Kraken-Brand | 28px | 700 | 1.29 | -0.5px |
| 功能标题 | Kraken-Product | 22px | 600 | 1.20 | normal |
| 正文 | Kraken-Product | 16px | 400 | 1.38 | normal |
| 正文中等 | Kraken-Product | 16px | 500 | 1.38 | normal |
| 按钮 | Kraken-Product | 16px | 500–600 | 1.38 | normal |
| 标题副文 | Kraken-Product | 14px | 400–700 | 1.43–1.71 | normal |
| 小号 | Kraken-Product | 12px | 400–500 | 1.33 | normal |
| 微号 | Kraken-Product | 7px | 500 | 1.00 | uppercase |

## 组件与状态

> **中文导读**　以 `button-sample` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“观察价格波动”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-sample` | `圆角 {rounded.radius-12} · 背景色 #7132f5 · 文字色 #ffffff · 内边距 13px 16px` |

### 按钮

**紫色主色**
- 背景: `#7132f5`
- 文字: `#ffffff`
- 内边距: 13px 16px
- 圆角: 12px

**紫色轮廓**
- 背景: `#ffffff`
- 文字: `#5741d8`
- 边框: `1px solid #5741d8`
- 圆角: 12px

**紫色浅色**
- 背景：`rgba(133,91,251,0.16)`
- 文字：`#7132f5`
- 内边距：8px
- 圆角: 12px

**白色按钮**
- 背景: `#ffffff`
- 文字：`#101114`
- 圆角：10px
- 阴影：`rgba(0,0,0,0.03) 0px 4px 24px`

**次要灰色**
- 背景：`rgba(148,151,169,0.08)`
- 文字：`#101114`
- 圆角: 12px

### 标签
- 成功：`rgba(20,158,97,0.16)` 背景，`#026b3f` 文字，6px 圆角
- 中性：`rgba(104,107,130,0.12)` 背景，`#484b5e` 文字，8px 圆角

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `space-4`（4px）、`space-8`（8px）、`space-12`（12px）、`space-16`（16px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `space-4` | `4px` |
| `space-8` | `8px` |
| `space-12` | `12px` |
| `space-16` | `16px` |
| `space-20` | `20px` |
| `space-24` | `24px` |

### 间距：1px，2px，3px，4px，5px，6px，8px，10px，12px，13px，15px，16px，20px，24px，25px
### 圆角：3px，6px，8px，10px，12px，16px，9999px，50%

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

- 轻微：`rgba(0,0,0,0.03) 0px 4px 24px`
- 微圆角：`rgba(16,24,40,0.04) 0px 1px 4px`

## 设计建议与禁忌

> **中文导读**　应用到数字资产时，保持“白底紫键轻阴影”的视觉层次。用于重装饰海报前，先复核信息密度与主操作的可见性。

### 做
- 使用 Kraken Purple (#7132f5) 作为 CTA 和链接的颜色
- 所有按钮应用 12px 圆角
- 标题使用 Kraken-Brand，正文使用 Kraken-Product

### 不做
- 不使用胶囊形按钮 — 12px 是按钮的最大圆角
- 不使用定义范围之外的其他紫色

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

断点：375px, 425px, 640px, 768px, 1024px, 1280px, 1536px

## 提示词指南

> **中文导读**　本章保留设计提示示例。复用前请核对组件与正文实际规定的参数。

### 快速颜色参考
- 品牌色：Kraken Purple (`#7132f5`)
- 深色变体：`#5741d8`
- 文字：Near Black (`#101114`)
- 次级文字：`#9497a9`
- 背景：白色 (`#ffffff`)

### 示例组件提示
- "创建首屏主视觉：白色背景。Kraken-Brand 48px 字重 700，字间距 -1px。紫色 CTA (#7132f5，12px 圆角，13px 16px 内边距)。"

## 设计词元原值

```yaml
---
name: Design System Inspired by Kraken
version: review
description: Working extraction from sections 2–5. One button is sampled. See prose for details.
colors:
  primary: '#7132f5'
  canvas: '#ffffff'
  ink: '#101114'
  palette-4: '#5741d8'
  palette-5: '#5b1ecf'
  palette-6: '#686b82'
  palette-7: '#9497a9'
  palette-8: '#dedee5'
  palette-9: '#149e61'
  palette-10: '#026b3f'
typography:
  heading:
    fontFamily: Kraken-Brand
    fontSize: 48px
    fontWeight: 700
    lineHeight: 1.17
    letterSpacing: -1px
spacing:
  space-4: 4px
  space-8: 8px
  space-12: 12px
  space-16: 16px
  space-20: 20px
  space-24: 24px
rounded:
  radius-10: 10px
  radius-12: 12px
components:
  button-sample:
    rounded: '{rounded.radius-12}'
    backgroundColor: '#7132f5'
    textColor: '#ffffff'
    padding: 13px 16px
---
```
