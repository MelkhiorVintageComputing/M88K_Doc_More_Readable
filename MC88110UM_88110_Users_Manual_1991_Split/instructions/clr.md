# clr — Clear Bit Field

*MC88110 User's Manual §10.1, printed pages 10-11–10-12
([PDF](../13-section-10-instruction-set.pdf#page=11)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← (Source 1 ∧ (Bit Field of 0's))

## Assembler syntax

```
clr      rD,rS1, W5<O5>
clr      rD,rS1,rS2
```

## Exceptions

None

## Description

The **clr** instruction reads the data from the S1 register and inserts a field of zeros into the data. The result is placed in the D register. The width of the bit field is specified by the W5 field, and the offset of the bit field from bit zero of the S1 data is specified by the O5 field. A W5 field of all zeros specifies a 32-bit wide bit field. If the specified field extends beyond bit 31 of the S1 data, those bits are ignored.

For triadic register addressing, bits 9–5 and bits 4–0 of the S2 register are used as the W5 and O5 fields, respectively, and the rest of the S2 register is ignored.

The following illustration shows the operation of the **clr** rD, rS1, 5<16> instruction. In this example, W5 contains 5 and O5 contains 16, thereby placing a field of five zeros in bits 16 through 20 of the S1 data.

```
      31                                                              0
     +-----------------------------------------------------------------+
 rS1 | 0 1 1 0 1 1 1 0 0 1 1 0 0 1 1 1 1 0 1 0 1 1 1 0 0 0 0 0 0 1 0 1 |
     +-----------------------------------------------------------------+

      31                   21 20     16 15                            0
     +----------------------+----------+-------------------------------+
 rD  | 0 1 1 0 1 1 1 0 0 1 1|0 0 0 0 0 |1 0 1 0 1 1 1 0 0 0 0 0 0 1 0 1|
     +----------------------+----------+-------------------------------+
                            |          |<----------- OFFSET ---------->|
                         -->|  WIDTH   |<--
```

## Instruction encoding

### Bit Field Category—Register with 10-Bit Immediate

```encoding
clr : 111100 D S1 100000 W5:5 O5:5
```

### Bit Field Category—Triadic Register

```encoding
clr : 111101 D S1 10000000000 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| W5 | 5 bit unsigned integer denoting a bit-field width (0 denotes 32 bits) |
| O5 | 5-bit unsigned integer denoting a bit-field offset |
| S2 | Source 2 Register (rS2) |

## Transcription notes

The bit-number ruler over the 10-bit-immediate diagram is misplaced: it prints "15 … 11" over the six-digit constant `100000` and "10 … 5" over W5. The six printed digits fill bits 15–10, so W5 is bits 9–5 and O5 bits 4–0 (as the description's "bits 9–5 and bits 4–0" and the 32-bit total require).
