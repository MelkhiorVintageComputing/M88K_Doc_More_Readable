# lda — Load Address

*MC88110 User's Manual §10.1, printed pages 10-50–10-51
([PDF](../13-section-10-instruction-set.pdf#page=50)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 + Source 2

## Assembler syntax

```
lda.h     rD,rS1[rS2]
lda       rD,rS1[rS2]
lda.d     rD,rS1[rS2]
lda.x     rD,rS1[rS2]
```

## Exceptions

None

## Description

The **lda** instruction creates a memory address from the specified operands. The memory
base address is contained in the S1 register. Added to this base is an unsigned 32-bit
scaled word index contained in the S2 register. Note that scaled index mode is indicated
by square brackets enclosing the S2 register. The resulting address is placed in the D
register. This address is not checked for alignment relative to the operation type.

The **lda** instruction with no options specifies word (32-bit) operation. The **.h**
option specifies half-word (16-bit), **.d** specifies double word (64-bit), and **.x**
specifies quad word (128-bit) operation. The scale factor is determined by the size option
of the instruction. Operations that are half-word, word, double word, and quad word in
size have scale factors of 2, 4, 8, and 16, respectively.

> **NOTE**
>
> Although the extended register file is 80 bits wide in the MC88110, all memory accesses
> from the extended register file must be aligned to quad-word (128-bit) boundaries. Thus,
> the **lda.x** instruction has been added to provide a scale factor of 16. (The **.b**
> option, along with all unscaled versions of the **lda** instruction, is not included in
> the MC88110 instruction set).

## Instruction encoding

### Load/Store/Exchange Category—Register Indirect With Scaled Index

```encoding
lda[] : 111101 D S1 0011 TY:2 10000 S2
```

### Fields

| Field | Meaning |
|---|---|
| TY | 00—Double Word<br>01—Word<br>10—Half-Word<br>11—Quad Word\* |
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| S2 | Source 2 Register (rS2) |

\* Encoding for **lda.x** on the MC88110 replaces the encoding for **lda.b** on the MC88100.

## Transcription notes

- The assembler syntax prints the operands with subscript register numbers
  (rS<sub>1</sub>[rS<sub>2</sub>]); written here as `rS1[rS2]`.
- The encoding label `lda[]` is the mnemonic as written in Table 10-6 (scaled-index form).
