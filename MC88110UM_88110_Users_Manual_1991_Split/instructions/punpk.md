# punpk — Pixel Unpack

*MC88110 User's Manual §10.1, printed page 10-71
([PDF](../13-section-10-instruction-set.pdf#page=71)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Unpack (Source 1)

## Assembler syntax

```
punpk.n    rD,rS1
punpk.b    rD,rS1
punpk.h    rD,rS1
```

## Exceptions

Graphics (SFU2) Unimplemented

## Description

The **punpk** instruction places 4-, 8-, or 16-bit fields from the S1 register into the
lower half of fields twice as large (8, 16, or 32 bits) with zero fill. These fields are
then concatenated to form a 64-bit result that is placed in the D:D+1 register pair.

## Instruction encoding

### Graphics Category—Triadic Register

```encoding
punpk : 100010 D S1 01101 0000 T:2 00000
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| T | Bit Field Size<br>00—4-Bit (Nibble)<br>01—8-Bit (Byte)<br>10—16-Bit (Half-Word)<br>11—32-Bit (Word) |

## Transcription notes

- The T legend lists 11—32-Bit (Word), but the syntax has no word form and the
  description only covers 4-, 8- and 16-bit source fields (**.n**, **.b**, **.h** ↔ T =
  00, 01, 10).
