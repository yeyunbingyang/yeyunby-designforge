# DesignForge PRD v3.0 · 82 套迁移与验收

2026-12-14 · 七批五文件迁移已完成，平台自动验收通过，资产待人工复核。三个基准系统的文件保留原样。旧版兼容目录与工作流文件保留在原路径，下载包只含同一目录下的五个核心文件。

## 交付与证据

- [原稿清单](../../sources/designforge-v3-originals/rollout/originals.json)共覆盖 697 个迁移前文件，含三套基准的全部文件。新增 82 套各八份原始资料共 656 份，已另行逐字节归档。见[批次表](../../sources/designforge-v3-originals/rollout/batches.json)和[基准验收](../v3-pilot/README.md)。
- 第 1 至 6 批共 72 套沿用原始英文及中文文件。第 7 批 10 套英文稿保留原正文，在副本增加从正文提取的 YAML 参数，中文稿文末同步附加参数块。第七批副本的换行统一为 LF，去掉新增前置块并统一换行后，英文正文与原件逐字相同。此批的键名、颜色角色及组件选样属于整理结果，部分规范只选取一种标题样式和一个按钮样例。
- 统一平台预览库与原日常数据库分离，沿用现有资源 ID。重建索引后核对 176 个资源、1115 份文件和 506 条历史映射，全库 85 套共 425 个核心文件摘要一致，无缺件或过期。重建后从预览平台逐套下载并对照磁盘字节。
- 每套单独运行 designforge-verification，退出码均为 3，明确错误为零。实际检查 17597 个内嵌字段和 4049 个可测 CSS 样式。Chromium 158.0.8127.88 在 1440、768 和 375 像素宽度走查四入口，在桌面检查原文、语言切换、复制替身及拒绝后的手动复制。英文正文合并空白后与各自规范一致，1440 × 900 实际首屏与封面平均像素差均为 0/255。另逐套补测自动播放、离屏暂停、手动暂停保持、重播、3D 键盘调整、减少动态效果和评审草稿下载。
- verify-designforge 的 rollout 在七个独立空库中逐套核对两类列表检索、封面、沙箱内同版 HTML、手机宽度、八条共享说明、章节双向定位、中英对照、全屏实例、收藏筛选恢复、重置、ZIP 清单和字节。library 运行编号 `2bc7c1fd7c75`，逐套补查来源版本、品牌、别名、标签、收藏与取消、最近浏览和独立窗口。五条既有回归路径分别通过。测试库和测试进程均已回收。
- [逐套平台记录](platform.json)给出资源 ID、两类平台运行编号、关键词及截图位置。本机证据目录为 `.runtime/verify-designforge/`。下表各单套 JSON 为资产技能原始结果，保留单项检查时的未测说明。动态页面标题、四入口、参数和平台操作应结合浏览器实测及平台记录判读。

## 仍需复核

没有自动发布。许可和来源核验日期未确认，机器初译及原文保留段落未逐句校订。技术值核对不代表所有用途和英文描述已人工确认。缺字体时使用本机回退字体。新增系统沿用三套基准的阅读框架，按主题配置本地示意图和示例数据，相关实例共用分类、收藏、空状态恢复交互。摄影效果、逐品牌专属功能和精确响应式行为仍需视觉及业务复核。教学网格、阴影、动效和 3D 演示不作为品牌原文参数。

静态扫描另报 7 处邻近值。对照下列英文稿上下文后保留原值。

| 资产 | 位置 | 核对结果 |
|---|---|---|
| Binance、Nintendo 2001、OpenCode | 第 505、536、227 行附近 | 1px 表示边框或分隔线宽度，颜色由 hairline 系列变量指定 |
| Replicate | 第 518 行 | 3px 为聚焦环宽度，ring-focus 是颜色 |
| Mintlify | 第 775 行 | 16px 表示图标尺寸，steel 用于图标颜色 |
| HP | 第 534、544 行 | 48px 分别对应下一行的图标和另一轴的内边距，md 与 xxl 保持 16px 和 32px |

## 复测

按[资产验证技能](../../../.agents/skills/designforge-verification/SKILL.md)配置 Chromium 后运行 `python -B tools/designforge_verify.py figma --database .runtime/v3-pilot/preview.db --chrome $chrome --json`。更换目录名可独立复测。按[平台验证技能](../../../.agents/skills/verify-designforge/SKILL.md)运行 `rollout --batch 2` 和 `library --batch 2`，也可用 `--only figma` 指定单套。


## 第 1 批 · 12 套

平台验收编号 `c6b554b83509`。下表的资产报告包含五个文件的摘要和单套检查记录。

| 离线预览 | 风格 | 字段 | 样式 | 平台 | 资产 |
|---|---|---:|---:|---|---|
| [1win](../../../content/design-systems/1win/index.html) | 炭灰荧绿密集面板 | 177 | 31 | 通过 | [待复核](1win.json) |
| [Airtable](../../../content/design-systems/airtable/index.html) | 白底彩色模块编排 | 233 | 56 | 通过 | [待复核](airtable.json) |
| [Al Jazeera](../../../content/design-systems/aljazeera/index.html) | 橙色点题的多栏新闻版 | 226 | 45 | 通过 | [待复核](aljazeera.json) |
| [Apple](../../../content/design-systems/apple/index.html) | 白场留白产品画廊 | 222 | 52 | 通过 | [待复核](apple.json) |
| [Binance](../../../content/design-systems/binance/index.html) | 黑金高对比行情台 | 270 | 54 | 通过 | [待复核](binance.json) |
| [BMW](../../../content/design-systems/bmw/index.html) | 蓝白分栏汽车画册 | 218 | 53 | 通过 | [待复核](bmw.json) |
| [BMW M](../../../content/design-systems/bmw-m/index.html) | 黑底三色赛道海报 | 197 | 47 | 通过 | [待复核](bmw-m.json) |
| [Bugatti](../../../content/design-systems/bugatti/index.html) | 纯黑疏字奢华展厅 | 162 | 41 | 通过 | [待复核](bugatti.json) |
| [Cal.com](../../../content/design-systems/cal/index.html) | 白底黑键极简日历 | 221 | 54 | 通过 | [待复核](cal.json) |
| [Claude](../../../content/design-systems/claude/index.html) | 暖纸陶橙编辑风 | 244 | 54 | 通过 | [待复核](claude.json) |
| [Clay](../../../content/design-systems/clay/index.html) | 奶油底黏土插画风 | 240 | 57 | 通过 | [待复核](clay.json) |
| [ClickHouse](../../../content/design-systems/clickhouse/index.html) | 黑底酸黄技术排版 | 234 | 53 | 通过 | [待复核](clickhouse.json) |

## 第 2 批 · 12 套

平台验收编号 `a8a61665a5ef`。下表的资产报告包含五个文件的摘要和单套检查记录。

| 离线预览 | 风格 | 字段 | 样式 | 平台 | 资产 |
|---|---|---:|---:|---|---|
| [Cohere](../../../content/design-systems/cohere/index.html) | 白场深绿企业分区 | 157 | 50 | 通过 | [待复核](cohere.json) |
| [Coinbase](../../../content/design-systems/coinbase/index.html) | 亮蓝白底金融简报 | 244 | 55 | 通过 | [待复核](coinbase.json) |
| [Composio](../../../content/design-systems/composio/index.html) | 暗面电蓝开发者界面 | 211 | 53 | 通过 | [待复核](composio.json) |
| [Cursor](../../../content/design-systems/cursor/index.html) | 暖灰橙点代码展台 | 231 | 53 | 通过 | [待复核](cursor.json) |
| [Discord](../../../content/design-systems/discord/index.html) | 深靛蓝游戏社区风 | 224 | 39 | 通过 | [待复核](discord.json) |
| [DJI](../../../content/design-systems/dji/index.html) | 亮白影棚设备展陈 | 420 | 70 | 通过 | [待复核](dji.json) |
| [ElevenLabs](../../../content/design-systems/elevenlabs/index.html) | 浅灰柔光渐变球体 | 207 | 59 | 通过 | [待复核](elevenlabs.json) |
| [Expo](../../../content/design-systems/expo/index.html) | 天蓝光晕白底工具风 | 217 | 60 | 通过 | [待复核](expo.json) |
| [Ferrari](../../../content/design-systems/ferrari/index.html) | 赛车红电影式暗场 | 221 | 55 | 通过 | [待复核](ferrari.json) |
| [Figma](../../../content/design-systems/figma/index.html) | 黑框浅彩拼贴风 | 224 | 48 | 通过 | [待复核](figma.json) |
| [Framer](../../../content/design-systems/framer/index.html) | 蓝黑舞台式动效风 | 209 | 46 | 通过 | [待复核](framer.json) |
| [HashiCorp](../../../content/design-systems/hashicorp/index.html) | 黑底多色技术分区 | 218 | 59 | 通过 | [待复核](hashicorp.json) |

## 第 3 批 · 12 套

平台验收编号 `e48b6b5bcfdd`。下表的资产报告包含五个文件的摘要和单套检查记录。

| 离线预览 | 风格 | 字段 | 样式 | 平台 | 资产 |
|---|---|---:|---:|---|---|
| [HP](../../../content/design-systems/hp/index.html) | 蓝白棱角设备目录 | 265 | 60 | 通过 | [待复核](hp.json) |
| [IBM](../../../content/design-systems/ibm/index.html) | 企业蓝直角网格 | 213 | 49 | 通过 | [待复核](ibm.json) |
| [Intercom](../../../content/design-systems/intercom/index.html) | 暖白橙色客服叙事 | 208 | 54 | 通过 | [待复核](intercom.json) |
| [Jobright](../../../content/design-systems/jobright/index.html) | 薄荷绿黑色胶囊风 | 222 | 37 | 通过 | [待复核](jobright.json) |
| [Mercury](../../../content/design-systems/mercury/index.html) | 墨紫与浅灰金融分层 | 237 | 42 | 通过 | [待复核](mercury.json) |
| [Meta](../../../content/design-systems/meta/index.html) | 明暗交替硬件摄影 | 284 | 65 | 通过 | [待复核](meta.json) |
| [MiniMax](../../../content/design-systems/minimax/index.html) | 白底高彩渐变卡片 | 308 | 64 | 通过 | [待复核](minimax.json) |
| [Mintlify](../../../content/design-systems/mintlify/index.html) | 绿标留白文档风 | 368 | 71 | 通过 | [待复核](mintlify.json) |
| [Miro](../../../content/design-systems/miro/index.html) | 亮黄协作白板风 | 359 | 79 | 通过 | [待复核](miro.json) |
| [Mistral AI](../../../content/design-systems/mistral.ai/index.html) | 暖米落日渐变风 | 327 | 74 | 通过 | [待复核](mistral.ai.json) |
| [MongoDB](../../../content/design-systems/mongodb/index.html) | 深海蓝荧绿技术风 | 329 | 71 | 通过 | [待复核](mongodb.json) |
| [mydealz](../../../content/design-systems/mydealz/index.html) | 灰底绿标折扣信息流 | 233 | 37 | 通过 | [待复核](mydealz.json) |

## 第 4 批 · 12 套

平台验收编号 `87a3c5cfe039`。下表的资产报告包含五个文件的摘要和单套检查记录。

| 离线预览 | 风格 | 字段 | 样式 | 平台 | 资产 |
|---|---|---:|---:|---|---|
| [NerdWallet](../../../content/design-systems/nerdwallet/index.html) | 云杉绿金融对照版 | 268 | 57 | 通过 | [待复核](nerdwallet.json) |
| [Nike](../../../content/design-systems/nike/index.html) | 重黑字通栏运动摄影 | 209 | 49 | 通过 | [待复核](nike.json) |
| [Nintendo (2001)](../../../content/design-systems/nintendo-2001/index.html) | 千禧蓝紫金属面板 | 280 | 43 | 通过 | [待复核](nintendo-2001.json) |
| [Notion](../../../content/design-systems/notion/index.html) | 白纸彩色贴纸风 | 365 | 84 | 通过 | [待复核](notion.json) |
| [NVIDIA](../../../content/design-systems/nvidia/index.html) | 黑场亮绿计算展台 | 249 | 58 | 通过 | [待复核](nvidia.json) |
| [Ollama](../../../content/design-systems/ollama/index.html) | 白底单色等宽终端 | 198 | 47 | 通过 | [待复核](ollama.json) |
| [OpenCode](../../../content/design-systems/opencode.ai/index.html) | 暖纸等宽代码版式 | 179 | 47 | 通过 | [待复核](opencode.ai.json) |
| [Oracle](../../../content/design-systems/oracle/index.html) | 暖灰中性企业画册 | 337 | 54 | 通过 | [待复核](oracle.json) |
| [Oura](../../../content/design-systems/oura/index.html) | 暖纸衬线健康杂志 | 251 | 55 | 通过 | [待复核](oura.json) |
| [Pinterest](../../../content/design-systems/pinterest/index.html) | 红色操作图片瀑布流 | 230 | 58 | 通过 | [待复核](pinterest.json) |
| [PlayStation](../../../content/design-systems/playstation/index.html) | 冷蓝层叠主机风 | 258 | 63 | 通过 | [待复核](playstation.json) |
| [PostHog](../../../content/design-systems/posthog/index.html) | 暖底手绘技术插画 | 292 | 63 | 通过 | [待复核](posthog.json) |

## 第 5 批 · 12 套

平台验收编号 `0fd9d715dd79`。下表的资产报告包含五个文件的摘要和单套检查记录。

| 离线预览 | 风格 | 字段 | 样式 | 平台 | 资产 |
|---|---|---:|---:|---|---|
| [Raycast](../../../content/design-systems/raycast/index.html) | 近黑细线命令面板 | 272 | 61 | 通过 | [待复核](raycast.json) |
| [Renault](../../../content/design-systems/renault/index.html) | 黑白亮黄汽车图录 | 210 | 55 | 通过 | [待复核](renault.json) |
| [Replicate](../../../content/design-systems/replicate/index.html) | 暖白橙标模型目录 | 232 | 59 | 通过 | [待复核](replicate.json) |
| [Resend](../../../content/design-systems/resend/index.html) | 纯黑留白衬线大字 | 211 | 59 | 通过 | [待复核](resend.json) |
| [Revolut](../../../content/design-systems/revolut/index.html) | 暗场钴蓝紫金融风 | 242 | 68 | 通过 | [待复核](revolut.json) |
| [SAP](../../../content/design-systems/sap/index.html) | 白底企业蓝区块 | 267 | 48 | 通过 | [待复核](sap.json) |
| [Sentry](../../../content/design-systems/sentry/index.html) | 深紫电绿插画风 | 224 | 52 | 通过 | [待复核](sentry.json) |
| [Shopify](../../../content/design-systems/shopify/index.html) | 电影暗场亮绿电商 | 219 | 51 | 通过 | [待复核](shopify.json) |
| [Slack](../../../content/design-systems/slack/index.html) | 茄紫暖彩协作风 | 191 | 48 | 通过 | [待复核](slack.json) |
| [SpaceX](../../../content/design-systems/spacex/index.html) | 黑白通栏航天摄影 | 119 | 34 | 通过 | [待复核](spacex.json) |
| [Stripe](../../../content/design-systems/stripe/index.html) | 紫色渐变轻字排版 | 202 | 49 | 通过 | [待复核](stripe.json) |
| [Supabase](../../../content/design-systems/supabase/index.html) | 黑白分层翠绿操作 | 184 | 53 | 通过 | [待复核](supabase.json) |

## 第 6 批 · 12 套

平台验收编号 `b93a15ae855a`。下表的资产报告包含五个文件的摘要和单套检查记录。

| 离线预览 | 风格 | 字段 | 样式 | 平台 | 资产 |
|---|---|---:|---:|---|---|
| [Superhuman](../../../content/design-systems/superhuman/index.html) | 深色紫光快捷键界面 | 172 | 41 | 通过 | [待复核](superhuman.json) |
| [Together AI](../../../content/design-systems/together.ai/index.html) | 近黑暖光模型展台 | 265 | 45 | 通过 | [待复核](together.ai.json) |
| [Uber](../../../content/design-systems/uber/index.html) | 黑白通栏出行图文 | 254 | 41 | 通过 | [待复核](uber.json) |
| [Vercel](../../../content/design-systems/vercel/index.html) | 黑白细线工程网格 | 321 | 71 | 通过 | [待复核](vercel.json) |
| [Vodafone](../../../content/design-systems/vodafone/index.html) | 高饱和红重字标题 | 215 | 40 | 通过 | [待复核](vodafone.json) |
| [VoltAgent](../../../content/design-systems/voltagent/index.html) | 黑底翠绿终端风 | 222 | 46 | 通过 | [待复核](voltagent.json) |
| [Warp](../../../content/design-systems/warp/index.html) | 深棕细线终端风 | 220 | 41 | 通过 | [待复核](warp.json) |
| [Webflow](../../../content/design-systems/webflow/index.html) | 黑白骨架多色分区 | 254 | 48 | 通过 | [待复核](webflow.json) |
| [WIRED](../../../content/design-systems/wired/index.html) | 报刊分栏墨蓝链接 | 197 | 34 | 通过 | [待复核](wired.json) |
| [Wise](../../../content/design-systems/wise/index.html) | 鼠尾草底亮绿操作 | 232 | 51 | 通过 | [待复核](wise.json) |
| [xAI](../../../content/design-systems/x.ai/index.html) | 黑白大尺度科技风 | 190 | 42 | 通过 | [待复核](x.ai.json) |
| [Zapier](../../../content/design-systems/zapier/index.html) | 暖白亮橙流程插画 | 232 | 40 | 通过 | [待复核](zapier.json) |

## 第 7 批 · 10 套

平台验收编号 `714c52bb4081`。下表的资产报告包含五个文件的摘要和单套检查记录。

| 离线预览 | 风格 | 字段 | 样式 | 平台 | 资产 |
|---|---|---:|---:|---|---|
| [Kraken](../../../content/design-systems/kraken/index.html) | 白底紫键轻阴影 | 30 | 19 | 通过 | [待复核](kraken.json) |
| [Lamborghini](../../../content/design-systems/lamborghini/index.html) | 黑金高反差超跑风 | 43 | 32 | 通过 | [待复核](lamborghini.json) |
| [Lovable](../../../content/design-systems/lovable/index.html) | 奶油纸感轻界面 | 28 | 17 | 通过 | [待复核](lovable.json) |
| [Mastercard](../../../content/design-systems/mastercard/index.html) | 暖底圆环几何构图 | 36 | 25 | 通过 | [待复核](mastercard.json) |
| [Runway](../../../content/design-systems/runwayml/index.html) | 黑白电影编辑风 | 38 | 30 | 通过 | [待复核](runwayml.json) |
| [Sanity](../../../content/design-systems/sanity/index.html) | 深色红标内容编辑风 | 38 | 27 | 通过 | [待复核](sanity.json) |
| [Spotify](../../../content/design-systems/spotify/index.html) | 炭黑绿键封面墙 | 36 | 25 | 通过 | [待复核](spotify.json) |
| [Starbucks](../../../content/design-systems/starbucks/index.html) | 米白阶梯绿菜单风 | 39 | 28 | 通过 | [待复核](starbucks.json) |
| [Tesla](../../../content/design-systems/tesla/index.html) | 全屏摄影极简浮控 | 27 | 16 | 通过 | [待复核](tesla.json) |
| [The Verge](../../../content/design-systems/theverge/index.html) | 荧光撞色杂志版 | 39 | 28 | 通过 | [待复核](theverge.json) |
