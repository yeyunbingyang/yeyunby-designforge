# 三套五文件副本

## Sub-features

核对 Airbnb、Linear、Dell 1996 的风格卡、系统卡、沙箱首页、手机预览、全屏实例和下载包。

## How to get to it (user POV)

在设计系统的风格视图查看封面，切换至资源视图进入同名详情。切换手机宽度并恢复，在全屏的“相关实例”中操作，退出全屏后下载完整资源包。

## Driving it with Playwright

运行 `python -B $verify packages`。核对两类卡片的封面地址与图片字节，检查 `.packageViewer iframe` 的 srcdoc 在安全策略之后与本地 HTML 一致。核对 390px 手机宽度。Airbnb 搜索湖畔 6 人后恢复至 4 人，Linear 仅看未完成并勾选一项后显示完成 2/3，Dell 1996 增加内存并选择屏幕后合计 1969 美元。用 expect_download 接收 ZIP，逐项核对名称和字节。

## Gotchas

仅允许一个系统目录下的五个核心文件。旧版兼容文件和原稿归档均不进入包。首屏像素、规范内容、翻译和来源授权另按 designforge-verification 复核。
