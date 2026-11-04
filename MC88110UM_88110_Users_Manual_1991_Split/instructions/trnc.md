# trnc — Truncate Floating-Point To Integer

*MC88110 User's Manual §10.1, printed page 10-88
([PDF](../13-section-10-instruction-set.pdf#page=88)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Truncate (Source 2)

## Assembler syntax

```
trnc.ss   rD,rS2          trnc.ss   rD,xS2
trnc.sd   rD,rS2          trnc.sd   rD,xS2
                          trnc.sx   rD,xS2
```

## Exceptions

Floating-Point Reserved Operand<br>
Floating-Point Integer Conversion Overflow<br>
Floating-Point Inexact (if not masked)<br>
Floating-Point Unimplemented

## Description

The **trnc** instruction converts the single-, double-, or double-extended-precision number
contained in the S2 register to a signed 32-bit integer using the IEEE 754 round-toward-zero
rounding method. The result is placed in the D register. If the result exceeds 32-bits, the
floating-point integer conversion overflow exception is taken. If reserved operands are
found, a floating-point reserved operand exception is taken. If execution of the **trnc**
instruction is attempted while the FPU is disabled, a floating-point unimplemented exception
is taken.

See **Section 4 Floating-Point Implementation** for more information on the floating-point
implementation.

## Instruction encoding

### Floating-Point Category—Triadic Register

```encoding
trnc : 100001 D 00000 R 101100 T2:2 00 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| R | 0—Source Operands in GRF<br>1—Source Operands in XRF |
| T2 | Source 2 Operand Size<br>00—Single-Precision<br>01—Double-Precision<br>10—Double-Extended-Precision<br>11—Unused |
| S2 | Source 2 Register (rS2 or xS2) |
