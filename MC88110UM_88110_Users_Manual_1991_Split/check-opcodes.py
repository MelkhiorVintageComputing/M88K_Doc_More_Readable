#!/usr/bin/env python3
"""Cross-check the Section 10.2 opcode CSVs.

Tables 10-1 to 10-7 and Table 10-8 state the same 97 encodings twice, in
different orders, on different pages - and they were transcribed separately -
so agreement between them is evidence against transcription slips, and
disagreement points at either a slip or the manual. On top of that:

  1. every row's fields tile bits 31..0 exactly, and pattern/mask/match agree
     with the fields;
  2. Table 10-8 holds exactly the encodings of 10-1..10-7, and is in
     ascending numeric order;
  3. no two encodings of different instructions can match the same word;
  4. every mnemonic has a Section 10.1 description and vice versa;
  5. the LLVM M88k backend (llvm-m88k-encodings.csv, from
     extract-llvm-encodings.py), an independent source written from the
     manuals, refines every encoding: each LLVM instruction usable on the
     MC88110 falls under exactly the manual row of the same mnemonic.

Exit status is non-zero if any check reports an unexplained difference.
"""
import csv
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from instruction_pages import INSTRUCTIONS  # noqa: E402

TABLES = ['10-1', '10-2', '10-3', '10-4', '10-5', '10-6', '10-7']

# LLVM mnemonics that are aliases or spellings of a manual mnemonic.
LLVM_ALIAS = {'lda': 'lda[]', 'illop1': 'illop', 'illop2': 'illop', 'illop3': 'illop'}

# Pairs of instructions whose encodings the manual makes overlap on purpose.
INTENDED_OVERLAP = {
    ('padd', 'padds'): 'padds with S = 00 is padd ("00-padd, nonsaturating" in the S legend)',
    ('psub', 'psubs'): 'psubs with S = 00 is psub, by the same legend',
    ('rte', 'illop'): 'illop with IL = 00 is rte; the IL legend defines only 01, 10 and 11',
}

# Manual encodings the LLVM backend has no instruction for, looked at and
# explained. Anything not listed here fails the check.
NOT_IN_LLVM = {
    'muls': 'LLVM defines no signed multiply at all (only mulu, mulu.d and the '
            'MC88100 mul); a gap in the backend, not in the manual. The encoding was '
            'checked against the muls description itself (10-58, PDF page 439)',
}


def load(path):
    with open(os.path.join(HERE, path), encoding='utf-8') as f:
        lines = [l for l in f if not l.startswith('#')]
    return list(csv.DictReader(lines))


def compatible(a, b):
    """Some 32-bit word matches both patterns."""
    return all(x == '.' or y == '.' or x == y for x, y in zip(a, b))


def refines(fine, coarse):
    """Every word matching `fine` matches `coarse`."""
    return all(c == '.' or f == c for f, c in zip(fine, coarse))


def base(m):
    return m.split('.')[0]


def main():
    bad = 0
    def table(t):
        return load(next(f for f in sorted(os.listdir(HERE))
                         if f.startswith('opcodes-table-%s-' % t)))
    rows = [r for t in TABLES for r in table(t)]
    t8 = table('10-8')

    # 1. tiling and derived columns
    n1 = 0
    for r in rows + t8:
        bit, pat = 31, ''
        for f in r['fields'].split('|'):
            rng, v = f.split('=', 1)
            hi, _, lo = rng.partition(':')
            hi, lo = int(hi), int(lo or hi)
            if hi != bit or lo > hi:
                print('TILING %s %s: field %s does not start at bit %d' % (r['table'], r['mnemonic'], f, bit))
                bad += 1
            if re.fullmatch(r'[01]+', v):
                if len(v) != hi - lo + 1:
                    print('WIDTH %s %s: %s' % (r['table'], r['mnemonic'], f))
                    bad += 1
                pat += v
            else:
                pat += '.' * (hi - lo + 1)
            bit = lo - 1
        mask = int(''.join('0' if c == '.' else '1' for c in pat), 2)
        if bit != -1 or pat != r['pattern'] or '0x%08X' % mask != r['mask'] \
                or '0x%08X' % int(pat.replace('.', '0'), 2) != r['match']:
            print('DERIVED %s %s: fields/pattern/mask/match disagree' % (r['table'], r['mnemonic']))
            bad += 1
        n1 += 1
    print('1. %d rows tile bits 31..0 with consistent pattern, mask and match' % n1)

    # 2. Table 10-8 against 10-1..10-7
    key = lambda r: (r['mnemonic'], r['qualifier'], r['fields'])
    a, b = Counter(map(key, rows)), Counter(map(key, t8))
    for k in sorted((a - b).keys()):
        print('ONLY IN 10-1..10-7: %s %s %s' % k)
        bad += 1
    for k in sorted((b - a).keys()):
        print('ONLY IN 10-8: %s %s %s' % k)
        bad += 1
    print('2. Table 10-8: %d rows, %d in common with Tables 10-1..10-7 (%d rows)'
          % (len(t8), sum((a & b).values()), len(rows)))
    order = []
    for prev, cur in zip(t8, t8[1:]):
        if int(cur['match'], 16) < int(prev['match'], 16):
            order.append((prev, cur))
    for prev, cur in order:
        print('   out of numeric order: %s %s (%s) follows %s %s (%s)' % (
            cur['mnemonic'], cur['qualifier'], cur['match'],
            prev['mnemonic'], prev['qualifier'], prev['match']))
    print('   %d places where Table 10-8 is not in ascending order of match value' % len(order))

    # 3. overlaps between different instructions
    over = []
    for i, r in enumerate(rows):
        for s in rows[i + 1:]:
            if (r['mnemonic'], r['qualifier']) != (s['mnemonic'], s['qualifier']) \
                    and compatible(r['pattern'], s['pattern']):
                over.append((r, s))
    unexplained = 0
    for r, s in over:
        why = INTENDED_OVERLAP.get((r['mnemonic'], s['mnemonic'])) \
            or INTENDED_OVERLAP.get((s['mnemonic'], r['mnemonic']))
        print('   %s %s %s %s / %s %s %s%s' % ('overlap' if why else 'OVERLAP',
                                             r['table'], r['mnemonic'], r['qualifier'],
                                             s['table'], s['mnemonic'], s['qualifier'],
                                             ': ' + why if why else ''))
        unexplained += not why
    print('3. %d pairs of different instructions whose encodings overlap, %d unexplained'
          % (len(over), unexplained))
    bad += unexplained

    # 4. Section 10.1 descriptions
    described = {m for m, _, _ in INSTRUCTIONS}
    encoded = {base(r['mnemonic']).rstrip('[]') for r in rows}
    for m in sorted(encoded - described):
        print('   NO DESCRIPTION: %s' % m)
    for m in sorted(described - encoded):
        print('   NO ENCODING: %s' % m)
    bad += len(encoded ^ described)
    print('4. %d mnemonics encoded, %d described in 10.1, %d in both'
          % (len(encoded), len(described), len(encoded & described)))

    # 5. LLVM
    llvm = [r for r in load('llvm-m88k-encodings.csv') if r['predicates'] != 'NotMC88110']
    covered = Counter()
    issues = 0
    for l in llvm:
        lm = base(l['mnemonic'])
        lm = LLVM_ALIAS.get(lm, lm)
        under = [r for r in rows if refines(l['pattern'], r['pattern'])]
        same = [r for r in under if base(r['mnemonic']) == lm]
        for r in same:
            covered[key(r)] += 1
        if same and all(base(r['mnemonic']) == lm or
                        tuple(sorted((lm, base(r['mnemonic'])))) in
                        {tuple(sorted(k)) for k in INTENDED_OVERLAP} for r in under):
            continue
        near = [r for r in rows if base(r['mnemonic']) == lm and compatible(l['pattern'], r['pattern'])]
        print('   LLVM %-12s %-30s %s %s  under: %s  same-mnemonic overlapping: %s' % (
            l['record'], l['asm'], l['pattern'], l['predicates'] or '-',
            ', '.join('%s %s' % (r['table'], r['mnemonic']) for r in under) or 'none',
            ', '.join('%s %s %s' % (r['table'], r['mnemonic'], r['pattern']) for r in near) or 'none'))
        issues += 1
    missing = [r for r in rows if not covered[key(r)]]
    for r in missing:
        why = NOT_IN_LLVM.get(r['mnemonic'])
        print('   %s: %s %s %s %s%s' % ('not in llvm' if why else 'NOT IN LLVM', r['table'],
                                       r['mnemonic'], r['qualifier'], r['pattern'],
                                       ' - ' + why if why else ''))
        issues += not why
    print('5. LLVM: %d records usable on the MC88110, each under its own manual row; '
          '%d of %d manual encodings have no LLVM instruction; %d unexplained differences'
          % (len(llvm), len(missing), len(rows), issues))
    bad += issues

    print('FAIL' if bad else 'OK')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
