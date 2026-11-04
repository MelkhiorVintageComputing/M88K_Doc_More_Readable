#!/usr/bin/env python3
"""Turn the MC88100 Section 3.5 transcription into CSV and a markdown view.

Input:  opcode-tables.txt (hand transcription of Tables 3-8 to 3-14 and the
        two general SFU formats of 3.5.3; see its header for the syntax).
Output: opcodes-table-3-N-<slug>.csv    one per table, rows in printed order
        opcodes.csv                     Tables 3-8 to 3-13 combined
        opcode-formats.csv              the two general SFU formats
        opcode-field-legend.csv         every table's field legend
        OPCODES.md                      all of the above, readable

Each row gets its layout as fields (MSB first, "hi:lo=VALUE"), a 32-character
pattern (fixed bits as 0/1, variable bits as '.'), and mask/match words:
an instruction word w is that row's encoding iff (w & mask) == match.
Fixed bits the manual marks "*" ("The MC88100 does not decode these bits;
however, assemble as shown") are fixed in pattern, mask and match - they are
what an assembler must emit - and are also listed in the `undecoded` mask.
This is the MC88110 script of the sibling directory, adapted.
"""
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'opcode-tables.txt')

DEFAULT_WIDTH = {'D': 5, 'S1': 5, 'S2': 5, 'IMM16': 16, 'SIMM16': 16}

# PDF pages of each Section 3.4 instruction description, keyed by mnemonic.
# Verified against the running header of each page by split-mc88100um.py.
from instruction_pages import INSTRUCTIONS, INSTRUCTION_PAGES, FIRST_PAGE_OF_3_1  # noqa: E402

PART = '06-section-03-addressing-modes-and-instruction-set.pdf'
FIXED = re.compile(r'[01]+[*+]?')


def bits(v):
    return v.rstrip('*+')


class Row:
    def __init__(self, table, page, block, index, label, cells):
        self.table, self.page, self.block, self.index = table, page, block, index
        self.label = label
        m = re.match(r'^(\S+)(?:\s+\((\w+)\))?$', label)
        self.mnemonic = m.group(1) if m else label
        self.qualifier = m.group(2) or '' if m else ''
        self.fields = []           # (hi, lo, value) value = bits or name
        bit = 31
        for cell in cells:
            if FIXED.fullmatch(cell):
                width, value = len(bits(cell)), cell
            else:
                name, _, w = cell.partition(':')
                base = name.rstrip('*+')
                width = int(w) if w else DEFAULT_WIDTH.get(base, 1 if len(base) == 1 else None)
                if width is None:
                    sys.exit('%s %s: no width for field %r' % (table, label, cell))
                value = name
            self.fields.append((bit, bit - width + 1, value))
            bit -= width
        if bit != -1:
            sys.exit('%s block %d %s: %d bits, not 32' % (table, block, label, 31 - bit))
        # merge adjacent unmarked fixed runs, which the table splits only for layout
        merged = []
        for hi, lo, v in self.fields:
            if merged and re.fullmatch(r'[01]+', v) and re.fullmatch(r'[01]+', merged[-1][2]):
                phi, _, pv = merged.pop()
                merged.append((phi, lo, pv + v))
            else:
                merged.append((hi, lo, v))
        self.layout = merged
        pattern, undecoded = '', ''
        for hi, lo, v in self.fields:
            fixed = FIXED.fullmatch(v)
            pattern += bits(v) if fixed else '.' * (hi - lo + 1)
            undecoded += ('1' if fixed and v.endswith('*') else '0') * (hi - lo + 1)
        self.pattern = pattern
        self.undecoded = int(undecoded, 2)
        self.mask = int(''.join('0' if c == '.' else '1' for c in pattern), 2)
        self.match = int(pattern.replace('.', '0'), 2)

    def fields_str(self):
        return '|'.join(('%d' % hi if hi == lo else '%d:%d' % (hi, lo)) + '=' + v
                        for hi, lo, v in self.layout)


def parse():
    tables, order = {}, []
    cur = None
    for n, line in enumerate(open(SRC, encoding='utf-8'), 1):
        line = line.rstrip('\n')
        if not line.strip() or line.startswith('#'):
            continue
        if line.startswith('table '):
            _, tid, page, title = line.split(' ', 3)
            cur = {'id': tid, 'page': page, 'title': title, 'rows': [],
                   'legend': [], 'notes': [], 'block': 0}
            tables[tid] = cur
            order.append(tid)
        elif line == 'block':
            cur['block'] += 1
        elif line.startswith('legend '):
            name, _, text = line[7:].partition(' : ')
            cur['legend'].append((name, text))
        elif line.startswith('note '):
            cur['notes'].append(line[5:])
        else:
            label, sep, cells = line.partition(' : ')
            if not sep:
                sys.exit('opcode-tables.txt:%d: cannot parse %r' % (n, line))
            cur['rows'].append(Row(cur['id'], cur['page'], cur['block'],
                                   len(cur['rows']) + 1, label.strip(), cells.split()))
    return tables, order


def slug(title):
    return re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')


HEADER = ['table', 'page', 'block', 'row', 'mnemonic', 'qualifier', 'fields',
          'pattern', 'mask', 'match', 'undecoded']


def row_dict(r):
    return {'table': r.table, 'page': r.page, 'block': r.block, 'row': r.index,
            'mnemonic': r.mnemonic, 'qualifier': r.qualifier,
            'fields': r.fields_str(), 'pattern': r.pattern,
            'mask': '0x%08X' % r.mask, 'match': '0x%08X' % r.match,
            'undecoded': '0x%08X' % r.undecoded}


def write_csv(path, rows):
    with open(os.path.join(HERE, path), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, HEADER, lineterminator='\n')
        w.writeheader()
        for r in rows:
            w.writerow(row_dict(r))


def md_escape(s):
    return s.replace('|', '\\|').replace('*', '\\*').replace('[', '\\[').replace(']', '\\]')


def md_mnemonic(r):
    """The mnemonic, bold, linked to its Section 3.4 description file."""
    b = r.mnemonic.split('.')[0].rstrip('[]')
    text = '**%s**' % md_escape(r.mnemonic)
    if os.path.exists(os.path.join(HERE, 'instructions', b + '.md')):
        text = '[%s](instructions/%s.md)' % (text, b)
    return text + (' (%s)' % r.qualifier if r.qualifier else '')


def md_block(rows):
    """One markdown table for one printed block: a column per bit range,
    the ranges being the union of every row's field boundaries."""
    cuts = {32, 0}
    for r in rows:
        for hi, lo, v in r.fields:
            cuts.add(hi + 1)
            cuts.add(lo)
    cuts = sorted(cuts, reverse=True)
    segs = [(cuts[i] - 1, cuts[i + 1]) for i in range(len(cuts) - 1)]
    head = ['Mnemonic'] + [('%d' % hi if hi == lo else '%d–%d' % (hi, lo)) for hi, lo in segs] \
        + ['Mask', 'Match']
    out = ['| ' + ' | '.join(head) + ' |',
           '|' + '---|' + ':-:|' * len(segs) + '---|---|']
    for r in rows:
        cells = []
        for shi, slo in segs:
            for hi, lo, v in r.fields:
                if hi >= shi and lo <= slo:
                    if FIXED.fullmatch(v):
                        mark = v[len(bits(v)):]
                        piece = bits(v)[hi - shi:hi - slo + 1]
                        cells.append('`%s`%s' % (piece, md_escape(mark.replace('+', '†'))
                                                if slo == lo else ''))
                    elif hi == shi:
                        cells.append(md_escape(v))
                    else:
                        cells.append('…')
                    break
        out.append('| ' + ' | '.join([md_mnemonic(r)] + cells + ['`0x%08X`' % r.mask, '`0x%08X`' % r.match]) + ' |')
    return out


def write_instruction_index(rows):
    """instructions/README.md: one line per Section 3.4 description."""
    d = os.path.join(HERE, 'instructions')
    if not os.path.isdir(d):
        return
    out = ['# MC88100 instruction descriptions — Section 3.4', '',
           'One file per instruction description of Section 3.4 of the manual, transcribed from',
           'the page images: operation, assembler syntax, exceptions, description, encoding and',
           'field legend. Each encoding is written as an `encoding` block in the syntax of',
           '[`../opcode-tables.txt`](../opcode-tables.txt) and checked against the opcode summary',
           '([`../OPCODES.md`](../OPCODES.md)) by',
           '[`../check-instruction-encodings.py`](../check-instruction-encodings.py).',
           'Misprints and inconsistencies found on a page are listed in that file\'s',
           '*Transcription notes*.', '',
           '| Instruction | Title | Printed pages | Encodings | Notes |', '|---|---|---|--:|:-:|']
    for m, first, last, title in INSTRUCTIONS:
        a, b = first - FIRST_PAGE_OF_3_1 + 1, last - FIRST_PAGE_OF_3_1 + 1
        path = os.path.join(d, m + '.md')
        text = open(path, encoding='utf-8').read() if os.path.exists(path) else ''
        n = len(re.findall(r'^```encoding', text, re.M))
        notes = 'yes' if '## Transcription notes' in text else ''
        out.append('| [**%s**](%s.md) | %s | [%s](../%s#page=%d) | %d | %s |'
                   % (m, m, title, '3-%d' % a if a == b else '3-%d–3-%d' % (a, b), PART, a, n, notes))
    out.append('')
    with open(os.path.join(d, 'README.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out))


def main():
    tables, order = parse()
    numbered = [t for t in order if re.fullmatch(r'3-\d+', t)]
    for tid in numbered:
        t = tables[tid]
        t['csv'] = 'opcodes-table-%s-%s.csv' % (tid, slug(t['title']))
        write_csv(t['csv'], t['rows'])
    write_csv('opcodes.csv', [r for tid in numbered if tid != '3-14' for r in tables[tid]['rows']])
    write_csv('opcode-formats.csv', tables['3-format']['rows'])
    with open(os.path.join(HERE, 'opcode-field-legend.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['table', 'field', 'meaning'])
        for tid in order:
            for name, text in tables[tid]['legend']:
                w.writerow([tid, name, text])

    md = ['# MC88100 opcode summary — Section 3.5 as data', '',
          'Generated by [`make-opcodes.py`](make-opcodes.py) from the hand transcription in',
          '[`opcode-tables.txt`](opcode-tables.txt) and checked by',
          '[`check-opcodes.py`](check-opcodes.py); see [README.md](README.md#the-section-35-opcode-tables).',
          'Source: printed pages 3-95 to 3-104 of the manual, in',
          '[`%s`](%s).' % (PART, PART), '',
          'Bit ranges are inclusive, MSB first. Fixed bits are shown in `code`; a named',
          'field spanning several columns is named in its first column and continued',
          'with `…`. An instruction word *w* has a row\'s encoding iff',
          '*w* & **Mask** = **Match**. A `*` after fixed bits marks bits the manual says',
          '"The MC88100 does not decode ... however, assemble as shown"; `†` marks the',
          'lda bit that "causes privilege violation exception if bit is set and instruction',
          'is executed in user mode". The CSVs give the `*` bits as an `undecoded` mask.', '',
          '| Table | Title | Rows | CSV |', '|---|---|--:|---|']
    for tid in numbered:
        t = tables[tid]
        md.append('| [%s](#table-%s) | %s | %d | [`%s`](%s) |' % (
            tid, tid, t['title'], len(t['rows']), t['csv'], t['csv']))
    md += ['', 'Also: [`opcodes.csv`](opcodes.csv) (Tables 3-8 to 3-13 together), '
           '[`opcode-formats.csv`](opcode-formats.csv) (the general SFU formats of 3.5.3) and '
           '[`opcode-field-legend.csv`](opcode-field-legend.csv) (every legend).', '']

    def emit(tid, heading):
        t = tables[tid]
        md.append(heading)
        md.append('')
        md.append('Printed page %s.' % t['page'])
        md.append('')
        blocks = sorted({r.block for r in t['rows']})
        for b in blocks:
            md.extend(md_block([r for r in t['rows'] if r.block == b]))
            md.append('')
        if t['legend']:
            md.append('| Field | Meaning |')
            md.append('|---|---|')
            for name, text in t['legend']:
                md.append('| %s | %s |' % (md_escape(name), md_escape(text)))
            md.append('')
        for note in t['notes']:
            md.append('> *Note:* ' + note)
            md.append('')

    emit('3-format', '## General SFU formats (3.5.3)')
    for tid in numbered:
        emit(tid, '<a id="table-%s"></a>\n## Table %s. %s' % (tid, tid, tables[tid]['title']))

    # index by mnemonic
    md += ['## Index by mnemonic', '',
           'Every encoding of Tables 3-8 to 3-13, alphabetically, with the page of the',
           "instruction's description in Section 3.4 (printed folio, which is also the",
           'page number within `%s`).' % PART, '',
           '| Mnemonic | Table | Fields | Mask | Match | Description |', '|---|---|---|---|---|---|']
    allrows = [r for tid in numbered if tid != '3-14' for r in tables[tid]['rows']]
    for r in sorted(allrows, key=lambda r: (r.mnemonic, r.qualifier, r.table, r.block, r.index)):
        base = r.mnemonic.split('.')[0].rstrip('[]')
        pg = INSTRUCTION_PAGES.get(base)
        # printed folio 3-N is page N of the Section 3 part
        n = pg - FIRST_PAGE_OF_3_1 + 1 if pg else None
        desc = '[3-%d](%s#page=%d)' % (n, PART, n) if pg else '—'
        md.append('| %s | [%s](#table-%s) | `%s` | `0x%08X` | `0x%08X` | %s |' % (
            md_mnemonic(r), r.table, r.table, r.fields_str().replace('|', '\\|'), r.mask, r.match, desc))
    md.append('')
    with open(os.path.join(HERE, 'OPCODES.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(md))
    write_instruction_index(allrows)
    print('%d tables, %d rows (%d in 3-8..3-13, %d in 3-14)' % (
        len(numbered), sum(len(tables[t]['rows']) for t in numbered),
        len(allrows), len(tables['3-14']['rows'])))


if __name__ == '__main__':
    main()
