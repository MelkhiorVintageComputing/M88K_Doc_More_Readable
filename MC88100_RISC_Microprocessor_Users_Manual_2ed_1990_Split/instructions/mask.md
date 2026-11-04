# mask — Logical Mask Immediate

*MC88100 User's Manual §3.4, printed page 3-72
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=72)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 ∧ IMM16

## Assembler syntax

```
mask    rD,rS1,IMM16
mask.u  rD,rS1,IMM16
```

## Exceptions

None

## Description

The lower 16 bits of the **rS1** register are logically ANDed with the unsigned 16-bit immediate
value, and the upper 16 bits of the destination register are cleared. If the **.u** (upper word)
option is specified, the upper 16 bits of the **rS1** register are ANDed, and the lower 16 bits of
the destination register are cleared. The result is stored in the **rD** register.

## Instruction encoding

### Logical Category — Register with 16-Bit Immediate

```encoding
mask : 01001 U D S1 IMM16
```

### Fields

| Field | Meaning |
|---|---|
| U | 0 – Apply IMM16 to bits 15–0 of S1<br>1 – Apply IMM16 to bits 31–16 of S1 |
| D | Destination Register |
| S1 | Source 1 Register |
| IMM16 | 16-Bit Unsigned Immediate Operand |
