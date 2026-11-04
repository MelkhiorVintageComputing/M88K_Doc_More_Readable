#!/usr/bin/env python3
"""Check the encodings of the MC88100 §3.4 instruction descriptions against §3.5.

Every file instructions/<mnemonic>.md carries the encoding diagrams of its
description page(s), transcribed as ```encoding blocks in the syntax of
opcode-tables.txt. Those diagrams and the opcode summary (Tables 3-8 to 3-13)
were printed separately and transcribed separately, so this compares them
(adapted from the MC88110 script of the sibling directory):

  * every description encoding must have the same fixed bits as a summary
    row of the same mnemonic ("identical"); one that is a strict refinement
    or generalisation of a row is reported as such, anything else is a
    MISMATCH;
  * every summary row must be matched by some description encoding;
  * where the fixed bits agree, differences in the named fields (names,
    boundaries) are listed for information.

Exit status is non-zero on a mismatch or an undescribed summary row, unless
it is listed in EXPLAINED with the reason.
"""
import csv
import glob
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('mo', os.path.join(HERE, 'make-opcodes.py'))
mo = importlib.util.module_from_spec(spec)
sys.path.insert(0, HERE)
spec.loader.exec_module(mo)

# (file mnemonic, label, kind) -> reason, for differences looked at and explained.
EXPLAINED = {}

BLOCK = re.compile(r'^```encoding\n(.*?)^```', re.M | re.S)


def base(m):
    return m.split('.')[0].rstrip('[]').split(' ')[0]


def fixed(pattern):
    return pattern


def named(row):
    return [(hi, lo, v) for hi, lo, v in row.layout if not re.fullmatch(r'[01]+', v)]


def main():
    tables, order = mo.parse()
    summary = [r for t in order if re.fullmatch(r'3-(?:[89]|1[0-3])', t) for r in tables[t]['rows']]
    files = sorted(p for p in glob.glob(os.path.join(HERE, 'instructions', '*.md'))
                   if os.path.basename(p) != 'README.md')
    bad = 0
    covered = set()
    stats = {'identical': 0, 'refines': 0, 'generalises': 0, 'MISMATCH': 0}
    for path in files:
        mn = os.path.basename(path)[:-3]
        text = open(path, encoding='utf-8').read()
        blocks = BLOCK.findall(text)
        if not blocks:
            print('%s: no encoding block' % mn)
            bad += 1
            continue
        rows = [r for r in summary if base(r.mnemonic) == mn]
        for blk in blocks:
            for line in blk.strip().splitlines():
                label, sep, cells = line.partition(' : ')
                try:
                    d = mo.Row('3.4', mn, 0, 0, label.strip(), cells.split())
                except SystemExit as e:
                    print('%s: %s' % (mn, e))
                    bad += 1
                    continue
                same = [r for r in rows if r.pattern == d.pattern]
                finer = [r for r in rows if r.pattern != d.pattern and mo_refines(d.pattern, r.pattern)]
                coarser = [r for r in rows if r.pattern != d.pattern and mo_refines(r.pattern, d.pattern)]
                if same:
                    kind, hits = 'identical', same
                elif finer:
                    kind, hits = 'refines', finer
                elif coarser:
                    kind, hits = 'generalises', coarser
                else:
                    kind, hits = 'MISMATCH', []
                stats[kind] += 1
                for r in hits:
                    covered.add(id(r))
                key = (mn, label.strip(), kind)
                if kind != 'identical':
                    why = EXPLAINED.get(key)
                    print('%-8s %-11s %-14s %s  %s%s' % (
                        mn, kind, label.strip(), d.pattern,
                        ', '.join('%s %s' % (r.table, r.pattern) for r in hits) or
                        'summary: ' + ', '.join('%s %s' % (r.table, r.pattern) for r in rows),
                        '  [' + why + ']' if why else ''))
                    bad += kind == 'MISMATCH' and not why
                else:
                    for r in same:
                        if named(r) != named(d) or r.undecoded != d.undecoded:
                            print('%-8s fields      %-14s page: %s | table %s: %s' % (
                                mn, label.strip(), d.fields_str(), r.table, r.fields_str()))
    described = {os.path.basename(p)[:-3] for p in files}
    for r in summary:
        if id(r) not in covered:
            mn = base(r.mnemonic)
            why = EXPLAINED.get((mn, r.label, 'undescribed'))
            print('%-8s %s %s %s %s: summary row matched by no description encoding%s' % (
                mn, 'undescribed' if mn in described else 'NO FILE', r.table, r.label, r.pattern,
                '  [' + why + ']' if why else ''))
            bad += not why
    print('%d files; description encodings: %d identical to a summary row, %d refine one, '
          '%d generalise one, %d match none; %d of %d summary rows matched'
          % (len(files), stats['identical'], stats['refines'], stats['generalises'],
             stats['MISMATCH'], len(covered), len(summary)))
    print('FAIL' if bad else 'OK')
    return 1 if bad else 0


def mo_refines(fine, coarse):
    return all(c == '.' or f == c for f, c in zip(fine, coarse))


if __name__ == '__main__':
    sys.exit(main())
