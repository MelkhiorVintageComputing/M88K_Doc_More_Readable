#!/usr/bin/env python3
"""Split the MC88100 user's manual into one PDF per section, with an outline.

The source is a 334-page scan run through Acrobat 9's Paper Capture: one
600 dpi JBIG2 image per page (the cover a JPEG) with an invisible OCR text
layer, and no outline at all. The text layer is good enough to work from
(it is cached per page into text/ by `pdftotext -layout`), and it is kept as
it is in the parts.

The outline is rebuilt from the manual's own front matter:

  * paragraph headings from the table of contents, each placed on the page
    whose running footer carries the folio the contents give, and verified
    by finding the paragraph number at the head of a line on that page (or,
    failing that, searched for forward through its section);
  * figure and table captions from the two lists, each located at its
    caption in the body;
  * one bookmark per instruction description of Section 3.4, from
    instruction_pages.py, verified against the running header of every page
    of the entry.

Titles are taken from the contents and lists, whose text layer reads well;
the residual OCR damage ("bbO", "LogicaL") is repaired by TITLE_FIX, which
was compiled by reading the whole outline against the pages.

Usage: split-mc88100um.py [--outline-only]
"""
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), 'MC88100_RISC_Microprocessor_Users_Manual_2ed_1990.pdf')
TEXT = os.path.join(HERE, 'text')
sys.path.insert(0, HERE)
from instruction_pages import INSTRUCTIONS  # noqa: E402

TITLE = "MC88100 RISC Microprocessor User's Manual, Second Edition"
NPAGES = 334

# (slug, first PDF page, last PDF page, root bookmark, section key)
PARTS = [
    ('00-front-matter',                          1,   5, 'Front Matter', None),
    ('01-table-of-contents',                     6,  13, 'Table of Contents', None),
    ('02-list-of-illustrations',                14,  15, 'List of Illustrations', None),
    ('03-list-of-tables',                       16,  17, 'List of Tables', None),
    ('04-section-01-introduction',              18,  31, 'Section 1 - Introduction', '1'),
    ('05-section-02-programming-model',         32,  55, 'Section 2 - Programming Model', '2'),
    ('06-section-03-addressing-modes-and-instruction-set', 56, 159,
     'Section 3 - Addressing Modes and Instruction Set', '3'),
    ('07-section-04-signal-description',       160, 167, 'Section 4 - Signal Description', '4'),
    ('08-section-05-bus-operation',            168, 189, 'Section 5 - Bus Operation', '5'),
    ('09-section-06-exceptions',               190, 237, 'Section 6 - Exceptions', '6'),
    ('10-section-07-instruction-execution-timing', 238, 275,
     'Section 7 - Instruction Execution Timing', '7'),
    ('11-section-08-applications-information', 276, 293,
     'Section 8 - Applications Information', '8'),
    ('12-section-09-electrical-characteristics', 294, 299,
     'Section 9 - Electrical Characteristics', '9'),
    ('13-section-10-ordering-information-and-mechanical-data', 300, 303,
     'Section 10 - Ordering Information and Mechanical Data', '10'),
    ('14-glossary',                            304, 309, 'Glossary', 'GLOSSARY'),
    ('15-index',                               310, 315, 'Index', 'INDEX'),
    ('16-tab-index',                           316, 317, 'Thumb-Tab Index', None),
    ('17-mc88k33ec-electrical-characteristics-33mhz', 318, 329,
     'MC88100 and MC88200 Electrical Characteristics - 33 MHz (MC88K33EC/D)', None),
    ('18-foldout-figures-9-2-and-9-3',         330, 333,
     'Foldout - Figures 9-2 and 9-3', None),
    ('19-back-cover',                          334, 334, 'Back Cover', None),
]

TOC_PAGES = range(6, 14)
LOI_PAGES = range(14, 16)
LOT_PAGES = range(16, 18)

# Titles the text layer misreads, fixed after reading the outline against
# the pages. Keyed by paragraph number, "Figure N-M" or "Table N-M".
TITLE_FIX = {
    '1.2.2': 'Reduced Instruction Set',
    '3.1.3.3.1': 'Bit-Test Branch Instructions (bb0, bb1, bcnd)',
    '3.3.1.2': 'Shift Right Logical',
    '4.1.2': 'Data Bus (D31-D0)',
    '4.1.3': 'Data Supervisor/User Select (DS/U)',
    '4.1.4': 'Data Read/Write (DR/W)',
    '4.1.5': 'Data Bus Lock (DLOCK)',
    '4.1.6': 'Data Byte Enable (DBE3-DBE0)',
    '4.1.7': 'Data Reply (DR1-DR0)',
    '4.2.2': 'Code Bus (C31-C0)',
    '4.2.3': 'Code Supervisor/User Select (CS/U)',
    '4.2.5': 'Code Reply (CR1-CR0)',
    '4.3.1': 'Interrupt (INT)',
    '4.3.2': 'Phase Lock Enable (PLLEN)',
    '4.4.1': 'Clock (CLK)',
    '5.3.4': 'Locked P Bus Operations',
    '5.4': 'Reset Timing and Phase Locking',
    '5.4.1': 'Phase-Locked Loop Operation',
    '6.5.5': 'Trap Instruction tcnd, tb1, tb0 Exception (Vector Offset $400-$7F8)',
    # the contents print "(FPHS2)" for the low register; the body has FPLS2
    '6.8.1.7': 'Floating-Point Source 2 Operand Low Register (FPLS2)',
    # the contents misspell these two; the body spells them correctly
    '8.4.2': 'Synchronization Operations',
    'Figure 9-4': 'Drive Levels and Test Points for AC Specifications',
    'Figure 5-7': 'Instruction Accesses During Stall',
    'Figure 7-6': 'ld.d Followed by ld.d Timing (Example)',
}

# Entries whose page cannot be found from the text layer, found by looking.
# A value is a PDF page, or (page, regex of the line the entry is on[, offset]).
PAGE_FIX = {
    'Figure 9-2': 330,      # foldout, bound after the data sheet
    'Figure 9-3': 332,
    'Figure 6-2': (194, r'^\s*6\.3 EXCEPTION', -1),  # caption not in the text layer
    '6.8.1': (220, r'^\s*6\.S\.1 '),         # "8" read as "S"
    '6.8.1.1': (221, r'^\s*6\.S\.1\.1 '),
}


def fixed_page(key):
    v = PAGE_FIX.get(key)
    if isinstance(v, tuple):
        return v[0], line_of(v[0], v[1]) + (v[2] if len(v) > 2 else 0)
    return (v, None) if v else (None, None)


def text(page):
    """A page's text layer, with the OCR's middle dot ("Table 6·1") read
    as the hyphen it is."""
    with open(os.path.join(TEXT, '%03d.txt' % page), encoding='utf-8') as f:
        return f.read().replace('·', '-')


def ensure_text():
    os.makedirs(TEXT, exist_ok=True)
    for p in range(1, NPAGES + 1):
        dst = os.path.join(TEXT, '%03d.txt' % p)
        if not os.path.exists(dst):
            subprocess.run(['pdftotext', '-f', str(p), '-l', str(p), '-layout', SRC, dst],
                           check=True)


FOLIO = re.compile(r'((?:\d{1,2}|GLOSSARY|INDEX)-\d{1,3}|[ivx]+)')


def folios():
    """Printed folio -> PDF page, from each page's running footer."""
    out = {}
    for p in range(1, NPAGES + 1):
        lines = [l for l in text(p).splitlines() if re.search(r'[A-Za-z0-9]', l)]
        if not lines or "USER'S MANUAL" not in lines[-1].upper().replace('’', "'"):
            continue
        foot = re.sub(r"M\S{0,2}88\S{3}\s+USER'?S\s+MANUAL", ' ', lines[-1], flags=re.I)
        foot = foot.replace('MOTOROLA', ' ')
        m = FOLIO.search(foot)
        if m:
            out.setdefault(m.group(1).upper() if '-' in m.group(1) else m.group(1), p)
    return out


ROMAN = ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii', 'ix', 'x', 'xi', 'xii', 'xiii', 'xiv']


def expected_folios():
    """Printed folio -> PDF page as it must be: consecutive within each part
    from N-1 on its first page, and iii to xiv over the contents and lists
    (the title page is i, its back ii)."""
    out = {}
    for slug, first, last, root, sec in PARTS:
        if sec:
            for p in range(first, last + 1):
                out['%s-%d' % (sec, p - first + 1)] = p
    for p in range(4, 18):
        out[ROMAN[p - 4]] = p
    return out


def check_parts(fol):
    """Every footer the text layer reads must agree with the expected folio."""
    n = 0
    for i, (slug, first, last, root, sec) in enumerate(PARTS):
        assert first == (PARTS[i - 1][2] + 1 if i else 1), slug
        n += last - first + 1
    assert n == NPAGES, n
    exp = expected_folios()
    bad = [(f, p, exp[f]) for f, p in fol.items() if f in exp and exp[f] != p]
    assert not bad, bad
    unread = sorted(p for p in set(exp.values()) - set(fol.values()) if p > 5)
    return exp, unread


LEADER = re.compile(r'\s*[.,:;\s]*\.{2,}.*$')


def parse_entries(pages, number):
    """[(number, title, folio)] of a contents or list page."""
    out = []
    for p in pages:
        prev = None
        for line in text(p).splitlines():
            m = re.match(r'^[\s,.;:]*(%s)\s+(\S.*?)\s*$' % number, line)
            if m:
                title, rest = m.group(2), ''
                lm = re.search(r'\.{2,}', title)
                if lm:
                    title, rest = title[:lm.start()], title[lm.end():]
                f = re.search(r'((?:\d{1,2})-\d{1,3}|Foldout-\d)\s*$', rest)
                prev = [m.group(1), title.strip(' .,:;'), f.group(1) if f else None]
                out.append(prev)
            elif prev and not prev[2] and line.strip():
                # a title that wraps: the leaders and folio are on line two
                cont = line.strip()
                lm = re.search(r'\.{2,}', cont)
                prev[1] += ' ' + (cont[:lm.start()] if lm else cont).strip(' .,:;')
                f = re.search(r'(\d{1,2}-\d{1,3})\s*$', cont)
                prev[2] = f.group(1) if f else None
    return [tuple(e) for e in out]


def caption_line(page, kind, number, title):
    """Line of the caption "Kind N-M. Title" on a page: the number followed
    by text that reads like the listed title. Drawing debris may precede it
    on the line, the text layer may garble a word of it, and prose that
    happens to start a sentence after a reference ("Figure 5-3. The minimum
    setup...") does not read like the title."""
    import difflib
    pat = re.compile(r'%s\s+%s\.\s+(.*)$' % (kind, re.escape(number)))
    for i, line in enumerate(text(page).splitlines()):
        m = pat.search(line)
        if m:
            # a caption that wraps carries only the start of the title
            after = re.split(r'\s{3,}', m.group(1).strip())[0].lower()
            n = min(len(after), len(title))
            if n >= 4 and difflib.SequenceMatcher(None, after[:n], title.lower()[:n]).ratio() > 0.6:
                return i
    return None


def line_of(page, pattern):
    for i, line in enumerate(text(page).splitlines()):
        if re.search(pattern, line):
            return i
    return None


def section_of(n):
    return n.replace('-', '.').split('.')[0]


def part_range(sec):
    for slug, first, last, root, s in PARTS:
        if s == sec:
            return first, last
    raise KeyError(sec)


def build_outline():
    ensure_text()
    fol, unread = check_parts(folios())
    marks, problems = [], ['footer unreadable on pp. %s; folio inferred from its neighbours'
                           % ', '.join(map(str, unread))] if unread else []

    # paragraph headings
    toc = parse_entries(TOC_PAGES, r'(?:[1-9]|10)(?:\.\d{1,2}){1,5}')
    cursor = {}
    for number, title, folio in toc:
        sec = section_of(number)
        first, last = part_range(sec)
        head = r'^[\s,.;]*%s\.?\s+\S' % re.escape(number)
        page, fline = fixed_page(number)
        if page is None and folio in fol:
            for cand in (fol[folio], fol[folio] + 1, fol[folio] - 1):
                if line_of(cand, head) is not None:
                    page = cand
                    break
        if page is None:
            page = next((p for p in range(cursor.get(sec, first), last + 1)
                         if line_of(p, head) is not None), None)
            if page is not None:
                problems.append('heading %s: found on p.%d, contents say %s' % (number, page, folio))
        if page is None:
            page = fol.get(folio)
            problems.append('heading %s %s: not found in the body; placed at its folio %s (p.%s)'
                            % (number, title, folio, page))
            if page is None:
                continue
        cursor[sec] = page
        line = fline if fline is not None else line_of(page, head)
        if line is None:
            line = 0
        marks.append((page, line, number.count('.') + 1,
                      '%s %s' % (number, TITLE_FIX.get(number, title))))

    # figures and tables
    for kind, pages in (('Figure', LOI_PAGES), ('Table', LOT_PAGES)):
        for number, title, folio in parse_entries(pages, r'(?:[1-9]|10)-\d{1,2}'):
            key = '%s %s' % (kind, number)
            page, fline = fixed_page(key)
            find = lambda p: caption_line(p, kind, number, title)
            if page is None and folio in fol:
                for cand in (fol[folio], fol[folio] + 1, fol[folio] - 1):
                    if find(cand) is not None:
                        page = cand
                        break
            if page is None:
                first, last = part_range(section_of(number))
                page = next((p for p in range(first, last + 1) if find(p) is not None), None)
                if page is not None:
                    problems.append('%s: caption on p.%d, list says %s' % (key, page, folio))
            if page is None:
                page = fol.get(folio)
                problems.append('%s %s: no caption found; placed at its folio %s (p.%s)'
                                % (key, title, folio, page))
                if page is None:
                    continue
            # a caption the text layer lost is put at the foot of its page,
            # below any heading there
            line = fline if fline is not None else find(page)
            if line is None:
                line = 10 ** 6
            marks.append((page, line, None, '%s %s. %s' % (kind, number, TITLE_FIX.get(key, title))))

    # instruction descriptions, under 3.4
    squeeze = lambda s: re.sub(r'[^a-z0-9]', '', s.lower().replace('i', 'l').replace('0', 'o'))
    for m, first, last, title in INSTRUCTIONS:
        for p in range(first, last + 1):
            head = next((l for l in text(p).splitlines() if re.search('[A-Za-z]', l)), '')
            h = squeeze(head)
            import difflib
            if difflib.SequenceMatcher(None, squeeze(m + title + m), h).ratio() < 0.75:
                problems.append('instruction %s: p.%d header reads %r' % (m, p, head.strip()))
        marks.append((first, 0, 3, '%s - %s' % (m, title)))
    return marks, problems, len(toc)


def nest(marks):
    marks = sorted(marks, key=lambda m: (m[0], m[1]))
    heading, out = 1, []
    for page, line, level, title in marks:
        if level is None:
            level = heading + 1
        else:
            level = min(level, heading + 1)
            heading = level
        out.append((page, level, title))
    return out


def main():
    marks, problems, nhead = build_outline()
    print('%d contents entries, %d bookmarks to place' % (nhead, len(marks)))
    for p in problems:
        print('   ' + p)
    work = os.path.join(HERE, 'work')
    os.makedirs(work, exist_ok=True)
    listing, total, nmarks = [], 0, 0
    for slug, first, last, root, sec in PARTS:
        mine = [m for m in marks if first <= m[0] <= last]
        fixed = [(1, 1, root)] + [(p - first + 1, lv, t) for p, lv, t in nest(mine)]
        listing.append('== %s.pdf (pp. %d-%d)' % (slug, first, last))
        listing += ['%4d %s%s' % (p + first - 1, '  ' * (lv - 1), t) for p, lv, t in fixed]
        total += last - first + 1
        nmarks += len(fixed)
        if '--outline-only' in sys.argv:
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
        try:
            subprocess.run(['pdftk', cut, 'update_info_utf8', info, 'output', dest], check=True)
        finally:
            os.unlink(info)
            os.unlink(cut)
        print('%-62s pp %3d-%3d  %3d pages  %3d bookmarks'
              % (slug + '.pdf', first, last, last - first + 1, len(fixed)))
    with open(os.path.join(work, 'outline.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(listing) + '\n')
    print('total %d pages (source has %d), %d bookmarks; outline in work/outline.txt'
          % (total, NPAGES, nmarks))


if __name__ == '__main__':
    if not os.path.exists(SRC):
        sys.exit('%s not found - see the root README for how to identify it' % SRC)
    main()
