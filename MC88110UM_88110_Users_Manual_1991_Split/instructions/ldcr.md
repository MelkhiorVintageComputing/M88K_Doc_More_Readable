# ldcr — Load From Control Register (Privileged Instruction)

*MC88110 User's Manual §10.1, printed page 10-52
([PDF](../13-section-10-instruction-set.pdf#page=52)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination Register ← Control Register

## Assembler syntax

```
ldcr      rD,crS
```

## Exceptions

Privilege Violation<br>
Unimplemented Opcode

## Description

The **ldcr** instruction moves data to the D register from the integer unit control
register specified by the CRS field. Integer unit control registers may only be accessed
in the supervisor mode; a privilege violation occurs if they are accessed in user mode. If
the **cr**S field specifies a reserved control register, then an unimplemented opcode
exception occurs.

## Instruction encoding

### Load/Store/Exchange Category —Control Register

```encoding
ldcr : 100000 D 00000 01000 CRS:6 00000
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| CRS | Control Register Source (**cr**S) |

## Transcription notes

- The category caption is printed with a space before the dash ("Category —Control
  Register"); kept as printed.
