"""将带插槽的可信离线页面与演示引擎合并，拒绝覆盖任何已有文件。"""
import argparse
from pathlib import Path

from designforge_check import ROOT, safe

SKILLS = ROOT / '.agents/skills'
ENGINE = SKILLS / 'designforge-real-template/assets/courseware-engine.js'
EXAMPLE = SKILLS / 'interactive-demo/assets/workshop.html'
MARKER = '<!-- DESIGNFORGE_DEMO_ENGINE -->'


def bundle(source, dest):
    source = safe(source)
    dest = safe(dest)
    if dest.suffix.lower() != '.html' or dest.is_symlink():
        raise ValueError('输出必须为项目内新 HTML 文件')
    html = source.read_text('utf-8-sig')
    if html.count(MARKER) != 1:
        raise ValueError(f'需要一个独立引擎插槽 {MARKER}')
    engine = safe(ENGINE).read_text('utf-8-sig')
    if '</script' in engine.lower():
        raise ValueError('引擎包含脚本结束标记')
    with dest.open('x', encoding='utf-8') as out:
        out.write(html.replace(MARKER, '<script>\n' + engine + '\n</script>'))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--source', type=Path, default=EXAMPLE)
    args = parser.parse_args()
    try:
        bundle(args.source, args.output)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print('已合并演示引擎，请对输出文件运行离线与交互验收。')
