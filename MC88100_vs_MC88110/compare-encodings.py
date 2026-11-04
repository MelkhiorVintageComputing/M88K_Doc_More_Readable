#!/usr/bin/env python3
"""Compare the MC88100 and MC88110 instruction encodings, as the two user's
manuals print them in their opcode summaries.

Inputs (both generated in the sibling split directories from hand
transcriptions that are themselves cross-checked):
  ../MC88100_RISC_Microprocessor_Users_Manual_2ed_1990_Split/opcode-tables.txt
      Tables 3-8 to 3-13 (MC88100 User's Manual, 2nd ed., §3.5)
  ../MC88110UM_88110_Users_Manual_1991_Split/opcode-tables.txt
      Tables 10-1 to 10-7 (MC88110 User's Manual, §10.2)

For every MC88100 encoding it finds the MC88110 encoding(s) of the same
instruction and classifies the pair:

  identical     same fixed bits, same fields
  renamed       same fixed bits; fields named or bounded differently
  refined       the MC88110 fixes bits the MC88100 left variable: some
                MC88100 words of the instruction mean something else
  contained     every MC88100 word of the encoding is the same instruction
                on the MC88110, which gives a meaning to bits the MC88100
                fixed (usually at 0): a new option, default off
  changed       overlapping but neither contains the other
  re-encoded    no overlap at all: the instruction moved
  dropped       no MC88110 encoding of the instruction overlaps it, and
                the opcode means something else (or nothing) on the MC88110

and, separately, every MC88100 encoding that an MC88110 decodes as a
*different* instruction - an MC88100 binary that would silently change
meaning on an MC88110.

Writes encodings.csv and prints a summary; COMPARISON.md is written by hand
from this output and from compare-descriptions.py.
"""
import csv
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
D100 = os.path.join(ROOT, 'MC88100_RISC_Microprocessor_Users_Manual_2ed_1990_Split')
D110 = os.path.join(ROOT, 'MC88110UM_88110_Users_Manual_1991_Split')

# MC88100 mnemonic -> MC88110 mnemonic(s) of the same operation
RENAMED = {'div': ['divs'], 'mul': ['mulu']}

# The legal values of fields whose printed encoding overlaps another
# instruction's, from the manuals' own legends. Rows are expanded into one
# row per legal assignment before they are compared, so that, e.g., the
# MC88100's "ld: 00 P TY" is compared as the encodings it can really take.
LEGAL = {
    # MC88100 Table 3-12, P legend: 00 - Load Unsigned (byte and half-word
    # only), 01 - Load Signed; TY: 10 half word, 11 byte (printed "00").
    ('100', 'ld'): [{'P': '01'}, {'P': '00', 'TY': '10'}, {'P': '00', 'TY': '11'}],
    # MC88100 xmem description (3-92): TY 00 - Byte, 01 - Word.
    ('100', 'xmem'): [{'TY': '00'}, {'TY': '01'}],
    # MC88110 Table 10-7: IL 01, 10, 11 (IL = 00 is rte).
    ('110', 'illop'): [{'IL': '01'}, {'IL': '10'}, {'IL': '11'}],
    # MC88110 Table 10-4: S = 00 is padd / psub.
    ('110', 'padds'): [{'S': '01'}, {'S': '10'}, {'S': '11'}],
    ('110', 'psubs'): [{'S': '01'}, {'S': '10'}, {'S': '11'}],
}


def load(directory, tables):
    spec = importlib.util.spec_from_file_location('mo_' + os.path.basename(directory),
                                                  os.path.join(directory, 'make-opcodes.py'))
    mo = importlib.util.module_from_spec(spec)
    sys.path.insert(0, directory)
    sys.modules.pop('instruction_pages', None)     # each directory has its own
    spec.loader.exec_module(mo)
    sys.path.pop(0)
    mo.SRC = os.path.join(directory, 'opcode-tables.txt')
    parsed, order = mo.parse()
    cpu = '100' if '88100' in directory else '110'
    out = []
    for t in order:
        if not re.fullmatch(tables, t):
            continue
        for r in parsed[t]['rows']:
            rules = LEGAL.get((cpu, base(r.mnemonic)))
            if not rules:
                r.variant = ''
                out.append(r)
                continue
            for rule in rules:
                cells = []
                for hi, lo, v in r.fields:
                    name = v.rstrip('*+')
                    if name in rule:
                        cells.append(rule[name])
                    elif re.fullmatch(r'[01]+[*+]?', v):
                        cells.append(v)
                    else:
                        cells.append('%s:%d' % (v, hi - lo + 1))
                x = mo.Row(r.table, r.page, r.block, r.index, r.label, cells)
                x.variant = ', '.join('%s=%s' % kv for kv in rule.items())
                out.append(x)
    return out


def base(m):
    return m.split('.')[0].rstrip('[]')


def compatible(a, b):
    return all(x == '.' or y == '.' or x == y for x, y in zip(a, b))


def refines(fine, coarse):
    return all(c == '.' or f == c for f, c in zip(fine, coarse))


def undecoded(r):
    return format(getattr(r, 'undecoded', 0), '032b')


def named(r):
    return [(hi, lo, v.rstrip('*+')) for hi, lo, v in r.layout if not re.fullmatch(r'[01]+[*+]?', v)]


def bitdiff(a, b):
    """Bit ranges where two patterns differ, as text."""
    out, i = [], 0
    while i < 32:
        if a[i] != b[i]:
            j = i
            while j < 32 and a[j] != b[j]:
                j += 1
            hi, lo = 31 - i, 31 - (j - 1)
            out.append('%s: %s→%s' % ('%d' % hi if hi == lo else '%d:%d' % (hi, lo), a[i:j], b[i:j]))
            i = j
        else:
            i += 1
    return '; '.join(out)


def label(r):
    return r.mnemonic + (' (%s)' % r.qualifier if r.qualifier else '') + \
        (' [%s]' % r.variant if getattr(r, 'variant', '') else '')


def main():
    m100 = load(D100, r'3-(?:[89]|1[0-3])')
    m110 = load(D110, r'10-[1-7]')
    names100 = {base(r.mnemonic) for r in m100}
    names110 = {base(r.mnemonic) for r in m110}
    rows, classes = [], {}
    for a in m100:
        mn = base(a.mnemonic)
        targets = RENAMED.get(mn, [mn])
        same = [b for b in m110 if base(b.mnemonic) in targets]
        if not same:
            kind, hits = 'dropped', []
        else:
            exact = [b for b in same if b.pattern == a.pattern]
            over = [b for b in same if b.pattern != a.pattern and compatible(a.pattern, b.pattern)]
            if exact:
                hits = exact
                kind = 'identical' if all(named(b) == named(a) for b in exact) else 'renamed'
            elif over:
                hits = over
                if all(refines(b.pattern, a.pattern) for b in over):
                    kind = 'refined'
                elif all(refines(a.pattern, b.pattern) for b in over):
                    kind = 'contained'
                else:
                    kind = 'changed'
            else:
                hits = [max(same, key=lambda b: sum(x == y for x, y in zip(a.pattern, b.pattern)))]
                kind = 're-encoded'
        # what else the MC88110 decodes these words as
        others = [b for b in m110 if base(b.mnemonic) not in targets and compatible(a.pattern, b.pattern)]
        decoded = any(compatible(a.pattern, b.pattern) for b in m110)
        classes[kind] = classes.get(kind, 0) + 1
        # what the MC88110 makes of the bits the MC88100 does not decode
        starred = []
        u = undecoded(a)
        i = 0
        while i < 32:
            if u[i] == '1':
                j = i
                while j < 32 and u[j] == '1':
                    j += 1
                hi, lo = 31 - i, 31 - (j - 1)
                rng = '%d' % hi if hi == lo else '%d:%d' % (hi, lo)
                uses = set()
                for b in hits:
                    parts = []
                    for h, l, v in b.fields:
                        h2, l2 = min(h, hi), max(l, lo)
                        if h2 < l2:
                            continue
                        if re.fullmatch(r'[01]+', v):
                            v = v[h - h2:h - l2 + 1]
                        parts.append('%s=%s' % ('%d' % h2 if h2 == l2 else '%d:%d' % (h2, l2), v))
                    uses.add('|'.join(parts))
                starred.append('%s → %s' % (rng, ' or '.join(sorted(uses)) or '-'))
                i = j
            else:
                i += 1
        und = undecoded(a)
        star = ', '.join(sorted({bitdiff(a.pattern, b.pattern) for b in hits if b.pattern != a.pattern}))
        rows.append({
            'mc88100': label(a), 'mc88100_table': a.table, 'mc88100_fields': a.fields_str(),
            'mc88100_mask': '0x%08X' % a.mask, 'mc88100_match': '0x%08X' % a.match,
            'mc88100_undecoded': '0x%08X' % int(und, 2),
            'class': kind,
            'mc88110': '; '.join(label(b) for b in hits),
            'mc88110_table': '; '.join(sorted({b.table for b in hits})),
            'mc88110_fields': '; '.join(b.fields_str() for b in hits),
            'bit_differences': star,
            'mc88110_decodes_also_as': '; '.join('%s [%s]' % (label(b), b.table) for b in others),
            'mc88110_decodes_at_all': 'yes' if decoded else 'no',
            'mc88100_undecoded_bits_on_mc88110': '; '.join(starred),
        })
    with open(os.path.join(HERE, 'encodings.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

    print('MC88100: %d encodings of %d instructions; MC88110: %d encodings of %d instructions'
          % (len(m100), len(names100), len(m110), len(names110)))
    common = {m for m in names100 if any(t in names110 for t in RENAMED.get(m, [m]))}
    print('common instructions: %d (%s renamed: %s)' % (
        len(common), len(RENAMED), ', '.join('%s→%s' % (k, '/'.join(v)) for k, v in RENAMED.items())))
    print('MC88100 only: %s' % ', '.join(sorted(names100 - common)))
    print('MC88110 only: %s' % ', '.join(sorted(names110 - names100 - {t for v in RENAMED.values() for t in v})))
    for k in ('identical', 'renamed', 'contained', 'refined', 'changed', 're-encoded', 'dropped'):
        print('%-12s %3d' % (k, classes.get(k, 0)))
    print()
    for r in rows:
        if r['class'] not in ('identical',):
            print('%-11s %-12s %-40s | %s  %s' % (r['class'], r['mc88100'], r['mc88100_fields'],
                                                  r['mc88110'], r['bit_differences']))
            if r['class'] == 'renamed':
                print('%-11s %-12s %-40s | %s' % ('', '', '', r['mc88110_fields']))
    print()
    print('Bits the MC88100 does not decode ("*"), and what the MC88110 does with them:')
    for r in rows:
        if r['mc88100_undecoded_bits_on_mc88110']:
            print('  %-12s %s' % (r['mc88100'], r['mc88100_undecoded_bits_on_mc88110']))
    print('MC88100 encodings no MC88110 instruction decodes:')
    for r in rows:
        if r['mc88110_decodes_at_all'] == 'no':
            print('  %-12s %s' % (r['mc88100'], r['mc88100_fields']))
    print('MC88100 encodings an MC88110 decodes as a different instruction:')
    for r in rows:
        if r['mc88110_decodes_also_as']:
            print('  %-12s %s  ->  %s' % (r['mc88100'], r['mc88100_fields'], r['mc88110_decodes_also_as']))


if __name__ == '__main__':
    main()
