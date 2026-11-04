# stcr — Store to Control Register (Privileged Instruction)

*MC88100 User's Manual §3.4, printed page 3-81
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=81)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Control Register ← Source Register

## Assembler syntax

```
stcr    rS1,crD
```

## Exceptions

Privilege Violation

## Description

The data contained in the general-purpose register specified by the S1 field
of the instruction is stored to the integer-unit control register specified by the CRD
field. The integer-unit control registers can only be accessed in supervisor mode.

## Instruction encoding

### Load/Store/Exchange Category — Control Register

```encoding
stcr : 100000 00000* S1 10000 CRD:6 S2
```

\*The MC88100 does not decode these bits; however, they should be assembled as shown to guarantee compatibility with
future implementations.

### Fields

| Field | Meaning |
|---|---|
| S1 | Source 1 Register |
| CRD | Control Register Destination |
| S2 | Source 2 Register<br>**Note:** The S1 and S2 fields must contain the same register number. |
