# lda — Load Address

*MC88100 User's Manual §3.4, printed pages 3-67–3-68
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=67)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 + Source 2

## Assembler syntax

```
lda.h   rD,rS1[rS2]
lda     rD,rS1[rS2]
lda.d   rD,rS1[rS2]
```

## Exceptions

None

## Description

This instruction creates a memory address from the specified operands. The memory base address is
contained in the **rS1** register. Added to this base is either a zero-extended 16-bit immediate
index or an unsigned 32-bit word index contained in the **rS2** register. The index in the **rS2**
register can be scaled or unscaled. The resulting address is placed in the destination register.
The address calculated by this instruction is not checked for alignment relative to the operation
type.

The **lda** instruction with no options specifies a 32-bit operation. The **.b** option specifies
byte (8 bits), **.h** specifies half word (16 bits), and **.d** specifies double word (64 bits).
For the scaled index modes, the scale factor is determined by the size option of the instruction.
Operations that are byte, half word, word, and double word in size define scale factors of 1, 2,
4, and 8, respectively, when the **rS2** field is specified within square brackets [ ].

## Instruction encoding

### Load/Store/Exchange Category — Register Indirect with Zero-Extended Immediate Index

```encoding
lda (imm) : 0011 TY:2 D S1 I16:16
```

### Load/Store/Exchange Category — Register Indirect with Index

```encoding
lda (uns) : 111101 D S1 0011 TY:2 0 0+ 000 S2
```

\*If set and the instruction attempted in user mode, a privilege violation exception occurs.

### Load/Store/Exchange Category — Register Indirect with Scaled Index

```encoding
lda (scl) : 111101 D S1 0011 TY:2 1 0+ 000 S2
```

\*If set and the instruction is attempted in user mode, a privilege violation exception occurs.

### Fields

| Field | Meaning |
|---|---|
| TY | 00 – Double Word<br>01 – Word<br>10 – Half Word<br>11 – Byte |
| D | Destination Register |
| S1 | Source 1 Register |
| S2 | Source 2 Register |
| I16 | 16-Bit Immediate Index |

## Transcription notes

- Bit 8 of the two register-indexed encodings is printed `0*`, with an asterisk whose footnote is
  the privilege-violation note above (not this manual's usual "does not decode these bits" note).
  Following the encoding syntax, it is written `0+` (the mark the opcode summary prints as a
  dagger for this bit).
- The footnote under the first register-indexed diagram reads "If set and the instruction
  attempted in user mode" (no "is"); the second reads "the instruction is attempted".
- The assembler syntax lists only the scaled forms `lda.h`, `lda` and `lda.d` with `rS1[rS2]`,
  whereas the description and the encodings also cover a zero-extended immediate index, an
  unscaled index and a **.b** option.
