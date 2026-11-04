# cmp — Integer Compare

*MC88110 User's Manual §10.1, printed pages 10-13–10-14
([PDF](../13-section-10-instruction-set.pdf#page=13)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 :: Source 2

## Assembler syntax

```
cmp      rD,rS1,rS2
cmp      rD,rS1,SIMM16
```

## Exceptions

None

## Description

The **cmp** instruction compares the data contained in the S1 register with either the data in the S2 register or with the specified 16-bit immediate operand. The immediate operand is sign-extended if the processor is in signed immediate mode or zero-extended if it is in unsigned mode. The instruction returns the evaluated conditions as a bit string in the D register. The format and interpretation of the returned bit string is as follows:

### Returned String

```
 31                                          16 15 14 13 12 11 10  9  8  7  6  5  4  3  2  1  0
+----------------------------------------------+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+
| 0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0|nh|he|nb|be|hs|lo|ls|hi|ge|lt|le|gt|ne|eq| 0| 0|
+----------------------------------------------+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+
```

Bits 31–16 and 1–0 are not guaranteed to be zeros in future implementations.

| Bit | Meaning |
|---|---|
| eq | true (1) if and only if S<sub>1</sub> = S<sub>2</sub> (equal) |
| ne | true (1) if and only if S<sub>1</sub> ≠ S<sub>2</sub> (not equal) |
| gt | true (1) if and only if (rS<sub>1</sub>) > (rS<sub>2</sub>) (signed greater than) |
| le | true (1) if and only if (rS<sub>1</sub>) ≤ (rS<sub>2</sub>) (signed less than or equal) |
| lt | true (1) if and only if (rS<sub>1</sub>) < (rS<sub>2</sub>) (signed less than) |
| ge | true (1) if and only if (rS<sub>1</sub>) ≥ (rS<sub>2</sub>) (signed greater than or equal) |
| hi | true (1) if and only if (rS<sub>1</sub>) U > (rS<sub>2</sub>) (unsigned greater than) |
| ls | true (1) if and only if (rS<sub>1</sub>) U ≤ (rS<sub>2</sub>) (unsigned less than or equal) |
| lo | true (1) if and only if S<sub>1</sub> U < S<sub>2</sub> (unsigned less than) |
| hs | true (1) if and only if S<sub>1</sub> U ≥ S<sub>2</sub> (unsigned greater than or equal) |
| be | true (1) if and only if any byte equal |
| nb | true (1) if and only if no byte equal |
| he | true (1) if and only if any half-word equal |
| nh | true (1) if and only if no half-word equal |

Comparison results can be used by branch on bit instructions (**bb0** and **bb1**) to synthesize compare and branch on condition operations. The results can also be used by trap on bit instructions (**tb0** and **tb1**). Note that for out-of-bounds array access checking, it is more efficient to use the trap on bounds check instruction (**tbnd**) than to use a **cmp**/trap on bit instruction combination.

## Instruction encoding

### Integer Category—Register with 16-Bit Immediate

```encoding
cmp : 011111 D S1 SIMM16
```

### Integer Category—Triadic Register

```encoding
cmp : 111101 D S1 01111100000 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| SIMM16 | 16-Bit Signed Immediate Operand |
| S2 | Source 2 Register (rS2) |

## Transcription notes

- The "Returned String:" heading is printed as a run-in heading in the same style as "Description:"; it is rendered here as a subsection of the description.
- As on the **add** page, the description mentions zero-extension "in unsigned mode", although the only immediate form printed is SIMM16 (16-Bit Signed Immediate Operand).
