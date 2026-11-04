# divu — Unsigned Integer Divide

*MC88100 User's Manual §3.4, printed page 3-43
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=43)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1/Source 2

## Assembler syntax

```
divu    rD,rS1,rS2
divu    rD,rS1,IMM16
```

## Exceptions

Integer Divide<br>
Floating-Point Unimplemented (only if FPU is disabled)

## Description

The data contained in the **rS1** register is divided by either the data in the **rS2** register
or by the zero-extended 16-bit immediate operand specified in the instruction. A 32-bit twos
complement binary division is performed. The quotient is stored in the **rD** register.

If the divisor is zero, an integer divide exception is generated and program control is
transferred to the integer divide exception handler. A floating-point unimplemented exception is
taken if execution of **divu** is attempted while FPU is disabled.

## Instruction encoding

### Integer Category — Register with 16-Bit Immediate

```encoding
divu : 011010 D S1 IMM16
```

### Integer Category — Triadic Register

```encoding
divu : 111101 D S1 011010 00* 000 S2
```

\*The MC88100 does not decode these bits; however, assemble as shown to guarantee compatibility
with future implementations.

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register |
| S1 | Source 1 Register |
| IMM16 | 16-Bit Zero-Extended Immediate Operand |
| S2 | Source 2 Register |

## Transcription notes

The description of this unsigned divide says "A 32-bit twos complement binary division is
performed", word for word as on the **div** page (3-42); it is printed that way.
