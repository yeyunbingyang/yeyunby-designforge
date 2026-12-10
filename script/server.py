"""兼容旧版 DesignForge 预览命令。"""

import runpy
from pathlib import Path

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).resolve().parents[1] / "app" / "preview_server.py"), run_name="__main__")
