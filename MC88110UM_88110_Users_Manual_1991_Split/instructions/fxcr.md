# fxcr — Exchange Floating-Point Control Register

*MC88110 User's Manual §10.1, printed page 10-42
([PDF](../13-section-10-instruction-set.pdf#page=42)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Floating-Point Control Register<br>
Floating-Point Control Register ← Source 1

## Assembler syntax

```
fxcr       rD,rS1,fcrS/D
```

## Exceptions

Floating-Point Privilege Violation<br>
Floating-Point Unimplemented

## Description

The **fxcr** instruction transfers the contents of the S1 register to the
floating-point unit control register specified by the FCRS/D field and transfers the
contents of the **fcr**S/D register to the D register. Floating-point control register **fcr0** is a
privileged register and can only be accessed in the supervisor mode. Floating-point
control registers **fcr62** and **fcr63** are the floating-point control and status registers,
respectively, and can be accessed in either the supervisor or the user mode.

Floating-point control registers **fcr1** through **fcr61** are unimplemented and privileged.
An **fxcr** instruction which address any of these registers causes a floating-point
unimplemented exception in supervisor mode, or a floating-point privilege violation
exception in user mode.

## Instruction encoding

### Floating-Point Category—Control Register

```encoding
fxcr : 100000 D S1 11001 FCRS/D:6 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| FCRS/D | Floating-Point Control Register Source/Destination (fcrS/D) |
| S2 | Source 2 Register (rS2)<br>Note: The S1 and S2 fields must contain the same value. |

## Transcription notes

- "An **fxcr** instruction which address any of these registers" is printed as is
  ("addresses" intended).
- The assembler syntax names only rS1, but the encoding has both an S1 field (bits 20–16)
  and an S2 field (bits 4–0); the field legend notes that they must contain the same value.
