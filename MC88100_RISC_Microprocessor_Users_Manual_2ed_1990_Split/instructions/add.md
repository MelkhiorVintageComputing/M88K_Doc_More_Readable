# add — Integer Add

*MC88100 User's Manual §3.4, printed pages 3-29–3-30
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=29)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 + Source 2

## Assembler syntax

```
add      rD,rS1,rS2      signed add (without carry)
add.ci   rD,rS1,rS2      signed add plus carry
add.co   rD,rS1,rS2      signed add, propagate carry out
add.cio  rD,rS1,rS2      signed add plus carry, propagate carry out
add      rD,rS1,IMM16    signed add with immediate (without carry)
```

## Exceptions

Integer Overflow

## Description

The **add** instruction adds the contents of the **r**S1 register with either the
contents of the **r**S2 register or a 16-bit, zero-extended immediate operand. Binary
addition is performed. The result is placed in the **r**D register. The **.ci** option causes
the carry bit from the PSR to be added to the result (**r**D = **r**S1 + **r**S2 + carry); the **.co**
option causes the generated carry bit to be written to the processor status register
(PSR). The **.cio** option causes the carry bit to be added to the result and also causes
the generated carry bit to be written to the PSR. If the result cannot be represented
as a signed 32-bit integer, an integer overflow exception occurs.

The **add.ci** instruction can be used to implement a 'load carry bit' operation:

```
add.ci   rD,r0,r0
```

Both source operands are **r0**, which by hardware convention contains zero. The result
of this operation will be zero plus the value of the carry bit; i.e., the carry bit is loaded
into **r**D.

The **add.co** instruction can be used to clear the carry bit:

```
add.co   r0,r0,r0
```

Both source operands are **r0**, which by hardware convention contains zero. The result
of this operation is zero, which has a 'carry out' of zero effectively clearing the carry
bit. Because the instruction specifies **r0** as the destination and it is read only, no register
contents are altered as a result of this operation.

## Instruction encoding

### Integer Category — Register with 16-Bit Immediate

```encoding
add (imm) : 011100 D S1 IMM16
```

### Integer Category — Triadic Register

```encoding
add : 111101 D S1 011100 I O 000 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register |
| S1 | Source 1 Register |
| IMM16 | 16-Bit Unsigned Immediate Operand |
| I | 0 – Disable Carry In<br>1 – Add Carry to Result |
| O | 0 – Disable Carry Out<br>1 – Generate Carry |
| S2 | Source 2 Register |

## Transcription notes

- The operation arrow is printed as a small filled glyph (the OCR layer reads it as `.`);
  it is rendered here as ←, as on the other instruction pages.
- The legend prints "I" without the colon that follows every other field name.
