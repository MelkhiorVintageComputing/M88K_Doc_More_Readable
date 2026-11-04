# set — Set Bit Field

*MC88110 User's Manual §10.1, printed pages 10-74–10-75
([PDF](../13-section-10-instruction-set.pdf#page=74)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← (Source 1 ∨ (Bit Field of 1's))

## Assembler syntax

```
set     rD,rS1,W5<O5>
set     rD,rS1,rS2
```

## Exceptions

None

## Description

The **set** instruction reads the data from register S1 and inserts a field of ones into the
data. The result is placed in the D register. The width of the bit field is specified by the
W5 field, and the offset of the bit field from bit zero of the S1 data is specified by the O5
field. A W5 field of all zeros specifies a 32-bit wide bit field. If any bits of the inserted
bit field extend beyond bit 31 of the S1 data, those bits are ignored.

For triadic register addressing, bits 9–5 and bits 4–0 of the S2 register are used for the
W5 and O5 fields, respectively.

The following illustration shows the operation of the **set** rD,rS1,5<16> instruction. In
this example, W5 contains 5 and O5 contains 16, thereby placing a field of 5 ones in bits 16
through 20 of the S1 data.

```
         31                                                              0
    rS1 |1 1 1 0 0 1 0 1 1 1 1 0 0 0 1 0 1 1 1 0 0 0 1 1 1 1 1 1 1 0 0 1|

         31                                                              0
    rD  |1 1 1 0 0 1 0 1 1 1|1 1 1 1 1|0 1 1 1 0 0 0 1 1 1 1 1 1 1 0 0 1|
                            |<-WIDTH->|<------------- OFFSET ------------>|
```

## Instruction encoding

### Bit Field Category—Register with 10-Bit Immediate

```encoding
set : 111100 D S1 100010 W5:5 O5:5
```

### Bit-Field Category—Triadic Register

```encoding
set : 111101 D S1 10001000000 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| W5 | Unsigned 5-bit integer denoting a bit-field width (0 denotes 32 bits) |
| O5 | Unsigned 5-bit integer denoting a bit-field offset |
| S2 | Source 2 Register (rS2) |

## Transcription notes

- The illustration disagrees with its caption. The text says the five ones go into bits
  16–20, but the printed rD sets bits 21–17 instead: rD bits 31–22 are 1110010111, then
  the WIDTH box 11111, then the OFFSET box with 17 digits, 01110001111111001 (bits 16–0).
  rS1 has 0 in bit 16, and rD keeps that 0, so the field really is printed one position too
  high. A correct picture would read
  `11100101111|11111|1110001111111001` (bits 31–21, 20–16, 15–0). The digits are
  reproduced as printed.
- The Operation line prints "Source 1V", where V is the logical OR symbol, transcribed
  here as ∨.
- The two encoding captions are printed inconsistently: "Bit Field Category" (no hyphen)
  for the first and "Bit-Field Category" for the second. Both are kept as printed.
