---
name: designforge-workflow
description: 在 DesignForge 中收录网站或设计资产、从 HTML 提炼 DESIGN.md、按规范制作预览、双向对齐或继续上次设计系统任务时使用。仅验收用 designforge-validation，普通应用开发和纯咨询不启动资产写入。
---

# 设计资产生产与续做

读取[工作流](../../../docs/design/asset-workflow.md)。从仓库根目录执行命令，按用户指定的资产和操作范围工作。

1. 从请求、文件和现有索引识别对象。已有设计系统的制作或续做先运行 `python -B tools/designforge_progress.py <slug>`（替换目录名），查看进度、原件和未提交修改。五文件资产使用 metadata.yaml 的 workflow，旧资产使用 workflow.yaml。仅旧资产没有记录时执行一次 --init。续做时比较保存的摘要，已变化的输入使相关旧结论失效。若无法唯一定位对象，列出候选，不猜测覆盖。
2. 确定依据。用户确认的样张优先走 HTML → 规范，用户指定的规范优先走规范 → HTML。两者都改过且未指定优先级时走对照，列出冲突和可逆草稿。网址或截图先归档证据。只做本次需要的阶段。
3. 按以下分工组合技能。只处理请求覆盖的环节，独立案例不创建品牌目录。
   - 归纳风格、搜索风格、识别效果时读[风格分析](../designforge-style-analysis/SKILL.md)。收录设计系统时先完成该阶段，再交给[设计编写](../designforge-authoring/SKILL.md)制作样张与规范。
   - 真实项目抽取、脱敏、业务 Mock 与风格插槽读[真实模板](../designforge-real-template/SKILL.md)。先核对源项目和离线手动路径，再交接演示。
   - 只做交互演示、功能组织案例、参数讲解或已有模板加剧本，直接读[交互演示](../interactive-demo/SKILL.md)。输入为真实项目且要完整演示时依次执行抽取、脱敏核验、演示、回归。
4. 交付前读[验收技能](../designforge-validation/SKILL.md)并运行适用检查。涉及独立四入口、五文件或新版封面时执行 [v3 交付验证](../designforge-verification/SKILL.md)，分别报告静态、浏览器和人工结果。不要把待确认的视觉偏好、参考品牌与衍生设计的差异当成可以自动覆盖的错误。
5. 制作或续做时按工作流记录证据、受影响步骤、阻塞和下一步。只读审查不写进度。汇报已实现、已验证、缺口和可打开路径。不得自动发布或另行安装技能。
