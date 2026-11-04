# add — Integer Add

*MC88110 User's Manual §10.1, printed page 10-2
([PDF](../13-section-10-instruction-set.pdf#page=2)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 + Source 2

## Assembler syntax

```
add      rD,rS1,rS2       signed add (without carry)
add.ci   rD,rS1,rS2       signed add plus carry
add.co   rD,rS1,rS2       signed add, propagate carry out
add.cio  rD,rS1,rS2       signed add plus carry, propagate
                              carry out
add      rD,rS1,SIMM16    signed add with immediate
                              (without carry)
```

## Exceptions

Integer Overflow

## Description

The **add** instruction adds the contents of the S1 register with either the contents of the S2 register or a 16-bit immediate operand. The immediate operand is zero-extended in unsigned mode or sign-extended in signed immediate mode. Binary addition is performed, and the result is placed in the D register. If the result cannot be represented as a signed 32-bit integer, an integer overflow exception occurs.

The **.ci** option causes the carry bit to be added to the result (i.e., D = S1 + S2 + carry). The **.co** option causes the generated carry bit to be written to the PSR. The **.cio** option causes the carry bit to be added to the result and also causes the generated carry bit to be written to the PSR.

## Instruction encoding

### Integer Category—Register with 16-Bit Immediate

```encoding
add : 011100 D S1 SIMM16
```

### Integer Category—Triadic Register

```encoding
add : 111101 D S1 011100 I O 000 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| SIMM16 | 16-Bit Signed Immediate Operand |
| I | 0—Disable Carry In<br>1—Add Carry to Result |
| O | 0—Disable Carry Out<br>1—Generate Carry |
| S2 | Source 2 Register (rS2) |

## Transcription notes

The description says the immediate operand "is zero-extended in unsigned mode or sign-extended in signed immediate mode", although **add** has only the signed (SIMM16) immediate form.
