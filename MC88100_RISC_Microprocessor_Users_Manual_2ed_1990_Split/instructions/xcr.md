# xcr — Exchange Control Register (Privileged Instruction)

*MC88100 User's Manual §3.4, printed page 3-91
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=91)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** (temp) ← Source 1<br>
Destination Register ← Control Register<br>
Control Register ← (temp)

## Assembler syntax

```
xcr     rD,rS1,crS/D
```

## Exceptions

Privilege Violation

## Description

The data contained in the general-purpose register specified by the source
1 field of the instruction is copied into the control register specified by the CRS/D field,
while the contents of the specified control register are loaded into the general-purpose
register specified by the D field.

## Instruction encoding

### Load/Store/Exchange Category — Control Register

```encoding
xcr : 100000 D S1 11000 CRS/D:6 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register |
| S1 | Source 1 Register |
| CRS/D | Control Register Source and Destination |
| S2 | Source 2 Register<br>**Note:** S1 and S2 fields must contain the same register number. |

## Transcription notes

- The control-register field is labelled "CRS/D" in the diagram and the legend (and the
  syntax writes `crS/D`); the summary table labels the same field "CRS/CRD".
