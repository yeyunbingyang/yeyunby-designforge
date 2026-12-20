# DesignForge Component Guidelines

| Component | Purpose | States / behavior |
| --- | --- | --- |
| 五文件详情 .packageViewer | 隔离展示同版 index.html | 加载、出错、390px 手机预览、全屏、收藏及下载。沙箱仅允许脚本 |
| 真实封面 .homeCover | 工作台和两类列表共用 cover.webp | 保持首屏宽高比，以风格名标识资源 |
| 副本教学实例 .case | 分类及收藏筛选 | 保留分类、空结果恢复、筛选收藏、重置。页面内示例独立于平台收藏 |
| App Shell | 白底工作区、侧栏与顶部搜索 | 胶囊搜索、侧栏折叠、当前路由、可见焦点 |
| Card / Block / Browse | 工作台与资源库共用融合卡片 | 网格内嵌圆角封面，风格摘要最多两行，列表保留全文 |
| Cover / Save / Empty | 复用共享封面、收藏和空状态 | 封面失败回退，收藏悬浮于网格封面右上角，筛选无匹配可重置 |
| Sidebar | Global navigation | Default, hover, active, keyboard focus, compact |
| Top Bar | Breadcrumb and global actions | Default, search action, responsive |
| Dashboard Hero | Product introduction and primary context | Static content, responsive heading |
| Module Card | Navigation to a business module | Default, hover, focus, active navigation |
| Module Placeholder | Honest entry state for planned modules | Ready shell, future integration notice |
| Resource Card | Future resource list item | Loading, default, hover, selected, archived |
| Preview Frame | Isolated HTML / image / code preview | Loading, loaded, blocked, error |
| Search and Filter | Resource discovery | Idle, searching, selected filters, empty results |
| Task Status | Research/import/generation feedback | Queued, running, success, failed, cancelled |

## Shared behavior

- Use semantic buttons and links. A clickable card must have a clear accessible name.
- Keyboard focus must be visible and must not rely on color alone.
- Navigation uses a persistent active indicator.
- Async actions expose pending, success and failure states.
- Failed submissions retain user input and provide a retry path.
- Dialogs trap focus while open, close on Escape where appropriate and restore focus to the trigger.
- Reduced-motion preferences suppress nonessential transforms and transitions.

## Resource previews

- External HTML must run in an isolated iframe or equivalent sandbox.
- Provide a clear source label and license information near code or asset previews.
- Preview errors must not hide the original resource file or download action.
- Never treat a static screenshot as proof that an interactive example works.

## 预览控件（评审稿）

[控件与验收](../product/design-systems-preview.md)涵盖四项导航、全局复制、术语解释、可调样张和分段搜索。

动效进入视区自动循环，可暂停、继续和重播。双语切换保留英文目录与原文复制。

风格查找支持多词检索。章节与样张互跳，修订说明仅改变会话草稿，导出与原文复制分开。

交互演示控制台支持本页连播、单剧本循环、跨页巡演。单步执行后保持暂停，手动暂停优先于静置恢复。重置回调恢复本地场景。演示失败需要明确反馈并停在当前步骤。接口与示例见[交互演示技能](../../.agents/skills/interactive-demo/SKILL.md)。

## 第四阶段组件

- 全局搜索支持 Ctrl / Command + K，回车查询。书签使用独立按钮，写入时锁定，失败时保留原值。
- 设计系统标题旁切换风格与资源视图，网格与列表独立切换。两种视图共享收藏和详情路由。AI 归纳标明待复核。风格入口对应的系统缺失时仍可进入独立资料。
- 参数与阅读目录桌面吸顶、窄屏横向滚动。用户偏好减少动态效果时教学动画默认暂停。
- 交互样张使用沙箱内嵌文档，可重置、切换手机宽度和全屏。英文缺失时禁用复制，剪贴板被拒绝时可手动选取。


### 风格主视觉与参数演示

首页主视觉可点击、按回车或空格进入对应实例。暂停按钮在主视觉外，避免触发实例。进入视区启动，离开、切换页面或隐藏标签时暂停或释放资源。系统要求减少动态效果时显示静帧。参数页复用同一场景，可试调时长、缓动和重新播放。实例独立维护选项、调节、校验、恢复、提交、撤销和重置。演示中的数值为本地教学数据。


### 在线展示复用约定

沿用外壳、筛选与详情组件。共享层 `components/library.tsx` 提供 Save、Cover、CopyText 和 Empty，`services/api.ts` 统一调度本地与静态数据源。在线刷新只重新请求索引。文件内容摘要变化时重新加载预览。通过 `npm run lint` 限制业务面板重复定义共享控件、直接请求、直接写剪贴板、内联样式和重复全局标签。存量详情页与动态参数示例保留 2 处和 10 处动态样式计数，新增违规阻止构建。

## 设计资产首页组件

独立 HTML 复用原四入口导航和规范内容。第 2 至 9 批的场景容器 .exhibit 由 #sceneSwitch 控制，异形图像的裁切区域必须保留按钮命中范围。首批分别验证投票、节点选择和播放器。三套基准沿用原组件。

## 页面模板与演示实例

页面模板没有单页时显示收录范围及「查看完整系统演示」链接。已有模板但筛选无匹配时仍提供清除筛选。演示实例卡片将工作台名称和品牌分行展示，沿用原有收藏及沙箱预览。复用 Cover 组件，按实例 cover_id 加载实拍缩略图。
旧工作台在 Preview 内使用独立临时存储、内部路由和离线请求解析地址。保留 allow-scripts 沙箱，不授予同源权限。重置销毁该次预览状态。
