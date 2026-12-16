# 收藏与取消收藏

## Sub-features

验证设计系统的收藏操作可持久化，顶栏、工作台与侧栏的收藏入口显示一致。

## How to get to it (user POV)

侧栏“设计系统”找到 Airbnb 卡片，点击书签，刷新，从顶栏“我的收藏”进入详情取消。分别通过侧栏和工作台统计卡查看空态。

## Driving it with Playwright

运行 `python -B $verify favorite`。用 doctor.json 里的 target 定位 .card 及其 button.save。先断言 aria-pressed=false，点击后检查 PATCH 200、数据库 favorite=1 和 resource_changes 编辑记录，刷新仍选中。详情 .packageViewer button.save 取消后检查相反状态、第二次写入、空态文案以及工作台计数为 0。

## Gotchas

风格卡和系统卡可以指向相同详情，收藏对象有区别。只在自动创建的空库执行。缺少 Airbnb 或初始已收藏时诊断失败，不清空真实用户数据。
