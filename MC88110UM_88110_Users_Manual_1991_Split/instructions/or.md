# or — Logical OR

*MC88110 User's Manual §10.1, printed page 10-61
([PDF](../13-section-10-instruction-set.pdf#page=61)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 V Source 2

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

For triadic register addressing, the contents of the S1 register are logically ORed with
the contents of the S2 register. The result is stored in the D register. If the **.c**
(complement) option is specified, the S2 operand is complemented before being ORed.

For register with immediate addressing, the contents of the S1 register are ORed with the
unsigned 16-bit immediate operand. The result is stored in the lower 16 bits of D, and the
upper 16 bits of S1 are copied unchanged to D. If the **.u** (upper word) option is
specified, the upper 16 bits of the S1 operand are ORed with the immediate operand, and the
result is stored in the upper 16 bits of D. In this case, the lower 16 bits of S1 are
copied unchanged to D.

## Instruction encoding

### Logical Category—Register with 16-Bit Immediate

```encoding
or : 01011 U D S1 IMM16
```

### Logical Category—Triadic Register

```encoding
or : 111101 D S1 01011 C 00000 S2
```

### Fields

| Field | Meaning |
|---|---|
| U | 0—OR IMM16 with Bits 15–0 of S1<br>1—OR IMM16 with Bits 31–16 of S1 |
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| IMM16 | 16-Bit Unsigned Immediate Operand |
| C | 0—Second operand not complemented before the operation<br>1—Second operand complemented before the operation |
| S2 | Source 2 Register (rS2) |
