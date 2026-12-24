"""Check JSONL evidence fields. Never infer actual payments or add amounts."""
import argparse
import json
from pathlib import Path
from urllib.parse import urlsplit

REQUIRED = 'event when published owner kind basis source origin locator note'.split()
KINDS = set('渠道 标价 签约 交易额 回款 收入 成本 利润 融资 估值 个人所得 分红 首单 阶段合计 其他'.split())
BASES = set('同期记录 本人自述 对手方 媒体报道 转述 推算 未知'.split())


def present(row, field):
    return isinstance(row.get(field), str) and bool(row[field].strip())


def check(row):
    if not isinstance(row, dict):
        return ['每行应是一个对象']
    missing = [key for key in REQUIRED if not present(row, key)]
    if missing:
        return ['缺少文本字段 ' + ', '.join(missing)]
    errors = []
    try:
        url = urlsplit(row['source'])
        valid = ((url.scheme in ('http', 'https') and url.hostname)
                 or (url.scheme == 'file' and url.path))
    except ValueError:
        valid = False
    if not valid:
        errors.append('出处应为完整网页地址或 file: 材料路径')
    if row['kind'] not in KINDS or row['basis'] not in BASES:
        errors.append('请按取证手册标明事件性质和证据来源')
    keys = ('amount', 'currency', 'period')
    if any(key in row for key in keys):
        if not all(present(row, key) for key in keys):
            errors.append('金额、币种、计量周期须一并提供非空文本')
        if row['kind'] == '渠道' or row['basis'] == '未知':
            errors.append('仅有渠道或来源未知时不能填入金额')
    if row['basis'] == '推算' and not present(row, 'formula'):
        errors.append('推算缺少算式与输入来源')
    if row['kind'] == '首单':
        if not present(row, 'first_basis') or row['basis'] in ('推算', '未知'):
            errors.append('首单须有明确首笔依据，不能靠推算')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path', type=Path)
    args = parser.parse_args()
    count = failures = 0
    origins = {}
    seen = set()
    try:
        lines = args.path.read_text(encoding='utf-8-sig').splitlines()
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
    for n, line in enumerate(lines, 1):
        if not line.strip():
            continue
        count += 1
        try:
            row = json.loads(line)
            errors = check(row)
        except json.JSONDecodeError as exc:
            errors = [exc.msg]
        if errors:
            print(f'第{n}行：' + '，'.join(errors))
            failures += 1
            continue
        origins.setdefault(row['origin'], set()).add(row['source'])
        key = tuple(row[k] for k in ('owner','event','when','kind','origin'))
        if key in seen:
            print(f'第{n}行：同源同事件，核对金额冲突或重复记账')
        seen.add(key)
    for origin, sources in origins.items():
        if len(sources) > 1:
            print(f'同源资料 {origin} 有多个链接，不能视为独立佐证')
    if not count:
        parser.error('底稿为空')
    print(f'{count} 条记录，{len(origins)} 个声明的原始出处，{failures} 条格式或口径错误。仍需核实原文。')
    return int(bool(failures))


if __name__ == '__main__':
    raise SystemExit(main())
