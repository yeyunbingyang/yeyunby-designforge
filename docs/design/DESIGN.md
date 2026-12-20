# Yeyunby DesignForge — Product UI Design System

## 设计系统详情

风格名为列表与首页主标题，品牌次之。封面完整展示 1440 × 900 的独立首页。平台工具栏承载收藏、手机宽度、全屏、独立打开与下载，页面内部只保留首页、HTML 参数化说明、HTML 化 MD、相关实例四个入口。英文规范默认显示，可切换中文或中英对照。参数和正文按章节双向定位。

七批新增副本保持同一阅读结构。场景示意使用对应配色绘制本地 SVG，商业字体缺失时回退到系统字体。品牌摄影、精确动效及缺少依据的响应式方案仍需人工核验。教学布局、阴影、动效和 3D 值不写入品牌主稿。

## Product character

DesignForge is a professional research workspace for discovering, comparing and managing UI design knowledge. The interface uses a focused dark workspace rather than a promotional landing-page aesthetic. Information hierarchy, resource previews and research context take priority over decoration.

## Theme

- Theme: dark.
- Background: deep navy (#0b1220) with restrained radial depth.
- Sidebar: near-black navy (#0a111e), separated by a subtle border.
- Main surfaces: layered navy panels (#0f1a2a and #19273b).
- Primary accent: soft mint/teal (#8bdcc3).
- Secondary accent: pale mint (#b8f1df).
- Main text: cool off-white (#e8edf5).
- Secondary text: blue-gray (#91a0b6).
- Muted text: slate (#718198).
- Borders: low-contrast cool gray with transparency.
- Avoid bright neon gradients, excessive glow and decorative glass on every surface.

## Typography

Use Inter where installed, with Noto Sans SC and system sans-serif fallbacks. Headings use medium or semibold weight and tight tracking. Body text uses readable line height. Small uppercase eyebrow labels may use increased letter spacing. Code and technical values use a monospace font stack.

## Layout

- Desktop workspace uses a fixed-width left navigation rail and a flexible main content region.
- Sidebar baseline width: 248px.
- Top bar baseline height: 66px.
- Main content max width: approximately 1180px.
- Main content desktop padding: 42px horizontally.
- Use a 4px spacing base; common gaps are 8px, 12px, 16px, 24px and 32px.
- Resource grids adapt to viewport width; avoid fixed card widths that overflow.
- At narrow widths, collapse the sidebar to an icon rail and reduce page padding.

## Surfaces

- Use subtle borders and restrained tonal separation.
- Cards use dark layered surfaces with 12–14px corner radii.
- Interactive cards may rise slightly on hover and strengthen their border.
- Keep reading content, source text and code previews on high-contrast surfaces.
- Avoid applying blur or translucency to every card.

## Interaction

- Navigation must expose active, hover and keyboard focus states.
- Hover transitions should be brief and restrained.
- Use visible loading, empty, error and success feedback for real data operations.
- Do not present placeholder modules as completed features.
- Respect prefers-reduced-motion by minimizing or removing nonessential transitions.

## Responsive behavior

- Wide desktop: full sidebar and four-column resource grid where content permits.
- Medium width: two-column resource grid.
- Narrow width: compact icon rail, single-column content cards and reduced page padding.
- Ensure text, navigation and preview controls remain accessible at 320px width.

## Product rules

- The platform is one unified application. Business modules share the same shell and navigation.
- Resource metadata must distinguish original source, translated copy and generated preview.
- Do not fabricate resource counts, live status or research results.
- External HTML and code examples must be isolated from the host application.

## 品牌预览（评审稿）

[设计系统预览](../product/design-systems-preview.md)延续工作区外的品牌视觉。首页以主视觉为主，内容页采用章节目录和阅读区。

英文规范为阅读主体，宽屏对照左英右中，窄屏逐章先英后中。

风格名作为品牌预览主标题，品牌退为来源标识。参数与英文规范共用风格摘要和对应说明，保留原文与评审建议的区分。

[交互演示工坊](../prototypes/interaction-workshop.html)以浅色画布区分样张和操作区，窄屏按观察对象、参数、操作提示顺序堆叠。浮动剧本面板在用户操作时暂停，不修改宿主主题。

## 第四阶段统一平台

方案 E 使用白色画布、#222 正文、#646464 辅助文字和 #e8e8e8 细边。品牌与搜索使用 #ff385c，交互文字与焦点使用 #c71842，浅红底为 #fff0f3。卡片半径 25px，内留 9px，封面半径 17px，阴影向下偏移 4px、模糊 16px。桌面侧栏 210px，1150px 及以下为 194px，可收至 74px，900px 以下改抽屉。工作台以四个真实指标、三张精选风格封面和样张目录为主。插画只用于风格导览，独立设计系统列表使用归档的 WebP 封面。所有资源网格默认三列，行距 30px、列距 24px；1150px 及以下为双列，740px 及以下单列。详情内只有四个导航项，复制操作在标题旁。规范阅读区沿用英文前置字段中的画布色、文字色和主色，缺值回退到平台配色。


### 设计系统图鉴 · 首屏

首页以风格名为主标题，品牌为辅助索引。根据内容选择摄影全幅、左侧画板、上下横幅、网格、报刊或居中产品等构图。缩小至列表卡片仍须分辨主体。优先画出场景中的工作对象与状态，例如预算分桶、持仓占比或账单行。金融类避免共用同一折线，同类品牌并排检查。将摄影主体保留在文字安全区外，深底叠文使用遮罩。封面由离线首页在 1440 × 900、像素比 1、初始静帧截取。


### 设计系统统一入口

侧栏保留一个设计系统计数。标题旁使用分段按钮切换风格与资源，排列方式位于右侧。窄屏下把分段按钮移到标题下方并等宽展示。两种视图保持封面和详情一致，风格视图显示标签与总结。


### 在线展示模式

与本地管理模式共用版式和交互。侧栏在原资源状态位置显示在线资源库，沿用原刷新按钮。收藏只影响当前浏览器，受限时提示本地存储不可用。

## 设计系统首页 · 第四阶段

首屏围绕各品牌的任务组织构图、文字和动态反馈。白板使用投票便签，技术页面展示节点关系，音乐页面结合唱片、曲目与播放状态。首屏保留风格名与四入口，参数说明独立阅读。封面取自同版首页，动效保留稳定起始画面，尊重减少动态效果设置。

## 资源分类展示

页面模板以可独立复用的一个页面为单位，空目录隐藏筛选和布局开关。包含多模块、跨页面操作的系统归入演示实例，即使以单 HTML 交付也沿用此分类。卡片保留各实例真实界面和主题，取 1440×810 桌面首屏，避免统一占位图。
