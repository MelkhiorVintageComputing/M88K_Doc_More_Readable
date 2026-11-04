# mul — Integer Multiply

*MC88100 User's Manual §3.4, printed page 3-73
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=73)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 × Source 2

## Assembler syntax

```
mul     rD,rS1,rS2
mul     rD,rS1,IMM16
```

## Exceptions

Floating-Point Unimplemented (if FPU is disabled)

## Description

The data in the **rS1** register is multiplied by either the data in the **rS2** register or by the
unsigned, zero-extended 16-bit immediate value. The least significant 32 bits of the product are
stored into the **rD** register. If **mul** instruction execution is attempted while the FPU is
disabled, a floating-point unimplemented exception is taken.

## Instruction encoding

### Integer Category — Register with 16-Bit Immediate

```encoding
mul : 011011 D S1 IMM16
```

### Integer Category — Triadic Register

```encoding
mul : 111101 D S1 011011 00* 000 S2
```

\*The MC88100 does not decode these bits; however, they should be assembled as shown to guarantee
compatibility with future implementations.

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register |
| S1 | Source 1 Register |
| IMM16 | 16-Bit Zero-Extended Immediate Operand |
| S2 | Source 2 Register |
