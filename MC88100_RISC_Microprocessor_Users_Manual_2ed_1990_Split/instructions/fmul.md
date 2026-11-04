# fmul — Floating-Point Multiply

*MC88100 User's Manual §3.4, printed page 3-58
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=58)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 × Source 2

## Assembler syntax

```
fmul.sss  rD,rS1,rS2
fmul.ssd  rD,rS1,rS2
fmul.sds  rD,rS1,rS2
fmul.sdd  rD,rS1,rS2
fmul.dss  rD,rS1,rS2
fmul.dsd  rD,rS1,rS2
fmul.dds  rD,rS1,rS2
fmul.ddd  rD,rS1,rS2
```

## Exceptions

Floating-Point Reserved Operand<br>
Floating-Point Overflow<br>
Floating-Point Underflow<br>
Floating-Point Inexact (if not masked)<br>
Floating-Point Unimplemented

## Description

The contents of the **rS1** and **rS2** registers are checked for reserved operands. If no
reserved operands are found, the **rS1** and **rS2** operands are multiplied according to the
IEEE 754. The result is placed in the **rD** register. Any combination of single- and
double-precision operands can be specified. If reserved operands are found, a floating-point
reserved operand exception is taken. The other exception conditions occur when an overflow,
underflow, or inexact result is detected. If **r0** is specified as the destination register or if
execution of **fmul** is attempted while the FPU is disabled, a floating-point unimplemented
exception is taken.

## Instruction encoding

### Floating-Point Category — Triadic Register

```encoding
fmul : 100001 D S1 00000 T1:2 T2:2 TD:2 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (**r0** not allowed) |
| S1 | Source 1 Register |
| T1 | Source 1 Operand Size |
| T2 | Source 2 Operand Size |
| TD | Destination Operand Size<br>**Note:** For the T1, T2, and TD Fields:<br>00 – Single Precision<br>01 – Double Precision |
| S2 | Source 2 Register |
