# muls — Signed Integer Multiply

*MC88110 User's Manual §10.1, printed page 10-58
([PDF](../13-section-10-instruction-set.pdf#page=58)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 \* Source 2

## Assembler syntax

```
muls    rD,rS1,rS2
```

## Exceptions

Integer Overflow

## Description

The **muls** instruction multiplies the signed 32-bit integer value in the S1 register by
the signed 32-bit integer value in the S2 register using 32-bit two's complement
multiplication. The result is written into the D register. If the product cannot be
represented as a signed 32-bit result, an overflow exception is taken and no result is
written into D.

## Instruction encoding

### Integer Category—Triadic Register

```encoding
muls : 111101 D S1 01101110000 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| S2 | Source 2 Register (rS2) |
