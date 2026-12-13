#!/usr/bin/env python3
"""DesignForge 真实项目 HTML 模板零泄露与离线自包含审计脚本。"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ALLOWED_URL_HOSTS = (
    "www.w3.org",
    "example.invalid",
    "example.com",
    "127.0.0.1",
    "localhost",
)

EXTERNAL_RESOURCE_RE = re.compile(
    r"""(?:src|href)\s*=\s*["'](https?://[^"']+)["']|url\(\s*["']?(https?://[^"')]+)["']?\s*\)""",
    re.IGNORECASE,
)

PRIVATE_PATH_PATTERNS = [
    ("unc_path", re.compile(r"\\\\[A-Za-z0-9_.-]+\\[A-Za-z0-9_.$ -]+")),
    ("windows_user_home", re.compile(r"[A-Za-z]:\\Users\\[^\\/\s\"'<>]+", re.IGNORECASE)),
    ("private_repo_path", re.compile(r"modules[/\\]apps[/\\]private[/\\]", re.IGNORECASE)),
]

SECRET_PATTERNS = [
    ("openai_or_sk_key", re.compile(r"\bsk-[A-Za-z0-9]{20,}\b")),
    ("github_pat", re.compile(r"\bghp_[A-Za-z0-9]{30,}\b")),
    ("google_api_key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("bearer_token", re.compile(r"\bBearer\s+[A-Za-z0-9._-]{24,}\b")),
]

REQUIRED_TEMPLATE_HOOKS = [
    ("base_styles_slot", 'id="real-project-base-styles"'),
    ("style_transfer_slot", 'id="designforge-style-transfer-slot"'),
    ("courseware_dock", "demo-dock-wrap"),
]


def is_allowed_url(url: str) -> bool:
    lower = url.lower()
    return any(f"://{host}" in lower for host in ALLOWED_URL_HOSTS)


def load_blocklist(path: Path | None, extra_terms: list[str]) -> list[str]:
    terms: list[str] = []
    if path is not None:
        for line in path.read_text(encoding="utf-8").splitlines():
            item = line.strip()
            if item and not item.startswith("#"):
                terms.append(item)
    terms.extend(t.strip() for t in extra_terms if t.strip())
    return terms


def audit_file(target: Path, blocklist: list[str], check_hooks: bool) -> dict:
    text = target.read_text(encoding="utf-8", errors="replace")
    findings: dict[str, list[str]] = {
        "external_resources": [],
        "private_paths": [],
        "secrets": [],
        "blocklist_hits": [],
        "missing_hooks": [],
    }

    for m in EXTERNAL_RESOURCE_RE.finditer(text):
        url = m.group(1) or m.group(2) or ""
        if url and not is_allowed_url(url):
            findings["external_resources"].append(url)

    for label, pat in PRIVATE_PATH_PATTERNS:
        for m in pat.finditer(text):
            findings["private_paths"].append(f"{label}: {m.group(0)}")

    for label, pat in SECRET_PATTERNS:
        for m in pat.finditer(text):
            findings["secrets"].append(f"{label}: {m.group(0)[:18]}...")

    for term in blocklist:
        if re.search(re.escape(term), text, re.IGNORECASE):
            findings["blocklist_hits"].append(term)

    if check_hooks and target.suffix.lower() == ".html":
        for label, needle in REQUIRED_TEMPLATE_HOOKS:
            if needle not in text:
                findings["missing_hooks"].append(f"{label} ({needle})")

    passed = all(len(v) == 0 for v in findings.values())
    return {
        "file": target.as_posix(),
        "size_bytes": target.stat().st_size,
        "passed": passed,
        "findings": findings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="审计真实项目 HTML 模板的脱敏、离线自包含与标准插槽")
    parser.add_argument("targets", nargs="+", type=Path, help="待审计文件或目录")
    parser.add_argument("--blocklist-file", type=Path, default=None, help="本地敏感词表路径（每行一词，不入公开仓）")
    parser.add_argument("--extra-term", action="append", default=[], help="临时追加检查词（可多次传入）")
    parser.add_argument("--skip-hooks", action="store_true", help="跳过 HTML 模板必需插槽检查")
    parser.add_argument("--json", action="store_true", help="以 JSON 格式输出结果")
    args = parser.parse_args()

    blocklist = load_blocklist(args.blocklist_file, args.extra_term)
    files: list[Path] = []
    for t in args.targets:
        if t.is_dir():
            files.extend(sorted(p for p in t.rglob("*") if p.is_file() and p.suffix.lower() in {".html", ".js", ".py", ".md"}))
        elif t.is_file():
            files.append(t)
        else:
            print(f"[ERROR] 路径不存在: {t}", file=sys.stderr)
            return 2

    results = [audit_file(f, blocklist, check_hooks=not args.skip_hooks) for f in files]
    all_passed = all(r["passed"] for r in results)

    if args.json:
        print(json.dumps({"passed": all_passed, "results": results}, ensure_ascii=False, indent=2))
    else:
        for r in results:
            status = "PASS" if r["passed"] else "FAIL"
            print(f"[{status}] {r['file']} ({r['size_bytes']:,} bytes)")
            for category, items in r["findings"].items():
                if items:
                    preview = ", ".join(items[:5])
                    more = f" (+{len(items) - 5} more)" if len(items) > 5 else ""
                    print(f"  - {category}: {preview}{more}")

    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
