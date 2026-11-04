# tbnd — Trap On Bounds Check

*MC88100 User's Manual §3.4, printed page 3-87
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=87)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** If unsigned(S1)>unsigned(S2): Trap (bounds check vector)<br>
If unsigned(S1)>unsigned (IMM16): Trap (bounds check vector)

## Assembler syntax

```
tbnd    rS1,rS2
tbnd    rS1,IMM16
```

## Exceptions

Bounds Check

## Description

The data contained in the **rS1** register is compared either to the data con-
tained in the **rS2** register or to the zero-extended 16-bit immediate operand using
unsigned arithmetic. If the source 1 operand is larger (out of bounds), a bounds check
trap is taken and exception processing is initiated.

Although this instruction is a conditional trap instruction, it does not synchronize the
processor before it executes.

## Instruction encoding

### Flow-Control Category — Register with 16-Bit Immediate

```encoding
tbnd : 111110 00000* S1 IMM16
```

\*The MC88100 does not decode these bits; however, they should be assembled as shown to guarantee compatibility with
future implementations.

### Flow-Control Category — Triadic Register

```encoding
tbnd : 111101 00000* S1 11111000000 S2
```

\*The MC88100 does not decode these bits; however, they should be assembled as shown to guarantee compatibility with
future implementations.

### Fields

| Field | Meaning |
|---|---|
| S1 | Source 1 Register |
| IMM16 | 16-Bit Zero-Extended Immediate Operand |
| S2 | Source 2 Register |
