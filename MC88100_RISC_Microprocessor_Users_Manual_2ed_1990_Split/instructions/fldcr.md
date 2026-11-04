# fldcr — Load from Floating-Point Control Register

*MC88100 User's Manual §3.4, printed page 3-56
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=56)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Floating-Point Control Register

## Assembler syntax

```
fldcr   rD,fcrS
```

## Exceptions

Floating-Point Privilege Violation

## Description

The contents of the floating-point unit control register specified by the FCRS field is loaded in
the general-purpose register specified by the D field. Floating-point control registers
**fcr8–fcr0** are privileged registers and can only be accessed in the supervisor mode. Registers
**fcr63** and **fcr62** are the floating-point control and status registers, respectively, and can
be accessed in either the supervisor or user mode.

Registers **fcr61–fcr9** are currently unimplemented but are privileged. A load from these
registers returns zeros to **rD** when executed in the supervisor mode in the current
implementation, and causes a floating-point privilege violation exception when executed in the
user mode.

Refer to **SECTION 6 EXCEPTIONS** for more information on FPU control registers.

## Instruction encoding

### Floating-Point Category — Control Register

```encoding
fldcr : 100000 D 00000* 01001 FCRS:6 00000*
```

\*The MC88100 does not decode these bits; however, they should be assembled as shown to guarantee
compatibility with future implementations.

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register |
| FCRS | Floating-Point Control Register Source |

## Transcription notes

This page of the scan is damaged in places (mnemonic in the syntax line, "contents", "in",
"fcr8", "Registers", "and", "currently", "floating-point", "for"); the words were restored from
context. In the encoding, the fourth bit of the 15–11 box (bit 12) is partly broken off; it is read
as 0, giving 01001 as in Table 3-10.
