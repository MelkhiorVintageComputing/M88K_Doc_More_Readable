# ext — Extract Signed Bit Field

*MC88110 User's Manual §10.1, printed pages 10-17–10-18
([PDF](../13-section-10-instruction-set.pdf#page=17)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← (sign-extended bit field) of Source 1

## Assembler syntax

```
ext     rD,rS1,W5<O5>
ext     rD,rS1,rS2
```

## Exceptions

None

## Description

The **ext** instruction extracts a bit field from the S1 register. The bit-field width is
specified by the W5 field, and the offset of the bit field from bit 0 of the S1 register is
specified by the O5 field. The extracted bit field is sign-extended to 32 bits and placed in
the D register. If the bit field extends beyond bit 31 of the S1 register, then bit 31 is used
as the sign bit and is extended in the D register.

For triadic register addressing, bits 9-5 and 4-0 of the S2 register are used for the W5 and
O5 fields, respectively and the rest of the S2 register is ignored.

The following illustration shows the operation of the **ext** instruction:

```
                                 SIGNED
                                  BIT
                                 FIELD
                               ____|____
    rS1 |X X X X X X X X X X X|S Y Y Y Y|X X X X X X X X X X X X X X X X|
                               |         |<----------- OFFSET ------------>|
                            -->|  WIDTH  |<--                    SIGNED
                                                                BIT FIELD
                                                               ____|____
    rD  |S S S S S S S S S S S S S S S S S S S S S S S S S S S|S Y Y Y Y|
                                                           -->|  WIDTH  |<--
```

When the W5 field contains all zeros (specifying a bit field width of 32 bits), the **ext**
instruction operates as an arithmetic shift right instruction. The O5 field specifies the
number of positions to shift, and the high-order bits are sign filled in the D register. The
following illustration shows an example of a shift operation performed by the **ext**
instruction:

```
                          WIDTH = 32, OFFSET = 5
    rS1 |1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 1 1 1|1 1 1 1 0|
         \                                                      \
          \________                                              \________
                   \                                                      \
    rD  |1 1 1 1 1|1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 1 1 1|
        |_________|
             |
          EXTENDED
          SIGN BIT
```

## Instruction encoding

### Bit Field Category—Register with 10-Bit Immediate

```encoding
ext : 111100 D S1 100100 W5:5 O5:5
```

### Bit Field Category—Triadic Register

```encoding
ext : 111101 D S1 10010000000 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| W5 | 5-bit unsigned integer denoting a bit-field width (0 denotes 32 bits) |
| O5 | 5-bit unsigned integer denoting a bit-field offset |
| S2 | Source 2 Register (rS2) |

## Transcription notes

- In the Register with 10-Bit Immediate diagram, the bit-number ruler is printed as
  `15 … 11 | 10 … 5 | 4 … 0`, i.e. it places the six fixed bits `100100` under bits 15–11 and
  W5 under bits 10–5; taken literally that is 6 + 6 + 5 = 17 bits for bits 15–0. The six
  printed digits and the five-bit W5 (legend, and the triadic description "bits 9-5")
  give the boundaries used above: fixed bits 15–10, W5 bits 9–5, O5 bits 4–0, which also
  agrees with Table 10-5.
- The ASCII drawings reproduce the two printed illustrations; arrows and leader lines are
  approximated. In the first illustration the page draws 11 X's, the 5-bit `S Y Y Y Y`
  field and 16 X's in rS1, and 27 S's plus `S Y Y Y Y` in rD.
