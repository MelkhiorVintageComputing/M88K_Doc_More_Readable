# xor — Logical Exclusive OR

*MC88110 User's Manual §10.1, printed page 10-92
([PDF](../13-section-10-instruction-set.pdf#page=92)). Encodings checked against the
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

For triadic register addressing, the **xor** instruction logically XORs the contents of the
S1 register with the contents of the S2 register. The result is stored in the D register. If
the **.c** (complement) option is specified, the S2 operand is complemented before being
XORed.

For register with immediate addressing, the **xor** instruction logically XORs the contents
of the S1 register with the unsigned 16-bit immediate operand. The result is placed in the
lower 16 bits of the D register, and the upper 16 bits of S1 are copied unchanged to the D
register. f the **.u** (upper word) option is specified, the upper 16 bits of the S1 operand
are XORed with the unsigned 16-bit immediate operand, and the result is placed in the upper
16 bits of the D register. In this case, the lower 16 bits of S1 are copied unchanged to the
D register.

## Instruction encoding

### Logical Category—Register with 16-Bit Immediate

```encoding
xor : 01010 U D S1 IMM16
```

### Logical Category—Triadic Register

```encoding
xor : 111101 D S1 01010 C 00000 S2
```

### Fields

| Field | Meaning |
|---|---|
| U | 0—XOR IMM16 with Bits 15–0 of S1<br>1—XOR IMM16 with Bits 31–16 of S1 |
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| IMM16 | 16-Bit Unsigned Immediate Operand |
| C | 0—Second operand not complemented before the operation<br>1—Second operand complemented before the operation |
| S2 | Source 2 Register (rS2) |

## Transcription notes

- The second paragraph of the description prints "f the **.u** (upper word) option", with
  the "I" of "If" missing. Kept as printed.
