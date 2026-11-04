#!/usr/bin/env python3
"""Split the MC88110 user's manual into one PDF per section, with an outline.

The source is a 626-page image-only scan made with tumble: one 600 dpi CCITT
G4 image per page, no fonts and no text layer. Its outline is one bookmark per
page whose title is merely the page's printed folio ("0007", "03-12",
"10-093", "Index-04", "xBack"); there are no titles at all. So everything a
reader would navigate by has to be rebuilt from OCR (ocr-pages.py):

  * the paragraph headings, from the manual's own table of contents, each one
    then found in the body - a line on a page of its section that begins
    with its paragraph number - so the bookmark points where the heading is
    rather than where the contents page says it is;
  * the figure and table captions, from the two front-matter lists, each
    located at its caption in the body ("Figure 3-2. ...");
  * one bookmark per instruction description in Section 10.1, from
    instruction_pages.py, each verified against its page's running header.

Titles come from the front-matter lists, cleaned of OCR damage by checking
each word against the vocabulary of the manual's own body text, and then of
whatever survived that by the TITLE_FIX table below, which was compiled by
reading the result against the page images.

The folio bookmarks are what make the page ranges exact: every printed folio
maps to exactly one PDF page, so a section starts where its "NN-01" folio is.

Each part is cut losslessly with pdftk, given its outline, and then a hidden
OCR text layer is added with ocrmypdf so it can be searched and copied from.
The page images themselves are not touched (checked by verify-split.py).

Usage: split-mc88110um.py [--outline-only] [--no-ocr]
  --outline-only   print the outline that would be written, and stop
  --no-ocr         cut and bookmark the parts, but skip the text layer
"""
import difflib
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), 'MC88110UM_88110_Users_Manual_1991.pdf')
OCR = os.path.join(HERE, 'ocr')
sys.path.insert(0, HERE)
from instruction_pages import INSTRUCTIONS  # noqa: E402

TITLE = "MC88110 Second Generation RISC Microprocessor User's Manual"

# ---------------------------------------------------------------- parts -----
# (slug, first PDF page, last PDF page, root bookmark, section key). Section
# starts are the pages whose folio bookmark is "NN-01"; the front matter is
# divided at the headings OCR finds on pages 6, 20 and 27.
PARTS = [
    ('00-front-matter',                        1,   5, 'Front Matter', None),
    ('01-table-of-contents',                   6,  19, 'Table of Contents', None),
    ('02-list-of-illustrations',              20,  26, 'List of Illustrations', None),
    ('03-list-of-tables',                     27,  29, 'List of Tables', None),
    ('04-section-01-overview',                30,  53, 'Section 1 - Overview', '1'),
    ('05-section-02-programming-model',       54,  73, 'Section 2 - Programming Model', '2'),
    ('06-section-03-addressing-modes-and-instruction-set-summary', 74, 105,
     'Section 3 - Addressing Modes and Instruction Set Summary', '3'),
    ('07-section-04-floating-point-implementation', 106, 133,
     'Section 4 - Floating-Point Implementation', '4'),
    ('08-section-05-graphics-unit-implementation', 134, 159,
     'Section 5 - Graphics Unit Implementation', '5'),
    ('09-section-06-instruction-and-data-caches', 160, 205,
     'Section 6 - Instruction and Data Caches', '6'),
    ('10-section-07-exceptions',             206, 229, 'Section 7 - Exceptions', '7'),
    ('11-section-08-memory-management-units', 230, 303,
     'Section 8 - Memory Management Units', '8'),
    ('12-section-09-instruction-timing-and-code-scheduling', 304, 381,
     'Section 9 - Instruction Timing and Code Scheduling Considerations', '9'),
    ('13-section-10-instruction-set',        382, 485, 'Section 10 - Instruction Set', '10'),
    ('14-section-11-system-hardware-design', 486, 599,
     'Section 11 - System Hardware Design', '11'),
    ('15-appendix-a-bit-scan-bit-definition', 600, 607,
     'Appendix A - Bit Scan Bit Definition', 'A'),
    ('16-index',                             608, 625, 'Index', None),
    ('17-back-cover',                        626, 626, 'Back Cover', None),
]
SECTION_FOLIO = {'1': '01', '2': '02', '3': '03', '4': '04', '5': '05', '6': '06',
                 '7': '07', '8': '08', '9': '09', '10': '10', '11': '11', 'A': 'A'}

# Front-matter lists: (first page, last page) of each, OCR'd at 600 dpi.
TOC_PAGES = range(6, 20)
LOI_PAGES = range(20, 27)
LOT_PAGES = range(27, 30)

# Words of a title that the vocabulary check cannot repair or would repair
# wrongly, found by reading every bookmark title against the page image.
# Applied to whole titles, keyed by paragraph / figure / table number.
TITLE_FIX = {
    '3.1.3.5': 'Return from Exception (rte) and Illegal Operation (illop) Instruction Addressing',
    '5.5.3': 'Pixel Block Transfer (PixBlt)',
    '8.3.5.4': 'Invalidating BATC Entries',
    '9.5.2': 'Upgrading from an MC88100 Scheduler to an MC88110 Scheduler',
    '11.2.1.2': 'Address Bus (A31-A0)',
    '11.2.2.3': 'Cache Inhibit (CI)',
    '11.2.2.5': 'User Page Attributes (UPA1-UPA0)',
    '11.2.2.7': 'Transfer Size (TSIZ1-TSIZ0)',
    '11.2.2.8': 'Transfer Code (TC3-TC0)',
    '11.2.4.4': 'Snoop Status (SSTAT1-SSTAT0)',
    '11.2.9.3': 'JTAG Test Reset (TRST)',
    '11.3.2.1': 'Write-Back Mode',
    '11.3.4': 'Data Cache State Transitions',
    '11.4.5': 'Arbitration for Split Bus Transactions',
    '11.7.2': 'SSTAT1-SSTAT0 Timing',
    '11.10.2.2': 'BYPASS (111)',
    '11.10.2.5': 'HI-Z (001)',
    'Figure 3-1': 'MC88110 Instruction Set',
    'Figure 4-2': 'Single-Precision Floating-Point Representation of 1.0',
    'Figure 4-3': 'Single-Precision Floating-Point Representation of 1/8 (.125)',
    'Figure 4-6': 'Mapping of Floating-Point Exceptions to IEEE Exception Conditions',
    'Figure 5-2': 'Example 32-Bit Fixed-Point Number (8.24)',
    'Figure 5-6': 'punpk.b rD,rS1',
    'Figure 5-15': 'punpk.n',
    'Figure 5-16': 'punpk.b',
    'Figure 5-17': 'punpk.h',
    'Figure 5-18': 'punpk.b followed by prot by 8',
    'Figure 5-22': 'Example Polygon \u03b1 Value Assignment',
    'Figure 6-3': 'Double Word Alignment',
    'Figure 9-51': 'Example Source Code Which Has Been Converted into Assembly Language',
    'Figure 9-52': 'First Pass Loop Unrolling',
    'Figure 11-43': 'Snoop Hit/Miss Indication (SSTAT1-SSTAT0)',
    'Figure 11-46': 'BR Blocking Protocol',
    'Figure 11-53': 'Hardware Table Search with Indirection',
    'Figure 11-58': 'IEEE 1149.1 Test Logic Block Diagram',
    'Figure 11-61': 'Active High Output Control Cell (IO.Ctl1)',
    'Figure 11-62': 'Bi-Directional Data Cell (IO.Cell)',
    'Figure 11-63': 'Bi-Directional Cell Arrangement',
    'Table 3-3': 'Integer Arithmetic Instructions',
    'Table 5-3': 'pcmp Result String',
    'Table 11-10': 'PSTAT2-PSTAT0 Functionality',
}

# Contents entries that neither OCR pass of the contents pages read at all
# (checked against the page image), with their titles as printed there.
EXTRA_HEADINGS = {
    '9.2.1.4': 'Execution Unit Considerations',
    '11.2.7.1': 'Nonmaskable Interrupt (NMI)',
    '11.10.2.6': 'EXTEST_PULLUP (010)',
}

# Where the body OCR cannot find a heading or caption at all, the page it is
# on, found by looking. Keyed like TITLE_FIX; value is the PDF page.
PAGE_FIX = {
    '11.2.7.1': 500,        # its number OCRs as "11.2.7..."
    'Table 8-5': 241,       # the section tab OCRs as "EE" before the caption
}


# ------------------------------------------------------------- helpers ------
def ocr(page, hi=False):
    path = os.path.join(OCR, '%03d%s.txt' % (page, '-600' if hi else ''))
    with open(path, encoding='utf-8') as f:
        return f.read()


def folio_pages():
    """Printed folio -> PDF page, from the source's per-page bookmarks."""
    out = subprocess.run(['pdftk', SRC, 'dump_data_utf8'], check=True,
                         capture_output=True, text=True).stdout
    folios, title = {}, None
    for line in out.splitlines():
        if line.startswith('BookmarkTitle: '):
            title = line[15:]
        elif line.startswith('BookmarkPageNumber: '):
            folios[title] = int(line[20:])
    return folios


def check_parts(folios):
    pages = 0
    for i, (slug, first, last, root, sec) in enumerate(PARTS):
        assert first == (PARTS[i - 1][2] + 1 if i else 1), slug
        pages += last - first + 1
        if sec:
            # sections of 100 pages or more are numbered NN-001 in the outline
            label = next(l for l in ('%s-01' % SECTION_FOLIO[sec], '%s-001' % SECTION_FOLIO[sec])
                         if l in folios)
            assert folios[label] == first, (slug, label, folios[label])
            head = ' '.join(ocr(first).split()[:2]).upper()
            want = 'APPENDIX A' if sec == 'A' else 'SECTION %s' % sec
            assert head == want, (slug, head)
    assert pages == len(set(folios.values())) == 626, pages


# Vocabulary of the body text, for repairing OCR damage in the list titles.
def vocabulary():
    words = Counter()
    for p in range(30, 608):
        for w in re.findall(r"[A-Za-z][A-Za-z'-]*[A-Za-z]|[A-Za-z]", ocr(p)):
            words[w] += 1
    return words


ACRONYM = re.compile(r'^[A-Z0-9/&-]{2,}s?$')


def clean_word(w, vocab, lower):
    """Repair one word of a list title using the body vocabulary."""
    core = re.sub(r'[^A-Za-z]', '', w)
    if not core or len(core) < 3:
        return w
    # an acronym is a capitalised word the body mostly writes in capitals
    # (not "BUS", which only the headings set in capitals)
    if ACRONYM.match(w) and vocab[w] >= 2 and vocab[w] * 2 > lower[w.lower()]:
        return w
    lw = core.lower()
    # odd capitalisation is OCR damage in a Title Case list ("INStrUCTION").
    # A word the body uses at all is a word: every title is also printed in
    # the body, so even a rare one ("Pinout", "Unparked") occurs there.
    if lower[lw] >= 1:
        fixed = lw
    else:
        cands = difflib.get_close_matches(lw, [k for k, c in lower.items() if c >= 3],
                                          n=1, cutoff=0.8 if len(lw) > 5 else 0.85)
        if not cands:
            return w
        fixed = cands[0]
    if w[0].isupper() or w[0].islower() and False:
        fixed = fixed[0].upper() + fixed[1:]
    return w.replace(core, fixed) if core in w else fixed


MNEMONICS = {m for m, _, _ in INSTRUCTIONS}
SMALL = {'a', 'an', 'and', 'as', 'at', 'by', 'for', 'from', 'in', 'into', 'of',
         'on', 'or', 'the', 'to', 'with', 'vs'}


def clean_title(t, vocab, lower):
    t = re.sub(r'\s+', ' ', t).strip(' .,:;|')
    words = t.split()
    # leader debris the OCR read as short words: "... Bus oo", "Using ee"
    while words and (re.fullmatch(r'[^A-Za-z0-9()]+', words[-1]) or
                     re.fullmatch(r'[oecusnaO0.]{1,4}', words[-1]) and words[-1].lower() not in SMALL
                     and not re.fullmatch(r'\d+\.\d+', words[-1])
                     or re.fullmatch(r'(?:\d[.,]){1,}\d', words[-1])      # "0.0", "2.2"
                     or re.fullmatch(r'[A-Z]', words[-1]) and len(words) > 1):
        words.pop()
    out = []
    for i, w in enumerate(words):
        if any(c.isdigit() for c in w) or re.search(r'[()$<>]', w):
            out.append(w)
            continue
        # clean the parts of "Byte-Ordering", "Write-Through", "R/W" alone
        parts = re.split(r'([-—/])', w)
        c = ''.join(p if p in '-—/' else clean_word(p, vocab, lower) for p in parts)
        c = re.sub(r'(?<=[A-Za-z])[\]|}]+$', '', c)       # "Mode]"
        # the lists write "Write-Back", "Divide-by-Zero", "Round-to-Nearest"
        if '-' in c and c[:1].isupper():
            c = '-'.join(q if q.lower() in SMALL or not q[:1].islower() else q.capitalize()
                         for q in c.split('-'))
        if i and c.lower() in SMALL:
            c = c.lower()
        elif c[:1].islower() and c not in MNEMONICS and vocab[c[:1].upper() + c[1:]]:
            c = c[:1].upper() + c[1:]                      # "system Debugging"
        out.append(c)
    return ' '.join(out)


# ------------------------------------------------------------- lists --------
LEADER = re.compile(r'\s*(?:\.{2,}|[.,:;]\s*\.{2,}|\s\.\s?\.|…).*$')


def strip_leader(t):
    t = LEADER.sub('', t)
    # leaders the OCR read as letters: a long tail of mixed junk
    t = re.sub(r'\s+[.,:;]*[a-z]*(?:[ce]{3,}|[sS]{3,})\S*.*$', '', t)
    return t.strip(' .,:;|')


def _entries(page, hi, number):
    """(number, title) per entry of a front-matter list page. A long title
    wraps onto an indented second line, and only the second line carries the
    dot leaders and the page number; so an entry whose line has no leaders
    takes the following unnumbered line as the rest of its title."""
    entry = None
    for line in ocr(page, hi).splitlines():
        m = re.match(r'^\s*(%s)\.?\s+(?:[.,=—-]\s+)?(\S.*)$' % number, line)
        if m:
            if entry:
                yield entry[0], strip_leader(entry[1])
            entry = [m.group(1), m.group(2), bool(re.search(r'\.{3}|\d-\d+\s*$', m.group(2)))]
        elif not line.strip():
            continue
        elif entry and not entry[2] and not re.match(r'^\s*\S+\s*$', line):
            entry[1] += ' ' + line.strip()
            entry[2] = True
        elif entry:
            entry[2] = True
    if entry:
        yield entry[0], strip_leader(entry[1])


def _toc_lines(page, hi):
    return _entries(page, hi, r'(?:[1-9]|1[01]|A)(?:\.\d{1,2}){1,5}')


def parse_toc():
    """{number: [titles]} of every paragraph heading in the contents, from
    both OCR passes; and the set of numbers both passes agree on."""
    titles, seen = {}, {}
    for hi in (True, False):
        for p in TOC_PAGES:
            for n, t in _toc_lines(p, hi):
                titles.setdefault(n, []).append(t)
                seen.setdefault(n, set()).add(hi)
    both = {n for n, s in seen.items() if len(s) == 2}
    return titles, both


def parse_list(pages):
    """{number: [titles]} of a list of illustrations or tables, both passes."""
    out = {}
    for hi in (True, False):
        for p in pages:
            for n, t in _entries(p, hi, r'(?:[1-9]|1[01]|A)-\d{1,2}'):
                out.setdefault(n, []).append(t)
    return out


def numkey(n):
    return [int(x) if x.isdigit() else -1 for x in re.split(r'[.-]', n)]


# ------------------------------------------------------------- locating -----
def section_of(number):
    return number.replace('-', '.').split('.')[0]


def part_range(sec):
    for slug, first, last, root, s in PARTS:
        if s == sec:
            return first, last
    raise KeyError(sec)


def find_heading(number, start, last):
    """(page, line, text) of the first line, on a page >= start, that begins
    with `number`; text is the heading as set in the body, up to the end of
    a run-in heading ("Program Flow. The instruction unit...")."""
    # "11.2.2.1_ READ/WRITE", "1.2 88000 FAMILY", "11.5.3.6 xmem TRANSACTION"
    pat = re.compile(r'^\s*%s[._]?\s+([A-Za-z0-9].*)$' % re.escape(number))
    for p in range(start, last + 1):
        for i, line in enumerate(ocr(p).splitlines()):
            m = pat.match(line)
            if m:
                return p, i, re.split(r'\.\s|\.$', m.group(1))[0]
    return None, None, None


def body_line(page, pattern):
    """Line index of the first line of `page` matching `pattern`."""
    for i, line in enumerate(ocr(page).splitlines()):
        if re.search(pattern, line):
            return i
    return 0


# The section tab in the margin is a black box with the section number in
# it, which OCRs as a stray "8 |", "| 9" or "Ei" in front of a caption. A
# caption proper is "Figure N-M." followed by its title; where the OCR lost
# the full stop the title must at least be capitalised, which is what tells
# prose that begins a line with a reference ("In Figure 2-11, latches...")
# from a caption ("Figure 8-33 IPAR Format").
CAPTION = re.compile(r'^(?:(?:\||[0-9]{1,2}|Ei|[|][0-9]|[0-9][|])\s*){0,2}\|?\s*'
                     r'(Figure|Table)\s+((?:[1-9]|1[01]|A)-\d{1,2})'
                     r'(?:\.\s+(\S.*)|\s+([A-Z0-9(\[]\S*.*))$',
                     re.M)


def body_captions():
    """{(kind, number): (page, title)} for the first caption of each figure
    and table in the body. A caption is a line opening with "Figure N-M."
    (the black section tab in the margin sometimes OCRs as a stray glyph
    in front of it); "(Continued)" captions are repeats."""
    out = {}
    for p in range(30, 608):
        for i, line in enumerate(ocr(p).splitlines()):
            m = CAPTION.match(line)
            if not m:
                continue
            kind, number, t1, t2 = m.groups()
            title = t1 or t2
            if re.search(r'\((?:Continued|Concluded)', title):
                continue
            out.setdefault((kind, number), (p, i, title.strip()))
    return out


def similar(a, b):
    return difflib.SequenceMatcher(None, a.lower(), b.lower()).ratio()


def header_ok(mnemonic, title, page):
    """Does `page` open with the running header of this instruction?"""
    head = ocr(page).strip().splitlines()[0]
    squeeze = lambda s: re.sub(r'[^a-z0-9]', '', s.lower().replace('i', 'l'))
    # the header is "mnemonic  Title  mnemonic"; the OCR reads c as e
    # ("fem p") and l as I ("Id"), so compare loosely
    return similar(squeeze(mnemonic + title + mnemonic), squeeze(head)) > 0.8


# ------------------------------------------------------------- main ---------
def build_outline():
    folios = folio_pages()
    check_parts(folios)
    vocab = vocabulary()
    lower = Counter()
    for w, c in vocab.items():
        lower[w.lower()] += c

    marks = []          # (pdf page, line on page, level or None for captions, title)
    problems = []

    def decap(t, refs):
        """A heading set in capitals, in the Title Case of the lists: a word
        stays in capitals only if the list readings have it in capitals too
        (MMU, TIC, FPCR - but not USER)."""
        if sum(c.isupper() for c in t) < 0.7 * sum(c.isalpha() for c in t):
            return t
        caps = set(re.findall(r'[A-Z][A-Z0-9]+', ' '.join(refs)))
        def part(w):
            core = w.strip('()')
            if core in caps or not core.isalpha():
                return w
            return re.sub(r'[A-Za-z]+', lambda m: m.group(0).capitalize(), w, count=1)
        return ' '.join('-'.join('/'.join(part(q) for q in p.split('/')) for p in w.split('-'))
                        for w in t.split())

    def best(cands, body=None):
        """Of the cleaned candidate titles, the one most made of real words;
        among equals the body's own heading, which is set larger than the
        lists and reads better; then the one the other readings agree with."""
        cands = [clean_title(c, vocab, lower) for c in cands]
        if body:
            body = clean_title(body, vocab, lower)
            cands.append(body)
        # a heading or caption that wraps is cut short in the body; the
        # list carries it whole
        if body and any(len(c) > len(body) and c.lower().startswith(body.lower()) for c in cands):
            body = None

        def score(t):
            ws = [w.lower() for w in re.findall(r'[A-Za-z]{3,}', t)]
            return (round(sum(lower[w] >= 3 for w in ws) / len(ws), 2) if ws else 0,
                    t == body, sum(similar(t, o) for o in cands))
        return max(cands, key=score)

    # paragraph headings: the 600 dpi pass gives the order, entries only the
    # 300 dpi pass read are slotted in after their predecessor there
    titles, both = parse_toc()
    order = []
    for hi in (True, False):
        prev = None
        for p in TOC_PAGES:
            for n, _ in _toc_lines(p, hi):
                if n not in order:
                    order.insert(order.index(prev) + 1 if prev else len(order), n)
                prev = n
    for number, title in EXTRA_HEADINGS.items():
        titles[number], before = [title], [n for n in order if numkey(n) < numkey(number)]
        both.add(number)
        order.insert(order.index(max(before, key=numkey)) + 1, number)
    prev_sec, cursor, nhead = None, None, 0
    for number in order:
        sec = section_of(number)
        first, last = part_range(sec)
        if sec != prev_sec:
            cursor, prev_sec = first, sec
        page, line, body = find_heading(number, cursor, last)
        if number in PAGE_FIX:
            page, line = PAGE_FIX[number], 0
        if page is None:
            if number in both:
                problems.append('heading %s %s: not found after p.%d'
                                % (number, titles[number][0], cursor))
            continue                    # a misread number from one pass only
        title = TITLE_FIX.get(number) or best(titles[number], decap(body, titles[number]) if body else None)
        cursor = page
        nhead += 1
        marks.append((page, line, number.count('.') + 1, '%s %s' % (number, title)))

    # figures and tables: located at their caption in the body, titled from
    # whichever of the caption and the two list readings reads best
    caps = body_captions()
    for kind, pages in (('Figure', LOI_PAGES), ('Table', LOT_PAGES)):
        listed = parse_list(pages)
        found = {n for k, n in caps if k == kind}
        for number in sorted(set(listed) | found, key=numkey):
            key = '%s %s' % (kind, number)
            page, line, body = caps.get((kind, number), (None, 0, None))
            if key in PAGE_FIX:
                page = PAGE_FIX[key]
                line = body_line(page, r'%s\s+%s\.' % (kind, re.escape(number)))
            if page is None:
                problems.append('%s %s: listed but no caption found' % (key, listed[number][0]))
                continue
            if number not in listed:
                # the list OCR drops lines; every such entry was found present
                # on the page image of the list
                print('   (%s %s: on p.%d, its list line not read by OCR)' % (key, body, page))
            title = TITLE_FIX.get(key) or best(listed.get(number, []), body)
            marks.append((page, line, None, '%s %s. %s' % (kind, number, title)))

    # Section 10.1 instruction descriptions, under heading 10.1
    for mnemonic, page, title in INSTRUCTIONS:
        if not header_ok(mnemonic, title, page):
            problems.append('instruction %s: page %d does not open with its header' % (mnemonic, page))
        marks.append((page, 0, 3, '%s - %s' % (mnemonic, title)))

    return marks, problems, nhead


def nest(marks):
    """Order marks within a part and give captions their level: one below
    the heading above them, so a run of figures does not staircase."""
    marks = sorted(marks, key=lambda m: (m[0], m[1]))
    heading, out = 1, []
    for page, key, level, title in marks:
        if level is None:
            level = heading + 1
        else:
            level = min(level, heading + 1)
            heading = level
        out.append((page, level, title))
    return out


def main():
    outline_only = '--outline-only' in sys.argv
    no_ocr = '--no-ocr' in sys.argv
    marks, problems, nhead = build_outline()
    print('%d headings, %d bookmarks to place' % (nhead, len(marks)))
    for p in problems:
        print('   ' + p)

    work = os.path.join(HERE, 'work')
    os.makedirs(work, exist_ok=True)
    total = nmarks = 0
    listing = []
    for slug, first, last, root, sec in PARTS:
        mine = [m for m in marks if first <= m[0] <= last]
        fixed = [(1, 1, root)] + [(p - first + 1, lv, t) for p, lv, t in nest(mine)]
        listing.append('== %s.pdf (pp. %d-%d)' % (slug, first, last))
        listing += ['%4d %s%s' % (p + first - 1, '  ' * (lv - 1), t) for p, lv, t in fixed]
        nmarks += len(fixed)
        total += last - first + 1
        if outline_only:
            continue
        dest = os.path.join(HERE, slug + '.pdf')
        cut = os.path.join(work, slug + '.cut.pdf')
        subprocess.run(['pdftk', SRC, 'cat', '%d-%d' % (first, last), 'output', cut], check=True)
        data = ['InfoBegin', 'InfoKey: Title', 'InfoValue: %s - %s' % (TITLE, root)]
        for pg, lv, t in fixed:
            data += ['BookmarkBegin', 'BookmarkTitle: %s' % t,
                     'BookmarkLevel: %d' % lv, 'BookmarkPageNumber: %d' % pg]
        with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False, encoding='utf-8') as fh:
            fh.write('\n'.join(data) + '\n')
            info = fh.name
        marked = os.path.join(work, slug + '.marked.pdf')
        try:
            subprocess.run(['pdftk', cut, 'update_info_utf8', info, 'output', marked], check=True)
        finally:
            os.unlink(info)
        os.unlink(cut)
        if no_ocr:
            os.replace(marked, dest)
        else:
            # --skip-text: there is no text anywhere, so every page is OCR'd;
            # -O 0 and --output-type pdf: leave the page images alone.
            subprocess.run(['ocrmypdf', '--quiet', '-l', 'eng', '--skip-text',
                            '--output-type', 'pdf', '--optimize', '0',
                            '--jobs', str(os.cpu_count() or 4),
                            marked, dest + '.tmp'], check=True)
            os.replace(dest + '.tmp', dest)
            os.unlink(marked)
        print('%-62s pp %3d-%3d  %3d pages  %3d bookmarks'
              % (slug + '.pdf', first, last, last - first + 1, len(fixed)))
    with open(os.path.join(work, 'outline.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(listing) + '\n')
    print('total %d pages (source has 626), %d bookmarks; outline in work/outline.txt'
          % (total, nmarks))


if __name__ == '__main__':
    if not os.path.exists(SRC):
        sys.exit('%s not found - see the root README for how to identify it' % SRC)
    main()
