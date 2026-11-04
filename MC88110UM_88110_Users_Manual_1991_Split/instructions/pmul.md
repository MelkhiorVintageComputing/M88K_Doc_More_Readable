# pmul — Pixel Multiply

*MC88110 User's Manual §10.1, printed page 10-65
([PDF](../13-section-10-instruction-set.pdf#page=65)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 x Source 2

## Assembler syntax

```
pmul    rD,rS1,rS2
```

## Exceptions

Graphics (SFU2) Unimplemented

## Description

The **pmul** instruction multiplies the 32-bit value in the S1 register by the 64-bit value
in the S2:S2+1 register pair and places the 64 least significant bits of the result in the
D:D+1 register pair. The multiplication is carried out using unsigned arithmetic.

> **NOTE**
>
> The **pmul** instruction is intended to be used in conjunction with the **punpk** and
> **ppack** instructions. See **Section 5 Graphics Processing Unit** for further details
> and an illustration of typical usage.

## Instruction encoding

### Graphics Category—Triadic Register

```encoding
pmul : 100010 D S1 00000 0000 00 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| S2 | Source 2 Register (rS2) |
