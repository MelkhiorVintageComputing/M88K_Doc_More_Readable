# mak — Make Bit Field

*MC88110 User's Manual §10.1, printed pages 10-53–10-54
([PDF](../13-section-10-instruction-set.pdf#page=53)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** (bit field) Destination ← (bit field) of Source 1

## Assembler syntax

```
mak       rD,rS1,W5<O5>
mak       rD,rS1,rS2
```

## Exceptions

None

## Description

The **mak** instruction extracts a bit field from the S1 register. The bit field, whose
width is specified by the W5 field, begins with the least significant bit of the S1
register. The extracted field is placed in the D register, offset from the least
significant bit by the amount specified in the O5 field. Any bits outside of the field are
cleared. If any bits of the extracted field fall outside of the D register, those bits are
ignored.

For triadic register addressing, bits 9–5 and bits 4–0 of the S2 register are used for the
W5 and O5 fields, respectively, and the rest of S2 is ignored.

The following illustration shows the operation of the **mak** instruction:

```
       31                                                      0
      +-----------------------------------------+---------------+
  rS1 | X X X X X X X X X X X X X X X X X X X X |   BIT-FIELD   |
      +-----------------------------------------+---------------+

       31                                                      0
      +--------------------+-----------+------------------------+
  rD  | 0 0 0 0 0 0 0 0 0  | BIT-FIELD | 0 0 0 0 0 0 0 0 0 0 0  |
      +--------------------+-----------+------------------------+
                           |<- WIDTH ->|<------- OFFSET ------->|
```

When the W5 field contains all zeros (specifying a width of 32 bits), the **mak**
instruction operates as a shift left instruction. The O5 field specifies the number of
positions to shift, and the low-order bits are zero filled in the D register. The
following illustration shows an example of a shift left operation using the
**mak rD,rS1,30<5>** instruction:

```
       IGNORED
      +---------+
      |         |
      +---------+----------------------------------------------------+
  rS1 |1 1 1 1 1|1 1 0 1 1 1 1 1 1 1 0 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 |
      +---------+----------------------------------------------------+
        \                                                          \
         \_________                                     ___________\
                   \                                   /
      +------------------------------------------------+-----------+
  rD  |1 1 0 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 1 1 1 1 1 1 0|0 0 0 0 0|
      +------------------------------------------------+-----------+
                                                       |           |
                                                       +-----------+
                                                         ZERO FILL
```

## Instruction encoding

### Bit Field Category—Register with 10-Bit Immediate

```encoding
mak : 111100 D S1 101000 W5:5 O5:5
```

### Bit Field Category—Triadic Register

```encoding
mak : 111101 D S1 10100000000 S2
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

- In the first illustration the number of `X` and `0` filler characters is not
  significant; the drawing above is schematic.
- The shift-left example is printed inconsistently. Each row shows only 31 digits, not 32:
  rS1 is printed as `11111` (IGNORED) followed by `110 1111111 0 111111 0 1111111 0`
  (26 digits), and rD as `110 1111111 0 1111111 0 111111 0` (26 digits) followed by
  `00000` (ZERO FILL). The runs of ones between the zeros are 7, 6, 7 in rS1 but 7, 7, 6
  in rD, so the shifted rD does not exactly reproduce the low bits of rS1. Digits are
  reproduced exactly as printed (checked by pixel-column measurement of a 300 dpi
  render).
- The example's text introduces the W5 = 0 (width 32) case but then uses `30<5>`
  (width 30, offset 5). The result is the same here, because the 3 extra bits dropped by
  the 30-bit width would have been shifted out of rD anyway. Kept as printed.
