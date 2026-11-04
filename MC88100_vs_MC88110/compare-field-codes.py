#!/usr/bin/env python3
"""Compare the coded field legends ("00 - Double Word", "1 - Generate Carry")
of the instructions both processors have, as printed on their description
pages. Same field name, same code, different meaning is a semantic change
that bit patterns alone cannot show (e.g. lda's TY = 11: byte on the
MC88100, quad word on the MC88110). Writes field-codes.csv and prints every
instruction where a shared field's code table differs.
"""
import csv
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
I100 = os.path.join(ROOT, 'MC88100_RISC_Microprocessor_Users_Manual_2ed_1990_Split', 'instructions')
I110 = os.path.join(ROOT, 'MC88110UM_88110_Users_Manual_1991_Split', 'instructions')
PAIRS = {'div': 'divs', 'mul': 'mulu'}


def codes(path):
    """{field: {code: meaning}} from a file's Fields table(s)."""
    out = {}
    for line in open(path, encoding='utf-8'):
        m = re.match(r'^\|\s*([^|]+?)\s*\|\s*(.+?)\s*\|\s*$', line)
        if not m or m.group(1) in ('Field', '---'):
            continue
        raw = re.sub(r'[*\\†+:]', '', m.group(1)).strip()
        name = re.sub(r'\s*\(.*\)', '', raw).strip()
        # the MC88110 load/store pages give one TY table for the general
        # register file (R = 1) and another for the extended one (R = 0)
        if re.search(r'R\s*=\s*0|XRF', raw):
            name += ' (XRF)'
        for part in re.split(r'<br>|;', m.group(2)):
            c = re.match(r'^\s*([01]{1,4})\s*[—–-]+\s*(.+?)\s*$', re.sub(r'[*\\]', '', part))
            if c:
                out.setdefault(name, {})[c.group(1)] = c.group(2)
    return out


def norm(s):
    s = s.lower()
    s = re.sub(r'[−–—-]', ' ', s)
    s = re.sub(r'\(.*?\)|[^a-z0-9 ]', ' ', s)
    return ' '.join(s.split())


def main():
    rows = []
    for f in sorted(os.listdir(I100)):
        if not f.endswith('.md') or f == 'README.md':
            continue
        m = f[:-3]
        p110 = os.path.join(I110, PAIRS.get(m, m) + '.md')
        if not os.path.exists(p110):
            continue
        a, b = codes(os.path.join(I100, f)), codes(p110)
        for field in sorted(set(a) & set(b)):
            for code in sorted(set(a[field]) | set(b[field])):
                ma, mb = a[field].get(code, ''), b[field].get(code, '')
                if norm(ma) != norm(mb):
                    rows.append({'mc88100': m, 'mc88110': PAIRS.get(m, m), 'field': field,
                                 'code': code, 'mc88100_meaning': ma, 'mc88110_meaning': mb})
    with open(os.path.join(HERE, 'field-codes.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, ['mc88100', 'mc88110', 'field', 'code', 'mc88100_meaning',
                                'mc88110_meaning'], lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print('%-6s %-4s %-4s  100: %-45s 110: %s' % (r['mc88100'], r['field'], r['code'],
                                                     r['mc88100_meaning'][:45], r['mc88110_meaning']))
    print('%d differing codes' % len(rows))


if __name__ == '__main__':
    main()
