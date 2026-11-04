# Motorola 88000 documentation — split and extracted

Three Motorola 88000-family user's manuals:
- the *MC88100 RISC Microprocessor User's Manual*;
- the *MC88200 Cache/Memory Management Unit User's Manual*, for the MC88100's companion
  cache and MMU chip;
- the *MC88110 Second Generation RISC Microprocessor User's Manual*.

Each is broken into one PDF per section, so the parts can be opened and navigated on
their own, with a markdown index describing every part.
- **The two processors** also carry their instruction-set opcode tables as
  machine-readable CSV, and every instruction description as a markdown file.
- **The CMMU** carries its bus timing specifications as CSV, and a write-up of how
  software manages its caches compared with the MC88110's.

A comparison of the instructions the two processors have in common is in
[`MC88100_vs_MC88110/`](MC88100_vs_MC88110/COMPARISON.md).

This repository follows the conventions of the companion `MC68030_Doc_More_Readable`
repository for the M68000 family.

**The source PDFs are not in this repository** and never will be — see
[Source documents](#source-documents) below for how to identify the exact copies everything
here was derived from.

## Contents

| Directory | Manual | Parts | Also contains |
|---|---|--:|---|
| [`MC88100_RISC_Microprocessor_Users_Manual_2ed_1990_Split/`](MC88100_RISC_Microprocessor_Users_Manual_2ed_1990_Split/) | MC88100 RISC Microprocessor User's Manual, 2nd ed. | 20 | rebuilt outline, §3.5 opcode tables as CSV, §3.4 instruction descriptions as markdown |
| [`MC88200_Cache_Memory_Management_Unit_Users_Manual_2ed_1990_Split/`](MC88200_Cache_Memory_Management_Unit_Users_Manual_2ed_1990_Split/) | MC88200 Cache/Memory Management Unit User's Manual, 2nd ed. | 17 | rebuilt outline, AC/DC specifications at 20/25/33 MHz as CSV, operations timing, software view of caches and MMU vs the MC88110 |
| [`MC88110UM_88110_Users_Manual_1991_Split/`](MC88110UM_88110_Users_Manual_1991_Split/) | MC88110 Second Generation RISC Microprocessor User's Manual | 18 | rebuilt outline, OCR text layer, Section 10 opcode tables as CSV, instruction descriptions as markdown |
| [`MC88100_vs_MC88110/`](MC88100_vs_MC88110/COMPARISON.md) | — | — | encoding and description differences in the common instruction subset |

### [`MC88100_RISC_Microprocessor_Users_Manual_2ed_1990_Split/`](MC88100_RISC_Microprocessor_Users_Manual_2ed_1990_Split/README.md) — MC88100 User's Manual

The 334-page second edition (1990) as **20 PDFs**: front matter, contents, the two lists,
the ten numbered sections, glossary, index, the thumb-tab index again, a bound-in 33 MHz
electrical-characteristics data sheet (`MC88K33EC/D`), the Section 9 fold-outs and the
back cover.

The scan has an OCR text layer but no outline at all. Each part therefore gets a rebuilt
outline of 445 entries: 255 paragraph headings, 75 figure and 44 table captions, and the
51 instruction descriptions of §3.4. Each entry is located in the body through the text
layer, and the doubtful ones were checked by eye. The page images and the text layer are
left exactly as in the source.

Also here:

- **[`OPCODES.md`](MC88100_RISC_Microprocessor_Users_Manual_2ed_1990_Split/OPCODES.md)**
  and the `opcodes*.csv` files: §3.5, Tables 3-8 to 3-14.
  - **The undecoded bits:** the bits the manual marks "*" ("the MC88100 does not decode
    these bits; however, assemble as shown") are recorded as a separate `undecoded` mask.
  - **How they were checked:** the category tables and the numeric listing agree on all
    77 encodings. The LLVM backend has an instruction under every one.
  - **What turned up:** a TY legend that gives "00 – Byte" for 11, a row labelled `xmen`,
    and `rte`'s low bits starred in one table but not the other.
- **[`instructions/`](MC88100_RISC_Microprocessor_Users_Manual_2ed_1990_Split/instructions/README.md)**:
  the 51 instruction descriptions of §3.4, one markdown file each. All 77 encodings
  printed on them agree with the summary tables. 25 files note misprints.

### [`MC88200_Cache_Memory_Management_Unit_Users_Manual_2ed_1990_Split/`](MC88200_Cache_Memory_Management_Unit_Users_Manual_2ed_1990_Split/README.md) — MC88200 CMMU User's Manual

The 278-page second edition (1990) as **17 PDFs**: front matter, contents, the two lists,
the nine numbered sections, glossary, index, tab index and back cover. Like the MC88100
manual it has an OCR text layer but no outline. It gets 387 bookmarks: 192 headings, 150
figure and 28 table captions.

Also here:

- **[`ELECTRICAL.md`](MC88200_Cache_Memory_Management_Unit_Users_Manual_2ed_1990_Split/ELECTRICAL.md)**
  and its CSVs: the bus timing.
  - Every AC specification at 20 and 25 MHz from the manual, and at 33 MHz from the
    `MC88K33EC/D` data sheet bound into the MC88100 manual: 75 specifications × 3 grades.
  - The DC characteristics and the §6.1 cycle counts for M bus activity and cache flushes.
  - All 231 limits agree with the sources' own text layers.
  - **What turned up:** specifications 6, 60 and 63 do not exist, and spec 69 gains a
    maximum at 33 MHz.
- **[`SOFTWARE-VIEW.md`](MC88200_Cache_Memory_Management_Unit_Users_Manual_2ed_1990_Split/SOFTWARE-VIEW.md)**:
  - **The CMMU's caches** are transparent to ordinary loads and stores, but software must
    initialise them, load the block ATC, invalidate page ATC entries after page-table
    changes, and flush wherever snooping does not reach. It does so through memory-mapped
    command registers.
  - **The MC88110 for comparison:** its on-chip caches and MMUs are driven by
    `ldcr`/`stcr`, with coarser commands, software-maintained used/modified bits, an
    optional software table search, an explicitly non-coherent instruction cache, and
    precise MMU faults.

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

### [`MC88100_vs_MC88110/`](MC88100_vs_MC88110/COMPARISON.md) — the common subset

All 51 MC88100 instructions exist on the MC88110, two renamed: `div`→`divs` and
`mul`→`mulu`.

- **Encodings.** Of the MC88100's 86 encodings (with the overlapping `ld` and `xmem` fields
  expanded to their legal values):
  - 58 are unchanged on the MC88110, apart from field names;
  - 24 gain new options in bits the MC88100 fixed at 0: register file, write-through,
    double-word;
  - 4 are gone: the immediate-index `xmem` and `lda` opcodes now decode as
    extended-register loads and stores, and the unscaled register-indexed `lda` no longer
    exists.
- **Same bits, new meaning.** `lda` with TY = 11 is `lda.b` on the MC88100 and `lda.x` on
  the MC88110.
- **Bits that become significant.** `divu`/`mul` bit 8, "not decoded" on the MC88100,
  becomes the 64-bit option.
- **Behaviour.** The MC88100's `div` traps on any negative operand, and its integer
  divide and multiply trap when the FPU is disabled; the MC88110's do neither.
  - The MC88110 sign-extends the immediate of `add`/`sub`/`cmp`/`divs` in a new signed
    mode, off at reset.
  - Its floating-point unit handles infinity in hardware.
- **Shared mistakes.** Some misprints are common to both manuals, notably `set`'s example
  drawing and `fstcr`'s Operation line.

## Source documents

These are third-party copyrighted manuals and are **not tracked here**. `.gitignore`
excludes every PDF in the repository root permanently. To reproduce or verify any of the
derived material, place your own copies in the repository root and check them against:

| File name | Size (bytes) | SHA-256 |
|---|--:|---|
| `MC88100_RISC_Microprocessor_Users_Manual_2ed_1990.pdf` | 16,667,159 | `4c45278d7170cfbb1183a813d315708dc99a1c20520115d87b825f58bf7caa98` |
| `MC88200_Cache_Memory_Management_Unit_Users_Manual_2ed_1990.pdf` | 14,515,471 | `d20363b1b0d92aff4a8687ababd559d90f1676a1f3fbd04446a19774dd2f2f19` |
| `MC88110UM_88110_Users_Manual_1991.pdf` | 53,620,044 | `0508fcb9790e103daa486254822be0390deb7469e01c34e15dd999ac86a9c857` |

```sh
sha256sum -c <<'EOF'
4c45278d7170cfbb1183a813d315708dc99a1c20520115d87b825f58bf7caa98  MC88100_RISC_Microprocessor_Users_Manual_2ed_1990.pdf
d20363b1b0d92aff4a8687ababd559d90f1676a1f3fbd04446a19774dd2f2f19  MC88200_Cache_Memory_Management_Unit_Users_Manual_2ed_1990.pdf
0508fcb9790e103daa486254822be0390deb7469e01c34e15dd999ac86a9c857  MC88110UM_88110_Users_Manual_1991.pdf
EOF
```

Editions, for identification:

| File | Document | Edition | Pages |
|---|---|---|--:|
| `MC88100_RISC_Microprocessor_Users_Manual_2ed_1990.pdf` | MC88100 RISC Microprocessor User's Manual | Second edition, © 1990, 1989 Motorola, Prentice Hall; with the `MC88K33EC/D` 33 MHz data sheet bound in; Acrobat 9 Paper Capture scan (600 dpi JBIG2 with OCR text layer, no outline) | 334 |
| `MC88200_Cache_Memory_Management_Unit_Users_Manual_2ed_1990.pdf` | MC88200 Cache/Memory Management Unit User's Manual | Second edition, © 1990, 1989 Motorola, Prentice Hall (ISBN 0-13-567033-0); Acrobat 9 Paper Capture scan (600 dpi JBIG2 with OCR text layer, no outline) | 278 |
| `MC88110UM_88110_Users_Manual_1991.pdf` | MC88110 Second Generation RISC Microprocessor User's Manual | `MC88110UM/AD`, © 1991 Motorola; scan assembled with `tumble` (600 dpi CCITT G4, no text layer) | 626 |

A checksum mismatch does not necessarily mean the wrong manual: scans circulate in
several digitisations. It does mean the page numbers recorded in the split indexes may not
line up with your copy, since every page range here was derived from the files above.

## How it was made

1. **Text.** The MC88110 scan has none, so every page was OCR'd once with `tesseract`
   into a cache. The MC88100 and MC88200 scans' own text layers were used as they are.
2. **Section boundaries.**
   - MC88110: read off the source's per-page folio bookmarks.
   - MC88100 and MC88200: read off the running footers.

   Each boundary was confirmed against the section title on its first page.
3. **Outline.** It was rebuilt from each manual's table of contents and front-matter
   lists. Each entry was located by its number in the body, and the doubtful titles were
   checked by eye.
4. **Cutting.** Each part was cut with `pdftk cat` and given its outline with
   `pdftk update_info_utf8`. The MC88110 parts were also given a text layer with
   `ocrmypdf --skip-text --optimize 0`.
5. **Verification.** Every part was checked for:
   - page conservation;
   - identical page images, compared by SHA-256 of the raw image streams;
   - a text layer;
   - its outline;
   - `qpdf --check` and `mutool`.
6. **Opcodes and descriptions.**
   - The opcode tables and instruction descriptions were transcribed from the page images.
   - Each manual's encodings were cross-checked three ways: summary tables against the
     numeric listing, description pages against the summary tables, and both against the
     LLVM M88k backend.

Each subdirectory's `README.md` documents its contents, method and caveats in full.
