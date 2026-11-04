# divu — Unsigned Integer Divide

*MC88110 User's Manual §10.1, printed page 10-16
([PDF](../13-section-10-instruction-set.pdf#page=16)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 / Source 2

## Assembler syntax

```
divu     rD,rS1,rS2
divu     rD,rS1,IMM16
divu.d   rD,rS1,rS2
```

## Exceptions

Integer Divide-By-Zero

## Description

The **divu** instruction divides the data contained in the S1 register by either the data in the S2 register or by the specified zero-extended, 16-bit immediate operand. A 32-bit two's complement binary division is performed. The quotient is stored in the D register.

If the **.d** option is specified, the unsigned 64-bit value in the double register S1:S1+1 is divided by the unsigned 32-bit value in the S2 register and the 64-bit unsigned quotient is placed in register pair D:D+1.

If the divisor is zero, an integer divide-by-zero exception is generated.

> **NOTE**
>
> Unlike the MC88100, this instruction does not cause a floating-point unimplemented exception when SFU1 is disabled.

## Instruction encoding

### Integer Category—Register with 16-Bit Immediate

```encoding
divu : 011010 D S1 IMM16
```

### Integer Category—Triadic Register

```encoding
divu : 111101 D S1 0110100 d 000 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| IMM16 | 16-Bit Zero-Extended Immediate Operand |
| d | 0—Single-Word Divide<br>1—Double-Word Divide |
| S2 | Source 2 Register (rS2) |

## Transcription notes

The description calls the unsigned divide "a 32-bit two's complement binary division", wording shared with **divs**. Kept as printed.
