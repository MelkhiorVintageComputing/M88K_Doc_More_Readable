# mulu — Unsigned Integer Multiply

*MC88110 User's Manual §10.1, printed page 10-59
([PDF](../13-section-10-instruction-set.pdf#page=59)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 \* Source 2

## Assembler syntax

```
mulu    rD,rS1,rS2
mulu    rD,rS1,IMM16
mulu.d  rD,rS1,rS2
```

## Exceptions

None

## Description

The **mulu** instruction multiplies the data in the S1 register by either the data in the
S2 register or by the unsigned, zero-extended 16-bit immediate value. Thirty-two-bit two's
complement multiplication is used. The least significant 32 bits of the product are stored
into the D register. This instruction was referred to as "**mul**" in the MC88100 User's
Manual.

If the **.d** (double) option is specified, the 64-bit product is placed in register pair
D:D+1.

> **NOTE**
>
> Unlike the MC88100, this instruction does not cause a floating-point unimplemented
> exception when SFU1 is disabled.

## Instruction encoding

### Integer Category—Register with 16-Bit Immediate

```encoding
mulu : 011011 D S1 IMM16
```

### Integer Category—Triadic Register

```encoding
mulu : 111101 D S1 0110110 d 000 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| IMM16 | 16-Bit Zero-Extended Immediate Operand |
| d | 0—Single-Word Destination<br>1—Double-Word Destination |
| S2 | Source 2 Register (rS2) |
