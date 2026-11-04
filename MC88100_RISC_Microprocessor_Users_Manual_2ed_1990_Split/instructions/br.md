# br — Unconditional Branch

*MC88100 User's Manual §3.4, printed page 3-37
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=37)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** FIP ← XIP + D26<<2

## Assembler syntax

```
br     D26
br.n   D26
```

## Exceptions

None

## Description

The **br** instruction causes an unconditional transfer of program flow to the
address formed by adding the 26-bit, sign-extended word displacement (shifted left
two bits) to the address of the branch instruction. The **.n** (delayed branch) option
causes the instruction following the **br.n** instruction to be executed before the branch
target instruction.

To ensure future compatibility, the instruction following a **br.n** instruction should not
be a trap, jump, branch, or any other instruction that modifies the instruction pointer.
This programming error is not detected.

## Instruction encoding

### Flow-Control Category — 26-Bit Displacement

```encoding
br : 11000 N D26:26
```

### Fields

| Field | Meaning |
|---|---|
| N | 0 – Next sequential instruction suppressed<br>1 – Next sequential instruction executed before branch is taken |
| D26 | 26-Bit Sign-Extended Displacement |
