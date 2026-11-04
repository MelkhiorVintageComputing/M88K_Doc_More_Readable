# padds — Pixel Add and Saturate

*MC88110 User's Manual §10.1, printed page 10-63
([PDF](../13-section-10-instruction-set.pdf#page=63)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 + Source 2

## Assembler syntax

```
padds.u.b     rD,rS1,rS2
padds.u.h     rD,rS1,rS2
padds.u       rD,rS1,rS2
padds.us.b    rD,rS1,rS2
padds.us.h    rD,rS1,rS2
padds.us      rD,rS1,rS2
padds.s.b     rD,rS1,rS2
padds.s.h     rD,rS1,rS2
padds.s       rD,rS1,rS2
```

## Exceptions

Graphics (SFU2) Unimplemented

## Description

The **padds** instruction adds the 8-, 16-, or 32-bit pixel fields contained in the
S1:S1+1 register pair to equivalent fields in the S2:S2+1 register pair and places the
result in the registers D:D+1. The addition is carried out using signed (**.s**), unsigned
(**.u**), or mixed (**.us**) saturation arithmetic. See **Section 5 Graphics Processing
Unit** for more information on saturation arithmetic.

## Instruction encoding

### Graphics Category—Triadic Register

```encoding
padds : 100010 D S1 00100 00 S:2 T:2 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register |
| S2 | Source 2 Register |
| T | Bit Field Size<br>00—Unused<br>01—8-Bit<br>10—16-Bit<br>11—32-Bit |
| S | Saturation Mode<br>00—Nonsaturating (Unused for **padds**)<br>01—Unsigned + Unsigned = Unsigned Saturation<br>10—Unsigned + Signed = Signed Saturation<br>11—Signed + Signed = Signed Saturation |

## Transcription notes

- The S legend entry 10 on this page reads "Unsigned + Signed = **Signed** Saturation",
  whereas the graphics summary legend in [OPCODES.md](../OPCODES.md) (Table 10-4) reads
  "unsigned ± signed = **unsigned** saturation" for the same code. Transcribed as printed
  here; the two disagree.
- The legend labels for the source fields are printed with subscripts (S<sub>1</sub>,
  S<sub>2</sub>) while the box shows S1/S2; normalized to S1/S2.
- The T legend gives 00 as "Unused"; Table 10-4's legend gives "4-bit (valid only for
  punpk)".
