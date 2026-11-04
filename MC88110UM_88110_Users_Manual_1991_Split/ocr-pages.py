#!/usr/bin/env python3
"""OCR every page of the MC88110 user's manual once, into a cache.

The source is an image-only scan (tumble, 600 dpi CCITT G4) with no text
layer at all, so everything the split needs to know about a page - its
section heading, its running header, the paragraph numbers on it - has to
come from OCR. This renders each page at 300 dpi and runs tesseract over it,
writing ocr/NNN.txt (NNN = 1-based PDF page); the front-matter lists
are also OCR'd at 600 dpi into ocr/NNN-600.txt. Pages already cached are
skipped, so rerunning is cheap.

Usage: ocr-pages.py [first [last]]
"""
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), 'MC88110UM_88110_Users_Manual_1991.pdf')
OUT = os.path.join(HERE, 'ocr')
NPAGES = 626


def ocr(page):
    dst = os.path.join(OUT, '%03d.txt' % page)
    if os.path.exists(dst):
        return
    with tempfile.TemporaryDirectory() as tmp:
        stem = os.path.join(tmp, 'p')
        subprocess.run(['pdftoppm', '-f', str(page), '-l', str(page), '-r', '300',
                        '-gray', '-singlefile', '-png', SRC, stem], check=True)
        txt = subprocess.run(['tesseract', stem + '.png', '-', '--psm', '4'],
                             check=True, capture_output=True, text=True,
                             env={**os.environ, 'OMP_THREAD_LIMIT': '1'}).stdout
    with open(dst + '.tmp', 'w') as f:
        f.write(txt)
    os.replace(dst + '.tmp', dst)


# The front-matter lists (table of contents, illustrations, tables) are set
# in small type with dot leaders, which at 300 dpi turn page numbers into
# noise and break the line layout. They are OCR'd a second time at 600 dpi as
# a single block of text, into ocr/NNN-600.txt.
LISTS = range(6, 30)


def ocr600(page):
    dst = os.path.join(OUT, '%03d-600.txt' % page)
    if os.path.exists(dst):
        return
    with tempfile.TemporaryDirectory() as tmp:
        stem = os.path.join(tmp, 'p')
        subprocess.run(['pdftoppm', '-f', str(page), '-l', str(page), '-r', '600',
                        '-gray', '-singlefile', '-png', SRC, stem], check=True)
        txt = subprocess.run(['tesseract', stem + '.png', '-', '--psm', '6'],
                             check=True, capture_output=True, text=True,
                             env={**os.environ, 'OMP_THREAD_LIMIT': '1'}).stdout
    with open(dst + '.tmp', 'w') as f:
        f.write(txt)
    os.replace(dst + '.tmp', dst)


def main():
    first = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    last = int(sys.argv[2]) if len(sys.argv) > 2 else NPAGES
    os.makedirs(OUT, exist_ok=True)
    with ThreadPoolExecutor(os.cpu_count() or 4) as ex:
        list(ex.map(ocr, range(first, last + 1)))
        list(ex.map(ocr600, [p for p in LISTS if first <= p <= last]))


if __name__ == '__main__':
    main()
