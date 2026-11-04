# cmp — Integer Compare

*MC88100 User's Manual §3.4, printed pages 3-40–3-41
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=40)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 :: Source 2

## Assembler syntax

```
cmp   rD,rS1,rS2
cmp   rD,rS1,IMM16
```

## Exceptions

None

## Description

The **cmp** instruction compares the data contained in the **r**S1 register with
either the data in the **r**S2 register or with the specified, zero-extended 16-bit immediate
operand. The instruction returns the evaluated conditions as a bit string in the destination
register. The format and interpretation of the returned bit string in the **r**D
register is given below:

**Returned String:**

```
 31                                     12  11   10   9    8    7    6    5    4    3    2   1  0
| 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0* | hs | lo | ls | hi | ge | lt | le | gt | ne | eq | 0 0* |
```

\*Bits 31–12 and 1–0 are not guaranteed to be zeros in future implementations.

| Bit | Meaning |
|---|---|
| hs | true (1) if and only if S1 U≥S2 (unsigned greater than or equal) |
| lo | true (1) if and only if S1 U<S2 (unsigned less than) |
| ls | true (1) if and only if S1 U≤S2 (unsigned less than or equal) |
| hi | true (1) if and only if S1 U>S2 (unsigned greater than) |
| ge | true (1) if and only if S1≥S2 (signed greater than or equal) |
| lt | true (1) if and only if S1<S2 (signed less than) |
| le | true (1) if and only if S1≤S2 (signed less than or equal) |
| gt | true (1) if and only if S1>S2 (signed greater than) |
| ne | true (1) if and only if S1≠S2 (not equal) |
| eq | true (1) if and only if S1=S2 (equal) |

The results of the comparison can be used by branch on bit instructions (**bb0** and **bb1**)
to synthesize 'compare and branch on condition' operations. The results can also be
used by trap on bit instructions (**tb0** and **tb1**). Note that the trap-on bounds-check
(**tbnd**) instruction is more efficient for out-of-bounds array access checking.

## Instruction encoding

### Integer Category — Register with 16-Bit Immediate

```encoding
cmp (imm) : 011111 D S1 IMM16
```

### Integer Category — Triadic Register

```encoding
cmp : 111101 D S1 011111 00* 000 S2
```

\*The MC88100 does not decode these bits; however, assemble as shown to guarantee
compatibility with future implementations.

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register |
| S1 | Source 1 Register |
| IMM16 | 16-Bit Unsigned Immediate Operand |
| S2 | Source 2 Register |

## Transcription notes

- In the triadic diagram bits 9–8 are one box printed "0 0\*" (the asterisk after the
  second digit), where **add**/**addu** have separate I and O bits.
