# tbnd — Trap On Bounds Check

*MC88110 User's Manual §10.1, printed page 10-85
([PDF](../13-section-10-instruction-set.pdf#page=85)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** If unsigned(S1) > unsigned(S2): Trap (bounds check vector)<br>
If unsigned(S1) > unsigned (IMM16): Trap (bounds check vector)

## Assembler syntax

```
tbnd    rS1,rS2
tbnd    rS1,IMM16
```

## Exceptions

Bounds Check

## Description

The **tbnd** instruction uses unsigned arithmetic to compare the data contained in the S1
register either to the data contained in the S2 register or to a zero-extended 16-bit
immediate operand. If the S1 operand is larger (out of bounds), a bounds check trap is taken.

## Instruction encoding

### Flow Control Category—Register with 16-Bit Immediate

```encoding
tbnd : 111110 00000 S1 IMM16
```

### Flow Control Category—Triadic Register

```encoding
tbnd : 111101 00000 S1 11111000000 S2
```

### Fields

| Field | Meaning |
|---|---|
| S1 | Source 1 Register (rS1) |
| IMM16 | 16-Bit Zero-Extended Immediate Operand |
| S2 | Source 2 Register (rS2) |
