# MC88100 RISC Microprocessor User's Manual, Second Edition — split by section

`MC88100_RISC_Microprocessor_Users_Manual_2ed_1990.pdf` is Motorola's *MC88100 RISC
Microprocessor User's Manual*, second edition (© 1990, 1989 Motorola; Prentice Hall),
334 pages. The copy is a scan run through Adobe Acrobat 9's Paper Capture. Each page is a
600 dpi JBIG2 image (the cover a JPEG) under an invisible OCR text layer. It has **no
outline at all**.

Bound in after the index are a few extra items:
- the thumb-tab index a second time;
- a separate 12-page data sheet, *MC88100 and MC88200 Electrical Characteristics — 33 MHz*
  (`MC88K33EC/D`);
- the two fold-out timing diagrams of Section 9.

Here it is cut into **20 PDFs**, each with an outline rebuilt from the manual's own front
matter: 445 bookmarks in all. The page images and the text layer are left exactly as
they are. As for the MC88110 manual in the sibling directory:
- the instruction-set opcode tables (§3.5) are here as CSV, with a markdown view in
  [`OPCODES.md`](OPCODES.md);
- each of the 51 instruction descriptions of §3.4 is a markdown file in
  [`instructions/`](instructions/README.md).

The source PDF is **not** in this repository. See the [root README](../README.md) for
how to identify the right file.

## The parts

| File | PDF pages | Printed | Pages | Bookmarks |
|---|--:|---|--:|--:|
| [`00-front-matter.pdf`](00-front-matter.pdf) | 1–5 | cover, tab index, title, copyright | 5 | 1 |
| [`01-table-of-contents.pdf`](01-table-of-contents.pdf) | 6–13 | iii…x | 8 | 1 |
| [`02-list-of-illustrations.pdf`](02-list-of-illustrations.pdf) | 14–15 | xi…xii | 2 | 1 |
| [`03-list-of-tables.pdf`](03-list-of-tables.pdf) | 16–17 | xiii…xiv | 2 | 1 |
| [`04-section-01-introduction.pdf`](04-section-01-introduction.pdf) | 18–31 | 1-1…1-14 | 14 | 32 |
| [`05-section-02-programming-model.pdf`](05-section-02-programming-model.pdf) | 32–55 | 2-1…2-24 | 24 | 48 |
| [`06-section-03-addressing-modes-and-instruction-set.pdf`](06-section-03-addressing-modes-and-instruction-set.pdf) | 56–159 | 3-1…3-104 | 104 | 110 |
| [`07-section-04-signal-description.pdf`](07-section-04-signal-description.pdf) | 160–167 | 4-1…4-8 | 8 | 31 |
| [`08-section-05-bus-operation.pdf`](08-section-05-bus-operation.pdf) | 168–189 | 5-1…5-22 | 22 | 37 |
| [`09-section-06-exceptions.pdf`](09-section-06-exceptions.pdf) | 190–237 | 6-1…6-48 | 48 | 79 |
| [`10-section-07-instruction-execution-timing.pdf`](10-section-07-instruction-execution-timing.pdf) | 238–275 | 7-1…7-38 | 38 | 50 |
| [`11-section-08-applications-information.pdf`](11-section-08-applications-information.pdf) | 276–293 | 8-1…8-18 | 18 | 31 |
| [`12-section-09-electrical-characteristics.pdf`](12-section-09-electrical-characteristics.pdf) | 294–299 | 9-1…9-6 | 6 | 11 |
| [`13-section-10-ordering-information-and-mechanical-data.pdf`](13-section-10-ordering-information-and-mechanical-data.pdf) | 300–303 | 10-1…10-4 | 4 | 4 |
| [`14-glossary.pdf`](14-glossary.pdf) | 304–309 | GLOSSARY-1…6 | 6 | 1 |
| [`15-index.pdf`](15-index.pdf) | 310–315 | INDEX-1…6 | 6 | 1 |
| [`16-tab-index.pdf`](16-tab-index.pdf) | 316–317 | — | 2 | 1 |
| [`17-mc88k33ec-electrical-characteristics-33mhz.pdf`](17-mc88k33ec-electrical-characteristics-33mhz.pdf) | 318–329 | 1…8 of the data sheet | 12 | 1 |
| [`18-foldout-figures-9-2-and-9-3.pdf`](18-foldout-figures-9-2-and-9-3.pdf) | 330–333 | Foldout-1 | 4 | 3 |
| [`19-back-cover.pdf`](19-back-cover.pdf) | 334 | — | 1 | 1 |

334 pages in, 334 pages out. The ranges are contiguous and do not overlap.

## What each part contains

**00 — Front matter.** The cover, the thumb-tab index of the manual's twelve divisions
(printed as a facing pair), the title page and the copyright page.

**01 to 03 — Contents and lists.** The table of contents, to five levels; the list of
illustrations (75 figures); the list of tables (44). This is where the outline came from.

**04 — Section 1, Introduction.** The MC88100's features, with a block diagram of the
MC88100/MC88200 system. It covers the RISC design points: register-to-register
architecture, a reduced instruction set, simplified addressing, fixed instruction formats,
delayed branching, two privilege levels and separate code and data buses. It describes the
integer, floating-point, data and instruction units, and the register file and sequencer.
It closes with the execution model (pipelining and fine-grain parallelism), the register
set, condition computation, operand types and a one-table instruction summary.

**05 — Section 2, Programming Model.** The processor states (reset, instruction
execution at two privilege levels, exception). Then:
- operand types and data organisation in registers and in memory, including byte
  ordering;
- the general-purpose and control registers: PID, PSR, supervisor storage, internal
  registers;
- the floating-point implementation: IEEE formats, denormalised numbers, NaNs, the four
  rounding modes, and IEEE exception conformance.

**06 — Section 3, Addressing Modes and Instruction Set.** The largest part, with three
threads:
- **Addressing modes**, by class: register-to-register (triadic, 10-bit and 16-bit
  immediate, control register), data memory (register indirect with zero-extended
  immediate, with index, with scaled index) and flow control (triadic, 9-bit vector,
  16-bit displacement, 26-bit branch).
- **Instruction categories and programming tips**: shifts, delayed branching and
  condition computation.
- **§3.4** describes the 51 instructions alphabetically, `add` to `xor`, each as a
  bookmark. **§3.5** gives the opcode summary, Tables 3-8 to 3-14, extracted as data here.

**07 — Section 4, Signal Description.** Every pin of the data and instruction P buses,
the interrupt and control signals, and power and clock, with the VCC and GND pin tables.

**08 — Section 5, Bus Operation.** The P bus, with flowcharts and timing:
- instruction prefetch, including pipelined prefetch and prefetch faults;
- data reads and writes with byte enables, pipelined and locked accesses, and data faults;
- reset and phase-locked-loop operation;
- the P bus interface to the MC88200 CMMU.

**09 — Section 6, Exceptions.**
- **The model:** exception categories, shadow registers, the vector table and VBR, and
  priority.
- **Processing:** recognition, handling and return through `rte` with the shadow
  scoreboard and instruction pointers (SSBR, SFIP, SNIP, SXIP).
- **The exceptions themselves:** each instruction-unit, integer and memory-access
  exception, including data-access recovery through the DMTx/DMDx/DMAx registers.
- **The FPU:** its exception registers FPECR to FPRL, precise and imprecise exceptions.
- **Reset and the error exception.**

**10 — Section 7, Instruction Execution Timing.**
- Concurrent execution and instruction prefetch timing.
- Execution timing in the integer, data and floating-point units: the FPU pipelines,
  with a double-precision multiply walked through.
- Flow control: branches, delayed branches, traps.
- Scoreboarding, writeback priority and feed-forwarding, and an execution example.
- Instruction timing and scoreboard summary tables.

**11 — Section 8, Applications Information.** Building a system around the MC88100 and
MC88200 CMMUs: P bus connections, system status and ID initialisation, M bus arbitration
and reset circuits, then power and ground. Master/checker operation follows, with
comparators, fault tolerance and the duplex, dynamically redundant, massively redundant
and multiprocessing configurations. It ends with synchronisation through `xmem`.

**12 — Section 9, Electrical Characteristics.** The MC88100's electrical data:
- maximum ratings, thermal characteristics and power;
- the DC characteristics, and the clock, P bus and miscellaneous-signal AC tables;
- the AC measurement definitions.

Figures 9-2 and 9-3 are the fold-outs in part 18.

**13 — Section 10, Ordering Information and Mechanical Data.** Part numbers, the pin
assignments of the pin grid array, and package dimensions.

**14 — Glossary.** **15 — Index.**

**16 — Thumb-tab index**, bound in again at the back.

**17 — `MC88K33EC/D`, MC88100 and MC88200 Electrical Characteristics — 33 MHz.** A
separate Motorola data sheet bound into this copy: the maximum ratings, thermal, DC
and AC specifications of both chips at 33 MHz, with P bus and miscellaneous-signal tables
for the MC88100 and P bus, M bus and miscellaneous-signal tables for the MC88200.

**18 — Fold-out**, Figure 9-2 *P Bus Timing Diagram* and Figure 9-3 *Miscellaneous Signal
Timing Diagram*.

**19 — Back cover.**

## How the outline was rebuilt

[`split-mc88100um.py`](split-mc88100um.py) works from the scan's own text layer, cached
per page by `pdftotext -layout` into `text/` (not tracked). That text is far better than
the tesseract output the MC88110 split had to work from: the contents and lists, page
numbers included, read cleanly.

- **Folios.** The printed folio of each page is consecutive within each part. The 288
  running footers the text layer can read were all checked against it; the 21 it cannot
  read were inferred from their neighbours.
- **Paragraph headings — 255.** Each is placed on the page its contents entry gives,
  verified by finding the paragraph number at the head of a line there or on a neighbouring
  page. Otherwise it is searched for forward through its section. The numbering was checked
  to be continuous with no gaps.
- **Captions — 75 figures, 44 tables.** Each is located in the body by its number followed
  by text that reads like its listed title. That test survives drawing debris on the line
  and the text layer garbling a word, and rejects prose such as "Figure 5-3. The minimum
  setup…". Captions the text layer lost entirely (the figure titles set inside drawings)
  are placed at the page their list gives, after a look at each page.
- **Instructions — 51.** Each is verified against the running header that this manual
  prints on every page of an entry, despite OCR forms such as `bbO`, `bend`, `temp`, `fit`
  and `Id`.
- **Titles.** These come from the contents and lists. `TITLE_FIX` takes 24 of them from
  the body instead: the signal names whose overbars the OCR mangled (`DRiVV` for `DR/W`,
  `lNT` for `INT`), and three misprints in the contents themselves (below).

[`verify-split.py`](verify-split.py) checks every part:
- **page conservation**, and each page's image byte-identical to the source (SHA-256 of
  the raw stream);
- **outline**: as planned, no blank or out-of-range entries;
- **`qpdf --check` and `mutool`**: both accept every part.

Pages without text are the blank ones and the cover.

## The §3.5 opcode tables

| File | What is in it |
|---|---|
| [`OPCODES.md`](OPCODES.md) | Every table as markdown, its legend and notes, and an index by mnemonic, each mnemonic linking to its §3.4 description |
| [`opcodes.csv`](opcodes.csv) | Tables 3-8 to 3-13 together: 77 encodings |
| `opcodes-table-3-N-*.csv` | One CSV per table, rows in printed order. 3-14 is the numeric listing |
| [`opcode-formats.csv`](opcode-formats.csv) | The two general SFU formats of §3.5.3 |
| [`opcode-field-legend.csv`](opcode-field-legend.csv) | Every table's field legend |
| [`opcode-tables.txt`](opcode-tables.txt) | The transcription itself |

The CSV columns are the same as in the MC88110 directory, plus `undecoded`. This manual
marks many fixed bits with an asterisk: *"The MC88100 does not decode these bits;
however, assemble as shown to guarantee compatibility with future implementations."* Those
bits are part of `mask`/`match`, because they are what an assembler must emit, and are
also listed in `undecoded`.

### How they were checked

The cells were read off 200 dpi page images, with the text layer as a draft only.
[`check-opcodes.py`](check-opcodes.py) gives:

```
1. 154 rows tile bits 31..0 with consistent pattern, mask, match and undecoded
2. Table 3-14: 77 rows, 77 with the same encoding in Tables 3-8..3-13 (77 rows)
   5 rows printed differently (field names, "*" marks) in the two places
   1 places where Table 3-14 is not in ascending order of match value
3. 9 pairs of different instructions whose encodings overlap, 0 unexplained
4. 51 mnemonics encoded, 51 described in 3.4, 51 in both
5. LLVM: 343 records usable on the MC88100, each under its own manual row;
   0 of 77 manual encodings have no LLVM instruction; 0 unexplained differences
OK
```

- **Check 2:** the numeric listing (Table 3-14) agrees with the category tables on all 77
  encodings. It prints five of them slightly differently; see below.
- **Check 3:** the nine overlaps are all `ld` against `xmem`, `st` and `lda`, and they are
  deliberate. The two-bit P field of `ld` is defined only as 00 (unsigned, byte and
  half-word only) and 01 (signed). P = 00 with a word or double-word size is `xmem`,
  P = 10 is `st`, and P = 11 is `lda`.
- **Check 5:** compares the tables with the LLVM M88k backend's encodings
  (`../MC88110UM_88110_Users_Manual_1991_Split/llvm-m88k-encodings.csv`). The comparison
  leaves out 145 LLVM records that carry no CPU predicate but are MC88110-only, each by
  an explicit rule: write-through stores (`.wt`), `illop`, and floating-point operations
  on the extended register file.

### What the tables say that is worth knowing

- **The TY legend of Table 3-12 gives "00 – Byte"** where 11 is meant: 00 is Double Word.
- **The second register-indexed `xmem` row is labelled `xmen (scl)`.**
- **`rte` disagrees between tables.** Table 3-14 marks its low five bits as not decoded
  (`00000*`) and Table 3-13 does not. The `rte` description page sides with Table 3-14.
- **Field names and footnote marks vary between tables:**
  - The load/store immediate is `I16` in Table 3-12 and `IMM16` in Table 3-14.
  - `lda`'s privilege bit is marked † in one table and ‡ in the other.
  - `xcr`'s control-register field is `CRS/CRD` in the table and `CRS/D` on its page.
- **Legend gaps and contradictions:**
  - Table 3-10's legend allows r0 as D "for fldcr, fstcr, and fxcr only", but `fstcr` has
    no D field.
  - Table 3-13 uses IMM16 for `tbnd` without defining it.
- **Table 3-14's one break in numeric order:** the register-indexed `ld` follows `xmem`,
  because the two share their high bits through the P field.

## The §3.4 instruction descriptions

[`instructions/`](instructions/README.md) holds one markdown file per description:
51 files from pages 3-29 to 3-94. They follow the same layout as the MC88110 ones:
- operation;
- assembler syntax;
- exceptions;
- the description, verbatim;
- every encoding diagram under its printed caption, as an `encoding` block;
- field legend;
- *Transcription notes* where the page needs one.

Four transcribers worked in parallel from one written brief, reading 200–400 dpi page
images with the text layer as a typing aid. A spot check of `div` against its page found
it verbatim.

[`check-instruction-encodings.py`](check-instruction-encodings.py):

```
51 files; description encodings: 77 identical to a summary row, 0 refine one,
0 generalise one, 0 match none; 77 of 77 summary rows matched
OK
```

The only differences are field names: `xcr`'s `CRS/D` and `xmem`'s `IMM16`.

25 files carry transcription notes. Among them:
- **`set`'s worked example draws the field at bits 21–17** where its text says 16–20.
  The MC88110 manual repeats the same faulty drawing.
- **`divu` is described as a "32-bit twos complement binary division"**, the wording of
  `div`.
- **`fstcr`'s Operation line reads "Floating-Point Control Register ← Destination"**,
  though it has no destination. The MC88110 manual repeats this too.
- **`bsr` says r1 receives "the value of the XIP"** where the preceding paragraph makes it
  the address after the delay slot.
- **The `jmp`/`jsr` bit rulers read "16 16"** for 16 15.
- **`fldcr`'s page is damaged in the scan.** The broken words are restored from context.
- **`lda` marks its privilege bit `0*`** with the privilege-violation footnote, not the
  usual "not decoded" one. Its syntax lists only the scaled `.h`, word and `.d` forms,
  though the encodings cover immediate and unscaled indexes and `.b`.
- **Smaller misprints:** "Destintion" in `fadd`, `fdiv` and `fsub`; "priviledge" in
  `xmem`; "Catageory" in `rte`.

## Findings in the manual itself

- The table of contents names 6.8.1.7 *Floating-Point Source 2 Operand Low Register*
  **(FPHS2)**; the body has FPLS2. It also misspells **Synhronization** (8.4.2) and **AC
  Specificatios** (Figure 9-4). The bookmarks use the body's spelling.
- The introduction to §3.5 refers to "Instruction Encod**ings** In Numeric Order"; the
  heading says "Encoding".

## Files

| File | Role |
|---|---|
| [`split-mc88100um.py`](split-mc88100um.py) | Cache the text layer, build the outline, cut the parts. `--outline-only` writes `work/outline.txt` and stops |
| [`verify-split.py`](verify-split.py) | Page conservation, identical page images, text layer, outline, `qpdf`/`mutool` |
| [`instruction_pages.py`](instruction_pages.py) | Pages and title of each §3.4 instruction description |
| [`opcode-tables.txt`](opcode-tables.txt) | Hand transcription of §3.5 |
| [`make-opcodes.py`](make-opcodes.py) | Transcription → CSVs, `OPCODES.md`, `instructions/README.md` |
| [`check-opcodes.py`](check-opcodes.py) | The opcode cross-checks above |
| [`instructions/`](instructions/README.md) | The 51 §3.4 instruction descriptions |
| [`check-instruction-encodings.py`](check-instruction-encodings.py) | Description encodings against the opcode summary |

The scripts are the MC88110 directory's, adapted. Tools: `pdftk`, poppler-utils,
`qpdf`, `mupdf-tools`, python3 with `pypdf`.

The comparison with the MC88110 is in [`../MC88100_vs_MC88110/`](../MC88100_vs_MC88110/COMPARISON.md).
