# Oracle · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　中性灰和细线把企业内容组织成画册，关键数字和章节标题靠字号区分。

Oracle 的网页系统对于一个企业品牌而言是独特的，它几乎不使用色彩。页面背景是一组六级暖中性色阶梯，从纯白经由三种偏白色调过渡到一种温暖的近黑色，这组阶梯几乎承担了全部的结构功能。各部分之间并非通过卡片、线条或阴影来区分，而是通过它们位于阶梯的哪一级来界定，这些区块全屏堆叠且采用方形角，使页面呈现出一系列色调变化，而非一堆容器堆叠。

著名的 Oracle 红色仅在每页的页眉文字标志中出现一次，其他地方均不见。网站上的所有操作均由 `{colors.primary}`，一种温暖的深灰黑色，在一个小型 4px-半径的按钮中完成，该按钮的视觉强度始终不会超过其文字标签。这种克制是刻意且彻底的：没有彩色的 CTA，没有带强调色的卡片，没有渐变。当色彩出现时，它以全宽度范围出现，占据整个区域的 `{colors.band-teal}` 或 `{colors.band-forest}`，然后页面又回归中性。

什么赋予系统个性的，是字体。两个展示字体并列呈现。企业主页使用 Oracle Sans 字体，字重 300，非常大且非常轻，而产品页面则采用 Georgia 字体，这是一种具有书卷气息的过渡性衬线字体，在数据库主页上显得格外出人意料。在两者之下，Oracle Sans 负责其余所有内容，覆盖广泛的字重范围，正文部分降至 350，而小节标题则提升至 800，因此段落与上方标题之间的对比极为强烈，而两者尺寸变化却非常有限。在首屏主视觉下方，一条单一的金色线条，宽 40，高 4 像素，作为系统中唯一的装饰性元素，其作用却十分显著。

**关键特性：**
- 一个六级温暖中性梯度——`{colors.canvas}` → `{colors.canvas-soft}` → `{colors.canvas-tint}` → `{colors.canvas-warm}` → `{colors.hairline}` → `{colors.ink-deep}`——几乎覆盖所有界面底色
- `{colors.brand-mark}` 专用于品牌标识，界面其他地方均不使用
- 所有操作均采用一种温暖的炭黑色 `{colors.primary}`，字重 `{rounded.xs}`，且界面中无任何彩色 CTA
- 两个展示字体，企业主页使用 Oracle Sans 字重 300，产品页面使用 Georgia 衬线字体
- 从 350/400 的正文文案到 800 部分标题的极端字重变化
- 全屏覆盖的方形边角带，无阴影——深度仅来自明暗层次变化
- 在首屏标题下方采用 40 × 4px `{colors.accent-gold}` 规则作为系统唯一的装饰元素
- 仅在完整带状区域使用色彩，绝不用于控件

## 配色

> **中文导读**　先看主色 `#312d2a`，再对照以下色值在背景、文字和操作中的分工。`primary`（#312d2a）、`primary-pressed`（#47423e）、`on-primary`（#ffffff）、`brand-mark`（#c74634）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#312d2a` | `主要操作` |
| `primary-pressed` | `#47423e` | `主要操作` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `brand-mark` | `#c74634` | `品牌色` |
| `ink` | `#161513` | `文字与图形` |
| `ink-deep` | `#211e1c` | `文字与图形` |
| `canvas` | `#ffffff` | `画布` |
| `canvas-soft` | `#fbf9f8` | `画布` |
| `canvas-tint` | `#f5f4f2` | `画布` |
| `canvas-warm` | `#f1efed` | `画布` |
| `hairline` | `#e4e1dd` | `细边线` |
| `divider` | `#e9e7e4` | `专用色，参照下文` |
| `field-border` | `#d4cfca` | `专用色，参照下文` |
| `link` | `#006b8f` | `链接` |
| `accent-gold` | `#f0cc71` | `强调` |
| `accent-gold-soft` | `#f7e0a1` | `强调` |
| `band-teal` | `#d6e5e5` | `专用色，参照下文` |
| `band-forest` | `#33553c` | `专用色，参照下文` |
| `focus` | `#227e9e` | `专用色，参照下文` |
| `error` | `#d63b25` | `错误` |
| `disabled-ink` | `#aea8a2` | `专用色，参照下文` |

### 品牌与强调色
- **Oracle Red** (`{colors.brand-mark}` — #c74634): 仅用于标志文字。它出现在每页顶部的页眉中，且不用于任何按钮、链接、边框、带状区域或高亮效果。页面其他位置，红色仅出现在摄影内容中，或出现在产品硬件上的标志中
- **Action Charcoal** (`{colors.primary}` — #312d2a): 所有主操作元素背后的填充色。偏暖而非中性，且比 `{colors.ink}` 明亮一个清晰层级，因此填充按钮呈现为一个独立对象，而非纯文本块
- **Action Charcoal Pressed** (`{colors.primary-pressed}` — #47423e): 该按钮的激活状态
- **On Primary** (`{colors.on-primary}` — #ffffff): 填充式操作按钮上的标签文字，以及所有反色背景上的文字颜色
- **Gold Rule** (`{colors.accent-gold}` — #f0cc71): 每个产品页面首屏标题下方一个 40 × 4px 的条带。系统唯一的装饰元素
- **金卡标签** (`{colors.accent-gold-soft}` — #f7e0a1): 一种更浅的金色，5px 高，用于在深色产品子导航中标识选中项。

### 界面底色
表面色系是一组编号的阶梯，其横档间距足够紧密，使得背景色变化被感知为亮度变化，而非新的面板。

- **画布** (`{colors.canvas}` — #ffffff): 页眉、页脚、内容卡片以及最明亮的区域分段。
- **画布浅** (`{colors.canvas-soft}` — #fbf9f8): 最常见的产品页区域填充色，仅略低于纯白，几乎不可察觉。
- **画布微调** (`{colors.canvas-tint}` — #f5f4f2): 下一步颜色，用于辅助区域和联系页的主视觉。
- **画布暖调** (`{colors.canvas-warm}` — #f1efed): 最暖且使用最频繁的色调，贯穿企业主页几乎全程，并覆盖所有产品主视觉分段。
- **细线** (`{colors.hairline}` — #e4e1dd): 标签和禁用控件的边框，以及深色端前最后一个中性色档。
- **分隔线** (`{colors.divider}` — #e9e7e4): 2px 的垂直线，用于分隔联系页的频道列。
- **字段边框** (`{colors.field-border}` — #d4cfca): 页眉搜索框周围的 1px 边框，比 `{colors.hairline}` 明显深一个等级，使输入框在卡片中显得更具交互性，而卡片仅作为容器呈现。
- **Ink Deep** (`{colors.ink-deep}` — #211e1c): 阶梯的深端，用作产品子导航下方的全宽条带。

### 文字
- **Ink** (`{colors.ink}` — #161513): 所有标题和正文内容的行文字。一种温暖的接近黑色，永不为纯黑，以避免极浅的 300 字重显示显得刺眼。
- **Link** (`{colors.link}` — #006b8f): 正文和频道列中的内联链接。一种深青蓝色，不加下划线，与周围文字保持相同的大小和字重——仅靠颜色传达可操作性。
- 在深色条带上，文字反转为 `{colors.on-primary}`，无中间灰度；系统每个极性仅对应一种文字颜色。

### 语义色
- **Focus** (`{colors.focus}` — #227e9e): 聚焦指示器，定义一次并统一应用于浅色和深色背景，使键盘用户在任何地方都能看到相同的环形高亮。
- **Error** (`{colors.error}` — #d63b25): 验证提示和错误字段中的文字。
- **Disabled Ink** (`{colors.disabled-ink}` — #aea8a2): 禁用控件上的标签，搭配 `{colors.canvas-soft}` 填充和 `{colors.hairline}` 边框。

### 条带颜色
色彩仅以完整条带形式进入系统，从不用于控件、卡片或边框。
- **Band Teal** (`{colors.band-teal}` — #d6e5e5): 一条浅青色条带，高度约为 120 至 160px，用于打断一系列中性区域。
- **Band Forest** (`{colors.band-forest}` — #33553c): 一条深绿色条带，带有白色文字和多列链接列表，高度约为 390px。

## 字体排版

> **中文导读**　标题样张使用 `Georgia`，字号 `56px`，字重 `400`，行高 `67.2px`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-serif-xl` | `Georgia` | `56px` | `400` | `67.2px` | `0` |
| `display-serif-lg` | `Georgia` | `40px` | `400` | `48px` | `0` |
| `display-serif-md` | `Georgia` | `36px` | `400` | `43.2px` | `0` |
| `display-sans-lg` | `Oracle Sans` | `40px` | `300` | `52px` | `0` |
| `display-sans-md` | `Oracle Sans` | `32px` | `300` | `44px` | `0` |
| `heading-xl` | `Oracle Sans` | `28px` | `800` | `33.6px` | `0` |
| `heading-lg` | `Oracle Sans` | `24px` | `800` | `28.8px` | `0` |
| `heading-md` | `Oracle Sans` | `20px` | `800` | `24px` | `0` |
| `heading-sm` | `Oracle Sans` | `18px` | `800` | `21.6px` | `0` |
| `heading-card` | `Oracle Sans` | `24px` | `600` | `32px` | `0` |
| `lead` | `Oracle Sans` | `24px` | `400` | `33.6px` | `0` |
| `body` | `Oracle Sans` | `16px` | `400` | `22.4px` | `0` |
| `body-loose` | `Oracle Sans` | `16px` | `350` | `24px` | `0` |
| `body-strong` | `Oracle Sans` | `16px` | `700` | `22.4px` | `0` |
| `label` | `Oracle Sans` | `14px` | `500` | `16.8px` | `0` |
| `label-strong` | `Oracle Sans` | `14px` | `600` | `20px` | `0` |
| `caption` | `Oracle Sans` | `12px` | `400` | `20px` | `0` |

### 字体族
三个家族，职责分明。

**Oracle Sans** 是主力字体 —— 一种可变的人体主义无衬线字体，开口宽敞，结构略带方形。其可变轴向被充分使用：声明的基础字重为 350，正文内容使用 350 或 400，章节标题则提升至 800。它还提供了企业索引页面的显示字号，字重为 300。

**Georgia** 是产品页面的展示衬线字体。它在 36 至 56px 字重下承载 h1、h2 和 h3，其带括号的衬线和圆头末端与下方的无衬线字体形成鲜明的书卷感。它被明确声明为以 Georgia 为领导的字体堆栈，因此在几乎所有设备上均以 Georgia 渲染，而非降级显示。

**Consolas** 被声明为等宽字体，且从未出现在页面边框中。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-serif-xl}` | 56px | 400 | 67.2px | 0 | 产品首屏标题，Georgia |
| `{typography.display-serif-lg}` | 40px | 400 | 48px | 0 | 主要章节标题，Georgia |
| `{typography.display-serif-md}` | 36px | 400 | 43.2px | 0 | 首屏主视觉标题和板块标题，Georgia |
| `{typography.display-sans-lg}` | 40px | 300 | 52px | 0 | 企业索引板块标题，Oracle Sans Light |
| `{typography.display-sans-md}` | 32px | 300 | 44px | 0 | 企业索引页面标题，Oracle Sans Light |
| `{typography.heading-xl}` | 28px | 800 | 33.6px | 0 | 产品板块标题 |
| `{typography.heading-lg}` | 24px | 800 | 28.8px | 0 | 板块及频道列标题 |
| `{typography.heading-md}` | 20px | 800 | 24px | 0 | 子板块标题 |
| `{typography.heading-sm}` | 18px | 800 | 21.6px | 0 | 卡片标题 |
| `{typography.heading-card}` | 24px | 600 | 32px | 0 | 企业索引卡片标题 |
| `{typography.lead}` | 24px | 400 | 33.6px | 0 | 首屏主视觉下方的简介段落 |
| `{typography.body}` | 16px | 400 | 22.4px | 0 | 产品页正文内容和链接 |
| `{typography.body-loose}` | 16px | 350 | 24px | 0 | 企业索引正文内容，采用声明的基础字重 |
| `{typography.body-strong}` | 16px | 700 | 22.4px | 0 | 加粗列表项和行内引导语 |
| `{typography.label}` | 14px | 500 | 16.8px | 0 | 按钮标签 |
| `{typography.label-strong}` | 14px | 600 | 20px | 0 | 导航标签页标签 |
| `{typography.caption}` | 12px | 400 | 20px | 0 | 页脚链接和细小说明 |

### 排版原则
每个角色的字距均为零，无例外。没有被拉伸的眉部字，没有收紧的显示行，也没有小写体标签——在从 12px 到 56px 的所有字号中，系统均不干预字体本身的匹配设置。

行高分为两个层级。显示和标题类角色采用紧凑的 1.2（67.2/56，48/40，28.8/24，21.6/18 均精确为 1.2），而正文类角色则扩展至 1.4（22.4/16）或 1.5（24/16）。划分清晰：凡是标题类内容均采用紧凑行高，凡是用于句子阅读的内容则采用宽松行高。

字重范围是该系统最显著的特征。正文内容使用 350 或 400 字重，章节标题使用 800 字重，中间几乎无过渡，因此层级主要由字重而非尺寸来体现。一个 24px 800 字重的标题对比 16px 400 字重的正文，其对比效果远比单纯的 1.5× 尺寸比例所暗示的更为强烈。企业主页上的 300 字重显示尺寸则方向相反，比其上方正文文本更轻。

### 关于字体替代方案
**Oracle Sans** 是一个专有变体字族。最接近的开源替代方案是 **Inter**，它具备人文主义骨架和开放开口，并提供完整的字重轴，包括本系统所依赖的 350 和 800 两个字重层级；**Source Sans 3** 是一个更温暖的替代方案，但最大字重受限，需要将 800 角色降低至 700。**Georgia** 几乎被所有操作系统内置，无需替换；若需网页字体，则 **Gelasio** 与之在度量上兼容。**Consolas** 可干净地用 **JetBrains Mono** 替代。保持任何替代字体的 1.2 标题行高、1.4 正文行高，以及零字距。

## 布局与间距

> **中文导读**　对照页面容器、内容列和留白。间距表中的部分原值为 `xs`（10px）、`sm`（12px）、`md`（16px）、`lg`（18px）。请留意不同方向的内边距。

| 间距键 | 原值 |
|---|---|
| `xs` | `10px` |
| `sm` | `12px` |
| `md` | `16px` |
| `lg` | `18px` |
| `xl` | `20px` |
| `xxl` | `24px` |
| `xxxl` | `32px` |
| `section` | `48px` |
| `gutter` | `72px` |

### 间距系统
- **基础单位**：8px，尽管在小尺寸端工作步长更精细，但在大尺寸端则跳跃明显。
- **变量**：`{spacing.xs}` 10px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 18px · `{spacing.xl}` 20px · `{spacing.xxl}` 24px · `{spacing.xxxl}` 32px · `{spacing.section}` 48px · `{spacing.gutter}` 72px
- `{spacing.section}` 是通用节奏常量。页面上每个全宽区域均填充 `48px 0`，正是这一填充赋予了带状布局以规律性。
- `{spacing.xxxl}` 是网格栏间距和企业名片内部间距；`{spacing.xxl}` 是产品卡片内部间距。
- 按钮内边距在所有地方均为固定 `10px 16px`，标题带有 18px 的底部外边距。

### 网格与容器
- **外层容器**：最大 1744px，左右边距为 72px。
- **上下文容器**：内容位于带状区域内部时，最大值为 1600px。
- **最小容器**：272px，即在最窄手机屏幕上布局坍缩至的基准线。
- **网格间距**：32px，列之间间距，用于企业索引卡片行、频道列和产品卡片网格。
- **页眉**：85px高，全宽，白色。**产品子导航**：64px，全宽，固定定位。**页脚**：105px，全宽，白色。
- 模块为全屏填充且四角为方形；容器仅限制模块内部内容，不约束模块本身。

### 空白空间设计哲学
空间被用来使明度梯度清晰可辨。由于相邻色带之间的明度差异可能仅在四到五个点以内，每个色带都需要足够的垂直空间，让眼睛能够将其识别为独立区域——因此采用了统一的 48px 段间距，以及愿意为一个 160px 青色条带单独分配整个色带的策略。在色带内部则相反：内容被紧凑地塞入一个 1600px 列，采用 32px 栏间距，卡片间距相对紧凑，因此宽裕的外部节奏呈现出结构感而非空旷感。

### 响应式策略

#### 断点
| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 小型移动设备 | ≤ 450px | 全程单列布局；页眉坍缩为汉堡菜单、品牌标识和图标；卡片行堆叠 |
| 移动设备 | 451–600px | 该系统的最大断点——次导航变为滚动条，卡片网格变为 1 列，首屏文字类型降至基线 |
| 平板设备 | 601–770px | 第二大断点——网格变为 2 列，搜索框坍缩为图标，频道列堆叠并失去分隔线 |
| 台式机 | 771–974px | 2 列和 3 列网格，侧边栏间距从 72px 缩紧至容器最小值 |
| 台式机 | 975–1344px | 全多列网格，子导航显示所有项目并排 |
| 宽 | 1345–1744px | 内容达到 1600px 上下文限制；条带持续全屏显示 |
| 超宽 | ≥ 1744px | 外层容器达到限制；多余宽度由两侧条带填充吸收 |

#### 触摸目标
`{components.button-primary}` 高度为 37px，在 10px 垂直内边距和 14px 标签下，其高度低于 44×44 WCAG AAA 最低标准，依赖周围边距实现舒适点击。`{components.text-input}` 和 `{components.product-subnav}` 均能舒适地覆盖它，分别约为 46px 和 64px，`{components.nav-tile}` 亦然。在重构中，将按钮的垂直内边距提升至 14px，使其达到 45px，而系统中其他值均保持不变。

#### 压缩策略
头部区域是变化最大的元素：在桌面端包含汉堡菜单、品牌标识、一个宽幅搜索框以及三个功能图标，而在平板以下尺寸中，搜索框收缩为图标，其余部分保持不变。产品子导航在所有宽度下始终保持全屏带状布局，并转变为水平滚动条而非换行，因此当前 `{components.subnav-active-bar}` 保持可见。卡片网格在层级中依次从 4 列变为 3 列，再变为 2 列，最后变为 1 列。联系页面上的频道列在堆叠时取消其 `{colors.divider}` 垂直线，因为堆叠区块之间的垂直线会显得像错误。节区间距保持在 `{spacing.section}` 的长度远超大多数系统，仅在移动端断点处压缩。

#### 图片行为
相片在容器内为满屏显示，当填充带状区域时为方形角，但当置于产品卡片内时为 `{rounded.md}`，当填充企业索引内容卡片的一半时为 `{rounded.xl}`。视频缩略图带有圆形 `{components.play-button-circular}` 覆盖层。联系首屏采用带有柔和羽化下边缘的剪裁照片条，而非硬裁剪。装饰性图案叠加——细密的地形等高线、大面积的开放漩涡——以极低对比度置于首屏内容后方，并被视为带状填充的一部分而非独立图像。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 | 中性色阶上的平填 | 每个带、板块、导航栏和页脚——默认状态 |
| 1 | 梯阶上移或下移一级 | 背景带染色区域中的卡片、深色子导航条 |
| 2 | 1px `{colors.hairline}` 边框 | 导航标签和禁用控件 |

系统中**完全不使用阴影**。卡片上没有，粘性次导航上没有，页眉上没有，模态框上也没有。深度完全由中性层级上的位置产生：白色卡片置于 `{colors.canvas-warm}` 色带之上，因其更浅而显得突出；`{colors.ink-deep}` 次导航因颜色更深而显得为一个独立平面。当两个界面元素位于同一层级时，由 1px `{colors.hairline}` 边框来实现区分。

页面边框中没有渐变。系统中唯一的色调过渡是裁剪式首屏大图的柔和下边缘，以及部分首屏色带末端的斜向对角线，二者均属于图像本身，而非界面元素的表面属性。

### 装饰性深度
首屏色带采用极低对比度的图案叠加——某产品页为密集的地形等高线，另一产品页为大面积的开放旋涡——这些图案绘制在色带填充的点或两点偏移处。它们呈现为纹理而非图像，正是这种纹理让大面积的 `{colors.canvas-warm}` 不显空洞。部分首屏色带以斜向对角线而非水平边缘结束，从而让后续色带可以切入其中。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（4px）、`sm`（6px）、`md`（8px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `4px` |
| `sm` | `6px` |
| `md` | `8px` |
| `lg` | `12px` |
| `xl` | `15px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 每个色带、每个区域、页眉、次导航和页脚 |
| `{rounded.xs}` | 4px | 每个按钮，以及每个锚点均以按钮样式呈现 |
| `{rounded.sm}` | 6px | 首屏搜索框和小型列项 |
| `{rounded.md}` | 8px | 产品页卡片和媒体框 |
| `{rounded.lg}` | 12px | 企业索引导航标签 |
| `{rounded.xl}` | 15px | 企业索引内容卡片及其内部统计面板 |
| `{rounded.full}` | 9999px | 圆形视频播放控件 |

小尺寸端的层级划分异常精细，4、6 和 8 均被启用，并分别分配给不同的控件家族——按钮、输入框、卡片。两个大尺寸层级是模板特定的，而非可互换的：企业索引全篇使用 15px，而产品页使用 8px，因此卡片的圆角可表明当前所处的模板。15px 值值得特别指出，因其为刻意的例外，通常应选择 16px，而系统始终采用 15。

### 摄影几何
产品卡片内的图片采用 `{rounded.md}`；填充半张公司索引卡的图片采用 `{rounded.xl}`。全幅摄影为方形角。宽高比不固定——视频缩略图宽高约为 16:9，主视觉摄影为宽条状，卡片图片则填满卡片本身的空间。系统仅在播放控件处裁剪为圆形。

## 组件与状态

> **中文导读**　以 `masthead` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“汇总行业报表”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `masthead` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none} · 高度 85px` |
| `logo-wordmark` | `背景色 {colors.canvas} · 文字色 {colors.brand-mark} · 排版 {typography.heading-lg} · 圆角 {rounded.none}` |
| `text-input` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 边框色 {colors.field-border} · 圆角 {rounded.sm} · 内边距 12px 18px` |
| `product-subnav` | `背景色 {colors.ink-deep} · 文字色 {colors.on-primary} · 排版 {typography.body} · 圆角 {rounded.none} · 高度 64px` |
| `product-subnav-light` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none} · 高度 64px` |
| `subnav-active-bar` | `背景色 {colors.accent-gold-soft} · 圆角 {rounded.none} · 高度 5px · 宽度 67px` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.label} · 圆角 {rounded.xs} · 内边距 10px 16px` |
| `button-primary-pressed` | `背景色 {colors.primary-pressed} · 文字色 {colors.on-primary} · 排版 {typography.label} · 圆角 {rounded.xs} · 内边距 10px 16px` |
| `button-primary-disabled` | `背景色 {colors.canvas-soft} · 文字色 {colors.disabled-ink} · 排版 {typography.label} · 边框色 {colors.hairline} · 圆角 {rounded.xs} · 内边距 10px 16px` |
| `button-secondary` | `文字色 {colors.ink} · 排版 {typography.label} · 边框色 {colors.ink} · 圆角 {rounded.xs} · 内边距 10px 16px` |
| `button-tertiary` | `文字色 {colors.ink} · 排版 {typography.label} · 圆角 {rounded.xs} · 内边距 10px 16px` |
| `button-primary-inverse` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.label} · 圆角 {rounded.xs} · 内边距 10px 16px` |
| `button-secondary-inverse` | `文字色 {colors.on-primary} · 排版 {typography.label} · 边框色 {colors.on-primary} · 圆角 {rounded.xs} · 内边距 10px 16px` |
| `hero-band` | `背景色 {colors.canvas-warm} · 文字色 {colors.ink} · 排版 {typography.display-serif-md} · 圆角 {rounded.none} · 内边距 48px` |
| `hero-eyebrow-rule` | `背景色 {colors.accent-gold} · 圆角 {rounded.none} · 宽度 40px · 高度 4px` |
| `section-band-white` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none} · 内边距 48px` |
| `section-band-soft` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none} · 内边距 48px` |
| `section-band-tint` | `背景色 {colors.canvas-tint} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none} · 内边距 48px` |
| `section-band-warm` | `背景色 {colors.canvas-warm} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none} · 内边距 48px` |
| `section-band-teal` | `背景色 {colors.band-teal} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none} · 内边距 48px` |
| `section-band-forest` | `背景色 {colors.band-forest} · 文字色 {colors.on-primary} · 排版 {typography.body} · 圆角 {rounded.none} · 内边距 48px` |
| `content-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body-loose} · 圆角 {rounded.xl} · 内边距 {spacing.xxxl}` |
| `stat-panel` | `背景色 {colors.canvas-warm} · 文字色 {colors.ink} · 排版 {typography.body-loose} · 圆角 {rounded.xl} · 内边距 {spacing.xl}` |
| `product-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.md} · 内边距 {spacing.xxl}` |
| `product-card-warm` | `背景色 {colors.canvas-warm} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.md} · 内边距 {spacing.xxl}` |
| `nav-tile` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.label-strong} · 边框色 {colors.hairline} · 圆角 {rounded.lg} · 内边距 {spacing.md}` |
| `media-frame` | `背景色 {colors.canvas} · 圆角 {rounded.md}` |
| `play-button-circular` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.full} · size 40px` |
| `channel-column` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.heading-lg} · 边框色 {colors.divider} · 圆角 {rounded.none} · 内边距 {spacing.xxl}` |
| `link-inline` | `文字色 {colors.link} · 排版 {typography.body} · 圆角 {rounded.none}` |
| `footer` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.caption} · 圆角 {rounded.none} · 高度 105px` |
| `footer-link` | `文字色 {colors.ink} · 排版 {typography.caption} · 圆角 {rounded.none}` |
| `ex-pricing-tier` | `description Default pricing tier card. Product-card chrome with a hairline border, since the system separates same-rung surfaces with a rule rather than a shadow. · 背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.md} · 内边距 {spacing.xxl}` |
| `ex-pricing-tier-featured` | `description Featured tier — polarity-flipped to the action charcoal with white text, the same inversion the dark bands perform. · 背景色 {colors.primary} · 文字色 {colors.on-primary} · 圆角 {rounded.md} · 内边距 {spacing.xxl}` |
| `ex-product-selector` | `description What's-included summary card, one rung up the neutral ladder. Rows borrow the navigation-tile chrome. · 背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 圆角 {rounded.md} · 内边距 {spacing.xxl}` |
| `ex-cart-drawer` | `description Subscription summary. Line items are separated by the same warm rule the contact page uses between columns. · 背景色 {colors.canvas} · 文字色 {colors.ink} · 圆角 {rounded.md} · 内边距 {spacing.xxl} · item-divider {colors.divider}` |
| `ex-app-shell-row` | `description Sidebar nav row at the product-card radius. Active state is marked by the action charcoal, the system's only emphasis fill. · 背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.body} · activeIndicator {colors.primary} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.md}` |
| `ex-data-table-cell` | `description Data-table header and body chrome. The header sits one rung up the ladder and rows are divided by a hairline. · headerBackground {colors.canvas-tint} · 表头排版 {typography.caption} · 正文排版 {typography.body} · cellPadding {spacing.sm} {spacing.md} · rowBorder {colors.hairline}` |
| `ex-auth-form-card` | `description Sign-in card. Product-card chrome with the masthead search field's input treatment inside. · 背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.md} · 内边距 {spacing.xxl}` |
| `ex-modal-card` | `description Modal dialog surface — product-card chrome with a hairline border and no shadow, because the system has none. · 背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.md} · 内边距 {spacing.xxl}` |
| `ex-empty-state-card` | `description Empty-state frame one rung up the ladder, padded to the section rhythm. · 背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 圆角 {rounded.md} · 内边距 {spacing.section} · 图注排版 {typography.body}` |
| `ex-toast` | `description Toast notification — the product-card radius on a white surface, bounded by a hairline instead of an elevation. · 背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.hairline} · 圆角 {rounded.md} · 内边距 {spacing.sm} {spacing.xl} · 排版 {typography.body}` |

> 每个组件均在文档中说明其默认状态。变体作为 `components:` 前置内容中的独立条目存在。

### 顶部导航栏与导航

**`masthead`**
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body}`，圆角 `{rounded.none}`，高 85px
- 全宽，且在每页中一致。包含汉堡菜单、品牌标识、一个宽搜索框和三个功能图标

**`logo-wordmark`**
- 文字 `{colors.brand-mark}`，字体 `{typography.heading-lg}`，圆角 `{rounded.none}`
- 接口中唯一的红色呈现

**`text-input`**
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body}`，1px `{colors.field-border}` 边框，圆角 `{rounded.sm}`，内边距 `12px 18px`
- 顶部导航栏的搜索框。左侧图标内嵌，左填充量为 48px

**`product-subnav`**
- 背景 `{colors.ink-deep}`，文字 `{colors.on-primary}`，字体 `{typography.body}`，圆角 `{rounded.none}`，高 64px
- 在产品页面下方，紧贴顶部导航栏的全屏条，用于承载该产品的栏目链接

**`product-subnav-light`**
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body}`，圆角 `{rounded.none}`，高 64px
- 在其轻色相中相同的条带，激活项以墨线下划代替金色条块标记

**`subnav-active-bar`**
- 背景 `{colors.accent-gold-soft}`，圆角 `{rounded.none}`，67 × 5px
- 在暗色子导航中标记选中项

### 按钮

系统中的每个按钮均为 `{rounded.xs}`，带有 `10px 16px` 内边距和一个 `{typography.label}` 标签。仅填充和边框在变体间发生变化

**`button-primary`**
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，类型 `{typography.label}`，圆角 `{rounded.xs}`，内边距 `10px 16px`
- 全系统中的主要操作。常以锚点形式而非按钮元素呈现

**`button-primary-pressed`**
- 背景 `{colors.primary-pressed}`，其余完全相同

**`button-primary-disabled`**
- 背景 `{colors.canvas-soft}`，文字 `{colors.disabled-ink}`，1px `{colors.hairline}` 边框，圆角 `{rounded.xs}`，内边距 `10px 16px`

**`button-secondary`**
- 透明填充，文字 `{colors.ink}`，1px `{colors.ink}` 边框，圆角 `{rounded.xs}`，内边距 `10px 16px`
- 虚线配套按钮，始终位于主要按钮右侧

**`button-tertiary`**
- 文字 `{colors.ink}`，圆角 `{rounded.xs}`，内边距 `10px 16px`
- 一种无边框的色调变体，其填充为在所依附的任意背景上以 8% 为底色的 `{colors.ink}` 染色，使其呈现为柔和的块状而非明确的边缘

**`button-primary-inverse`**
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，圆角 `{rounded.xs}`，内边距 `10px 16px`
- 在暗色条带上的主要操作——极性翻转而非颜色改变

**`button-secondary-inverse`**
- 透明填充，文字 `{colors.on-primary}`，1px `{colors.on-primary}` 边框，圆角 `{rounded.xs}`，内边距 `10px 16px`

### 条带与区域

所有六种带状变体均为全屏覆盖、方形角、内边距 `48px 0`，仅在填充色上有所不同。

**`hero-band`**
- 背景 `{colors.canvas-warm}`，文字 `{colors.ink}`，字体 `{typography.display-serif-md}`，圆角 `{rounded.none}`，内边距 `48px`
- 打开每个产品页面。带有低对比度的图案叠加，常以斜对角线结束

**`hero-eyebrow-rule`**
- 背景 `{colors.accent-gold}`，圆角 `{rounded.none}`，40 × 4px
- 直接位于首屏主视觉标题之下。系统中唯一的装饰元素

**`section-band-white`** · **`section-band-soft`** · **`section-band-tint`** · **`section-band-warm`**
- 背景 `{colors.canvas}`、`{colors.canvas-soft}`、`{colors.canvas-tint}` 和 `{colors.canvas-warm}` 分别对应
- 所有文字 `{colors.ink}`，字体 `{typography.body}`，圆角 `{rounded.none}`，内边距 `48px`
- 四个中性层级。页面通过交替使用它们构建；相邻层级之间的切换刻意保持微小

**`section-band-teal`**
- 背景 `{colors.band-teal}`，文字 `{colors.ink}`，字体 `{typography.body}`，圆角 `{rounded.none}`，内边距 `48px`
- 一段短色带，高度约为 120 至 160px，用于打断长段中性区域

**`section-band-forest`**
- 背景 `{colors.band-forest}`，文字 `{colors.on-primary}`，字体 `{typography.body}`，圆角 `{rounded.none}`，内边距 `48px`
- 唯一的深色带，搭配白色文字和多列链接列表

### 卡片与媒体

**`content-card`**
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body-loose}`，圆角 `{rounded.xl}`，内边距 `{spacing.xxxl}`
- 企业索引的主力组件。一个宽幅卡片，包含标题、正文、主操作按钮和半宽图片

**`stat-panel`**
- 背景 `{colors.canvas-warm}`，文字 `{colors.ink}`，字体 `{typography.body-loose}`，圆角 `{rounded.xl}`，内边距 `{spacing.xl}`
- 一个带有浅色遮罩的卡片内嵌块，包含一个简短的带项目符号的数字列表

**`product-card`** 和 **`product-card-warm`**
- 背景 `{colors.canvas}` 和 `{colors.canvas-warm}`，文字 `{colors.ink}`，字体 `{typography.body}`，圆角 `{rounded.md}`，内边距 `{spacing.xxl}`
- 产品页的对应组件，采用较小的圆角。当卡片置于白色带状背景上时，使用暖色调变体

**`nav-tile`**
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.label-strong}`，1px `{colors.hairline}` 边框，圆角 `{rounded.lg}`，内边距 `{spacing.md}`
- 位于企业索引主标题下方的八格产品条目卡片，被两个浅色无衬线标签分组

**`media-frame`**
- 背景 `{colors.canvas}`，圆角 `{rounded.md}`
- 包裹嵌入视频或产品截图的边框

**`play-button-circular`**
- 背景 `{colors.ink}`，图标 `{colors.on-primary}`，圆角 `{rounded.full}`，40px
- 系统中唯一的圆形元素

### 内容与链接

**`channel-column`**
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.heading-lg}`，2px `{colors.divider}` 分隔线，圆角 `{rounded.none}`，内边距 `{spacing.xxl}`
- 联系页上的三列组合。每列包含一个细线轮廓图标、一个 800 字重的标题、一段短段落以及一个 `{components.link-inline}`，由全高垂直分隔线分隔

**`link-inline`**
- 文字 `{colors.link}`，字体 `{typography.body}`，圆角 `{rounded.none}`
- 无下划线，与周围文本保持相同的大小和字重

### 页脚

**`footer`**
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.caption}`，圆角 `{rounded.none}`，高 105px
- 一行细小的链接，位于一组社交图标上方。无边框，无填充变化，无列结构

**`footer-link`**
- 文字 `{colors.ink}`，字体 `{typography.caption}`，圆角 `{rounded.none}`
- 使用墨色而非 `{colors.link}`，这使得页脚保持安静

### 示例（示意性）

> 这十个界面是系统镜像示例，而非品牌官网实际使用的组件。每个界面均由上述基础元素构成，以便下游使用者重新设计本系统实际使用的形状——即方形 `{rounded.none}` 条、`{rounded.xs}` 按钮、`{rounded.md}` 卡片，以及通过色调和细线而非阴影来分隔界面的中性阶梯。

**`ex-pricing-tier`** — 默认层级卡片
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1px `{colors.hairline}` 边框，圆角 `{rounded.md}`，内边距 `{spacing.xxl}`
- CTA 来自 `{components.button-secondary}`

**`ex-pricing-tier-featured`** — 高亮层级
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，圆角 `{rounded.md}`，内边距 `{spacing.xxl}`
- 与动作炭色相反，与 `{components.section-band-forest}` 所执行的反向一致，CTA 来自 `{components.button-primary-inverse}`

**`ex-product-selector`** — 包含内容摘要卡片
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，圆角 `{rounded.md}`，内边距 `{spacing.xxl}`
- 阶梯上移一级，行内借用 `{components.nav-tile}` 铬色

**`ex-cart-drawer`** — 订阅摘要
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，圆角 `{rounded.md}`，内边距 `{spacing.xxl}`，项目行之间以 `{colors.divider}` 分隔
- 首屏主视觉中列与列之间的相同温暖规则 `{components.channel-column}`

**`ex-app-shell-row`** — 侧边栏导航行
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，字体 `{typography.body}`，圆角 `{rounded.md}`，内边距 `{spacing.sm} {spacing.md}`，激活指示器 `{colors.primary}`

**`ex-data-table-cell`** — 表格头部和表体边框
- 头部背景 `{colors.canvas-tint}` 在 `{typography.caption}` 中，表体单元格 `{typography.body}`，单元格内边距 `{spacing.sm} {spacing.md}`，行边框 `{colors.hairline}`

**`ex-auth-form-card`** — 登录卡片
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1px `{colors.hairline}` 边框，圆角 `{rounded.md}`，内边距 `{spacing.xxl}`
- 输入框采用 `{components.text-input}` 处理方式

**`ex-modal-card`** — 模态对话框界面
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1px `{colors.hairline}` 边框，圆角 `{rounded.md}`，内边距 `{spacing.xxl}`
- 无阴影，因为系统本身无阴影 — 模态框仅由其规则边界界定

**`ex-empty-state-card`** — 空状态框架
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}`，圆角 `{rounded.md}`，内边距 `{spacing.section}`，标题在 `{typography.body}` 中

**`ex-toast`** — 提示通知界面
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，类型 `{typography.body}`，1px `{colors.hairline}` 边框，圆角 `{rounded.md}`，内边距 `{spacing.sm} {spacing.xl}`

## 设计建议与禁忌

> **中文导读**　应用到企业方案时，保持“暖灰中性企业画册”的视觉层次。用于潮流海报前，先复核信息密度与主操作的可见性。

### 做
- 从中性层级构建页面结构。将某部分向上移动一阶，是系统表示“新区域”的方式
- 仅在标志文字上使用 `{colors.brand-mark}`，且不可在其他地方出现。其稀缺性赋予了它分量
- 无论上下文如何，所有操作均需通过 `{colors.primary}` 在 `{rounded.xs}` 处，搭配 `10px 16px` 内边距执行
- 在动作落在深色条带时，反转对比度而非改变颜色 — 使用 `{components.button-primary-inverse}`。
- 在每个全宽条带处保持 `{spacing.section}` 在 48px；一致的节奏是使细微音调变化可读的关键。
- 让字重体现层级。正文与标题之间从 400 到 800 的跳跃是系统的主要结构信号。
- 在所有角色、所有尺寸下，始终保持字距为零。
- 仅在全条带尺度上使用色相色，使用 `{components.section-band-teal}` 或 `{components.section-band-forest}`。

### 不做
- 不添加阴影。系统中没有阴影，层级通过在中性阶梯上的位置表达。
- 不使用纯黑色。`{colors.ink}` 偏暖，并且刻意偏离纯黑几级。
- 不对条带、区域、页眉或页脚进行圆角处理 — 全宽铬色条带使用 `{rounded.none}` 为规则。
- 不混合两种卡片圆角。`{rounded.xl}` 属于企业索引，`{rounded.md}` 属于产品页面；在同一页面上同时使用会破坏模板的可读性。
- 不在产品页面使用 Oracle Sans 设置标题，也不在企业索引中使用 Georgia — 两个风格体系不共享模板。
- 不下划 `{components.link-inline}`；`{colors.link}` 单独承载操作提示。
- 不要在梯级之间添加第四或第五种色调。它们已经足够接近，再增加一步就会看不见。
- 不要给 `{components.hero-eyebrow-rule}` 添加第二种颜色或每页出现第二次实例；一个 40 × 4px 的金色条是整个装饰预算。

## 设计词元原值

```yaml
---
version: alpha
name: Oracle Analysis
description: An analysis of Oracle's design language — an enterprise system built on a warm neutral ladder rather than a colour palette. Six numbered greys carry almost every surface, a single dark charcoal carries every action, and the famous red is held back for the wordmark alone. Two display registers coexist, being a very light sans on the corporate index and a Georgia serif across the product pages, and the only chromatic moments are a thin gold rule under a headline and the occasional full-width band of teal or forest green.

colors:
  primary: "#312d2a"
  primary-pressed: "#47423e"
  on-primary: "#ffffff"
  brand-mark: "#c74634"
  ink: "#161513"
  ink-deep: "#211e1c"
  canvas: "#ffffff"
  canvas-soft: "#fbf9f8"
  canvas-tint: "#f5f4f2"
  canvas-warm: "#f1efed"
  hairline: "#e4e1dd"
  divider: "#e9e7e4"
  field-border: "#d4cfca"
  link: "#006b8f"
  accent-gold: "#f0cc71"
  accent-gold-soft: "#f7e0a1"
  band-teal: "#d6e5e5"
  band-forest: "#33553c"
  focus: "#227e9e"
  error: "#d63b25"
  disabled-ink: "#aea8a2"

typography:
  display-serif-xl:
    fontFamily: Georgia
    fontSize: 56px
    fontWeight: 400
    lineHeight: 67.2px
    letterSpacing: 0
  display-serif-lg:
    fontFamily: Georgia
    fontSize: 40px
    fontWeight: 400
    lineHeight: 48px
    letterSpacing: 0
  display-serif-md:
    fontFamily: Georgia
    fontSize: 36px
    fontWeight: 400
    lineHeight: 43.2px
    letterSpacing: 0
  display-sans-lg:
    fontFamily: Oracle Sans
    fontSize: 40px
    fontWeight: 300
    lineHeight: 52px
    letterSpacing: 0
  display-sans-md:
    fontFamily: Oracle Sans
    fontSize: 32px
    fontWeight: 300
    lineHeight: 44px
    letterSpacing: 0
  heading-xl:
    fontFamily: Oracle Sans
    fontSize: 28px
    fontWeight: 800
    lineHeight: 33.6px
    letterSpacing: 0
  heading-lg:
    fontFamily: Oracle Sans
    fontSize: 24px
    fontWeight: 800
    lineHeight: 28.8px
    letterSpacing: 0
  heading-md:
    fontFamily: Oracle Sans
    fontSize: 20px
    fontWeight: 800
    lineHeight: 24px
    letterSpacing: 0
  heading-sm:
    fontFamily: Oracle Sans
    fontSize: 18px
    fontWeight: 800
    lineHeight: 21.6px
    letterSpacing: 0
  heading-card:
    fontFamily: Oracle Sans
    fontSize: 24px
    fontWeight: 600
    lineHeight: 32px
    letterSpacing: 0
  lead:
    fontFamily: Oracle Sans
    fontSize: 24px
    fontWeight: 400
    lineHeight: 33.6px
    letterSpacing: 0
  body:
    fontFamily: Oracle Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 22.4px
    letterSpacing: 0
  body-loose:
    fontFamily: Oracle Sans
    fontSize: 16px
    fontWeight: 350
    lineHeight: 24px
    letterSpacing: 0
  body-strong:
    fontFamily: Oracle Sans
    fontSize: 16px
    fontWeight: 700
    lineHeight: 22.4px
    letterSpacing: 0
  label:
    fontFamily: Oracle Sans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 16.8px
    letterSpacing: 0
  label-strong:
    fontFamily: Oracle Sans
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0
  caption:
    fontFamily: Oracle Sans
    fontSize: 12px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 0

rounded:
  none: 0px
  xs: 4px
  sm: 6px
  md: 8px
  lg: 12px
  xl: 15px
  full: 9999px

spacing:
  xs: 10px
  sm: 12px
  md: 16px
  lg: 18px
  xl: 20px
  xxl: 24px
  xxxl: 32px
  section: 48px
  gutter: 72px

components:
  masthead:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    height: 85px
  logo-wordmark:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.brand-mark}"
    typography: "{typography.heading-lg}"
    rounded: "{rounded.none}"
  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    borderColor: "{colors.field-border}"
    rounded: "{rounded.sm}"
    padding: 12px 18px
  product-subnav:
    backgroundColor: "{colors.ink-deep}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    height: 64px
  product-subnav-light:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    height: 64px
  subnav-active-bar:
    backgroundColor: "{colors.accent-gold-soft}"
    rounded: "{rounded.none}"
    height: 5px
    width: 67px
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.xs}"
    padding: 10px 16px
  button-primary-pressed:
    backgroundColor: "{colors.primary-pressed}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.xs}"
    padding: 10px 16px
  button-primary-disabled:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.disabled-ink}"
    typography: "{typography.label}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.xs}"
    padding: 10px 16px
  button-secondary:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    borderColor: "{colors.ink}"
    rounded: "{rounded.xs}"
    padding: 10px 16px
  button-tertiary:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.xs}"
    padding: 10px 16px
  button-primary-inverse:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.xs}"
    padding: 10px 16px
  button-secondary-inverse:
    textColor: "{colors.on-primary}"
    typography: "{typography.label}"
    borderColor: "{colors.on-primary}"
    rounded: "{rounded.xs}"
    padding: 10px 16px
  hero-band:
    backgroundColor: "{colors.canvas-warm}"
    textColor: "{colors.ink}"
    typography: "{typography.display-serif-md}"
    rounded: "{rounded.none}"
    padding: 48px
  hero-eyebrow-rule:
    backgroundColor: "{colors.accent-gold}"
    rounded: "{rounded.none}"
    width: 40px
    height: 4px
  section-band-white:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 48px
  section-band-soft:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 48px
  section-band-tint:
    backgroundColor: "{colors.canvas-tint}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 48px
  section-band-warm:
    backgroundColor: "{colors.canvas-warm}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 48px
  section-band-teal:
    backgroundColor: "{colors.band-teal}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 48px
  section-band-forest:
    backgroundColor: "{colors.band-forest}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 48px
  content-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body-loose}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xxxl}"
  stat-panel:
    backgroundColor: "{colors.canvas-warm}"
    textColor: "{colors.ink}"
    typography: "{typography.body-loose}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xl}"
  product-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: "{spacing.xxl}"
  product-card-warm:
    backgroundColor: "{colors.canvas-warm}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: "{spacing.xxl}"
  nav-tile:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.label-strong}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.lg}"
    padding: "{spacing.md}"
  media-frame:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.md}"
  play-button-circular:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.full}"
    size: 40px
  channel-column:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.heading-lg}"
    borderColor: "{colors.divider}"
    rounded: "{rounded.none}"
    padding: "{spacing.xxl}"
  link-inline:
    textColor: "{colors.link}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
  footer:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    rounded: "{rounded.none}"
    height: 105px
  footer-link:
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    rounded: "{rounded.none}"

  # ─── Examples (illustrative) — kit-mirror demonstration surfaces ───
  ex-pricing-tier:
    description: "Default pricing tier card. Product-card chrome with a hairline border, since the system separates same-rung surfaces with a rule rather than a shadow."
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.md}"
    padding: "{spacing.xxl}"
  ex-pricing-tier-featured:
    description: "Featured tier — polarity-flipped to the action charcoal with white text, the same inversion the dark bands perform."
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
    padding: "{spacing.xxl}"
  ex-product-selector:
    description: "What's-included summary card, one rung up the neutral ladder. Rows borrow the navigation-tile chrome."
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "{spacing.xxl}"
  ex-cart-drawer:
    description: "Subscription summary. Line items are separated by the same warm rule the contact page uses between columns."
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "{spacing.xxl}"
    item-divider: "{colors.divider}"
  ex-app-shell-row:
    description: "Sidebar nav row at the product-card radius. Active state is marked by the action charcoal, the system's only emphasis fill."
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    activeIndicator: "{colors.primary}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm} {spacing.md}"
  ex-data-table-cell:
    description: "Data-table header and body chrome. The header sits one rung up the ladder and rows are divided by a hairline."
    headerBackground: "{colors.canvas-tint}"
    headerTypography: "{typography.caption}"
    bodyTypography: "{typography.body}"
    cellPadding: "{spacing.sm} {spacing.md}"
    rowBorder: "{colors.hairline}"
  ex-auth-form-card:
    description: "Sign-in card. Product-card chrome with the masthead search field's input treatment inside."
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.md}"
    padding: "{spacing.xxl}"
  ex-modal-card:
    description: "Modal dialog surface — product-card chrome with a hairline border and no shadow, because the system has none."
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.md}"
    padding: "{spacing.xxl}"
  ex-empty-state-card:
    description: "Empty-state frame one rung up the ladder, padded to the section rhythm."
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "{spacing.section}"
    captionTypography: "{typography.body}"
  ex-toast:
    description: "Toast notification — the product-card radius on a white surface, bounded by a hairline instead of an elevation."
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.hairline}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm} {spacing.xl}"
    typography: "{typography.body}"

---
```
