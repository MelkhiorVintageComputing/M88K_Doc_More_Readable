# padd — Pixel Add

*MC88110 User's Manual §10.1, printed page 10-62
([PDF](../13-section-10-instruction-set.pdf#page=62)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 + Source 2

## Assembler syntax

```
padd.b    rD,rS1,rS2
padd.h    rD,rS1,rS2
padd      rD,rS1,rS2
```

## Exceptions

Graphics (SFU2) Unimplemented

## Description

The **padd** instruction adds the 8-, 16-, or 32-bit pixel fields contained in the S1:S1+1
register pair to equivalent fields in the S2:S2+1 register pair and places the result in
the registers D:D+1. The addition is carried out using modulo 2<sup>T</sup> arithmetic,
where T is the number of bits in each field. Overflow and underflow conditions wrap around
within the fields rather than causing exceptions.

## Instruction encoding

### Graphics Category—Triadic Register

```encoding
padd : 100010 D S1 00100 0000 T:2 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| S2 | Source 2 Register (rS2) |
| T | Bit Field Size<br>00—Unused<br>01—8-bit<br>10—16-bit<br>11—32-bit |

## Transcription notes

- The T legend on this page gives 00 as "Unused"; the graphics summary legend in
  [OPCODES.md](../OPCODES.md) (Table 10-4) gives 00 as "4-bit (valid only for punpk)".
  Both are consistent in that 00 is not a valid size for **padd**.
