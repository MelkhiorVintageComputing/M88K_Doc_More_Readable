# MC88100 vs MC88110 — the common instruction subset compared

This compares the two user's manuals, as transcribed in this repository, for the
instructions both processors implement. It looks at both the encodings (their opcode
summaries) and the per-instruction descriptions:

| | MC88100 | MC88110 |
|---|---|---|
| Manual | *MC88100 RISC Microprocessor User's Manual*, 2nd ed., 1990 | *MC88110 Second Generation RISC Microprocessor User's Manual*, 1991 |
| Opcode summary | §3.5, Tables 3-8 to 3-14 — [`OPCODES.md`](../MC88100_RISC_Microprocessor_Users_Manual_2ed_1990_Split/OPCODES.md) | §10.2, Tables 10-1 to 10-8 — [`OPCODES.md`](../MC88110UM_88110_Users_Manual_1991_Split/OPCODES.md) |
| Descriptions | §3.4, 51 instructions — [`instructions/`](../MC88100_RISC_Microprocessor_Users_Manual_2ed_1990_Split/instructions/README.md) | §10.1, 66 instructions — [`instructions/`](../MC88110UM_88110_Users_Manual_1991_Split/instructions/README.md) |

Both sides' encodings were already checked within their own manual: summary tables
against numeric listing, description pages against summary tables, and both against the
LLVM M88k backend. So the differences below are differences between the manuals, not
transcription slips.

| File | What is in it |
|---|---|
| [`encodings.csv`](encodings.csv) | Every MC88100 encoding with its MC88110 counterpart, the class of the difference, the bits that differ, what the MC88110 does with the bits the MC88100 does not decode, and any *other* instruction the MC88110 decodes the same words as |
| [`descriptions.csv`](descriptions.csv) | Per common instruction: operation lines, assembler-syntax forms and exception lists of both manuals, with what each has that the other lacks |
| [`field-codes.csv`](field-codes.csv) | Coded field values (`TY = 11`, …) whose printed meaning differs between the two manuals |
| [`compare-encodings.py`](compare-encodings.py), [`compare-descriptions.py`](compare-descriptions.py), [`compare-field-codes.py`](compare-field-codes.py) | The scripts that produce them |

## The instruction sets

All **51** MC88100 instructions exist on the MC88110. Two have new names:
- `div` → **`divs`**;
- `mul` → **`mulu`**. The MC88110 page says so: "This instruction was referred to as
  'mul' in the MC88100 User's Manual".

The MC88110 adds 15 instructions: `fcmpu`, `fcvt`, `fsqrt`, `illop`, `mov`, `muls`, and
the graphics instructions `padd`, `padds`, `pcmp`, `pmul`, `ppack`, `prot`, `psub`,
`psubs`, `punpk`.

## Encodings

[`compare-encodings.py`](compare-encodings.py) pairs every MC88100 encoding with the
MC88110 encoding(s) of the same instruction.

Two fields first have to be expanded into their legal values, because as printed they
overlap other instructions on purpose:
- the MC88100's `ld` P field: P = 01 is signed; P = 00 is unsigned, half-word or byte only;
- `xmem`'s TY: 00 byte, 01 word.

Without the expansion, the MC88100's `ld` would appear to collide with its own `xmem`,
`st` and `lda`.

```
MC88100: 86 encodings of 51 instructions; MC88110: 103 encodings of 66 instructions
identical     51
renamed        7    same bits, a field named differently
contained     24    same instruction on the MC88110, which gives a meaning to bits
                    the MC88100 fixed at 0
re-encoded     4    no MC88110 encoding of the instruction contains it
```

### Identical and renamed (58)

These encodings are bit-for-bit the same:
- all of the logical, bit-field, flow-control and control-register instructions;
- the integer instructions except as below;
- the immediate `ld`/`st` in the general registers.

The seven "renamed" ones differ only in a field label, but four of those labels carry a
real change:
- **`add`, `sub`, `divs` (`div`) and `cmp`:** IMM16 on the MC88100 becomes SIMM16 on the
  MC88110. The MC88110 zero-extends the immediate in unsigned mode, as the MC88100 always
  does, or sign-extends it in *signed immediate mode*. That mode is the new PSR bit SGN;
  the MC88110 manual's PSR description (§2.2.4.1.2, page 2-10) gives its reset value as
  0, unsigned. So **MC88100 code behaves the same by default.**
- The other three are names only: the immediate `ld`/`st` index is I16 versus SI16, and
  `xcr`'s field CRS/CRD versus CRS/D.

### Contained (24): new options in bits the MC88100 fixed

Every MC88100 word of these encodings still means the same instruction on the MC88110.
The MC88110 uses bits the MC88100 required to be 0 for options that default to off:

| Bit(s) | MC88110 meaning | Instructions |
|---|---|---|
| 15 | R: operands in the extended register file (XRF) | `fadd`, `fsub`, `fmul`, `fdiv`, `fcmp`, `int`, `nint`, `trnc` |
| 26 | R: register file of `ld`/`st` (1 = general registers, as on the MC88100) | register-indexed `ld`, `st` |
| 7 | T: write-through store | register-indexed `st` |
| 8 | d: double-word (64-bit) operation | `divu`, `mulu` (`mul`) |
| 26 | B (byte / half-word) of the unsigned immediate load | `ld.bu`, `ld.hu` — the same bit the MC88100 calls the low bit of TY |
| 9, 10 | S (scaled) and B/W (size), printed as fields where the MC88100 prints separate rows | `ld.u`, `xmem` (register-indexed) |

Bit 15 and bit 26 point the other way from each other. For floating point, R = 0 means
the general registers, the MC88100's case. For loads and stores, R = 1 means the general
registers, again the MC88100's case, because the MC88100 fixes that bit at 1.

### Re-encoded or removed (4): MC88100 code that does not run the same on an MC88110

| MC88100 encoding | On the MC88110 |
|---|---|
| `xmem.bu rD,rS1,IMM16` — `000000 D S1 IMM16` | **decodes as `ld.d xD,rS1,SI16`**, a load into the extended register file |
| `xmem rD,rS1,IMM16` — `000001 D S1 IMM16` | **decodes as `ld xD,rS1,SI16`** |
| `lda` with immediate index — `0011 TY D S1 IMM16` | **decodes as `st.d`/`st`/`st.x` (XRF) or `ld.x` (XRF)** |
| `lda` with unscaled register index — `111101 D S1 0011 TY 0 0 000 S2` | **no MC88110 instruction** (unimplemented opcode); the MC88110's `lda` exists only in the scaled form |

The MC88110 has no immediate-index `xmem` at all; its `xmem` is register-indexed only.
Its `lda` is scaled-only.

### Same bits, different meaning: `lda` with TY = 11

[`compare-field-codes.py`](compare-field-codes.py) compares the coded field values
printed on the two sets of description pages. Besides wording and the double-extended
size codes the MC88110 adds (T1/T2/TD = 10), it finds one change of meaning:

| | MC88100 | MC88110 |
|---|---|---|
| `lda` TY = 11 | Byte (`lda.b`) | **Quad Word (`lda.x`)** |

The MC88110 page says so in a footnote: "Encoding for **lda.x** on the MC88110 replaces
the encoding for **lda.b** on the MC88100". A scaled `lda.b` scales the index by 1. On the
MC88110 the same word scales it by 16.

### Bits the MC88100 does not decode

The MC88100 manual marks many fixed bits "*": *The MC88100 does not decode these bits;
however, assemble as shown*. An MC88100 ignores them; the MC88110 does not. In every case
the MC88110 manual prints them as fixed zeros, except `divu`/`mul` bit 8, which becomes
the d option:

| Instruction | Bits | On the MC88110 |
|---|---|---|
| `divu`, `mul` (`mulu`) | 9:8 | 9 = 0, **8 = d (double)** |
| `div` (`divs`), `cmp` | 9:8 | 00 |
| `fldcr`, `ldcr` | 20:16, 4:0 | 00000, 00000 |
| `fstcr`, `stcr` | 25:21 | 00000 |
| `rot` (immediate) | 9:5 | 00000 |
| `ff0`, `ff1` | 20:16 | 00000 |
| `jmp`, `jsr`, `rte` | 25:16 | 0000000000 |
| `tbnd` (both forms) | 25:21 | 00000 |

So an MC88100 binary that relied on "not decoded" by leaving junk in those bits is not
portable. In particular, a `divu`/`mul` with bit 8 set would become a 64-bit divide or
multiply on the MC88110.

The MC88100 manual itself is not consistent about `rte`'s bits 4:0. Table 3-14 and the
`rte` page mark them "*"; Table 3-13 does not. On the MC88110 they must be 00000: `illop`
is `rte` with 01, 10 or 11 there.

## Descriptions

[`compare-descriptions.py`](compare-descriptions.py) compares the operation line, the
assembler-syntax forms and the exception list of each of the 51 instructions. Spacing,
dash, multiplication and "or" glyphs are normalised; register-file prefixes are kept.
What remains:

### Integer divide and multiply: different exceptions and behaviour

| | MC88100 | MC88110 |
|---|---|---|
| `div` / `divs` | "If the divisor is zero **or either operand is negative**, an integer divide exception is generated" | divide-by-zero exception if the divisor is zero; **integer overflow** only for the most negative integer ÷ −1 (rD not updated) |
| `divu` | divide exception if the divisor is zero | divide-by-zero exception; **new `divu.d`**: 64-bit ÷ 32-bit |
| `mul` / `mulu` | — | **new `mulu.d`**: 64-bit product; new `muls` (signed, overflow exception) |
| all of the above | **Floating-Point Unimplemented if the FPU is disabled**, since the MC88100 executes integer multiply and divide in its FPU | not affected by SFU1 being disabled — "Unlike the MC88100, this instruction does not cause a floating-point unimplemented exception when SFU1 is disabled" |

On the MC88100, signed division with negative operands is therefore left to the
exception handler. On the MC88110 it is done in hardware.

### Floating point

- **Extended registers and precision.** The MC88110 adds forms on the extended register
  file (`xD`, `xS1`, `xS2`) and the double-extended precision (size code 10) to `fadd`,
  `fsub`, `fmul`, `fdiv`, `fcmp`, `flt`, `int`, `nint` and `trnc`. The general-register
  forms are unchanged.
- **Infinity.** Several MC88110 pages note that "unlike the MC88100, the MC88110 does not
  treat infinity (∞) as a reserved operand": `fadd`, `fsub`, `fmul`, `fdiv`, `fcmp`,
  `fcmpu`.
- **`int`, `nint`, `trnc`:** the MC88110 lists *Floating-Point Inexact (if not masked)* as
  a possible exception; the MC88100 does not.
- **`fldcr`, `fstcr`, `fxcr`:** the MC88110 lists *Floating-Point Unimplemented*; the
  MC88100 lists none of that kind.

### Control registers

`ldcr`, `stcr`, `xcr`: the MC88110 lists *Unimplemented Opcode*, for reserved control
register numbers; the MC88100 does not.

### Loads, stores, exchange

The MC88110 adds:
- the extended-register forms (`xD`), including quad-word `ld.x`/`st.x`;
- write-through stores (`.wt`);
- `lda.x`.

It drops the immediate-index `xmem` and the immediate and unscaled `lda` (see Encodings
above).

### Flow control and exceptions

- **Operation lines.** The MC88100 writes branches in terms of its pipeline registers
  ("FIP ← XIP + D16<<2"); the MC88110 writes "transfer program flow to (D16<<2) + (address
  of bb0)". These say the same thing, since the MC88100's XIP is the branch's own address.
  Likewise `bsr`/`jsr` (r1 ← next instruction pointer, +4 with `.n`) and `jmp`.
- **`rte` differs in substance**, because the exception models differ:

  | MC88100 | MC88110 |
  |---|---|
  | PSR ← EPSR; NIP ← SNIP; FIP ← SFIP; scoreboard ← SSBR (shadow registers) | PSR ← EPSR; XIP ← EXIP; NIP ← ENIP (history buffer) |

### Assembler syntax

The MC88100 pages for `clr`, `set`, `ext`, `extu` and `mak` list a third form,
`rD,rS1,[<]O5[>]`, with the width omitted (W5 = 0, meaning 32 bits). The MC88110 pages
do not list it. The encoding is the same.

`tcnd`'s third operand is VEC9 on the MC88100 page and D16 on the MC88110 page. The
encodings of both manuals have VEC9, so the MC88110's "D16" is a misprint, noted in its
transcription.

## Shared misprints

Some errors appear in both manuals. The MC88110 descriptions were evidently derived from
the MC88100 ones:
- **`set`'s example drawing** places the 5-bit field at bits 21–17, where both texts say
  16–20.
- **`fstcr`'s Operation line** reads "Floating-Point Control Register ← Destination" for an
  instruction without a destination.
- **`divu`** is described as "a 32-bit two's complement binary division", the wording of
  the signed divide.

The MC88110's misplaced bit ruler over the 10-bit-immediate bit-field encodings (Table
10-5, `clr`, `ext`, `extu`) is not inherited: the MC88100's Table 3-11 prints it
correctly.

## Caches and memory management

This comparison covers the instruction sets. On the MC88100, caching and memory
management are not in the processor at all but in external MC88200 CMMUs, so their
software differences from the MC88110's on-chip caches and MMUs are covered separately:
[`../MC88200_Cache_Memory_Management_Unit_Users_Manual_2ed_1990_Split/SOFTWARE-VIEW.md`](../MC88200_Cache_Memory_Management_Unit_Users_Manual_2ed_1990_Split/SOFTWARE-VIEW.md).

## Method and limits

- **What the scripts compare.** The encoding comparison works on the two hand
  transcriptions. Each was cross-checked within its manual: summary tables against numeric
  listing, description pages against tables, and against LLVM.
- **The field-value expansion.** It is limited to the cases where the manuals' legends say
  which values are legal, listed in `LEGAL` in the script.
- **The description comparison.** It is mechanical for operation lines, syntax forms and
  exception lists. The behavioural differences in the prose (divide, infinity, `rte`, the
  signed-immediate mode) were read in both transcriptions, and checked against the page
  where they matter.
- **Out of scope.** Instruction timing is not compared; the two pipelines are entirely
  different.
