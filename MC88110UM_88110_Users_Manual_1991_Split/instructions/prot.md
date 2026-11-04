# prot — Pixel Rotate Left

*MC88110 User's Manual §10.1, printed page 10-68
([PDF](../13-section-10-instruction-set.pdf#page=68)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 rotated left

## Assembler syntax

```
prot    rD,rS1,<O6>
prot    rD,rS1,rS2
```

## Exceptions

Graphics (SFU2) Unimplemented

## Description

The **prot** instruction rotates the value in the S1:S1+1 register pair to the left by
either the number of bits specified in the S2 register or by the 6-bit immediate value
specified in the O6 field, with the result being placed in the D:D+1 register pair. The
rotation count must be an integral multiple of 4 bits in the range of 0 to 60 bits. If a
nonintegral multiple of 4 bits is specified, the rotation count will be truncated to the
next lower integral multiple of 4 bits. A count greater than 60 bits will be truncated to
less than or equal to 60 bits.

## Instruction encoding

### Graphics Category—Triadic Register

```encoding
prot : 100010 D S1 01111 0000 00 S2
```

### Graphics Category—Register with 6-Bit Immediate

```encoding
prot : 100010 D S1 01110 R:4 00 00000
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| S2 | Source 2 Register (rS2) |
| R | Rotation Size<br>0000—Rotate 64-bit register pair left 0 (or 64) bits<br>0001—Rotate left 4 bits<br>0010—Rotate left 8 bits<br>r r r r—Rotate left (r r r r x 4) bits |

> **NOTE**
>
> The nibble-wise (4-bit) rotation count is specified in bits 5–2 of **r**S2. Other bits
> (31–6, 1–0) are ignored, but should be set to zero to assure future compatibility.

## Transcription notes

- The syntax and description refer to a 6-bit immediate "O6" field and the caption reads
  "Register with 6-Bit Immediate", but the encoding box has no O6 field: it holds the
  4-bit R field (bits 10–7, rotation in units of 4 bits) followed by fixed zeros. The O6
  value presumably encodes as R = O6 / 4 (O6 bits 5–2), matching the NOTE about bits 5–2
  of rS2.
- The NOTE is printed after the field legend, at the bottom of the page; kept in that
  position.
- Table 10-4 in [OPCODES.md](../OPCODES.md) marks the S2 field of the triadic form with a
  footnote (S2\*); this page shows plain "S2" in the box.
