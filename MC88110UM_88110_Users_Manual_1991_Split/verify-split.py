#!/usr/bin/env python3
"""Verify the parts written by split-mc88110um.py against the source.

  * the parts' page ranges are contiguous and account for all 626 pages;
  * every page of every part carries exactly the page image of the source
    page it came from, byte for byte (the raw CCITT/JPEG stream, compared by
    SHA-256) - so adding the OCR text layer changed nothing visible;
  * every part has a text layer on every page that has any print on it;
  * every part's outline is the one split-mc88110um.py planned
    (work/outline.txt), with no blank titles and no out-of-range pages;
  * qpdf --check and mutool both accept every part.
"""
import hashlib
import os
import re
import subprocess
import sys

from pypdf import PdfReader

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), 'MC88110UM_88110_Users_Manual_1991.pdf')
sys.path.insert(0, HERE)
import importlib.util  # noqa: E402
spec = importlib.util.spec_from_file_location('split', os.path.join(HERE, 'split-mc88110um.py'))
split = importlib.util.module_from_spec(spec)
spec.loader.exec_module(split)


def image_hashes(page):
    """SHA-256 of the raw (still encoded) stream of every image on a page."""
    out = []
    xobj = page['/Resources'].get('/XObject') or {}
    for name in sorted(xobj):
        obj = xobj[name].get_object()
        if obj.get('/Subtype') == '/Image':
            out.append(hashlib.sha256(obj._data).hexdigest())
    return out


def planned_outline():
    plan, cur = {}, None
    for line in open(os.path.join(HERE, 'work', 'outline.txt'), encoding='utf-8'):
        if line.startswith('== '):
            cur = line[3:].split()[0]
            plan[cur] = []
        else:
            m = re.match(r'^\s*(\d+) ( *)(.*)$', line.rstrip('\n'))
            plan[cur].append((int(m.group(1)), len(m.group(2)) // 2 + 1, m.group(3)))
    return plan


def outline(path):
    out = subprocess.run(['pdftk', path, 'dump_data_utf8'], check=True,
                         capture_output=True, text=True).stdout
    marks, cur = [], {}
    for line in out.splitlines():
        k, _, v = line.partition(': ')
        if k == 'BookmarkTitle':
            cur = {'title': v}
        elif k == 'BookmarkLevel':
            cur['level'] = int(v)
        elif k == 'BookmarkPageNumber':
            cur['page'] = int(v)
            marks.append(cur)
    return marks


def main():
    bad = 0
    src = PdfReader(SRC)
    plan = planned_outline()
    total = 0
    for slug, first, last, root, sec in split.PARTS:
        path = os.path.join(HERE, slug + '.pdf')
        part = PdfReader(path)
        n = len(part.pages)
        total += n
        problems = []
        if n != last - first + 1:
            problems.append('%d pages, expected %d' % (n, last - first + 1))
        same = 0
        for i in range(min(n, last - first + 1)):
            if image_hashes(part.pages[i]) == image_hashes(src.pages[first - 1 + i]):
                same += 1
            else:
                problems.append('page %d image differs from source page %d' % (i + 1, first + i))
        text = subprocess.run(['pdftotext', '-layout', path, '-'], capture_output=True,
                              text=True).stdout.split('\f')
        blank = [i + 1 for i, t in enumerate(text[:n]) if not t.strip()]
        marks = outline(path)
        want = plan[slug + '.pdf']
        got = [(m['page'] + first - 1, m['level'], m['title']) for m in marks]
        if got != want:
            problems.append('outline differs from work/outline.txt')
        if any(not m['title'].strip() for m in marks):
            problems.append('blank bookmark title')
        if any(not 1 <= m['page'] <= n for m in marks):
            problems.append('bookmark outside the part')
        q = subprocess.run(['qpdf', '--check', path], capture_output=True, text=True)
        if q.returncode != 0:
            problems.append('qpdf --check: ' + q.stdout.strip().splitlines()[-1])
        mu = subprocess.run(['mutool', 'info', path], capture_output=True, text=True)
        if mu.returncode != 0 or 'error' in mu.stderr.lower():
            problems.append('mutool: ' + mu.stderr.strip()[:200])
        print('%-62s %3d pages, %3d images identical, %3d bookmarks, %s'
              % (slug + '.pdf', n, same, len(marks),
                 'text on every page' if not blank else 'no text on pp. %s' % blank))
        for p in problems:
            print('   ' + p)
        bad += len(problems)
    if total != len(src.pages):
        print('total %d pages, source has %d' % (total, len(src.pages)))
        bad += 1
    print('%d pages in %d parts; %s' % (total, len(split.PARTS), 'OK' if not bad else 'FAIL'))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
