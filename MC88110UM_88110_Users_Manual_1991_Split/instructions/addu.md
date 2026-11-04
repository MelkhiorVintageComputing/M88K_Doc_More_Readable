# addu — Unsigned Integer Add

*MC88110 User's Manual §10.1, printed page 10-3
([PDF](../13-section-10-instruction-set.pdf#page=3)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 + Source 2

## Assembler syntax

```
addu      rD,rS1,rS2       unsigned add (without carry)
addu.ci   rD,rS1,rS2       unsigned add plus carry
addu.co   rD,rS1,rS2       unsigned add, propagate carry out
addu.cio  rD,rS1,rS2       unsigned add plus carry,
                               propagate carry out
addu      rD,rS1,IMM16     unsigned add with immediate
                               (without carry)
```

## Exceptions

None

## Description

The **addu** instruction adds the contents of the S1 register to either the contents of the S2 register or to a 16-bit, zero-extended immediate operand. Binary addition is performed, and the result is placed in the D register. The **.ci** option causes the carry bit to be added to the result (i.e., D = S1 + S2 + carry). The **.co** option causes the generated carry bit to be written to the PSR. The **.cio** option causes the carry bit to be added to the result and also causes the generated carry bit to be written to the PSR.

The **addu** instruction does not cause an overflow exception when the sum of the operands cannot be represented as an unsigned 32-bit integer (see the **add** instruction).

## Instruction encoding

### Integer Category—Register with 16-Bit Immediate

```encoding
addu : 011000 D S1 IMM16
```

### Integer Category—Triadic Register

```encoding
addu : 111101 D S1 011000 I O 000 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| IMM16 | 16-Bit Unsigned Immediate Operand |
| I | 0—Disable Carry In<br>1—Add Carry to Result |
| O | 0—Disable Carry Out<br>1—Generate Carry |
| S2 | Source 2 Register (rS2) |
