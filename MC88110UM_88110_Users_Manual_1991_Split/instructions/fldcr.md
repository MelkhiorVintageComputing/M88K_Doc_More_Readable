# fldcr — Load From Floating-Point Control Register

*MC88110 User's Manual §10.1, printed page 10-34
([PDF](../13-section-10-instruction-set.pdf#page=34)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Floating-Point Control Register

## Assembler syntax

```
fldcr      rD,fcrS
```

## Exceptions

Floating-Point Privilege Violation<br>
Floating-Point Unimplemented

## Description

The **fldcr** instruction moves the contents of the floating-point unit
control register specified by the FCRS field to the specified D register. Floating-point
control register **fcr0** is a privileged register and can only be accessed in the supervisor
mode. Floating-point control registers **fcr62** and **fcr63** are floating-point control and
status registers, respectively, and can be accessed in either the supervisor or user
mode.

Floating-point control registers **fcr1** through **fcr61** are unimplemented and privileged.
An **fldcr** instruction which addresses these registers causes a floating-point
unimplemented exception in supervisor mode, or a floating-point privilege violation
exception in user mode.

Refer to **Section 4 Floating-Point Implementation** for more information on floating-point
control registers.

## Instruction encoding

### Floating-Point Category—Control Register

```encoding
fldcr : 100000 D 00000 01001 FCRS:6 00000
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| FCRS | Floating-Point Control Register Source (fcrS) |
