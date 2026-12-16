"""只读检查设计风格归纳，按多词查询项目风格与草稿。"""
import argparse
import unicodedata
from pathlib import Path

import yaml

from designforge_check import LIB, META, read_yaml, safe


def normalize(text):
    return ' '.join(unicodedata.normalize('NFKC', text).casefold().split())


def issues(slug, style):
    if not isinstance(style, dict):
        return ['需要 YAML 映射']
    problems = []
    for key in ('styleName', 'summary', 'overview'):
        value = style.get(key)
        if not isinstance(value, str) or not value.strip():
            problems.append(f'{key} 需要非空文本')
    for key in ('tags', 'aliases'):
        words = style.get(key)
        if not isinstance(words, list) or not words or not all(isinstance(item, str) and item.strip() for item in words):
            problems.append(f'{key} 需要非空词列表')
        elif len(set(map(normalize, words))) != len(words):
            problems.append(f'{key} 含重复词')
    if normalize(str(style.get('styleName'))) in {normalize(slug), normalize(str(style.get('brand', slug)))}:
        problems.append('不能只用品牌命名')
    if style.get('status') not in ('draft', 'review', 'published'):
        problems.append('缺少有效状态')
    return problems


def matches(slug, style, query):
    tokens = [slug, style.get('brand', ''), style['styleName'], style['summary'],
              style['overview'], *style['tags'], *style['aliases']]
    text = normalize(' '.join(map(str, tokens)))
    return all(word in text for word in normalize(query).split())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('query', nargs='?', default='')
    parser.add_argument('--file', type=Path, help='单份风格 YAML，使用所属目录名作为标识')
    args = parser.parse_args()
    if args.file:
        path = safe(args.file)
        profiles = {path.parent.name: read_yaml(path.read_text('utf-8-sig'))}
    else:
        profiles = read_yaml(safe(META).read_text('utf-8-sig'))
        for path in sorted(LIB.glob('*/style.yaml')):
            profiles[path.parent.name] = read_yaml(safe(path).read_text('utf-8-sig'))
    found = invalid = 0
    for slug, style in profiles.items():
        errors = issues(slug, style)
        if errors:
            invalid += 1
            print(slug, '；'.join(errors))
        elif matches(slug, style, args.query):
            found += 1
            print(f'{style["styleName"]} · {slug} [{style["status"]}]\n{style["summary"]}')
    print(f'已登记 {len(profiles)}，匹配 {found}，无效 {invalid}')
    return 1 if invalid else 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (ValueError, OSError, yaml.YAMLError) as exc:
        raise SystemExit(f'无法读取风格资料：{exc}')
