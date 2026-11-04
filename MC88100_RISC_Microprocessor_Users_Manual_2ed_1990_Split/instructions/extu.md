# extu — Extract Unsigned Bit Field

*MC88100 User's Manual §3.4, printed pages 3-46–3-47
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=46)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← (zero-extended bit field) of Source 1

## Assembler syntax

```
extu    rD,rS1,W5<O5>
extu    rD,rS1,rS2
extu    rD,rS1,[<]O5[>]
```

## Exceptions

None

## Description

The **extu** instruction extracts a bit field from the **rS1** register. The bit-field width is
specified by the W5 field, and the offset from the least significant bit is specified by the O5
field. The extracted bit field is zero extended to 32 bits and placed in the **rD** register. For
triadic register addressing, bits 9–5 and 4–0 of the register specified by the **rS2** field are
used for the W5 and O5 fields, respectively, and the rest of **rS2** is ignored. If the field
extends beyond bit 31, then the result is zero extended in the destination register. The following
illustration shows the operation of the **extu** instruction.

```text
       31                 21 20     16 15                            0
rS1   |X X X X X X X X X X X|BIT-FIELD|X X X X X X X X X X X X X X X X|
                            |< WIDTH >|<---------- OFFSET ----------->|

       31                                                            0
rD    |0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0|BIT-FIELD|
                                                            |< WIDTH >|
```

When the W5 field contains all zeros (specifying a width of 32 bits), this instruction operates as
a logical shift right instruction. The offset specifies the number of positions to shift. The
high-order bits are zero filled in the destination register. The following illustration shows an
example of a shift operand with the **extu** instruction:

```text
                              WIDTH = 32, OFFSET = 5
       31                                                            0
rS1   |1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 1 1 1|1 1 1 1 0|
       \                                                     \
         \                                                      \
       31                                                            0
rD    |0 0 0 0 0|1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 1 1 1|
       \_______/
       ZERO FILL
```

## Instruction encoding

### Bit-Field Category — Register with 10-Bit Immediate

```encoding
extu : 111100 D S1 100110 W5:5 O5:5
```

### Bit-Field Category — Triadic Register

```encoding
extu : 111101 D S1 10011000000 S2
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
- The second illustration is introduced as "an example of a shift operand" (sic; the **ext** page
  says "shift operation"). Unlike the **ext** page, its rS1 ruler shows only bits 31 and 0 (no 5/4
  labels) and its rD ruler has no "26"; the diagonal lines are only approximated here.
