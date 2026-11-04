# MC88200 Cache/Memory Management Unit User's Manual, Second Edition — split by section

`MC88200_Cache_Memory_Management_Unit_Users_Manual_2ed_1990.pdf` is Motorola's *MC88200
Cache/Memory Management Unit User's Manual*, second edition (© 1990, 1989 Motorola;
Prentice Hall), 278 pages.

The MC88200 CMMU is not a processor. It is the companion chip that gives the MC88100 its
caches and memory management. Each one carries:
- a 16-Kbyte four-way set-associative cache;
- a page and a block address translation cache, with hardware table search;
- a P bus interface to the processor and an M bus interface to memory.

A system has one or more CMMUs on the MC88100's instruction bus and one or more on its
data bus.

The copy is a scan run through Adobe Acrobat 9's Paper Capture, the same kind of scan as
the MC88100 manual in the sibling directory: a 600 dpi JBIG2 image per page under an
invisible OCR text layer, and **no outline**.

Here it is cut into **17 PDFs**, each with an outline rebuilt from the manual's own front
matter: 387 bookmarks. The page images and text layer are unchanged. Also here:

- **The bus timing as data.**
  - [`ELECTRICAL.md`](ELECTRICAL.md) holds every AC specification of Section 8 at 20 and
    25 MHz, and at 33 MHz from the separate data sheet bound into the MC88100 manual.
  - The DC characteristics and ratings, and the cycle counts of §6.1, are there too.
  - All of it is also in CSV.
- **[`SOFTWARE-VIEW.md`](SOFTWARE-VIEW.md)**, on two questions:
  - Are the MC88200's caches transparent to software, or does software manage them?
  - How does an MC88100 with MC88200s differ from an MC88110, for software?

The source PDF is **not** in this repository. See the [root README](../README.md) for
how to identify the right file.

## The parts

| File | PDF pages | Printed | Pages | Bookmarks |
|---|--:|---|--:|--:|
| [`00-front-matter.pdf`](00-front-matter.pdf) | 1–5 | cover, tab index, title, copyright | 5 | 1 |
| [`01-table-of-contents.pdf`](01-table-of-contents.pdf) | 6–11 | iii…viii | 6 | 1 |
| [`02-list-of-illustrations.pdf`](02-list-of-illustrations.pdf) | 12–15 | ix…xii | 4 | 1 |
| [`03-list-of-tables.pdf`](03-list-of-tables.pdf) | 16–17 | xiii…xiv | 2 | 1 |
| [`04-section-01-introduction.pdf`](04-section-01-introduction.pdf) | 18–27 | 1-1…1-10 | 10 | 16 |
| [`05-section-02-memory-management.pdf`](05-section-02-memory-management.pdf) | 28–61 | 2-1…2-34 | 34 | 48 |
| [`06-section-03-data-cache.pdf`](06-section-03-data-cache.pdf) | 62–95 | 3-1…3-34 | 34 | 50 |
| [`07-section-04-signal-description.pdf`](07-section-04-signal-description.pdf) | 96–105 | 4-1…4-10 | 10 | 42 |
| [`08-section-05-bus-operation.pdf`](08-section-05-bus-operation.pdf) | 106–185 | 5-1…5-80 | 80 | 108 |
| [`09-section-06-operations-timing-and-register-descriptions.pdf`](09-section-06-operations-timing-and-register-descriptions.pdf) | 186–199 | 6-1…6-14 | 14 | 23 |
| [`10-section-07-applications-information.pdf`](10-section-07-applications-information.pdf) | 200–249 | 7-1…7-50 | 50 | 70 |
| [`11-section-08-electrical-characteristics.pdf`](11-section-08-electrical-characteristics.pdf) | 250–263 | 8-1…8-14 | 14 | 18 |
| [`12-section-09-ordering-information-and-mechanical-data.pdf`](12-section-09-ordering-information-and-mechanical-data.pdf) | 264–267 | 9-1…9-4 | 4 | 4 |
| [`13-glossary.pdf`](13-glossary.pdf) | 268–271 | GLOSSARY-1…4 | 4 | 1 |
| [`14-index.pdf`](14-index.pdf) | 272–276 | INDEX-1…4, blank | 5 | 1 |
| [`15-tab-index.pdf`](15-tab-index.pdf) | 277 | — | 1 | 1 |
| [`16-back-cover.pdf`](16-back-cover.pdf) | 278 | — | 1 | 1 |

278 pages in, 278 pages out. The ranges are contiguous and do not overlap.

## What each part contains

**00 to 03 — Front matter, contents, lists.** Cover, thumb-tab index, title and copyright
pages. Then the table of contents to five levels, the list of illustrations (150 figures)
and the list of tables (28).

**04 — Section 1, Introduction.** The CMMU's features and its place in an M88000 system:
- the two address translation caches (BATC and PATC) and hardware table search;
- the 16-Kbyte cache;
- the P bus and M bus interfaces;
- a summary of its memory-mapped registers.

**05 — Section 2, Memory Management.**
- **Translation:** the flow of logical-to-physical translation, and the ATCs: the BATC
  entries and write ports, and the PATC with its loading and invalidation.
- **Tables:** area, segment and page descriptors, and the hardware table search with its
  U/M updates.
- **Faults and probes:** bus error, segment, page, supervisor and write faults; probe
  transactions.
- **Registers and reset:** what changes which register, and the effect of reset.

**06 — Section 3, Data Cache.**
- **The cache:** organisation, copyback and writethrough update policies (with
  write-once for global data), and LRU replacement.
- **Accesses:** cache reads, writes and locked accesses.
- **Coherency by M bus snooping:** with and without intent to modify, with a worked
  two-processor example.
- **Cache avoidance and flushes**, the cache data states, and the diagnostic ports.

**07 — Section 4, Signal Description.** Every pin: the P bus, the M bus (multiplexed
address/data, control, local and system status, arbitration), power and clock, and the
miscellaneous signals (trace, tag monitor, SRAM mode, checker error, reset, PLL enable).

**08 — Section 5, Bus Operation.** The main bus-timing part:
- **P bus protocol:** reads, writes, pipelined and locked accesses, faults.
- **M bus protocol:** arbitration state machines, bus phases, single and burst reads and
  writes, wait states, error/retry termination.
- **M bus transaction errors** and a table of operating states.
- **Transaction sequences, with functional timing:**
  - table search;
  - cache read and write misses with copyback and line fill;
  - write-once and writethrough, cache inhibit;
  - local and remote CMMU register access;
  - the `xmem` sequence;
  - snooping, error/retry, tag monitoring.
- **Reset, PLL and ID initialisation.**

**09 — Section 6, Operations Timing and Register Descriptions.**
- Cycle counts for cache flushes and M bus activity (extracted here).
- The register map, at `FFFii000` in supervisor space.
- Each register: ID, command, status, address, control, area pointers, P bus fault
  status/address, BATC write ports, cache diagnostic ports.
- Semaphore use for shared CMMUs.

**10 — Section 7, Applications Information.**
- **Systems of two to eight CMMUs:** P bus chip-select decoding, ID initialisation, system
  status and M bus arbitration for 3 to 8 devices.
- **M bus connections:** static RAM and DRAM designs with timing, and multiple M buses
  with transceivers.
- **Power and ground**, cache diagnostics, and software initialisation with example code.

**11 — Section 8, Electrical Characteristics.** Maximum ratings, thermal, DC, and the AC
specifications with their timing diagrams: clock, P bus, M bus arbitration, M bus
master, M bus slave and miscellaneous signals (extracted here).

**12 — Section 9, Ordering Information and Mechanical Data.** Part numbers (20 and 25 MHz,
ceramic PGA), pin assignments and package dimensions.

**13 — Glossary. 14 — Index. 15 — Thumb-tab index. 16 — Back cover.**

## How the outline was rebuilt

[`split-mc88200um.py`](split-mc88200um.py) is the MC88100 directory's script, adapted:
- it works from the scan's text layer, cached per page into `text/` (not tracked);
- it reads folios from the running footers, and checks all the readable ones against
  consecutive numbering per part;
- it places each contents entry by its folio, verified by finding the paragraph number on
  the page;
- it locates captions by their number followed by text resembling the listed title.

**Text-layer quirks it has to handle:**
- **Stray glyphs before headings:** the black section tab reads as `II`, and some lines
  start with `_` or `•`.
- **A signal range's final 0 read as the letter O:** `AD31-ADO`, `TR1-TRO`. This one is
  repaired by a rule.
- **Mangled overbarred signal names:** `DlOCK`, `lNT`. The 15 entries affected are fixed
  in `TITLE_FIX` from the body.
- **The intent-to-modify bit IM read as `1M`** throughout, checked against the page image.

**Results:**
- The contents and list numbering is continuous: 192 headings, 150 figures, 28 tables.
- Every numbered heading of the contents is found in the body.
- Nine captions set inside drawings are not in the text layer. They are placed at the page
  their list gives, each confirmed on the page.

[`verify-split.py`](verify-split.py) checks:
- **pages:** conservation, and each page's image byte-identical to the source;
- **outline:** as planned;
- **`qpdf --check` and `mutool`:** both accept every part.

## The electrical specifications

| File | What is in it |
|---|---|
| [`ELECTRICAL.md`](ELECTRICAL.md) | Everything below, readable, the three speed grades side by side |
| [`ac-electrical-specifications.csv`](ac-electrical-specifications.csv) | 75 AC specifications × 3 grades (20, 25, 33 MHz), long form: section, table, spec number, characteristic, grade, min, max, unit, source |
| [`dc-electrical-specifications.csv`](dc-electrical-specifications.csv) | Maximum ratings, thermal characteristics and DC characteristics (identical in both sources) |
| [`operations-timing.csv`](operations-timing.csv), [`operations-timing-terms.csv`](operations-timing-terms.csv) | §6.1 Tables 6-1 and 6-2: clock cycles for cache flushes and M bus activity, and the terms in their formulas |
| [`ac-specs.txt`](ac-specs.txt) | The transcription the AC CSV is generated from |

**Sources:**
- **20 and 25 MHz:** this manual's Section 8.
- **33 MHz:** the data sheet `MC88K33EC/D`, *MC88100 and MC88200 Electrical
  Characteristics — 33 MHz*. It is bound into the MC88100 manual of the sibling directory,
  as its part 17. It uses the same specification numbers and refers back to this manual
  for the timing diagrams.

Signal names are written without their overbars. The active-low signals in these tables
are: S/U (the U), R/W (the W), DLOCK, PCS, SSx, AB, BB and RST.

### How they were obtained and checked

The values were read off 170–200 dpi page images, with the text layer as a draft. The
text layer's own errors include the M bus arbitration signals BR/BG/BA read as SR/SG/SA,
and `CT*-;'-2` for "CT ÷ 2".

[`check-spec-csv.py`](check-spec-csv.py):

```
1. specifications 1-76: 73 present, gaps [6, 60, 63] (known: [6, 60, 63]), missing []
   spec 66 printed 2 times (pbus, master): same limits
   spec 67 printed 2 times (pbus, master): same limits
2. 20 MHz: 16.67-20.00 MHz <-> cycle 50-60 ns: consistent
2. 25 MHz: 20.00-25.00 MHz <-> cycle 40-50 ns: consistent
2. 33 MHz: 25.00-33.30 MHz <-> cycle 30-40 ns: consistent
   33 MHz pulse width 14-20 ns; the formula (CT/2)-1..(CT/2)+1 over CT = 30-40 gives 14-21
3. spec 69 max: 25 MHz - -> 33 MHz 15.0  (RST, PCE, MCE, SRAMMODE Valid to Clock Falling ...)
3. 1 places where a faster grade has a looser or new limit
4. 20/25 MHz, user's manual: 77 of 77 rows agree with the text layer
4. 33 MHz, data sheet: 77 of 77 rows agree with the text layer
OK
```

Check 4 compares every transcribed limit with the source's own OCR text layer: an
independent second reading of the same page. All 231 limits agree.

### What the tables say that is worth knowing

- **Gaps and duplicates.**
  - Specifications **6, 60 and 63 do not exist**: the numbering skips them in every
    table of both documents.
  - **66 and 67** (trace and tag-monitor outputs) are printed twice, in the P bus and the
    M bus master tables, with the same limits.
- **Spec 69 changes nature at 33 MHz.** At 20 and 25 MHz it is a plain input setup time
  (RST, PCE, MCE, SRAMMODE to clock falling, min 10 / 8 ns). The 33 MHz data sheet gives
  it a *maximum* of 15 ns as well as a 5 ns minimum: a window rather than a setup time.
- **The 33 MHz clock pulse width** is given as 14–20 ns. The (CT ÷ 2) ± 1 formula of the
  slower grades would allow up to 21 ns at the 40 ns maximum cycle time.
- **Every other limit tightens or stays the same** from 20 to 25 to 33 MHz. For example,
  spec 67 is 3 ns at both 25 and 33 MHz.
- **The two operations-timing tables define SCB differently.** Table 6-1 defines the
  simple copyback as 7 + memory waits + arbitration delays; Table 6-2 defines it as 7.
  Invalidating the whole cache (256 clocks) is printed as quicker than invalidating a
  segment (1024).
- **Small misprints.**
  - Both documents print "may ony transition during reset".
  - The data sheet heads its last table "SPECIFIATIONS".

## Software view

[`SOFTWARE-VIEW.md`](SOFTWARE-VIEW.md) answers both questions in detail, with a citation
for every statement. In short:

### Transparent, or managed by software?

**Both: transparent to ordinary loads and stores, but managed by the operating system.**

**What the hardware does by itself:**
- table search and PATC refill, setting the used and modified bits in the page
  descriptors;
- line fill, LRU replacement and copyback of the victim;
- the write policy;
- snooping of *global* M bus traffic to keep caches coherent.

**What software must do:**
- initialise every CMMU's cache after reset: 256 writes to the set status port, since the
  cache comes up undefined;
- load the BATC by hand;
- invalidate PATC entries itself after changing page tables, on every CMMU concerned;
- flush wherever hardware coherency does not reach: local (non-global) data shared with
  another master, and code written through a data CMMU.

**How software does it:** each CMMU's 26 registers sit in one 4-Kbyte page at
`FFFii000` in supervisor space, `ii` being the CMMU's ID. A System Command Register takes
commands:
- invalidate the user or supervisor PATC by page, segment or all;
- probe;
- invalidate, copy back, or copy back and invalidate the cache by line, page, segment or
  all.

A few rules software has to know:
- An instruction CMMU's registers can only be reached *remotely*, through a data CMMU and
  the M bus.
- Any bus master can command any CMMU.
- A cache-inhibited access that hits a modified line **discards it without copyback**.

### MC88100 + MC88200 versus MC88110, for software

The same functions move on-chip:
- 8 + 8 Kbytes of two-way cache;
- one instruction and one data MMU;
- control registers reached with `ldcr`/`stcr` instead of memory-mapped CMMU registers.

What changes for an operating system port:
- **Commands:** coarser, with no segment granularity, no "invalidate data page", and PATC
  invalidation all-or-nothing.
- **Table search:** can be done in software.
- **Used/modified bits:** no longer set by hardware.
- **Area pointers:** four instead of two.
- **Instruction cache:** explicitly **not** coherent with anything. Only the data cache
  snoops.
- **Cache-inhibited hit on a modified line:** copied back first, where the MC88200 drops it.
- **Faults:** precise, with status in on-chip DSR/DLAR/DPAR, instead of imprecise with
  status in the CMMU's PFSR/PFAR.
- **Descriptor formats:** stay bit-compatible for every bit the MC88200 defines.

Motorola's own summary of the MMU differences is the MC88110 manual's Table 8-22.

**Errors in the manuals found along the way:**
- **MC88200:** §3.7 says "bits 31-22" for a page flush address, and "SCTR" for the SCR.
  §7.6 says the TE bit "enable[s] caching" where it enables translation.
- **MC88110:**
  - Table 7-1 and Table 8-1 give contradictory exception vectors.
  - The software table-search control bit is called STEN in one place and HTEN, with the
    opposite sense, in another.
  - ICMD reads are described as returning all zeros in one place and all ones in another.

## Files

| File | Role |
|---|---|
| [`split-mc88200um.py`](split-mc88200um.py) | Cache the text layer, build the outline, cut the parts. `--outline-only` writes `work/outline.txt` and stops |
| [`verify-split.py`](verify-split.py) | Page conservation, identical page images, text layer, outline, `qpdf`/`mutool` |
| [`ac-specs.txt`](ac-specs.txt) | Hand transcription of the AC specifications, three grades |
| [`make-spec-csv.py`](make-spec-csv.py) | Transcription → the CSVs and `ELECTRICAL.md` |
| [`check-spec-csv.py`](check-spec-csv.py) | The specification checks above |
| [`SOFTWARE-VIEW.md`](SOFTWARE-VIEW.md) | Cache/MMU management from software, and the comparison with the MC88110 |

Tools: `pdftk`, poppler-utils, `qpdf`, `mupdf-tools`, python3 with `pypdf`.
