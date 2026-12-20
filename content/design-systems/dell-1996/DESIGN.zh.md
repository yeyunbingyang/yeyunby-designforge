# Dell (1996) · 设计规范

以下按英文规范的章节顺序编排。代码、参数引用和单位保留原值。

## 概览

Dell 在 1996 年十二月的首页完整保留了企业网站沿用产品目录的时代特征。当时这家《财富》前 100 强企业已经认为网络*值得投入*，但距离 CSS 普及还有两年，距离“设计系统”成为常用说法还有三年。技术条件决定了视觉选择：用 HTML 表格排版，字体取自浏览器内置字体栈（Arial Black / Helvetica / Times Roman），色块使用 8 位安全色，装饰则靠手工裁切的 GIF 贴图，包括 NEW! 爆炸形标签、圆形读者选择奖章和带斜面的黄色购买标签。页面外框由宽 1 个单元格的黑色 HTML 表格构成。每条产品线占一张横幅卡片：白色标题栏下有清晰的黑线，正文底色从鼠尾草绿、鲑红、桃色、青柠绿、天蓝、钢蓝、长春花蓝和橄榄绿中选取，右缘嵌入带斜面效果的产品照片。

品牌辨识度来自两处。首页左侧的醒目红色操作面板嵌在黑框内，底色为 `{colors.primary}`，配上奶黄色 Times Roman 文字。每页右上角都固定显示鲜红的联系电话 `1-800-213-DELL`。在 1996 年，网站就像一本引导读者致电的产品手册。页脚用一条绿色细线串起查找、首页、在线商店和服务支持四个手绘图标及标签。Times Roman 法律小字上方有一条带下划线的版权链接，采用经典的 Mosaic 蓝色。

**关键特性：**
- 字面页面边框：每页都嵌入一个`{colors.frame-ink}`（黑色）外边框，厚度为~8 px——设计将浏览器窗口视为一张打印的相框
- 采用平实的色块“横幅卡片”，为每个产品系列配以专属目录色（`{colors.tint-sage}` Latitude，`{colors.tint-salmon}` OptiPlex GX，`{colors.tint-periwinkle}` PowerEdge，`{colors.tint-sky}` Dellware等）——无渐变、无阴影、无透明度
- 首屏主视觉标题区块使用 `{typography.display}`（Arial Black 36 / 字重 900）；产品行标题使用 `{typography.heading-2}`（Helvetica Bold 16）；其余内容使用 `{typography.body}` Times Roman 14
- 手工切割的 GIF“贴纸”叠加在布局上：右上角的黄色“BUY a DELL”标签，新产品行上的倾斜“NEW!”爆炸效果，圆形红色PC Magazine读者选择奖章
- `{colors.primary}`（Dell红）仅用于两项：首页CTA面板和右上角电话号码——绝不能用于装饰
- 页脚图标导航，经典蓝色（`{colors.link}` #0000ee）锚点下划线—— unmistakable Netscape 3.x 链接颜色

## 配色

### 品牌与强调色
- **Dell红**（`{colors.primary}` — #e91d2a）：品牌的标志性红色。仅用于首页CTA面板（“在Dell.com，我们将帮助您找到合适的系统…”）、右上角电话号码以及PC Magazine读者选择奖章环。绝不能用于卡片背景填充
- **Dell黄**（`{colors.yellow-sticker}` — #fcc20f）：贴纸黄色——右上Banner中的“BUY a DELL”标签，以及覆盖在新产品行上的倾斜“NEW!”爆炸效果
- **Dell紫**（`{colors.purple-stripe}` — #6a26a4）：位于小写“.com”/“DELL”标志文字下方的强调条——仅出现在“BUY a DELL”贴纸边框内部

### 界面底色
- **Frame Ink** (`{colors.frame-ink}` — #000000): 纯黑色。页面边框、顶部横幅背景、按钮填充，以及所有 1 px 的 ribbon-card 边线。
- **画布** (`{colors.canvas}` — #ffffff): 框架内的纯白色。页面底色、横带卡片标题栏填充、图标标签导航背景。

### 文字
- **墨色** (`{colors.ink}` — #000000): 正文内容、标题、访问前的链接文本。纯黑色；在 1996 中不采用暖调近黑的柔化处理。
- **链接** (`{colors.link}` — #0000ee): 经典的马赛克 / 网景 3.x 默认链接蓝色。带下划线的内联锚点（“版权”、“使用条款”、“来自戴尔获奖服务与支持团队”）。

### 横带卡片色调系列
八种目录色调，每种对应一个产品线——这些是页面的色彩个性：
- **橄榄色** (`{colors.tint-olive}` — #8e8a25): “DIMENSION DESKTOPS” 轮廓块
- **鼠尾草绿** (`{colors.tint-sage}` — #b3bd95): Latitude 笔记本横带主体
- **鲑鱼色** (`{colors.tint-salmon}` — #d77a7a): “OPTIPLEX DESKTOP SYSTEMS” 轮廓 + GX 系列主体
- **桃色** (`{colors.tint-peach}` — #e6915d): Dimension 卡片主体 + OptiPlex G 系列主体
- **青绿色** (`{colors.tint-lime}` — #c0d4a7): OptiPlex G 系列主体
- **天空蓝** (`{colors.tint-sky}` — #9ab6c8): Dellware 横带主体
- **钢色** (`{colors.tint-steel}` — #a5b8c0): Dimension XPS Pro 横带主体
- **薰衣草色** (`{colors.tint-periwinkle}` — #8c9ae0): PowerEdge 横带主体

色调饱和但不鲜艳，位于真正的中性色之下，是 GIF 时代网页安全色量化特征的标志性体现。

## 字体排版

### 字体族

三个系统堆栈家族，无网页字体（网页字体当时尚未出现）：

- **Arial Black**（降级字体：Helvetica，system-ui sans）——仅用于显示标题。那些粗犷的轮廓式标题栏（“DIMENSION DESKTOPS”，“OPTIPLEX DESKTOP SYSTEMS”）采用 Arial Black 字重 900，全大写，正常字距。
- **Helvetica**（降级字体：Arial，system-ui sans）——用于产品行标题、按钮标签、顶部横幅的“BUILD YOUR OWN COMPUTER. ONLINE.”主标题。始终加粗（700），始终全大写。
- **Times New Roman**（降级字体：Times，衬线字体）——正文内容。每段文字、每个副标题、每个内联锚点均使用默认渲染的 Times New Roman。衬线字体立刻为设计定下时代印记——现代网页正文几乎从不使用衬线字体。

### 层级

| 字符 | 尺寸 | 字重 | 行高 | 用途 |
|---|---|---|---|---|
| `{typography.display}` | 36px | 900 | 1.0 | 标题栏（“DIMENSION DESKTOPS”，“OPTIPLEX DESKTOP SYSTEMS”） |
| `{typography.heading-1}` | 24px | 900 | 1.05 | 子页面首屏标题 |
| `{typography.heading-2}` | 16px | 700 | 1.2 | 顶部横幅文案、产品线 H1（“Reliable PC's for High-Performance Computing.”） |
| `{typography.heading-3}` | 14px | 700 | 1.2 |  ribbon-card 标题栏（“OPTIPLEX GX PRO”，“DIMENSION XPS”） |
| `{typography.body}` | 14px | 400 | 1.4 | 默认段落文本， ribbon-card 正文， CTA-panel 文本 |
| `{typography.body-sm}` | 12px | 400 | 1.4 | "该网站最佳浏览版本为 3.0 及以上版本。" |
| `{typography.caption}` | 11px | 400 | 1.35 | 底部版权文本 |
| `{typography.button}` | 12px | 700 | 1.0 | 按钮标签， "NEW!" 贴纸， BUY-a-DELL 贴纸 |
| `{typography.ui-label}` | 12px | 700 | 1.0 | 图标标签导航的全大写标签（"FIND"， "HOME"， "ONLINE STORE"， "SERVICE & SUPPORT"） |

### 排版原则
- UI 使用无衬线字体，正文使用衬线字体 —— 这与现代惯例相反，是中 90s 时期字体设计的明显标志。
- 显示字重极为极端（900 / 黑体），从未更柔和。 "Dimension" / "OptiPlex" 的眉部区块依赖于字体自带的最重字重。
- 无字间距调整 —— 1996 时代的像素字体并不需要这种调整。所有字间距均保持浏览器默认值。
- 显示文本行高紧凑（1.0），正文行高常规（1.4）—— 源自印刷杂志目录的布局传统。

### 关于字体替代方案
三个字体系列在 1996（Windows 95：Arial / Times New Roman；Mac OS 7.5+：Helvetica / Times）上均为操作系统默认字体。品牌没有备用方案，因为无需备用——这些字体始终存在。现代复刻可继续沿用这一完整字体堆栈（Arial Black / Helvetica / Times New Roman）以保持真实性。

## 布局

### 间距系统

- **基础单位**：4 px（含 2 / 6 / 10 中间层级）。1996 页面布局由 HTML 表格单元格内边距（`cellpadding="4"` / `cellspacing="0"`）驱动，而非经过设计的尺度系统。
- **变量**：`{spacing.xxs}` 2px · `{spacing.xs}` 4px · `{spacing.s}` 6px · `{spacing.sm}` 8px · `{spacing.m}` 10px · `{spacing.md}` 12px · `{spacing.lg}` 16px · `{spacing.xl}` 20px · `{spacing.xxl}` 24px · `{spacing.section-sm}` 32px · `{spacing.section}` 40px · `{spacing.section-lg}` 48px。
- **卡片内部间距**：在 ribbon-card 主体上，垂直方向 `{spacing.md}` 12 px，水平方向 `{spacing.lg}` 16 px。
- **节段垂直节奏**：产品 ribbon 堆叠之间间距为 `{spacing.section}` 40 px；眉色区块与其首个 ribbon-card 之间间距为 `{spacing.section-sm}` 32 px。

### 网格与容器
- 固定宽度表格布局，宽度固定为 760 px —— 实际上成为 1996 的行业标准，适用于 800×600 显示屏，并带有较小的滚动条边距。
- 两栏外结构：左侧栏（约 28 %）承载首页图标链接网格及主操作按钮红色面板；右侧栏（约 72 %）承载产品标签堆叠。
- 无现代意义上的网格系统——每个部分都是独立的`<table>`声明，列宽硬编码。

### 空白空间设计哲学
按今天的标准看，版面相当紧凑。目录的信息密度优先于杂志式留白，黑框内的每一处空间都用于插图、色块、标题或正文。设计在每张横幅卡片*内部*调节疏密，用白色标题栏、浅色正文区和嵌入的产品照片留出呼吸空间，无须扩大整页。

### 响应式策略

#### 断点
| 名称 | 宽度 | 关键变更 |
|---|---|---|
| 周期默认 | 800 × 600 | 固定 760 px 布局，专为该时代标准显示器设计 |
| 现代桌面 | 1280+px | 布局居中，两侧留有充足边距——模拟“屏幕中央的杂志版面” |
| 平板 | 768 px | 黑色边框压缩至 4 px；丝带卡片在内部全宽堆叠 |
| 移动端 | 小于 480 px | 黑色边框缩至 2 px；两栏结构坍缩为单栏；左侧栏图标网格堆叠在右侧产品堆叠之上 |

#### 触摸目标
1996 从未考虑过触摸——原始设计仅假设鼠标操作。现代复现版本需将图标-标签导航目标扩展至移动端最小 44 × 44 px，（原 1996 图标尺寸约为 ~24 × 24，下方配 8 px 标签，远低于现代设计规范）。

#### 压缩策略
- 当宽度 ≤ 768 px 时，首页左侧栏的图标链接网格（在线商店 / 服务 / 为何选择戴尔 / 政府 / 全球 / 订单状态 / 公司信息 / 美国职业机会）从 2 × 4 网格压缩为单列堆叠
- 顶部横幅右侧产品图片凹槽变为移动端顶部对齐的全宽图片
- 顶部横幅标语（“自定义你的电脑。在线完成。”）缩小一个字级；电话号码移至“购买戴尔”贴纸下方
- 页脚图标-标签导航在所有宽度下保持 4 个图标以上——图标尺寸足够小，可维持显示

#### 图片行为
产品图片是位图 GIF，手工添加了斜角阴影效果——它们在固定像素宽度下创作（通常为 80–120 px 宽）。右侧边缘凹陷效果通过表格单元格负间距实现。现代复刻应保留斜角阴影效果（这是标志性特征），但使用 SVG drop-shadow 或 CSS `filter: drop-shadow(2px 2px 0 #000)` 在高 DPI 下清晰还原。

## 层次与深度

| 等级 | 处理方式 | 使用场景 |
|---|---|---|
| 0 — 对齐 | 无阴影，无边框 | 正文文字、版权行、页脚区域背景 |
| 1 — 薄边 | `1px solid {colors.frame-ink}` | 丝带卡片外边缘、表格单元格分隔线 |
| 2 — 框线 | `8px solid {colors.frame-ink}` | 整个视口周围的页面边框 |
| 3 — 斜面 | GIF 封贴和产品图片上硬边 1 px 高亮 + 1 px 阴影 | “购买 DELL” 黄色标签，新品！弹出，奖项徽章，产品照片 |

1996 设计中**没有软阴影**——所有深度提示要么是硬边 1 px 边框，要么是 GIF 内部手工绘制的斜面。需要保持时代准确性的现代复刻必须克制添加 Material 风格的层级或大气阴影的冲动

### 装饰性深度
斜角和边框承载了全部的深度表达：
- **页面边框**是最强的深度提示——它向用户传达“这是一个被包含的文档，而非连续的画布”。
- 贴纸上的**斜角设计**（BUY a DELL，NEW!，PC Magazine Readers' Choice）使其从页面表面向前突出，仿佛用回形针固定在上面。
- **产品照片**自带手绘的斜面+阴影效果，已内嵌于GIF文件中。

## 形状

### 圆角尺寸层级

| 令牌 | 值 | 使用场景 |
|---|---|---|
| `{rounded.none}` | 0px | 通用默认值 — 按钮、卡片、输入框、横幅、页面框架、 ribbon-card 内容区域、眉间区块 |
| `{rounded.full}` | 9999px | 圆形奖章（PC Magazine Readers' Choice）、HOME图标上的圆形“h”贴纸 |

1996 设计实际上具有**两种**圆角模式：方形（全部元素）和圆形（装饰性奖章贴纸）。没有 4 / 8 / 12 px 的细微圆角层级 — 这类术语属于后Bootstrap时代的网页设计。

### 摄影几何
产品照片是矩形GIF，自带内部斜角“显示器”边框 — 它们以原生像素尺寸呈现，从不缩放。长宽比集中在 4:3（该时代的标准CRT形状）。本网站不存在头像 — 员工摄影仅用于“关于戴尔”页面，未被包含在这些截图中。

## 组件

> **未记录悬停状态。** 根据全局无悬停政策，以下所有组件仅文档默认状态。

### 框架与横幅

**`page-frame`** — 包围整个视口的实线黑色边框。
- 背景 `{colors.frame-ink}`，每侧内边距 `{spacing.sm}` 8 px，无圆角。
- 页面位于该边框内部。将其视为不可协商的容器边框；在移动端可收缩至约 4 px，但完全移除会失去品牌识别。

**`top-banner`** — 一条横跨顶部的纯黑色条，包含白色“BUILD YOUR OWN COMPUTER. ONLINE.”标题及副标语，右下角固定一个黄色“BUY a DELL”标签，以及红色的“1-800-213-DELL”电话号码。
- 背景 `{colors.frame-ink}`，文字 `{colors.canvas}`，字体 `{typography.heading-2}`，垂直内边距 12 px / 水平内边距 16 px，无圆角。

### 区域标题块

**`section-eyebrow-olive`** — 一个大尺寸带色调的色块，用于承载粗体手绘风格的区域标题（“DIMENSION DESKTOPS”），用于维度产品页面顶部。
- 背景 `{colors.tint-olive}`，文字 `{colors.ink}`，字体 `{typography.display}`（Arial Black 36 / 900），内边距 24 × 16，无圆角。

**`section-eyebrow-salmon`** — 与上述相同边框，但使用OptiPlex系列的粉红色填充（“OPTIPLEX DESKTOP SYSTEMS”）。
- 背景 `{colors.tint-salmon}`，其余与橄榄色变体完全相同。

### 产品卡片

品牌的标志性组件。每行产品“卡片”由三个部分堆叠而成：
1. **`ribbon-card-title`** — 白色水平标题栏，产品变体名称使用 Helvetica Bold 全大写（例如“OPTIPLEX GX PRO”、“DIMENSION XPS”、“POWEREDGE SERVERS”）。底部 1 px 边框，颜色为 `{colors.frame-ink}`。
   - 背景 `{colors.canvas}`，文字颜色 `{colors.ink}`，排版 `{typography.heading-3}`，内边距 6 × 12，直角。
2. **`ribbon-card-body-<tint>`** — 八种色调之一的色块主体，包含简短的营销文案，字体为 `{typography.body}`（Times Roman 14）。内边距 12 × 16。产品图片向右边缘嵌入，使用透明 GIF 切片。
3. **图片凹槽** — GIF 位于行最右侧的约 ~25 % 处，略微悬于主体栏之上和之下，如同卡片钉在钉板上。

每种色调变体均为独立组件条目。请选择与产品系列匹配的版本：

- **`ribbon-card-body-sage`** — `{colors.tint-sage}` 填充色，用于 Latitude 笔记本行
- **`ribbon-card-body-salmon`** — `{colors.tint-salmon}` 填充色，用于 OptiPlex GX 系列行
- **`ribbon-card-body-peach`** — `{colors.tint-peach}` 填充色，用于 Dimension 系列和 OptiPlex G 系列
- **`ribbon-card-body-lime`** — `{colors.tint-lime}` 填充色，用于 OptiPlex G 系列行
- **`ribbon-card-body-sky`** — `{colors.tint-sky}` 填充色，用于 Dellware 系列行
- **`ribbon-card-body-steel`** — `{colors.tint-steel}` 填充色，用于 Dimension XPS Pro 系列行
- **`ribbon-card-body-periwinkle`** — `{colors.tint-periwinkle}` 填充色，用于 PowerEdge 服务器行

所有七种设计均具有相同的边框：1 px 实线 `{colors.frame-ink}` 边框，`{spacing.md}` × `{spacing.lg}`（12 × 16）内边距，`{rounded.none}`（尖角），`{typography.body}` Times Roman 14 字体。仅产品系列的填充色不同。

### 行动号召

**`cta-block-red`** — 首页醒目 Dell 红色面板（“在 Dell.com，我们将帮助您找到合适的系统，配置它，定价并下单…”）。
- 背景 `{colors.primary}`，文字 `{colors.on-primary}`（白色），1 px 实线边框，字体 `{typography.body}`（Times Roman 14），内边距 16 px，无圆角。
- 每页最多一个。品牌最具攻击性的注意力吸引方式——仅用于顶级销售信息，不可用于其他场景。

**`phone-callout`** — 右上角电话号码（“1-800-213-DELL”）以红色呈现于黑色横幅上。
- 背景 `{colors.frame-ink}`，文字 `{colors.primary}`，字体 `{typography.heading-2}` Helvetica Bold 16，内边距 4 × 8，无圆角。固定在每页顶部横幅右侧。

### 贴纸（GIF 风格叠加层）

**`buy-a-dell-sticker`** — 黄色矩形贴纸，内容为“BUY a DELL”，使用 Helvetica Bold 字体，“a”字符以细紫色条纹呈现，“DELL”标志为黑色。固定在每页右上角。
- 背景 `{colors.yellow-sticker}`，文字 `{colors.ink}`，1 px 黑色边框，字体 `{typography.button}`，内边距 4 × 8，无圆角。

**`new-burst-sticker`** — 倾斜的黄色爆裂效果，配以 Helvetica Bold 黑色“NEW!”，覆盖新产品标签卡片的右侧。轻微旋转（~15°）使其呈现胶带贴上的质感。
- 背景 `{colors.yellow-sticker}`，文字 `{colors.ink}`，类型 `{typography.button}`，内边距 4 × 8，无圆角（旋转单独处理）。

**`cert-seal`** — 圆形红色奖章：中心显示“PC MAGAZINE”，外围环绕“SERVICE · RELIABILITY · READERS' CHOICE”，内部为白色区域，红色边框环。位于产品页面右侧栏。
- 背景 `{colors.primary}`，文字 `{colors.canvas}`，类型 `{typography.button}`，圆角 `{rounded.full}`，64 px 尺寸。

### 导航

**`icon-label-nav`** — 页脚导航行：四个手绘图标（眼镜-FIND / 房屋-HOME / 黄色贴纸-ONLINE STORE / 螺丝刀-SERVICE & SUPPORT），通过一条细绿水平线连接，每个图标下方配有大写 Helvetica 标签。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，类型 `{typography.ui-label}`，每个图标-标签对周围留 8 px 内边距，无圆角。
- 连接的绿色线条属于 GIF 图像内容，不是 CSS 边框。

### 输入框与按钮

**`text-input`** — 带边框的 HTML 输入框。白色填充，1 px 实心黑色边框，内部使用 Times Roman 14 字体。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线边框-墨色，类型 `{typography.body}`，内边距 4 × 6，无圆角。
- 用于搜索和“配置与购买”表单（在这些三个截图中不可见，但与该时代 HTML 3.2 表单控件一致）。

**`button-primary`** — 黑色实心按钮，白色 Helvetica 加粗大写标签。
- 背景 `{colors.frame-ink}`，文字 `{colors.on-primary}`，1 px 实线边框-墨色，类型 `{typography.button}`，内边距 6 × 16，无圆角。

**`button-secondary`** — 白色实心轮廓按钮。相同边框，颜色反转。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 实线边框-墨色，类型 `{typography.button}`，内边距 6 × 16，无圆角。

**`button-text-link`** — 经典-马赛克蓝色的纯文本下划线超链接。
- 文字 `{colors.link}` #0000ee，类型 `{typography.link}` Times Roman 14，默认带下划线。无内边距，无圆角。

### 页脚

**`footer-band`** — 每页底部：图标标签导航行，经典蓝色版权链接，“(使用条款)”括号说明，浏览器兼容性小字，以及 Microsoft BackOffice / Internet Explorer 标志横幅。
- 背景 `{colors.canvas}`，文字 `{colors.ink}`，1 px 上边框-墨色，类型 `{typography.body-sm}`，内边距 16 px。

### 示例（示意性）

> 自动推导的套件镜像演示界面 (`scripts/derive-examples-block.mjs`)。每个 `ex-*` 条目引用品牌原生组件，以便下游消费者 (`/preview-design`, `/generate-kit`) 一致地重新包装相同的 10 界面。`TO_FILL` 标记表示缺失的组件 —— 在 LLM 判断阶段解决。

**`ex-pricing-tier`** — 默认定价层级卡片。复用功能卡片的边框样式，基础背景为白色。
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

### 做
- 每页保持字面意义上的 `{components.page-frame}` 黑色边框 — 这是品牌最易识别的容器边框样式。
- 仅将 `{colors.primary}`（戴尔红）用于 `{components.cta-block-red}` 区域和 `{components.phone-callout}` 项目。其他任何使用都会削弱紧迫感信号。
- 使用八种横幅卡片色调（`{colors.tint-olive}` / 翠绿 / 桃红 / 橙色 / 绿色 / 天蓝 / 钢蓝 / 蓝紫）作为一组 — 每条产品线选择一种，并在该产品线的所有营销界面中保持一致。
- 所有展示标题均使用 `{typography.display}`（Arial Black 36 / 字重 900）。品牌的排版体系依赖于极端字重与纯色的对比。
- 正文内容保持使用 `{typography.body}` Times Roman 14 — 替换为现代无衬线字体将彻底丧失目录感。
- 所有操作按钮/CTA 均以 `{rounded.none}`（0 px）呈现。现代柔和圆角按钮暴露了时代特征。
- 使用手绘的斜面效果 / 硬边缘的 GIF 阴影应用于贴纸和产品图片。绝不用软性 CSS 阴影替代。

### 不做
- 不要在八种目录色调 + 德尔红 + 德尔黄 + 经典链接蓝之外引入色相强调。配色方案是刻意封闭的。
- 不要软化任何角落。`{rounded.none}` 是通用修饰；只有认证标志获得 `{rounded.full}`。
- 不要将正文字体 Times Roman 替换为 Arial / Helvetica / Inter / 任何网页字体——衬线体正文是时代的标志。
- 不要添加软性投影阴影或氛围渐变。品牌具有硬边和平面填充；其他任何元素都显得不合时代。
- 不要对产品图片进行裁剪或“内嵌”处理，使用 `border-radius` 或 `clip-path`。在 ribbon-card 右边缘的凹槽是构图——图片本身始终保持为硬矩形。
- 不要在同一页面上搭配两个 `{components.cta-block-red}` 区域。红色填充本意是唯一的视觉焦点。
- 不要移除顶部横幅中的 `{components.phone-callout}`。在 1996 中，网站存在的目的是驱动电话订购；电话号码即是导航。

## 设计词元原值

```yaml
---
version: alpha
name: Dell 1996 Inspired
description: An inspired interpretation of Dell.com's 1996 design language — a catalog-era enterprise web design built around a literal black page frame, vivid flat color-block "ribbon cards" tinted in sage, salmon, periwinkle, sky, peach and lime, chunky Helvetica-Black display titles, Times Roman body copy, and an entire visual vocabulary of pre-Photoshop hand-cut GIF stickers (NEW! bursts, award seals, beveled product photos).

colors:
  primary: "#e91d2a"
  on-primary: "#ffffff"
  canvas: "#ffffff"
  surface: "#ffffff"
  ink: "#000000"
  frame-ink: "#000000"
  yellow-sticker: "#fcc20f"
  purple-stripe: "#6a26a4"
  link: "#0000ee"

  # Ribbon-card tint family (one per product line)
  tint-olive: "#8e8a25"
  tint-sage: "#b3bd95"
  tint-salmon: "#d77a7a"
  tint-peach: "#e6915d"
  tint-lime: "#c0d4a7"
  tint-sky: "#9ab6c8"
  tint-steel: "#a5b8c0"
  tint-periwinkle: "#8c9ae0"

typography:
  display:
    fontFamily: Arial Black
    fontSize: 36px
    fontWeight: 900
    lineHeight: 1.0
    letterSpacing: 0
  heading-1:
    fontFamily: Arial Black
    fontSize: 24px
    fontWeight: 900
    lineHeight: 1.05
    letterSpacing: 0
  heading-2:
    fontFamily: Helvetica
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: 0
  heading-3:
    fontFamily: Helvetica
    fontSize: 14px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: 0
  body:
    fontFamily: Times New Roman
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  body-sm:
    fontFamily: Times New Roman
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  caption:
    fontFamily: Times New Roman
    fontSize: 11px
    fontWeight: 400
    lineHeight: 1.35
    letterSpacing: 0
  button:
    fontFamily: Helvetica
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: 0
  link:
    fontFamily: Times New Roman
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.4
    letterSpacing: 0
  ui-label:
    fontFamily: Helvetica
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1.0
    letterSpacing: 0

rounded:
  none: 0px
  full: 9999px

spacing:
  xxs: 2px
  xs: 4px
  s: 6px
  sm: 8px
  m: 10px
  md: 12px
  lg: 16px
  xl: 20px
  xxl: 24px
  section-sm: 32px
  section: 40px
  section-lg: 48px

components:
  # ─── Brand-native components ───
  page-frame:
    backgroundColor: "{colors.frame-ink}"
    textColor: "{colors.canvas}"
    rounded: "{rounded.none}"
    padding: 8px

  top-banner:
    backgroundColor: "{colors.frame-ink}"
    textColor: "{colors.canvas}"
    typography: "{typography.heading-2}"
    rounded: "{rounded.none}"
    padding: 12px 16px

  section-eyebrow-olive:
    backgroundColor: "{colors.tint-olive}"
    textColor: "{colors.ink}"
    typography: "{typography.display}"
    rounded: "{rounded.none}"
    padding: 24px 16px

  section-eyebrow-salmon:
    backgroundColor: "{colors.tint-salmon}"
    textColor: "{colors.ink}"
    typography: "{typography.display}"
    rounded: "{rounded.none}"
    padding: 24px 16px

  ribbon-card-title:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.frame-ink}"
    typography: "{typography.heading-3}"
    rounded: "{rounded.none}"
    padding: 6px 12px

  ribbon-card-body-sage:
    backgroundColor: "{colors.tint-sage}"
    textColor: "{colors.ink}"
    borderColor: "{colors.frame-ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 12px 16px

  ribbon-card-body-salmon:
    backgroundColor: "{colors.tint-salmon}"
    textColor: "{colors.ink}"
    borderColor: "{colors.frame-ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 12px 16px

  ribbon-card-body-peach:
    backgroundColor: "{colors.tint-peach}"
    textColor: "{colors.ink}"
    borderColor: "{colors.frame-ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 12px 16px

  ribbon-card-body-lime:
    backgroundColor: "{colors.tint-lime}"
    textColor: "{colors.ink}"
    borderColor: "{colors.frame-ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 12px 16px

  ribbon-card-body-sky:
    backgroundColor: "{colors.tint-sky}"
    textColor: "{colors.ink}"
    borderColor: "{colors.frame-ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 12px 16px

  ribbon-card-body-steel:
    backgroundColor: "{colors.tint-steel}"
    textColor: "{colors.ink}"
    borderColor: "{colors.frame-ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 12px 16px

  ribbon-card-body-periwinkle:
    backgroundColor: "{colors.tint-periwinkle}"
    textColor: "{colors.ink}"
    borderColor: "{colors.frame-ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 12px 16px

  cta-block-red:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    borderColor: "{colors.frame-ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 16px

  phone-callout:
    backgroundColor: "{colors.frame-ink}"
    textColor: "{colors.primary}"
    typography: "{typography.heading-2}"
    rounded: "{rounded.none}"
    padding: 4px 8px

  buy-a-dell-sticker:
    backgroundColor: "{colors.yellow-sticker}"
    textColor: "{colors.ink}"
    borderColor: "{colors.frame-ink}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 4px 8px

  new-burst-sticker:
    backgroundColor: "{colors.yellow-sticker}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 4px 8px

  cert-seal:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.canvas}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    size: 64px

  icon-label-nav:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.ui-label}"
    rounded: "{rounded.none}"
    padding: 8px

  text-input:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.frame-ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: 4px 6px

  button-primary:
    backgroundColor: "{colors.frame-ink}"
    textColor: "{colors.on-primary}"
    borderColor: "{colors.frame-ink}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 6px 16px

  button-secondary:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.frame-ink}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: 6px 16px

  button-text-link:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.link}"
    typography: "{typography.link}"
    rounded: "{rounded.none}"

  footer-band:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    borderColor: "{colors.frame-ink}"
    typography: "{typography.body-sm}"
    padding: 16px

  # ─── Examples (illustrative, kit-mirror) — injected by derive-examples-block.mjs ───

  # ─── Examples (illustrative) — auto-derived; resolve any TO_FILL markers below ───
  ex-pricing-tier:
    description: "Default Pricing tier card. Re-uses feature-card chrome with the base white surface."
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    borderColor: "{colors.frame-ink}"
    rounded: "{rounded.none}"
    padding: "{spacing.lg}"
  ex-pricing-tier-featured:
    description: "Featured/highlighted tier — polarity-flipped surface (dark fill + light text in light mode, light fill + dark text in dark mode)."
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.none}"
    padding: "{spacing.lg}"
  ex-product-selector:
    description: "What's Included summary card — re-purposed for SaaS / B2B verticals (NOT a literal product gallery)."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.none}"
    padding: "{spacing.lg}"
  ex-cart-drawer:
    description: "Subscription summary — re-purposed for SaaS / B2B (line items per add-on, not literal cart)."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.none}"
    padding: "{spacing.lg}"
    item-divider: "{colors.frame-ink}"
  ex-app-shell-row:
    description: "Sidebar nav row inside the App Shell example. Active state uses brand primary as the indicator."
    backgroundColor: "{colors.canvas}"
    activeIndicator: "{colors.primary}"
    rounded: "{rounded.none}"
    padding: "{spacing.sm} {spacing.md}"
  ex-data-table-cell:
    description: "Default data-table th + td chrome. Header uses mono-caps eyebrow typography; body uses body-sm."
    headerBackground: "{colors.surface}"
    headerTypography: "{typography.caption}"
    bodyTypography: "{typography.body-sm}"
    cellPadding: "{spacing.s} {spacing.md}"
    rowBorder: "{colors.frame-ink}"
  ex-auth-form-card:
    description: "Sign-in / sign-up card. Re-uses feature-card chrome with text-input primitives inside."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.none}"
    padding: "{spacing.lg}"
  ex-modal-card:
    description: "Modal dialog surface — same chrome as feature-card with elevated shadow."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.none}"
    padding: "{spacing.lg}"
  ex-empty-state-card:
    description: "Empty-state illustration frame."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.none}"
    padding: "{spacing.xl}"
    captionTypography: "{typography.body}"
  ex-toast:
    description: "Toast notification surface — feature-card shape + medium shadow."
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.none}"
    padding: "{spacing.md} {spacing.lg}"
    typography: "{typography.body-sm}"

---
```
