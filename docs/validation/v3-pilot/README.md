# PRD v3.0 三套副本验收记录

2026-12-14 · 结论为可本地体验，发布待复核。仅迁移下列三套。选择“相关实例”即可操作演示。

| 独立预览 | 交互路径 | 内嵌字段一致 | 实测样式一致 | 资产检查原始记录 |
| --- | --- | ---: | ---: | --- |
| [Airbnb](../../../content/design-systems/airbnb/index.html) | 湖畔 6 人无结果，恢复为 4 人 | 264 | 57 | [airbnb.json](airbnb.json) |
| [Linear](../../../content/design-systems/linear.app/index.html) | 筛选未完成并勾选任务，进度变为 2/3 | 210 | 52 | [linear.app.json](linear.app.json) |
| [Dell 1996](../../../content/design-systems/dell-1996/index.html) | 更换内存并增配屏幕，报价变为 1969 美元 | 259 | 41 | [dell-1996.json](dell-1996.json) |

## 迁移范围

原始 HTML 和三套各八份历史文件与[归档清单](../../sources/designforge-v3-originals/sha256.json)逐一相符，保留原路径。排除新增的 15 个交付文件，原有 682 个文件的路径与内容组合摘要仍为 `3261ef6b7a7a18f1c3edbc90491b6056239acb6300c01c72dff356436ecd6580`。下载包每套仅含一个目录下的五文件。

Airbnb 副本将 14px 圆角的说明引用由 rounded.lg 校正为 rounded.md，中文副本同步并修正层级术语。Linear 副本调整中文卡片描述。Linear 与 Dell 1996 的英文稿沿用原文。交互示例使用本地演示数据。

## 实测证据

- designforge-verification 分别退出 3，三份原始记录均无明确错误。记录含每个文件的 SHA-256、未覆盖项和静态扫描提示。Chromium 158.0.8127.88 走查 1440、768、375 像素宽度的四入口，默认英文正文合并空白后与主稿一致。1440 × 900 首页和独立封面的 RGB 平均绝对差均为 0/255。SQLite 副本每套匹配五个文件。
- 动态渲染导致静态扫描未识别标题、导航和部分参数。以上原始记录中标记为未测的平台路径由 verify-designforge 独立验证。全量运行 `7424a828a6aa` 退出 0，passed 和 cleanup 均为真，独立测试进程已回收。catalog、favorite、detail、demo、packages 均通过。两类卡片封面、详情 HTML、下载 ZIP 内容与磁盘一致。详细截图和轨迹保存在本机 `.runtime/verify-designforge/7424a828a6aa/`。元数据里的 `44e7b7ffd2c5` 为较早的 packages 单项验收。
- 离线补测三套的手动复制回退、自动播放、离屏暂停、手动暂停优先、重播、3D 旋转与减少动态效果。剪贴板自动写入使用替身，浏览器权限拒绝时核对文本框全文。平台以独立数据库副本重建索引，核对 176 项资源和 705 份文件。85 套四入口兼容检查无脚本错误，其余 82 套未迁移。

## 仍待复核

内嵌字段比对和浏览器样式抽查不能覆盖所有描述、断点、视觉判断和中英翻译语义。来源授权和最后核验时间仍未确认。三套保持 review，未发布，未切换主数据库。

## 复测

从项目根目录使用 [资产验证技能](../../../.agents/skills/designforge-verification/SKILL.md) 的环境，逐套运行 `python -B tools/designforge_verify.py <slug> --database .runtime/v3-pilot/preview.db --chrome $chrome --json`。数据库路径指向本机已重建索引的副本。另运行 `python -B .agents/skills/verify-designforge/scripts/verify.py all` 从空库复测平台。若只需兼容走查，预览运行时执行 `python -B tools/check_platform.py --port 5183 --chrome $chrome`。
