# clr — Clear Bit Field

*MC88100 User's Manual §3.4, printed page 3-39
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=39)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← (Source 1 ∧ (Bit-Field of 0s))

## Assembler syntax

```
clr   rD,rS1, W5<O5>
clr   rD,rS1,rS2
clr   rD,rS1,[<]O5[>]
```

## Exceptions

None

## Description

The **clr** instruction copies the contents of the **r**S1 register into the **r**D register
and inserts a field of zeros, of width W5, into the data. The field is offset from bit zero
of the **r**S1 register by the number of bits specified in the O5 field. For example, if W5
contains 5 and O5 contains 16, a field of 5 zeros is placed in bits 16 through 20 of the
**r**S1 operand. For triadic register addressing, bits 9–5 and bits 4–0 of the **r**S2 register
are used as the W5 and O5 fields, respectively, and the rest of the **r**S2 register is
ignored. If the specified field extends beyond bit 31, those bits are ignored.

The following illustration shows the operation of the **clr r**D, **r**S1, 5<16> instruction.

```
      31                                                              0
rS1  | 0 1 1 0 1 1 1 0 0 1 1 0 0 1 1 1 1 0 1 0 1 1 1 0 0 0 0 0 0 1 0 1 |

      31                  21 20     16 15                              0
rD   | 0 1 1 0 1 1 1 0 0 1 1 | 0 0 0 0 0 | 1 0 1 0 1 1 1 0 0 0 0 0 0 1 0 1 |
                             |<-WIDTH->|<----------- OFFSET ------------>|
```

## Instruction encoding

### Bit-Field Category — Register with 10-Bit Immediate

```encoding
clr (imm) : 111100 D S1 100000 W5:5 O5:5
```

### Bit-Field Category — Triadic Register

```encoding
clr : 111101 D S1 10000000000 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register |
| S1 | Source 1 Register |
| W5 | 5-Bit Unsigned Integer denoting a Bit-Field Width (0 denotes 32 bits) |
| O5 | 5-Bit Unsigned Integer denoting a Bit-Field Offset |
| S2 | Source 2 Register |

## Transcription notes

- In the illustration the WIDTH arrow spans bits 20–16 of **r**D (the cleared field) and the
  OFFSET arrow spans bits 15–0 (the 16 bits below it).
- The printed font does not distinguish the letter O from the digit 0 in "O5"; it is
  written O5 (offset), as in the field name.
