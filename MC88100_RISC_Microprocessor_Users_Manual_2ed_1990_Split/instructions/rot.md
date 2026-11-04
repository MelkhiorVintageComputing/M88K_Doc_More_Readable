# rot — Rotate Register

*MC88100 User's Manual §3.4, printed page 3-76
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=76)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 rotated by O5

## Assembler syntax

```
rot     rD,rS1,<O5>
rot     rD,rS1,rS2
```

## Exceptions

None

## Description

The **rot** instruction rotates the bits in the **rS1** register to the right by the number of bits
specified in the O5 field. The result is placed in the **rD** register. For triadic register
addressing, the five low-order bits of the data contained in the **rS2** register are used as the
O5 field. Bits 5 through 9 in the **rS2** register should be zero to guarantee future
compatibility; the other bits are ignored.

## Instruction encoding

### Bit-Field Category — Register with 10-Bit Immediate

```encoding
rot : 111100 D S1 101010 00000* O5:5
```

\*The MC88100 does not decode these bits; however, they should be assembled as shown to guarantee
compatibility with future implementations.

### Bit-Field Category — Triadic Register

```encoding
rot : 111101 D S1 101010 00000 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register |
| S1 | Source 1 Register |
| O5 | 5-Bit Unsigned Integer denoting a Bit-Field Offset |
| S2 | Source 2 Register |

## Transcription notes

The legend line for S2 is printed without its colon ("S2 Source 2 Register").
