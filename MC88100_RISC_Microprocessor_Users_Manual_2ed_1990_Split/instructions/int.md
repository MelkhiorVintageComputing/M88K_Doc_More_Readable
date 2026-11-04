# int — Round Floating Point to Integer

*MC88100 User's Manual §3.4, printed page 3-62
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=62)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Round (Source 2)

## Assembler syntax

```
int.ss  rD,rS2
int.sd  rD,rS2
```

## Exceptions

Floating-Point Reserved Operand<br>
Floating-Point Integer Conversion Overflow<br>
Floating-Point Unimplemented

## Description

The single- or double-precision floating-point number contained in the **rS2** register is
converted to a 32-bit integer using the rounding mode specified in the floating-point control
register (FPCR). The result is placed in the **rD** register. If the **rS2** operand exponent is
greater than or equal to 30, then the floating-point integer conversion overflow exception is
taken. If invalid operands are found, a floating-point reserved operand exception is taken. If
**r0** is specified as the destination register or if execution of **int** is attempted while the
FPU is disabled, a floating-point unimplemented exception is taken.

## Instruction encoding

### Floating-Point Category — Triadic Register

```encoding
int : 100001 D 00000 01001 00 T2:2 00 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (**r0** not allowed) |
| T2 | Source 2 Operand Size<br>**Note:** For the T2 Field:<br>00 – Single Precision<br>01 – Double Precision |
| S2 | Source 2 Register |
