# ff0 — Find First Bit Clear

*MC88100 User's Manual §3.4, printed page 3-54
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=54)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← (bit number) of Source 2 Scanned for First Bit Clear

## Assembler syntax

```
ff0     rD,rS2
```

## Exceptions

None

## Description

This instruction scans the **rS2** register from the most significant bit to the least significant
bit. The destination register is loaded with the bit number of the first bit that was found clear:
zero for the least significant bit and 31 for the most significant bit. If no bits are found clear,
the destination register is loaded with 32.

## Instruction encoding

### Bit-Field Category — Triadic Register

```encoding
ff0 : 111101 D 00000* 11101100000 S2
```

\*The MC88100 does not decode these bits; however, they should be assembled as shown to guarantee
compatibility with future implementations.

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register |
| S2 | Source 2 Register |
