# fcvt — Convert Floating-Point Precision

*MC88110 User's Manual §10.1, printed page 10-29
([PDF](../13-section-10-instruction-set.pdf#page=29)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Convert (Source 2)

## Assembler syntax

```
fcvt.sd   rD,rS2              fcvt.sd   xD,xS2
fcvt.ds   rD,rS2              fcvt.ds   xD,xS2
                              fcvt.sx   xD,xS2
                              fcvt.dx   xD,xS2
                              fcvt.xs   xD,xS2
                              fcvt.xd   xD,xS2
```

## Exceptions

Floating-Point Reserved Operand<br>
Floating-Point Overflow<br>
Floating-Point Underflow<br>
Floating-Point Inexact (if not masked)<br>
Floating-Point Unimplemented

## Description

The **fcvt** instruction checks the contents of the S2 register for a reserved operand (NaN,
denormalized, or unnormalized number). If a reserved operand is found, a floating-point
reserved operand exception is taken. If no reserved operand is found, the floating-point value
contained in the S2 register is converted from the precision designated by the source type
specifier to the precision designated by the destination type specifier with the sign of the
source operand being strictly preserved. The result of the conversion is placed in the D
register. Both the original operand and the converted operand must reside in the same register
file.

## Instruction encoding

### Floating-Point Category—Triadic Register

```encoding
fcvt : 100001 D 00000 R 000100 T2:2 TD:2 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD or xD) |
| S2 | Source 2 Register (rS2 or xS2) |
| R | 0—Source Operand in GRF<br>1—Source Operand in XRF |
| T2 | Source 2 Operand Size |
| TD | Destination Operand Size<br>Note: For the T2 and TD Fields:<br>00—Single-Precision<br>01—Double-Precision<br>10—Double-Extended-Precision<br>11—Unused |

## Transcription notes

- The bit-number ruler over the fixed field after R reads `14 … 9` (six bits `000100`), so
  there is no separate T1 position; Table 10-3 shows the same bits split as `0001` (bits 14–11)
  and `00` (bits 10–9, the T1 position).
- Unlike the other floating-point pages, this page has no NOTE on infinity arithmetic or
  paragraph on TCFP mode, and does not mention SFU1 being disabled, although Floating-Point
  Unimplemented is listed among the exceptions.
