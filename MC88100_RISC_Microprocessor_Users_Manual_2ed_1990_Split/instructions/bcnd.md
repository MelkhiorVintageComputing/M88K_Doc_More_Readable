# bcnd — Conditional Branch

*MC88100 User's Manual §3.4, printed pages 3-35–3-36
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=35)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** If condition true: FIP ← XIP + D16<<2

## Assembler syntax

```
bcnd   eq0,rS1,D16        bcnd.n   eq0,rS1,D16
bcnd   ne0,rS1,D16        bcnd.n   ne0,rS1,D16
bcnd   gt0,rS1,D16        bcnd.n   gt0,rS1,D16
bcnd   lt0,rS1,D16        bcnd.n   lt0,rS1,D16
bcnd   ge0,rS1,D16        bcnd.n   ge0,rS1,D16
bcnd   le0,rS1,D16        bcnd.n   le0,rS1,D16
bcnd   M5,rS1,D16         bcnd.n   M5,rS1,D16
```

## Exceptions

None

## Description

The **bcnd** instruction compares the data contained in the **r**S1 register to
zero and branches if the value in the register meets the condition specified in the
instruction (**eq0** for equals zero, etc.). The condition of the **r**S1 register is determined
by the value of two bits: 1) the sign bit (most significant bit) and 2) the zero bit (logical
NORing of the 31 low-order operand bits). These two bits are concatenated to form
an index into the M5 field of the instruction (see the instruction encoding below). If
the indexed bit is set, the branch is taken. This allows branching on conditions such
as zero, negative, positive, greater than or equal to zero, and less than or equal to
zero without preceding the branch instruction with a compare instruction. The 16-bit
displacement is sign extended and shifted left two bits to form a word displacement;
the branch target address is formed by adding this displacement to the address of the
**bcnd** instruction. The **.n** (delayed branch) option causes the instruction following the
**bcnd.n** instruction to be executed before the branch target instruction.

The Motorola MC88100 assembler provides mnemonics for commonly used comparison
conditions. The following chart lists these mnemonics and their corresponding
bit values for the M5 field. The M5 field may also be indicated explicitly by a literal
value.

| Bit: | 25 | 24 | 23 | 22 | 21 |
|---|:-:|:-:|:-:|:-:|:-:|
| **eq0** (equals zero) | 0 | 0 | 0 | 1 | 0 |
| **ne0** (not equal to zero) | 0 | 1 | 1 | 0 | 1 |
| **gt0** (greater than zero) | 0 | 0 | 0 | 0 | 1 |
| **lt0** (less than zero) | 0 | 1 | 1 | 0 | 0 |
| **ge0** (greater than/equals zero) | 0 | 0 | 0 | 1 | 1 |
| **le0** (less than/equals zero) | 0 | 1 | 1 | 1 | 0 |

To ensure future compatibility, the instruction following a **bcnd.n** instruction should
not be a trap, jump, branch, or any other instruction that modifies the instruction
pointer. This programming error is not detected.

## Instruction encoding

### Flow-Control Category — Register with 16-Bit Displacement

```encoding
bcnd : 11101 N M5:5 S1 D16:16
```

### Fields

| Field | Meaning |
|---|---|
| N | 0 – Next sequential instruction suppressed<br>1 – Next sequential instruction executed before branch is taken |
| M5 | 5-Bit Condition Match Field:<br>bit 25: reserved, unused by the branch selection logic (must be zero for future compatibility)<br>bit 24: maximum negative number [Sign and Zero]<br>bit 23: less than zero [Sign and (not Zero)]<br>bit 22: equal to zero [(not Sign) and Zero]<br>bit 21: greater than zero [(not Sign) and (not Zero)] |
| S1 | Source 1 Register |
| D16 | 16-Bit Signed-Extended Displacement |

## Transcription notes

- The D16 legend reads "Signed-Extended" here, where the **bb0**/**bb1** pages print
  "Sign-Extended"; kept as printed.
- The ne0, lt0 and le0 rows of the chart set bit 24 (maximum negative number, where
  the "zero bit" — the NOR of the 31 low-order bits — is also 1), so that 0x80000000
  counts as nonzero and negative; this is consistent with the M5 legend.
