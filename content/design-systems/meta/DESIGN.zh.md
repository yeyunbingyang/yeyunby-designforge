# Meta · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　在明暗交替的区域展示头显轮廓，浅色说明面板与实拍硬件形成对照。

Meta 的电商界面（首页、Quest 配置器、Ray-Ban 产品详情页、处方页）呈现出一种自信的硬件商品展示风格。品牌语调以摄影为核心：大面积、全屏的产品图片占据首屏主要区域，留白与紧凑的排版层级承载其余内容。该系统具有可识别的双主行动态模式——在营销页面上为黑色胶囊形主按钮，在“立即购买”流程内部转换为饱和的钴蓝色（{colors.primary}），并辅以轮廓线的透明按钮作为次要导航。

Meta 的可变展示字体 Optimistic VF 贯穿整套系统，从 64px 的首屏大标题到 12px 的图注皆用此字体。所有标题均开启 `ss01` 和 `ss02` 两组字形变体，让几何造型略带人文气息，更显亲切。宽度低于 768px 时，首屏改为上下排列，胶囊导航收为汉堡菜单，三列功能网格变成单列，产品配置器的右侧摘要移到底部吸附栏。

**关键特性：**
- 纯白画布（{colors.canvas}），承载全屏产品摄影，展示卡片采用`{rounded.xxxl}`（32px）角落柔化
- 两级主按钮系统：营销CTA使用{colors.ink-button}胶囊按钮；商业CTA在“立即购买”面板中使用{colors.primary}钴蓝色胶囊按钮
- 乐观VF作为通用显示与正文字体，保持一致的`ss01, ss02` OpenType特性
- 胶囊形按钮（{rounded.full}）和`{rounded.xxxl}`/`{rounded.feature}`卡片作为主导的几何标识
- 饱和度高的促销横幅（黄色{colors.warning}，深色{colors.ink-deep}）仅在导航上方稀疏使用，用于限时优惠
- 无卡片边框与阴影的摄影特性卡片 — 产品影像即为界面底色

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

> 来源页面：meta.com/（首页），/ai-glasses/ray-ban-meta-skyler-gen-2/（产品详情页），/quest/quest-3s/buy-now/（配置页），/ai-glasses/prescription/（镜片升级页）。四个页面的令牌覆盖完全一致——设计系统确实实现了真正的统一。

### 品牌与强调色
- **钴蓝主色** ({colors.primary})：立即购买 CTA 颜色。用于所有商品流中的“加入购物车”、“配置”、“预购”按钮，以及右侧栏购买面板。
- **深钴蓝** ({colors.primary-deep})：钴蓝主色的按下状态和深色背景变体；同时也是激活链接的颜色。
- **浅钴蓝** ({colors.primary-soft})：信息提示的半透明背景色调（`{colors.primary-soft}` 在 15% 透明度下）。
- **Facebook 蓝色** ({colors.fb-blue})：选中单选按钮/复选框状态和表单控件激活时的颜色。
- **Meta 链接蓝色** ({colors.meta-link})：专用于旧版导航和页脚链接的可用性提示。
- **Oculus 紫色** ({colors.oculus-purple})：VR 产品强调色——用于 Quest 品牌界面中的分类强调。

### 界面底色
- **画布白色** ({colors.canvas})：页面背景和主卡片背景色。
- **浅云色** ({colors.surface-soft})：产品缩略图和保修卡片的背景色；同时也是搜索胶囊的默认状态。
- **Hairline Gray** ({colors.hairline}): 1px 输入框边框和表单控件分隔线。
- **Hairline Soft** ({colors.hairline-soft}): 用于卡片、页脚分隔线和章节分隔的更安静的分隔线。

### 文字
- **Deep Ink** ({colors.ink-deep}): 在浅色背景上的一级标题和正文文本。
- **Ink** ({colors.ink}): 标准正文和二级标题文本。
- **Charcoal** ({colors.charcoal}): 三级正文文本和表单按钮标签。
- **Slate** ({colors.slate}): 章节标题文本和辅助微文本。
- **Steel** ({colors.steel}): 更安静的副标题文本和页脚链接层级。
- **Stone** ({colors.stone}): 已禁用或弱化显示的标签。

### 语义色
- **Success** ({colors.success}): “有货”、“免费退货”等肯定信息。
- **Attention** ({colors.attention}): 中优先级的提醒和定时弹窗提示。
- **警告** ({colors.warning}): 促销横幅（“立减 25%”）和限时标签。
- **Critical** ({colors.critical}): 验证错误和破坏性反馈。
- **Critical Strong** ({colors.critical-strong}): 表单输入框错误边框和行内错误标签。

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

### 字体族
**乐观VF** 是 Meta 的专有可变显示字体。备用字体：Montserrat、Helvetica、Arial、Noto Sans。可变轴从 300（轻量级标题中等，用于编辑引言标题如“展望未来”）过渡到 500（显示级、首屏主视觉、标题小）直至 700（副标题、正文强调、按钮标签）。风格集 `ss01` 和 `ss02` 在所有标题角色中均启用——它们软化了几何结构，使字体呈现出略微的人文气息。

技术性细小文字（12px）在规格表和页脚细体中使用了次级 Helvetica 备用字体链。

### 层级

| 令牌 | 尺寸 | 字重 | 行高 | 字间距 | OpenType | 使用场景 |
|---|---|---|---|---|---|---|
| `{typography.hero-display}` | 64px | 500 | 1.16 | 0 | ss01, ss02 | 首页主视觉（“立即获得 25% 折扣…”，分类开启标题） |
| `{typography.display-lg}` | 48px | 500 | 1.17 | 0 | ss01, ss02 | 段落开启显示标题（“专为处方打造。为舒适而生。”） |
| `{typography.heading-lg}` | 36px | 500 | 1.28 | 0 | ss01, ss02 | 子章节标题（“为何选择 Meta”、“技术规格”） |
| `{typography.heading-md}` | 28px | 300 | 1.21 | 0 | ss01, ss02 | 编辑类副标题（轻量级）（“展望未来”、“为处方而生”） |
| `{typography.heading-sm}` | 24px | 500 | 1.25 | 0 | ss01, ss02 | 卡片标题，特性区块标题 |
| `{typography.subtitle-lg}` | 18px | 700 | 1.44 | 0 | — | 加粗提示，FAQ问题标题 |
| `{typography.subtitle-md}` | 18px | 400 | 1.44 | 0 | — | 正文首段和长行副标题 |
| `{typography.body-md}` | 16px | 400 | 1.50 | -0.16px | — | 正文主体文字 |
| `{typography.body-md-bold}` | 16px | 700 | 1.50 | -0.16px | — | 正文强调内容和链接中等字体 |
| `{typography.body-sm}` | 14px | 400 | 1.43 | -0.14px | — | 次级正文，辅助文本 |
| `{typography.body-sm-bold}` | 14px | 700 | 1.43 | -0.14px | — | 胶囊标签文本，页脚标题 |
| `{typography.caption-bold}` | 12px | 700 | 1.33 | 0 | — | 标签文本，时间戳 |
| `{typography.caption}` | 12px | 400 | 1.33 | 0 | — | 页脚细小说明，法律类微文本 |
| `{typography.button-md}` | 14px | 700 | 1.43 | -0.14px | — | 胶囊按钮标签 |
| `{typography.link-md}` | 16px | 700 | 1.50 | -0.16px | — | 内联导航链接 |

### 排版原则
- 正文角色（`-0.14px` 至 `-0.16px`）负字距会略微收紧字间距 — 乐观变体字体（Optimistic VF）是为此紧凑但不挤压的设置设计的。
- 编辑类副标题使用 300 字重，以在 500 字重的显示主标题与 400 字重的正文之间形成视觉停顿，营造三层次的视觉节奏。
- 所有标题均采用 `ss01, ss02` 风格集合，设计将其视为成对的替代字体包，从不单独使用其中一个。
- 按钮、胶囊标签和页脚标题共用 `{typography.body-sm-bold}` (14px / 700 / -0.14px)，在交互元素之间建立紧密的视觉关联。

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

### 间距系统
- **基础单位**：以 4px 为基准，8px 作为主要的基准步长。
- **令牌值**：`{spacing.xxs}` (4px) · `{spacing.xs}` (8px) · `{spacing.sm}` (10px) · `{spacing.md}` (12px) · `{spacing.base}` (16px) · `{spacing.lg}` (20px) · `{spacing.xl}` (24px) · `{spacing.xxl}` (32px) · `{spacing.xxxl}` (40px) · `{spacing.section-sm}` (48px) · `{spacing.section}` (64px) · `{spacing.section-lg}` (80px) · `{spacing.hero}` (120px)。
- **板块节奏**：营销板块在 `{spacing.section-lg}` (80px) 处断开；产品详情板块压缩至 `{spacing.section}` (64px)；FAQ 堆叠进一步收紧至 `{spacing.xxl}` (32px)。
- **卡片内部内边距**：标准为 `{spacing.xxl}` (32px)；图标-功能卡片压缩至 `{spacing.xl}` (24px)；促销条卡片扩展至 `{spacing.section}` (64px)，以增强首屏存在感。

### 网格与容器
- 营销页面的最大宽度约为 1280px，左右间距为 32–48px。
- 产品详情页布局采用 2 列分割：首屏图库（宽度约 ~58%）+ 固定购买栏（宽度约 ~42%，栏内带 `max-width: 380px`）。
- 三格特征网格（“为何选择 Meta”）采用 24px 列间距；六格产品缩略图行（颜色/SKU 选择器）采用 12px 间距。

### 空白空间设计哲学
空白空间以产品摄影为优先。首屏主视觉区域展示产品图像，占视口高度的 50–70%；文案在 `{spacing.xxl}` 到 `{spacing.xxxl}` 块上方和下方获得呼吸空间。在配置器内，空白空间收紧——立即购买面板信息密集，各选项组之间保持 `{spacing.base}` 到 `{spacing.lg}` 的节奏。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

该系统主要采用平面设计。层级叠加仅用于两个交互层：

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0（平面） | 无阴影；`{rounded.xxxl}` 圆角 + `{colors.hairline-soft}` 边框 | 默认产品卡片、购买理由卡片 |
| 1（轻微） | `rgba(0, 0, 0, 0.2) 1px 1px 0px 0px` | 胶囊标签激活指示器 |
| 2（固定面板） | `rgba(20, 22, 26, 0.3) 0px 1px 4px 0px` | 产品详情页右侧购买摘要栏、移动端固定结账栏 |

### 装饰性深度
- 以摄影营造深度：在 `{rounded.xxxl}` 卡片上全 bleed 的产品图像形成氛围层次，无需阴影。
- 半透明覆盖层（`rgba(255, 255, 255, 0.1)` 至 `rgba(10, 19, 23, 0.12)`）覆盖暗色首屏摄影图像，提升叠加文字的可读性。
- 配饰卡片内部使用装饰性柔和色调——淡粉、冰蓝、薄荷绿——短暂出现在产品剪影之后，但未作为系统设计元素正式化（视为摄影内容）。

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

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.xs}` | 2px | 行内复选框标记、精细的 UI 角落 |
| `{rounded.sm}` | 4px | 标签、微控件 |
| `{rounded.md}` | 6px | 方形缩略图圆角 |
| `{rounded.lg}` | 8px | 表单输入框、单选按钮容器 |
| `{rounded.xl}` | 16px | 标准功能卡片、常见问题弹出框项 |
| `{rounded.xxl}` | 24px | 保修/配件标签、透明风格操作卡片 |
| `{rounded.xxxl}` | 32px | 摄影风格功能卡片、大促销条带 |
| `{rounded.feature}` | 40px | 配件首屏面板、“专为处方设计”卡片 |
| `{rounded.full}` | 100px | 胶囊按钮、标签芯片、徽章 |
| `{rounded.circle}` | 50% | 颜色色块、圆形图标按钮 |

### 摄影几何
- 产品首屏摄影更多采用 `{rounded.xxxl}` (32px) 框架而非矩形。
- 颜色/材质色块为完美圆形 (`{rounded.circle}`, 32px 直径，选中时 2px 白色边框环)。
- 方形产品缩略图 (`aspect-ratio: 1/1`) 使用 `{rounded.xl}` 圆角。
- 六列“颜色与SKU”选择器使用 1:1 比例色块，带有 `{rounded.lg}` (8px) 圆角——比首屏摄影框架更紧凑，以区分选择网格上下文与展示上下文。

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

> 根据无悬停政策，以下任何组件的悬停状态均未记录，仅保留默认与按下/激活状态。

### 按钮

**`button-primary`** — 黑色胶囊主操作按钮，用于营销界面（“购买”、“预购”）。
- 背景 `{colors.ink-button}`，文字 `{colors.on-ink-button}`，字体 `{typography.button-md}`，内边距 `14px 30px`，圆角 `{rounded.full}`。
- 按下状态 `button-primary-pressed` 将背景变为 `{colors.charcoal}`。
- 禁用状态 `button-primary-disabled` 使用 `{colors.disabled-text}` 背景。

**`button-buy-cta`** — 商业流程中的钴蓝色胶囊型主操作按钮（“加入购物车”、“配置”、“继续”）。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`，字体 `{typography.button-md}`，内边距 `14px 30px`，圆角 `{rounded.full}`。
- 按下状态 `button-buy-cta-pressed` 使背景加深至 `{colors.primary-deep}`。
- 此变体仅在“立即购买配置器”和“产品详情页购买栏”中出现。营销界面使用 `button-primary` 替代。

**`button-secondary`** — 虚线透明型操作按钮，常与主按钮搭配用于双操作按钮的首屏主视觉模式。
- 背景透明，文字 `{colors.ink-deep}`，边框 `2px solid {colors.ink-deep}`，字体 `{typography.button-md}`，内边距 `12px 28px`，圆角 `{rounded.full}`。

**`button-ghost`** — 更低调的虚线变体，用于三级操作按钮。
- 背景透明，文字 `{colors.ink-deep}`，边框 `2px solid rgba(10, 19, 23, 0.12)`，字体 `{typography.button-md}`，内边距 `10px 22px`，圆角 `{rounded.full}`。

**`button-pill-tab`** + **`button-pill-tab-active`** — 页首分类导航胶囊按钮（“眼镜 / Quest / 应用”）。
- 未激活状态：背景 `{colors.canvas}`，文字 `{colors.ink}`，边框 `1px solid {colors.hairline}`，内边距 `8px 16px`，圆角 `{rounded.full}`。
- 激活状态：背景 `{colors.ink-deep}`，文字 `{colors.canvas}`。激活状态下无边框 —— 深色填充替代边框。

**`button-icon-circular`** — 40×40px 圆形工具按钮（轮播箭头、分享、收藏）。
- 背景 `{colors.canvas}`，图标颜色 `{colors.ink}`，圆角 `{rounded.circle}`。

### 卡片与容器

**`card-product-feature`** — 白色功能卡片，包含产品摄影与文案（首页“专为运动设计”，“内外皆先进”）。
- 背景 `{colors.canvas}`，圆角 `{rounded.xxxl}`，内边距 `{spacing.xxl}`，边框 `1px solid {colors.hairline-soft}`。

**`card-feature-photo`** — 从边缘到边缘的摄影展示板块，无 chrome（首页“专为处方设计”全屏眼镜卡片）。
- 背景 `{colors.canvas}`（仅在角落可见），圆角 `{rounded.xxxl}`，无内边距，无边框。图片填充卡片；文案以白色叠加在左下角。

**`card-promo-strip`** — 深色全宽推广卡片，嵌入文案与 CTA（首页“Meta Quest 带来虚拟现实的魔力”宽条）。
- 背景 `{colors.ink-deep}`，文字 `{colors.canvas}`，圆角 `{rounded.xxxl}`，内边距 `{spacing.section}`。

**`card-icon-feature`** — 三栏功能板块，包含线条图标、标题与短文案（“免费 2 天送达”，“免费 30 天退货”，“无忧保修”，“先买后付”）。
- 背景 `{colors.canvas}`，圆角 `{rounded.xl}`，内边距 `{spacing.xl}`，边框 `1px solid {colors.hairline-soft}`。

**`card-checkout-summary`** — 产品详情页右侧栏固定摘要，包含标题、价格、颜色选择器、“加入购物车”按钮。
- 背景 `{colors.canvas}`，圆角 `{rounded.xl}`，内边距 `{spacing.xl}`，边框 `1px solid {colors.hairline-soft}`，阴影 `rgba(20, 22, 26, 0.3) 0px 1px 4px 0px`。

**`product-thumbnail`** — 正方形产品图片单元，用于颜色/SKU 选择器和“其他人也买了”行中。
- 背景`{colors.surface-soft}`，圆角`{rounded.xl}`，内边距`{spacing.base}`，宽高比`1 / 1`。

**`warranty-card`** — 保修与金融方案的促销提示（“1年保修”，“Meta Horizon+”）。
- 背景 `{colors.surface-soft}`，圆角 `{rounded.xxl}`，内边距 `{spacing.xxl}`。使用柔和色调变体以增强附加权益。

**`why-buy-tile`** — 下方营销区中的 4 个以上安心提示卡片行。
- 背景 `{colors.canvas}`，圆角 `{rounded.xl}`，内边距 `{spacing.xxl} {spacing.xl}`，边框 `1px solid {colors.hairline-soft}`。标题使用 `{typography.subtitle-lg}`，正文使用 `{typography.body-sm}`。

### 输入与表单

**`text-input`** — 标准表单字段（页脚邮箱订阅、支持表单）。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，边框 `1px solid {colors.hairline}`，圆角 `{rounded.lg}`，内边距 `{spacing.md}`，高度 44px。

**`text-input-focused`** — 已激活状态。
- 边框切换为 `2px solid {colors.fb-blue}`。

**`text-input-error`** — 验证错误状态。
- 边框切换为 `1px solid {colors.critical-strong}`；错误标签位于下方，使用 `{colors.critical-strong}` `{typography.body-sm}`。

**`search-pill`** — 顶部导航搜索框。
- 背景 `{colors.surface-soft}`，文字 `{colors.steel}`，字体 `{typography.body-sm}`，圆角 `{rounded.full}`，高度 40px。

**`radio-option`** + **`radio-option-selected`** — 配置器选项卡片（存储容量、颜色变体、配送选项）。
- 未激活状态：背景 `{colors.canvas}`，圆角 `{rounded.lg}`，内边距 `{spacing.lg}`，边框 `1px solid rgba(10, 19, 23, 0.12)`。
- 已选择状态：边框切换为 `2px solid #0143b5`（深钴蓝）—— 钴蓝主题持续应用于表单控件的选择提示。

**`color-swatch-circle`** — 圆形颜色/材质选择器（雷朋镜框表面处理，玻璃颜色）
- 32px 直径，`{rounded.circle}`，`2px solid {colors.canvas}` 在选中色块自身填充色之上显示环形

### 标签与状态

**`badge-promo-yellow`** — 限时优惠标签（“限时”，“促销”）
- 背景 `{colors.warning}`，文字 `{colors.ink-deep}`，字体 `{typography.caption-bold}`，圆角 `{rounded.full}`，内边距 `4px 10px`

**`badge-attention`** — 中级优先级状态指示器（“快没了”，“热销中”）
- 背景 `{colors.attention}`，文字 `{colors.canvas}`，字体 `{typography.caption-bold}`，圆角 `{rounded.full}`，内边距 `4px 10px`

**`badge-success`** — 正向状态（“有货”，“已验证”，“免费配送”）
- 背景 `{colors.success}`，文字 `{colors.canvas}`，字体 `{typography.caption-bold}`，圆角 `{rounded.full}`，内边距 `4px 10px`

**`badge-critical`** — 紧急/破坏性标签（“缺货”，“已停售”，错误标签）
- 背景 `{colors.critical}`，文字 `{colors.canvas}`，字体 `{typography.caption-bold}`，圆角 `{rounded.full}`，内边距 `4px 10px`

**`promo-banner`** — 粘性全宽促销条位于顶部导航条上方（“立减 25%，购买 #1 热销AI眼镜”）
- 背景 `{colors.ink-deep}`（或 `{colors.warning}` 用于黄色促销变体），文字 `{colors.canvas}`（或 `{colors.ink-deep}` 在黄色变体中），字体 `{typography.body-sm-bold}`，内边距 `{spacing.md} {spacing.xl}`。包含一行优惠文案及内联CTA链接

### 导航

**顶部导航（桌面端）** — 粘性白色条，包含分类胶囊标签、搜索、账户、购物车
- 背景 `{colors.canvas}`，高度 ~64px，底部留 `1px solid {colors.hairline-soft}`
- 左侧：Meta标志（61×14px）。中部：胶囊标签分类导航。右侧：搜索胶囊加圆形图标按钮（账户、购物车）。

**顶部导航（移动端）** — 压缩为标志 + 汉堡菜单 + 购物车图标。胶囊形标签导航滑动至 768px 下方的全屏抽屉中。

**促销横幅** — 位于导航上方的全宽条带，用于限时优惠。
- 背景`{colors.ink-deep}`或`{colors.warning}`（黄色），文字`{colors.canvas}`或`{colors.ink-deep}`，字体`{typography.body-sm-bold}`，内边距`{spacing.md} {spacing.xl}`。包含一行促销文案及内联链接。

**面包屑（产品详情页）** — 位于产品主视觉上方的路径导航（“眼镜 › Ray-Ban Meta › Skyler（Gen 2）”）。
- 字体 `{typography.body-sm}`，分隔符点在 `{colors.stone}`，激活叶子在 `{colors.ink}`，父级链接在 `{colors.steel}`。

### 标志性组件

**`hero-band-marketing`** — 全屏摄影主视觉，叠加文案 + 双操作按钮组合。
- 全屏边缘产品摄影，背景为深色或摄影背景。标题下方叠加 `{typography.hero-display}` 白色文字。标题下方：1 行副标题使用 `{typography.subtitle-md}` 颜色，随后为 `button-primary` + `button-secondary` 配对。

**`product-gallery-pdp`** — 产品详情页主视觉：左侧为 4 行垂直缩略图条，中央为大尺寸产品图片，右侧为固定购买栏。
- 缩略图：80×80px，背景为 `{rounded.lg}`，`{colors.surface-soft}`，边框为 1px `{colors.hairline-soft}`（激活边框切换为 `{colors.ink-deep}`）。
- 首屏主视觉区域：桌面端 ~720×720px，圆角 `{rounded.xxxl}`，摄影质感背景。
- 固定轨道使用 `card-checkout-summary`。

**`color-sku-picker-row`** — 六格网格，每个格子为方形产品变体，下方标注名称 + 价格。
- 瓷砖背景 `{colors.surface-soft}`，圆角 `{rounded.lg}`，图片内边距 `{spacing.base}`。激活状态的瓷砖边框切换为 `2px solid {colors.ink-deep}`。瓷砖下方：变体名称用 `{typography.body-sm-bold}`，价格用 `{typography.body-sm}`。

**`feature-icon-row`** — 四项安心保障（“免费 2 天送达”，“免费 30 天退货”，“无忧保修”，“先买后付”）。
- 4 列网格，每个单元格使用 `card-icon-feature` 铬色，顶部带有 32px 线图标，标题 `{typography.subtitle-lg}`，正文 `{typography.body-sm}`。

**`faq-accordion`** — 垂直堆叠的可展开问答项。
- 每个项使用 `faq-accordion-item` 铬色。问题在左侧用 `{typography.subtitle-lg}`，右側为箭头图标（`{colors.steel}`，20px）。展开后答案以 `{typography.body-md}` 文本在下方显示，顶部内边距 `{spacing.base}`。

**`tech-specs-table`** — 两列键值表，用于产品规格。
- 行布局：规格标签（`{typography.body-sm-bold}` `{colors.ink}`）在左，规格值（`{typography.body-sm}` `{colors.charcoal}`）在右。行分隔线 `1px solid {colors.hairline-soft}`。每个规格组上方标题用 `{typography.heading-sm}`。

**`testimonial-customer-card`** — 小型编辑卡片，包含作者 + 引言 + 图片。
- 背景 `{colors.canvas}`，圆角 `{rounded.xl}`，内边距 `{spacing.xxl}`，边框 `1px solid {colors.hairline-soft}`。头像为圆形 40px，署名用 `{typography.body-sm-bold}`，引言用 `{typography.body-md}`。

**`footer-region`** — 密集的多列网站页脚。
- 背景 `{colors.canvas}`，顶部边框 `1px solid {colors.hairline-soft}`，内边距 `{spacing.section} {spacing.xxl}`。六列组，各部分标题使用 `{typography.body-sm-bold}` `{colors.ink}`，链接列表使用 `{typography.body-sm}` `{colors.steel}`。底部行包含语言选择器、区域选择器、法律链接，使用 `{typography.caption}` `{colors.stone}`。

## 设计建议与禁忌

> **中文导读**　应用到硬件商城时，保持“明暗交替硬件摄影”的视觉层次。用于连续阅读前，先复核信息密度与主操作的可见性。

### 做
- 仅将 `{colors.primary}`（钴蓝）用于“立即购买”类主操作按钮——其视觉权重具有意义，正是因为该颜色不用于营销页面。
- 在营销界面主操作按钮上使用 `{colors.ink-button}`（黑色），次要操作搭配 `{colors.button-secondary}`（透明虚线）。
- 将 `{rounded.full}` 应用于所有按钮、所有分类胶囊按钮、所有徽章、所有标签——在 Meta 的系统中，按钮永远不采用方形。
- 将 `{rounded.xxxl}` 应用于产品图片卡片，将 `{rounded.xl}` 应用于图标功能卡片，以维持卡片层级的可见对比。
- 任何乐观型 VF 标题均需同时启用 `ss01, ss02`。绝不能单独使用一种风格，必须成对出现。
- 使用 300 字重的 `{typography.heading-md}` 用于编辑类副标题——它与 500 字重的显示内容形成品牌标志性的视觉节奏。

### 不做
- 不要在营销界面主按钮上使用 `{colors.primary}`（钴蓝）——这与 Meta 品牌历史中“黑色按钮置于白色背景”的营销定位相冲突。
- 不引入除钴蓝 + Oculus 紫外外的其他强调色。硬件品牌在产品摄影之外刻意保持单色。
- 不对 `{rounded.full}` 以下的胶囊按钮圆角进行软化。胶囊形状是品牌标志。
- 不在没有圆角的情况下使用功能卡片 — `{rounded.xxxl}` 是任何摄影表面的最小圆角。
- 不将 `{typography.body-md}` 行高降低至 1.50 以下 — 负字距已使间距紧凑，进一步压缩会破坏可读性。
- 不在营销卡片上应用厚重阴影。层级是购物流程的信号，而非营销装饰。

## 响应式布局

> **中文导读**　对照原文的断点、栅格和控件变化。参数页的模拟容器用于理解重排，不代替产品端的实际断点。

### 断点
| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 移动端（小屏） | < 480px | 单列布局。首屏文字下移至 `{typography.display-lg}` 或更小。胶囊标签折叠为汉堡菜单。产品详情页图库堆叠在购买栏上方；购买栏变为固定底部栏。|
| 移动端（大屏） | 480 – 767px | 与小屏相同，但功能卡片以两列形式呈现。|
| 平板 | 768 – 1023px | 两列功能网格布局。胶囊标签导航返回。产品详情页图库与购买栏以压缩比例（~60/40）并列呈现。|
| 台式机 | 1024 – 1359px | 完整的三列和四列功能网格；完整的胶囊标签分类导航；产品详情页以标准 58/42 比例划分。|
| 宽屏桌面 | ≥ 1360px | 与桌面视图相同，但首屏区域间距更宽，产品摄影更大。|

### 触摸目标
- 胶囊形按钮高度为 40–44px（包含 14px 按钮文字 + `14px 30px` 内边距）。高于 WCAG AAA 44px 阈值。
- 圆形图标按钮尺寸为 40×40px —— 达到 AA 阈值；在移动端通过覆盖规则提升至 44×44px。
- 色彩样本圆圈为 32×32px。要达到 AAA 级别，样本周围带有 12px 的透明击中区域（有效击中目标约 ~56px）。
- 表单输入项的高度为 44px，以与主操作按钮高度对齐。

### 压缩策略
- **促销横幅** 在所有断点上保持全宽；在小尺寸移动设备上截断并显示省略号，保留行内链接的可用性。
- **胶囊式标签导航** 位于 768px 下方时，会折叠为汉堡菜单；当前标签以标签形式显示在关闭的导航内。
- **产品详情页布局**：当宽度小于 1024px 时，图库堆叠在购买摘要上方；当宽度小于 768px 时，摘要变为固定在底部的栏位，包含价格和“加入购物车”按钮。完整的摘要内容仍可向上滚动。
- **特征网格**（3列，4列）在 768–1023px 时收缩为 2列，在 < 768px 时收缩为 1列。卡片内边距从 `{spacing.xxl}` 压缩至 `{spacing.xl}` 在 1列断点处。
- **首屏文字样式**：`{typography.hero-display}`（64px）在 < 768px 时缩小为 `{typography.heading-lg}`（36px），在 < 480px 时缩小为 `{typography.heading-sm}`（24px）。
- **页脚**：6 列的桌面布局在平板设备上转为 2 列，在移动端转为折叠的accordion组。

### 图片行为
- 产品摄影使用 1:1（缩略图、颜色选择器）、4:3（产品详情页图集）和 16:9（首页促销条）的比例。
- 首屏摄影为全屏覆盖，带有 `{rounded.xxxl}` 角；在页面折叠区域懒加载。
- 产品变体图片在所有断点下保持其 `{rounded.lg}` 缩略图——在移动端永远不会扩展为全宽。

## 迭代指南

> **中文导读**　迭代时先核实组件引用的基础参数。更改后对照原文、译稿、样张与真实首页封面。

1. 一次只聚焦一个组件。系统具有高度内部一致性——细微的精准性会累积产生深远影响。
2. 直接引用组件名称和令牌 (`{colors.primary}`, `{component-name}-pressed`, `{rounded.full}`) — 不得 paraphrase。
3. 编辑后运行`npx @google/design.md lint DESIGN.md`以检测断裂的引用、对比问题以及孤立的令牌。
4. 新增变体作为独立的 `components:` 条目 (`-pressed`, `-disabled`, `-focused`) — 不要将其埋藏在正文内容中。
5. 正文默认使用 `{typography.body-md}`，强调内容使用 `{typography.subtitle-lg}`。标题层级依次递减至 `hero-display → display-lg → heading-lg → heading-md → heading-sm`。
6. 保持 `{colors.primary}`（钴蓝）的稀缺性。如果在非“立即购买”流程的视口中出现，需确认该界面底色是否真的需要呈现为结账面板样式。
7. 按钮采用胶囊形 (`{rounded.full}`) 始终；方形按钮在本设计语言中表示“第三方组件”，应从任何工作表单中过滤排除。

## 已知缺口

> **中文导读**　本章列出尚未证实的部分。示例中的教学参数不能用来补全证据。

- 非按钮形式的控件（切换、多选）的选中/已勾选状态在捕获的界面中不可见——应遵循 `radio-option-selected` 中的钴蓝配白模式。
- 动画/过渡时长未被提取；建议主界面过渡使用 150–250ms 的缓动出，折叠/展开面板使用 300ms 的缓动入出。
- 未定义暗色模式下画布、界面底色、描边和细线的特定 token 值；品牌尚未在这些电商页面发布过暗色模式 token 集。
- 配饰卡片内的柔和装饰色调（浅粉、冰蓝、薄荷绿）虽有视觉呈现，但未被正式化——应将其视为摄影内容，而非系统色。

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
