# ldcr — Load from Control Register (Privileged Instruction)

*MC88100 User's Manual §3.4, printed page 3-69
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=69)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination Register ← Control Register

## Assembler syntax

```
ldcr    rD,crS
```

## Exceptions

Privilege Violation

## Description

The data contained in the integer-unit control register specified by the CRS field of the
instruction is loaded to the general-purpose register specified by the destination field.
Integer-unit control registers may only be accessed in the supervisor mode; otherwise, a
privilege violation occurs.

## Instruction encoding

### Load/Store/Exchange Category — Control Register

```encoding
ldcr : 100000 D 00000* 01000 CRS:6 00000*
```

\*The MC88100 does not decode these bits; however, they should be assembled as shown to guarantee
compatibility with future implementations.

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register |
| CRS | Control Register Source |
