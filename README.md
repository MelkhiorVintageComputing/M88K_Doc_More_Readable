# Motorola MC88110 documentation — split and extracted

The Motorola *MC88110 Second Generation RISC Microprocessor User's Manual*, broken into
one PDF per section so the parts can be opened and navigated on their own, with a
markdown index describing every part, and the instruction-set opcode tables of Section 10
as machine-readable CSV.

This repository follows the conventions of the companion `MC68030_Doc_More_Readable`
repository for the M68000 family.

**The source PDF is not in this repository** and never will be — see
[Source document](#source-document) below for how to identify the exact copy everything
here was derived from.

## Contents

| Directory | Manual | Parts | Also contains |
|---|---|--:|---|
| [`MC88110UM_88110_Users_Manual_1991_Split/`](MC88110UM_88110_Users_Manual_1991_Split/) | MC88110 Second Generation RISC Microprocessor User's Manual | 18 | rebuilt outline, OCR text layer, Section 10 opcode tables as CSV, instruction descriptions as markdown |

### [`MC88110UM_88110_Users_Manual_1991_Split/`](MC88110UM_88110_Users_Manual_1991_Split/README.md) — MC88110 User's Manual

The 626-page 1991 manual as **18 PDFs**: front matter, contents, the two lists, the eleven
numbered sections, Appendix A, the index and the back cover. The source is an image-only
scan whose outline is nothing but one folio label per page. Every part therefore gets a
rebuilt outline: 546 paragraph headings, 260 figure and 88 table captions, and the 66
instruction descriptions of Section 10. Each entry was located in the body by OCR, and
the doubtful ones were checked by eye. Every part also gets a searchable OCR text layer,
with each page image left byte-for-byte as in the source.

The large parts are Section 11 (System Hardware Design, 114 pages), Section 10
(Instruction Set, 104 pages), Section 9 (Instruction Timing and Code Scheduling, 78 pages)
and Section 8 (Memory Management Units, 74 pages).

Also here:

- **[`OPCODES.md`](MC88110UM_88110_Users_Manual_1991_Split/OPCODES.md)** and the
  `opcodes*.csv` files: the encoding of every MC88110 instruction from §10.2, Tables
  10-1 to 10-8. Each encoding is given as bit fields, as a 32-bit pattern and as
  mask/match words, with every table's field legend and an index by mnemonic.
  - **How they were checked:** the tables were transcribed by eye, because the boxed bit
    cells defeat OCR. Tables 10-1…10-7 and the numeric listing of Table 10-8 state the
    same 97 encodings twice and agree row for row. All 456 MC88110 instruction records of
    the LLVM M88k backend fall inside the manual's encoding for their own mnemonic.
  - **What turned up:** three deliberate encoding overlaps (`padd`/`padds`,
    `psub`/`psubs`, `rte`/`illop`), several gaps and mislabels in the table legends, and
    one instruction, `muls`, that the LLVM backend lacks entirely.

- **[`instructions/`](MC88110UM_88110_Users_Manual_1991_Split/instructions/README.md)**:
  the 66 instruction descriptions of §10.1, one markdown file each, transcribed verbatim
  from the page images. They cover operation, syntax, exceptions, description, encoding
  diagrams and field legends. Every mnemonic in `OPCODES.md` links to its file. The
  encodings printed on the description pages agree bit for bit with the summary tables
  on all 97 encodings. 39 files note misprints on their pages: `bb1` branching "if the bit
  is clear", for example, and illustrations in `set`, `extu` and `mak` that contradict
  their own text.

The manual itself misnumbers paragraph 9.3.4.5.3 as **9.2.4.5.3**, in both its contents
and its body.

## Source document

This is a third-party copyrighted manual and is **not tracked here**. `.gitignore`
excludes every PDF in the repository root permanently. To reproduce or verify any of the
derived material, place your own copy in the repository root and check it against:

| File name | Size (bytes) | SHA-256 |
|---|--:|---|
| `MC88110UM_88110_Users_Manual_1991.pdf` | 53,620,044 | `0508fcb9790e103daa486254822be0390deb7469e01c34e15dd999ac86a9c857` |

```sh
sha256sum -c <<'EOF'
0508fcb9790e103daa486254822be0390deb7469e01c34e15dd999ac86a9c857  MC88110UM_88110_Users_Manual_1991.pdf
EOF
```

Edition, for identification:

| File | Document | Edition | Pages |
|---|---|---|--:|
| `MC88110UM_88110_Users_Manual_1991.pdf` | MC88110 Second Generation RISC Microprocessor User's Manual | `MC88110UM/AD`, © 1991 Motorola; scan assembled with `tumble` (600 dpi CCITT G4, no text layer) | 626 |

A checksum mismatch does not necessarily mean the wrong manual: scans circulate in
several digitisations. It does mean the page numbers recorded in the split index may not
line up with your copy, since every page range here was derived from the file above.

## How it was made

1. Every page was OCR'd once with `tesseract` into a cache.
2. The section boundaries were read off the source's per-page folio bookmarks, and each
   was confirmed against the section title on its first page.
3. The outline was rebuilt from the table of contents and the front-matter lists. Each
   entry was located by its number in the body and its title repaired against the body's
   vocabulary, and the doubtful titles were checked by eye.
4. Each part was cut with `pdftk cat`, given its outline with `pdftk update_info_utf8`,
   and given a text layer with `ocrmypdf --skip-text --optimize 0`.
5. Every part was then verified for:
   - page conservation;
   - identical page images, compared by SHA-256 of the raw image streams;
   - a text layer on every printed page;
   - its outline;
   - `qpdf --check` and `mutool`.

The subdirectory's `README.md` documents its contents, method and caveats in full.
