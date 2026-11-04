# sub — Integer Subtract

*MC88110 User's Manual §10.1, printed pages 10-80–10-81
([PDF](../13-section-10-instruction-set.pdf#page=80)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 – Source 2

## Assembler syntax

```
sub       rD,rS1,rS2       subtract (without borrow)
sub.ci    rD,rS1,rS2       subtract and use borrow in
sub.co    rD,rS1,rS2       subtract and propagate borrow out
sub.cio   rD,rS1,rS2       subtract and propagate borrow in and
                               out
sub       rD,rS1,SIMM16    subtract immediate (without borrow)
```

## Exceptions

Integer Overflow

## Description

The **sub** instruction subtracts either the data contained in the S2 register or the 16-bit
immediate operand from the data contained in the S1 register. The immediate operand is
zero-extended in unsigned mode or sign-extended in signed immediate mode. The result of the
subtraction is placed in the D register. The carry bit can optionally be used to perform
subtract with borrow operations: a cleared carry bit indicates a borrow and a set carry bit
indicates no borrow (i.e., effectively, borrow for subtraction is the opposite of carry for
addition). If the results cannot be represented as a signed 32-bit integer, an integer
overflow exception occurs and the contents of **r**D and the carry bit are unchanged.

Subtraction is performed by adding the one's complement of the S2 operand and either a
constant one or the carry bit to the S1 operand. All 32 bits of the operands participate in
the addition (i.e., there is no sign bit). If the carry out of the sign bit position and the
carry into the sign bit are not the same, an overflow exception occurs.

## Instruction encoding

### Integer Category—Register with 16-Bit Immediate

```encoding
sub : 011101 D S1 SIMM16
```

### Integer Category—Triadic Register

```encoding
sub : 111101 D S1 011101 I O 000 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| SIMM16 | 16-Bit Signed Immediate Operand |
| I | 0—Disable Carry In<br>1—Enable Carry In |
| O | 0—Disable Carry Out<br>1—Enable Carry Out |
| S2 | Source 2 Register (rS2) |

## Transcription notes

- The description says the immediate operand is zero-extended in unsigned mode or
  sign-extended in signed immediate mode, but the legend calls SIMM16 a "16-Bit Signed
  Immediate Operand".
