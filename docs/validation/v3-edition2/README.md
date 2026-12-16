# 设计系统首页与动效验收

2026-12-14 · [打开 85 套离线图鉴](gallery.html)

## 已实现

保留 Airbnb、Linear、Dell 1996 的基准文件。其余 82 套分七批更新，在统一四入口下使用 13 种布局配置、82 个主视觉场景和对应动作，含 19 套[摄影资料](../../sources/designforge-v3-originals/edition2/photos.json)。案例和动作是依据场景编排的教学演示。静态封面截自实际页面。动态控制、主标题和复制按钮保留在 HTML 内。离线图鉴不需要后端，平台测试使用隔离 SQLite。

## 已验证

| 检查范围 | 结果 | 证据 |
| --- | --- | --- |
| 原稿和规范 | 697 项基线摘要不变。精修前后 82 套的两个 Markdown 文件均未改变 | 原稿哈希由 migrate_v3.check_originals 复核 |
| 五文件与索引 | 85 套共 425 个当前文件匹配，缺失和过期均为 0。平台下载包逐个比对 | 同目录各品牌 JSON、平台包事件 |
| 规范对齐 | 82 套浏览器中的默认英文正文合并空白后与主稿一致。内嵌字段核对 17,597 项，差异 0。纯静态匹配 0 项，浏览器计算样式实际核对 4,049 项 | 每套 JSON 中的 evidence |
| 章节与译稿 | 805 个章节、17,063 行、35,793 处技术值校对记录。中文草稿 9,163 行，保留英文 7,900 行，含表格、代码和无法可靠对齐的段落。235 行记录了回退 | [逐章结果](chapters.json) |
| 首页与参数动效 | 82 套离线自动播放、暂停、继续、动作匹配、390px 减少动态效果均已测。首屏和封面的亮度平均绝对误差最大 0.061/255 | [帧与动作摘要](motion.json) |
| 差异检查 | 3,321 对封面、主视觉首帧与中间帧、变换序列和变化区域摘要无完全重复。并排查看首屏，针对造型近似、文字遮挡和主体过小做了修订 | [浏览图鉴](gallery.html) |
| 平台 | 七批 rollout 与 library 覆盖 82 套。两类列表、四入口、章节跳转、中英对照、参数异常恢复、提交、撤销、重置、收藏、最近浏览、独立打开和包下载已验证。Miro 与 Mercury 最后单独复跑 | [逐套事件索引](platform.json) |

平台截图索引相对项目下的 `.runtime/verify-designforge/`。各次验证均检查通过标记、清理状态和服务进程回收。日常数据库未切换到此次隔离库。

## 仍需复核

五文件静态检查返回 3，85 套处于待复核状态，明确错误 0。动态生成的导航、样式和章节需要结合浏览器证据判断。自动检查无法保证每条译文语义准确、每种动效都满足审美预期或所有来源已获再发布许可。第七批正文型规范仍需确认节选参数的完整性。保留 review 状态。

## 复测

从项目根目录执行。将临时路径和缓存设在项目的 `.runtime` 内，用非系统盘 Chromium 指定 `$chrome`，用 `$db` 指定已建立索引的隔离 SQLite 文件。平台验证使用自身的临时数据库。批次可选 1 到 7。

```powershell
python -B tools/designforge_verify.py --all --database $db --json
python -B tools/designforge_verify.py miro --chrome $chrome --database $db --json
python -B tools/verify_signatures.py --chrome $chrome
python -B .agents/skills/verify-designforge/scripts/verify.py rollout --batch 3
python -B .agents/skills/verify-designforge/scripts/verify.py library
```
