# fxcr — Exchange Floating-Point Control Register

*MC88100 User's Manual §3.4, printed page 3-61
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=61)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Floating-Point Control Register<br>
Floating-Point Control Register ← Source 1

## Assembler syntax

```
fxcr    rD,rS1,fcrS/D
```

## Exceptions

Floating-Point Privilege Violation

## Description

The contents of the general-purpose register specified by the S1 field are transferred to the FPU
control register specified by the FCRS/D field, and the contents of the **fcr**S/D register are
transferred to the **rD** register. Floating-point control registers **fcr8–fcr0** are privileged
registers and can only be accessed in the supervisor mode. Registers **fcr63** and **fcr62** are
the floating-point control and status registers, respectively, and can be accessed in either the
supervisor or the user mode. Register **fcr8–fcr1** are read only, and an **fxcr** instruction
addressing these registers performs a load into the general-purpose destination registers only.

Registers **fcr61–fcr9** are currently unimplemented but are privileged. An **fxcr** instruction
to any of these registers performs a load of all zeros into **rD** when executed in the supervisor
mode, and causes a floating-point privilege violation exception in user mode.

## Instruction encoding

### Floating-Point Category — Control Register

```encoding
fxcr : 100000 D S1 11001 FCRS/D:6 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register |
| S1 | Source 1 Register |
| FCRS/D | Floating-Point Control Register Source/Destination |
| S2 | Source 2 Register<br>**Note:** S1 and S2 fields must contain the same value. |
