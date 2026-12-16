# 关联案例与演示工坊

## Sub-features

体验一次无结果后的条件恢复，验证不同入口、全屏与隔离预览。

## How to get to it (user POV)

从设计系统列表的 Airbnb 进入“相关实例”，点击“搜索无结果时保留条件”，再进入“交互演示工坊”。分别从侧栏“交互案例”和“演示实例”复核同一对资源。

## Driving it with Playwright

运行 `python -B $verify demo`。核对标题与两个 /asset/ 地址。点击“全屏预览”，从 .viewer.full iframe 使用 #tabSearch、#six 和 #find。确认 #result 显示“没有适合 6 人的房源”。点击 #recover，核对“找到 1 间小屋 · 湖畔 · 本周末 · 4 人”。退出全屏后 .viewer.full 消失。

## Gotchas

案例标题与 Markdown 正文各有一个 h1，使用精确的可访问标题。工坊内房源是产品自带模拟数据。缺少关联、工坊或目标控件时报告失败，禁止直接调用 iframe 内部函数。
