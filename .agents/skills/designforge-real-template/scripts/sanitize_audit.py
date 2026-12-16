#!/usr/bin/env python3
"""DesignForge 真实项目 HTML 模板脱敏与离线资源静态审计脚本。"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup

# 禁止把演示占位域名当成可以加载的资源。
CSS_RESOURCE_RE = re.compile(
    r"""(?:url\(\s*|@import\s+)["']?([^\s"')]+)""", re.I,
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

def external_resources(soup):
    for node in soup.find_all(True):
        for key in ('src', 'srcset', 'href', 'poster', 'action', 'formaction', 'xlink:href', 'background', 'data-src'):
            value = node.get(key, '').strip()
            if value and not value.lower().startswith(('data:', '#', 'blob:')):
                yield f'{node.name}[{key}]'
        if node.name == 'object' and node.has_attr('data'):
            yield 'object[data]'
        if node.name == 'meta' and node.get('http-equiv', '').lower() == 'refresh':
            yield 'meta[refresh]'
        css = node.get_text() if node.name == 'style' else node.get('style', '')
        for url in CSS_RESOURCE_RE.findall(css):
            if not url.lower().startswith(('data:', '#', 'blob:')):
                yield 'CSS 外部引用'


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

    soup = BeautifulSoup(text, 'html.parser') if target.suffix.lower() == '.html' else None
    if soup is not None:
        findings["external_resources"].extend(external_resources(soup))
    # 同时核对生成 HTML 的字符串。日志不输出任何匹配原文。
    for match in re.finditer(r"""(?:src|href)\s*=\s*["'](?:https?:)?//|(?:url\(\s*|@import\s+)["']?(?:https?:)?//""", text, re.I):
        findings["external_resources"].append('外部地址')
    for category, patterns in [('private_paths', PRIVATE_PATH_PATTERNS), ('secrets', SECRET_PATTERNS)]:
        for label, pattern in patterns:
            for m in pattern.finditer(text):
                line = text.count('\\n', 0, m.start()) + 1
                findings[category].append(f'{label} 第 {line} 行')

    for i, term in enumerate(blocklist, 1):
        if re.search(re.escape(term), text, re.IGNORECASE):
            findings["blocklist_hits"].append(f'词条 {i}')

    if check_hooks and soup is not None:
        base = soup.select('style#real-project-base-styles')
        slot = soup.select('style#designforge-style-transfer-slot')
        if len(base) != 1 or len(slot) != 1 or base[0].find_next_sibling() is not slot[0]:
            findings['missing_hooks'].append('基础样式与迁移插槽需唯一且相邻')
        if not any('demo-dock-wrap' in str(tag) for tag in soup.select('script')):
            findings['missing_hooks'].append('缺少内嵌演示控制台')

    passed = all(len(v) == 0 for v in findings.values())
    return {
        "file": target.name,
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

    if not files:
        parser.error("没有可检查的文件")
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
