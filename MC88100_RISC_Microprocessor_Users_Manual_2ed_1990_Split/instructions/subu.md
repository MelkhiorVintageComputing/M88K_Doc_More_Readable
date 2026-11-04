# subu — Unsigned Integer Subtract

*MC88100 User's Manual §3.4, printed page 3-84
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=84)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 − Source 2

## Assembler syntax

```
subu      rD,rS1,rS2
subu.ci   rD,rS1,rS2
subu.co   rD,rS1,rS2
subu.cio  rD,rS1,rS2
subu      rD,rS1,IMM16
```

## Exceptions

None

## Description

The data contained in the **rS2** register is subtracted from the data contained
in the **rS1** register, or an unsigned zero-extended 16-bit immediate operand is sub-
tracted from the **rS1** register. The result is placed in the **rD** register. The carry bit can
optionally be used to perform subtract with borrow operations.

Subtraction is performed by adding the ones complement of the source 2 operand
and either a constant one or the carry bit to the source 1 operand. All 32 bits of the
operand participate in the addition. The generated carry bit can optionally be written
to the PSR.

## Instruction encoding

### Integer Category — Register with 16-Bit Immediate

```encoding
subu : 011001 D S1 IMM16
```

### Integer Category — Triadic Register

```encoding
subu : 111101 D S1 011001 I O 000 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register |
| S1 | Source 1 Register |
| IMM16 | 16-Bit Zero-Extended Immediate Operand |
| I | 0 – Disable Carry In<br>1 – Enable Carry In |
| O | 0 – Disable Carry Out<br>1 – Enable Carry Out |
| S2 | Source 2 Register |
