# bb1 — Branch On Bit Set

*MC88100 User's Manual §3.4, printed page 3-34
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=34)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** If bit set: FIP ← XIP + D16<<2

## Assembler syntax

```
bb1     B5, rS1, D16
bb1.n   B5, rS1, D16
```

## Exceptions

None

## Description

The **bb1** instruction examines the bit of the **r**S1 register specified by the
B5 field. If the bit is set, a branch is taken. The 16-bit displacement is sign extended
and shifted left two bits to form a word displacement; the branch target address is
formed by adding this displacement to the address of the **bb1** instruction. The **.n**
(delayed branch) option causes the instruction following the **bb1** instruction to be
executed before the branch target instruction.

To ensure future compatibility, the instruction following a **bb1.n** instruction should
not be a trap, jump, branch, or any other instruction that modifies the instruction
pointer. This programming error is not detected.

## Instruction encoding

### Flow-Control Category — Register with 16-Bit Displacement

```encoding
bb1 : 11011 N B5:5 S1 D16:16
```

### Fields

| Field | Meaning |
|---|---|
| N | 0 – Next sequential instruction suppressed<br>1 – Next sequential instruction executed before branch is taken |
| B5 | 5-Bit Integer denoting a bit number in the S1 operand |
| S1 | Source 1 Register |
| D16 | 16-Bit Sign-Extended Displacement |

## Transcription notes

- The B5 legend reads "5-Bit Integer" here but "5-Bit Unsigned Integer" on the **bb0**
  page; both are kept as printed.
