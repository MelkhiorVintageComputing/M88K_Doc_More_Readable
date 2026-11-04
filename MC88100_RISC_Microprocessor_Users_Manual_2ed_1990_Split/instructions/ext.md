# ext — Extract Signed Bit Field

*MC88100 User's Manual §3.4, printed pages 3-44–3-45
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=44)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← (sign-extended bit field) of Source 1

## Assembler syntax

```
ext     rD,rS1,W5<O5>
ext     rD,rS1,rS2
ext     rD,rS1,[<]O5[>]
```

## Exceptions

None

## Description

The **ext** instruction extracts a bit field from the **rS1** register. The bit-field width is
specified by the W5 field, and the offset from the least significant bit is specified by the O5
field. The extracted bit field is sign extended to 32 bits and placed in the **rD** register. For
triadic register addressing, bits 9–5 and 4–0 of the **rS2** register are used for the W5 and O5
fields, respectively, and the rest of the **rS2** register is ignored. If the bit field extends
beyond bit 31, then bit 31 is used as the sign bit and is extended in the destination register.
The following illustration shows the operation of the **ext** instruction.

```text
                             SIGNED BIT
                               FIELD
                             /~~~~~~~\
       31                 21           15                            0
rS1   |X X X X X X X X X X X|S Y Y Y Y|X X X X X X X X X X X X X X X X|
                            |< WIDTH >|<---------- OFFSET ----------->|

                                                             SIGNED BIT FIELD
       31
rD    |S S S S S S S S S S S S S S S S S S S S S S S S S S S|S Y Y Y Y|
                                                            |< WIDTH >|
```

When the W5 field contains all zeros (specifying a width of 32 bits), this instruction operates as
an arithmetic shift right instruction. The offset specifies the number of positions to shift. The
high-order bits are sign filled in the destination register. The following illustration shows an
example of a shift operation with the **ext** instruction:

```text
                              WIDTH = 32, OFFSET = 5
       31                                                  5 4       0
rS1   |1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 1 1 1|1 1 1 1 0|
       \                                                     \
         \                                                      \
       31        26                                                  0
rD    |1 1 1 1 1|1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 1 1 1|
       \_______/
       EXTENDED
       SIGN BIT
```

## Instruction encoding

### Bit-Field Category — Register with 10-Bit Immediate

```encoding
ext : 111100 D S1 100100 W5:5 O5:5
```

### Bit-Field Category — Triadic Register

```encoding
ext : 111101 D S1 10010000000 S2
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

- The offset field is typeset as "05" (with a glyph indistinguishable from a digit zero) in the
  assembler syntax, the description, the encoding box and the legend; it is written O5 here, as in
  the rest of the manual's bit-field instructions.
- In the first illustration, the bit number "21" is printed at the left edge of the S Y Y Y Y field
  (i.e. above the last X, bit 21) and "15" at its right edge, so the pictured field occupies bits
  20–16, with an offset of 16 bits; the WIDTH and OFFSET arrows are drawn as reproduced.
- The diagonal lines in the second illustration connect the rS1 field boundaries (bit 31, and the
  5/4 boundary) to their positions in rD (bit 26 and bit 0); they are only approximated here.
