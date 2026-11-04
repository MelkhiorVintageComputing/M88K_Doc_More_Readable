# The MC88200 CMMU from software's point of view, and what changes on the MC88110

This answers two questions from the manuals themselves:
- Are the MC88200's caches transparent to software, or must or can software manage them?
- How does an MC88100 with external MC88200s differ from an MC88110, for software?

**Sources:**
- *MC88200 Cache/Memory Management Unit User's Manual*, 2nd ed. (1990), "MC88200" — this
  directory.
- *MC88100 RISC Microprocessor User's Manual*, 2nd ed. (1990), "MC88100" —
  [`../MC88100_RISC_Microprocessor_Users_Manual_2ed_1990_Split/`](../MC88100_RISC_Microprocessor_Users_Manual_2ed_1990_Split/README.md).
- *MC88110 Second Generation RISC Microprocessor User's Manual* (1991), "MC88110" —
  [`../MC88110UM_88110_Users_Manual_1991_Split/`](../MC88110UM_88110_Users_Manual_1991_Split/README.md).

**Citations** give the manual, section and printed page; section 4 maps each to its PDF
page.

**How the text was checked:**
- MC88200 and MC88100 text comes from those scans' OCR text layers, which are good.
- MC88110 text comes from a rough tesseract OCR. Every MC88110 table or bit layout used
  here was checked against the page image (marked [img] in section 4).
- The load-bearing statements were re-read in the sources a second time, independently:
  - the SCR command codes;
  - cache-inhibited hits invalidating without copyback on the MC88200, versus copyback then
    invalidate on the MC88110;
  - remote-only access to instruction CMMUs;
  - "up to eight CMMUs";
  - the MC88110's non-coherent instruction cache;
  - software-maintained U/M bits;
  - the contradictory MC88110 vector tables.

**Inference** marks a conclusion drawn here rather than stated in a manual. **Not
verified** marks something that could not be confirmed.

---

## 1. Summary: transparent or software-managed?

**Mostly transparent for ordinary loads and stores, but the operating system has to
manage it explicitly.** Neither the caches nor the address-translation caches maintain
themselves completely.

What the MC88200 hardware does by itself:

- **PATC fill / table search.** On a miss in both ATCs, the MC88200 walks the two-level
  segment/page tables in memory by itself and loads the PATC entry. The PATC is
  "maintained by MC88200 hardware" (MC88200 §1.1, p. 1-1; §1.3.1, p. 1-4; §2.2, p. 2-5).
  PATC replacement is FIFO (MC88200 §2.2.3, p. 2-9).
- **Used/modified bits.** The MC88200 sets U and M in page descriptors in memory. A write
  that hits a PATC entry whose M bit is clear triggers a table search that sets M in the
  descriptor (MC88200 §2.3.1.3, pp. 2-15–2-16).
- **Data-cache line fill, LRU replacement, copyback of the victim line**
  (MC88200 §3.3, p. 3-4; §3.4.1, p. 3-7).
- **Write policy per page/segment/area/block:** copyback (with write-once for global
  data) or writethrough (MC88200 §3.2, pp. 3-2–3-3; §3.4.2.2, pp. 3-9, 3-12).
- **Snooping on the M bus** of transactions marked global, when snooping is enabled in
  SCTR (MC88200 §3.5, p. 3-14; §6.2.1.5, p. 6-8).
- **Automatic cache inhibition** of table-search accesses, control-space accesses and
  locked (xmem) accesses (MC88200 §3.6, p. 3-18).

What software **must** do:

- **After reset, before enabling the cache:** invalidate all 256 sets of every CMMU. The
  cache state is undefined at reset (MC88200 §3.11, p. 3-33; §7.6, p. 7-47).
- **Set up** SCTR, the area pointers (SAPR/UAPR), the translation tables and the BATC
  entries (MC88200 §2.7, p. 2-34; §7.6, pp. 7-47–7-48).
- **Invalidate PATC entries after changing the mappings.** "When a map change is required
  … the affected PATC entries must be invalidated by system software", using SCR
  commands, on every CMMU on that P bus (MC88200 §2.2.4, pp. 2-9–2-10).
- **Load the BATC by hand.** It is "loaded by system software" (MC88200 §1.1, p. 1-1;
  §2.2.1, p. 2-6).
- **Flush caches** wherever hardware coherency does not apply: data that is local
  (G = 0) but shared with another master, and the instruction CMMU versus data written
  through the data CMMU (see §2.6).

What software **may** do:

- probe a translation;
- flush or copy back by line, page, segment or all;
- run diagnostics and disable faulty cache lines through the cache diagnostic ports
  (MC88200 §2.5, p. 2-29; §3.7, p. 3-18; §3.9, p. 3-30; §7.5, p. 7-45).

On the **MC88110** the same split holds, with these differences:

- control moves from memory-mapped CMMU registers to on-chip control registers
  (`ldcr`/`stcr`);
- U/M bits become software-maintained;
- software table search becomes an option;
- the instruction cache is explicitly **not** kept coherent by hardware;
- user mode gets a few cache hints (touch/flush/allocate load, `st.wt`).

See section 3.

---

## 2. The MC88200 from software

### 2.1 Topology (what software has to address)

- **Basic node.** One MC88100 with at least two MC88200s: one on the instruction (code)
  P bus and one on the data P bus (MC88200 §7.1, p. 7-1; MC88100 §8.1, pp. 8-1–8-3).
- **Maximum.**
  - The MC88100 manual says "Up to eight CMMUs can be directly connected to one MC88100:
    four connected to the instruction P bus and four connected to the data P bus"
    (MC88100 §5.5, p. 5-21).
  - The MC88200 manual discusses "two to eight MC88200 devices in a system" (MC88200
    §7.1, p. 7-1).
  - Section 1 of the MC88200 manual says the number "is limited only by the electrical
    characteristics of the P bus and M bus implementations" (MC88200 §1.2, p. 1-3).
  - More than six CMMUs on one M bus calls for split, buffered M buses (MC88200 §7.1,
    pp. 7-2–7-3).
- **Per CMMU.**
  - 16 KB physically tagged cache, 4-way set-associative, 256 sets × 4 lines × 4 words
    (16-byte lines) (MC88200 §1.1, p. 1-1; §1.4, pp. 1-6–1-7; §3.1, p. 3-1).
  - The "data cache" holds either instructions or data, depending on which P bus the
    CMMU sits on (MC88200 §3 intro, p. 3-1; MC88100 §8.1, p. 8-1).
  - 56-entry PATC (4 KB pages) and 10-entry BATC (512 KB blocks), of which 8 are
    software-loadable and 2 are hardwired (MC88200 §1.1, p. 1-1; §2.2, p. 2-4).
- **Selecting among several CMMUs on one P bus.**
  - External hardware drives each CMMU's PCS chip-select from an address bit.
  - The manual's examples use CA12 or DA12 through an inverter, interleaving the CMMUs on
    4 KB boundaries. This is recommended as the most efficient choice, and the manual
    explains why 8K/16K or 1K/2K are worse (MC88200 §7.1.1, p. 7-5; §7.1.2, p. 7-5).
  - "The logical addresses are partitioned across the MC88200s by external hardware"
    (MC88200 §2.2.4, p. 2-10).
  - With a single CMMU on a P bus, PCS is grounded (MC88200 §7.1.1, p. 7-5; MC88100
    §8.1, p. 8-4).
  - **Inference:** each CMMU therefore sees only the logical addresses routed to it. Its
    PATC caches only those translations and its cache only those lines. ATC invalidations
    must still go to all of them (MC88200 §2.2.4, p. 2-10). Line, page and segment cache
    flushes take a *physical* address (MC88200 §3.7, p. 3-19). Software cannot easily
    tell which CMMU holds a given physical line, so the simplest safe approach is to send
    the command to every CMMU on the relevant P bus. The manual does not spell this out.

### 2.2 Registers and how software reaches them

**Location.**

- The registers occupy one 4 KB page in the top 1 MB of the *supervisor* address space,
  called "control memory" (MC88200 §1.6, p. 1-8; §6.2, p. 6-1).
- The base address is `FFFii000`, where `ii` is the 8-bit ID field of the CMMU's ID
  register (MC88200 §6.2, Fig. 6-1, p. 6-3).
- The low 7 bits of the ID are latched from pins (ST3–ST0, TM0, TR1–TR0) at reset; the
  top bit is reset to 0; software may rewrite all 8 bits later (MC88200 §6.2.1.1,
  pp. 6-4–6-5; §7.1.3, p. 7-5).
- Example IDs:

| Example | ID bases |
|---|---|
| MC88100 basic system | instruction CMMU `$FFF7E000`, data CMMU `$FFF7F000` (MC88100 §8.1.2, p. 8-4) |
| 8-CMMU example | `FFF7F000` down to `FFF78000` (MC88200 §7.1.3, Table 7-1, p. 7-6) |

**Access path.**

- Two hardwired BATC entries (8 and 9) map that top 1 MB identically: supervisor,
  local, cache-inhibited, writethrough, not write-protected, valid. They work even when
  TE = 0 (MC88200 §2.2.1, p. 2-6). Control-space accesses are therefore always cache
  inhibited (MC88200 §3.6, p. 3-18).
- A load or store from the processor to such an address is a "local" register access if
  it selects this CMMU on the P bus.
- If it targets a CMMU that was not chip-selected, the CMMU that was selected performs a
  "remote" register access over the M bus. The target matches M-bus A19–A12 against its
  ID (MC88200 §5.6.5–5.6.6, pp. 5-50, 5-55).
- **"Register accesses to a instruction CMMU go through a data CMMU and out onto the M
  bus; therefore, all instruction CMMU registers are accessed remotely"** (MC88200
  §5.6.6, p. 5-55).
- Any other M-bus master can also read or write any CMMU's registers. The manual
  recommends in-memory software semaphores to serialize multi-register command
  sequences (SAR, then SCR, then polling SSR) among masters (MC88200 §6.2, p. 6-4; §6.3,
  pp. 6-12–6-13).
- The P bus fault registers should be accessed only by the local processor (MC88200
  §6.2.2, p. 6-9).

**Register map** (MC88200 §6.2, Fig. 6-1, p. 6-3; Table 1-1, p. 1-9):

| Offset from base | Name | Access | Role |
|---|---|---|---|
| `$000` | IDR — ID register | R/W | bits 31–24 ID; 23–21 type (`101`b = MC88200, read-only); 20–16 version (MC88200 §6.2.1.1, pp. 6-4–6-5) |
| `$004` | SCR — system command | R/W | bits 5–0 command code: probe, PATC invalidate, cache flush (MC88200 §6.2.1.2, p. 6-5) |
| `$008` | SSR — system status | R/W | CE (15) snoop-copyback error; BE (14) M-bus error during flush/probe; probe results WT(9) SP(8) G(7) CI(6) M(4) U(3) WP(2) BH(1) V(0) (MC88200 §6.2.1.3, pp. 6-6–6-7) |
| `$00C` | SAR — system address | R/W | address for probe/PATC-invalidate/flush; set/word selector for the diagnostic ports; receives the physical address of an M-bus error during flush/probe (MC88200 §6.2.1.4, p. 6-7) |
| `$104` | SCTR — system control | R/W | PE (15) parity check enable; SE (14) snoop enable; PR (13) priority vs fairness arbitration (MC88200 §6.2.1.5, pp. 6-7–6-8) |
| `$108` | PFSR — P bus fault status | R/W | bits 18–16 fault code: 000 success, 011 bus error, 100 segment fault, 101 page fault, 110 supervisor violation, 111 write violation (MC88200 §6.2.2.1, p. 6-9) |
| `$10C` | PFAR — P bus fault address | R/W | physical address of the fault, or of the faulting descriptor for segment/page/supervisor faults; invalid for write violation (MC88200 §6.2.2.2, p. 6-10; §2.4.2, pp. 2-28–2-29) |
| `$200` | SAPR — supervisor area pointer | R/W | segment table base (31–12), WT(9), G(7), CI(6), TE(0) (MC88200 §6.2.1.6, pp. 6-8–6-9) |
| `$204` | UAPR — user area pointer | R/W | same format, user space |
| `$400`–`$41C` | BWP0–BWP7 — BATC write ports | write-only | LBA(31–19), PBA(18–6), S(5), WT(4), G(3), CI(2), WP(1), V(0) (MC88200 §6.2.3, pp. 6-10–6-11; §2.2.1, pp. 2-6–2-7) |
| `$800`–`$80C` | CDP0–CDP3 — cache data ports | R/W | one word column of the set selected by SAR bits 11–4, word by SAR bits 3–2 (MC88200 §6.2.4.1, p. 6-11) |
| `$840`–`$84C` | CTP0–CTP3 — cache tag ports | R/W | 20-bit physical tag of each line of the selected set (MC88200 §6.2.4.2, p. 6-11) |
| `$880` | CSSP — cache set status port | R/W | LRU bits L5–L0 (29–24), line-disable D3–D0 (23–20), VV3–VV0 state (19–12): 00 EU, 01 EM, 10 SU, 11 invalid (MC88200 §6.2.4.3, p. 6-12) |

Decoding notes:

- A5 is not decoded for the BWPs. A5–A4 are not decoded for the diagnostic ports
  (MC88200 Fig. 6-1, p. 6-3; §6.2, p. 6-4).
- The MC88200 manual counts "26 memory-mapped I/O registers" (MC88110 §8.10,
  Table 8-22, p. 8-74 [img]).
- BATC entries cannot be read back: the ports are write-only (MC88200 Table 1-1,
  p. 1-9).

**Reset state** (MC88200 Table 6-3, p. 6-4; Table 2-3, p. 2-34):

- SCR, SSR and PFSR are cleared. SCTR is 0: parity off, snoop off, fairness arbitration.
- SAPR and UAPR have CI = 1, G = 0, TE = 0 and the pointer invalid; WT = 0 (MC88200
  §7.6.1, p. 7-48).
- SAR, PFAR, the BATC write ports and all cache diagnostic ports are undefined.
- The software-accessible BATC entries are "marked invalid" at reset (MC88200 §2.2.1,
  p. 2-6).

**Not verified:** none of the reset tables says whether the *PATC* is invalidated at
reset. **Inference:** issue "invalidate all" for user and supervisor PATC before
enabling TE, to be safe.

### 2.3 Commands (SCR bits 5–0)

From MC88200 §6.2.1.2, p. 6-5, and the operational descriptions in §2.2.4 (p. 2-10),
§2.5 (pp. 2-29–2-30) and §3.7 (pp. 3-18–3-20):

| Code | Command | Address in SAR | Granularity `gg` |
|---|---|---|---|
| `11x0gg` | Invalidate **user** PATC entries | logical address (page/segment) | 01 page (one entry), 10 segment (all entries mapping that 4 MB segment), 11 all user entries |
| `11x1gg` | Invalidate **supervisor** PATC entries | logical address | same |
| `10x0xx` | Probe user address | logical address in; physical address out (in SAR) | — |
| `10x1xx` | Probe supervisor address | same | — |
| `0101gg` | Data cache invalidate | physical address (line/page/segment) | 00 line, 01 page, 10 segment, 11 all |
| `0110gg` | Data cache copyback to memory | physical address | same |
| `0111gg` | Data cache copyback and invalidate | physical address | same |
| `0100xx`, `00xxxx` | No operation | — | — |

Notes:

- **PATC invalidate granularity.** §6.2.1.2 lists `gg` generically (00 line … 11 all),
  but the PATC procedure in §2.2.4 lists only 01, 10 and 11 (MC88200 §2.2.4, p. 2-10).
  **Inference:** "line" has no meaning for the PATC.
- **The BATC has no invalidate command.** Software rewrites a BWP with V = 0 (MC88200
  §2.2.1, pp. 2-6–2-8).
- **Probe.** A probe searches BATC and PATC and, on a miss, *performs a table search*. It
  creates a PATC entry, sets the U bit (a probe counts as a use), and returns status in
  SSR and the physical address in SAR. An invalid descriptor updates PFSR/PFAR. An M-bus
  error sets SSR.BE and leaves the error address in SAR; it is not signalled as a fault
  (MC88200 §2.5–2.5.2, pp. 2-29–2-32; §2.3.1.3, p. 2-16).
- **Cache flushes.**
  - Line, page and segment flushes compare the *physical* address tags. A segment flush
    compares the top 10 tag bits, a page flush all 20, and a line flush checks only the
    selected set (MC88200 §3.7, pp. 3-19–3-20).
  - **Manual inconsistency:** the page-flush step says "bits 31-22 of the system address
    register specify the page address" but then compares all 20 tag bits. Bits 31-12 is
    presumably meant (MC88200 §3.7 step 5, p. 3-20).
  - Step 2 of the same list says the command goes to "SCTR"; it is the SCR (compare
    MC88200 §3.7, p. 3-18 and §6.2.1.2, p. 6-5).
- **While a flush runs,** the CMMU's registers cannot be read:
  - the local processor gets P-bus waits; other M-bus masters get retries;
  - the cache is not accessible to the processor;
  - snooping continues.

  Completion and success are checked by reading SSR.BE afterwards (MC88200 §3.7,
  pp. 3-19–3-20). Timing is in MC88200 Tables 3-2 (p. 3-19) and 6-1 (p. 6-1). For
  example, invalidate-all is about 256–260 clocks; copyback adds one burst per dirty
  line.
- **PATC invalidation takes two clocks** (MC88200 §2.2.4, p. 2-10).

### 2.4 Descriptor and register bits that affect caching and coherency

**Where the bits live.** WT, G and CI appear in:

- the area descriptors (SAPR/UAPR);
- segment descriptors;
- page descriptors;
- BATC entries.

**How they are combined.**

- For a PATC entry, WT, G and CI are the **logical OR** of the area, segment and page
  bits. WP is the OR of segment and page. V is the AND of TE, segment V and page V
  (MC88200 §2.2.3, p. 2-9; §2.3.1, p. 2-12).
- With TE = 0, the area pointer's WT/G/CI still apply to the untranslated (identity)
  accesses (MC88200 §2.1.2, p. 2-4; §2.3.1.1, pp. 2-13–2-14).
- BATC hits take precedence over PATC hits (MC88200 §2.1.1, p. 2-2).

**What each bit means.**

- **CI** affects only this MC88200's cache, but is echoed on M-bus C4 for external
  caches (MC88200 §2.2.1, p. 2-6; §3.6, p. 3-18).
  - **A cache-inhibited access that hits a cached line *invalidates it without copyback*,
    even if the line is exclusive-modified** (MC88200 §3.6, p. 3-18; §3.4, p. 3-6).
  - Locked (`xmem`) accesses are the exception: they do copy back a modified line before
    invalidating it (MC88200 §3.4.3, p. 3-12).
- **G (global)** is driven on M-bus C5. Other snoop-enabled CMMUs snoop only
  transactions with G asserted (MC88200 §2.2.1, p. 2-5; §3.8, p. 3-21).
- **WT** selects writethrough instead of copyback.
  - Copyback with G = 0 is purely write-back.
  - Copyback with G = 1 uses *write-once*: the first write hit to a shared line is
    written through and the line becomes exclusive-unmodified; later writes stay in the
    cache (MC88200 §3.2–3.2.2, pp. 3-2–3-4; §3.4.2.2, pp. 3-9, 3-12).
- **Rule.** "It is not recommended that data at the same physical address be mapped as
  global by certain CMMUs and as local by others, or mapped locally by more than one
  CMMU. Cache coherency is not maintained" (MC88200 §3.8, p. 3-21).
- **Descriptors are never cached.** Table searches bypass the data cache, though C4 is
  not asserted, so external caches may hold descriptors (MC88200 §3.6, p. 3-18).

**Descriptor formats** (bit positions checked against the page images for the page
descriptor [img]):

| Descriptor | Bit layout | Source |
|---|---|---|
| Area | STBA 31–12, WT 9, G 7, CI 6, TE 0 | MC88200 §2.3.1.1, p. 2-13 |
| Segment | PTBA 31–12, WT 9, SP 8, G 7, CI 6, WP 2, V 0 | MC88200 §2.3.1.2, p. 2-14 |
| Page | PFA 31–12, WT 9, SP 8, G 7, CI 6, M 4, U 3, WP 2, V 0; bits 11, 10, 5 and 1 reserved | MC88200 §2.3.1.3, p. 2-16 |

The two-level tree:

- 1024 segment descriptors per area; each segment covers 4 MB.
- 1024 page descriptors per page table; pages are 4 KB.
- Logical address bits 31–22 index the segment table; bits 21–12 index the page table
  (MC88200 §1.3.1, p. 1-5; Fig. 2-2, p. 2-11; §2.3.3, p. 2-18).

### 2.5 Faults as seen by the MC88100

**Fault reporting.**

- The CMMU reports a fault on the P-bus reply lines. It records the cause in PFSR and the
  physical address in PFAR (MC88200 §2.4.1, pp. 2-27–2-28).
- The MC88100 itself does **not** store the cause. "The MC88200 CMMU includes a local
  status register, which the exception handler must read to determine the cause"
  (MC88100 §6.7.1, p. 6-20; §6.7.3, p. 6-22).
- So the data-access handler must read PFSR/PFAR from the data CMMU(s) by memory-mapped
  loads. The instruction-access handler must read those of the instruction CMMU, which
  is a remote access through a data CMMU (MC88200 §5.6.6, p. 5-55).

**Pipeline state saved by the MC88100.**

- The data unit pipeline state is saved in DMT0–DMT2, DMD0–DMD2 and DMA0–DMA2 (cr8–cr16).
  DMAx holds the *logical* address (MC88100 §6.7.3.1, Table 6-4, p. 6-23; p. 6-25).
- Data access exceptions are imprecise. On `rte` the handler must replay the pending
  accesses itself (MC88100 §6.7.3, p. 6-22).
- Vectors: instruction access $10, data access $18 (MC88100 §6.7.1, p. 6-20; §6.7.3,
  p. 6-22).

**Fault-handling cautions.**

- Because a pipelined access may follow a faulting one, the CMMU ignores the P-bus
  transaction after a fault (MC88200 §2.4.1 step 5, p. 2-28).
- **M-bit hazard.** If the table search that sets M after a PATC write hit ends in a bus
  error, the descriptor's M may stay clear. "Bus error exception processing should
  invalidate the PATC entry that caused the error" (MC88200 §2.4.1, p. 2-28; §2.4.2.5,
  p. 2-29).

### 2.6 What software must do, by situation

**At reset / initialization** (MC88200 §7.6, pp. 7-47–7-50; §3.11, p. 3-33):

1. For every CMMU, invalidate every set:
   - write the set number to SAR bits 11–4;
   - write `$3F0FF000` to CSSP. This sets all lines invalid, the LRU order to 0, 1, 2, 3,
     and clears all disable bits.

   "All CMMUs in the system must be initialized in this manner before caching is
   enabled." The manual gives an assembly loop (MC88200 §7.6.1, p. 7-49).
2. Program SCTR: parity, snoop enable and arbitration.
3. If translation is wanted:
   - build segment and page tables, marking unused descriptors invalid;
   - load SAPR/UAPR with the table base and TE = 1;
   - clear CI to enable caching (MC88200 §7.6 steps 3–4, p. 7-48; §7.6.2, pp. 7-49–7-50).

   **Manual wording issue:** step 4 says "The TE bit … must be set … to enable
   *caching*". TE enables translation; CI = 0 enables caching (compare MC88200
   §6.2.1.6, p. 6-9).
4. Load the BATC write ports as needed. Never load two valid BATC entries with the same
   LBA (MC88200 §2.2.1, p. 2-6).
5. Optionally, run cache diagnostics through CDP/CTP/CSSP and disable faulty lines
   (MC88200 §7.5, pp. 7-45–7-46).
   - On an instruction CMMU, LRU bits can change under the diagnostic as instruction
     fetches hit it (MC88200 §7.5.1, p. 7-45).
   - An SRAMMODE pin mode also allows raw RAM testing (MC88200 §7.5.2, p. 7-46).

**On a page-table change** (unmap, remap, protection change, context switch with a new
UAPR):

- Issue the SCR PATC invalidate command (page, segment, or all user/supervisor) **on
  every CMMU on the affected P bus(es)** (MC88200 §2.2.4, pp. 2-9–2-10).
- **Inference:** that means both the instruction and the data CMMUs for the address
  space concerned, because each keeps its own PATC.
- The cache itself is physically tagged and needs no flush merely because a *mapping*
  changes (MC88200 §3.1, p. 3-1).
- **Inference:** when a physical page frame is being reclaimed or reused, software must
  first copy back (and usually invalidate) its lines. The page-granularity copyback and
  invalidate command exists for this. Probes are described as "useful to see if a local
  (exclusive) page has been modified so that any cached data may be written back to
  memory when a task terminates" (MC88200 §2.5, p. 2-29).
- BATC changes are made by rewriting the BWP.

**For DMA / other bus masters:**

- If the device's M-bus transactions are marked global and the CMMUs have SE = 1 and map
  the buffer G = 1, coherency is automatic. The snooper copies back modified lines
  (retry, then copyback) and invalidates on intent-to-modify (MC88200 §3.5–3.5.2,
  pp. 3-14–3-15; §5.6.8, p. 5-63). The manual mentions DMA devices among the masters
  that share the M bus (MC88200 §7.1, p. 7-1).
- **Inference:** if the device does not assert global, or the buffer is mapped local,
  software must flush:
  - copy back before a device reads memory;
  - invalidate before the CPU reads what a device wrote.

  Alternatively, map the buffer CI. The manual describes the commands but does not
  prescribe a DMA procedure.

**For code modification** (loaders, breakpoints, trampolines):

- The instruction CMMU and data CMMU are separate caches on separate P buses that share
  only the M bus. Instruction-CMMU registers are reached remotely (MC88200 §5.6.6,
  p. 5-55).
- The manual has no explicit section on instruction/data coherency. **Not verified:** no
  statement found.
- **Inference from the snooping rules:**
  - An instruction CMMU with SE = 1 snoops global M-bus writes like any CMMU (MC88200
    §5.6.8, p. 5-63).
  - But a store through a data CMMU in local copyback mode never reaches the M bus until
    the line is evicted or flushed (MC88200 §3.4.2.2, p. 3-12).
  - Even global copyback data produces only the first write-once; later writes to an
    exclusive line stay in the cache (MC88200 §3.4.2.2, p. 3-12).
  - So the safe sequence is: copy back the modified lines in the data CMMU(s) (SCR
    `0110gg`, physical address), then invalidate the corresponding lines or page in the
    instruction CMMU(s) (SCR `0101gg`, issued remotely).
  - Mapping code pages writethrough plus global with snooping on the instruction CMMU
    would also work. **Inference, not stated.**

**Multiprocessor rules:**

- Shared data needs G = 1 in the mappings and SE = 1 in every CMMU (MC88200 §3.2.1,
  p. 3-4).
- Use `xmem` for semaphores. Locked transactions are cache inhibited, copy back a
  modified hit first, and assert lock on the M bus (MC88200 §3.4.3, p. 3-12; MC88100
  §5.5, p. 5-21; MC88100 `xmem`, §3.4, p. 3-92).
- `ld.d`/`st.d` do not lock the P bus (MC88100 `ld`/`st` in §3.4).
- Coherency is kept for the data/instruction caches only; ATCs are not snooped.
  **Inference:** nothing in the manual says ATCs are snooped. Hence the explicit
  "Data Cache and ATCs Flushable by Any Processor or Input/Output Device" feature: any
  M-bus master can write another node's SCR (MC88200 §1.1, p. 1-2; §6.2, p. 6-4).
  TLB shootdown is therefore done by remote SCR writes, guarded by semaphores (MC88200
  §6.3, p. 6-12).

---

## 3. MC88110 vs MC88100 + MC88200, for software

### 3.1 Comparison table

| Topic | MC88100 + MC88200(s) | MC88110 |
|---|---|---|
| Caches | 16 KB per CMMU, 4-way, 256 sets × 16-byte lines, physical tags, LRU; instruction or data depending on P bus; size scales with number of CMMUs (MC88200 §3.1, p. 3-1; §3.3, p. 3-4; §7.1, p. 7-1) | On-chip 8 KB I + 8 KB D, 2-way, 128 sets × 32-byte lines, physical tags, pseudorandom replacement (MC88110 §6, p. 6-1; §6.1–6.1.2, pp. 6-1–6-3). Plus a 32-entry, *logically* addressed Target Instruction Cache that "must be invalidated on a context switch" (MC88110 §6.1.3, p. 6-4) |
| D-cache states | I / SU / EU / EM (MC88200 §3.8, p. 3-20) | Same four states (MC88110 §11.3.1, p. 11-18) |
| Write policies | Copyback (write-once if global), writethrough, CI; per area/segment/page/block (MC88200 §3.2, pp. 3-2–3-4) | Write-back, write-through, CI per page/block. Plus per-store `st.wt` store-through and a DCTL.FWT force-write-through bit (MC88110 §6.4–6.4.2, pp. 6-10–6-11; §6.9.2.5, p. 6-41). Write-back is default at reset (MC88110 §6.4, p. 6-10) |
| CI hit on modified line | Invalidated **without** copyback (MC88200 §3.6, p. 3-18) | Copied back **then** invalidated (MC88110 §6.4.3, p. 6-12) |
| xmem | Locked, cache inhibited, copies back a modified hit (MC88200 §3.4.3, p. 3-12) | Locked, cache inhibited, copies back a modified hit. Order selectable (load-then-store or store-then-load) by DCTL.XMEM (MC88110 §6.8.5, p. 6-31; §6.9.2.5, p. 6-40) |
| How software controls cache/MMU | Memory-mapped registers at `FFFii000` + offset in supervisor control space, via ordinary `ld`/`st`; each CMMU separately; I-CMMU only remotely (MC88200 §6.2, pp. 6-1–6-3; §5.6.6, p. 5-55) | Privileged on-chip control registers via `ldcr`/`stcr` only; "not by the xcr instruction" (MC88110 §6.9.2, p. 6-35; §8.9, p. 8-56). IMMU/I-cache cr25–cr36, DMMU/D-cache cr40–cr51 (MC88110 Tables 8-3/8-4, pp. 8-10–8-11) |
| Command register | SCR (6-bit code) + SAR + polling SSR (MC88200 §6.2.1.2–4, pp. 6-5–6-7) | ICMD / DCMD (4-bit code) + ISAR / DSAR (MC88110 §6.9.2.1, §6.9.2.4, pp. 6-35, 6-39 [img]). The `stcr` serializes the machine (MC88110 §6.9.3, p. 6-43) |
| Cache command granularity | Invalidate / copyback / copyback+invalidate × line / page / segment / all (MC88200 §3.7, p. 3-18) | D-cache: invalidate all, invalidate line, flush (copyback) line / page / all, flush+invalidate line / page / all. **No invalidate-page, no segment granularity** (MC88110 Table 6-3, p. 6-39 [img]). I-cache: invalidate all (with TIC), invalidate line, invalidate TIC only (MC88110 Table 6-1, p. 6-36) |
| Cache enable | Per area pointer CI bit (reset CI = 1) (MC88200 §7.6.1, p. 7-48) | ICTL.CEN / DCTL.CEN, disabled at reset (MC88110 §6.9.2.2, p. 6-38; §6.9.2.5, p. 6-42), plus CI bits in area pointers/descriptors |
| Cache init after reset | Mandatory: write CSSP for each of 256 sets on every CMMU (MC88200 §3.11, p. 3-33) | Invalidate command(s) via ICMD/DCMD (MC88110 §6.9.3, p. 6-43). **Not verified:** whether reset itself invalidates the on-chip caches; not searched exhaustively |
| Diagnostics | CDP/CTP/CSSP ports, line disable bits, SRAMMODE (MC88200 §3.9, p. 3-30; §7.5, pp. 7-45–7-46) | None described in §6.9. Cache *freezing* of bank 0 and/or 1 via FRZ0/FRZ1 in ICTL/DCTL (MC88110 §6.9.5, pp. 6-44–6-45) |
| User-mode cache control | None (all registers are supervisor control space) | Touch load (`ld.b r0,…`), flush load (`ld r0,…`), allocate load (`ld.h r0,…`), store-through (`st.wt`) (MC88110 §6.9.1–6.9.1.4, pp. 6-31–6-35) |
| Snoop enable | SCTR.SE (MC88200 §6.2.1.5, p. 6-8) | DCTL.SEN, disabled at reset (MC88110 §6.9.2.5, p. 6-42; §11.3.3, p. 11-21) |
| Snooping scope | Any snoop-enabled CMMU, instruction or data, snoops global M-bus transactions (MC88200 §5.6.8, p. 5-63) | Only the **data** cache snoops. "No hardware support is provided to maintain coherency between multiple instruction caches or between the instruction cache and main memory" (MC88110 §6.2, p. 6-4). "The MC88110 does not support instruction cache coherence with data accesses" (MC88110 §8, p. 8-1) |
| MMUs | Per CMMU: PATC 56 entries, BATC 10 (8 software + 2 hardwired control space), 512 KB blocks (MC88200 §2.2, pp. 2-4–2-5) | Separate IMMU and DMMU, each PATC 32 + BATC 8; block size 512 KB–64 MB, one size per MMU via M6–M0 in ICTL/DCTL (MC88110 §8, p. 8-1; §8.3.5.1, p. 8-19) |
| ATC replacement | PATC FIFO (MC88200 §2.2.3, p. 2-9) | PATC FIFO on hardware load (MC88110 §8.1.6, p. 8-8) |
| Table search | Hardware only (MC88110 Table 8-22, p. 8-74 [img]) | Hardware (HTEN) **or** software: ATC-miss exceptions, with software loading PATC entries through IIR/DIR + IPPU/IPPL / DPPU/DPPL (MC88110 §8.1.4, p. 8-5; §8.4.4–8.4.4.2, pp. 8-25–8-26) |
| ATC readability | BATC write-only; PATC not readable | BATC and PATC entries readable and writable through index + port registers (MC88110 §8.3.5.2–3, p. 8-20; §8.4.4.2–3, p. 8-26) |
| Translation modes | TE per area pointer; identity when TE = 0; BATC always consulted | MEN per MMU; identity / block-exclusive / page-exclusive / combined. **A BATC miss in block-exclusive mode is an identity translation, not a fault** (MC88110 §8.1.5, p. 8-6; Table 8-5, p. 8-12) |
| Area descriptors | 2 (SAPR, UAPR); apply to BATC translations too | 4 (ISAP, IUAP, DSAP, DUAP); "Area descriptors have no effect on block address translations" (MC88110 §8.5.2.1, p. 8-31; Table 8-22, p. 8-74 [img]) |
| Descriptor formats | Area / segment / page as in §2.4 | Same bit positions for WT 9, SP 8, G 7, CI 6, M 4, U 3, WP 2. Adds U1/U0 user attributes at bits 11–10 (area, page, BATC). Page bits 1–0 become DT: 00 invalid, 01 valid, 10/11 indirection (MC88110 §8.5.2.1–8.5.2.4, pp. 8-31–8-37 [img]) |
| U / M bits | Set by hardware (MC88200 §2.3.1.3, pp. 2-15–2-16) | "Not maintained automatically by MC88110 MMU hardware". Software scheme via U/V and M/WP encodings and faults (MC88110 §8.5.4.1–8.5.4.2, pp. 8-44–8-45; Table 8-22, p. 8-74 [img]) |
| PATC invalidate | Page / segment / all, by SCR (MC88200 §2.2.4, p. 2-10) | All-user or all-supervisor by ICMD/DCMD. A single entry by probe, then rewriting that entry with V = 0 through the port (MC88110 §8.4.4.4, p. 8-27). No segment granularity |
| Probe | Searches ATCs **and** walks tables; returns physical address and status (MC88200 §2.5, p. 2-29) | Searches on-chip ATCs only, never table-searches; returns BH/PH and entry indices (MC88110 §8.8, pp. 8-53–8-55; Table 8-22, p. 8-74 [img]) |
| WT on the bus | "Write-through on-chip only" | "Write-through broadcast onto external bus" (MC88110 Table 8-22, p. 8-74 [img]; §8.3.3, p. 8-17) |
| Data breakpoints | None | 2 data breakpoint registers (MC88110 §8.6, p. 8-47 ff.; Table 8-22) |
| Fault status | PFSR (code) + PFAR (physical address), memory-mapped in the CMMU; logical address and pipeline from the 88100's DMTx/DMDx/DMAx (cr8–cr16); imprecise, handler replays accesses (MC88200 §6.2.2, p. 6-9; MC88100 §6.7.3, pp. 6-22–6-25) | DSR/DLAR/DPAR (cr49–cr51) and ISR/ILAR/IPAR (cr34–cr36), on-chip; precise exception model (MC88110 §7, p. 7-1; §8.7, Table 8-14, p. 8-52; §8.9.2.10–12, pp. 8-71–8-73) |
| Fault kinds | Bus error, segment, page, supervisor, write (PFSR codes) (MC88200 §6.2.2.1, p. 6-9) | TBE, SI, PI, SP, WE, BPE, CP (copyback error), WA (write-allocate error), BE, as separate DSR bits; plus PATC-miss exceptions in software-search mode (MC88110 Tables 8-2, 8-14, pp. 8-9, 8-52) |

### 3.2 Explanations and porting notes

**1. Register access method.**

- On the MC88100/MC88200, the OS reaches the MMU and cache through supervisor-space loads
  and stores to `FFFii000 + offset`. Each CMMU has its own ID and base address. The
  instruction CMMUs are reached only remotely through a data CMMU (MC88200 §6.2, p. 6-3;
  §5.6.6, p. 5-55).
- On the MC88110, the same functions are privileged control registers accessed with
  `ldcr`/`stcr`. `xcr` is not allowed on them (MC88110 §8.9, p. 8-56).
- There is exactly one instruction MMU/cache and one data MMU/cache, so the "loop over all
  CMMUs" and "partition by PCS address bit" logic disappears.
- **Inference:** the multi-master semaphore protocol around SAR/SCR/SSR (MC88200 §6.3,
  p. 6-12) also disappears. Another processor cannot write this processor's control
  registers. Cross-processor ATC shootdown therefore needs an interprocessor interrupt
  instead of remote register writes. **Not verified:** the MC88110 manual's
  multiprocessor recommendations were not searched.

**2. Commands.**

- The 6-bit SCR codes become 4-bit ICMD/DCMD codes.
- Semantics differ: no segment granularity, no "invalidate data page", PATC invalidation
  only "all user" or "all supervisor" (MC88110 Table 6-3, p. 6-39 [img]; §8.4.4.4,
  p. 8-27).
- The MC88110 has a TIC (logically tagged), which must be invalidated on a context switch
  (MC88110 §6.1.3, p. 6-4).
- **Manual inconsistency (MC88110):** codes 1010/1011 are "Invalidate All
  Supervisor/User **ATC** Descriptors" in Table 6-1/6-3 (pp. 6-36, 6-39), but
  "Invalidate All Supervisor/User **PATC** Entries" in Table 8-16 (p. 8-57). BATC entries
  are said to be invalidated only by writing V = 0 (MC88110 §8.3.5.4, p. 8-20).
- Also, "Reading the ICMD will return all zeros" (§6.9.2.1, p. 6-35) versus "always
  returns all ones" (§8.9.1.1, p. 8-56).

**3. Cache initialization.** The MC88200 needs the 256-set CSSP loop on every CMMU. On the
MC88110:

- the caches are disabled at reset;
- the DMMU and IMMU are disabled at reset;
- snooping is disabled at reset (MC88110 §6.9.2.2, pp. 6-37–6-38; §6.9.2.5,
  pp. 6-41–6-42);
- the BATC and PATC contents are *undefined* and must be initialized before MEN is set
  (MC88110 §8.3.5, p. 8-19; §8.4.4, p. 8-25).

**4. Descriptor formats.**

- The MC88110 hardware table search uses the same two-level 10/10/12 split with 1024-entry
  segment and page tables (MC88110 §8.5.1, p. 8-27).
- WT, SP, G, CI, M, U and WP sit at the same bit positions as on the MC88200
  (compare MC88200 p. 2-16 and MC88110 p. 8-35, both [img]).
- Differences:
  - U1/U0 at bits 11–10; reserved, written as 0, on the MC88200.
  - A 2-bit DT field at bits 1–0 instead of V at bit 0 with bit 1 reserved.
- **Inference:** an MC88200-format valid page descriptor (bit 1 = 0, bit 0 = 1) reads as
  DT = 01, "valid page descriptor", on the MC88110. An invalid one (bit 0 = 0) reads as
  DT = 00. So existing tables are structurally reusable. The behavioral differences are:
  - the M/U bits are no longer written by hardware;
  - there are four area pointers (separate I and D) instead of two;
  - area descriptor bits do not apply to BATC hits.

**5. Used/modified bits.**

- MC88200 software can rely on hardware setting U and M in memory (MC88200 §2.3.1.3,
  p. 2-15).
- MC88110 software must emulate them with faults: U = 1/V = 0 encoding, and M = 0/WP = 0
  meaning "writeable but trap on first write". "When the page descriptor is loaded into
  the PATC, the WP bit in the PATC is automatically set by the DMMU" in that case
  (MC88110 §8.5.4.1–8.5.4.2, pp. 8-44–8-45).
- The manual advises `xmem` for these descriptor updates in multiprocessors (MC88110
  §8.5.4, p. 8-44).
- The DSR.WE bit is set on a "write access … to write-protected page or a page whose
  modified bit is clear" (MC88110 §8.9.2.10, p. 8-71).

**6. Table search.**

- Hardware on both chips.
- The MC88110 can trap instead (software table search), via ICTL/DCTL.
- **Manual inconsistency (MC88110):** the control bit is called STEN, "software table
  search enable", 1 = software (§6.9.2.2, p. 6-38; §6.9.2.5, p. 6-42; §7.5.8, p. 7-23).
  But §8.4.4.1 and §8.5.3 call it HTEN, with HTEN = 0 meaning software (pp. 8-25, 8-38).
  Polarity should be checked against the register figure.
- **Manual inconsistency (MC88110), vectors:**
  - Table 7-1 (p. 7-4) gives instruction access $10, data access $18, data MMU read miss
    $60, data MMU write miss $68, instruction MMU ATC miss $70.
  - Table 8-1 (p. 8-8 [img]) gives $10 read DMMU PATC miss, $18 write DMMU PATC miss,
    $60 IMMU PATC miss, $68 instruction access, $70 data access.
  - §7.5.3.2 agrees with Table 7-1 (data access at $18, p. 7-17).
  - **Inference:** Table 7-1 is likely right, being consistent with the MC88100's $10/$18,
    but this is unresolved.

**7. Coherency.**

- **Data side:** both use a snooping, write-invalidate protocol keyed on the global
  attribute. The four states are the same. Retry plus snoop copyback (MC88200 §3.5,
  p. 3-14) becomes ARTRY/SSTAT on the MC88110 (MC88110 §11.3.3, pp. 11-21–11-23).
  - The MC88110 also invalidates without copyback on a snooped *global burst write*,
    which it treats as DMA (MC88110 §11.3.3.2, p. 11-23).
- **Instruction side:** the MC88110 is explicitly non-coherent.
  - Software must invalidate the I-cache (and TIC) after writing code, after page
    replacement, and so on (MC88110 §6.1.2, p. 6-3; §6.2, p. 6-4).
  - **Inference:** a correct port of MC88200-era code-modification sequences maps
    directly. Flush the data cache line or page (DCMD), then invalidate the instruction
    cache line or all (ICMD).
  - What is lost is the *option* of relying on a snooping instruction CMMU.
- **Write-through:** on the MC88200 the WT bit only affects that CMMU. On the MC88110 it
  is also driven on the external WT pin for secondary caches (MC88110 Table 8-22, p. 8-74
  [img]).

**8. Exceptions on MMU faults.**

- **MC88100 + MC88200.** The data access exception is imprecise.
  - The handler reads PFSR/PFAR from the CMMU(s) by memory-mapped loads, and
    DMT/DMD/DMA0–2 from cr8–cr16. It then replays up to three pipelined accesses in
    software before `rte` (MC88100 §6.7.3, pp. 6-22–6-25).
  - With several data CMMUs, **Inference:** the handler must find which CMMU faulted,
    for example from the logical address in DMA0 and the PCS decode, or by checking each
    PFSR.
- **MC88110.** The exception model is precise (MC88110 §7, p. 7-1).
  - The cause is in DSR bits, the logical address in DLAR, and the physical address
    (descriptor address for table-search faults) in DPAR (MC88110 Table 8-14, p. 8-52).
  - Instruction-side equivalents are ISR/ILAR/IPAR.
  - Copyback and write-allocate bus errors are reported as distinct causes (CP, WA)
    (MC88110 §8.7.1–8.7.2, p. 8-53).

---

## 4. Citations

MC88200 = MC88200 CMMU User's Manual, 2nd ed., 1990. PDF page numbers refer to
`MC88200_Cache_Memory_Management_Unit_Users_Manual_2ed_1990.pdf`.

| Manual | § | Printed page | PDF page | Used for |
|---|---|---|---|---|
| MC88200 | 1.1 | 1-1, 1-2 | 18, 19 | PATC 56 / BATC 10 entries; 16 KB 4-way; flushable by any processor or I/O device |
| MC88200 | 1.2 | 1-3 | 20 | multiple CMMUs per processor |
| MC88200 | 1.3.1 | 1-4, 1-5 | 21, 22 | hardware table search; 4 MB segments, 4 KB pages |
| MC88200 | 1.4 | 1-6, 1-7 | 23, 24 | cache organization |
| MC88200 | 1.6, Table 1-1 | 1-8, 1-9 | 25, 26 | registers in top 1 MB of supervisor space; register list |
| MC88200 | 2.1.1 | 2-2 | 29 | BATC precedence; flow of translation |
| MC88200 | 2.1.2 | 2-4 | 31 | unmapped translation; area bits still apply |
| MC88200 | 2.2 | 2-4, 2-5 | 31, 32 | 8 + 2 BATC entries; PATC maintained by MMU |
| MC88200 | 2.2.1 | 2-5–2-8 | 32–35 | BATC format; hardwired entries; invalid at reset; no duplicate LBA |
| MC88200 | 2.2.3 | 2-9 | 36 | PATC load (OR of bits), FIFO |
| MC88200 | 2.2.4 | 2-9, 2-10 | 36, 37 | PATC invalidation procedure; all CMMUs; external partition |
| MC88200 | 2.3.1–2.3.1.3 [img p. 2-16] | 2-12–2-17 | 39–44 | descriptor formats; U/M set by hardware |
| MC88200 | 2.3.3 | 2-17–2-19 | 44–46 | table search algorithm |
| MC88200 | 2.4.1, 2.4.2 | 2-27–2-29 | 54–56 | fault processing; PFAR contents; M-bit hazard |
| MC88200 | 2.5–2.5.2 | 2-29–2-32 | 56–59 | probe |
| MC88200 | 2.7, Table 2-3 | 2-33, 2-34 | 60, 61 | reset effects |
| MC88200 | 3 (intro), 3.1 | 3-1, 3-2 | 62, 63 | cache organization |
| MC88200 | 3.2–3.2.3 | 3-2–3-4 | 63–65 | update policies |
| MC88200 | 3.3 | 3-4, 3-5 | 65, 66 | LRU |
| MC88200 | 3.4, 3.4.1 | 3-5–3-7 | 66–68 | cache access; CI hit invalidates |
| MC88200 | 3.4.2.2 | 3-9, 3-12 | 70, 73 | write hit cases; write-once |
| MC88200 | 3.4.3 | 3-12 | 73 | xmem behavior |
| MC88200 | 3.5–3.5.2 | 3-14, 3-15 | 75, 76 | snooping |
| MC88200 | 3.6 | 3-18 | 79 | cache avoidance |
| MC88200 | 3.7 | 3-18–3-20 | 79–81 | flush commands and procedure |
| MC88200 | 3.8 | 3-20, 3-21 | 81, 82 | states; global vs local rule |
| MC88200 | 3.9 | 3-30–3-32 | 91–93 | diagnostic ports |
| MC88200 | 3.11 | 3-33 | 94 | cache not initialized at reset; CSSP init |
| MC88200 | 5.2.1 | 5-7 | 112 | fault reply → MC88100 exceptions |
| MC88200 | 5.3 | 5-11 | 116 | SE controls snooping |
| MC88200 | 5.6.5, 5.6.6 | 5-50, 5-55 | 155, 160 | local/remote register access; I-CMMU only remote |
| MC88200 | 5.6.8 | 5-63 | 168 | snoop behavior, all snoop-enabled CMMUs |
| MC88200 | 6.1, Table 6-1 | 6-1 | 186 | flush timing |
| MC88200 | 6.2, Fig. 6-1, Table 6-3 | 6-1–6-4 | 186–189 | register map; reset states |
| MC88200 | 6.2.1.1–6.2.1.6 | 6-4–6-9 | 189–194 | IDR, SCR, SSR, SAR, SCTR, SAPR/UAPR |
| MC88200 | 6.2.2 | 6-9, 6-10 | 194, 195 | PFSR, PFAR |
| MC88200 | 6.2.3 | 6-10, 6-11 | 195, 196 | BWP |
| MC88200 | 6.2.4 | 6-11, 6-12 | 196, 197 | CDP/CTP/CSSP |
| MC88200 | 6.3 | 6-12, 6-13 | 197, 198 | semaphores |
| MC88200 | 7.1 | 7-1–7-3 | 200–202 | 2–8 CMMUs; DMA; M-bus loading |
| MC88200 | 7.1.1–7.1.3, Table 7-1 | 7-4–7-6 | 203–205 | PCS on A12; ID init and bases |
| MC88200 | 7.5 | 7-45, 7-46 | 244, 245 | cache diagnostics |
| MC88200 | 7.6–7.6.2 | 7-47–7-50 | 246–249 | software initialization, code |
| MC88100 | 3.4 (`xmem`) | 3-92 | 92 (part 06) | xmem lock and CMMU side effects |
| MC88100 | 5.5 | 5-21 | 188 | up to 4 + 4 CMMUs |
| MC88100 | 6.7, 6.7.1 | 6-19, 6-20 | 208, 209 | memory access exceptions; status in CMMU |
| MC88100 | 6.7.3, 6.7.3.1, Table 6-4 | 6-22–6-25 | 211–214 | DMTx/DMDx/DMAx cr8–cr16 |
| MC88100 | 8.1, 8.1.2 | 8-1–8-4 | 276–279 | basic system; ID bases `$FFF7E000`/`$FFF7F000` |
| MC88110 | 6 (intro), 6.1–6.1.3 | 6-1–6-4 | 160–163 | caches, TIC |
| MC88110 | 6.2 | 6-4, 6-5 | 163, 164 | I-cache not coherent; global/local |
| MC88110 | 6.4–6.4.3 | 6-10–6-12 | 169–171 | update policies; CI hit copyback |
| MC88110 | 6.8.5, 6.9, 6.9.1–6.9.1.4 | 6-31–6-35 | 190–194 | xmem; user-mode cache control |
| MC88110 | 6.9.2–6.9.2.6, Tables 6-1, 6-3 [img] | 6-35–6-42 | 194–201 | ICMD/ICTL/ISAR/DCMD/DCTL/DSAR |
| MC88110 | 6.9.3–6.9.5 | 6-43–6-45 | 202–204 | invalidate, flush, freezing |
| MC88110 | 7 (intro) | 7-1 | 206 | precise exceptions |
| MC88110 | 7.2, Table 7-1 | 7-4 | 209 | exception vectors |
| MC88110 | 7.5.3.2 | 7-17 | 222 | data access exception |
| MC88110 | 7.5.8 | 7-23 | 228 | ATC miss exception, STEN |
| MC88110 | 8 (intro) | 8-1 | 230 | MMU summary; no I-cache coherence with data |
| MC88110 | 8.1.4–8.1.8, Tables 8-1 [img], 8-2, 8-3, 8-4 | 8-5–8-11 | 234–240 | table search options; modes; exceptions; register numbers |
| MC88110 | 8.2, Table 8-5 | 8-12 | 241 | translation mode selection |
| MC88110 | 8.3.3–8.3.5.4 [img p. 8-16] | 8-15–8-20 | 244–249 | BATC format and maintenance |
| MC88110 | 8.4.3–8.4.4.4 | 8-23–8-27 | 252–256 | PATC format; software maintenance; invalidation |
| MC88110 | 8.5.1–8.5.2.4 [img pp. 8-31, 8-33, 8-35] | 8-27–8-37 | 256–266 | table structure; descriptor formats |
| MC88110 | 8.5.3, 8.5.3.1 | 8-38 | 267 | hardware search; HTEN naming |
| MC88110 | 8.5.4–8.5.4.2 | 8-44, 8-45 | 273, 274 | software U/M maintenance |
| MC88110 | 8.7–8.7.3, Table 8-14 | 8-52, 8-53 | 281, 282 | fault saved state |
| MC88110 | 8.8–8.8.2 | 8-53–8-55 | 282–284 | probe (ATC only) |
| MC88110 | 8.9, 8.9.1.1, Table 8-16 | 8-56, 8-57 | 285, 286 | ldcr/stcr only; ICMD codes (PATC wording) |
| MC88110 | 8.9.2.10–8.9.2.12, Table 8-21 | 8-70–8-73 | 299–302 | DSR/DLAR/DPAR |
| MC88110 | 8.10, Table 8-22 [img] | 8-74 | 303 | MC88110 vs MC88200 MMU differences |
| MC88110 | 11.3.1 | 11-18 | 503 | D-cache states |
| MC88110 | 11.3.3–11.3.3.2 | 11-21–11-23 | 506–508 | snooping protocol |

### Open items / not verified

- Whether the MC88200 PATC is invalidated by reset. No reset table mentions it.
- Whether MC88110 reset invalidates the on-chip caches. Not searched beyond §6.9.
- MC88110 STEN/HTEN naming and polarity, and the exception vector numbers (Table 7-1 vs
  Table 8-1). The two tables contradict each other; both read from the page images.
- MC88110 DCTL/ICTL exact bit positions. Read from the images only roughly; deliberately
  not reproduced here.
- No MC88200 text was found that explicitly addresses instruction-CMMU vs data-CMMU
  coherency for self-modifying code, or a DMA flush procedure. The procedures in §2.6 are
  inferences.

