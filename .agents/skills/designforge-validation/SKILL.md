---
name: designforge-validation
description: 验收 DesignForge 设计系统、批量查缺、核对 HTML 与 DESIGN.md、YAML、双语资料或浏览器交互时使用。支持只读报告，不负责修改规范、安装技能或发布资源。
---

# 设计资产验收

涉及 PRD v3、五文件交付、扁平化迁移验收、独立四入口或真实首页封面时，转入[交付验证](../designforge-verification/SKILL.md)。核对旧目录和实验原型时使用下列流程。

先读[验收合同](../../../docs/design/asset-validation.md)。从仓库根目录运行，按范围选择。

- 单项执行 `python -B tools/designforge_check.py airbnb`，将示例替换为目标目录名。非默认草稿通过 `--spec` 和 `--preview` 明确指定，避免拿旧样张验收新稿。
- 全库执行 `python -B tools/designforge_check.py --all`。保留缺稿、缺译、无样张的目录。分开报告失败、需复核和未覆盖字段。
- 统一实验原型另跑 `python -B tools/designforge_browser.py --chrome "非系统盘的浏览器可执行文件"`。其他页面按合同走查对应 DOM，不能把固定原型结果移作其他资产证据。未知 HTML 仅作静态检查。
- 风格元数据执行 `python -B tools/designforge_style.py`。真实项目模板先用 [静态审计](../designforge-real-template/scripts/sanitize_audit.py) 检查目标 HTML，独立教学演示才使用 `--skip-hooks`。再按[验收合同](../../../docs/design/asset-validation.md)验证当前页面。共享引擎回归执行 `python -B tools/test_designforge_phase2.py --chrome "非系统盘 Chromium 路径"`，不能代替其他成品的逐项走查。
- 退出码、实际路径和差异值写入报告。自动通过不等于视觉、授权、翻译或发布审核通过。只要求检查时不写资产，不用重生成消除差异。需要修订时回到[生产工作流](../designforge-workflow/SKILL.md)。
