"""只读核对项目规范、译稿和静态样张。"""
import argparse
import hashlib
import re
from collections import Counter
from pathlib import Path

import yaml
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / 'content/design-systems'
META = ROOT / 'docs/product/design-system-style-drafts.yaml'
FRONT = re.compile(r'^---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)', re.S)


class UniqueLoader(yaml.SafeLoader):
    """阻止同一个键被后值静默替换。"""

    def construct_mapping(self, node, deep=False):
        result = super().construct_mapping(node, deep)
        if len(result) != len(node.value):
            raise ValueError(f'第 {node.start_mark.line + 1} 行附近存在重复键或合并键')
        return result


def read_yaml(text):
    data = yaml.load(text, Loader=UniqueLoader)
    if not isinstance(data, dict) or not data:
        raise ValueError('需要非空 YAML 映射')
    return data


def flatten(data, prefix=''):
    for key, value in data.items():
        name = f'{prefix}.{key}' if prefix else str(key)
        if isinstance(value, dict):
            yield from flatten(value, name)
        else:
            yield name, str(value)


def safe(path):
    path = path.resolve()
    if not path.is_relative_to(ROOT):
        raise ValueError('输入路径超出项目')
    return path


def normalize(value):
    value = str(value).strip()
    if re.fullmatch(r'#[0-9a-fA-F]{3,4}', value):
        value = '#' + ''.join(c * 2 for c in value[1:])
    return value.lower() if value.startswith('#') else value


def compare_html(source, values, errors, review):
    soup = BeautifulSoup(source, 'html.parser')
    ids = Counter(x['id'] for x in soup.select('[id]'))
    for name, count in ids.items():
        if count > 1:
            errors.append(f'重复锚点 {name}')
    for link in soup.select('a[href^="#"]'):
        target = link['href'][1:]
        if target and target not in ids:
            errors.append(f'锚点无目标 #{target}')

    seen = set()

    def check(key, actual):
        if key not in values:
            errors.append(f'规范缺少 {key}')
        elif not actual:
            errors.append(f'{key} 缺少样张值')
        elif normalize(actual) != normalize(values[key]):
            errors.append(f'{key} 规范 {values[key]}，样张 {actual}')
        else:
            seen.add(key)

    for tag in soup.select('[data-token]'):
        check(tag['data-token'], tag.get('data-value'))
    # 只读取根作用域中的字面量，不推断层叠或变量表达式。
    styles = '\n'.join(tag.get_text() for tag in soup.select('style'))
    styles = re.sub(r'/\*.*?\*/', '', styles, flags=re.S)
    aliases = {'--' + k.replace('.', '-'): k for k in values}
    aliases.update({'--' + k[7:]: k for k in values if k.startswith('colors.')})
    for block in re.findall(r':root\s*\{([^{}]*)\}', styles):
        for name, value in re.findall(r'(--[\w-]+)\s*:\s*([^;]+)', block):
            if name in aliases and re.fullmatch(r'#[\da-fA-F]{3,8}|-?[\d.]+(?:px|rem|em|%)?', value.strip()):
                check(aliases[name], value.strip())
    for card in soup.select('.swatch'):
        color, label = card.select_one('.swatch-color'), card.select_one('.swatch-hex')
        if color and label:
            actual = re.search(r'background(?:-color)?:\s*(#[\da-fA-F]+)', color.get('style', ''))
            if actual and not re.fullmatch(r'#[\da-fA-F]{3,8}', label.get_text(strip=True)):
                review.append('非十六进制色块标注需要核对合成背景')
            elif actual and normalize(actual[1]) != normalize(label.get_text()):
                errors.append(f'色块 {actual[1]} 与标注 {label.get_text(strip=True)} 不符')
    expected = {k for k in values if k.split('.')[0] in
                ('colors', 'typography', 'spacing', 'rounded', 'components')}
    missing = sorted(expected - seen)
    if missing:
        review.append(f'未静态核对 {len(missing)} 个字段，例如 {", ".join(missing[:3])}')
    if not seen:
        review.append('没有可核对的静态参数，需检查渲染后的页面')
    return len(seen)


def check_asset(folder, spec=None, preview=None, *, flat=False):
    errors, review, evidence = [], [], []
    custom = spec is not None
    spec = spec or folder / ('DESIGN.md' if flat else 'specification/DESIGN.md')
    preview = preview or folder / ('index.html' if flat else 'localized/preview.html')
    zh = folder / ('DESIGN.zh.md' if flat else 'localized/DESIGN.zh.md')

    def read(path, required=False):
        path = safe(path)
        if not path.is_file():
            (errors if required else review).append(f'缺少 {path.relative_to(ROOT)}')
            return ''
        data = path.read_bytes()
        evidence.append(f'{path.relative_to(ROOT)} SHA256={hashlib.sha256(data).hexdigest()}')
        return data.decode('utf-8-sig').replace('\r\n', '\n')

    text = read(spec, True)
    source = read(preview, True)
    translation = read(zh)
    match = FRONT.match(text)
    if not match:
        if text.strip() and not text.lstrip().startswith('---'):
            review.append('纯 Markdown 旧稿，无 YAML 前置字段，参数需人工提取')
            if source:
                compare_html(source, {}, errors, review)
        elif spec.is_file():
            errors.append('英文原文缺失或 YAML 前置字段不完整')
        return errors, review, evidence
    try:
        data = read_yaml(match[1])
    except (ValueError, yaml.YAMLError) as exc:
        errors.append(f'{spec.name} 前置 YAML 解析失败 {exc}')
        return errors, review, evidence
    values = dict(flatten(data))
    body = text[match.end():]
    if not body.strip():
        errors.append('缺少规范正文')
    for group in ['colors', 'typography', 'spacing', 'rounded', 'components']:
        if not isinstance(data.get(group), dict) or not data[group]:
            review.append(f'缺少结构化分组 {group}')
    for key, value in values.items():
        ref = re.fullmatch(r'\{([\w.-]+)\}', value)
        if ref and ref[1] not in values and not any(name.startswith(ref[1] + '.') for name in values):
            errors.append(f'{key} 引用不存在的 {ref[1]}')
    # 邻接的描述值仅报复核，避免将示例数值误作规范。
    for key, literal in re.findall(r'\{((?:rounded|spacing|colors)\.[\w-]+)\}`?[\s~≈:：—-]*(\d+(?:\.\d+)?px|#[\da-fA-F]{6,8})', text):
        if key in values and normalize(literal) != normalize(values[key]):
            review.append(f'描述 {key} 邻近 {literal}，定义为 {values[key]}')
    if not translation and zh.is_file():
        errors.append('译稿为空')
    if not source and preview.is_file():
        errors.append('样张为空')
    if translation:
        block = re.search(r'^```ya?ml\s*\n(---\n.*?\n---)\s*```', translation, re.S | re.M)
        front = FRONT.match(translation) if flat else None
        if not block and not front:
            review.append('译稿未找到可核对的 YAML 原值块')
        else:
            try:
                other = dict(flatten(read_yaml(front[1] if front else block[1][4:-4])))
            except (ValueError, yaml.YAMLError) as exc:
                errors.append(f'{zh.name} 词元块解析失败 {exc}')
                other = values
            for k, v in values.items():
                if k not in ('description', 'name') and other.get(k) != v:
                    errors.append(f'译稿 {k} 应为 {v}，实际 {other.get(k, "缺失")}')
            for k in other.keys() - values.keys():
                review.append(f'译稿新增字段 {k}')
        if custom:
            review.append('草稿与项目现有译稿比较，需核对译稿版本')
    if source:
        hits = compare_html(source, values, errors, review)
        evidence.append(f'静态取值相同 {hits} 项')
    if flat:
        # 新版风格资料由交付验证工具从 metadata.yaml 读取。
        return errors, list(dict.fromkeys(review)), evidence
    style = safe(folder / 'style.yaml')
    profile = read_yaml(read(style)) if style.is_file() else read_yaml(safe(META).read_text('utf-8-sig')).get(folder.name, {})
    for key in ('styleName', 'summary', 'tags', 'aliases'):
        if not profile.get(key):
            review.append(f'缺少风格检索字段 {key}')
    if str(profile.get('styleName', '')).casefold() == folder.name.casefold():
        review.append('风格名称只包含品牌')
    return errors, list(dict.fromkeys(review)), evidence


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('slug', nargs='?')
    group.add_argument('--all', action='store_true')
    parser.add_argument('--spec', type=Path)
    parser.add_argument('--preview', type=Path)
    args = parser.parse_args()
    if args.all and (args.spec or args.preview):
        parser.error('指定文件时请只选择一个设计系统')
    if args.slug and not re.fullmatch(r'[\w-]+(?:\.[\w-]+)*', args.slug):
        parser.error('请使用资产目录名')
    folders = sorted(x for x in LIB.iterdir() if x.is_dir()) if args.all else [LIB / args.slug]
    if not folders:
        parser.error('没有可检查的目录')
    totals = Counter()
    for folder in folders:
        try:
            errors, review, evidence = check_asset(safe(folder), args.spec, args.preview)
        except (ValueError, OSError, yaml.YAMLError) as exc:
            errors, review, evidence = [str(exc)], [], []
        status = '失败' if errors else '复核' if review else '静态通过'
        totals[status] += 1
        print(f'[{status}] {folder.name}')
        for title, lines in [('错误', errors), ('复核', review), ('证据', evidence)]:
            for line in lines:
                print(f'  {title}  {line}')
    print(f'共 {len(folders)} 项，失败 {totals["失败"]}，复核 {totals["复核"]}，静态通过 {totals["静态通过"]}')
    return 1 if totals['失败'] else 3 if totals['复核'] else 0


if __name__ == '__main__':
    raise SystemExit(main())
