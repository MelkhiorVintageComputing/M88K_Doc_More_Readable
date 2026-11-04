# mak — Make Bit Field

*MC88100 User's Manual §3.4, printed pages 3-70–3-71
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=70)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** (bit field) Destination ← (bit field) of Source 1

## Assembler syntax

```
mak     rD,rS1,W5<O5>
mak     rD,rS1,rS2
mak     rD,rS1,[<]O5[>]
```

## Exceptions

None

## Description

The **mak** instruction extracts a bit field from the **rS1** register. The bit field, whose width
is specified by the W5 field, begins with the least significant bit of the **rS1** register. The
extracted field is placed in the **rD** register, offset from the least significant bit by the O5
field. Any bits outside of the field are cleared to zero. For triadic register addressing, bits
9–5 and bits 4–0 of the **rS2** register are used for the W5 and O5 fields, respectively, and the
rest of **rS2** is ignored. If the W5 field specifies bits outside of the destination register,
those bits are ignored.

The following illustration shows the operation of the **mak** instruction.

```
      31                                                                 0
     +-----------------------------------------------------+-------------+
rS1  |X X X X X X X X X X X X X X X X X X X X X X X X X X X|    FIELD    |
     +-----------------------------------------------------+-------------+

      31                                                                 0
     +-----------------------+-----------+-------------------------------+
rD   |0 0 0 0 0 0 0 0 0 0 0 0|   FIELD   |0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0|
     +-----------------------+-----------+-------------------------------+
                             |<- WIDTH ->|<----------- OFFSET ---------->|
```

When the W5 field contains all zeros (specifying a width of 32 bits), this instruction operates as
a shift left instruction. That is, the width field selects the entire register; the offset
specifies the number of positions to shift. The low-order bits are zero-filled in the destination
register. The following illustration shows an example of a shift left operation with the
**mak rD, rS1, 0<5>** instruction:

```
       IGNORED              WIDTH = 32, OFFSET = 5
     /---------\
      31                                                            0
     +---------+-----------------------------------------------------+
rS1  |1 1 1 1 1|1 1 0 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0|
     +---------+-----------------------------------------------------+
              /                                                     /
         /                                                      /
      /                                                     /
      31                                                            0
     +-----------------------------------------------------+---------+
rD   |1 1 0 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0|0 0 0 0 0|
     +-----------------------------------------------------+---------+
                                                           \---------/
                                                             ZERO FILL
```

## Instruction encoding

### Bit-Field Category — Register with 10-Bit Immediate

```encoding
mak : 111100 D S1 101000 W5:5 O5:5
```

### Bit-Field Category — Triadic Register

```encoding
mak : 111101 D S1 101000 00000 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register |
| S1 | Source 1 Register |
| W5 | 5-Bit Unsigned Integer denoting a Bit-Field Width (0 denotes 32 bits) |
| O5 | 5-Bit Unsigned Integer denoting a Bit-Field Offset |
| S2 | Source 2 Register |
