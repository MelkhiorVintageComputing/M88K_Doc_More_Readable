# fdiv — Floating-Point Divide

*MC88100 User's Manual §3.4, printed pages 3-52–3-53
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=52)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1/Source 2

## Assembler syntax

```
fdiv.sss  rD,rS1,rS2
fdiv.ssd  rD,rS1,rS2
fdiv.sds  rD,rS1,rS2
fdiv.sdd  rD,rS1,rS2
fdiv.dss  rD,rS1,rS2
fdiv.dsd  rD,rS1,rS2
fdiv.dds  rD,rS1,rS2
fdiv.ddd  rD,rS1,rS2
```

## Exceptions

Floating-Point Reserved Operand<br>
Floating-Point Divide by Zero<br>
Floating-Point Overflow<br>
Floating-Point Underflow<br>
Floating-Point Inexact (if not masked)<br>
Floating-Point Unimplemented

## Description

The contents of the **rS1** and **rS2** registers are checked for reserved operands. If no
reserved operands are found, the **rS1** operand is divided by the **rS2** operand according to
the IEEE 754. The result is placed in the **rD** register. Any combination of single- and
double-precision operands can be specified. An attempt to divide by zero causes a floating-point
divide-by-zero exception. If reserved operands are found, a floating-point reserved operand
exception is taken. The other exception conditions occur when an overflow, underflow, or inexact
result is detected. If **r0** is specified as the destination register or if execution of
**fdiv** is attempted while FPU is disabled, a floating-point unimplemented exception is taken.

**SECTION 6 EXCEPTIONS** contains more information on the floating-point exceptions.

## Instruction encoding

### Floating-Point Category — Triadic Register

```encoding
fdiv : 100001 D S1 01110 T1:2 T2:2 TD:2 S2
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
