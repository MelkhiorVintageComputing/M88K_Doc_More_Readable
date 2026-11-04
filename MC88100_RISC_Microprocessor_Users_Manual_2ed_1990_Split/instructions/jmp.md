# jmp — Unconditional Jump

*MC88100 User's Manual §3.4, printed page 3-63
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=63)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Fetch Instruction Pointer ← Source 2

## Assembler syntax

```
jmp     rS2
jmp.n   rS2
```

## Exceptions

None

## Description

This instruction performs an unconditional transfer of program flow to the absolute address
contained in the **rS2** register. The two least significant bits of that register are masked to
force the FIP to an instruction (word) boundary. The **.n** (delayed branch) option causes the
instruction following the **jmp.n** instruction to execute before the target instruction.

To ensure future compatibility, the instruction following a **jmp.n** instruction should not be a
trap, jump, branch, or any other instruction that modifies the instruction pointers. This
programming error is not detected.

The **jmp** instruction can be used to return from subroutines as in the following example:

```
jmp     r1
```

The **bsr** and **jsr** instructions place the return address in register **r1** as a hardware
convention. The **jmp** instruction above jumps to this return address.

## Instruction encoding

### Flow-Control Category — Triadic Register

```encoding
jmp : 111101 0000000000* 11000 N 00000 S2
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
box (bits 25–16) and the `11000` box; the second number should be 15.
