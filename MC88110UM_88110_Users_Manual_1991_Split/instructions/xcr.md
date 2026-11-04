# xcr — Exchange Control Register (Privileged Instruction)

*MC88110 User's Manual §10.1, printed page 10-89
([PDF](../13-section-10-instruction-set.pdf#page=89)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** (temp)← Source 1<br>
Destination Register ← Control Register<br>
Control Register ← (temp )

## Assembler syntax

```
xcr     rD,rS1,crS/D
```

## Exceptions

Privilege Violation<br>
Unimplemented Opcode

## Description

The **xcr** instruction copies the data contained in the S1 register to the control register
specified by the CRS/D field, and the contents of the specified control register are loaded
into the D register. The general control registers can only be accessed in supervisor mode;
a privilege violation occurs if they are accessed in user mode. If the CRS/D field specifies
an reserved control register, then a unimplemented opcode exception occurs.

## Instruction encoding

### Load/Store/Exchange Category—Control Register

```encoding
xcr : 100000 D S1 11000 CRS/D:6 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register |
| CRS/D | Control Register Source and/or Destination |
| S2 | Source 2 Register<br>Note: The S1 and S2 fields must contain the same register number. |

## Transcription notes

- "an reserved control register" and "a unimplemented opcode exception" are printed with
  these articles. Kept as printed.
