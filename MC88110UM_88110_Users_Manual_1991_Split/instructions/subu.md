# subu — Unsigned Integer Subtract

*MC88110 User's Manual §10.1, printed page 10-82
([PDF](../13-section-10-instruction-set.pdf#page=82)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 – Source 2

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

The **subu** instruction subtracts the data contained in the **r**S2 register from the data
contained in the **r**S1 register, or subtracts a zero-extended 16-bit immediate operand from
the data contained in the **r**S1 register. The result of the subtraction is placed in the
**r**D register. The carry bit can optionally be used to perform subtract with borrow
operations: a cleared carry bit indicates a borrow and a set carry bit indicates no borrow
(i.e., effectively, borrow for subtraction is the opposite of carry for addition).

Subtraction is performed by adding the one's complement of the **r**S2 operand and either a
constant one or the carry bit to the **r**S1 operand. All 32 bits of the operand participate
in the addition.

## Instruction encoding

### Integer Category—Register with 16-Bit Immediate

```encoding
subu : 011001 D S1 IMM16
```

### Integer Category—Triadic Register

```encoding
subu : 111101 D S1 011001 I O 000 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| IMM16 | 16-Bit Zero-Extended Immediate Operand |
| I | 0—Disable Carry In<br>1—Enable Carry In |
| O | 0—Disable Carry Out<br>1—Enable Carry Out |
| S2 | Source 2 Register (rS2) |
