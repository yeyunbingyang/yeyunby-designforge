# Kraken · 设计规范

**中文导读与初译**　按主题对应英文主稿。技术字面量、表格和难以确认的段落保留英文。译文待人工校订。

## 概览

> **中文导读**　白底上的紫色圆角按钮提供清晰入口。交易数据用浅边界分区，减少装饰性阴影。



**中文初译与保留英文 · 待复核**

Kraken's website is a clean, trustworthy crypto exchange that uses purple as its commanding brand color. The design operates on white backgrounds with Kraken Purple (`#7132f5`, `#5741d8`, `#5b1ecf`) creating a distinctive, professional crypto identity. The proprietary Kraken-Brand font handles display headings with bold (700) weight and negative tracking, while Kraken-Product (with IBM Plex Sans fallback) serves as the UI workhorse.

**关键特征 :**
- Kraken Purple (`#7132f5`) as primary brand with darker variants (`#5741d8`, `#5b1ecf`)
- Kraken- Brand( 播放) + Kraken- 生产(UI)双字体系统
- Near-black (`#101114`) text with cool blue-gray neutral scale
- 12px 半径按钮(圆形但非胶囊形)
- 暗影( 微小的阴影 )`rgba(0,0,0,0.03) 0px 4px 24px`)——低语层.
- 绿色强调色( E)`#149e61`) 用于正/成功状态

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

**中文初译与保留英文 · 待复核**

### 主要
- **Kraken 紫色** (`#7132f5`:初级CTA,品牌强调色,链接
- **紫色暗色( 紫色 )** (`#5741d8`:按钮边框, 概述的变体
- **紫深镇** (`#5b1ecf`(最深的紫色) (中文(简体) ).
- **紫色潜水艇** (`rgba(133,91,251,0.16)`紫色在吗? 16% - 微妙的按钮背景
- **Near Black** (`#101114`): Primary text

### 中立
- **酷灰色** (`#686b82`: 初级中立,边界位于 24% 透明度
- **银蓝** (`#9497a9`: 次要文本,变音元素
- **白色** (`#ffffff`: 初级表面
- **边框灰色** (`#dedee5`: 分隔线

### 语义色
- **绿色** (`#149e61`: 成功/成绩 16% 徽章不透明
- **绿色暗色** (`#026b3f`: 徽章文本

## 字体排版

> **中文导读**　标题样张使用 `Kraken-Brand`，字号 `48px`，字重 `700`，行高 `1.17`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `heading` | `Kraken-Brand` | `48px` | `700` | `1.17` | `-1px` |

**中文初译与保留英文 · 待复核**

### 字体家庭
- **显示**: `Kraken-Brand`,倒计时: `IBM Plex Sans, Helvetica, Arial`
- **用户界面/ 机体**: `Kraken-Product`,倒计时: `Helvetica Neue, Helvetica, Arial`

### 字号层级

| Role | Font | Size | Weight | Line Height | Letter Spacing |
|------|------|------|--------|-------------|----------------|
| Display Hero | Kraken-Brand | 48px | 700 | 1.17 | -1px |
| Section Heading | Kraken-Brand | 36px | 700 | 1.22 | -0.5px |
| Sub-heading | Kraken-Brand | 28px | 700 | 1.29 | -0.5px |
| Feature Title | Kraken-Product | 22px | 600 | 1.20 | normal |
| Body | Kraken-Product | 16px | 400 | 1.38 | normal |
| Body Medium | Kraken-Product | 16px | 500 | 1.38 | normal |
| Button | Kraken-Product | 16px | 500–600 | 1.38 | normal |
| Caption | Kraken-Product | 14px | 400–700 | 1.43–1.71 | normal |
| Small | Kraken-Product | 12px | 400–500 | 1.33 | normal |
| Micro | Kraken-Product | 7px | 500 | 1.00 | uppercase |

## 组件与状态

> **中文导读**　以 `button-sample` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“观察价格波动”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `button-sample` | `圆角 {rounded.radius-12} · 背景色 #7132f5 · 文字色 #ffffff · 内边距 13px 16px` |

**中文初译与保留英文 · 待复核**

### 按钮

**初级紫色**
- Background: `#7132f5`
- 文本 : `#ffffff`
- 铺垫: 13px 16px
- 半径 : 12px

**紫色图示**
- Background: `#ffffff`
- 文本 : `#5741d8`
- 边框 : `1px solid #5741d8`
- 半径 : 12px

**紫色潜水艇**
- Background: `rgba(133,91,251,0.16)`
- 文本 : `#7132f5`
- 铺垫: 8px
- 半径 : 12px

**白按钮**
- Background: `#ffffff`
- 文本 : `#101114`
- 半径 : 10px
- 阴影 : `rgba(0,0,0,0.03) 0px 4px 24px`

**二级灰**
- Background: `rgba(148,151,169,0.08)`
- 文本 : `#101114`
- 半径 : 12px

### 徽章
- 成功 : `rgba(20,158,97,0.16)` 目标 `#026b3f` 文本, 单词 6px 半径
- 中立 : `rgba(104,107,130,0.12)` 目标 `#484b5e` 文本, 单词 8px 半径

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

**中文初译与保留英文 · 待复核**

### 间距 : 1px, 2px, 3px, 4px, 5px, 6px, 8px, 10px, 12px, 13px, 15px, 16px, 20px, 24px, 25px
### 边框半径 : 3px, 6px, 8px, 10px, 12px, 16px, 9999px, 50%

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。



**中文初译与保留英文 · 待复核**

- 浅意 : `rgba(0,0,0,0.03) 0px 4px 24px`
- 微量 : `rgba(16,24,40,0.04) 0px 1px 4px`

## 设计建议与禁忌

> **中文导读**　应用到数字资产时，保持“白底紫键轻阴影”的视觉层次。用于重装饰海报前，先复核信息密度与主操作的可见性。



**中文初译与保留英文 · 待复核**

### 建议做法
- 使用 Kraken 紫色( 紫色)#7132f5)用于CTAs和链接
- 应用 12px 在所有按钮上半径
- 使用 Kraken- 带过来 Kraken- 生产尸体

### 应避免的做法
- Don't use pill buttons — 12px is the max radius for buttons
- 千万别在定号外用其他紫色

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。



**中文初译与保留英文 · 待复核**

断点 : 375px, 425px, 640px, 768px, 1024px, 1280px, 1536px

## 提示词指南

> **中文导读**　本章保留设计提示示例。复用前请核对组件与正文实际规定的参数。



**中文初译与保留英文 · 待复核**

### 快速颜色引用
- 品牌 : Kraken 紫色( 紫色)`#7132f5`)
- 暗变体 : `#5741d8`
- 文字: 近黑 (`#101114`)
- 副文本: `#9497a9`
- 白种( 白种)`#ffffff`)

### 示例组件提示
- "Create hero: white background. Kraken-Brand 48px weight 700, letter-spacing -1px. Purple CTA (#7132f5, 12px radius, 13px 16px padding)."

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
