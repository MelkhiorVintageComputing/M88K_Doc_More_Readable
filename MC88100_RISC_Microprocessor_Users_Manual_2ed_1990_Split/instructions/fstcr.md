# fstcr — Store to Floating-Point Control Register

*MC88100 User's Manual §3.4, printed page 3-59
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=59)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Floating-Point Control Register ← Destination

## Assembler syntax

```
fstcr   rS1,fcrD
```

## Exceptions

Floating-Point Privilege Violation

## Description

The contents of the general-purpose register specified by the S1 field is stored to the FPU
control register specified by the FCRD field. Floating-point control registers **fcr8–fcr0** are
privileged registers and can only be accessed in the supervisor mode. Registers **fcr63** and
**fcr62** are the floating-point control and status registers, respectively, and can be accessed in
either the supervisor or user mode. Registers **fcr8–fcr1** are read only, and an **fstcr**
instruction addressing these registers performs a null operation.

Registers **fcr61–fcr9** are currently unimplemented but are privileged. An **fstcr** instruction
to any of these registers performs a null operation in supervisor mode and causes a floating-point
privilege violation exception in user mode.

## Instruction encoding

### Floating-Point Category — Control Register

```encoding
fstcr : 100000 00000* S1 10001 FCRD:6 S2
```

\*The MC88100 does not decode these bits; however, they should be assembled as shown to guarantee
compatibility with future implementations.

### Fields

| Field | Meaning |
|---|---|
| S1 | Source 1 Register |
| FCRD | Floating-Point Control Destination Register |
| S2 | Source 2 Register<br>**Note:** S1 and S2 fields must contain the same value. |

## Transcription notes

The operation is printed "Floating-Point Control Register ← Destination", although the value
stored comes from the register specified by the S1 field (Source 1), as the description says.
