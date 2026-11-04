# psubs — Pixel Subtract and Saturate

*MC88110 User's Manual §10.1, printed page 10-70
([PDF](../13-section-10-instruction-set.pdf#page=70)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1–Source 2

## Assembler syntax

```
psubs.u.b     rD,rS1,rS2
psubs.u.h     rD,rS1,rS2
psubs.u       rD,rS1,rS2
psubs.us.b    rD,rS1,rS2
psubs.us.h    rD,rS1,rS2
psubs.us      rD,rS1,rS2
psubs.s.b     rD,rS1,rS2
psubs.s.h     rD,rS1,rS2
psubs.s       rD,rS1,rS2
```

## Exceptions

Graphics (SFU2) Unimplemented

## Description

The **psubs** instruction subtracts the 8-, 16-, or 32-bit pixel fields in the S2:S2+1
register pair from equivalent fields in the S1:S1+1 register pair and places the result in
the D:D+1 register pair. The subtraction is carried out using signed (**.s**), unsigned
(**.u**), or mixed (**.us**) saturation arithmetic. See **Section 5 Graphics Processing
Unit** for more information on saturation arithmetic.

## Instruction encoding

### Graphics Category—Triadic Register

```encoding
psubs : 100010 D S1 00110 00 S:2 T:2 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| S2 | Source 2 Register (rS2) |
| T | Bit Field Size<br>00—Unused<br>01—8-bit<br>10—16-bit<br>11—32-bit |
| S | Saturation Mode<br>00—Non-Saturating (Unused for **psubs**)<br>01—Unsigned–Unsigned = Unsigned Saturation<br>10—Unsigned–Signed = Signed Saturation<br>11—Signed–Signed = Signed Saturation |

## Transcription notes

- The S legend entry 10 reads "Unsigned–Signed = **Signed** Saturation" (as on the
  **padds** page), whereas Table 10-4's legend in [OPCODES.md](../OPCODES.md) reads
  "unsigned ± signed = **unsigned** saturation". Transcribed as printed here.
- The T legend gives 00 as "Unused"; Table 10-4's legend gives "4-bit (valid only for
  punpk)".
