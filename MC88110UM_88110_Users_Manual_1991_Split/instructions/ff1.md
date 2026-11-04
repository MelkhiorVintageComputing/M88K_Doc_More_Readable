# ff1 — Find First Bit Set

*MC88110 User's Manual §10.1, printed page 10-33
([PDF](../13-section-10-instruction-set.pdf#page=33)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← (bit number) of Source 2 Scanned for First Bit Set

## Assembler syntax

```
ff1        rD,rS2
```

## Exceptions

None

## Description

The **ff1** instruction scans the S2 register from the most significant bit to
the least significant bit. The D register is loaded with the bit number of the first bit that is
found set. Zero corresponds to the least significant bit and 31 corresponds to the most
significant bit. If no bits are found set, the D register is loaded with 32.

## Instruction encoding

### Bit Field Category—Triadic Register

```encoding
ff1 : 111101 D 00000 11101000000 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S2 | Source 2 Register (rS2) |
