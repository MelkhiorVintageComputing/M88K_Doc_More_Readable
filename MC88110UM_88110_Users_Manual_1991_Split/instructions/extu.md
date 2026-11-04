# extu — Extract Unsigned Bit Field

*MC88110 User's Manual §10.1, printed pages 10-19–10-20
([PDF](../13-section-10-instruction-set.pdf#page=19)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← (zero-extended bit field) of Source 1

## Assembler syntax

```
extu    rD,rS1,W5<O5>
extu    rD,rS1,rS2
```

## Exceptions

None

## Description

The **extu** instruction extracts a bit field from the S1 register. The bit-field width is
specified by the W5 field, and the offset of the bit field from bit 0 of the S1 register is
specified by the O5 field. The extracted bit field is zero-extended to 32 bits and placed in
the D register. If the bit field extends beyond bit 31 of the S1 register, then the portion of
the bit field contained in bits 31 and lower is extracted and zero-extended in the D register.

For triadic register addressing, bits 9-5 and 4-0 of the S2 register are used for the W5 and
O5 fields, respectively and the rest of the S2 register is ignored.

The following illustration shows the operation of the **extu** instruction:

```
         31                                                          0
    rD  |X X X X X X X X X X|  BIT FIELD  |X X X X X X X X X X X X X X|
                            |<-- WIDTH -->|<--------- OFFSET -------->|
         31                                                          0
    rS1 |0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0|  BIT FIELD  |
                                                         |<-- WIDTH -->|
```

When the W5 field contains all zeros (specifying a bit field width of 32 bits), the **extu**
instruction operates as a logical shift right instruction. The O5 field specifies the number
of positions to shift, and the high-order bits are zero filled in the D register. The
following illustration shows an example of a shift operation performed by the **extu**
instruction:

```
    rS1 |1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 1 1 1|1 1 1 1 0|
         \________                                              \________
                  \                                                      \
    rD  |0 0 0 0 0|1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 1 1 1|
        |_________|
             |
         ZERO FILL
```

## Instruction encoding

### Bit Field Category—Register with 10-Bit Immediate

```encoding
extu : 111100 D S1 100110 W5:5 O5:5
```

### Bit Field Category—Triadic Register

```encoding
extu : 111101 D S1 10011000000 S2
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

- In the first illustration the register labels appear swapped: the upper register (bit field
  surrounded by X's, with WIDTH and OFFSET marked) is labelled **rD** and the lower one (zeros
  followed by the bit field) is labelled **rS1**. By the description, the upper one is the
  source rS1 and the lower one the destination rD. Reproduced as printed.
- In the Register with 10-Bit Immediate diagram, the bit-number ruler is printed as
  `15 … 11 | 10 … 5 | 4 … 0`, placing the six fixed bits `100110` under bits 15–11 and W5
  under bits 10–5 (17 bits for bits 15–0). The six printed digits and the 5-bit W5 give the
  boundaries used above: fixed bits 15–10, W5 bits 9–5, O5 bits 4–0, as in Table 10-5.
