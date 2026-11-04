# mov — Register-To-Register Move

*MC88110 User's Manual §10.1, printed pages 10-56–10-57
([PDF](../13-section-10-instruction-set.pdf#page=56)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 2

## Assembler syntax

```
mov.s     rD,xS2
mov.d     rD,xS2
mov.s     xD,rS2
mov.d     xD,rS2
mov       xD,xS2
```

## Exceptions

Floating-Point Unimplemented

## Description

The **mov** instruction moves the data from the S2 register to the D register using the
specified precision for both the source and destination registers. When data is moved
within the extended register file, the entire contents of the register are moved, so it
is not necessary to specify an operand precision. When single- or double-precision data
is moved from the general register file to the extended register file, the value of the
unused bits is undefined. Double-precision operands require a register pair when moved
into the general register file, and no double-extended-precision values may be moved into
or out of the general register file.

The **mov** instruction may not be used to move data between registers in the general
register file. Also, the **mov** instruction may not be used to move
double-extended-precision data between the two register files. If a
double-extended-precision value must be stored in the general register file, it should be
moved via memory using **st** and **ld** instructions.

## Instruction encoding

### Floating-Point Category—Triadic Register (Destination Operand in GRF)

```encoding
mov (GRF) : 100001 D 00000 1100000 T2:2 00 S2
```

### Floating-Point Category—Triadic Register (Destination Operand in XRF)

```encoding
mov (XRF) : 100001 D 00000 R 100001 T2*:2 00 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD or xD) |
| S2 | Source 2 Register (rS2 or xS2) |
| R | 0—Source Operand in GRF<br>1—Source Operand in XRF |
| T2 | Source 2 Operand Size<br>00—Single Precision<br>01—Double Precision<br>10—Unused<br>11—Unused |
| T2\* | If R = 1 then T2\* = 10 (Double-Extended-Precision in XRF), else T2\* = T2 |

## Transcription notes

- This page labels bits 8–7 of the GRF-destination diagram plain **T2** and those of the
  XRF-destination diagram **T2\***. Table 10-3 instead writes `T2*` for **mov** (GRF) and
  `T2†` for **mov** (XRF). The encoding lines keep the page's labels.
