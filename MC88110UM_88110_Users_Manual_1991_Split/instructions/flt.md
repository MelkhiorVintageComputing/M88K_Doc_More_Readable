# flt — Convert Integer To Floating-Point

*MC88110 User's Manual §10.1, printed page 10-35
([PDF](../13-section-10-instruction-set.pdf#page=35)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Float (Source 2)

## Assembler syntax

```
flt.ss     rD,rS2          flt.ss     xD,rS2
flt.ds     rD,rS2          flt.ds     xD,rS2
                           flt.xs     xD,rS2
```

## Exceptions

Floating-Point Inexact (if not masked)<br>
Floating-Point Unimplemented

## Description

The **flt** instruction converts the signed integer contained in the S2
register to floating-point representation. The result is placed in the D register. Since the
S2 register contains an integer, it can only be specified as single precision; however, the
D register can be single-, double-, or double-extended-precision. Double-extended-precision
results cannot be stored in the general register file.

See **Section 4 Floating-Point Implementation** for more information on the
floating-point implementation.

## Instruction encoding

### Floating-Point Category—Triadic Register, Destination in General Register File

```encoding
flt (GRF) : 100001 D 00000 001000000 TD:2 S2
```

### Floating-Point Category—Triadic Register, Destination in Extended Register File

```encoding
flt (XRF) : 100001 D 00000 001000100 TD:2 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD or xD) |
| TD | Destination Operand Size<br>Note: For the TD Field:<br>00—Single-Precision<br>01—Double-Precision<br>10—Double-Extended-Precision<br>11—Unused |
| S2 | Source 2 Register (rS2) |
