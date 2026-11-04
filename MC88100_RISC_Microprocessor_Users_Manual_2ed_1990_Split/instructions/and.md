# and — Logical AND

*MC88100 User's Manual §3.4, printed page 3-32
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=32)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 ∧ Source 2

## Assembler syntax

```
and     rD,rS1,rS2
and.c   rD,rS1,rS2
and     rD,rS1,IMM16
and.u   rD,rS1,IMM16
```

## Exceptions

None

## Description

For triadic register addressing, the data contained in the **r**S1 and **r**S2 registers
is logically ANDed. The result is stored into the **r**D register. If the **.c** (complement)
option is specified, the source 2 operand is complemented before being ANDed.

For register with immediate addressing, the lower 16 bits of the **r**S1 register and the
16-bit unsigned immediate operand encoded in the instruction are logically ANDed.
The upper 16 bits of **r**S1 are copied unchanged into **r**D. If the **.u** (upper word) option
is specified, the upper 16 bits of the source 1 operand are ANDed with the immediate
operand, and the lower 16 bits of **r**S1 are copied unchanged into **r**D. The result is
stored into the **r**D register.

## Instruction encoding

### Logical Category — Register with 16-Bit Immediate

```encoding
and (imm) : 01000 U D S1 IMM16
```

### Logical Category — Triadic Register

```encoding
and : 111101 D S1 01000 C 00000 S2
```

### Fields

| Field | Meaning |
|---|---|
| U | 0 – AND IMM16 to bits 15–0 of S1<br>1 – AND IMM16 to bits 31–16 of S1 |
| D | Destination Register |
| S1 | Source 1 Register |
| IMM16 | 16-Bit Unsigned Immediate Operand |
| C | 0 – Second operand not complemented before the operation<br>1 – Second operand complemented before the operation |
| S2 | Source 2 Register |

## Transcription notes

- The bit ruler of the triadic diagram prints "5 5" over the boundary between the
  `00000` box and S2; it should read "5 4" (the S2 box is bits 4–0, as in every other
  triadic diagram).
