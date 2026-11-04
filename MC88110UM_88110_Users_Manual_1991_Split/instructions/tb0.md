# tb0 — Trap On Bit Clear

*MC88110 User's Manual §10.1, printed page 10-83
([PDF](../13-section-10-instruction-set.pdf#page=83)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** If Bit B5 Clear: Trap VEC9

## Assembler syntax

```
tb0     B5,rS1,VEC9
```

## Exceptions

Trap VEC9<br>
Privilege Violation

## Description

The **tb0** instruction examines a bit in the S1 register specified by the B5 field. If the
bit is clear, exception processing is initiated. The exception vector address is formed by
concatenating the upper 20 bits of the vector base register with the contents of the 9-bit
VEC9 field followed by a 3-bit field of zeros.

The **tb0** instruction serializes the MC88110 and allows all previous operations to complete
(effectively clearing the register scoreboard and data unit pipeline) before the **tb0**
executes.

When executed in user mode, a trap to a hardware vector (vectors 0 through 127) causes a
privilege violation exception.

## Instruction encoding

### Flow Control Category—9-Bit Vector Table Address

```encoding
tb0 : 111100 B5:5 S1 1101000 VEC9:9
```

### Fields

| Field | Meaning |
|---|---|
| B5 | Unsigned 5-bit integer denoting a bit number |
| S1 | Source 1 Register (rS1) |
| VEC9 | Vector number from the start of the address in the vector base register |
