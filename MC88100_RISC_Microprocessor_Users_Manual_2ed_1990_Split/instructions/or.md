# or — Logical OR

*MC88100 User's Manual §3.4, printed page 3-75
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=75)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 ∨ Source 2

## Assembler syntax

```
or      rD,rS1,rS2
or.c    rD,rS1,rS2
or      rD,rS1,IMM16
or.u    rD,rS1,IMM16
```

## Exceptions

None

## Description

For triadic register addressing, the contents of the **rS1** register is logically ORed with the
contents of the **rS2** register. The result is stored into the **rD** register. If the **.c**
(complement) option is specified, the source 2 operand is complemented before being ORed.

For register with immediate addressing, the contents of the **rS1** register is ORed with the
unsigned 16-bit immediate operand, and the upper 16 bits of **rS1** are copied unchanged to **rD**.
If the **.u** (upper word) option is specified, the upper 16 bits of the source 1 operand are ORed
with the immediate operand, and the lower 16 bits of **rS1** are copied unchanged to **rD**. The
result is stored into the **rD** register.

## Instruction encoding

### Logical Category — Register with 16-Bit Immediate

```encoding
or : 01011 U D S1 IMM16
```

### Logical Category — Triadic Register

```encoding
or : 111101 D S1 01011 C 00000 S2
```

### Fields

| Field | Meaning |
|---|---|
| U | 0 – OR IMM16 to Bits 15–0 of S1<br>1 – OR IMM16 to Bits 31–16 of S1 |
| D | Destination Register |
| S1 | Source 1 Register |
| IMM16 | 16-bit Unsigned Immediate Operand |
| C | 0 – Second operand not complemented before the operation<br>1 – Second operand complemented before the operation |
| S2 | Source 2 Register |
