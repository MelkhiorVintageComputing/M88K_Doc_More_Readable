# MC88110 Second Generation RISC Microprocessor User's Manual — split by section

`MC88110UM_88110_Users_Manual_1991.pdf` is Motorola's *MC88110 Second Generation RISC
Microprocessor User's Manual*, `MC88110UM/AD`, © 1991, 626 pages. The copy is a scan
assembled with Eric Smith's `tumble`. Each page is a single 600 dpi CCITT G4 image, the
cover a 300 dpi JPEG. It has **no text layer at all**. Its outline has one bookmark per
page, titled only with that page's printed folio (`0007`, `03-12`, `10-093`, `Index-04`).

Here it is cut into **18 PDFs**: front matter, contents, the two lists, the eleven
numbered sections, Appendix A, the index and the back cover. Every part has:

- an outline rebuilt from scratch: every paragraph heading, every figure and table
  caption, and in Section 10 every instruction description. That is 960 entries where
  the source has none with a title.
- a hidden OCR text layer, so it can be searched and copied from. The page images are
  untouched: each one is byte-for-byte the source's.

Section 10's opcode tables, the encoding of every MC88110 instruction, are also here
as machine-readable CSV, with a markdown view: [`OPCODES.md`](OPCODES.md). See
[below](#the-section-10-opcode-tables). Each of the 66 instruction descriptions of §10.1
is reproduced as its own markdown file in [`instructions/`](instructions/README.md), and
every mnemonic in `OPCODES.md` links to it. The encodings printed there were checked
against the opcode tables. See [below](#the-section-101-instruction-descriptions).

The source PDF is **not** in this repository. See the [root README](../README.md) for
how to identify the right file.

## The parts

| File | PDF pages | Printed | Pages | Bookmarks |
|---|--:|---|--:|--:|
| [`00-front-matter.pdf`](00-front-matter.pdf) | 1–5 | cover, tab index, title page, blank | 5 | 1 |
| [`01-table-of-contents.pdf`](01-table-of-contents.pdf) | 6–19 | iii…xvi | 14 | 1 |
| [`02-list-of-illustrations.pdf`](02-list-of-illustrations.pdf) | 20–26 | xvii…xxiii | 7 | 1 |
| [`03-list-of-tables.pdf`](03-list-of-tables.pdf) | 27–29 | xxiv…xxvi | 3 | 1 |
| [`04-section-01-overview.pdf`](04-section-01-overview.pdf) | 30–53 | 1-1…1-24 | 24 | 48 |
| [`05-section-02-programming-model.pdf`](05-section-02-programming-model.pdf) | 54–73 | 2-1…2-20 | 20 | 39 |
| [`06-section-03-addressing-modes-and-instruction-set-summary.pdf`](06-section-03-addressing-modes-and-instruction-set-summary.pdf) | 74–105 | 3-1…3-32 | 32 | 44 |
| [`07-section-04-floating-point-implementation.pdf`](07-section-04-floating-point-implementation.pdf) | 106–133 | 4-1…4-28 | 28 | 52 |
| [`08-section-05-graphics-unit-implementation.pdf`](08-section-05-graphics-unit-implementation.pdf) | 134–159 | 5-1…5-26 | 26 | 54 |
| [`09-section-06-instruction-and-data-caches.pdf`](09-section-06-instruction-and-data-caches.pdf) | 160–205 | 6-1…6-46 | 46 | 75 |
| [`10-section-07-exceptions.pdf`](10-section-07-exceptions.pdf) | 206–229 | 7-1…7-24 | 24 | 57 |
| [`11-section-08-memory-management-units.pdf`](11-section-08-memory-management-units.pdf) | 230–303 | 8-1…8-74 | 74 | 163 |
| [`12-section-09-instruction-timing-and-code-scheduling.pdf`](12-section-09-instruction-timing-and-code-scheduling.pdf) | 304–381 | 9-1…9-78 | 78 | 132 |
| [`13-section-10-instruction-set.pdf`](13-section-10-instruction-set.pdf) | 382–485 | 10-1…10-104 | 104 | 87 |
| [`14-section-11-system-hardware-design.pdf`](14-section-11-system-hardware-design.pdf) | 486–599 | 11-1…11-114 | 114 | 219 |
| [`15-appendix-a-bit-scan-bit-definition.pdf`](15-appendix-a-bit-scan-bit-definition.pdf) | 600–607 | A-1…A-8 | 8 | 2 |
| [`16-index.pdf`](16-index.pdf) | 608–625 | Index-1…Index-18 | 18 | 1 |
| [`17-back-cover.pdf`](17-back-cover.pdf) | 626 | — | 1 | 1 |

626 pages in, 626 pages out. The ranges are contiguous and do not overlap.

## What each part contains

**00 — Front matter.** The cover (`MC88110UM/AD`), the thumb-tab index of the manual's
thirteen divisions printed as a facing pair, the title page with Motorola's
disclaimer and the 1991 copyright, and a blank page.

**01 — Table of contents.** Paragraph headings to five levels for all eleven sections
and the appendix, with page numbers. This is where the outline of the other parts came from.

**02 — List of illustrations.** All 260 figures, by number, title and page.

**03 — List of tables.** All 88 tables, by number, title and page.

**04 — Section 1, Overview.** An introduction to the MC88110 as the second 88000
implementation: a symmetric superscalar machine that issues and retires two instructions
per clock. It gives the feature list and the 88000 family background: register-to-register
architecture, instruction formats, privilege levels and special function units (SFUs). It
then tours the processor block by block — the internal buses, the general and extended
register files, the execution units, the instruction unit and sequencer, the caches, the
target instruction cache, the MMUs and the external bus. It closes with the execution
model and a one-figure summary of the instruction set.

**05 — Section 2, Programming Model.** The processor states (reset, exception and normal
execution) and the two privilege levels. Then the register set: the general register file,
the 80-bit extended register file, and the general and floating-point control registers,
including the processor identification and processor status registers. Then operand types,
how data is laid out in registers and in memory, misaligned accesses and byte ordering, with
worked big-/little-endian bus examples.

**06 — Section 3, Addressing Modes and Instruction Set Summary.** The addressing modes
of the three instruction classes:
- computational: triadic register, the 6-, 10- and 16-bit immediate forms, and control
  register addressing;
- load/store/exchange: register indirect with immediate index, with index, and with
  scaled index;
- flow control: triadic, the 9-bit vector table index, 16-bit displacement, and 26-bit
  branch displacement.

It ends with summary tables of the logical, integer, bit-field, floating-point, graphics,
load/store and flow-control instructions.

**07 — Section 4, Floating-Point Implementation.** The floating-point unit (SFU1) and how
it conforms to IEEE 754-1985:
- numeric formats: normalised, denormalised and unnormalised double-extended numbers, NaNs;
- the four rounding modes;
- the FPECR, FPCR and FPSR control registers;
- every IEEE exception with the default software-envelope algorithm for each, then the
  same exceptions again in time-critical floating-point (TCFP) mode.

**08 — Section 5, Graphics Unit Implementation.** The graphics unit (SFU2), which is
specific to the MC88110: packed pixel data types and fixed-point formats. Then the pixel
add/subtract with saturation, pack/unpack, rotate and multiply instructions, each
illustrated. It closes with how these build interpolation, intensity scaling, Gouraud
shading, Z-buffer hidden-surface removal, PixBlt and compositing.

**09 — Section 6, Instruction and Data Caches.** The two 8-Kbyte two-way set-associative,
physically addressed caches and the target instruction cache (TIC):
- coherency, and address translation as the caches see it;
- the three memory update policies (write-back, write-through, cache-inhibited);
- the lookup operation, with flowcharts and timing for every read and write hit and miss
  case;
- data cache decoupling, the user-mode cache control loads and stores, the cache control
  registers, flush and invalidate, and cache freezing.

**10 — Section 7, Exceptions.** The exception model built on the history buffer, and the
vector table and VBR. Then how exceptions are recognised, prioritised, processed and
returned from (with the EXIP/ENIP registers), and exception latency. Finally every exception
type in turn: interrupts and NMI, instruction-unit exceptions, instruction and data access
exceptions, floating-point and graphics-unit exceptions, error, reset and ATC miss.

**11 — Section 8, Memory Management Units.** The instruction and data MMUs:
- the choice between identity, block, page and combined translation;
- the block ATC (BATC) and page ATC (PATC) with their descriptor formats and software
  maintenance;
- the area/segment/page/indirection descriptor tables and the hardware table search,
  with its faults and timing;
- data breakpoints, MMU/cache faults and ATC probe;
- the full register map of both MMUs, one figure per register. It closes with a table of
  differences from the MC88200 CMMU.

**12 — Section 9, Instruction Timing and Code Scheduling Considerations.** The largest
timing chapter:
- instruction issue rules: cache timing, scoreboard checks, feed-forwarding and
  write-back priorities;
- the load buffer and store reservation station model, with clock-by-clock examples;
- execution timings for the integer, data, floating-point and graphics units, with
  load/store examples (hits, misses, copyback, streaming, touch load);
- branch timing: delayed branching, the TIC, static prediction, and a dozen
  predicted/unpredicted branch examples;
- memory performance, and how to reschedule code written for the MC88100, ending with a
  worked loop-unrolling example.

**13 — Section 10, Instruction Set.** §10.1 is the instruction reference. It describes
66 instructions alphabetically, `add` to `xor`, each with its operation, assembler syntax,
exceptions and encoding; each one is a bookmark. §10.2 is the opcode summary: Tables 10-1
to 10-7 give the encodings by category, and Table 10-8 gives them again in numeric order.
These are extracted as data here.

**14 — Section 11, System Hardware Design.** The external bus, in order:
- every signal by group: data transfer, attribute, control, snoop, arbitration, processor
  status, interrupt, clock and test;
- data cache states, update policies and the snooping protocol, with a worked
  two-processor example and state diagrams;
- bus arbitration and parking, and split-bus transactions;
- single-beat and burst transactions with flows and timing;
- termination with TA, PTA, TRTRY and TEA;
- snoop timing in every split-bus configuration;
- MMU table-search bus transactions;
- reset timing;
- the IEEE 1149.1 test access port and its instructions.

**15 — Appendix A, Bit Scan Bit Definition.** Table A-1: the JTAG boundary-scan chain,
bit by bit, giving cell type, signal and control cell.

**16 — Index.**

**17 — Back cover.** Motorola's literature distribution centres.

## How the outline was rebuilt

There was nothing to carry over, so every bookmark comes from OCR. It is
[`ocr-pages.py`](ocr-pages.py): tesseract over every page at 300 dpi, and over the
front-matter lists a second time at 600 dpi. The result is checked against the pages
themselves wherever it matters.

**Page ranges** are exact rather than estimated. The source's per-page folio bookmarks give
the PDF page of every printed folio, so a section starts at its `NN-01` page. The split
checks that page against the section title OCR finds on it.

**Paragraph headings — 546.** These come from the table of contents, read twice: once by
each OCR pass, since each pass drops lines the other keeps. Each heading is placed by
finding its paragraph number at the head of a line in the body, searching forward through
its section, so it lands on the heading and not on the page the contents claim. A number
read by only one pass is kept only if it is found in the body. That rejects the misreads
(`7.9.3` for `7.5.3`, `11.10.26` for `11.10.2.6`). Three entries neither pass could read
are supplied from the page image (`EXTRA_HEADINGS` in the script). Afterwards, every
numbered heading OCR finds in the body is checked to be in the outline. None is missing.

**Captions — 260 figures and 88 tables.** These are placed at their caption in the body,
the first line opening `Figure N-M.` that is not a "(Continued)" repeat. The black section
tab in the margin often OCRs as a stray glyph in front of the caption (`8 |`, `| 9`, `Ei`),
and prose that begins a line with "In Figure 2-11, latches…" must not be taken for a
caption. Both are handled. Two entries whose number or caption OCR could not read at all,
11.2.7.1 and Table 8-5, are pinned to their page by hand in `PAGE_FIX`.

**Titles** are chosen from up to three readings: the contents or list line from each OCR
pass, and the heading or caption as set in the body. Each is first repaired word by word
against the vocabulary of the body text. Every title also appears in the body, so a word
the body never uses is OCR damage (`INStrUCTION FOrMALS`, `PriOriti€S`), while a rare
real word (`Pinout`, `Unparked`) is left alone. The reading most made of real words wins.
Ties go to the body, unless the body's version is cut short where the caption wraps. The
whole resulting outline was then read through, and every doubtful title was checked
against its page image or list entry. The 41 that still needed correcting are fixed
explicitly in `TITLE_FIX`: a dropped `1.0`, the Greek α, signal ranges such as
`PSTAT2-PSTAT0`, wrong captions picked from a figure's own lettering, and so on.

**Instructions — 66.** These are listed with their first page in
[`instruction_pages.py`](instruction_pages.py). Each is verified against the running
header the manual prints only on an entry's first page (`extu  Extract Unsigned Bit
Field  extu`), loosely, because the OCR reads `fcmp` as `fem p` and `ld` as `Id`.

Bookmarks on the same page are ordered by their line position on it. Captions hang one
level below the heading above them, as in the other manuals in this repository.

## The text layer

Each part is run through `ocrmypdf --skip-text --optimize 0 --output-type pdf`. That adds
an invisible text layer over each page and leaves the image alone.
[`verify-split.py`](verify-split.py) proves it, by comparing the SHA-256 of every page's
raw image stream with the source page's. The layer is ordinary tesseract output: good
enough to search and to copy a sentence from, but it is not proof-read. The boxed bit
diagrams, the timing diagrams and the dot leaders of the lists come out as noise. The
tables of Section 10 were therefore transcribed by eye instead (below).

## The Section 10 opcode tables

| File | What is in it |
|---|---|
| [`OPCODES.md`](OPCODES.md) | Every table as markdown, its legend and notes, and an index by mnemonic linking to each instruction's description |
| [`opcodes.csv`](opcodes.csv) | Tables 10-1 to 10-7 together: 97 encodings |
| `opcodes-table-10-N-*.csv` | One CSV per table, rows in printed order. 10-8 is the numeric listing |
| [`opcode-formats.csv`](opcode-formats.csv) | The two general SFU formats of §10.2.3 |
| [`opcode-field-legend.csv`](opcode-field-legend.csv) | Every table's field legend |
| [`opcode-tables.txt`](opcode-tables.txt) | The transcription itself, in a one-row-per-line text form; everything above is generated from it |

Each CSV row has the following columns:

| Column | Meaning |
|---|---|
| `table`, `page`, `block`, `row` | Where the row is printed |
| `mnemonic`, `qualifier` | e.g. `ld` / `XRF` |
| `fields` | The layout, most significant bit first, as `31:26=111101\|25:21=D\|20:16=S1\|15:10=011000\|9=I\|8=O\|7:5=000\|4:0=S2`. Fixed bits are written as binary and named fields keep the manual's names. |
| `pattern` | The 32 bits, `.` for variable ones |
| `mask`, `match` | A word *w* is the instruction iff `w & mask == match` |

### How they were obtained and checked

The boxed bit cells defeat OCR, so every cell was read off 220 dpi renderings of PDF
pages 474–485 and typed into [`opcode-tables.txt`](opcode-tables.txt).
[`make-opcodes.py`](make-opcodes.py) refuses any row that is not exactly 32 bits wide.
[`check-opcodes.py`](check-opcodes.py) then checks:

```
1. 194 rows tile bits 31..0 with consistent pattern, mask and match
2. Table 10-8: 97 rows, 97 in common with Tables 10-1..10-7 (97 rows)
   3 places where Table 10-8 is not in ascending order of match value
3. 3 pairs of different instructions whose encodings overlap, 0 unexplained
4. 66 mnemonics encoded, 66 described in 10.1, 66 in both
5. LLVM: 456 records usable on the MC88110, each under its own manual row;
   1 of 97 manual encodings have no LLVM instruction; 0 unexplained differences
OK
```

- **Check 2** is the important one. Tables 10-1 to 10-7 and the numeric listing of
  Table 10-8 state the same 97 encodings on different pages in a different order, and
  they were transcribed separately. They agree row for row.
- **Check 5** compares the tables with an independent source: the encodings of the
  LLVM M88k backend, extracted by [`extract-llvm-encodings.py`](extract-llvm-encodings.py)
  from `llvm-tblgen --print-records` into
  [`llvm-m88k-encodings.csv`](llvm-m88k-encodings.csv). The source was `llvm-m88k`
  commit `736e78ed53b1`, a sibling checkout of this repository. Every one of LLVM's 456
  instruction records that is valid on the MC88110 falls inside the manual row of its own
  mnemonic, and inside no other except where the manual intends an overlap (below).
- **The one manual encoding LLVM lacks is `muls`.** The backend has no signed multiply
  at all. Its encoding was checked against the `muls` description itself instead (10-58,
  PDF page 439).

### What the tables say that is worth knowing

These are recorded as `note` lines in the transcription and printed in `OPCODES.md`:

- **Three encoding overlaps are deliberate.**
  - `padds` and `psubs` with S = 00 *are* `padd` and `psub`: the S legend's 00 entry
    reads "padd, nonsaturating".
  - `illop` with IL = 00 is bit for bit `rte`, which is why the IL legend defines only
    01–11.
- **Table 10-8 is not quite in numeric order.** `fldcr` follows `xcr`, `mov (XRF)` follows
  `mov (GRF)`, and the register-indexed `ld` follows `ld.u`. In each case the listing groups
  related encodings ahead of strict order. The `R` bit of `ld`/`st` puts half of their
  encodings below `0xF4000000`.
- **Legend gaps and mislabels:**
  - Table 10-6 uses an `R` bit (26) in its register-indexed `ld` and `st` but never
    defines it. The `ld` and `st` descriptions do: 0 means the register is in the XRF,
    1 the GRF. That is the reverse of the floating-point `R` bit (0 = GRF).
  - Table 10-3 labels its control-register fields `FCRS`, `FCRD`, `FCRS/D`, but its
    legend defines `CRS,CRD`.
  - Table 10-6's legend defines a `.s` suffix that no row uses.
  - `fstcr` is printed with both an S1 and an S2 field.
  - **Table 10-4 and the `padds`/`psubs` pages disagree on S = 10.** The table says
    "unsigned ± signed = **unsigned** saturation", while both description pages (10-63,
    10-70) say "Unsigned + Signed = **Signed** Saturation".
- **Small misprints:**
  - Table 10-7 prints `bb0` as `bbo` (Table 10-8 has it right).
  - Table 10-4's rotate legend reads `rrrr ¥ 4` for `rrrr × 4`, a Symbol-font glyph
    substitution.
  - In Table 10-5 the bit ruler over the immediate bit-field block reads 15, 11, 10, 5,
    where the cells are six fixed bits (15–10) then the five-bit W5 (9–5).
  - The introduction to §10.2 calls its last paragraph "Instruction Encod**ings** in
    Numeric Order"; the heading says "Encoding".

## The Section 10.1 instruction descriptions

[`instructions/`](instructions/README.md) holds one markdown file per instruction
description, `add.md` to `xor.md`: 66 files from the 91 pages 10-2 to 10-92. Each
reproduces its page(s) in the printed order:
- the operation;
- the assembler syntax, keeping the manual's groupings such as UNSCALED / SCALED;
- the exceptions;
- the description, verbatim;
- every encoding diagram under its printed category caption;
- the field legend.

The register pictures and examples are redrawn as text, and the `bcnd`/`tcnd`
condition charts and the `ppack` table as markdown tables. Every file links to its page
in [`13-section-10-instruction-set.pdf`](13-section-10-instruction-set.pdf).
[`instructions/README.md`](instructions/README.md) indexes them, and `make-opcodes.py`
regenerates that index.

**How they were made.** The pages have no text layer, so each was read off 150–300 dpi
renderings. The tesseract text was only a typing aid, and every word and every encoding
bit was checked against the image. Six transcribers worked in parallel from one written
brief. Spot checks of `bb1`, `st` and `padds` against the page images found them
verbatim.

**The encodings were checked against the summary tables.** Each diagram is written as an
`encoding` block in the syntax of `opcode-tables.txt`, and
[`check-instruction-encodings.py`](check-instruction-encodings.py) compares it with
Tables 10-1 to 10-7:

```
66 files; description encodings: 97 identical to a summary row, 0 refine one,
0 generalise one, 0 match none; 97 of 97 summary rows matched
OK
```

The description pages and the opcode summary were printed and transcribed separately,
and they agree bit for bit on all 97 encodings. The only differences are field labels:
- `ld.u` prints its byte bit as `b`;
- `mov` prints `T2`/`T2*` where Table 10-3 has `T2*`/`T2†`;
- `prot` prints `S2` where Table 10-4 has `S2*`.

**What the pages say that is worth knowing.** 39 files carry *Transcription notes*,
recording what each page prints where it is wrong or disagrees with something. Among them:
- **`bb1`** says "If the bit is **clear**, the branch is taken", copied from `bb0` and
  contradicting its own title and Operation line.
- **`bsr`** calls its 26-bit displacement "the 16-bit displacement".
- **`clr`, `ext`, `extu`** repeat Table 10-5's misplaced bit ruler (15…11 over six fixed
  bits).
- **Illustrations that contradict their own text:**
  - `extu` labels its source and destination registers the wrong way round.
  - `set` draws its 5-bit field at bits 21–17 when the text says 16–20.
  - `mak`'s example has 31-bit rows whose runs of ones do not match between source and
    result.
- **`tcnd`** gives its third operand as D16 instead of VEC9, and describes a `.n`
  delayed-trap option that has no encoding bit.
- **`prot`** describes a 6-bit "O6" immediate where the encoding has a 4-bit R field.
- **`xmem`**'s legend defines a TY field that is not in its diagram.
- **`st`**'s scaled-index caption says "(Signed Load)", copied from `ld`.
- **`fstcr`**'s Operation line reads "Floating-Point Control Register ← Destination" for an
  instruction that has no destination.
- **`fcmp`/`fcmpu`** define the `ob` and `ou` results with "or unordered" in the text but
  without it in the legend.
- **`pcmp`** has unbalanced brackets in its result lines.

## Findings in the manual itself

- **Paragraph 9.3.4.5.3 is numbered 9.2.4.5.3**, both in the table of contents and on
  the page (9-61), between 9.3.4.5.2 and 9.3.4.5.4. The bookmark keeps the printed number.
- The thumb-tab index is printed twice, as a facing pair (PDF pages 2 and 3, different
  images of the same text).

## Files

| File | Role |
|---|---|
| [`ocr-pages.py`](ocr-pages.py) | Run first: OCR every page into `ocr/` (not tracked; about 3 minutes on 12 cores) |
| [`split-mc88110um.py`](split-mc88110um.py) | Build the outline, cut the parts, add the text layer. `--outline-only` prints the outline to `work/outline.txt` and stops |
| [`verify-split.py`](verify-split.py) | Page conservation, identical page images, text layer, outline, `qpdf`/`mutool` |
| [`instruction_pages.py`](instruction_pages.py) | First page and title of each §10.1 instruction description |
| [`opcode-tables.txt`](opcode-tables.txt) | Hand transcription of §10.2 |
| [`make-opcodes.py`](make-opcodes.py) | Transcription → CSVs, `OPCODES.md` and `instructions/README.md` |
| [`extract-llvm-encodings.py`](extract-llvm-encodings.py) | LLVM M88k backend → `llvm-m88k-encodings.csv` |
| [`check-opcodes.py`](check-opcodes.py) | The opcode cross-checks above |
| [`instructions/`](instructions/README.md) | The 66 §10.1 instruction descriptions as markdown |
| [`check-instruction-encodings.py`](check-instruction-encodings.py) | Description encodings against the opcode summary |

Tools: `pdftk`, poppler-utils, `tesseract`, `ocrmypdf`, `qpdf`, `mupdf-tools`, python3
with `pypdf`; `llvm-tblgen` only to re-extract the LLVM encodings.
