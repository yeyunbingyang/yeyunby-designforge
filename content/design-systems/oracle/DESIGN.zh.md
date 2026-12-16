# Oracle · 设计规范

**中文导读与初译**　按主题对应英文主稿。技术字面量、表格和难以确认的段落保留英文。译文待人工校订。

## 概览

> **中文导读**　中性灰和细线把企业内容组织成画册，关键数字和章节标题靠字号区分。



**中文初译与保留英文 · 待复核**

Oracle网络系统对于企业品牌来说是不寻常的,因为它几乎不用颜色。 页面地面是六步阶梯的暖中性,从纯白色到三个离白到暖近黑,这一梯梯几乎都完成了结构工作. 不同部分不是通过牌或规则或阴影来区分,而是通过它们坐的梯子的哪一圈,堆满的血和方角来区分,因此页面读作一系列的直肠转动而不是堆积的容器.

The famous Oracle red appears exactly once per page, in the masthead wordmark, and nowhere else. Every action on the site is carried by `{colors.primary}`, a warm dark charcoal, in a small 4px-radius button that never grows louder than its label. The restraint is deliberate and total: there is no coloured CTA, no accent-tinted card, no gradient. When colour does arrive it arrives at full-band scale, a whole section width of `{colors.band-teal}` or `{colors.band-forest}`, and then the page returns to neutral.

What gives the system its character is the type. Two display registers run side by side. The corporate index sets its headings in Oracle Sans at weight 300, very large and very light, while the product pages set theirs in Georgia, a bookish transitional serif that is genuinely surprising on a database landing page. Beneath both, Oracle Sans handles everything else across a wide weight range, dropping to 350 for running copy and jumping all the way to 800 for section headings, so the contrast between a paragraph and the heading above it is enormous without either changing size very much. A single gold rule, 40 by 4 pixels, sits under the hero headline. It is the only decorative mark in the system, and against this much neutral it does a lot of work.

**关键特征 :**
- A six-rung warm neutral ladder — `{colors.canvas}` → `{colors.canvas-soft}` → `{colors.canvas-tint}` → `{colors.canvas-warm}` → `{colors.hairline}` → `{colors.ink-deep}` — carrying nearly every surface
- `{colors.brand-mark}` 保留给词标记, 并在界面中无处使用
- 每一件都用热炭做 `{colors.primary}` 时 间 `{rounded.xs}`,没有彩色的 CTA 任何地方
- Two display registers, being Oracle Sans at weight 300 on the corporate index and Georgia serif across the product pages
- 极致的字重跳跃,从 350/400 将复制直接运行到 800 节标题
- Full-bleed square-cornered bands with no shadows — depth comes from tonal steps alone
- A 40 × 4px `{colors.accent-gold}` 系统唯一的装饰品
- 色调只部署在全波段范围,从未部署在控制器上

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

**中文初译与保留英文 · 待复核**

### 品牌色与强调色
- **Oracle Red** (`{colors.brand-mark}` — #c74634): the wordmark, and only the wordmark. It appears in the masthead at the top of every page and is not used for any button, link, border, band or highlight. Elsewhere on the page red shows up only inside photography and inside logos printed on product hardware.
- **动作木炭** (`{colors.primary}` — #312d2a: 站点上每个主要行动背后的填充,温暖而非中立,清晰的步骤轻于 `{colors.ink}` 以文字块的形式读取。
- **Action Charcoal Pressed** (`{colors.primary-pressed}` — #47423e): the active state of that button.
- **小学** (`{colors.on-primary}` — #ffffff: 填充动作上的标签, 以及每个反向表面的文字颜色.
- **黄金规则** (`{colors.accent-gold}` — #f0cc71): a 40 × 4px 栏杆坐在每页产品标题下的首屏头条下,系统是一块装饰品。
- **Gold Tab** (`{colors.accent-gold-soft}` — #f7e0a1): a paler gold, 5px tall, marking the selected item in the dark product sub-navigation.

### 界面表面
表面设定是编号的阶梯,其径距足够接近,一个波段变化读作光线的变换,而不是新的面板.

- **页面底色** (`{colors.canvas}` — #ffffff: 桅头,页脚,内容卡,以及最亮的节段乐队.
- **软画帘** (`{colors.canvas-soft}` — #fbf9f8:最常用的产品页部分填充,一个几乎无法接受的从白色上跳出.
- **风景小屋** (`{colors.canvas-tint}` — #f5f4f2:下一步,用于辅助区段和联系人首屏.
- **圆筒暖** (`{colors.canvas-warm}` — #f1efed:最温暖,使用最多的锡,承载着公司索引页几乎到尾,以及每个产品首屏乐队.
- **细边线** (`{colors.hairline}` — #e4e1dd: 瓦片和禁用控制边框, 暗端之前的最后一个中性横线 。
- **分隔符** (`{colors.divider}` — #e9e7e4: 计数器 2px 垂直规则,将联系页的频道列分开。
- **Field Border** (`{colors.field-border}` — #d4cfca): the 1px border around the masthead search field, one clear step darker than `{colors.hairline}` so an input reads as interactive against a card that merely reads as a container.
- **墨水深处** (`{colors.ink-deep}` — #211e1c: 梯形的暗端,用作产品子导航后的全宽带.

### 文字颜色
- **墨水( 墨水 )** (`{colors.ink}` — #161513:每一条方向和每一行身体复制品,一个温暖的近黑,永远不纯黑,它保持了非常的光芒. 300- 字重级的显示尺寸 由看起来严酷。
- **链接** (`{colors.link}` — #006b8f: 将链接内置在体型复制和信道列中。一个深色的蓝色,没有下划线,大小和字重与周围的文字相同——只有颜色才具有承受力。
- On dark bands, text inverts to `{colors.on-primary}` and there is no intermediate tone; the system has one text colour per polarity.

### 语义色
- **焦点** (`{colors.focus}` — #227e9e:焦点指示器,一次声明,并同样应用于光和暗表面,因此键盘用户在任何地方都能看到相同的环.
- **错误** (`{colors.error}` — #d63b25: 验证消息和错误字段文本.
- **已禁用墨水** (`{colors.disabled-ink}` — #aea8a2: 禁用控件上的标签,与 `{colors.canvas-soft}` 填充和补充 `{colors.hairline}` 边框。

### 带颜色
色调只作为整段带,从不作为控制,卡片或边框进入系统.
- **乐队Teal** (`{colors.band-teal}` — #d6e5e5: 一块苍白的条纹, 大致 120 改为: 160px 高,用来打破一跑的中性段。
- **乐队森林** (`{colors.band-forest}` — #33553c: 深绿色带,带白文本和多栏链接列表,围绕 390px 高个子。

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

**中文初译与保留英文 · 待复核**

### 字体族
Three families, with a clear division of labour.

**Oracle Sans** is the workhorse — a variable humanist sans with open apertures and a slightly squared construction. Its variable axis is exercised hard: the declared base weight is 350, running copy sits at 350 or 400, and section headings jump all the way to 800. It also supplies the corporate index's display sizes at weight 300.

**Georgia** is the display serif on the product pages. It carries h1, h2 and h3 at 36 to 56px in regular weight, with its bracketed serifs and ball terminals reading as distinctly bookish next to the sans beneath it. It is declared as an explicit stack led by Georgia, so it renders as Georgia on virtually every machine rather than falling back.

**Consolas** 宣布为 monospace 并且从未出现在页的界面框架。

### 字号层级

| Token | Size | Weight | Line Height | Letter Spacing | Use |
|---|---|---|---|---|---|
| `{typography.display-serif-xl}` | 56px | 400 | 67.2px | 0 | Product hero headline, Georgia |
| `{typography.display-serif-lg}` | 40px | 400 | 48px | 0 | Major section headline, Georgia |
| `{typography.display-serif-md}` | 36px | 400 | 43.2px | 0 | Product page headline and section headline, Georgia |
| `{typography.display-sans-lg}` | 40px | 300 | 52px | 0 | Corporate index section headline, Oracle Sans Light |
| `{typography.display-sans-md}` | 32px | 300 | 44px | 0 | Corporate index page headline, Oracle Sans Light |
| `{typography.heading-xl}` | 28px | 800 | 33.6px | 0 | Product section heading |
| `{typography.heading-lg}` | 24px | 800 | 28.8px | 0 | Section and channel-column heading |
| `{typography.heading-md}` | 20px | 800 | 24px | 0 | Sub-section heading |
| `{typography.heading-sm}` | 18px | 800 | 21.6px | 0 | Card heading |
| `{typography.heading-card}` | 24px | 600 | 32px | 0 | Corporate index card heading |
| `{typography.lead}` | 24px | 400 | 33.6px | 0 | Standfirst paragraph under a hero |
| `{typography.body}` | 16px | 400 | 22.4px | 0 | Product page running copy and links |
| `{typography.body-loose}` | 16px | 350 | 24px | 0 | Corporate index running copy, at the declared base weight |
| `{typography.body-strong}` | 16px | 700 | 22.4px | 0 | Emphasised list item and inline lead-in |
| `{typography.label}` | 14px | 500 | 16.8px | 0 | Button label |
| `{typography.label-strong}` | 14px | 600 | 20px | 0 | Navigation tile label |
| `{typography.caption}` | 12px | 400 | 20px | 0 | Footer links and fine print |

### 原则
Letter-spacing 没有任何例外。没有跟踪的眉毛,没有收紧的显示线,没有小盖子标签。 12px 改为: 56px.

Line-height moves in two registers. Display and heading roles run at a tight 1.2 (67.2/56, 48/40, 28.8/24, 21.6/18 all resolve to exactly 1.2), while body roles open up to 1.4 (22.4/16) or 1.5 (24/16). The split is clean: anything that is a heading is set tight, anything that is read in sentences is set loose.

The weight range is the most distinctive thing about the system. Running copy sits at 350 or 400 and section headings sit at 800, with almost nothing in between, so hierarchy is carried by weight far more than by size. A 24px 800-weight heading over 16px 400-weight body is a much sharper break than the 1.5× size ratio alone would suggest. The 300-weight display sizes on the corporate index run in the opposite direction, being lighter than the body text they sit above.

### 替代字体
**Oracle Sans** is a proprietary variable face. The closest open substitute is **Inter**, which shares the humanist skeleton and open apertures and offers a full variable weight axis including the 350 and 800 stops this system depends on; **Source Sans 3** is a warmer alternative but tops out lower and needs the 800 roles dropped to 700. **Georgia** ships with virtually every operating system and needs no substitution; if a webfont is required, **Gelasio** is metric-compatible with it. **Consolas** substitutes cleanly with **JetBrains Mono**. Keep the 1.2 heading line-height, the 1.4 body line-height, and zero tracking on any substitute.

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

**中文初译与保留英文 · 待复核**

### 间距系统
- **基地单位**: 8px,虽然工作步骤在小端更细,在大端则跳得更硬.
- **脚本**: `{spacing.xs}` 10px · `{spacing.sm}` 12px · `{spacing.md}` 16px · `{spacing.lg}` 18px · `{spacing.xl}` 20px · `{spacing.xxl}` 24px · `{spacing.xxxl}` 32px · `{spacing.section}` 48px · `{spacing.gutter}` 72px
- `{spacing.section}` 是一个通用节奏常数。每页的每个全宽部分都加插 `48px 0`,这让乐队 堆叠它的规律。
- `{spacing.xxxl}` is the grid gutter and the corporate index card interior; `{spacing.xxl}` is the product card interior.
- 按钮绑定是一个 fixed `10px 16px` 标题中包含 18px 底边 。

### 网格与容器
- **外部集装箱**: 1744px 最大值,带有 72px 侧沟。
- **上下文容器**: 1600px 最多可以使用一个带内的内容。
- **最小容器**: 272px,这是地板 排版崩溃 向最窄的手机。
- **网格间隙**: 32px 列之间,由企业索引瓦片行,通道列和产品卡网格使用.
- **Masthead**: 85px tall, full width, white. **Product sub-navigation**: 64px, full width, sticky. **Footer**: 105px, full width, white.
- 部分是满血和方角的;容器只限制其中的内容,从来不是乐队本身.

### 留白规则
空间是用来使直径梯子可以辨认的。由于相邻的波段可以小到四到五个点的光度不同,因此每个波段都需要足够的垂直空间,以便眼睛能够把它登记为单独的区域——因此,统一 48px 和愿意提供 160px Teal 将整段带剥离给自己。在一个带内,反之亦然:内容被装入一个带内。 1600px 列为 32px 沟槽和相对紧凑的卡片贴垫,因此宽大的外侧节奏读作结构而非空虚.

### 响应式布局

#### 断点
| Name | Width | Key Changes |
|---|---|---|
| Small mobile | ≤ 450px | Single column throughout; masthead collapses to hamburger, wordmark and icons; tile row stacks |
| Mobile | 451–600px | The system's heaviest breakpoint — sub-navigation becomes a scrolling strip, card grids go 1-up, hero type drops to its floor |
| Tablet | 601–770px | The second heaviest — grids go 2-up, the search field collapses to an icon, channel columns stack and lose their dividers |
| Laptop | 771–974px | 2-up and 3-up grids, side gutters tighten from 72px toward the container minimum |
| Desktop | 975–1344px | Full multi-column grids, sub-navigation shows all items inline |
| Wide | 1345–1744px | Content reaches the 1600px context cap; bands continue full-bleed |
| Ultra-wide | ≥ 1744px | Outer container caps; surplus width is absorbed by the band fills on either side |

#### 触控区域
`{components.button-primary}` 站点 37px 高高的,在它的顶端 10px 垂直粘贴和 14px 标签,该标签位于 44×44 WCAG AAA最低,依靠周边的边距来进行舒适的敲击. `{components.text-input}` 和 `{components.product-subnav}` 都清楚了, 舒适的,大约 46px 和 64px 分别是, `{components.nav-tile}`。对于重建,将按钮的垂直粘贴提升到 14px 把它带到 45px 而不改变系统中的任何其他值。

#### 窄屏布局调整
The masthead is the element that changes most: at desktop it carries a hamburger, the wordmark, a wide search field and three utility icons, and below tablet the search field collapses to an icon while the rest holds position. The product sub-navigation keeps its full-bleed band at every width and turns into a horizontally scrolling strip rather than wrapping, so the active `{components.subnav-active-bar}` stays visible. Card grids step 4-up to 3-up to 2-up to 1-up across the ladder. The channel columns on the contact page drop their `{colors.divider}` vertical rules when they stack, since a vertical rule between stacked blocks reads as a mistake. Section padding holds at `{spacing.section}` far longer than most systems would keep it, compressing only at the mobile breakpoints.

#### 图片适配
Photography is full-bleed inside its container and square-cornered when it fills a band, but takes `{rounded.md}` when it sits inside a product card and `{rounded.xl}` when it fills half of a corporate index content card. Video thumbnails carry a circular `{components.play-button-circular}` overlay. The contact hero uses a cut-out photographic strip with a soft feathered lower edge rather than a hard crop. Decorative pattern overlays — fine topographic contour lines, large open swirls — sit behind hero content at very low contrast and are treated as part of the band fill rather than as images.

## 层次与阴影

> **中文导读**　观察边线、表面明度和投影如何区分前后关系。参数页的三档阴影仅供对照，使用时请以本章原文为准。



**中文初译与保留英文 · 待复核**

| Level | Treatment | Use |
|---|---|---|
| 0 | Flat fill on the neutral ladder | Every band, section, nav and footer — the default |
| 1 | One rung up or down the ladder | Cards on a tinted band, the dark sub-navigation strip |
| 2 | 1px `{colors.hairline}` border | Navigation tiles and disabled controls |

系统携带 **一点影子都没有**。没有牌,没有牌 sticky 子导航,不是在桅首,也不是在模式上。深度完全由中性梯子上的位置产生:一个白色卡片在 a `{colors.canvas-warm}` 乐队读作升起,因为它比较轻,而且 `{colors.ink-deep}` 子导航读作一个不同的平面,因为它更暗。如果两个表面坐落在同一个直径上,则 a 1px `{colors.hairline}` 边框则进行分隔。

页面的染色体没有梯度,系统中唯一的直肠过渡是剪切首屏照片的羽毛下缘和结束一些首屏乐队的角对角,两者都属于图像,而不是表面.

### 装饰性深度
首屏乐队的图案覆盖度很低——一个产品页上高密度的地形轮廓线,另一个产品页上大的开放的轮廓线——从乐队填充量中划出一两点。它们读作纹理而不是图像,它们是一大片区域的原因。 `{colors.canvas-warm}` 并不感到空空。有些首屏乐队以角对角而不是水平边缘结束,让下面的乐队切入其中。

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

**中文初译与保留英文 · 待复核**

### 圆角层级

| Token | Value | Use |
|---|---|---|
| `{rounded.none}` | 0px | Every band, section, masthead, sub-navigation and footer |
| `{rounded.xs}` | 4px | Every button, and every anchor styled as a button |
| `{rounded.sm}` | 6px | The masthead search field and small column items |
| `{rounded.md}` | 8px | Product page cards and media frames |
| `{rounded.lg}` | 12px | Corporate index navigation tiles |
| `{rounded.xl}` | 15px | Corporate index content cards and their inner stat panels |
| `{rounded.full}` | 9999px | The circular video play control |

尺寸在小端处的细微度是异常的 4, 6 和 8 全部在使用中,并且每个被分配到不同的控制家族——按钮,字段,卡片。两个大步骤是模板专用的,而不是可互换的:公司索引使用 15px 整个产品页使用时 8px,所以卡片的半径可以告诉你您在哪个模板上。 15px 价值值得注意,因为它是一种故意的奇怪现象,因为 16px 这将是传统的选择,系统一贯使用 15.

### 图片形状
Images inside product cards take `{rounded.md}`; images filling half a corporate index card take `{rounded.xl}`. Full-band photography is square-cornered. Aspect ratios are not fixed — video thumbnails run roughly 16:9, hero photography is a wide strip, and card imagery fills whatever the card gives it. The system never crops to a circle except for the play control.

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

**中文初译与保留英文 · 待复核**

> 下方每个组件都显示其默认状态。 `components:` 头条

### 头部导航( N)

**`masthead`**
- Background `{colors.canvas}`, text `{colors.ink}`, type `{typography.body}`, rounded `{rounded.none}`, 85px tall
- Full width and identical on every page. Carries a hamburger, the wordmark, a wide search field and three utility icons

**`logo-wordmark`**
- 文字颜色 `{colors.brand-mark}`类型 `{typography.heading-lg}`,四舍五入 `{rounded.none}`
- 界面中唯一的红色外观

**`text-input`**
- Background `{colors.canvas}`, text `{colors.ink}`, type `{typography.body}`, 1px `{colors.field-border}` border, rounded `{rounded.sm}`, padding `12px 18px`
- 头部搜索区域。 首选项是 : 48px 左侧贴纸

**`product-subnav`**
- Background `{colors.ink-deep}`, text `{colors.on-primary}`, type `{typography.body}`, rounded `{rounded.none}`, 64px tall
- A sticky full-bleed strip below the masthead on a product page, holding the section links for that product

**`product-subnav-light`**
- Background `{colors.canvas}`, text `{colors.ink}`, type `{typography.body}`, rounded `{rounded.none}`, 64px tall
- 光极性中相同的条, 活动项用墨线而不是金条标注

**`subnav-active-bar`**
- Background `{colors.accent-gold-soft}`, rounded `{rounded.none}`, 67 × 5px
- Marks the selected item in the dark sub-navigation

### 按钮

系统每个按钮都是 `{rounded.xs}` 配合 `10px 16px` 垫子和 a `{typography.label}` 标签。只有变体之间的填充和边框变化。

**`button-primary`**
- Background `{colors.primary}`, text `{colors.on-primary}`, type `{typography.label}`, rounded `{rounded.xs}`, padding `10px 16px`
- 到处都是主要动作,经常标注为锚而不是按钮元素

**`button-primary-pressed`**
- Background `{colors.primary-pressed}`, otherwise identical

**`button-primary-disabled`**
- Background `{colors.canvas-soft}`, text `{colors.disabled-ink}`, 1px `{colors.hairline}` border, rounded `{rounded.xs}`, padding `10px 16px`

**`button-secondary`**
- Transparent 文本填充, 文本 `{colors.ink}`, 1px `{colors.ink}` 边框,四舍五入 `{rounded.xs}`, 编译 `10px 16px`
- 被描述的同伴,总是与初级的右配角

**`button-tertiary`**
- 文字颜色 `{colors.ink}`,四舍五入 `{rounded.xs}`, 编译 `10px 16px`
- 填充为 8% 洗过 `{colors.ink}` 以任何表面为表率,而以软块而非定边为表率。

**`button-primary-inverse`**
- Background `{colors.canvas}`, text `{colors.ink}`, rounded `{rounded.xs}`, padding `10px 16px`
- 暗带上的主要动作——极性翻转而非颜色变化

**`button-secondary-inverse`**
- Transparent 文本填充, 文本 `{colors.on-primary}`, 1px `{colors.on-primary}` 边框,四舍五入 `{rounded.xs}`, 编译 `10px 16px`

### 带和段

六个乐队的变体都是满血的 圆角的 和加的 `48px 0`。它们只在填报时有所不同。

**`hero-band`**
- Background `{colors.canvas-warm}`, text `{colors.ink}`, type `{typography.display-serif-md}`, rounded `{rounded.none}`, padding `48px`
- 打开每页产品。带一个低相容图案覆盖,并经常在角对角上结束

**`hero-eyebrow-rule`**
- Background `{colors.accent-gold}`, rounded `{rounded.none}`, 40 × 4px
- 直接坐在首屏头条下面 系统唯一的装饰品

**`section-band-white`** · **`section-band-soft`** · **`section-band-tint`** · **`section-band-warm`**
- Backgrounds `{colors.canvas}`, `{colors.canvas-soft}`, `{colors.canvas-tint}` and `{colors.canvas-warm}` respectively
- All text `{colors.ink}`, type `{typography.body}`, rounded `{rounded.none}`, padding `48px`
- 四个中性径流。 页面通过交替构建; 相邻径流之间的转移是故意小的

**`section-band-teal`**
- Background `{colors.band-teal}`, text `{colors.ink}`, type `{typography.body}`, rounded `{rounded.none}`, padding `48px`
- 短的色带,周围 120 改为: 160px 高, 用来中断长中性运行

**`section-band-forest`**
- Background `{colors.band-forest}`, text `{colors.on-primary}`, type `{typography.body}`, rounded `{rounded.none}`, padding `48px`
- 深色带,带白文本和多栏链接列表

### 纸牌和媒体( M)

**`content-card`**
- Background `{colors.canvas}`, text `{colors.ink}`, type `{typography.body-loose}`, rounded `{rounded.xl}`, padding `{spacing.xxxl}`
- 公司指数工作马。一张宽卡片,上面有标题、副本、主动作和半宽图像

**`stat-panel`**
- Background `{colors.canvas-warm}`, text `{colors.ink}`, type `{typography.body-loose}`, rounded `{rounded.xl}`, padding `{spacing.xl}`
- 一张有锡的卡片 里面嵌着一张内容卡片 里面有一张短的子弹形的图表

**`product-card`** 和 **`product-card-warm`**
- Backgrounds `{colors.canvas}` and `{colors.canvas-warm}`, text `{colors.ink}`, type `{typography.body}`, rounded `{rounded.md}`, padding `{spacing.xxl}`
- 产品页等值,位于较小的半径. 牌坐白带时使用暖变体.

**`nav-tile`**
- Background `{colors.canvas}`, text `{colors.ink}`, type `{typography.label-strong}`, 1px `{colors.hairline}` border, rounded `{rounded.lg}`, padding `{spacing.md}`
- 公司指数主页下方的八块产品条目牌排, 被分组在两个光标下

**`media-frame`**
- Background `{colors.canvas}`, rounded `{rounded.md}`
- 嵌入式视频或产品截图的帧

**`play-button-circular`**
- Background `{colors.ink}`, icon `{colors.on-primary}`, rounded `{rounded.full}`, 40px
- 唯一的一个 circular 系统中的元素

### 内容链接( L)

**`channel-column`**
- Background `{colors.canvas}`, text `{colors.ink}`, type `{typography.heading-lg}`, 2px `{colors.divider}` rule, rounded `{rounded.none}`, padding `{spacing.xxl}`
- 联系页面上一个三重组合。每个列都有一个细长的大纲图标,一个 800- 字重级,短段和一段 `{components.link-inline}`,用全高垂直规则分隔

**`link-inline`**
- 文字颜色 `{colors.link}`类型 `{typography.body}`,四舍五入 `{rounded.none}`
- 设定时无下划线,大小和字重与周围副本相同

### Footer

**`footer`**
- Background `{colors.canvas}`, text `{colors.ink}`, type `{typography.caption}`, rounded `{rounded.none}`, 105px tall
- 单水平行 fine-print 链接在一行社会图标上方。没有规则、没有填充变化、没有列结构

**`footer-link`**
- 文字颜色 `{colors.ink}`类型 `{typography.caption}`,四舍五入 `{rounded.none}`
- 墨水而不是墨水, 装入墨水里 `{colors.link}`,这就是保持脚的安静

### 组合示例

> These ten surfaces are kit-mirror demonstrations, not components found on the brand's own pages. Each is composed from the primitives above so downstream consumers re-skin the shapes this system actually uses — the square `{rounded.none}` band, the `{rounded.xs}` button, the `{rounded.md}` card, and a neutral ladder that separates surfaces by tone and a hairline rule instead of by shadow.

**`ex-pricing-tier`** ——默认等级卡
- Background `{colors.canvas}`, text `{colors.ink}`, 1px `{colors.hairline}` border, rounded `{rounded.md}`, padding `{spacing.xxl}`
- 中导师 `{components.button-secondary}`

**`ex-pricing-tier-featured`** ——突出的层次.
- Background `{colors.primary}`, text `{colors.on-primary}`, rounded `{rounded.md}`, padding `{spacing.xxl}`
- 极性飞向动作木炭,同样的反转 `{components.section-band-forest}` 执行,并使用 `{components.button-primary-inverse}`

**`ex-product-selector`** 包括的简卡
- Background `{colors.canvas-soft}`, text `{colors.ink}`, rounded `{rounded.md}`, padding `{spacing.xxl}`
- 梯子上方有一条排行借款 `{components.nav-tile}` 界面框架

**`ex-cart-drawer`** ——订阅摘要.
- Background `{colors.canvas}`, text `{colors.ink}`, rounded `{rounded.md}`, padding `{spacing.xxl}`, line items separated by `{colors.divider}`
- 同样的温柔规则 `{components.channel-column}` 列之间的使用

**`ex-app-shell-row`** 侧边栏导航列
- Background `{colors.canvas}`, text `{colors.ink}`, type `{typography.body}`, rounded `{rounded.md}`, padding `{spacing.sm} {spacing.md}`, active indicator `{colors.primary}`

**`ex-data-table-cell`** 桌头和身体界面框架
- 标题背景 `{colors.canvas-tint}` 输入 `{typography.caption}`,体细胞 `{typography.body}`单元格粘贴 `{spacing.sm} {spacing.md}`边框 `{colors.hairline}`

**`ex-auth-form-card`** ——签入卡
- Background `{colors.canvas}`, text `{colors.ink}`, 1px `{colors.hairline}` border, rounded `{rounded.md}`, padding `{spacing.xxl}`
- 输入取 `{components.text-input}` 治疗

**`ex-modal-card`** ——模式对话框表面
- Background `{colors.canvas}`, text `{colors.ink}`, 1px `{colors.hairline}` border, rounded `{rounded.md}`, padding `{spacing.xxl}`
- No shadow, since the system has none — the modal is bounded by its rule alone

**`ex-empty-state-card`** ——空状态框架
- Background `{colors.canvas-soft}`, text `{colors.ink}`, rounded `{rounded.md}`, padding `{spacing.section}`, caption in `{typography.body}`

**`ex-toast`** - 土司通知表面
- Background `{colors.canvas}`, text `{colors.ink}`, type `{typography.body}`, 1px `{colors.hairline}` border, rounded `{rounded.md}`, padding `{spacing.sm} {spacing.xl}`

## 设计建议与禁忌

> **中文导读**　应用到企业方案时，保持“暖灰中性企业画册”的视觉层次。用于潮流海报前，先复核信息密度与主操作的可见性。



**中文初译与保留英文 · 待复核**

### 建议做法
- Build page structure from the neutral ladder. Moving a section one rung is the system's way of saying "new region".
- 保留 `{colors.brand-mark}` 缺乏它能赋予它力量的就是它
- 运行每个动作通过 `{colors.primary}` 时 间 `{rounded.xs}` 配合 `10px 16px` 贴吧,不管背景如何
- Flip polarity rather than changing colour when an action lands on a dark band — use `{components.button-primary-inverse}`.
- 坚持住 `{spacing.section}` 时 间 48px 每一个全宽的带子上; 统一的节奏是小的直径步子可以辨别出来的原因。
- Let weight carry hierarchy. The 400-to-800 jump between body and heading is the system's main structural signal.
- 保留 letter-spacing 在每个角色上,每个大小都保持零
- Deploy chromatic colour only at whole-band scale, as `{components.section-band-teal}` or `{components.section-band-forest}`.

### 应避免的做法
- Don't add shadows. The system has none, and elevation is expressed by position on the neutral ladder.
- Don't use pure black. `{colors.ink}` is warm and deliberately a few points off it.
- Don't round a band, a section, a masthead or a footer — `{rounded.none}` on full-width chrome is the rule.
- 不得混双牌罗底. `{rounded.xl}` 属于公司指数, `{rounded.md}` 中,将模板打开。
- Don't set a headline in Oracle Sans on a product page or in Georgia on the corporate index — the two registers do not cross templates.
- Don't underline `{components.link-inline}`; `{colors.link}` alone carries the affordance.
- 梯子之间不要添加第四个或第五个锡。它们已经足够接近, 以至于另一步是看不见的 。
- Don't give `{components.hero-eyebrow-rule}` a second colour or a second instance per page; one 40 × 4px gold bar is the whole ornament budget.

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
