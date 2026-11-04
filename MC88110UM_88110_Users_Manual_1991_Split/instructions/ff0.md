# ff0 — Find First Bit Clear

*MC88110 User's Manual §10.1, printed page 10-32
([PDF](../13-section-10-instruction-set.pdf#page=32)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← (bit number) of Source 2 Scanned for First Bit Clear

## Assembler syntax

```
ff0        rD,rS2
```

## Exceptions

None

## Description

The **ff0** instruction scans the S2 register from the most significant bit to
the least significant bit. The D register is loaded with the bit number of the first bit that is
found clear. Zero corresponds to the least significant bit and 31 corresponds to the most
significant bit. If no bits are found clear, the D register is loaded with 32.

## Instruction encoding

### Bit Field Category—Triadic Register

```encoding
ff0 : 111101 D 00000 11101100000 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S2 | Source 2 Register (rS2) |
