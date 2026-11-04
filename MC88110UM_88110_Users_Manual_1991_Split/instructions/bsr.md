# bsr — Branch To Subroutine

*MC88110 User's Manual §10.1, printed page 10-10
([PDF](../13-section-10-instruction-set.pdf#page=10)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Transfer program flow to (D26<<2) + (address of **bsr**)<br>
**r1** ← address of first instruction (second if **.n**) after **bsr**

## Assembler syntax

```
bsr      D26
bsr.n    D26
```

## Exceptions

None

## Description

The **bsr** instruction unconditionally transfers program flow to the branch target address and saves the return address in register **r1**. To form the branch target address, the 16-bit displacement is sign-extended and shifted left two bits to form a word displacement, and this displacement is added to the address of the **bsr** instruction. If the **.n** option is not specified, the return address is the address of the instruction following the **bsr** instruction. The **.n** (delayed branch) option causes the instruction following the **bsr.n** instruction to be executed before the branch target instruction.

When the **.n** option is specified, the return address written to **r1** is the address of the second instruction following the **bsr.n** instruction. If the instruction in the delay slot uses **r1** as an operand, the contents of **r1** will be the new return address. If the instruction in the delay slot modifies **r1**, its result will supersede the **bsr** return address.

To ensure future compatibility, the instruction following a **bsr.n** instruction should not be a trap, jump, branch or any other instruction that modifies the instruction pointer. Using such an instruction constitutes a programming error which is not detected.

## Instruction encoding

### Flow Control Category—26-Bit Displacement

```encoding
bsr : 11001 N D26:26
```

### Fields

| Field | Meaning |
|---|---|
| N | 0—Next sequential instruction suppressed<br>1—Next sequential instruction executed before branch is taken |
| D26 | 26-Bit Sign-Extended Displacement |

## Transcription notes

The description prints "the 16-bit displacement is sign-extended"; the encoding, the Operation line and the field legend all show a 26-bit displacement (D26). Kept as printed; read "26-bit".
