# mask — Logical Mask Immediate

*MC88110 User's Manual §10.1, printed page 10-55
([PDF](../13-section-10-instruction-set.pdf#page=55)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 ∧ IMM16

## Assembler syntax

```
mask      rD,rS1,IMM16
mask.u    rD,rS1,IMM16
```

## Exceptions

None

## Description

The **mask** instruction logically ANDs the lower 16 bits of the S1 register with the
unsigned 16-bit immediate value encoded in the instruction and places the result in the
lower 16 bits of the D register. The upper 16 bits of the D register are cleared. If the
**.u** (upper word) option is specified, the upper 16 bits of the S1 register are ANDed
with the 16-bit immediate value and the result is placed in the upper 16 bits of the D
register. In this case, the lower 16 bits of the D register are cleared.

## Instruction encoding

### Logical Category—Register with 16-Bit Immediate

```encoding
mask : 01001 U D S1 IMM16
```

### Fields

| Field | Meaning |
|---|---|
| U | 0—Apply IMM16 to Bits 15–0 of S1<br>1—Apply IMM16 to Bits 31–16 of S1 |
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| IMM16 | 16-Bit Unsigned Immediate Operand |
