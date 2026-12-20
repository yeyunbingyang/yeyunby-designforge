# DJI · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

> **中文导读**　高亮背景上放大设备实拍，镜头参数使用紧凑分组。操作区与影像区域边界明确。

大疆官网的设计如同一个明亮照明的产品展厅。页面是一张纯白色的页面底色（`{colors.canvas}`），从边缘到边缘铺满工作室摄影：一个全高度的首屏轮播图，展示单一主力产品，背景为深色或天空色，随后是两列并列的方形产品卡片，卡片之间以细窄的白色栏间距（gutter）分隔，每个卡片为无人机、稳定器或麦克风的柔和灰度渲染图，其名称以大号、轻量级的字型风格文字置于上方。文本从不使用纯黑色；采用 Open Sans 字体，以接近黑色的墨色（`{colors.ink}`）呈现，通过分层透明度处理，并略微收紧字距，使标题显得紧凑且经过精心设计。

色彩几乎仅用于表示操作。每一个交互式胶囊按钮（导航栏的“商店”按钮、“立即购买”、型号选择器、“在哪里购买”）均填充单一工程蓝（`{colors.primary}`），而次要操作则为细黑边胶囊。商店以稍亮的蓝色（`{colors.store-blue}`）和“加入购物车”的浅色搭配标签，强化了这一理念。一个微小的焦糖橙标签（`{colors.tier-orange}`）标注产品等级，如“旗舰”或“高级”；这是品牌网站上唯一的暖色强调色。

页面保持清晰的节奏：顶部公告栏和白色导航栏、摄影风格的图块、居中的标题区域、对比或编辑类网格、浅灰色功能链接带，以及深灰底栏（`{colors.footer}`）。商店保留这一基本结构，增加了商业元素：8px 选项卡片配以 2px 蓝色选择环、橙色角落徽章、固定白色购买栏、方形黑色媒体图块用于功能叙事，以及浅灰色底栏。

**关键特性：**
- 摄影优先：全屏首屏轮播图和在 `{colors.canvas}` 上以栏间距分隔的方形产品图块；UI 元素保持低调不突兀。
- 单一操作色：品牌网站使用 `{colors.primary}`，商店使用 `{colors.store-blue}`；每个 CTA 均为胶囊按钮（`{rounded.xl}`、`{rounded.xxl}`、`{rounded.full}`）。
- 次要操作为 1px `{colors.ink}` 轮廓胶囊形（`button-outline`）；首屏主操作按钮为白色透明胶囊形叠加在摄影图上（`button-hero-ghost`）。
- 全文使用 Open Sans，字距紧凑（正文约 −0.02em，标题约 −0.03em），标题字重为 600，其余部分字重为 400。
- 墨色采用阶梯透明度：`{colors.ink}`，`{colors.ink-secondary}`，`{colors.ink-tertiary}`。
- 小型 `{colors.tier-orange}` 眉毛标记产品排名；橙色绝不填满按钮。
- 页面节奏：公告栏、导航栏、摄影首屏、产品卡片、居中标题搭配网格，`{colors.canvas-soft}` 特性链接带，`{colors.footer}` 底部栏。

## 配色

> **中文导读**　先看主色 `#0070d5`，再对照以下色值在背景、文字和操作中的分工。`primary`（#0070d5）、`store-blue`（#0060ef）、`store-blue-tint`（#deeafd）、`on-primary`（#ffffff）。

| 参数 | 色值 | 按键名归类 |
|---|---|---|
| `primary` | `#0070d5` | `主要操作` |
| `store-blue` | `#0060ef` | `专用色，参照下文` |
| `store-blue-tint` | `#deeafd` | `专用色，参照下文` |
| `on-primary` | `#ffffff` | `对应背景上的前景色` |
| `link-blue` | `#1890ff` | `链接` |
| `tier-orange` | `#be4e04` | `专用色，参照下文` |
| `badge-orange` | `#fa8c16` | `专用色，参照下文` |
| `error` | `#f5222d` | `错误` |
| `canvas` | `#ffffff` | `画布` |
| `canvas-soft` | `#f7f9fa` | `画布` |
| `panel` | `#f6f8f9` | `专用色，参照下文` |
| `fog` | `#f5f5f5` | `专用色，参照下文` |
| `announce` | `#fafafa` | `专用色，参照下文` |
| `media-black` | `#000000` | `专用色，参照下文` |
| `footer` | `#272727` | `专用色，参照下文` |
| `footer-pill` | `#383838` | `专用色，参照下文` |
| `footer-divider` | `#414141` | `专用色，参照下文` |
| `ink` | `#262626` | `文字与图形` |
| `ink-secondary` | `#595959` | `文字与图形` |
| `ink-tertiary` | `#8c8c8c` | `文字与图形` |
| `store-ink` | `#333333` | `专用色，参照下文` |
| `graphite` | `#3b3e40` | `专用色，参照下文` |
| `nav-ink` | `#303233` | `专用色，参照下文` |
| `slate` | `#6c7073` | `专用色，参照下文` |
| `steel` | `#9fa3a6` | `专用色，参照下文` |
| `footer-link` | `#b3b3b3` | `专用色，参照下文` |
| `hairline` | `#f0f0f0` | `细边线` |
| `divider` | `#e8e8e8` | `专用色，参照下文` |
| `card-border` | `#d9d9d9` | `卡片` |
| `dashed-border` | `#dddddd` | `专用色，参照下文` |
| `input-border` | `#d4d7d9` | `专用色，参照下文` |
| `control-border` | `#cccccc` | `专用色，参照下文` |

参考页面：dji.com 首页、相机-无人机分类页、店铺产品页。

### 品牌与强调色
- **DJI蓝**（`{colors.primary}` — #0070d5）：品牌站点操作色：导航栏“店铺”胶囊、"Buy Now" 胶囊、激活型号选择器、"Where to Buy" 胶囊以及公告栏链接。
- **店铺蓝**（`{colors.store-blue}` — #0060ef）：店铺操作色：Buy Now、加入购物车标签、选中选项环、DJI Care 标签以及内联店铺链接。
- **店铺蓝浅调**（`{colors.store-blue-tint}` — #deeafd）：加入购物车的浅色填充。
- **在蓝**（`{colors.on-primary}`）：蓝色背景上的白色标签和深色胶囊，以及摄影图上的首屏文字。
- **链接蓝**（`{colors.link-blue}` — #1890ff）：产品与探索卡片上的“Learn More ›”和“Buy Now ›”文本链接。
- **橙色层级** (`{colors.tier-orange}` — #be4e04): 标记产品排名的细小眉线。
- **徽章橙色** (`{colors.badge-orange}` — #fa8c16): 高亮店铺选项上的角落徽章。

### 界面底色
- **画布** (`{colors.canvas}`): 页面背景、导航栏、卡片、购买条。
- **软画布** (`{colors.canvas-soft}` — #f7f9fa): 特性链接带、店铺面板、In the Box 图片块、脚注面板和店铺底部。
- **面板** (`{colors.panel}` — #f6f8f9): 产品优势面板。
- **雾化** (`{colors.fog}` — #f5f5f5): 探索更多带、产品卡片背景和“其他地区”胶囊形按钮。
- **公告** (`{colors.announce}` — #fafafa): 公告栏和分类图标条。
- **媒体黑色** (`{colors.media-black}`): 店铺特色媒体图块。
- **底部栏** (`{colors.footer}` — #272727)，含 **底部胶囊** (`{colors.footer-pill}` — #383838) 和 **底部分隔线** (`{colors.footer-divider}` — #414141)。
- **线条**: `{colors.hairline}` (#f0f0f0) 选项标签轨道，`{colors.divider}` (#e8e8e8) 常见问题和购买条规则，`{colors.card-border}` (#d9d9d9) 选项卡片，`{colors.dashed-border}` (#dddddd) 不可用选项，`{colors.input-border}` (#d4d7d9) 店铺邮箱字段，`{colors.control-border}` (#cccccc) 步进器和复选框。

### 文字
- **墨色** (`{colors.ink}` — #262626): 白底上的标题和正文。
- **次墨色** (`{colors.ink-secondary}` — #595959): 次要文案、未激活的标签。
- **三墨色** (`{colors.ink-tertiary}` — #8c8c8c): 产品图块的眉线。
- **店铺墨色** (`{colors.store-ink}` — #333333): 店铺产品和选项标题。
- **Graphite** (`{colors.graphite}` — #3b3e40): 存储正文内容和栏目标题。
- **Nav Ink** (`{colors.nav-ink}` — #303233): 白色头部导航标签。
- **Slate** (`{colors.slate}` — #6c7073): 存储页脚链接和深色页脚的字段边框。
- **Steel** (`{colors.steel}` — #9fa3a6): 比较表中的规格说明。
- **Footer Link** (`{colors.footer-link}` — #b3b3b3): 黑色页脚上的链接。

### 语义色
- **Error** (`{colors.error}` — #f5222d): “缺货”显示在不可用的商店选项上。

## 字体排版

> **中文导读**　标题样张使用 `Open Sans`，字号 `48px`，字重 `600`，行高 `1.08`。未安装字体时按本机字体回退。

| 参数 | 字体 | 字号 | 字重 | 行高 | 字距 |
|---|---|---|---|---|---|
| `display-xl` | `Open Sans` | `48px` | `600` | `1.08` | `-1.44px` |
| `display` | `Open Sans` | `40px` | `600` | `1.2` | `-1.2px` |
| `spec-value` | `Open Sans` | `40px` | `400` | `1.2` | `-1.2px` |
| `heading` | `Open Sans` | `32px` | `600` | `1.125` | `-0.96px` |
| `card-title-lg` | `Open Sans` | `32px` | `500` | `1.125` | `0` |
| `news-title` | `Open Sans` | `28px` | `600` | `1.14` | `0` |
| `title-md` | `Open Sans` | `24px` | `600` | `1.17` | `-0.72px` |
| `product-name` | `Open Sans` | `24px` | `400` | `1.17` | `-0.72px` |
| `price` | `Open Sans` | `20px` | `600` | `1.2` | `-0.4px` |
| `subhead` | `Open Sans` | `20px` | `600` | `1.2` | `-0.6px` |
| `feature-title` | `Open Sans` | `20px` | `500` | `1.4` | `0` |
| `option-title` | `Open Sans` | `18px` | `600` | `1.33` | `-0.36px` |
| `body` | `Open Sans` | `16px` | `400` | `1.5` | `-0.32px` |
| `button` | `Open Sans` | `16px` | `400` | `1.25` | `-0.32px` |
| `faq` | `Open Sans` | `16px` | `600` | `1.5` | `-0.32px` |
| `ui` | `Open Sans` | `14px` | `400` | `1.43` | `-0.28px` |
| `nav` | `Open Sans` | `14px` | `400` | `1.0` | `-0.28px` |
| `caption` | `Open Sans` | `12px` | `400` | `1.33` | `-0.24px` |
| `badge` | `Open Sans` | `12px` | `600` | `1.33` | `-0.24px` |
| `footer-heading` | `Open Sans` | `12px` | `500` | `2.0` | `0` |
| `micro` | `Open Sans` | `10px` | `600` | `1.8` | `-0.2px` |

### 字体族
**Open Sans** 是品牌网站和商店中唯一的字体族。层级通过大小和狭窄的字重范围实现（400 用于正文、链接和按钮；500 用于功能标题；600 用于标题和商店名称）。字间距始终为负值：正文尺寸约为 −0.02em，标题尺寸约为 −0.03em，使字体呈现出紧凑、技术感的风格。照片卡片上的大产品名称作为标志艺术呈现，不属于字体层级。

### 层级

| 标记 | 尺寸 | 字重 | 行高 | 字间距 | 使用场景 |
|---|---|---|---|---|---|
| `{typography.display-xl}` | 48px | 600 | 1.08 | −1.44px | 分类页标题（“相机无人机”） |
| `{typography.display}` | 40px | 600 | 1.2 | −1.2px | 栏目标题（“热门无人机对比”、“探索更多”） |
| `{typography.spec-value}` | 40px | 400 | 1.2 | −1.2px | 对比规格值（“1063 g”，“100 MP”） |
| `{typography.heading}` | 32px | 600 | 1.125 | −0.96px | 商品标题，店铺与首页部分标题 |
| `{typography.card-title-lg}` | 32px | 500 | 1.125 | 0 | 图片上方的字段卡片标题 |
| `{typography.news-title}` | 28px | 600 | 1.14 | 0 | 新闻/专题卡片标题 |
| `{typography.title-md}` | 24px | 600 | 1.17 | −0.72px | 探索卡片标题 |
| `{typography.product-name}` | 24px | 400 | 1.17 | −0.72px | 比较表中的型号名称 |
| `{typography.price}` | 20px | 600 | 1.2 | −0.4px | 购买栏价格 |
| `{typography.subhead}` | 20px | 600 | 1.2 | −0.6px | 店铺子栏目（“选择选项”） |
| `{typography.feature-title}` | 20px | 500 | 1.4 | 0 | 特性链接带标题 |
| `{typography.option-title}` | 18px | 600 | 1.33 | −0.36px | 店铺选项标题 |
| `{typography.body}` | 16px | 400 | 1.5 | −0.32px | 正文内容，卡片中的文本链接 |
| `{typography.button}` | 16px | 400 | 1.25 | −0.32px | 胶囊按钮标签 |
| `{typography.faq}` | 16px | 600 | 1.5 | −0.32px | 常见问题问答 |
| `{typography.ui}` | 14px | 400 | 1.43 | −0.28px | 选项卡，店铺列表，首屏虚标，内联链接 |
| `{typography.nav}` | 14px | 400 | 1.0 | −0.28px | 顶部导航和导航胶囊按钮 |
| `{typography.caption}` | 12px | 400 | 1.33 | −0.24px | 等级顶部边框，分类标签，脚注 |
| `{typography.badge}` | 12px | 600 | 1.33 | −0.24px | 选项角落徽章 |
| `{typography.footer-heading}` | 12px | 500 | 2.0 | 0 | 首屏栏目标题 |
| `{typography.micro}` | 10px | 600 | 1.8 | −0.2px | DJI Care 标签 |

### 排版原则
- 所有尺寸下均采用紧密字距，使长产品名称和规格值呈现紧凑区块。
- 字重使用克制：标题采用 600，所有功能性内容采用 400，因此蓝色胶囊按钮和摄影相关元素承担强调作用。
- 规格值使用常规字重的显示尺寸，让如 "1063 g" 这样的数值呈现为大而平静的数据，而非喧闹的标题。

### 关于字体替代方案
Open Sans 在 Google Fonts 上开源。保持负字距（−0.02em 到 −0.03em）；否则字体看起来明显比品牌风格更松散。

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
| `huge` | `48px` |
| `section` | `64px` |

### 间距系统
- **基础单位**：4px，主要以 8px 为步长。
- **令牌（前置内容）**：`{spacing.xxs}` 4px · `{spacing.xs}` 8px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 20px · `{spacing.xl}` 24px · `{spacing.xxl}` 32px · `{spacing.xxxl}` 40px · `{spacing.huge}` 48px · `{spacing.section}` 64px。
- 产品卡片之间间距为 `{spacing.md}` 白色栏间距；选项卡片内边距为 `{spacing.xl}`；功能链接带垂直间距为 `{spacing.section}`；页脚间距为 `{spacing.xxl}`，额外增加 `{spacing.md}`。

### 网格与容器
- 首页和分类卡片横跨全宽，减去一个微小的外侧栏间距，位于首屏下方以两列排列；编辑内容和现场卡片以两列和三列形式排列。
- 对比表格为四列；探索和支持卡片在 1200px 容器内呈两栏布局。
- 店铺商品页左侧为大图相册，右侧为 500px 购买栏。

### 空白空间设计哲学
摄影填充卡片；空白区域表现为一致的栏间距和中心标题上方充足的间隙。在店铺内，空白区域将选项分组为卡片和面板，而非分割长段落。

### 响应式策略

#### 断点
| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 宽屏 | ≥ 1200px | 全桌面网格，1200px 店铺容器 |
| 桌面端 | 1024–1199px | 店铺相册和购买栏紧凑 |
| 平板端 | 769–1023px | 导航栏收窄；两栏卡片保持不变 |
| 移动端 | ≤ 768px | 导航栏折叠为菜单；卡片、对比栏以及店铺分栏堆叠为一列 |
| 小屏 | ≤ 456px | 字体和卡片高度紧凑 |

#### 触摸目标
店铺操作按钮（`button-store-buy`、`button-store-cart`）和 `button-outline-lg` 高度为 48px；`button-primary` 和 `button-outline` 高度为 40px；导航胶囊按钮高度为 32px，并依赖充足的横向内边距。FAQ 行高约为 49px。

#### 压缩策略
- 导航栏折叠为菜单；店铺胶囊按钮保持可见。
- 两栏商品卡片和字段卡片堆叠为一列；对比表格变为水平滚动的列。
- 商店画廊堆叠在购买列之上；固定定位的 `purchase-bar` 保证价格和两个操作按钮始终可触达。

#### 图片行为
首屏图片为全屏轮播，标题位于左下方；板块渲染为居中放置的柔和灰底工作室剪影；专题卡片采用裁剪后的横版摄影。图片在板块滚动进入视图时懒加载。

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 平面 | 无阴影 | 板块、卡片、条带、页脚 |
| 虚线 | 1px 边框（`{colors.card-border}`、`{colors.divider}`、墨色胶囊按钮） | 选项卡片、常见问题行、虚线按钮 |
| 选中 | 2px `{colors.store-blue}` 轨道 | 选中店铺选项 |
| 浮动 | 软阴影，0 8px 16px 位于 10% 黑色 | 浮动圆形按钮（支持、返回顶部），固定购买栏 |

层级使用较少。网站通过摄影和纯灰色条带营造深度，仅对真正浮于内容之上的元素保留阴影。

### 装饰性深度
深度来源于产品渲染本身：柔和照明的工作室照片，带有柔和的地面阴影在灰度渐变上，以及强烈的深色首屏背景。店铺特色板块在产品渲染和生活方式摄影后方使用纯黑（`{colors.media-black}`）。

## 形状与圆角

> **中文导读**　对照同尺寸矩形的转角。圆角表节选为 `none`（0px）、`xs`（4px）、`sm`（8px）、`xl`（60px）。

| 圆角键 | 原值 |
|---|---|
| `none` | `0px` |
| `xs` | `4px` |
| `sm` | `8px` |
| `xl` | `60px` |
| `xxl` | `64px` |
| `pill` | `100px` |
| `full` | `9999px` |

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 图片板块、卡片、媒体板块、条带 |
| `{rounded.xs}` | 4px | 大疆护航标签 |
| `{rounded.sm}` | 8px | 首屏主视觉的选项卡片、权益面板、选项对比 |
| `{rounded.xl}` | 60px | 产品卡片的“立即购买”/“了解更多”胶囊按钮 |
| `{rounded.xxl}` | 64px | 首屏幽灵胶囊按钮 |
| `{rounded.pill}` | 100px | 区域胶囊按钮、媒体切换、下载应用 |
| `{rounded.full}` | 9999px | 店铺胶囊按钮、店铺CTA、大轮廓胶囊按钮、深色胶囊按钮 |

浮动支持和返回顶部按钮均为完美圆形。橙色选项徽章仅圆角其左下角（8px），邮箱字段仅在其与方形提交按钮相接处圆角左端（4px）。

### 摄影几何
产品图块为方形角，首页接近 1:1；分类卡片为灰色背景上的相似大正方形。字段与编辑卡片采用横幅裁剪。店铺相册使用大横幅框架搭配缩略图条；“在盒”图块为方形。

## 组件与状态

> **中文导读**　以 `announcement-bar` 为例，先看默认状态与尺寸，再查背景、前景及交互反馈。相关实例“设置延时摄影”使用本地教学数据。

| 组件 | 参数及引用 |
|---|---|
| `announcement-bar` | `背景色 {colors.announce} · 文字色 {colors.ink} · 排版 {typography.ui} · 圆角 {rounded.none}` |
| `nav-bar-overlay` | `文字色 {colors.on-primary} · 排版 {typography.nav} · 圆角 {rounded.none} · 高度 64px` |
| `nav-bar` | `背景色 {colors.canvas} · 文字色 {colors.nav-ink} · 排版 {typography.nav} · 圆角 {rounded.none} · 高度 64px` |
| `button-store-pill` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.nav} · 圆角 {rounded.full} · 内边距 8px 16px 8px 34px · 高度 32px` |
| `region-pill` | `背景色 {colors.fog} · 文字色 {colors.ink} · 排版 {typography.nav} · 圆角 {rounded.pill} · 内边距 0px 12px · 高度 32px` |
| `button-hero-ghost` | `文字色 {colors.on-primary} · 边框色 {colors.on-primary} · 排版 {typography.ui} · 圆角 {rounded.xxl} · 内边距 5px 16px · 高度 32px` |
| `button-primary` | `背景色 {colors.primary} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.xl} · 内边距 0px 16px · 高度 40px` |
| `button-outline` | `文字色 {colors.ink} · 边框色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.xl} · 内边距 0px 15px · 高度 40px` |
| `button-outline-lg` | `文字色 {colors.ink} · 边框色 {colors.ink} · 排版 {typography.button} · 圆角 {rounded.full} · 内边距 14px 16px · 高度 48px` |
| `button-store-buy` | `背景色 {colors.store-blue} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.full} · 内边距 14px 32px · 高度 48px` |
| `button-store-cart` | `背景色 {colors.store-blue-tint} · 文字色 {colors.store-blue} · 排版 {typography.button} · 圆角 {rounded.full} · 内边距 14px 32px · 高度 48px` |
| `button-dark-pill` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.ui} · 圆角 {rounded.full} · 内边距 6px 12px · 高度 32px` |
| `button-download-app` | `背景色 {colors.footer-pill} · 文字色 {colors.on-primary} · 排版 {typography.button} · 圆角 {rounded.pill} · 内边距 10px 16px · 高度 40px` |
| `compare-options-button` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.ui} · 圆角 {rounded.sm} · 内边距 24px` |
| `text-link` | `文字色 {colors.primary} · 排版 {typography.ui}` |
| `text-link-store` | `文字色 {colors.store-blue} · 排版 {typography.ui}` |
| `card-text-link` | `文字色 {colors.link-blue} · 排版 {typography.body}` |
| `product-tile` | `背景色 {colors.fog} · 文字色 {colors.ink} · 排版 {typography.body} · 圆角 {rounded.none}` |
| `tile-eyebrow` | `文字色 {colors.ink-tertiary} · 排版 {typography.ui}` |
| `tier-eyebrow` | `文字色 {colors.tier-orange} · 排版 {typography.caption}` |
| `product-card` | `背景色 {colors.fog} · 文字色 {colors.ink} · 排版 {typography.display} · 圆角 {rounded.none}` |
| `category-strip` | `背景色 {colors.announce} · 文字色 {colors.ink} · 排版 {typography.caption} · 圆角 {rounded.none} · 高度 124px` |
| `comparison-tabs` | `文字色 {colors.ink-secondary} · 边框色 {colors.hairline} · 排版 {typography.ui} · 内边距 14px 0px` |
| `comparison-tab-active` | `文字色 {colors.ink} · 边框色 {colors.ink} · 排版 {typography.ui}` |
| `spec-column` | `文字色 {colors.ink} · 排版 {typography.spec-value}` |
| `spec-caption` | `文字色 {colors.steel} · 排版 {typography.ui}` |
| `explore-card` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.title-md} · 圆角 {rounded.none}` |
| `field-card` | `文字色 {colors.on-primary} · 排版 {typography.card-title-lg} · 圆角 {rounded.none}` |
| `news-card` | `文字色 {colors.ink} · 排版 {typography.news-title} · 圆角 {rounded.none}` |
| `feature-link-band` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.feature-title} · 内边距 64px 0px` |
| `store-nav` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 排版 {typography.ui} · 圆角 {rounded.none}` |
| `care-tag` | `背景色 {colors.store-blue} · 文字色 {colors.on-primary} · 排版 {typography.micro} · 圆角 {rounded.xs} · 内边距 0px 4px` |
| `benefits-panel` | `背景色 {colors.panel} · 文字色 {colors.graphite} · 排版 {typography.ui} · 圆角 {rounded.sm} · 内边距 16px` |
| `option-card` | `背景色 {colors.canvas} · 文字色 {colors.store-ink} · 边框色 {colors.card-border} · 排版 {typography.option-title} · 圆角 {rounded.sm} · 内边距 24px` |
| `option-card-active` | `背景色 {colors.canvas} · 文字色 {colors.store-ink} · 边框色 {colors.store-blue} · 排版 {typography.option-title} · 圆角 {rounded.sm} · 内边距 23px` |
| `option-card-disabled` | `文字色 {colors.store-ink} · 边框色 {colors.dashed-border} · 排版 {typography.option-title} · 圆角 {rounded.sm} · 内边距 24px` |
| `option-badge` | `背景色 {colors.badge-orange} · 文字色 {colors.on-primary} · 排版 {typography.badge} · 内边距 2px 8px` |
| `media-toggle` | `文字色 {colors.ink} · 排版 {typography.ui} · 圆角 {rounded.pill} · 内边距 8px 16px · 高度 32px` |
| `media-toggle-active` | `背景色 {colors.ink} · 文字色 {colors.on-primary} · 排版 {typography.ui} · 圆角 {rounded.pill} · 内边距 8px 16px · 高度 32px` |
| `quantity-stepper` | `文字色 {colors.store-ink} · 边框色 {colors.control-border} · 排版 {typography.ui}` |
| `purchase-bar` | `背景色 {colors.canvas} · 文字色 {colors.ink} · 边框色 {colors.divider} · 排版 {typography.price} · 内边距 16px 0px` |
| `region-banner` | `背景色 {colors.canvas} · 文字色 {colors.graphite} · 排版 {typography.ui} · 内边距 20px 12px` |
| `media-tile` | `背景色 {colors.media-black} · 文字色 {colors.on-primary} · 圆角 {rounded.none}` |
| `in-box-tile` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 排版 {typography.ui} · 圆角 {rounded.none}` |
| `faq-row` | `文字色 {colors.ink} · 边框色 {colors.divider} · 排版 {typography.faq}` |
| `footnote-panel` | `背景色 {colors.canvas-soft} · 文字色 {colors.ink-secondary} · 排版 {typography.caption} · 圆角 {rounded.none}` |
| `floating-circle-button` | `背景色 {colors.canvas} · 文字色 {colors.ink} · size 40px` |
| `newsletter-input` | `文字色 {colors.on-primary} · 边框色 {colors.slate} · 排版 {typography.ui} · 内边距 4px 0px 4px 12px · 高度 32px` |
| `footer` | `背景色 {colors.footer} · 文字色 {colors.footer-link} · 边框色 {colors.footer-divider} · 排版 {typography.footer-heading} · 内边距 32px 16px` |
| `footer-store` | `背景色 {colors.canvas-soft} · 文字色 {colors.slate} · 排版 {typography.caption}` |
| `ex-pricing-tier` | `description Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface. · 背景色 {colors.canvas-soft} · 文字色 {colors.ink} · 边框色 {colors.card-border} · 圆角 {rounded.sm} · 内边距 {spacing.xl}` |
| `ex-pricing-tier-featured` | `description Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode). · 背景色 {colors.ink} · 文字色 {colors.on-primary} · 圆角 {rounded.sm} · 内边距 {spacing.xl}` |
| `ex-product-selector` | `description Color/size picker chrome — fashion / DTC variant selector. · 背景色 {colors.canvas-soft} · 圆角 {rounded.sm} · 内边距 {spacing.md}` |
| `ex-cart-drawer` | `description Shopping cart drawer — DTC / fashion brand actual cart chrome. · 背景色 {colors.canvas} · 圆角 {rounded.sm} · 内边距 {spacing.md} · item-divider {colors.divider}` |
| `ex-app-shell-row` | `description Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator. · 背景色 {colors.canvas} · activeIndicator {colors.primary} · 圆角 {rounded.sm} · 内边距 {spacing.sm} {spacing.md}` |
| `ex-data-table-cell` | `description Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm. · headerBackground {colors.canvas-soft} · 表头排版 {typography.caption} · 正文排版 {typography.body} · cellPadding {spacing.sm} {spacing.md} · rowBorder {colors.divider}` |
| `ex-auth-form-card` | `description Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside. · 背景色 {colors.canvas-soft} · 圆角 {rounded.sm} · 内边距 {spacing.xl}` |
| `ex-modal-card` | `description Modal dialog surface — same chrome as feature-card with elevated shadow. · 背景色 {colors.canvas} · 圆角 {rounded.sm} · 内边距 {spacing.xl}` |
| `ex-empty-state-card` | `description Empty-state illustration frame. · 背景色 {colors.canvas-soft} · 圆角 {rounded.sm} · 内边距 {spacing.huge} · 图注排版 {typography.body}` |
| `ex-toast` | `description Toast notification surface — feature-card shape + medium shadow. · 背景色 {colors.canvas} · 圆角 {rounded.sm} · 内边距 {spacing.sm} {spacing.md} · 排版 {typography.body}` |

> **未记录悬停状态。** 下列每个组件仅记录其静止状态。

### 导航

**`announcement-bar`** — 导航上方的细条
- 背景 `{colors.announce}`，文字 `{colors.ink}`，字体 `{typography.ui}`，一个 `text-link`（“立即购物 ›”）和一个关闭图标。

**`nav-bar-overlay`** — 首页导航覆盖在首屏图片上
- 透明，白色 `{typography.nav}` 标签，高 64px；logo 在左，分类链接，然后是搜索、账户，`region-pill` 和 `button-store-pill` 在右。

**`nav-bar`** — 首页内部页面的白色导航栏
- 背景 `{colors.canvas}`，标签使用 `{colors.nav-ink}` `{typography.nav}` 字体，高度 64px。

**`button-store-pill`** — 导航栏中的蓝色“商店”按钮
- 背景 `{colors.primary}`，文字 `{colors.on-primary}` 使用 `{typography.nav}` 字体，高度 `{rounded.full}`，内边距 8px 16px 8px 34px（留出购物袋图标空间），高度 32px。

**`region-pill`** — “其他地区”选择器
- 背景 `{colors.fog}`，文字 `{colors.ink}` 使用 `{typography.nav}` 字体，高度 `{rounded.pill}`，内边距 0 `{spacing.sm}`，高度 32px，带有地球图标。

**`store-nav`** — 商店头部区域
- 背景 `{colors.canvas}`，`{typography.ui}` 类别链接带有 2px 指示器，"服务" 旁边有 `care-tag`，以及搜索、购物车和账户图标。

**`category-strip`** — 类别页导航下方的图标行
- 背景 `{colors.announce}`，高度 124px，产品图标位于 `{typography.caption}` 标签之上。

### 按钮

**`button-primary`** — 较大的蓝色胶囊按钮（“立即购买”、激活模型选择器、“在哪里购买”）
- 背景 `{colors.primary}`，文字 `{colors.on-primary}` 使用 `{typography.button}` 字体，高度 `{rounded.xl}`，内边距 0 `{spacing.md}`，高度 40px。

**`button-outline`** — 边框胶囊按钮（“了解更多”，非激活模型选择器）
- 透明背景，1px `{colors.ink}` 边框，文字 `{colors.ink}` 使用 `{typography.button}` 字体，高度 `{rounded.xl}`，内边距 0 15px，高度 40px。

**`button-outline-lg`** — 更大的边框胶囊按钮（“对比 DJI 相机无人机 ›”）
- 1px `{colors.ink}` 边框，`{typography.button}`，`{rounded.full}`，内边距 14px `{spacing.md}`，高度 48px。

**`button-hero-ghost`** — 白色胶囊形图标覆盖首屏摄影画面（“了解更多 ›”，“立即购买 ›”）
- 透明，1px `{colors.on-primary}` 边框和文字，`{typography.ui}`，`{rounded.xxl}`，内边距 5px `{spacing.md}`，高 32px。

**`button-store-buy`** — 店铺“立即购买”
- 背景 `{colors.store-blue}`，文字 `{colors.on-primary}` 使用 `{typography.button}`，`{rounded.full}`，内边距 14px `{spacing.xxl}`，高 48px。

**`button-store-cart`** — 店铺“加入购物车”
- 背景 `{colors.store-blue-tint}`，文字 `{colors.store-blue}`，形状与 `button-store-buy` 相同。这对元素始终并排显示，购物车在前。

**`button-dark-pill`** — 紧凑型深色胶囊（“立即切换”）
- 背景 `{colors.ink}`，文字 `{colors.on-primary}` 使用 `{typography.ui}`，`{rounded.full}`，内边距 6px `{spacing.sm}`，高 32px。

**`button-download-app`** — 页脚胶囊（“下载应用”）
- 背景 `{colors.footer-pill}`，文字 `{colors.on-primary}` 使用 `{typography.button}`，`{rounded.pill}`，内边距 10px `{spacing.md}`，高 40px。

**`compare-options-button`** — 全宽店铺面板按钮（“对比选项”）
- 背景 `{colors.canvas-soft}`，文字 `{colors.ink}` 使用 `{typography.ui}`，`{rounded.sm}`，内边距 `{spacing.xl}`，右侧带有蓝色圆形箭头。

**`text-link`**，**`text-link-store`**，**`card-text-link`** — 行内链接
- `{colors.primary}` 在品牌官网，`{colors.store-blue}` 在店铺，`{colors.link-blue}` “了解更多 ›” 出现在产品和探索卡片上；所有链接后均跟随一个小型箭头。

### 卡片与容器

**`product-tile`** — 首页和分类图片卡片
- `{colors.fog}` 色调的摄影渲染，尺寸为 `{rounded.none}`，由 `{spacing.md}` 白色栏间距分隔。中央位置为 `tile-eyebrow`，品牌标志产品名称，短标语，以及两个文本链接或胶囊图标位于渲染上方。

**`tile-eyebrow`** — 主视觉卡片（“新手友好型无人机相机”）
- `{colors.ink-tertiary}` 在 `{typography.ui}` 中。

**`tier-eyebrow`** — 产品排名标签（“旗舰款”，“三摄旗舰无人机相机”）
- `{colors.tier-orange}` 在 `{typography.caption}` 中。

**`product-card`** — 类别页产品卡片
- `{colors.fog}` 背景，方形圆角，`tier-eyebrow` 位于品牌名称上方，配以标语，然后在渲染图下方并列显示 `button-primary` 与 `button-outline`。

**`comparison-tabs`** + **`comparison-tab-active`** — 表格切换器（“空中影像”，“沉浸式飞行”）
- 未激活的标签使用 `{colors.ink-secondary}`，激活标签使用 `{colors.ink}` 并带有墨色下划线，位于 1px `{colors.hairline}` 字距的 `{typography.ui}` 上。

**`spec-column`** + **`spec-caption`** — 对比列
- 产品渲染图，`tier-eyebrow`，型号名称在 `{typography.product-name}` 中，一个 `button-primary` “购买渠道” 和一个 `card-text-link`，随后是堆叠的规格行：图标，值在 `{typography.spec-value}`，说明文字在 `{colors.steel}`。

**`explore-card`** — 白色卡片置于 `{colors.fog}` 条带上
- 背景 `{colors.canvas}`，方形圆角，顶部放置照片，居中标题在 `{typography.title-md}`，一行描述和一个 `card-text-link`。

**`field-card`** — 带叠加标题的照片卡片（“视频制作”，“企业级”）
- 全景照片，白色标题在 `{typography.card-title-lg}`，副标题和“了解更多 ›”为白色，方形圆角。

**`news-card`** — 新闻稿照片卡片
- 浅色照片，带有 `tile-eyebrow`，标题在 `{typography.news-title}`，配以文本链接，方形圆角。

**`feature-link-band`** — “哪里购买 / 支持 / 安全飞行”条带
- 背景 `{colors.canvas-soft}`，垂直内边距 `{spacing.section}`，三个居中的轮廓图标，标题使用 `{typography.feature-title}` 字体，配一个链接。

**`media-tile`** — 店铺功能卡片
- 背景 `{colors.media-black}`，白色标题和段落置于产品渲染图或生活方式摄影之上，方形圆角，以混合的一列和两列排列。

**`in-box-tile`** — “盒内物品”项
- 背景 `{colors.canvas-soft}`，方形产品剪裁图，名称下方使用 `{typography.ui}` 字体，配一个“× 1”数量。

**`footnote-panel`** — 编号规格脚注
- 背景 `{colors.canvas-soft}`，`{typography.caption}` 使用 `{colors.ink-secondary}` 字体。

### 店铺购买组件

**`benefits-panel`** — 配在标题旁的物流与功能摘要
- 背景 `{colors.panel}`，文本 `{colors.graphite}` 使用 `{typography.ui}` 字体，内边距 `{spacing.md}`，`{rounded.sm}` 容器，带箭头的图标列表。

**`option-card`** + **`option-card-active`** + **`option-card-disabled`** — 可选择的产品选项
- 背景 `{colors.canvas}`，`{rounded.sm}`，标题使用 `{typography.option-title}` `{colors.store-ink}`，位于产品缩略图旁，价格在下方。默认带有 1px `{colors.card-border}` 边框和 `{spacing.xl}` 内边距；选中状态带有 2px `{colors.store-blue}` 环形边框和 23px 内边距；不可用状态带有 1px 虚线 `{colors.dashed-border}` 边框，以及红色“缺货”文字使用 `{colors.error}` 字体。

**`option-badge`** — 高亮选项上的角落徽章
- 背景 `{colors.badge-orange}`，白色 `{typography.badge}`，内边距 2px `{spacing.xs}`，仅在左下角圆角（8px），固定在卡片右上角。

**`care-tag`** — 店铺导航栏中的小型“DJI Care”标签
- 背景 `{colors.store-blue}`，白色 `{typography.micro}`，`{rounded.xs}`，内边距 0 `{spacing.xxs}`。

**`media-toggle`** + **`media-toggle-active`** — 图库切换（“照片” / “介绍”）
- `{rounded.pill}`，内边距 `{spacing.xs}` 为 `{spacing.md}`，高度 32px；激活时填充 `{colors.ink}` 并带有白色标签，未激活时为普通文本。

**`quantity-stepper`** — 配件数量控制
- 减号、数值和加号单元格以 `{colors.control-border}`、`{typography.ui}` 为边框。

**`purchase-bar`** — 带有配送、价格和CTA的固定栏
- 背景 `{colors.canvas}`，1px `{colors.divider}` 线条，柔和阴影，垂直内边距 `{spacing.md}`；左侧为配送选择器，价格以 `{typography.price}` 显示，然后是 `button-store-cart` + `button-store-buy` 在右侧。

**`region-banner`** — 店铺顶部的区域建议栏
- 背景 `{colors.canvas}`，文字 `{colors.graphite}` 以 `{typography.ui}` 显示，内边距 `{spacing.lg}` 为 `{spacing.sm}`，左侧为关闭图标，右侧为一个 `button-dark-pill`。

**`faq-row`** — 常见问题（FAQ）问题行
- 问题以 `{typography.faq}` `{colors.ink}` 显示，右侧为箭头，下方有 1px `{colors.divider}` 线条。

### 输入与表单

**`newsletter-input`** — 深色页脚中的邮箱输入框
- 透明，白色 `{typography.ui}` 文字，1px `{colors.slate}` 边框，仅左侧圆角 (4px)，内边距 4px 0 4px `{spacing.sm}`，高度 32px，与一个方形灰色提交按钮相连。

### 标志性组件

**`floating-circle-button`** — 浮动支持和返回顶部按钮
- 40px 圆形，以 `{colors.canvas}` 为背景，带有墨色图标和柔和浮动阴影，固定在右侧边缘。

### 页脚

**`footer`** — 品牌官网页脚
- 背景 `{colors.footer}`，内边距 `{spacing.xxl}` × `{spacing.md}`。顶部“仅限 DJI 商城应用”一行使用 `button-download-app`，下方是 `{colors.footer-divider}` 分隔线。接着排列六列链接，白色标题用 `{typography.footer-heading}`，链接用 `{colors.footer-link}`，另有订阅框、社交图标和法律信息栏。

**`footer-store`** — 商店页脚
- 背景 `{colors.canvas-soft}`，标题颜色为 `{colors.graphite}`，链接颜色为 `{colors.slate}` `{typography.caption}`，订阅输入框以 `{colors.input-border}` 为描边，包含一条法律条款行。

### 示例（示意性）

> 演示性界面示例。每个 `ex-*` 项仅由上述品牌原生组件构成（商店 `option-card` 形状、`button-primary` / `button-store-buy` 胶囊形、`canvas` / `canvas-soft` 界面底色以及 Open Sans 字体角色），因此相同的十个示例界面在 DJI 的配色、圆角和间距下保持一致。

**`ex-pricing-tier`** — 默认定价层级卡片。复用功能卡片的边框样式，搭配品牌 canvas-soft 界面底色。
- 属性：`backgroundColor`, `textColor`, `borderColor`, `rounded`, `padding`

**`ex-pricing-tier-featured`** — 精选/突出层级 —— 极性反转的界面（浅色模式下为深色填充+浅色文字，深色模式下为浅色填充+深色文字）。
- 属性：`backgroundColor`, `textColor`, `rounded`, `padding`

**`ex-product-selector`** — 颜色/尺寸选择器外壳 — 时尚/直接面向消费者（DTC）变体选择器。
- 属性：`backgroundColor`, `rounded`, `padding`

**`ex-cart-drawer`** — 购物车抽屉 — DTC/时尚品牌实际购物车外壳。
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

> **中文导读**　应用到器材商城时，保持“亮白影棚设备展陈”的视觉层次。用于后台工单前，先复核信息密度与主操作的可见性。

### 做
- 让产品摄影填充正方形，各单元格之间以 gutter 分隔；保持文字居中于渲染区域上方。
- 所有主要操作均使用 `{colors.primary}`（品牌官网）或 `{colors.store-blue}`（商店）样式，始终以胶囊形呈现。
- 二级操作搭配一个实心蓝色胶囊与一个 1px `{colors.ink}` 轮廓胶囊。
- 在深色首屏摄影背景上使用白色 `button-hero-ghost` 胶囊。
- 所有文本使用 Open Sans 字体，轻微负字距，采用墨量透明度阶梯（`{colors.ink}`、`{colors.ink-secondary}`、`{colors.ink-tertiary}`）体现层级。
- 用一个小型 `tier-eyebrow` 标注产品排名，颜色为 `{colors.tier-orange}`。
- 在店铺中，将选项分组为 `{rounded.sm}` 个选项卡片，并通过一个 2px `{colors.store-blue}` 形环展示选择状态。
- 在品牌官网关闭页面时使用 `{colors.footer}` 底部导航，在店铺中使用 `{colors.canvas-soft}`。

### 不做
- 不对照片卡片、卡片或媒体卡片做圆角处理；仅胶囊形、选项卡片和小标签有圆角。
- 同一界面底色中不要使用超过一种蓝色；官网和店铺各自拥有独立的蓝色。
- 不要在按钮或大面积填充中使用橙色；橙色仅用于小排名标签和选项徽章。
- 不要使用纯黑色文本；使用 `{colors.ink}`。
- 不要在卡片或图块上添加阴影；仅保留浮动按钮和固定购买栏的阴影。
- 不要将标题字重设置得比 600 更重，也不允许正向调整字距。

## 设计词元原值

```yaml
---
version: alpha
name: DJI Analysis
description: An analysis of DJI's design language — a product-photography showroom for drones and cameras, where full-bleed studio renders sit in square, gutter-separated tiles on a white canvas, every action is a rounded pill in a single engineering blue, type is a tightly tracked Open Sans set in near-black ink at stepped opacities, small orange tier labels mark product rank, and the store layers 8px option cards, a sticky purchase bar and pale grey panels on top of the same restrained system before closing on a charcoal footer.

colors:
  primary: "#0070d5"          # DJI Blue — Store pill, Buy Now pills, active selector, announcement link
  store-blue: "#0060ef"       # store Buy Now, Add to Cart label, selected option border, store links
  store-blue-tint: "#deeafd"  # Add to Cart pill fill (store blue at 13% on white)
  on-primary: "#ffffff"       # labels on blue and dark pills, hero text over photography
  link-blue: "#1890ff"        # "Learn More ›" / "Buy Now ›" text links on product cards
  tier-orange: "#be4e04"      # product tier eyebrows ("Flagship", "Advanced")
  badge-orange: "#fa8c16"     # option corner badge
  error: "#f5222d"            # "Out of Stock"
  canvas: "#ffffff"           # page canvas, cards, nav, purchase bar
  canvas-soft: "#f7f9fa"      # feature-link band, store panels, In the Box tiles, store footer
  panel: "#f6f8f9"            # product benefits panel
  fog: "#f5f5f5"              # Explore More band, product-card backdrop, region pill
  announce: "#fafafa"         # announcement bar, category icon strip
  media-black: "#000000"      # store feature media tiles
  footer: "#272727"           # brand-site footer
  footer-pill: "#383838"      # Download App pill on the footer
  footer-divider: "#414141"   # footer rules
  ink: "#262626"              # headings and body (black at 85%)
  ink-secondary: "#595959"    # secondary text, inactive tabs (black at 65%)
  ink-tertiary: "#8c8c8c"     # tile eyebrows (black at 45%)
  store-ink: "#333333"        # store product and option titles
  graphite: "#3b3e40"         # store body copy and section headings
  nav-ink: "#303233"          # nav labels on white
  slate: "#6c7073"            # store footer links, input text, footer field border
  steel: "#9fa3a6"            # spec captions
  footer-link: "#b3b3b3"      # brand footer links (white at 65%)
  hairline: "#f0f0f0"         # tab track rule
  divider: "#e8e8e8"          # FAQ rows, purchase-bar rule
  card-border: "#d9d9d9"      # option card border
  dashed-border: "#dddddd"    # unavailable option card (dashed)
  input-border: "#d4d7d9"     # store email field
  control-border: "#cccccc"   # quantity stepper, checkbox

typography:
  display-xl:
    fontFamily: Open Sans
    fontSize: 48px
    fontWeight: 600
    lineHeight: 1.08
    letterSpacing: -1.44px
  display:
    fontFamily: Open Sans
    fontSize: 40px
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: -1.2px
  spec-value:
    fontFamily: Open Sans
    fontSize: 40px
    fontWeight: 400
    lineHeight: 1.2
    letterSpacing: -1.2px
  heading:
    fontFamily: Open Sans
    fontSize: 32px
    fontWeight: 600
    lineHeight: 1.125
    letterSpacing: -0.96px
  card-title-lg:
    fontFamily: Open Sans
    fontSize: 32px
    fontWeight: 500
    lineHeight: 1.125
    letterSpacing: 0
  news-title:
    fontFamily: Open Sans
    fontSize: 28px
    fontWeight: 600
    lineHeight: 1.14
    letterSpacing: 0
  title-md:
    fontFamily: Open Sans
    fontSize: 24px
    fontWeight: 600
    lineHeight: 1.17
    letterSpacing: -0.72px
  product-name:
    fontFamily: Open Sans
    fontSize: 24px
    fontWeight: 400
    lineHeight: 1.17
    letterSpacing: -0.72px
  price:
    fontFamily: Open Sans
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: -0.4px
  subhead:
    fontFamily: Open Sans
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: -0.6px
  feature-title:
    fontFamily: Open Sans
    fontSize: 20px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  option-title:
    fontFamily: Open Sans
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.33
    letterSpacing: -0.36px
  body:
    fontFamily: Open Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: -0.32px
  button:
    fontFamily: Open Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.25
    letterSpacing: -0.32px
  faq:
    fontFamily: Open Sans
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.5
    letterSpacing: -0.32px
  ui:
    fontFamily: Open Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
    letterSpacing: -0.28px
  nav:
    fontFamily: Open Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.0
    letterSpacing: -0.28px
  caption:
    fontFamily: Open Sans
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.33
    letterSpacing: -0.24px
  badge:
    fontFamily: Open Sans
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.33
    letterSpacing: -0.24px
  footer-heading:
    fontFamily: Open Sans
    fontSize: 12px
    fontWeight: 500
    lineHeight: 2.0
    letterSpacing: 0
  micro:
    fontFamily: Open Sans
    fontSize: 10px
    fontWeight: 600
    lineHeight: 1.8
    letterSpacing: -0.2px

rounded:
  none: 0px
  xs: 4px
  sm: 8px
  xl: 60px
  xxl: 64px
  pill: 100px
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
  huge: 48px
  section: 64px

components:
  announcement-bar:
    backgroundColor: "{colors.announce}"
    textColor: "{colors.ink}"
    typography: "{typography.ui}"
    rounded: "{rounded.none}"
  nav-bar-overlay:
    textColor: "{colors.on-primary}"
    typography: "{typography.nav}"
    rounded: "{rounded.none}"
    height: 64px
  nav-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.nav-ink}"
    typography: "{typography.nav}"
    rounded: "{rounded.none}"
    height: 64px
  button-store-pill:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.nav}"
    rounded: "{rounded.full}"
    padding: "8px 16px 8px 34px"
    height: 32px
  region-pill:
    backgroundColor: "{colors.fog}"
    textColor: "{colors.ink}"
    typography: "{typography.nav}"
    rounded: "{rounded.pill}"
    padding: "0px 12px"
    height: 32px
  button-hero-ghost:
    textColor: "{colors.on-primary}"
    borderColor: "{colors.on-primary}"
    typography: "{typography.ui}"
    rounded: "{rounded.xxl}"
    padding: "5px 16px"
    height: 32px
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.xl}"
    padding: "0px 16px"
    height: 40px
  button-outline:
    textColor: "{colors.ink}"
    borderColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.xl}"
    padding: "0px 15px"
    height: 40px
  button-outline-lg:
    textColor: "{colors.ink}"
    borderColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    padding: "14px 16px"
    height: 48px
  button-store-buy:
    backgroundColor: "{colors.store-blue}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    padding: "14px 32px"
    height: 48px
  button-store-cart:
    backgroundColor: "{colors.store-blue-tint}"
    textColor: "{colors.store-blue}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    padding: "14px 32px"
    height: 48px
  button-dark-pill:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.ui}"
    rounded: "{rounded.full}"
    padding: "6px 12px"
    height: 32px
  button-download-app:
    backgroundColor: "{colors.footer-pill}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: "10px 16px"
    height: 40px
  compare-options-button:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.ui}"
    rounded: "{rounded.sm}"
    padding: "24px"
  text-link:
    textColor: "{colors.primary}"
    typography: "{typography.ui}"
  text-link-store:
    textColor: "{colors.store-blue}"
    typography: "{typography.ui}"
  card-text-link:
    textColor: "{colors.link-blue}"
    typography: "{typography.body}"
  product-tile:
    backgroundColor: "{colors.fog}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
  tile-eyebrow:
    textColor: "{colors.ink-tertiary}"
    typography: "{typography.ui}"
  tier-eyebrow:
    textColor: "{colors.tier-orange}"
    typography: "{typography.caption}"
  product-card:
    backgroundColor: "{colors.fog}"
    textColor: "{colors.ink}"
    typography: "{typography.display}"
    rounded: "{rounded.none}"
  category-strip:
    backgroundColor: "{colors.announce}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    rounded: "{rounded.none}"
    height: 124px
  comparison-tabs:
    textColor: "{colors.ink-secondary}"
    borderColor: "{colors.hairline}"
    typography: "{typography.ui}"
    padding: "14px 0px"
  comparison-tab-active:
    textColor: "{colors.ink}"
    borderColor: "{colors.ink}"
    typography: "{typography.ui}"
  spec-column:
    textColor: "{colors.ink}"
    typography: "{typography.spec-value}"
  spec-caption:
    textColor: "{colors.steel}"
    typography: "{typography.ui}"
  explore-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.title-md}"
    rounded: "{rounded.none}"
  field-card:
    textColor: "{colors.on-primary}"
    typography: "{typography.card-title-lg}"
    rounded: "{rounded.none}"
  news-card:
    textColor: "{colors.ink}"
    typography: "{typography.news-title}"
    rounded: "{rounded.none}"
  feature-link-band:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.feature-title}"
    padding: "64px 0px"
  store-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.ui}"
    rounded: "{rounded.none}"
  care-tag:
    backgroundColor: "{colors.store-blue}"
    textColor: "{colors.on-primary}"
    typography: "{typography.micro}"
    rounded: "{rounded.xs}"
    padding: "0px 4px"
  benefits-panel:
    backgroundColor: "{colors.panel}"
    textColor: "{colors.graphite}"
    typography: "{typography.ui}"
    rounded: "{rounded.sm}"
    padding: "16px"
  option-card:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.store-ink}"
    borderColor: "{colors.card-border}"
    typography: "{typography.option-title}"
    rounded: "{rounded.sm}"
    padding: "24px"
  option-card-active:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.store-ink}"
    borderColor: "{colors.store-blue}"
    typography: "{typography.option-title}"
    rounded: "{rounded.sm}"
    padding: "23px"
  option-card-disabled:
    textColor: "{colors.store-ink}"
    borderColor: "{colors.dashed-border}"
    typography: "{typography.option-title}"
    rounded: "{rounded.sm}"
    padding: "24px"
  option-badge:
    backgroundColor: "{colors.badge-orange}"
    textColor: "{colors.on-primary}"
    typography: "{typography.badge}"
    padding: "2px 8px"
  media-toggle:
    textColor: "{colors.ink}"
    typography: "{typography.ui}"
    rounded: "{rounded.pill}"
    padding: "8px 16px"
    height: 32px
  media-toggle-active:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    typography: "{typography.ui}"
    rounded: "{rounded.pill}"
    padding: "8px 16px"
    height: 32px
  quantity-stepper:
    textColor: "{colors.store-ink}"
    borderColor: "{colors.control-border}"
    typography: "{typography.ui}"
  purchase-bar:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.divider}"
    typography: "{typography.price}"
    padding: "16px 0px"
  region-banner:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.graphite}"
    typography: "{typography.ui}"
    padding: "20px 12px"
  media-tile:
    backgroundColor: "{colors.media-black}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.none}"
  in-box-tile:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.ui}"
    rounded: "{rounded.none}"
  faq-row:
    textColor: "{colors.ink}"
    borderColor: "{colors.divider}"
    typography: "{typography.faq}"
  footnote-panel:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink-secondary}"
    typography: "{typography.caption}"
    rounded: "{rounded.none}"
  floating-circle-button:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    size: 40px
  newsletter-input:
    textColor: "{colors.on-primary}"
    borderColor: "{colors.slate}"
    typography: "{typography.ui}"
    padding: "4px 0px 4px 12px"
    height: 32px
  footer:
    backgroundColor: "{colors.footer}"
    textColor: "{colors.footer-link}"
    borderColor: "{colors.footer-divider}"
    typography: "{typography.footer-heading}"
    padding: "32px 16px"
  footer-store:
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.slate}"
    typography: "{typography.caption}"

  # ─── Examples (illustrative) — kit-mirror surfaces composed from the primitives above ───
  ex-pricing-tier:
    description: "Default Pricing tier card. Re-uses feature-card chrome with brand canvas-soft surface."
    backgroundColor: "{colors.canvas-soft}"
    textColor: "{colors.ink}"
    borderColor: "{colors.card-border}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xl}"
  ex-pricing-tier-featured:
    description: "Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode)."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xl}"
  ex-product-selector:
    description: "Color/size picker chrome — fashion / DTC variant selector."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md}"
  ex-cart-drawer:
    description: "Shopping cart drawer — DTC / fashion brand actual cart chrome."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md}"
    item-divider: "{colors.divider}"
  ex-app-shell-row:
    description: "Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator."
    backgroundColor: "{colors.canvas}"
    activeIndicator: "{colors.primary}"
    rounded: "{rounded.sm}"
    padding: "{spacing.sm} {spacing.md}"
  ex-data-table-cell:
    description: "Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm."
    headerBackground: "{colors.canvas-soft}"
    headerTypography: "{typography.caption}"
    bodyTypography: "{typography.body}"
    cellPadding: "{spacing.sm} {spacing.md}"
    rowBorder: "{colors.divider}"
  ex-auth-form-card:
    description: "Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xl}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as feature-card with elevated shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xl}"
  ex-empty-state-card:
    description: "Empty-state illustration frame."
    backgroundColor: "{colors.canvas-soft}"
    rounded: "{rounded.sm}"
    padding: "{spacing.huge}"
    captionTypography: "{typography.body}"
  ex-toast:
    description: "Toast notification surface — feature-card shape + medium shadow."
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.sm}"
    padding: "{spacing.sm} {spacing.md}"
    typography: "{typography.body}"

---
```
