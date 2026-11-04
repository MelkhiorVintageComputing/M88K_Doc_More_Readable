# tb0 — Trap On Bit Clear

*MC88100 User's Manual §3.4, printed page 3-85
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=85)). Encodings checked against the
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

The **tb0** instruction examines the bit in the **rS1** register specified by the
B5 field. If that bit is clear, exception processing is initiated. The exception vector
address is formed by concatenating the upper 20 bits of the vector base register with
the 9-bit VEC9 field, followed by a 3-bit field of zeros.

Execution of the **tb0** instruction synchronizes the MC88100 in that all previous oper-
ations are allowed to complete (effectively clearing the scoreboard register and data
unit pipeline) before the **tb0** executes.

When executed in user mode, a trap to a hardware vector (vectors 0 through 127)
causes a privilege violation exception whether or not the trap condition is met.

## Instruction encoding

### Flow-Control Category — 9-Bit Vector Table Address

```encoding
tb0 : 111100 B5:5 S1 1101000 VEC9:9
```

### Fields

| Field | Meaning |
|---|---|
| B5 | 5-Bit Unsigned Integer denoting a Bit Number |
| S1 | Source 1 Register |
| VEC9 | Vector Number from the start of the Page Address in the Vector Base Register |
