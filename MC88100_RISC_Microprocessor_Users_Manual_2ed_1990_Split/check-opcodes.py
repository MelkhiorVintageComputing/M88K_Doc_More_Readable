#!/usr/bin/env python3
"""Cross-check the MC88100 Section 3.5 opcode CSVs (adapted from the MC88110 one).

Tables 3-8 to 3-13 and Table 3-14 state the same 77 encodings twice, in
different orders, on different pages - and they were transcribed separately -
so agreement between them is evidence against transcription slips, and
disagreement points at either a slip or the manual. On top of that:

  1. every row's fields tile bits 31..0 exactly, and pattern/mask/match agree
     with the fields;
  2. Table 3-14 holds exactly the encodings of 3-8..3-13, and is in
     ascending numeric order;
  3. no two encodings of different instructions can match the same word;
  4. every mnemonic has a Section 3.4 description and vice versa;
  5. the LLVM M88k backend (llvm-m88k-encodings.csv, from
     extract-llvm-encodings.py, in the MC88110 directory), an independent
     source, refines every encoding: each LLVM instruction usable on the
     MC88100 falls under exactly the manual row of the same mnemonic.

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

TABLES = ['3-8', '3-9', '3-10', '3-11', '3-12', '3-13']

# LLVM mnemonics that are aliases or spellings of a manual mnemonic.
LLVM_ALIAS = {}

# Pairs of instructions whose encodings the manual makes overlap on purpose.
_P = ("ld's P field (bits 29-28, or 13-12) is defined only as 00 = unsigned byte "
      "and half-word and 01 = signed; P = 00 with TY = 00 or 01 is xmem, P = 10 is st, "
      "P = 11 is lda")
INTENDED_OVERLAP = {('xmem', 'ld'): _P, ('ld', 'st'): _P, ('ld', 'lda'): _P}

# Manual encodings the LLVM backend has no instruction for, looked at and
# explained. Anything not listed here fails the check.
NOT_IN_LLVM = {}


def mc88110_only(l):
    """Why an LLVM record that carries no CPU predicate is nevertheless an
    MC88110-only instruction, or None."""
    m, pat = l['mnemonic'], l['pattern']
    if '.wt' in m:
        return 'write-through store (T bit 7), an MC88110 feature (its Table 10-6)'
    if m.startswith('illop'):
        return 'illop exists only on the MC88110 (its Table 10-7)'
    if pat.startswith('100001') and pat[16] == '1':
        return 'floating-point operation on the extended register file (bit 15 = R = 1), an MC88110 feature'
    return None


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
    t8 = table('3-14')

    # 1. tiling and derived columns
    n1 = 0
    for r in rows + t8:
        bit, pat, und = 31, '', ''
        for f in r['fields'].split('|'):
            rng, v = f.split('=', 1)
            hi, _, lo = rng.partition(':')
            hi, lo = int(hi), int(lo or hi)
            if hi != bit or lo > hi:
                print('TILING %s %s: field %s does not start at bit %d' % (r['table'], r['mnemonic'], f, bit))
                bad += 1
            if re.fullmatch(r'[01]+[*+]?', v):
                b = v.rstrip('*+')
                if len(b) != hi - lo + 1:
                    print('WIDTH %s %s: %s' % (r['table'], r['mnemonic'], f))
                    bad += 1
                pat += b
                und += ('1' if v.endswith('*') else '0') * len(b)
            else:
                pat += '.' * (hi - lo + 1)
                und += '0' * (hi - lo + 1)
            bit = lo - 1
        mask = int(''.join('0' if c == '.' else '1' for c in pat), 2)
        if bit != -1 or pat != r['pattern'] or '0x%08X' % mask != r['mask'] \
                or '0x%08X' % int(pat.replace('.', '0'), 2) != r['match'] \
                or '0x%08X' % int(und, 2) != r['undecoded']:
            print('DERIVED %s %s: fields/pattern/mask/match disagree' % (r['table'], r['mnemonic']))
            bad += 1
        n1 += 1
    print('1. %d rows tile bits 31..0 with consistent pattern, mask, match and undecoded' % n1)

    # 2. Table 3-14 against 3-8..3-13: the same encodings (fixed bits) must be
    # there; differences only in field names or marks are listed, not failed
    key = lambda r: (r['mnemonic'], r['qualifier'], r['pattern'])
    a, b = Counter(map(key, rows)), Counter(map(key, t8))
    for k in sorted((a - b).keys()):
        print('ONLY IN 3-8..3-13: %s %s %s' % k)
        bad += 1
    for k in sorted((b - a).keys()):
        print('ONLY IN 3-14: %s %s %s' % k)
        bad += 1
    print('2. Table 3-14: %d rows, %d with the same encoding in Tables 3-8..3-13 (%d rows)'
          % (len(t8), sum((a & b).values()), len(rows)))
    by = {}
    for r in rows:
        by.setdefault(key(r), []).append(r)
    ndiff = 0
    for r in t8:
        for o in by.get(key(r), []):
            if o['fields'] != r['fields'] or o['undecoded'] != r['undecoded']:
                print('   printed differently: %s %s  %s: %s | 3-14: %s' % (
                    r['mnemonic'], r['qualifier'], o['table'], o['fields'], r['fields']))
                ndiff += 1
    print('   %d rows printed differently (field names, "*" marks) in the two places' % ndiff)
    order = []
    for prev, cur in zip(t8, t8[1:]):
        if int(cur['match'], 16) < int(prev['match'], 16):
            order.append((prev, cur))
    for prev, cur in order:
        print('   out of numeric order: %s %s (%s) follows %s %s (%s)' % (
            cur['mnemonic'], cur['qualifier'], cur['match'],
            prev['mnemonic'], prev['qualifier'], prev['match']))
    print('   %d places where Table 3-14 is not in ascending order of match value' % len(order))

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

    # 4. Section 3.4 descriptions
    described = {m for m, _, _, _ in INSTRUCTIONS}
    encoded = {base(r['mnemonic']).rstrip('[]') for r in rows}
    for m in sorted(encoded - described):
        print('   NO DESCRIPTION: %s' % m)
    for m in sorted(described - encoded):
        print('   NO ENCODING: %s' % m)
    bad += len(encoded ^ described)
    print('4. %d mnemonics encoded, %d described in 3.4, %d in both'
          % (len(encoded), len(described), len(encoded & described)))

    # 5. LLVM
    # the MC88100's instructions: those not restricted to the MC88110
    llvm = [r for r in load('../MC88110UM_88110_Users_Manual_1991_Split/llvm-m88k-encodings.csv')
            if r['predicates'] not in ('MC88110', 'Graphics')]
    covered = Counter()
    n88110 = {}
    issues = 0
    for l in llvm:
        lm = base(l['mnemonic'])
        lm = LLVM_ALIAS.get(lm, lm)
        under = [r for r in rows if refines(l['pattern'], r['pattern'])]
        same = [r for r in under if base(r['mnemonic']) == lm]
        for r in same:
            covered[key(r)] += 1
        why88110 = mc88110_only(l)
        if why88110 and not same:
            n88110[why88110] = n88110.get(why88110, 0) + 1
            continue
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
    for why, n in sorted(n88110.items()):
        print('   %3d unpredicated LLVM records left out as MC88110-only: %s' % (n, why))
    print('5. LLVM: %d records usable on the MC88100, each under its own manual row; '
          '%d of %d manual encodings have no LLVM instruction; %d unexplained differences'
          % (len(llvm), len(missing), len(rows), issues))
    bad += issues

    print('FAIL' if bad else 'OK')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
