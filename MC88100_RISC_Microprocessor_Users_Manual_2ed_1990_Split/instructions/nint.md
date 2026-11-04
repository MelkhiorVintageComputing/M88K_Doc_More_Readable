# nint — Floating-Point Round to Nearest Integer

*MC88100 User's Manual §3.4, printed page 3-74
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=74)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Round-Nearest (Source 2)

## Assembler syntax

```
nint.ss rD,rS2
nint.sd rD,rS2
```

## Exceptions

Floating-Point Reserved Operand<br>
Floating-Point Integer Conversion Overflow<br>
Floating-Point Unimplemented

## Description

This instruction converts the floating-point number contained in the **rS2** register to an
integer using the IEEE 754 round-to-nearest rounding method, and delivers the result to the **rD**
register. The **rS2** operand can be either single or double precision. If the **rS2** operand
exponent is greater than or equal to 30, a floating-point integer conversion overflow exception is
taken. If reserved operands are found, a floating-point reserved operand exception is taken. If
**r0** is specified as the destination register or if execution of the **nint** instruction is
attempted while the FPU is disabled, a floating-point unimplemented exception is taken.

## Instruction encoding

### Floating-Point Category — Triadic Register

```encoding
nint : 100001 D 00000 01010 00 T2:2 00 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (**r0** not allowed) |
| T2 | Source 2 Operand Size<br>00 – Single Precision<br>01 – Double Precision |
| S2 | Source 2 Register |
