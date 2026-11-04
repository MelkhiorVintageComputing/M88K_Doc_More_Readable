#!/usr/bin/env python3
"""Compare the instruction descriptions of the MC88100 and MC88110 manuals.

Inputs: the per-instruction markdown transcriptions
  ../MC88100_RISC_Microprocessor_Users_Manual_2ed_1990_Split/instructions/*.md
  ../MC88110UM_88110_Users_Manual_1991_Split/instructions/*.md

For every instruction both processors have (div/divs and mul/mulu paired),
it compares what can be compared mechanically:

  * the Operation line (normalised for spacing and arrows);
  * the assembler syntax: the set of mnemonic+options with their operand
    forms (register-file prefixes and immediate field names normalised, so
    rS1 / IMM16 vs SIMM16 do not count as differences on their own);
  * the Exceptions list.

and writes descriptions.csv, one row per instruction, with what each manual
has that the other lacks. The prose itself is not diffed - it is reworded
throughout - but differences in behaviour it describes are summarised by
hand in COMPARISON.md.
"""
import csv
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
I100 = os.path.join(ROOT, 'MC88100_RISC_Microprocessor_Users_Manual_2ed_1990_Split', 'instructions')
I110 = os.path.join(ROOT, 'MC88110UM_88110_Users_Manual_1991_Split', 'instructions')
PAIRS = {'div': 'divs', 'mul': 'mulu'}


def sections(path):
    text = open(path, encoding='utf-8').read()
    out, cur = {}, None
    m = re.search(r'^\*\*Operation:\*\*\s*(.*?)\n\n', text, re.M | re.S)
    out['operation'] = m.group(1) if m else ''
    for line in text.splitlines():
        h = re.match(r'^## (.*)$', line)
        if h:
            cur = h.group(1).strip().lower()
            out[cur] = ''
        elif cur:
            out[cur] += line + '\n'
    return out


def norm_op(s):
    s = re.sub(r'<br>|\*\*|`', ' ', s)
    s = s.replace('⇐', '←').replace('<-', '←')
    s = re.sub(r'\s+', ' ', s).strip().rstrip('.')
    return s


def key(s):
    """For comparison only: no spacing, one dash, one times, one or."""
    s = s.lower().replace('\\*', '*').replace('×', '*').replace('∨', 'v')
    s = re.sub(r'[−–—-]', '-', s)
    s = re.sub(r"[\s'’-]", '', s)
    return s


def syntax(sec, mnemonics):
    """{'mnemonic.options operands'} from an assembler-syntax section."""
    text = re.sub(r'[|`]', ' ', sec)
    text = re.sub(r'<sub>(\w+)</sub>', r'\1', text)
    text = text.replace('₁', '1').replace('₂', '2')
    pat = re.compile(r'(?<![\w.])((?:%s)(?:\.[a-z0-9]+)*)\s+(\S+(?:\s*,\s*\S+)*)' %
                     '|'.join(re.escape(m) for m in mnemonics))
    out = set()
    for m in pat.finditer(text):
        ops = re.sub(r'\s+', '', m.group(2))
        ops = re.sub(r'S?I(?:MM)?16', 'IMM16', ops)
        out.add('%s %s' % (m.group(1), ops))
    return out


def exceptions(sec):
    items = []
    for line in re.split(r'<br>|\n', sec):
        line = re.sub(r'[*`_]', '', line).strip(' -•')
        if line and not line.startswith('#'):
            items.append(re.sub(r'\s+', ' ', line))
    return items


def main():
    rows = []
    names100 = sorted(f[:-3] for f in os.listdir(I100) if f.endswith('.md') and f != 'README.md')
    for m in names100:
        m110 = PAIRS.get(m, m)
        p110 = os.path.join(I110, m110 + '.md')
        if not os.path.exists(p110):
            continue
        a, b = sections(os.path.join(I100, m + '.md')), sections(p110)
        sa = syntax(a.get('assembler syntax', ''), [m])
        sb = syntax(b.get('assembler syntax', ''), [m110])
        if m != m110:
            sa = {s.replace(m, m110, 1) for s in sa}
        ea, eb = exceptions(a.get('exceptions', '')), exceptions(b.get('exceptions', ''))
        na, nb = {key(e) for e in ea}, {key(e) for e in eb}
        rows.append({
            'mc88100': m, 'mc88110': m110,
            'operation_mc88100': norm_op(a['operation']),
            'operation_mc88110': norm_op(b['operation']),
            'operation_same': 'yes' if key(norm_op(a['operation'])) == key(norm_op(b['operation'])) else 'no',
            'syntax_only_mc88100': '; '.join(sorted(sa - sb)),
            'syntax_only_mc88110': '; '.join(sorted(sb - sa)),
            'syntax_common': len(sa & sb),
            'exceptions_mc88100': '; '.join(ea),
            'exceptions_mc88110': '; '.join(eb),
            'exceptions_only_mc88100': '; '.join(e for e in ea if key(e) not in nb),
            'exceptions_only_mc88110': '; '.join(e for e in eb if key(e) not in na),
        })
    with open(os.path.join(HERE, 'descriptions.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    print('%d instructions compared' % len(rows))
    print('operation line differs: %d' % sum(r['operation_same'] == 'no' for r in rows))
    print('syntax differs: %d' % sum(bool(r['syntax_only_mc88100'] or r['syntax_only_mc88110']) for r in rows))
    print('exceptions differ: %d' % sum(bool(r['exceptions_only_mc88100'] or r['exceptions_only_mc88110']) for r in rows))
    for r in rows:
        print('\n== %s%s' % (r['mc88100'], ' / ' + r['mc88110'] if r['mc88110'] != r['mc88100'] else ''))
        if r['operation_same'] == 'no':
            print('  op 100: %s\n  op 110: %s' % (r['operation_mc88100'], r['operation_mc88110']))
        if r['syntax_only_mc88100']:
            print('  syntax only 100: %s' % r['syntax_only_mc88100'])
        if r['syntax_only_mc88110']:
            print('  syntax only 110: %s' % r['syntax_only_mc88110'])
        if r['exceptions_only_mc88100']:
            print('  exc only 100: %s' % r['exceptions_only_mc88100'])
        if r['exceptions_only_mc88110']:
            print('  exc only 110: %s' % r['exceptions_only_mc88110'])


if __name__ == '__main__':
    main()
