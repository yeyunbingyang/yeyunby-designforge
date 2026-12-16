# 搜索与筛选

## Sub-features

用组合词找到品牌，验证网格、列表、分页、搜索无结果后的恢复和风格与系统的关联。

## How to get to it (user POV)

工作台点击“设计系统”统计卡，在标题旁切换“风格视图”。任意页面按 Ctrl+K 使用全局搜索。

## Driving it with Playwright

运行 `python -B $verify catalog`。通过 .metrics 下的 /design-systems 链接进入列表。确认第一页有 16 张卡片，点击“下一页”后 URL 包含 page=2 且首项变化。切换“列表”，在“筛选资源”填入随机无结果词，点“清除筛选”恢复网格。切换到风格视图，搜索“暖纸 陶橙”，打开 Claude 并核对风格名。返回后核对组合搜索和视图。打开 /styles?q=Airbnb&view=list 核验兼容跳转。按 Ctrl+K 确认焦点，输入 Airbnb 并回车，核对合并后的唯一卡片指向诊断得到的系统 ID。

## Gotchas

搜索有 180ms 防抖，要等真实结果。切换视图会重置页码。目录不足两页、缺少 Claude 或 Airbnb 关联风格，均不能证明此路径。
