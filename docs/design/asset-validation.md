# 设计资产验收合同

从项目根目录运行。使用现有 Python 环境中的 PyYAML、Beautiful Soup，浏览器回归另用 Playwright 和现有非 C 盘 Chromium。Windows 下临时目录和缓存放在项目 .runtime。工具不安装依赖、不改原件。制作流程见[工作流](asset-workflow.md)。

## 可重复执行的检查

v3 双语和样张复测使用 `python -B tools/check_v3_css.py .runtime/css-check.json --chrome $chrome`，仅运行已确认可信的资产。逐章译文与英文主体保持逐行对应，附加导读置于章首。参数页和阅读页的共用说明从对应章节提取，检查英文正文、中文正文、说明和实际计算样式。详见[第三阶段报告](../validation/v3-css.md)。

```powershell
$env:PYTHONIOENCODING = 'utf-8'
python -B tools/designforge_check.py airbnb
python -B tools/designforge_check.py --all
python -B tools/designforge_check.py airbnb --spec content/design-systems/airbnb/specification/DESIGN.md --preview content/design-systems/airbnb/localized/preview.html
python -B tools/test_designforge.py
$chrome = Get-ChildItem 'X:/ToolOrbit/.runtime/cft/chrome/*/chrome-win64/chrome.exe' | Select-Object -First 1
python -B tools/designforge_browser.py --chrome $chrome.FullName
```

[静态检查](../../tools/designforge_check.py)默认使用该系统的 specification/DESIGN.md、localized/DESIGN.zh.md、localized/preview.html。自定义输入仅接受项目内文件，译稿仍取项目版本。只读解析 HTML，不执行脚本。全库以实际目录为准，避免漏掉未被索引的缺稿资产。style.yaml 优先，缺少时查阅本轮风格草稿。

| 退出码 | 含义与处理 |
|---|---|
| 0 | 本次可核对的静态项一致；仍要执行下方适用的浏览器和人工检查 |
| 1 | 至少一项明确失败，先定位输入文件，再修订授权范围内的草稿 |
| 2 | 命令或参数错误，纠正后重试 |
| 3 | 存在缺项、旧格式、待判断的描述差异或检查覆盖不足，不能直接判为全部通过 |

- 支持前置 YAML、重复键、单值引用、译稿 YAML 原值块、基本锚点、色块及风格字段。比较静态 `:root` 下同名颜色或 `--rounded-md` 等字面值。新样张用 `data-token="rounded.md" data-value="14px"` 等明确对应；复合类型引用应保留原始表达式。动态变量、媒体查询、级联与实际渲染另查。短十六进制颜色与等价长值视为相同。纯 Markdown 旧稿缺 YAML 记复核。
- 明确失败包括必需文件缺失、YAML 解析失败、失效引用、值不符或重复锚点。冲突也可能来自不同版本，查明依据前不自动覆盖。只有相邻文字暗示值不一致时记录复核。未覆盖值的数量不能解读为错误数量。
- [浏览器回归](../../tools/designforge_browser.py)专测[统一实验原型](../prototypes/design-systems-lab.html)，用离线临时浏览器和剪贴板替身比较实际写入参数，避免改动用户剪贴板。覆盖三套样本和 Discord 缺稿保护，失败返回非零。它不验证其他模板、系统剪贴板权限或真实用户理解。

## 新版逐项验收

| 范围 | 实际验证方法 |
|---|---|
| 来源与查找 | 用风格名、别名和特征词各查一次，测试无结果。风格归纳与品牌名分开；核对证据、时间、许可和推断标签。 |
| 导航 | 首页无常驻文档栏；全局只含首页、HTML 参数化说明、HTML 化 MD、相关实例。复制为独立操作。检验宽屏固定目录与窄屏跳转、反向定位、当前项和键盘焦点。 |
| 基础参数 | 逐项检查设计理念正反例、配色复制与语义、字体栈和回退、网格断点、间距、圆角、阴影。对照实际计算样式和 YAML，记录状态及视口。 |
| 组件与运动 | 检查悬停、键盘聚焦、按下、禁用和错误反馈。动效可见时自动循环，隐藏暂停、返回恢复，手动暂停优先，可重播。减少动态效果保留静态替代。3D 可拖动、键盘调节、重置，标注依赖、失败降级、性能与教学设定。 |
| 文档 | 英文全文为主，保留原章节顺序、表格、代码与原有导航；可展开中文或并排对照，手机先英后中。中英文逐项核对数值、标识、链接和 CSS，区别原文、导读和机译。 |
| 理解与复用 | 两页都能从现象查术语、从术语看白话和样张。技术推断不能冒充真实实现。共享字段双向跳转，修订注记和原件分离，导出后重读比对。 |
| 复制与缺稿 | 复制含 YAML 的英文项目原文，仅统一平台换行后比对，末尾换行也保留。拒绝写入时可手动复制；缺稿禁用并解释，不用另一版本顶替。 |
| 实例与交互库 | 独立 HTML 无规范也可收录。操作成功、空输入、无结果、修改、恢复、重置。外部内容隔离运行；模拟数据、来源和未验证行为须可辨。 |
| 设备与证据 | 1440、768、375px 检查表格、溢出与焦点；断网验证核心路径，记录浏览器、摘要、操作结果及缺项。沿用[旧版审查标准](预览HTML编写与审查标准.md)检查旧入口，不强制旧稿拥有新版四页。 |

每项按通过、失败、需复核、未测或不适用记录，保留理由。涉及可理解性需真实用户观察。输出分开列出静态报告、运行时证据与人工判断。视觉确认、来源授权、正式发布均独立于脚本退出码。

初次全库结果见[首轮验收记录](asset-audit.md)。

## 第二阶段 · 风格与演示回归

```powershell
$env:PYTHONIOENCODING = 'utf-8'
python -B tools/designforge_style.py "暗色 SaaS"
python -B .agents/skills/designforge-real-template/scripts/sanitize_audit.py content/page-patterns/real-projects/folio-download-console.html
$chrome = Get-ChildItem 'X:/ToolOrbit/.runtime/cft/chrome/*/chrome-win64/chrome.exe' | Select-Object -First 1
python -B tools/test_designforge_phase2.py --chrome $chrome.FullName
```

- 风格名不能只写品牌，检索覆盖别名、标签、摘要和英文描述。分开核对命名依据、静态观察、时序证据与实现技术。无效字段退出 1，无匹配时报告零条。
- 模板逐页核查来源、脱敏映射、样式顺序、数据替身、空态、成功、失败和恢复。静态脚本发现外部资源、缺失插槽、私有路径、凭据模式或词表命中时退出 1，仅显示类别或位置。中间稿和独立教学页可跳过模板插槽，交付完整模板时保留该检查。脚本不解析全部运行时行为，不上传原件或敏感词表。
- 交互演示验证页面切换、单步与单剧本循环的区别、暂停与继续、静置恢复、减少动态效果、重置、找不到目标时的提示、卸载和离线网络请求。自动脚本在临时副本上替换旧引擎，验证旧调用与扫描结果。真实模板的其他入口仍按[逐页清单](../../.agents/skills/designforge-real-template/references/sanitization-and-qa.md)验收。
- 共享引擎或示例源码变化时，先用 `tools/designforge_demo.py` 打包到新的暂存路径，核对后更新示例快照。回归脚本会逐字验证输出，防止演示副本与当前引擎不一致。


### 批量风格细查

先核对归档、英文源稿与上次工作版本哈希。运行五文件检查和平台分批验收后，用 `python -B tools/verify_signatures.py --chrome $chrome` 核对当前 82 套。可拆为七次 `--batch` 后用 `--merge` 合并，同步检查 HTML 摘要。比较封面、主图、动作中间帧、变换序列和帧间差分，检查暂停、继续、参数页及手机减少动态效果。封面亮度平均绝对误差须小于 0.15，亮度差至少 60 的像素须少于 0.05%。动作帧至少 101 个像素的亮度差达到 6。不同摘要只排除完全重复。需看缩略图和动画，复核主题近似、遮挡、截断、对比度及动效是否有意义。
