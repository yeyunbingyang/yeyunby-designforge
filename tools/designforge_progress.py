"""建立和核对单项资产的工作记录。默认只读，显式初始化才写入。"""
import argparse
import hashlib
from pathlib import Path

import yaml

from designforge_check import LIB, ROOT, read_yaml, safe

STAGES = ('sources', 'style', 'preview', 'visualReview', 'tokens', 'specification',
          'translation', 'consistency', 'instances', 'browser', 'index')
MODES = ('html-first', 'spec-first', 'compare', 'collect')


def fingerprint(path):
    return hashlib.sha256(safe(path).read_bytes()).hexdigest() if safe(path).is_file() else None


def initialize(folder, mode, inputs):
    if (folder / 'metadata.yaml').is_file():
        raise FileExistsError('五文件资产使用 metadata.yaml 记录进度')
    paths = inputs or [folder / p for p in ('specification/DESIGN.md', 'localized/preview.html',
                                              'localized/DESIGN.zh.md', 'style.yaml')]
    hashes = {safe(p).relative_to(ROOT).as_posix(): fingerprint(p) for p in paths}
    record = dict(asset=folder.name, mode=mode, status='draft', inputs=hashes,
                  steps=dict.fromkeys(STAGES, 'pending'), evidence={}, issues=[],
                  nextAction='核对输入、来源和已有成果，再处理未完成的步骤')
    with safe(folder / 'workflow.yaml').open('x', encoding='utf-8') as target:
        yaml.safe_dump(record, target, allow_unicode=True, sort_keys=False)


def resume_package(folder):
    data = read_yaml(safe(folder / 'metadata.yaml').read_text('utf-8-sig'))
    if data.get('schemaVersion') != 3 or data.get('id') != folder.name:
        raise ValueError('元数据版本或资产名称不符')
    record, sync = data['workflow'], data['sync']
    print(folder.name, record['mode'], data['status'], record['currentStep'])
    print('已完成', *record['completedSteps'])
    hashes = {'index.html': sync['htmlHash'], 'DESIGN.md': sync['specificationHash'],
              'DESIGN.zh.md': sync['translationHash'], 'cover.webp': data['cover']['hash']}
    changed = False
    for name, expected in hashes.items():
        if not expected or fingerprint(folder / name) != expected:
            print('输入已变化或缺失', name)
            changed = True
    if sync['coverSourceHash'] != sync['htmlHash']:
        print('封面与首页版本不符')
        changed = True
    for issue in record['issues']:
        print('待处理', issue)
    print('原记录下一步' if changed else '下一步', record['nextAction'])
    return 3 if changed else 0


def resume(folder):
    if (folder / 'metadata.yaml').is_file():
        return resume_package(folder)
    record = read_yaml(safe(folder / 'workflow.yaml').read_text('utf-8-sig'))
    if record.get('asset') != folder.name or record.get('mode') not in MODES:
        raise ValueError('记录与资产或制作模式不符')
    print(folder.name, record['mode'], record['status'])
    changed = []
    for name, previous in record['inputs'].items():
        current = fingerprint(ROOT / name)
        if previous != current:
            changed.append(name)
            print('输入已变化，重新核对此项关联步骤', name, current or '缺失')
        elif current is None:
            print('当前缺少', name)
    for stage, state in record['steps'].items():
        if state == 'done' and not record['evidence'].get(stage):
            print('缺少完成证据', stage)
            changed.append(stage)
        elif state != 'done':
            print(stage, state)
    for issue in record['issues']:
        print('待处理', issue)
    print('原记录下一步' if changed else '下一步', record['nextAction'])
    return 3 if changed else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('slug')
    parser.add_argument('--init', choices=MODES)
    parser.add_argument('--input', type=Path, action='append')
    args = parser.parse_args()
    folder = safe(LIB / args.slug)
    if folder.parent != LIB or folder.name != args.slug or not folder.is_dir():
        parser.error('请选择已有资产的目录名')
    try:
        if args.init:
            initialize(folder, args.init, args.input)
        elif args.input:
            parser.error('--input 仅用于首次初始化')
        if not any((folder / name).is_file() for name in ('metadata.yaml', 'workflow.yaml')):
            print('尚无进度记录，请先检查现有资料')
            return 3
        return resume(folder)
    except FileExistsError:
        parser.error('已有进度记录，拒绝覆盖')
    except (ValueError, KeyError, OSError, yaml.YAMLError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    raise SystemExit(main())
