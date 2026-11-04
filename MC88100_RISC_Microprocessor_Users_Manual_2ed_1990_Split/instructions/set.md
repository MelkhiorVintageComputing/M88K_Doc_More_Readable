# set — Set Bit Field

*MC88100 User's Manual §3.4, printed page 3-78
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=78)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← (Source 1 ∨ (Bit Field of 1's))

## Assembler syntax

```
set     rD,rS1,W5<O5>
set     rD,rS1,rS2
set     rD,rS1,[<]O5[>]
```

## Exceptions

None

## Description

The **set** instruction reads the **rS1** register and inserts a field of ones, of
width W5, into the data. The offset from bit zero is specified (in bits) by the O5 field.
The result is placed in the **rD** register. For example, when W5 contains 5 and O5
contains 16, the destination register will contain the **rS1** operand with a field of five
ones in bit 16 through bit 20. For triadic register addressing, bits 9–5 and bits 4–0 of
the **rS2** register are used for the W5 and O5 fields, respectively. If the W5 field specifies
bits outside of the destination register, those bits are ignored.

The following illustration shows the operation of the **set rD,rS1,5<16>** instruction.

```
      31                                                              0
     +----------------------------------------------------------------+
rS1  |1 1 1 0 0 1 0 1 1 1 1 0 0 0 1 0 1 1 1 0 0 0 1 1 1 1 1 1 1 0 0 1|
     +----------------------------------------------------------------+

      31                                                              0
     +--------------------+----------+----------------------------------+
rD   |1 1 1 0 0 1 0 1 1 1 |1 1 1 1 1 |0 1 1 1 0 0 0 1 1 1 1 1 1 1 0 0 1|
     +--------------------+----------+----------------------------------+
                          |<-WIDTH-->|<------------ OFFSET ------------>|
```

## Instruction encoding

### Bit-Field Category — Register with 10-Bit Immediate

```encoding
set : 111100 D S1 100010 W5:5 O5:5
```

### Bit-Field Category — Triadic Register

```encoding
set : 111101 D S1 10001000000 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register |
| S1 | Source 1 Register |
| W5 | Unsigned 5-Bit Integer denoting a Bit-Field Width (0 denotes 32 bits) |
| O5 | Unsigned 5-Bit Integer denoting a Bit-Field Offset |
| S2 | Source 2 Register |

## Transcription notes

- The operator in the Operation line is printed as a "V" (logical OR); it is rendered ∨.
  The offset field is printed "05" in the syntax, the text and the legend (OCR-style
  ambiguity of the typeface); it is written O5 here, as in the other bit-field instructions.
- The rD row of the illustration is misdrawn by one bit position: as printed, the left box
  holds 10 digits (`1110010111`), the WIDTH box 5 ones, and the OFFSET box 17 digits
  (`01110001111111001`), i.e. it shows a field of ones in bits 21–17 (the result of
  **set rD,rS1,5<17>**), not bits 20–16 as the caption and the text say. The rD row
  above is reproduced as printed (it is 32 bits long, so the box drawing is wider than rS1's).
  The correct result of **set rD,rS1,5<16>** for the rS1 shown would be
  `11100101111 11111 1110001111111001`.
