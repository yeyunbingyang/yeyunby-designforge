---
name: interactive-demo
description: 将设计术语、参数对比、特殊动效、组件状态、功能操作或异常恢复做成离线可交互演示。适用于原课件引擎、模拟鼠标、单步讲解、重播和多剧本巡演。直接制作独立演示无需品牌规范或完整项目，真实项目抽取先交给 designforge-real-template。
---

# 交互演示

目标是让用户亲手完成一次操作，理解改变哪个条件会产生什么结果。独立 HTML、已脱敏项目模板和设计系统相关实例都可以使用。

## 制作

1. 写出目标、初态、用户输入、状态变化、可见反馈、失败与恢复、重置后的状态。参数演示让同一对象只改变一个值；功能案例保留用户已选条件。术语说明用中英文名称与白话解释。区分观察证据和教学设定。
2. 先让真实控件手动可用，再让剧本操作同一控件。只在可信、脱敏、无外联的离线副本上挂载。禁止在真实账号、联网业务页或未经审查的脚本上执行自动点击。模拟状态只存于本地页面，未知请求显式失败。嵌入宿主时使用独立 sandbox iframe，最小化脚本权限，不能访问宿主数据。
3. 对照[双场景示例源码](assets/workshop.html)编写 HTML。页面内保留一次 `<!-- DESIGNFORGE_DEMO_ENGINE -->`，放在业务 DOM 之后、初始化演示代码之前。调用 `window.DesignForgeDemo.mount(config)`。构建器从[共享引擎](../designforge-real-template/assets/courseware-engine.js)内联代码，原路径及 DesignForgeCourseware 接口继续兼容。
4. 从仓库根运行 `python -B tools/designforge_demo.py docs/prototypes/<新名称>.html --source <项目内源页>`。省略 source 会打包示例。只输出新文件，不会替你移除外链、提取真实项目、替换敏感数据或覆盖旧稿。
5. 独立演示执行 `python -B .agents/skills/designforge-real-template/scripts/sanitize_audit.py --skip-hooks <输出文件>`；真实模板不跳过插槽。按[验收合同](../../../docs/design/asset-validation.md)离线走查。需要归档时记录实例 ID、关联对象、剧本、证据和结果；没有 DESIGN.md 也可交付。

## 接口约定

- 默认按 body 的 data-page 选择当前页，无值时为 home。scenarios 是按页面键分组的数组，每项含 name、steps。每步 sel 为作用域内选择器、元素或返回元素的函数，tip 说明操作意图。默认点击；value 修改表单并触发 input 和 change；act(el) 用于自定义本地操作，可返回 Promise。异步操作自己处理取消和超时，不得在回调中保留真实请求。
- root 指定演示容器。跨页导航也要在其中。pageLabels、pageNavOrder、navSelector 用于多页巡演。defaultMode 支持 page-all、single、tour。独立演示按目标安排一组或多组，完整真实模板每个业务页覆盖 2–3 组有意义的流程。
- autoPlay 默认开启。只演示单步时设 `autoPlay: false`，用 `next()` 或“单步”逐个推进；single 表示循环同一剧本。进入视区播放，离开视区或隐藏标签暂停。点击、按键或滚轮让位，默认静置 7 秒后恢复；手动暂停一直保留。减少动态效果时初始暂停，可单步。onInit 初始化，onReset 恢复场景，必须实际实现业务状态重置。实例提供 pause、resume、next、reset、replay、destroy。缺目标默认等 2500ms，超时停在该步，不能继续假装成功。
- 验证真实点击与键盘、暂停中断、用户接管、参数回退、重播、切换剧本、无结果恢复、窄屏、减少动态效果、离线请求和卸载。用户只要实例时，勿扩写为整套设计系统。
