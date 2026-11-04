# fadd — Floating-Point Add

*MC88100 User's Manual §3.4, printed pages 3-48–3-49
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=48)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 + Source 2

## Assembler syntax

```
fadd.sss  rD,rS1,rS2
fadd.ssd  rD,rS1,rS2
fadd.sds  rD,rS1,rS2
fadd.sdd  rD,rS1,rS2
fadd.dss  rD,rS1,rS2
fadd.dsd  rD,rS1,rS2
fadd.dds  rD,rS1,rS2
fadd.ddd  rD,rS1,rS2
```

## Exceptions

Floating-Point Reserved Operand<br>
Floating-Point Overflow<br>
Floating-Point Underflow<br>
Floating-Point Inexact (if not masked)<br>
Floating-Point Unimplemented

## Description

The **fadd** instruction checks the data in the **rS1** and **rS2** registers for reserved
operands. If no reserved operands are found, the **rS1** and **rS2** operands are added according
to the IEEE 754 standard, and the result is placed in the **rD** register. If reserved operands are
found, a floating-point reserved operand exception is taken. The other exception conditions occur
when an overflow, underflow, or inexact result is detected. Any combination of single- and
double-precision operands can be specified. If **r0** is specified as the destination register or
if execution of **fadd** is attempted while the FPU is disabled, a floating-point unimplemented
exception is taken.

**SECTION 6 EXCEPTIONS** contains more information on the floating-point implementation.

## Instruction encoding

### Floating-Point Category — Triadic Register

```encoding
fadd : 100001 D S1 00101 T1:2 T2:2 TD:2 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destintion Register (**r0** not allowed) |
| S1 | Source 1 Register |
| T1 | Source 1 Operand Size |
| T2 | Source 2 Operand Size |
| TD | Destination Operand Size<br>**Note:** For the T1, T2, and TD Fields:<br>00 – Single Precision<br>01 – Double Precision |
| S2 | Source 2 Register |

## Transcription notes

The legend line for D is printed "Destintion Register" (sic, for "Destination"); kept as printed.
