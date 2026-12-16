# 设计系统四入口与最近浏览

## Sub-features

从精选风格阅读规范、在参数和原文间跳转、查看相关实例并复查最近浏览。

## How to get to it (user POV)

工作台“精选风格”打开 Airbnb。由“HTML 参数化说明”配色区进入文档，对照后点击词元回参数，再由“HTML 化 MD”和“相关实例”进入对应页。返回首页，从侧栏进入最近浏览并刷新。

## Driving it with Playwright

运行 `python -B $verify detail`。在 .packageViewer iframe 内核对 .hero h1 和 nav button 的顺序。参数页应有十个 article section 和真实可见色块。点击第二章的 .binding button，验证默认英文被选中。点击“中英对照”后首个 .md .parallel 有 .original 和 .cn 两列。点击 #md1 .binding button 回到配色章节并获得焦点。实例 iframe 的 sandbox 必须为 allow-scripts，关联搜索恢复案例可见。最近浏览刷新后核对界面和 df.recent 的同一条 ID。

## Gotchas

每条路径使用全新浏览器上下文。缺少英文、中文、词元引用或关联实例时失败。页面可达不代表所有原文和译文均已核验。
