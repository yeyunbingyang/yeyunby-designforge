# 脱敏边界与交付验收清单

## 1. 零泄露脱敏边界（公开仓库硬约束）

任何进入 DesignForge 公开目录（`content/page-patterns/real-projects/`、`.agents/skills/` 等）的文件必须满足：

1. **业务内容脱敏**：
   - 替换真实站点域名、私有项目代号、真实人物/账号名、真实文件路径与敏感业务词汇为中性专业领域词汇（如影像资产库、文档归档、工程工作台等）。
   - 脱敏替换词表与引用私有源码路径的抽取脚本**仅保存在本地临时工作目录**，绝不提交进公开仓库。
2. **路径与凭据零泄露**：
   - 禁止出现真实局域网 UNC 路径（如 `\\<host>\<share>`）、本机用户目录（`<drive>:\Users\<name>\...`）、个人盘符真实目录路径、Cookie、Bearer Token、API Key。
   - 示例路径统一使用明显虚拟的占位路径（如 `D:\MediaVault\Library`、`D:\MediaVault\Downloads`）。
3. **离线零外链**：
   - 禁止出现外部 `<script src="http...">`、`<link href="http...">`、`<img src="http...">`、`@import url("http...")`、Google Fonts CDN 等。
   - 如 Mock 数据中展示「来源链接」文本，使用 `https://example.invalid/...` 或纯文本占位，不发起真实网络请求。

## 2. 自动化审计命令

每次生成或修改模板后，先执行审计脚本：

```powershell
python .agents/skills/designforge-real-template/scripts/sanitize_audit.py `
  content/page-patterns/real-projects/<template>.html `
  --blocklist-file <本地脱敏词表.txt>
```

审计通过标准：
- `external_resources`: 0 处真实外部资源加载；
- `private_paths`: 0 处 UNC 或真实本机用户路径；
- `blocklist_hits`: 0 处敏感词命中；
- `missing_hooks` 为空：检出 `id="real-project-base-styles"`、`id="designforge-style-transfer-slot"` 与交互演示控制台。实际挂载要在浏览器确认。
- `secrets` 为空。脚本只覆盖已知模式，不能证明不存在其他敏感信息。

## 3. 浏览器实测 10 项验收清单

通过 `live_preview_server.py` 启动预览并在桌面标准尺寸（`1440×900`）与较窄桌面尺寸（`1024×768`）下核对：

1. **控制台 0 报错**：全站逐页切换一遍，Console 无 `Uncaught Error`、无 `Failed to fetch`、无 404 资源请求。
2. **首屏饱满无空白**：首页、列表页、详情页、表格页首屏均有逼真虚拟数据，无未填充空壳。
3. **图文清晰无重影**：封面海报、缩略图、状态徽章无文字重叠、无图标错位、无徽章折行。
4. **交互真实可用**：搜索过滤、多选/区间勾选、卡片/表格视图切换、抽屉/弹窗开关、主题切换均真实响应。
5. **流程型页面自动闭环**：需要扫描/校验的页面能完整演示「点击扫描 → 加载过渡 → 表格渲染 → 勾选操作」。
6. **悬浮胶囊不遮挡主操作**：右下角胶囊清晰可读，点击可向上展开本页全部剧本，不破坏原页面布局。
7. **三种播放模式有效**：`本页连播`、`单剧本循环`、`跨页巡演` 均可正确流转。
8. **人工操作立即让位**：用户点击页面任意元素或按键时，虚拟鼠标立刻隐藏并暂停演示；静置 7 秒后自动恢复。
9. 按需检查 **热更新生效**：修改保存 HTML 后，已打开的预览页在 1 秒内自动刷新且不保留旧缓存。
10. 经授权收录后检查 **目录登记一致**：`content/catalog/page-patterns.json` 与 `content/page-patterns/real-projects/index.html` 已同步登记该模板。

## 4. 常见避坑记录

- **Windows Markdown 链接与图片路径**：文档与回复中的 `file:///` 链接和图片路径一律使用正斜杠 `/`，禁止使用反斜杠 `\`（避免被转义为 `%5C` 导致加载失败）。
- **PowerShell 内联 Python 转义**：在 `pwsh` 中执行单行脚本时使用单引号包裹代码，避免 `$` 变量被 PowerShell 提前展开；复杂构建逻辑一律写为独立 `.py` 文件。
- **异步 Tab 自动加载**：若源项目某个子页依赖导航点击回调才拉取数据，可在模板中通过监听页面激活状态（如 `MutationObserver` 观察 `body[data-page]`）兜底触发首轮数据加载。
