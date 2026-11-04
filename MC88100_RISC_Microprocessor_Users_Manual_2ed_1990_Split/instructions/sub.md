# sub — Integer Subtract

*MC88100 User's Manual §3.4, printed pages 3-82–3-83
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=82)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 − Source 2

## Assembler syntax

```
sub      rD,rS1,rS2      subtract (without borrow)
sub.ci   rD,rS1,rS2      subtract and use borrow in
sub.co   rD,rS1,rS2      subtract and propagate borrow out
sub.cio  rD,rS1,rS2      subtract and propagate borrow in and out
sub      rD,rS1,IMM16    subtract immediate (without borrow)
```

## Exceptions

Integer Overflow

## Description

The data contained in the **rS2** register is subtracted from the data contained
in the **rS1** register, or an unsigned zero-extended 16-bit immediate operand is sub-
tracted from the **rS1** register. The result is placed in the **rD** register. The carry bit can
optionally be used to perform subtract with borrow operations. A cleared carry bit
indicates a borrow, and a set carry bit indicates no borrow. (Effectively, borrow for
subtraction is the opposite of carry for addition.) If the results cannot be reported as
a signed 32-bit integer, an integer overflow exception occurs.

Subtraction is performed by adding the ones complement of the source 2 operand
and either a constant one or the carry bit to the source 1 operand. All 32 bits of the
operand participate in the addition. The generated carry bit can optionally be written
to the PSR. If the carry out of the sign bit position and the carry into the sign bit are
not the same, an overflow exception occurs.

The **sub.co** instruction can be used to implement a "set carry bit" operation:

```
sub.co  r0,r0,r0
```

The instruction subtracts zero from zero (**r0** contains zero by hardware convention),
resulting in a one carry bit. Because the instruction specifies **r0** as the destination and
it is read-only, no register contents are altered as a result of this operation.

## Instruction encoding

### Integer Category — Register with 16-Bit Immediate

```encoding
sub : 011101 D S1 IMM16
```

### Integer Category — Triadic Register

```encoding
sub : 111101 D S1 011101 I O 000 S2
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
