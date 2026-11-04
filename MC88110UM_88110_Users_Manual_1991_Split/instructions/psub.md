# psub — Pixel Subtract

*MC88110 User's Manual §10.1, printed page 10-69
([PDF](../13-section-10-instruction-set.pdf#page=69)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1–Source 2

## Assembler syntax

```
psub.b    rD,rS1,rS2
psub.h    rD,rS1,rS2
psub      rD,rS1,rS2
```

## Exceptions

Graphics (SFU2) Unimplemented

## Description

The **psub** instruction subtracts the 8-, 16-, or 32-bit pixel fields in the S2:S2+1
register pair from equivalent fields in the S1:S1+1 register pair and places the result in
the D:D+1 register pair. The subtraction is carried out using modulo 2<sup>T</sup>
arithmetic, where T is the number of bits in each field. Overflow and underflow conditions
wrap around within the fields, rather than causing exceptions.

## Instruction encoding

### Graphics Category—Triadic Register

```encoding
psub : 100010 D S1 00110 0000 T:2 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| S2 | Source 2 Register (rS2) |
| T | Bit Field Size<br>00—Unused<br>01—8-bit<br>10—16-bit<br>11—32-bit |

## Transcription notes

- The T legend gives 00 as "Unused"; Table 10-4's legend in [OPCODES.md](../OPCODES.md)
  gives "4-bit (valid only for punpk)".
