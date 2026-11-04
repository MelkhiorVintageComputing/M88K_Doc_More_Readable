# divs — Signed Integer Divide

*MC88110 User's Manual §10.1, printed page 10-15
([PDF](../13-section-10-instruction-set.pdf#page=15)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 / Source 2

## Assembler syntax

```
divs     rD,rS1,rS2
divs     rD,rS1,SIMM16
```

## Exceptions

Integer Divide-By-Zero<br>
Integer Overflow

## Description

The **divs** instruction divides the data contained in the S1 register by the data in the S2 register or by the specified 16-bit immediate operand. The immediate operand is zero-extended in unsigned mode or sign-extended in signed immediate mode. A 32-bit two's complement binary division is performed. The quotient is stored in the D register.

If the divisor is zero, the integer divide-by-zero exception is generated. An integer overflow exception can only be caused by dividing the largest magnitude representable (32-bit) negative integer by a negative one. If an integer overflow exception occurs, the rD is not updated.

> **NOTE**
>
> Unlike the MC88100, this instruction does not cause a floating-point unimplemented exception when SFU1 is disabled.

## Instruction encoding

### Integer Category—Register with 16-Bit Immediate

```encoding
divs : 011110 D S1 SIMM16
```

### Integer Category—Triadic Register

```encoding
divs : 111101 D S1 01111000000 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| SIMM16 | 16-Bit Signed Immediate Operand |
| S2 | Source 2 Register (rS2) |

## Transcription notes

As on the **add** and **cmp** pages, the description mentions zero-extension "in unsigned mode", although the only immediate form printed is SIMM16 (16-Bit Signed Immediate Operand).
