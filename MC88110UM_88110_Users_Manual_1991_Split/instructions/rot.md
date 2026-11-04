# rot — Rotate Register

*MC88110 User's Manual §10.1, printed page 10-72
([PDF](../13-section-10-instruction-set.pdf#page=72)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 rotated by O5

## Assembler syntax

```
rot    rD,rS1,<O5>
rot    rD,rS1,rS2
```

## Exceptions

None

## Description

The **rot** instruction rotates the bits in the S1 register to the right by the number of
bits specified in the O5 field. The result is placed in the D register. For triadic
register addressing, bits 4–0 of the S2 register are used as the O5 field. Bits 9–5 in the
S2 register should be zero to guarantee future compatibility; the other bits in the S2
register are ignored.

## Instruction encoding

### Bit Field Category—Register with 10-Bit Immediate

```encoding
rot : 111100 D S1 101010 00000 O5:5
```

### Bit Field Category—Triadic Register

```encoding
rot : 111101 D S1 10101000000 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| O5 | 5-bit unsigned integer denoting a bit-field offset |
| S2 | Source 2 Register (rS2) |
