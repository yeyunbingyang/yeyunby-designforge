#!/usr/bin/env python3
"""无侵入热更新 HTML 预览服务（仅在 HTTP 响应时临时注入轮询脚本，不改动源文件）。"""
from __future__ import annotations

import argparse
import http.server
import json
import socketserver
from pathlib import Path


def make_reload_snippet(interval_ms: int) -> str:
    return f"""
<script data-live-reload="1">
(() => {{
  let ver = null;
  async function tick() {{
    try {{
      const r = await fetch('/__live_version', {{ cache: 'no-store' }});
      const d = await r.json();
      if (ver !== null && d.version !== ver) location.reload();
      ver = d.version;
    }} catch (_) {{}}
  }}
  tick();
  setInterval(tick, {interval_ms});
}})();
</script>
"""


def compute_version(root: Path) -> str:
    parts = []
    for p in sorted(root.rglob("*.html")):
        try:
            st = p.stat()
            rel = p.relative_to(root).as_posix()
            parts.append(f"{rel}:{st.st_mtime_ns}:{st.st_size}")
        except OSError:
            pass
    return "|".join(parts)


def create_handler(root: Path, reload_snippet: str):
    root_resolved = root.resolve()

    class LiveHandler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(root_resolved), **kwargs)

        def end_headers(self):
            self.send_header("Cache-Control", "no-store, must-revalidate")
            super().end_headers()

        def do_GET(self):
            path = self.path.split("?", 1)[0]
            if path == "/__live_version":
                body = json.dumps({"version": compute_version(root_resolved)}).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return

            rel = "index.html" if path in ("", "/") else path.lstrip("/")
            target = (root_resolved / rel).resolve()
            if (
                target.is_file()
                and target.suffix.lower() == ".html"
                and root_resolved in target.parents
            ):
                html = target.read_text(encoding="utf-8")
                if "</body>" in html:
                    html = html.replace("</body>", reload_snippet + "</body>", 1)
                else:
                    html += reload_snippet
                body = html.encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return

            super().do_GET()

        def log_message(self, fmt, *args):
            pass

    return LiveHandler


class ThreadedServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True
    daemon_threads = True


def main() -> None:
    parser = argparse.ArgumentParser(description="DesignForge 真实项目 HTML 模板热更新预览服务")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path("content/page-patterns/real-projects"),
        help="要预览的 HTML 目录（默认: content/page-patterns/real-projects）",
    )
    parser.add_argument("--host", default="127.0.0.1", help="监听地址（默认: 127.0.0.1）")
    parser.add_argument("--port", type=int, default=28799, help="监听端口（默认: 28799）")
    parser.add_argument("--interval-ms", type=int, default=700, help="热更新轮询间隔毫秒（默认: 700）")
    args = parser.parse_args()

    root = args.root.resolve()
    if not root.is_dir():
        raise SystemExit(f"目录不存在: {root}")

    handler = create_handler(root, make_reload_snippet(args.interval_ms))
    with ThreadedServer((args.host, args.port), handler) as httpd:
        print(f"Live-reload HTML preview serving {root} at http://{args.host}:{args.port}/", flush=True)
        httpd.serve_forever()


if __name__ == "__main__":
    main()
