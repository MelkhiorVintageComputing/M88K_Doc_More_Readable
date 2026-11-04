# br — Unconditional Branch

*MC88110 User's Manual §10.1, printed page 10-9
([PDF](../13-section-10-instruction-set.pdf#page=9)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Transfer program flow to (D26<<2) + (address of **br**)

## Assembler syntax

```
br       D26
br.n     D26
```

## Exceptions

None

## Description

The **br** instruction causes an unconditional transfer of program flow to the branch target address. To form the branch target address, the 26-bit displacement is sign-extended and shifted left two bits to form a word displacement, and this displacement is added to the address of the **br** instruction. The **.n** (delayed branch) option causes the instruction following the **br.n** instruction to be executed before the branch target instruction.

To ensure future compatibility, the instruction following a **br.n** instruction should not be a trap, jump, branch or any other instruction that modifies the instruction pointer. Using such an instruction constitutes a programming error which is not detected.

## Instruction encoding

### Flow Control Category—26-Bit Displacement

```encoding
br : 11000 N D26:26
```

### Fields

| Field | Meaning |
|---|---|
| N | 0—Next sequential instruction suppressed.<br>1—Next sequential instruction executed before branch is taken |
| D26 | 26-Bit Sign-Extended Displacement |
