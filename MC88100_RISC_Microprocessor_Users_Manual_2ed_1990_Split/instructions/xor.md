# xor — Logical Exclusive OR

*MC88100 User's Manual §3.4, printed page 3-94
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=94)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 ⊕ Source 2

## Assembler syntax

```
xor     rD,rS1,rS2
xor.c   rD,rS1,rS2
xor     rD,rS1,IMM16
xor.u   rD,rS1,IMM16
```

## Exceptions

None

## Description

For triadic register addressing, the contents of the **rS1** register are exclusive
XORed with the contents of the **rS2** register. The result is stored into the **rD** register.
If the **.c** (complement) option is specified, the source 2 operand is complemented
before being XORed.

For register with immediate addressing, the contents of the **rS1** register are logically
XORed with the unsigned 16-bit immediate operand, and the upper 16 bits of **rS1** are
copied unchanged to **rD**. If the **.u** (upper word) option is specified, the upper 16 bits
of the source 1 operand are XORed, and the lower 16 bits of **rS1** are copied unchanged
to **rD**. The result is stored into the **rD** register.

## Instruction encoding

### Logical Category — Register with 16-Bit Immediate

```encoding
xor : 01010 U D S1 IMM16
```

### Logical Category — Triadic Register

```encoding
xor : 111101 D S1 01010 C 00000 S2
```

### Fields

| Field | Meaning |
|---|---|
| U | 0 – XOR IMM16 with Bits 15–0 of S1<br>1 – XOR IMM16 with Bits 31–16 of S1 |
| D | Destination Register |
| S1 | Source 1 Register |
| IMM16 | 16-bit Unsigned Immediate Operand |
| C | 0 – Second operand not complemented before the operation<br>1 – Second operand complemented before the operation |
| S2 | Source 2 Register |
