# fcmp — Floating-Point Compare

*MC88100 User's Manual §3.4, printed pages 3-50–3-51
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=50)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 :: Source 2

## Assembler syntax

```
fcmp.sss  rD,rS1,rS2
fcmp.ssd  rD,rS1,rS2
fcmp.sds  rD,rS1,rS2
fcmp.sdd  rD,rS1,rS2
```

## Exceptions

Floating-Point Reserved Operand<br>
Floating-Point Unimplemented

## Description

The **fcmp** instruction checks the contents of the **rS1** and **rS2** registers for reserved
operands. If reserved operands are found, a floating-point reserved operand exception is taken. If
no reserved operands are found, the instruction subtracts the **rS2** operand from **rS1** and
evaluates a number of conditions according to the IEEE 754 standard. The evaluation results are
returned as a bit string in the **rD** register and the subtraction result is discarded. A
comparison to zero and a comparison with bound is also initiated by this instruction, returning
bits that correspond to the following conditions: ou (out of range), ib (in range or on boundary),
in (in range), or ob (out of range or on boundary). The range is between zero and the value in the
**rS2** register. If the **rS2** operand is negative, ou, ib, in, and ob are all zero. Any
combination of single- and double-precision source operands can be specified. If **r0** is
specified as the destination register or if execution of **fcmp** is attempted while the FPU is
disabled, a floating-point unimplemented exception is taken.

The returned comparison results can be used by branch on bit instructions (**bb0**, **bb1**) to
synthesize 'conditional branch on comparison' operations (branch equal, branch high, etc).

The reserved operand exception handler can complete some operations in software when an exception
occurs. For example, comparison of denormalized numbers can be performed in software. The
exception handler can then generate a return string, setting the appropriate bits from the
comparison.

**SECTION 6 EXCEPTIONS** contains more information on the floating-point exceptions.

## Result string

```text
 31                                    12 11 10  9  8  7  6  5  4  3  2  1  0
|0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0*|ob|in|ib|ou|ge|lt|le|gt|ne|eq|cp|nc|
```

\*Bits 31–12 are not guaranteed to be zeros in future implementations.

```text
                                          0       (rS2)
ob:  out of range or on boundary  ━━━━━━━━●───────●━━━━━━━━

                                          0       (rS2)
in:  in range                     ────────○━━━━━━━○────────

                                          0       (rS2)
ib:  in range or on boundary      ────────●━━━━━━━●────────

                                          0       (rS2)
ou:  out of range                 ━━━━━━━━○───────○━━━━━━━━
```

| Bit | Meaning |
|---|---|
| ge | true (1) if and only if (**rS1**)≥(**rS2**) (signed greater than or equal) |
| lt | true (1) if and only if (**rS1**)<(**rS2**) (signed less than) |
| le | true (1) if and only if (**rS1**)≤(**rS2**) (signed less than or equal) |
| gt | true (1) if and only if (**rS1**)>(**rS2**) (signed greater than) |
| ne | true (1) if and only if (**rS1**)≠(**rS2**) (not equal) |
| eq | true (1) if and only if (**rS1**)=(**rS2**) (equal) |
| cp | true (1) if and only if the two operands are comparable (i.e., the two operands are ordered as specified by IEEE standard 754-1985) |
| nc | true (1) if, and only if, the two operands are not comparable (i.e., the two operands are unordered as specified by IEEE standard 754-1985) |

## Instruction encoding

### Floating-Point Category — Triadic Register

```encoding
fcmp : 100001 D S1 00111 T1:2 T2:2 00 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (**r0** not allowed) |
| S1 | Source 1 Register |
| T1 | Source 1 Operand Size |
| T2 | Source 2 Operand Size<br>**Note:** For the T1 and T2 Fields:<br>00 – Single Precision<br>01 – Double Precision |
| S2 | Source 2 Register |

## Transcription notes

- The ob/in/ib/ou conditions are drawn in the manual as number lines with marks at 0 and (**rS2**):
  filled dots (●, boundary included) for ob and ib, open circles (○, boundary excluded) for in and
  ou; the heavy part of the line (━) marks the values for which the bit is set (outside the range
  for ob and ou, between the marks for in and ib).
