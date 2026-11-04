# and — Logical AND

*MC88110 User's Manual §10.1, printed page 10-4
([PDF](../13-section-10-instruction-set.pdf#page=4)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 ∧ Source 2

## Assembler syntax

```
and      rD,rS1,rS2
and.c    rD,rS1,rS2
and      rD,rS1,IMM16
and.u    rD,rS1,IMM16
```

## Exceptions

None

## Description

For triadic register addressing, the **and** instruction logically ANDs the data contained in the S1 and S2 registers. The result is stored in the D register. If the **.c** (complement) option is specified, the S2 operand is complemented before being ANDed.

For register with immediate addressing, the **and** instruction logically ANDs the lower 16 bits of the S1 register with the 16-bit unsigned immediate operand encoded in the instruction. The result is stored in the D register, and the upper 16 bits of the S1 register are copied unchanged into the D register. If the **.u** (upper word) option is specified, the upper 16 bits of the S1 operand are ANDed with the immediate operand. The result is stored in the D register, and the lower 16 bits of the S1 register are copied unchanged into the D register.

## Instruction encoding

### Logical Category—Register with 16-bit Immediate

```encoding
and : 01000 U D S1 IMM16
```

### Logical Category—Triadic Register

```encoding
and : 111101 D S1 01000 C 00000 S2
```

### Fields

| Field | Meaning |
|---|---|
| U | 0—AND IMM16 to bits 15–0 of S1<br>1—AND IMM16 to bits 31–16 of S1 |
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| IMM16 | 16-bit Unsigned Immediate Operand |
| C | 0—Second operand not complemented before the operation<br>1—Second operand complemented before the operation |
| S2 | Source 2 Register (rS2) |
