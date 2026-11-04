# stcr — Store To Control Register (Privileged Instruction)

*MC88110 User's Manual §10.1, printed page 10-79
([PDF](../13-section-10-instruction-set.pdf#page=79)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Control Register ← Source Register

## Assembler syntax

```
stcr    rS1,crD
```

## Exceptions

Privilege Violation<br>
Unimplemented Opcode

## Description

The **stcr** instruction moves the data contained in the S1 register to the integer unit
control register specified by **crD** field. The general control registers can only be
accessed in supervisor mode; a privilege violation occurs if they are accessed in user mode.
If the **crD** field specifies a reserved control register, then an unimplemented opcode
exception occurs.

## Instruction encoding

### Load/Store/Exchange Category—Control Register

```encoding
stcr : 100000 00000 S1 10000 CRD:6 S2
```

### Fields

| Field | Meaning |
|---|---|
| S1 | Source 1 Register (rS1) |
| CRD | Control Register Destination (**cr**D) |
| S2 | Source 2 Register (rS2)<br>Note: The S1 and S2 fields must contain the same register number |
