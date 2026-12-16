---
name: designforge-style-analysis
description: 在 DesignForge 中根据网页、截图、视频、HTML 或设计规范归纳风格名、别名、检索标签与适用场景，从特殊效果识别中英文术语及证据。按风格查找时仅检索，不启动页面生成。
---

# 风格分析与检索

由[主工作流](../designforge-workflow/SKILL.md)的 style 阶段调用，也可单独执行。用户只问名称、相似风格或术语时直接回答或查询，不写资产。

1. 从具体浏览任务出发。记录来源、画面区域、设备与状态。截图只能证明静态表现；录屏可证明时序；DOM、样式和代码才可支持具体实现。优先保留原有来源记录，未知许可证、字体或参数不补猜。
2. 分开观察底色与强调色、字体层级、栅格和留白、形状与材质、组件反馈、动效与空间关系。用至少能区分相邻风格的具体可见特征命名。品牌单列，避免仅用品牌、产品类别或“高级感”。一句话说明哪些选择造成了什么体验，明确不适用场景。
3. 特殊效果先写“触发 → 可见变化 → 结束或恢复”，再给中英文名称、别名、白话解释与置信依据。区分通用术语、描述性标签、推断实现。不能确认名称时保留现象。功能组织案例另记任务、入口、信息层级、失败路径；请求体验再调用[交互演示](../interactive-demo/SKILL.md)。
4. 收录时在对应资产的 style.yaml 保存单条资料。保留已有字段与人工改动，已发布版本另建评审稿。格式见下例。与[现有草稿](../../../docs/product/design-system-style-drafts.yaml)合并读取时，资产目录内单条记录优先。归纳只标为 draft 或 review。
5. 在项目根运行 `python -B tools/designforge_style.py --file content/design-systems/<slug>/style.yaml`。再用无品牌的短语、别名、英文词、不同大小写和不存在的词测试。检查命中是否可区分，不用重复关键词提升命中。工具只校验基础字段和查找，证据与术语仍需审阅。继续制作时把同一名称和摘要交给[编写技能](../designforge-authoring/SKILL.md)。

```yaml
status: draft
brand: 示例品牌
styleName: 浅底细线的密集表格风
aliases: [轻量数据台, Light data grid]
tags: [白底, 细分隔线, 表格, 批量选择]
summary: 行间细线与固定表头帮助用户在长列表中跟踪当前列。
overview: Thin row dividers and a pinned header keep columns legible in long lists.
suitableFor: [库存管理, 订单核对]
limitations: 不适合强调大幅图片的展示场景
evidence:
  - source: 资产目录内可追溯的来源编号
    observation: 滚动行列表时列头保持可见
effects:
  - name: Sticky header
    zh: 吸顶表头
    trigger: 向下滚动列表
    explanation: 表头停在顶部，方便核对每列含义。
    basis: 录屏观察
    implementation: 待核验
```

检索例子：`python -B tools/designforge_style.py "留白 卡片"`。多个词共同匹配，可返回不同品牌。当前工具只查询已有归纳，不自动给未分析的资产贴标签。
