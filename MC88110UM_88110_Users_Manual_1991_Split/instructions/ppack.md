# ppack — Pixel Truncate, Insert and Pack

*MC88110 User's Manual §10.1, printed pages 10-66–10-67
([PDF](../13-section-10-instruction-set.pdf#page=66)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Truncated and Packed (Source 1 and Source 2)

## Assembler syntax

```
ppack.32.b    rD,rS1,rS2
ppack.16.h    rD,rS1,rS2
ppack.32.h    rD,rS1,rS2
ppack.8       rD,rS1,rS2
ppack.16      rD,rS1,rS2
ppack.32      rD,rS1,rS2
```

## Exceptions

Graphics (SFU2) Unimplemented

## Description

The **ppack** instruction takes the **(t\*r)**/64 most significant bits of each of the
fields (field size = **t**) in the S2:S2+1 register pair and concatenates them, resulting
in a field of width **r**. This field replaces the most significant bits of the data from
the S1:S1+1 register pair and the result is stored in the D:D+1 register pair. The data in
the D:D+1 register pair is then rotated left by **r** bits.

The values of **t** and **r** are specified in the instruction. The value of **r** can be
8, 16, or 32 bits, and is specified in the first option field after the mnemonic. The value
of **t** can be byte, half-word, or word. Byte and half-word are specified in the second
option field by **b** or **h**, respectively. Word is specified by leaving the second
option field empty. The following table shows the possible values of (**t\*r**)/64 for all
possible combinations of **t** and **r**.

| **t** \ **r** | 8 | 16 | 32 |
|---|---|---|---|
| **8** | x | x | 4 |
| **16** | x | 4 | 8 |
| **32** | 4 | 8 | 16 |

x = undefined operation

Example as printed (t = 32, r = 16; shaded fields in the original are G1. and B1., the
upper 8 bits of each 32-bit field of rS2):

```
  |<-8->|<--------------------->|<------------ t=32 ------------>|
  +-----+-----------------------+-----+--------------------------+
  | G1. |          .G1          | B1. |           .B1            |   rS2: rS2+2
  +-----+-----------------------+-----+--------------------------+
     |                             |
     |      +----------------------+
  |<-+-r=16-+->|
  +---+---+---+---+-----+-----+-----+-----+-----+-----+
  |   |   |   |   | αo  | Ro  | Go  | Bo  | α1  | R1  |   rS1: rS1+1
  +---+---+---+---+-----+-----+-----+-----+-----+-----+
     (G1. and B1. replace the most significant 16 bits;
      the pair is then rotated left by r = 16 bits)
  +-----+-----+-----+-----+-----+-----+-----+-----+
  | αo  | Ro  | Go  | Bo  | α1  | R1  | G1  | B1  |   rD: rD+1
  +-----+-----+-----+-----+-----+-----+-----+-----+
```

## Instruction encoding

### Graphics Category—Triadic Register

```encoding
ppack : 100010 D S1 01100 R:4 T:2 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| S2 | Source 2 Register (rS2) |
| T | Bit-Field Size<br>00—Unused<br>01—8-Bit<br>10—16-Bit<br>11—32-Bit |
| R | Rotation Size<br>0000—Rotate 64-bit register pair left 0 (or 64) bits<br>0001—Rotate left 4 bits<br>0010—Rotate left 8 bits<br>r r r r—Rotate left (r r r r x 4) bits<br>Note: Only rotations of 8, 16, and 32 are valid for **ppack** |

## Transcription notes

- The figure on page 10-66 is a drawing with diagonal arrows showing the insertion and
  rotate; the ASCII version above keeps every label but paraphrases the arrows (the
  parenthetical in the drawing is not printed text). The arrows in the original show the
  G1. and B1. bytes going into the top 16 bits of rS1:rS1+1, and every field moving left
  by 16 bits into rD:rD+1.
- The figure labels the source pair "rS2: rS2+2"; this is presumably a misprint for
  "rS2: rS2+1" (the text says S2:S2+1).
- The T legend gives 00 as "Unused"; Table 10-4's legend gives "4-bit (valid only for
  punpk)".
