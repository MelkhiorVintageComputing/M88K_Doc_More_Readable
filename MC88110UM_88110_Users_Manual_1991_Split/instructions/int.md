# int — Round Floating-Point To Integer

*MC88110 User's Manual §10.1, printed page 10-44
([PDF](../13-section-10-instruction-set.pdf#page=44)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Round (Source 2)

## Assembler syntax

```
int.ss    rD,rS2          int.ss    rD,xS2
int.sd    rD,rS2          int.sd    rD,xS2
                          int.sx    rD,xS2
```

## Exceptions

Floating-Point Reserved Operand<br>
Floating-Point Inexact (if not masked)<br>
Floating-Point Integer Conversion Overflow<br>
Floating-Point Unimplemented

## Description

The **int** instruction converts the floating-point number in the S2 register to a signed
32-bit integer using the rounding mode specified in the floating-point status register
(FPSR). The result is placed in the D register. If the result exceeds 32-bits, then a
floating-point integer conversion overflow exception is taken. If reserved operands are
found, a floating-point reserved operand exception is taken. If execution of **int** is
attempted while the FPU is disabled, a floating-point unimplemented exception is taken.

See **Section 4 Floating-Point Implementation** for more information on the floating-point
implementation.

## Instruction encoding

### Floating-Point Category—Triadic Register

```encoding
int : 100001 D 00000 R 100100 T2:2 00 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| R | 0—Source Operand in GRF<br>1—Source Operand in XRF |
| T2 | Source 2 Operand Size<br>00—Single-Precision<br>01—Double-Precision<br>10—Double-Extended-Precision<br>11—Unused |
| S2 | Source 2 Register (rS2 or xS2) |
