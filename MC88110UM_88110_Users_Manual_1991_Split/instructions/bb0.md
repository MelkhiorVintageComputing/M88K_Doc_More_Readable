# bb0 — Branch On Bit Clear

*MC88110 User's Manual §10.1, printed page 10-5
([PDF](../13-section-10-instruction-set.pdf#page=5)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** If bit clear, transfer program flow to (D16<<2) + (address of **bb0**)

## Assembler syntax

```
bb0      B5, rS1, D16
bb0.n    B5, rS1, D16
```

## Exceptions

None

## Description

The **bb0** instruction examines a bit in the S1 register specified by the B5 field. If the bit is clear, the branch is taken. To calculate the branch target address, the 16-bit displacement is sign-extended and shifted left two bits to form a word displacement, and this displacement is added to the address of the **bb0** instruction. The **.n** (delayed branch) option causes the instruction following the **bb0** instruction to be executed before the branch target instruction is executed.

To ensure future compatibility, the instruction following a **bb0.n** instruction should not be a trap, jump, branch or any other instruction that modifies the instruction pointer. Using such an instruction constitutes a programming error which is not detected.

Use of the **bb0** instruction indicates to the processor for static branch prediction purposes that the branch is not likely to be taken.

## Instruction encoding

### Flow Control Category—Register with 16-Bit Displacement

```encoding
bb0 : 11010 N B5:5 S1 D16:16
```

### Fields

| Field | Meaning |
|---|---|
| N | 0—Next sequential instruction suppressed<br>1—Next sequential instruction executed before branch is taken |
| B5 | 5-bit unsigned integer denoting a bit number in the S1 operand |
| S1 | Source 1 Register (rS1) |
| D16 | 16-Bit Sign-Extended Displacement |
