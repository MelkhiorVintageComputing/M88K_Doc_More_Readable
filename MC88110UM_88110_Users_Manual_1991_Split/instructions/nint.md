# nint — Floating-Point Round To Nearest Integer

*MC88110 User's Manual §10.1, printed page 10-60
([PDF](../13-section-10-instruction-set.pdf#page=60)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Round-Nearest (Source 2)

## Assembler syntax

```
nint.ss    rD,rS2          nint.ss    rD,xS2
nint.sd    rD,rS2          nint.sd    rD,xS2
                           nint.sx    rD,xS2
```

## Exceptions

Floating-Point Reserved Operand<br>
Floating-Point Integer Conversion Overflow<br>
Floating-Point Inexact (if not masked)<br>
Floating-Point Unimplemented

## Description

The **nint** instruction converts the floating-point number contained in the S2 register
to a signed 32-bit integer using the IEEE 754 round-to-nearest rounding method and places
the result in the D register. If the result exceeds 32-bits, a floating-point integer
conversion overflow exception is taken. If a reserved operand is found, a floating-point
reserved operand exception is taken.

See **Section 4 Floating-Point Implementation** for more information on the floating-point
implementation.

## Instruction encoding

### Floating-Point Category—Triadic Register

```encoding
nint : 100001 D 00000 R 101000 T2:2 00 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| R | 0—Source Operand in GRF<br>1—Source Operand in XRF |
| T2 | Source 2 Operand Size<br>00—Single-Precision<br>01—Double-Precision<br>10—Double-Extended-Precision<br>11—Unused |
| S2 | Source 2 Register (rS2 or xS2) |
