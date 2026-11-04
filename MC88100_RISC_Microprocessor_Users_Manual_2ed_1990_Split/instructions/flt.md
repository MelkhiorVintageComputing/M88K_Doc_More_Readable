# flt — Convert Integer to Floating Point

*MC88100 User's Manual §3.4, printed page 3-57
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=57)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Float (Source 2)

## Assembler syntax

```
flt.ss    rD,rS2
flt.ds    rD,rS2
```

## Exceptions

Floating-Point Inexact (if not masked)<br>
Floating-Point Unimplemented

## Description

The signed integer number contained in the **rS2** register is converted to floating-point
representation. The result is placed in the **rD** register. The **rS2** can only be specified as
single precision because it is an integer, but the destination register can be single or double
precision (not **r0**). If **r0** is specified as the destination register or if execution of
**flt** is attempted while the FPU is disabled, a floating-point unimplemented exception is taken.

**SECTION 2 PROGRAMMING MODEL** and **SECTION 6 EXCEPTIONS** contain more information on the
floating-point implementation.

## Instruction encoding

### Floating-Point Category — Triadic Register

```encoding
flt : 100001 D 00000001000000 TD:2 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (**r0** not allowed) |
| TD | Destination Operand Size<br>**Note:** For the TD Field:<br>00 – Single Precision<br>01 – Double Precision |
| S2 | Source 2 Register |
