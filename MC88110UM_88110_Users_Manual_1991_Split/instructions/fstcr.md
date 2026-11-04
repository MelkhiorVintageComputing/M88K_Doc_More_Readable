# fstcr — Store To Floating-Point Control Register

*MC88110 User's Manual §10.1, printed page 10-39
([PDF](../13-section-10-instruction-set.pdf#page=39)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Floating-Point Control Register ← Destination

## Assembler syntax

```
fstcr      rS1,fcrD
```

## Exceptions

Floating-Point Privilege Violation<br>
Floating-Point Unimplemented

## Description

The **fstcr** instruction moves the contents of the S1 register to the
floating-point unit control register specified by the FCRD field. Floating-point control
register **fcr0** is a privileged register and can only be accessed in the supervisor mode.
Floating-point control registers **fcr62** and **fcr63** are the floating-point control and status
registers, respectively, and can be accessed in either the supervisor or user mode.

Floating-point control registers **fcr1** through **fcr61** are unimplemented and privileged.
An **fstcr** instruction which addresses any of these registers causes a floating-point
unimplemented exception in supervisor mode, or a floating-point privilege violation
exception in user mode.

## Instruction encoding

### Floating-Point Category—Control Register

```encoding
fstcr : 100000 00000 S1 10001 FCRD:6 S2
```

### Fields

| Field | Meaning |
|---|---|
| S1 | Source 1 Register (rS1) |
| FCRD | Floating-Point Control Destination Register |
| S2 | Source 2 Register (rS2)<br>Note: S1 and S2 must contain the same value. |

## Transcription notes

- The **Operation** line is printed as "Floating-Point Control Register ← Destination",
  although the instruction has no destination register (bits 25–21 are 00000) and the
  description says the value moved is the contents of the S1 register; "Source 1" is
  presumably meant.
- The assembler syntax names only rS1, but the encoding has both an S1 field (bits 20–16)
  and an S2 field (bits 4–0); the field legend notes that they must contain the same value.
