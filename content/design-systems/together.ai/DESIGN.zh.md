# Together AI · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　近黑背景中的暖色光晕衬托模型名称。吞吐与延迟分列，便于权衡。

Together AI 是一个 AI 云基础设施平台——涵盖模型推理、GPU 集群、微调等所有使“原生 AI 云”对开发者团队可交付的底层架构——品牌官网界面精准传达了这一定位：顶部是一个近乎黑色的首屏主视觉，中部是一条长条白色技术内容区域，以及一个反复出现的品牌元素——一个由橙色、洋红色和紫蓝色构成的渐变条——完整诠释了“我们不只是另一个灰调的企业级 SaaS 产品”。没有其他视觉系统。渐变是品牌的核心。

字体是第二个关键表达。每一页都采用两种字体：一种是定制的几何风格无衬线体（提取为 `The Future`），用于标题和正文，字重为 500，字间距紧凑且略带负值，使 64 像素的首屏标题呈现出倾注感而非机械排版；另一种是大写等宽字体的眉线（`PP Neue Montreal Mono`），用于标注每个板块、每个按钮以及每个表格的表头。标题采用句子式大写，所有技术内容均使用大写等宽字体。这种对比构成了品牌的语调幽默——平台严肃到使用等宽字体标注，又足够现代，不至于将标题也置于等宽字体中。

面板交替使用强烈对比：首屏主视觉 / 研究页 / “基于前沿研究”采用 `{colors.canvas-dark}`（`#010120`）色带；产品、定价和用户评价部分使用 `{colors.canvas}`（白色）；表头行和切换背景保留 `{colors.hairline}`；柔和的 `{colors.accent-mint}` 色调统计卡片打破中间白色区域。所有卡片均采用轻微圆角（`{rounded.sm}` 4 px），搭配极细边框——绝不使用阴影浮动效果。

**关键特性：**
- 一个黑色 `{colors.primary}` 的胶囊按钮承载所有转化目标，覆盖定价页、页脚、登录页。青绿色 `{colors.accent-mint}` 和白色胶囊按钮仅用于首屏场景。
- 三色品牌渐变（`{colors.accent-orange}` → `{colors.accent-magenta}` → `{colors.accent-periwinkle}`）构成全部装饰系统——仅用于首屏横幅图形，其他地方绝不简化为单色块。
- 所有大写等宽字体的眉线和按钮标签统一使用 `{typography.mono-caps-eyebrow}` / `{typography.mono-caps-button}`，涵盖页面标题、模型行表头、“按需”标签等定价表内容。
- 卡片边框采用轻微圆角（`{rounded.sm}` 4 px）；其中一项例外为定价标签内的胶囊按钮使用更紧凑的圆角（`{rounded.xs}` 3.25 px）；`{rounded.full}` 仅用于浮动聊天启动器球体。
- 双表面模式 — 交替使用 `{colors.canvas-dark}` 和 `{colors.canvas}` 条带；不包含中间灰色。唯一的软表面 `{colors.hairline}` 仅用于标记表格头部行。
- 每页底部设置一个巨大的 `together.ai` 字标横幅，采用 `{typography.display-xxl}` 字体并几乎融入画布背景 (`{colors.hairline}`)，作为“我们在此”的标志，同时也充当页脚分隔线。

## 配色

> **中文导读**　先看主色 `#000000`，再对照以下色值在背景、文字和操作中的分工。`primary`（#000000）、`on-primary`（#ffffff）、`ink`（#000000）、`body`（#959494）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#000000` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `ink` | `#000000` | `文字与图形` |
| `body` | `#959494` | `正文` |
| `hairline` | `#ebebeb` | `细边线` |
| `canvas` | `#ffffff` | `画布` |
| `canvas-dark` | `#010120` | `画布` |
| `surface-dark-soft` | `#313641` | `界面表面` |
| `hairline-on-dark` | `#26263a` | `细边线` |
| `on-dark` | `#ffffff` | `对应背景上的前景色` |
| `accent-orange` | `#fc4c02` | `强调` |
| `accent-magenta` | `#ef2cc1` | `强调` |
| `accent-periwinkle` | `#bdbbff` | `强调` |
| `accent-mint` | `#c8f6f9` | `强调` |

### 品牌与强调色
- **深黑** (`{colors.primary}` — `#000000`)：唯一的主操作按钮颜色。黑色胶囊按钮承载“登录”、“联系销售”、“立即开始”等所有页脚操作按钮。
- **品牌橙色** (`{colors.accent-orange}` — `#fc4c02`)：三色品牌渐变中的一个色段。出现在首屏横幅图形中；从未单独用作 UI 填充。
- **品牌洋红** (`{colors.accent-magenta}` — `#ef2cc1`)：渐变的第二个色段。
- **品牌淡紫** (`{colors.accent-periwinkle}` — `#bdbbff`)：渐变的第三个色段；也用于部分数据卡片的柔和填充。
- **品牌薄荷绿** (`{colors.accent-mint}` — `#c8f6f9`)：一种柔和的青色，位于渐变之外 —— 用于首屏次级操作按钮胶囊和 `stats-card-tinted` 卡片。

### 界面底色
- **画布色** (`{colors.canvas}` — `#ffffff`)：产品/定价/文档页面的默认背景色。
- **细线 / 画布软色** (`{colors.hairline}` — `#ebebeb`)：品牌唯一的软表面色调 —— 用于数据表格头部行、切换胶囊轨道，以及表行之间的 1 px 分隔线。
- **深色画布** (`{colors.canvas-dark}` — `#010120`): 品牌深色首屏背景；出现在 `hero-band-dark` 和 `research-band-dark` 上。
- **细线** (`{colors.hairline}` — `#ebebeb`): 在浅色背景上使用 1 px 的分隔线 — 表格行、卡片边框、徽章边框。
- **深色背景上的细线** (`{colors.hairline-on-dark}` — `#26263a`): 在 `{colors.canvas-dark}` 背景上使用 1 px 的分隔线和徽章背景；由品牌深色半透明白色细线预混合生成。
- **深色软填充** (`{colors.surface-dark-soft}` — `#313641`): 用于深色带卡片内部的稍亮深色填充。

### 文字
- **墨色** (`{colors.ink}` — `#000000`): 所有标题和正文段落出现在浅色背景上。
- **正文** (`{colors.body}` — `#959494`): 次要文本 — 标题说明、表格单元格次级值、页脚链接文字。由品牌半透明黑色 40 % 正文色预混合生成。
- **正文弱化** (`{colors.body}` — `#959494`): 在浅色背景上所有大写等宽眉文字颜色也基于此色调 — 无单独的“弱化”色，品牌保持次要文本与说明文字一致。
- **在深色背景上的文字** (`{colors.on-dark}` — `#ffffff`): 所有在 `{colors.canvas-dark}` 背景上的文字。

### 语义色
品牌在其公共界面中并未维护独立的错误/成功色板；验证提示使用主色黑色或品牌渐变色，具体取决于上下文。此处未明确记录显式的错误红色、成功绿色或警告黄色——采用框架默认值是合适的。

### 品牌渐变
品牌的标志性装饰是一个从 `{colors.accent-orange}` → `{colors.accent-magenta}` → `{colors.accent-periwinkle}` 的三段渐变，作为唯一装饰性金属元素（首屏横幅图形）使用。将渐变视为一个整体对象——不得将其裁剪为单一颜色，不得重新排列色段，也不得添加第四色段。用于大尺寸场景；绝不可缩小至图标尺寸。

## 字体排版

> **中文导读**　标题样张使用 `The Future, Inter, Helvetica Neue, Arial, sans-serif`，字号 `64px`，字重 `500`，行高 `70.4px`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xxl` | `The Future, Inter, Helvetica Neue, Arial, sans-serif` | `64px` | `500` | `70.4px` | `-1.92px` |
| `display-xl` | `The Future, Inter, Helvetica Neue, Arial, sans-serif` | `40px` | `500` | `48px` | `-0.8px` |
| `display-lg` | `The Future, Inter, Helvetica Neue, Arial, sans-serif` | `28px` | `500` | `32.2px` | `-0.42px` |
| `display-md` | `The Future, Inter, Helvetica Neue, Arial, sans-serif` | `22px` | `500` | `25.3px` | `-0.22px` |
| `body-lg` | `The Future, Inter, Helvetica Neue, Arial, sans-serif` | `18px` | `400` | `23.4px` | `-0.18px` |
| `body-lg-strong` | `The Future, Inter, Helvetica Neue, Arial, sans-serif` | `18px` | `500` | `23.4px` | `-0.18px` |
| `body-md` | `The Future, Inter, Helvetica Neue, Arial, sans-serif` | `16px` | `400` | `20.8px` | `-0.16px` |
| `body-md-strong` | `The Future, Inter, Helvetica Neue, Arial, sans-serif` | `16px` | `500` | `20.8px` | `-0.16px` |
| `caption` | `The Future, Inter, Helvetica Neue, Arial, sans-serif` | `14px` | `400` | `19.6px` | `未指定` |
| `caption-strong` | `The Future, Inter, Helvetica Neue, Arial, sans-serif` | `14px` | `500` | `19.6px` | `未指定` |
| `mono-caps-button` | `PP Neue Montreal Mono, ui-monospace, SF Mono, Menlo, monospace` | `16px` | `500` | `16px` | `0.08px` |
| `mono-caps-eyebrow` | `PP Neue Montreal Mono, ui-monospace, SF Mono, Menlo, monospace` | `11px` | `500` | `11px` | `0.55px` |
| `mono-caps-label` | `PP Neue Montreal Mono, ui-monospace, SF Mono, Menlo, monospace` | `11px` | `500` | `15.4px` | `0.055px` |
| `mono-caption` | `PP Neue Montreal Mono, ui-monospace, SF Mono, Menlo, monospace` | `10px` | `400` | `14px` | `0.05px` |

### 字体族
两个字体族承载整个系统：

1. **定制几何无衬线展示字体**（提取名 `The Future`）用于所有标题、导语、正文、非全大写按钮文字及行内链接。常用字重为 400 和 500，不使用粗体（700）或更重字形。负字距让文字略显紧缩，行文连贯。展示文字字距 `-1.92 px`（字号 64 px），正文字距 `-0.16 px`（字号 16 px）。
2. **一种大写单字体的字幕字体**（提取为 `PP Neue Montreal Mono`），用于每一个眉线、按钮标签、表格表头单元格和定价表标签。字重 500，字号 11–16 px；始终大写；正向字间距（`0.05 – 0.55 px`）。该单字体承载品牌的技术语调——所有标注为“PRICING”、“INFERENCE”、“MODEL”、“GPU”、“GA-DEC '25”的标签均使用此字体。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xxl}` | 64px | 500 | 70.4px | -1.92px | 首屏标题（“在AI原生云上构建未来”）。 |
| `{typography.display-xl}` | 40px | 500 | 48px | -0.8px | 小节标题（“Together AI平台”、“在Together AI上开始构建”）。 |
| `{typography.display-lg}` | 28px | 500 | 32.2px | -0.42px | 子小节标题和数据卡片中的大数字。 |
| `{typography.display-md}` | 22px | 500 | 25.3px | -0.22px | 卡片标题、研究卡片的标题。 |
| `{typography.body-lg}` | 18px | 400 | 23.4px | -0.18px | 小节标题下方的首段段落。 |
| `{typography.body-lg-strong}` | 18px | 500 | 23.4px | -0.18px | 段落中的强调文本。 |
| `{typography.body-md}` | 16px | 400 | 20.8px | -0.16px | 默认正文段落。 |
| `{typography.body-md-strong}` | 16px | 500 | 20.8px | -0.16px | 加粗的行内正文。 |
| `{typography.caption}` | 14px | 400 | 19.6px | 0 | 细体文字、页脚次级文本。 |
| `{typography.caption-strong}` | 14px | 500 | 19.6px | 0 | 加粗的字幕。 |
| `{typography.mono-caps-button}` | 16px | 500 | 16px | 0.08px | 主操作按钮标签——大写，单字体。 |
| `{typography.mono-caps-eyebrow}` | 11px | 500 | 11px | 0.55px | 首屏主视觉、表格表头单元格标签。|
| `{typography.mono-caps-label}` | 11px | 500 | 15.4px | 0.055px | 文本上下文中内嵌的标签标签。|
| `{typography.mono-caption}` | 10px | 400 | 14px | 0.05px | 等宽细体字（在代码编辑器示意图内部）。|

### 排版原则
- **双字体对比是语气。** 无衬线字体用于叙事；大写等宽字体用于技术标签。绝不允许等宽字体承载一段段落；绝不允许无衬线字体承载按钮标签。
- **仅在无衬线字体上使用负字距。** 等宽字体采用小幅正字距；反其道而行之是错误的。
- **标题保持句子式大写。** 每一次全大写都属于等宽字体。混合使用全大写显示会模糊对比度。

### 关于字体替代方案
两种主要字体为专有字体。开源替代方案：
- **无衬线字体** — *Inter* (400 / 500) 开启 `font-feature-settings: "ss01"` 后最接近；在显示尺寸下将字距收紧约 0.6 %，以契合品牌的压缩风格。*Geist* 是第二佳选择，但显得略宽。
- **大写字母等宽眉部** — *JetBrains Mono* 或 *Geist Mono*（字重 500）在 11 px 下，开启 `text-transform: uppercase`，当字距调整至 `0.04em` 时，语气与品牌一致。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xxs`（2px）、`xs`（4px）、`sm`（8px）、`md`（12px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xxs` | `2px` |
| `xs` | `4px` |
| `sm` | `8px` |
| `md` | `12px` |
| `lg` | `16px` |
| `xl` | `20px` |
| `2xl` | `24px` |
| `3xl` | `32px` |
| `4xl` | `44px` |
| `5xl` | `48px` |
| `6xl` | `55.2px` |
| `section` | `80px` |

### 间距系统
- **基础单位**：4 px。几乎每一个捕获的值都是 4 的倍数，有两个例外（7.2 px，55.2 px），是间隙倍数衍生物，而非布局决策。
- **令牌**：`{spacing.xxs}` 2 px · `{spacing.xs}` 4 px · `{spacing.sm}` 8 px · `{spacing.md}` 12 px · `{spacing.lg}` 16 px · `{spacing.xl}` 20 px · `{spacing.2xl}` 24 px · `{spacing.3xl}` 32 px · `{spacing.4xl}` 44 px · `{spacing.5xl}` 48 px · `{spacing.6xl}` 55.2 px · `{spacing.section}` 80 px。
- **区块内边距**：营销区块在桌面端使用 `{spacing.section}` 80 px 的上/下边距。首屏和“研究”深色区块保持 80 px 的节奏；定价表格收紧至 `{spacing.5xl}`，以确保密集数据可读。
- **卡片内部边距**：研究卡片和评价卡片内部边距为 `{spacing.2xl}` 24 px；统计卡片使用 `{spacing.3xl}` 32 px，为大数字留出呼吸空间。
- **行内间距**：按钮 + 导航行在兄弟元素之间使用 `{spacing.md}` 12 px；标签组使用 `{spacing.sm}` 8 px。

### 网格与容器
- **最大宽度**：约 1280 px 的桌面容器宽度；无内容超出该范围。在桌面端内容居中，水平栏间距为 `{spacing.3xl}` 32 px，在移动端为 `{spacing.lg}` 16 px。
- **列模式**：
  - 研究与用户评价网格：桌面端 3 列，移动端 1 列。
  - 统计卡片网格：桌面端 3 列，移动端 1 列。
  - 文章卡片网格：桌面端 2 列，移动端 1 列。
  - 定价数据表：占满可用宽度，移动端按模型逐行堆叠。
  - 首屏：桌面端按 50 / 50 分栏，左侧标题、右侧飘带图形。移动端上下排列，图形在上。

### 空白空间设计哲学
表面对比度完成大部分层级区分。深色带结束 → 80 px 的留白 → 下一个浅色带开始。在带内，标题与导语紧密相邻（两者间距为 `{spacing.lg}` 16 px），之后再出现更宽的间距，直至支持性视觉元素或 CTA 集群。在价格数据表格中，品牌保持行间距紧凑（垂直间距为 `{spacing.md}` 12 px）——表格看起来更像一张表格而非营销组件。

### 响应式策略

#### 断点

| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端 | < 479px | 首屏主视觉堆叠；导航折叠为汉堡菜单；所有多列网格降为 1 列及以上。 |
| 移动端大屏 | 479–767px | 与移动端相同；部分表格启用横向滚动。 |
| 平板 | 768–991px | 文章网格变为 2 列及以上；评价网格仅在容器宽度 > 900 px 时保持 3 列及以上，否则为 1 列及以上。 |
| 桌面端 | 992–1279px | 完整的 3 列及以上研究网格，2 列及以上文章网格，首屏主视觉为 50/50 分屏。 |
| 大桌面端 | ≥ 1280px | 容器宽度限制为 1280 px；色彩带保持边缘对齐，内容居中对齐。 |

#### 触摸目标
单色按钮标签设置为 16 px；结合 `{spacing.xs}` 4 px 的上/下间距和 24 px 的水平内边距，主胶囊按钮的高度约为 32 px。在移动端视口，按钮高度通过触控行内的额外垂直内边距增加至 ≥ 44 px，满足 WCAG AAA 标准。圆形图标按钮（`button-icon-circular`）在所有视口下最小渲染为 44 × 44 px。

#### 压缩策略
- **导航栏**：桌面端为完整链接行 + 黑色“登录”胶囊按钮 + “立即开始”胶囊按钮。移动端折叠为 Logo + 汉堡菜单；菜单以全层覆盖抽屉形式展开，链接列表垂直堆叠。
- **首屏主视觉**：桌面端为标题居左 + 右侧渐变横幅（50 / 50）。移动端标题堆叠在较小规模横幅之上，永不位于下方。
- **研究板块**：桌面端 4 列以上网格缩减为平板端 2 列以上，移动端为 1 列以上。卡片边框保持一致。
- **定价数据表格**：桌面端为全宽显示，所有列可见。平板端通过子标签行启用横向滚动。移动端行内单元格堆叠，将型号名称置于价格区块之上。
- **页脚品牌横幅**：实现流式缩放 — 大型 `together.ai` 品牌标识始终保持边缘对齐，无论视口大小如何。

#### 图片行为
- **首屏横幅图形**：以 SVG 形式渲染，随首屏容器流畅缩放；永不裁剪，永不重新定位。
- **用户评价头像**：方形或 4:5 头像，顶部硬裁剪；网格中保持一致的方形边框。
- **文章缩略图**：16:9 横向图，仅图片部分填充卡片顶部，图像区域使用 `{rounded.sm}` 角。
- **Logo 条**：客户 Logo 以灰度 SVG 形式在包裹的弹性行中呈现。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 级别 0 — 平面 | 无阴影，无边框。 | 光色背景上的多数卡片依靠极细边框，而非阴影。 |
| 级别 1 — 极细边框 | 1 px 实线 `{colors.hairline}` 在 `{colors.canvas}` 卡片上。 | 用户评价卡片、文章卡片、数据表行。 |
| 级别 2 — 极细边框在深色背景上 | 1 px 实线 `{colors.surface-dark-soft}` 在 `{colors.canvas-dark}` 卡片上。 | 研究带卡片、深色背景徽章。 |
| 级别 3 — 软阴影 | `rgba(1, 1, 32, 0.1) 0px 4px 10px 0px` — 几乎不可察觉的阴影，带有品牌深海军蓝调色。 | 浮动元素（聊天启动器球、出现时的底部固定导航行）。 |

### 装饰性深度
- **渐变横幅作为深度效果**：首屏三段式渐变横幅是页面唯一的真正氛围效果。它通过层层叠加的半透明形状循环呈现，暗示深度，但始终不脱离品牌色系。
- **代码编辑器mockup作为节段分隔**：产品带内原本为白色的部分中嵌入一个深色代码编辑器背景，形成一步提升，呼应首屏极性反转。
- **字标横幅作为终端深度**：底部巨大的`together.ai`字母在技术上位于`{colors.canvas}`内部，但色调倾向`{colors.hairline}`，呈现出微弱的 stencil 效果，为页面带来最终的“你已抵达”收尾。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（3.25px）、`sm`（4px）、`md`（8px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `3.25px` |
| `sm` | `4px` |
| `md` | `8px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 首屏/研究全屏带；页脚字标横幅。|
| `{rounded.xs}` | 3.25px | 价格页中稍紧凑的子标签和轮廓按钮。|
| `{rounded.sm}` | 4px | 品牌的默认圆角——按钮、徽章、卡片、数据表行、统计模块。|
| `{rounded.md}` | 8px | “全栈云”部分内的功能标签胶囊形，以及更大的定价标签容器。|
| `{rounded.full}` | 9999px | 浮动聊天启动器球体（`button-icon-circular`）。系统中唯一的完整胶囊形。|

### 摄影几何
- **首屏横幅**：SVG渐变，自由形态；无宽高比限制。
- **客户Logo**：矢量图，以一致高度（~24 px）渲染为灰度图，在包裹的弹性行中排列
- **用户评价头像**：1:1方框裁剪，硬边角——无头像胶囊形。
- **文章缩略图**：16:9，仅在图片上设置 `{rounded.sm}` 4 px 的上角圆角；卡片边框保持方形。

## 组件与状态

> **中文导读**　以 `nav-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“比较推理吞吐”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `nav-bar` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 内边距 {spacing.lg} {spacing.3xl}` |
| `nav-link` | `文字色 {colors.on-dark} · 排版 {typography.body-md}` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.mono-caps-button} · 圆角 {rounded.sm} · 内边距 {spacing.xs} {spacing.2xl}` |
| `button-secondary-mint` | `背景色 {colors.accent-mint} · 文字色 {colors.ink} · 排版 {typography.mono-caps-button} · 圆角 {rounded.sm} · 内边距 {spacing.xs} {spacing.2xl}` |
| `button-secondary-white` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.mono-caps-button} · 圆角 {rounded.sm} · 内边距 {spacing.xs} {spacing.2xl}` |
| `button-ghost-on-dark` | `背景色 {colors.surface-dark-soft} · 文字色 {colors.on-dark} · 排版 {typography.mono-caps-button} · 圆角 {rounded.sm}` |
| `button-outline` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 rgba(0, 0, 0, 0.08) · 排版 {typography.mono-caps-button} · 圆角 {rounded.xs}` |
| `button-icon-circular` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 圆角 {rounded.full}` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 rgba(0, 0, 0, 0.08) · 排版 {typography.body-md} · 圆角 {rounded.sm}` |
| `badge-neutral` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 rgba(0, 0, 0, 0.08) · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 {spacing.xxs} {spacing.sm}` |
| `badge-subtle-on-dark` | `背景色 {colors.surface-dark-soft} · 文字色 {colors.on-dark} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 {spacing.xxs} {spacing.sm}` |
| `hero-band-dark` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 排版 {typography.display-xxl} · 内边距 {spacing.section} {spacing.3xl}` |
| `research-band-dark` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 排版 {typography.display-xl} · 内边距 {spacing.section} {spacing.3xl}` |
| `feature-tab-pill` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md-strong} · 圆角 {rounded.sm} · 内边距 {spacing.md} {spacing.2xl}` |
| `pricing-sub-tab` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.xs} · 内边距 {spacing.sm} {spacing.lg}` |
| `stats-card-tinted` | `背景色 {colors.accent-mint} · 文字色 {colors.ink} · 排版 {typography.display-xl} · 圆角 {rounded.sm} · 内边距 {spacing.3xl}` |
| `research-card` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 边框色 rgba(255, 255, 255, 0.12) · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 {spacing.2xl}` |
| `testimonial-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 圆角 {rounded.sm} · 内边距 {spacing.2xl}` |
| `article-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.display-md} · 圆角 {rounded.sm} · 内边距 {spacing.2xl}` |
| `code-editor-mockup` | `背景色 {colors.canvas-dark} · 文字色 {colors.on-dark} · 排版 {typography.mono-caption} · 圆角 {rounded.sm} · 内边距 {spacing.2xl}` |
| `data-table-row` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 rgba(0, 0, 0, 0.08) · 排版 {typography.body-md} · 内边距 {spacing.md} {spacing.lg}` |
| `data-table-header` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.mono-caps-eyebrow} · 内边距 {spacing.md} {spacing.lg}` |
| `toggle-pill-group` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.mono-caps-button} · 圆角 {rounded.sm} · 内边距 {spacing.xs}` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-md} · 内边距 {spacing.section} {spacing.3xl}` |
| `footer-wordmark-banner` | `背景色 {colors.canvas} · 文字色 {colors.body} · 排版 {typography.display-xxl}` |
| `ex-pricing-tier` | `description Default Pricing tier card. Mirrors article-card chrome on canvas-soft surface with a hairline border. · 背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 rgba(0, 0, 0, 0.08) · 圆角 {rounded.sm} · 内边距 {spacing.3xl}` |
| `ex-pricing-tier-featured` | `description Featured tier — polarity-flipped to canvas-dark with white text. · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.sm} · 内边距 {spacing.3xl}` |
| `ex-product-selector` | `description What's Included summary card — repurposed for the brand's GPU / inference packaging tiers. · 背景色 {colors.canvas} · 圆角 {rounded.sm} · 内边距 {spacing.2xl}` |
| `ex-cart-drawer` | `description Subscription summary — line items per add-on (NOT a literal e-commerce cart). · 背景色 {colors.canvas} · 圆角 {rounded.sm} · 内边距 {spacing.2xl} · item-divider {colors.hairline}` |
| `ex-app-shell-row` | `description Sidebar nav row. Active state uses brand primary as a left-edge indicator bar. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.sm} · 内边距 {spacing.md} {spacing.lg}` |
| `ex-data-table-cell` | `description Mirrors the brand's pricing-page table. Header uses mono-caps-eyebrow uppercase; body uses body-md. · headerBackground {colors.hairline} · 表头排版 {typography.mono-caps-eyebrow} · 正文排版 {typography.body-md} · cellPadding {spacing.md} {spacing.lg} · rowBorder {colors.hairline}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Mirrors article-card chrome with text-input primitives inside. · 背景色 {colors.canvas} · 圆角 {rounded.sm} · 内边距 {spacing.3xl}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as article-card; relies on tinted scrim instead of card shadow. · 背景色 {colors.canvas} · 圆角 {rounded.sm} · 内边距 {spacing.3xl}` |
| `ex-empty-state-card` | `description Empty-state illustration frame. Generous padding on canvas-soft surface. · 背景色 {colors.canvas} · 圆角 {rounded.sm} · 内边距 {spacing.5xl} · 图注排版 {typography.body-md}` |
| `ex-toast` | `description Toast notification surface — flat-cornered article-card chrome with a soft brand-tinted drop shadow. · 背景色 {colors.canvas} · 圆角 {rounded.sm} · 内边距 {spacing.md} {spacing.lg} · 排版 {typography.body-md}` |

### 按钮

**`button-primary`** — 承载所有主要操作按钮的黑色胶囊形按钮。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，标签使用 `{typography.mono-caps-button}`（大写等宽字体，16 px / 500 / 0.08 px 字距），形状 `{rounded.sm}` 4 px，内边距 `{spacing.xs} {spacing.2xl}`。无阴影。

**`button-secondary-mint`** — 首屏次要操作按钮胶囊形按钮。
- 背景 `{colors.accent-mint}`，文字 `{colors.ink}`，与 `button-primary` 保持相同的字体和形状。仅在首屏场景中出现。

**`button-secondary-white`** — 与 `button-secondary-mint` 配对的白色胶囊形按钮，位于首屏内部。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，相同的字体和形状。始终紧邻 mint 或 primary 按钮放置。

**`button-ghost-on-dark`** — 用于深色首屏或研究界面的半透明按钮。
- 背景 `{colors.surface-dark-soft}`，文字 `{colors.on-dark}`，形状 `{rounded.sm}` 4 px。用于深色条带上的“阅读更多”/“观看公告”等交互提示。

**`button-outline`** — 用于定价页面和功能开关内的白色背景白色文字轮廓按钮。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线 `{colors.hairline}` 边框，形状 `{rounded.xs}` 3.25 px。

**`button-icon-circular`** — 每页右下角的悬浮聊天启动器球体。
- 背景 `{colors.primary}`，白色图标，形状 `{rounded.full}`。系统中唯一的完全胶囊形按钮。

### 卡片与容器

**`research-card`** — 黑暗背景上“扎根于前沿研究”的带状区域中的 4 列网格卡片。
- 背景 `{colors.canvas-dark}`，文字 `{colors.on-dark}`，1 px 实线 `{colors.surface-dark-soft}` 边框，内边距 `{spacing.2xl}`，形状 `{rounded.sm}` 4 px。内部：等宽粗体标题标签 + 主标题 + 正文段落。

**`testimonial-card`** — “AI原生开发者基于Together AI” 的 3 列卡片。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.2xl}`，形状 `{rounded.sm}` 4 px。内部：1:1 人物头像裁剪 + 主标题（display-md）+ 正文引述 + 等宽副标题数据行。

**`article-card`** — “Together AI 最新动态” 文章卡片的 2 列布局。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.2xl}`，形状 `{rounded.sm}` 4 px。内部：16:9 图片置于顶部 + 等宽粗体标题标签 + 主标题（display-md）+ 正文摘要 + 等宽副标题署名。

**`code-editor-mockup`** — 产品带内深色代码预览界面。
- 背景 `{colors.canvas-dark}`，文字 `{colors.on-dark}`，正文使用 `{typography.mono-caption}`，内边距 `{spacing.2xl}`，形状 `{rounded.sm}` 4 px。窗口边框保持极简——无交通灯小点，无标题栏。

**`stats-card-tinted`** — 白色中部带上的柔和色调统计卡片（青绿、桃粉、薰衣草色）。
- 背景 `{colors.accent-mint}`（或同级强调色调），文字 `{colors.ink}`，大数字使用 `{typography.display-xl}` + 标签使用 `{typography.mono-caps-eyebrow}`，内边距 `{spacing.3xl}`，形状 `{rounded.sm}` 4 px。

### 输入与表单

**`text-input`** — 启动加速器申请表中的表单输入项。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线 `{colors.hairline}` 边框，正文使用 `{typography.body-md}` 字体，形状为 `{rounded.sm}` 4 px。

### 导航

**`nav-bar`** — 固定在顶部的导航栏。
- 背景 `{colors.canvas-dark}` 在首屏带，用户滚动超过首屏后切换为 `{colors.canvas}`。文字在深色背景上为 `{colors.on-dark}`，在白色背景上为 `{colors.ink}`。布局：logo 左对齐，链接行居中，"Contact sales" + "Sign in" 右对齐。

**`nav-link`** — 位于 `nav-bar` 内部的居中链接行。
- 文字 `{colors.on-dark}`（或滚动后为 `{colors.ink}`），使用 `{typography.body-md}` 400 字重。链接之间 sibling 间距为 `{spacing.2xl}` 24 px。

**`footer`** — 底部 4 列导航。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，内边距 `{spacing.section} {spacing.3xl}`。标题标签使用 `{typography.mono-caps-eyebrow}`；链接行使用 `{typography.body-md}`。

### 标志性组件

**`hero-band-dark`** — 每个产品/营销页面打开的深海军蓝色首屏带。
- 背景 `{colors.canvas-dark}`，文字 `{colors.on-dark}`，内边距 `{spacing.section} {spacing.3xl}`。标题使用 `{typography.display-xxl}`（句子大小写，永不全大写）。标题标签使用 `{typography.mono-caps-eyebrow}`。双列布局：左侧为标题 + 主操作按钮集群，右侧为渐变 ribbon SVG。

**`research-band-dark`** — 包含“扎根于前沿研究”4 的卡片网格的深海军蓝色带。
- 背景 `{colors.canvas-dark}`，文字 `{colors.on-dark}`，内边距 `{spacing.section} {spacing.3xl}`。章节标题使用 `{typography.display-xl}`，后接 `research-card` 网格。

**`feature-tab-pill`** — “全栈云”部分内部的标签胶囊行。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，标签使用 `{typography.body-md-strong}` 字体，内边距 `{spacing.md} {spacing.2xl}`，形状为 `{rounded.md}` 8 px。标签组置于 `{colors.hairline}` 轨道上。

**`pricing-sub-tab`** — 价格页模型表格内的二级标签行（文本 / 视觉 / 图像 / 音频 / 视频）。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，标签在 `{typography.body-md}`，内边距 `{spacing.sm} {spacing.lg}`，形状 `{rounded.xs}` 3.25 px。

**`data-table-row`** — 价格服务器推理表格内的模型行。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线 `{colors.hairline}` 底边框，内边距 `{spacing.md} {spacing.lg}`。内部包含：模型图标 + 模型名称（display sans）+ 输入成本单元格 + 输出成本单元格。

**`data-table-header`** — 表格头部行。
- 背景 `{colors.hairline}`，文字 `{colors.body}`，使用 `{typography.mono-caps-eyebrow}`（大写等宽字体），内边距 `{spacing.md} {spacing.lg}`。

**`toggle-pill-group`** — 细调表格上方的“标准定价 / 批量定价”分段控件。
- 背景 `{colors.hairline}` 轨道，独立胶囊形 `{colors.canvas}`（未激活）或 `{colors.primary}`（已激活），标签在 `{typography.mono-caps-button}`，形状 `{rounded.sm}` 4 px，轨道内边距 `{spacing.xs}`。

**`badge-neutral`** — 在浅色背景上的行内标签胶囊。
- 背景 `{colors.hairline}`，文字 `{colors.ink}`，正文在 `{typography.body-md}`，1 px 实线 `{colors.hairline}` 边框，内边距 `{spacing.xxs} {spacing.sm}`，形状 `{rounded.sm}` 4 px。

**`badge-subtle-on-dark`** — 在深色首屏/研究背景上的行内标签胶囊。
- 背景 `{colors.surface-dark-soft}`，文字 `{colors.on-dark}`，正文在 `{typography.body-md}`，内边距 `{spacing.xxs} {spacing.sm}`，形状 `{rounded.sm}` 4 px。

**`footer-wordmark-banner`** — 每页底部的巨型 `together.ai` 字标。
- 背景 `{colors.canvas}`，字标颜色 `{colors.hairline}`（浅 stencil 色调），使用 `{typography.display-xxl}` 字体，根据视口宽度流畅缩放。边缘到边缘，方形圆角。作为页面的最终签章。

### 示例（示意性）

> 自动推导的套件镜像演示界面 (`scripts/derive-examples-block.mjs`)。每个 `ex-*` 条目引用品牌原生组件，以便下游消费者 (`/preview-design`, `/generate-kit`) 一致地重新包装相同的 10 界面。`TO_FILL` 标记表示缺失的组件 —— 在 LLM 判断阶段解决。

**`ex-pricing-tier`** — 默认定价层级卡片。复用功能卡片的边框样式，搭配品牌 canvas-soft 界面底色。
- 属性：`backgroundColor`, `textColor`, `borderColor`, `rounded`, `padding`

**`ex-pricing-tier-featured`** — 精选/突出层级 —— 极性反转的界面（浅色模式下为深色填充+浅色文字，深色模式下为浅色填充+深色文字）。
- 属性：`backgroundColor`, `textColor`, `rounded`, `padding`

**`ex-product-selector`** — 包含内容摘要卡片 —— 针对 SaaS / B2B 领域重新使用（并非实际的产品图集）。
- 属性：`backgroundColor`, `rounded`, `padding`

**`ex-cart-drawer`** — 订阅摘要 —— 针对 SaaS / B2B 领域重新使用（按附加项列出行项，非实际购物车）。
- 属性：`backgroundColor`, `rounded`, `padding`, `item-divider`

**`ex-app-shell-row`** — 应用外壳示例中的侧边栏导航行。激活状态使用品牌主色作为指示。
- 属性：`backgroundColor`, `activeIndicator`, `rounded`, `padding`

**`ex-data-table-cell`** — 默认数据表格的表头与表体边框样式。表头使用等宽大写标题字体；正文使用 body-sm 字体。
- 属性：`headerBackground`, `headerTypography`, `bodyTypography`, `cellPadding`, `rowBorder`

**`ex-auth-form-card`** — 登录/注册卡片。复用功能卡片的边框样式，内部嵌入文本输入组件。
- 属性：`backgroundColor`, `rounded`, `padding`

**`ex-modal-card`** — 模态对话框界面 — 与功能卡片相同的边框样式，带有提升的阴影。
- 属性：`backgroundColor`, `rounded`, `padding`

**`ex-empty-state-card`** — 空状态插图框架。
- 属性：`backgroundColor`, `rounded`, `padding`, `captionTypography`

**`ex-toast`** — 提示通知界面 — 功能卡片形状 + 中等阴影。
- 属性：`backgroundColor`, `rounded`, `padding`, `typography`

## 设计建议与禁忌

> **中文导读**　应用到模型服务时，保持“近黑暖光模型展台”的视觉层次。用于办公表格前，先复核信息密度与主操作的可见性。

### 做
- 每个主操作按钮（CTA）统一使用 `{colors.primary}`（`#000000`）。每个可见视口一个黑色胶囊形按钮——这种一致性构成了品牌的完整转化故事。
- 每个板块标题和按钮标签均使用 `{typography.mono-caps-button}` / `{typography.mono-caps-eyebrow}` —— 大写等宽字体，正向字距。
- 仅在首屏主视觉尺度下搭配品牌渐变色（`{colors.accent-orange}` → `{colors.accent-magenta}` → `{colors.accent-periwinkle}`）。渐变是品牌的核心视觉元素；绝不缩小至图标尺寸。
- 页面界面底色按 `{colors.canvas-dark}` → `{colors.canvas}` → `{colors.canvas-dark}` 的节奏循环；深浅对比带来的层次感，比任何阴影更突出层级感。
- 全系统卡片和按钮统一使用 `{rounded.sm}` 4 px 圆角；仅将 `{rounded.full}` 保留用于单个悬浮的聊天启动球。
- 在每页长页面底部渲染巨型 `together.ai` 字标横幅，使用 `{typography.display-xxl}` 颜色，向 `{colors.hairline}` 偏移调色，使其呈现 stencil 效果——而非厚重的页脚标题。

### 不做
- 不引入第五种强调色。三段式渐变 + 绿色胶囊色构成完整的装饰色系；新增强调色会削弱品牌一致性。
- 不要在正文中使用等宽字体。等宽字体仅用于标签；长段落的等宽字体看起来像控制台日志，而非营销文案。
- 不要在左对齐的显示标题下方将正文段落居中对齐。品牌在文案层级中保持文本块对齐一致性。
- 不要在浅色背景卡片上添加柔和的阴影。品牌使用细线和表面对比来体现层级；柔和阴影仅用于浮动聊天启动器的球体。
- 不要将品牌渐变简化为单色填充，不要重新排列其色阶，也不要添加第四色阶。渐变是固定元素。
- 不要将主操作按钮形状改为完整胶囊形 `{rounded.full}`。品牌CTA的形状是轻微圆角的矩形，绝不会是完整胶囊形。
- 不要在标题中使用全大写等宽字体。每一个全大写时刻都属于等宽字体；每一个标题都应属于显示无衬线字体的句子格式。

## 设计词元原值

```yaml
---
version: alpha
name: Together-AI-Inspired-design-analysis
description: An inspired interpretation of Together AI's design language — an AI infrastructure platform whose surface alternates between near-black hero bands (with a three-color orange-magenta-periwinkle gradient as the single piece of brand chrome) and bright white research / pricing / docs bands, knit together by a custom display sans and an uppercase mono eyebrow face.

colors:
  primary: "#000000"
  on-primary: "#ffffff"
  ink: "#000000"
  body: "#959494"
  hairline: "#ebebeb"
  canvas: "#ffffff"
  canvas-dark: "#010120"
  surface-dark-soft: "#313641"
  hairline-on-dark: "#26263a"
  on-dark: "#ffffff"
  accent-orange: "#fc4c02"
  accent-magenta: "#ef2cc1"
  accent-periwinkle: "#bdbbff"
  accent-mint: "#c8f6f9"

typography:
  display-xxl:
    fontFamily: The Future, Inter, Helvetica Neue, Arial, sans-serif
    fontSize: 64px
    fontWeight: 500
    lineHeight: 70.4px
    letterSpacing: -1.92px
  display-xl:
    fontFamily: The Future, Inter, Helvetica Neue, Arial, sans-serif
    fontSize: 40px
    fontWeight: 500
    lineHeight: 48px
    letterSpacing: -0.8px
  display-lg:
    fontFamily: The Future, Inter, Helvetica Neue, Arial, sans-serif
    fontSize: 28px
    fontWeight: 500
    lineHeight: 32.2px
    letterSpacing: -0.42px
  display-md:
    fontFamily: The Future, Inter, Helvetica Neue, Arial, sans-serif
    fontSize: 22px
    fontWeight: 500
    lineHeight: 25.3px
    letterSpacing: -0.22px
  body-lg:
    fontFamily: The Future, Inter, Helvetica Neue, Arial, sans-serif
    fontSize: 18px
    fontWeight: 400
    lineHeight: 23.4px
    letterSpacing: -0.18px
  body-lg-strong:
    fontFamily: The Future, Inter, Helvetica Neue, Arial, sans-serif
    fontSize: 18px
    fontWeight: 500
    lineHeight: 23.4px
    letterSpacing: -0.18px
  body-md:
    fontFamily: The Future, Inter, Helvetica Neue, Arial, sans-serif
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20.8px
    letterSpacing: -0.16px
  body-md-strong:
    fontFamily: The Future, Inter, Helvetica Neue, Arial, sans-serif
    fontSize: 16px
    fontWeight: 500
    lineHeight: 20.8px
    letterSpacing: -0.16px
  caption:
    fontFamily: The Future, Inter, Helvetica Neue, Arial, sans-serif
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19.6px
  caption-strong:
    fontFamily: The Future, Inter, Helvetica Neue, Arial, sans-serif
    fontSize: 14px
    fontWeight: 500
    lineHeight: 19.6px
  mono-caps-button:
    fontFamily: PP Neue Montreal Mono, ui-monospace, SF Mono, Menlo, monospace
    fontSize: 16px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0.08px
  mono-caps-eyebrow:
    fontFamily: PP Neue Montreal Mono, ui-monospace, SF Mono, Menlo, monospace
    fontSize: 11px
    fontWeight: 500
    lineHeight: 11px
    letterSpacing: 0.55px
  mono-caps-label:
    fontFamily: PP Neue Montreal Mono, ui-monospace, SF Mono, Menlo, monospace
    fontSize: 11px
    fontWeight: 500
    lineHeight: 15.4px
    letterSpacing: 0.055px
  mono-caption:
    fontFamily: PP Neue Montreal Mono, ui-monospace, SF Mono, Menlo, monospace
    fontSize: 10px
    fontWeight: 400
    lineHeight: 14px
    letterSpacing: 0.05px

rounded:
  none: 0px
  xs: 3.25px
  sm: 4px
  md: 8px
  full: 9999px

spacing:
  xxs: 2px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 20px
  2xl: 24px
  3xl: 32px
  4xl: 44px
  5xl: 48px
  6xl: 55.2px
  section: 80px

components:
  nav-bar:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    padding: "{spacing.lg} {spacing.3xl}"
  nav-link:
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.mono-caps-button}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xs} {spacing.2xl}"
  button-secondary-mint:
    backgroundColor: "{colors.accent-mint}"
    textColor: "{colors.ink}"
    typography: "{typography.mono-caps-button}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xs} {spacing.2xl}"
  button-secondary-white:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.mono-caps-button}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xs} {spacing.2xl}"
  button-ghost-on-dark:
    backgroundColor: "{colors.surface-dark-soft}"
    textColor: "{colors.on-dark}"
    typography: "{typography.mono-caps-button}"
    rounded: "{rounded.sm}"
  button-outline:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "rgba(0, 0, 0, 0.08)"
    typography: "{typography.mono-caps-button}"
    rounded: "{rounded.xs}"
  button-icon-circular:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.full}"
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "rgba(0, 0, 0, 0.08)"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
  badge-neutral:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "rgba(0, 0, 0, 0.08)"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xxs} {spacing.sm}"
  badge-subtle-on-dark:
    backgroundColor: "{colors.surface-dark-soft}"
    textColor: "{colors.on-dark}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xxs} {spacing.sm}"
  hero-band-dark:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-xxl}"
    padding: "{spacing.section} {spacing.3xl}"
  research-band-dark:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.display-xl}"
    padding: "{spacing.section} {spacing.3xl}"
  feature-tab-pill:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md-strong}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md} {spacing.2xl}"
  pricing-sub-tab:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.xs}"
    padding: "{spacing.sm} {spacing.lg}"
  stats-card-tinted:
    backgroundColor: "{colors.accent-mint}"
    textColor: "{colors.ink}"
    typography: "{typography.display-xl}"
    rounded: "{rounded.sm}"
    padding: "{spacing.3xl}"
  research-card:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    borderColor: "rgba(255, 255, 255, 0.12)"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: "{spacing.2xl}"
  testimonial-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: "{spacing.2xl}"
  article-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.display-md}"
    rounded: "{rounded.sm}"
    padding: "{spacing.2xl}"
  code-editor-mockup:
    backgroundColor: "{colors.canvas-dark}"
    textColor: "{colors.on-dark}"
    typography: "{typography.mono-caption}"
    rounded: "{rounded.sm}"
    padding: "{spacing.2xl}"
  data-table-row:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "rgba(0, 0, 0, 0.08)"
    typography: "{typography.body-md}"
    padding: "{spacing.md} {spacing.lg}"
  data-table-header:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.mono-caps-eyebrow}"
    padding: "{spacing.md} {spacing.lg}"
  toggle-pill-group:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.mono-caps-button}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xs}"
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-md}"
    padding: "{spacing.section} {spacing.3xl}"
  footer-wordmark-banner:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.body}"
    typography: "{typography.display-xxl}"

  # ─── Examples (illustrative) — auto-derived; resolve any TO_FILL markers below ───
  ex-pricing-tier:
    description: "Default Pricing tier card. Mirrors article-card chrome on canvas-soft surface with a hairline border."
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "rgba(0, 0, 0, 0.08)"
    rounded: "{rounded.sm}"
    padding: "{spacing.3xl}"
  ex-pricing-tier-featured:
    description: "Featured tier — polarity-flipped to canvas-dark with white text."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.sm}"
    padding: "{spacing.3xl}"
  ex-product-selector:
    description: "What's Included summary card — repurposed for the brand's GPU / inference packaging tiers."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.sm}"
    padding: "{spacing.2xl}"
  ex-cart-drawer:
    description: "Subscription summary — line items per add-on (NOT a literal e-commerce cart)."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.sm}"
    padding: "{spacing.2xl}"
    item-divider: "{colors.hairline}"
  ex-app-shell-row:
    description: "Sidebar nav row. Active state uses brand primary as a left-edge indicator bar."
    backgroundColor: "{colors.canvas}"
    activeIndicator: "{colors.primary}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md} {spacing.lg}"
  ex-data-table-cell:
    description: "Mirrors the brand's pricing-page table. Header uses mono-caps-eyebrow uppercase; body uses body-md."
    headerBackground: "{colors.hairline}"
    headerTypography: "{typography.mono-caps-eyebrow}"
    bodyTypography: "{typography.body-md}"
    cellPadding: "{spacing.md} {spacing.lg}"
    rowBorder: "{colors.hairline}"
  ex-auth-form-card:
    description: "Sign-in / sign-up card. Mirrors article-card chrome with text-input primitives inside."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.sm}"
    padding: "{spacing.3xl}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as article-card; relies on tinted scrim instead of card shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.sm}"
    padding: "{spacing.3xl}"
  ex-empty-state-card:
    description: "Empty-state illustration frame. Generous padding on canvas-soft surface."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.sm}"
    padding: "{spacing.5xl}"
    captionTypography: "{typography.body-md}"
  ex-toast:
    description: "Toast notification surface — flat-cornered article-card chrome with a soft brand-tinted drop shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md} {spacing.lg}"
    typography: "{typography.body-md}"

---
```
