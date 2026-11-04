# jsr — Jump to Subroutine

*MC88100 User's Manual §3.4, printed page 3-64
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=64)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Fetch Instruction Pointer ← Source 2<br>
**r1** ← Next Instruction Pointer (+4 if **.n** specified)

## Assembler syntax

```
jsr     rS2
jsr.n   rS2
```

## Exceptions

None

## Description

This instruction performs an unconditional transfer of program control and saves the return
address in register **r1**. The **jsr** target address is contained in the **rS2** register. The two
least significant bits of that register are masked, forcing the FIP to an instruction (word)
boundary. The return address is the address of the instruction following the **jsr** instruction
(value of NIP). The **.n** (delayed branch) option causes the instruction following the **jsr.n**
instruction to execute before the jump target instruction. When the **.n** option is specified,
the return address is the address of the second instruction following the **jsr.n** instruction
(value of NIP+4).

To ensure future compatibility, the instruction following a **jsr.n** instruction should not be a
trap, jump, branch, or any other instruction that modifies the instruction pointers. This
programming error is not detected.

## Instruction encoding

### Flow-Control Category — Triadic Register

```encoding
jsr : 111101 0000000000* 11001 N 00000 S2
```

\*The MC88100 does not decode these bits; however, they should be assembled as shown to guarantee
compatibility with future implementations.

### Fields

| Field | Meaning |
|---|---|
| N | 0 – Next sequential instruction suppressed<br>1 – Next sequential instruction executed before branch is taken |
| S2 | Source 2 Register |

## Transcription notes

The bit-number ruler above the encoding box reads "16 16" at the boundary between the starred
box (bits 25–16) and the `11001` box; the second number should be 15.
