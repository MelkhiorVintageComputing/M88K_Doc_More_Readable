# bsr — Branch To Subroutine

*MC88100 User's Manual §3.4, printed page 3-38
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=38)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** FIP ← XIP + D26<<2<br>
**r1** ← NIP (+4 if **.n** option)

## Assembler syntax

```
bsr     D26
bsr.n   D26
```

## Exceptions

None

## Description

The **bsr** instruction causes an unconditional transfer of program flow to
the target address and the return address is saved in register **r1**. The branch target
address is formed by adding the 26-bit, sign-extended word displacement (shifted left
two bits) to the address of this instruction (value of XIP). If the **.n** option is not specified,
the return address is the address of the instruction following the **bsr** instruction (value
of NIP). The **.n** (delayed branch) option causes the instruction following the **bsr.n**
instruction to be executed before the branch target instruction. When the **.n** option is
specified, the return address is the address of the second instruction following the
**bsr.n** instruction (value of NIP + 4).

To ensure future compatibility, the instruction following a **bsr.n** instruction should not
be a trap, jump, branch, or any other instruction that modifies the instruction pointer.
This programming error is not detected.

The **bsr** instruction can be used to implement a 'load instruction pointer' operation:

```
        bsr     label
label:
```

This instruction branches to the instruction identified by **label**, which is also the next
instruction in the instruction stream. The return address (instruction following the **bsr**
instruction) identified by **label** is stored in register **r1**. Therefore, **r1** contains the value
of the XIP.

## Instruction encoding

### Flow-Control Category — 26-Bit Displacement

```encoding
bsr : 11001 N D26:26
```

### Fields

| Field | Meaning |
|---|---|
| N | 0 – Next sequential instruction suppressed<br>1 – Next sequential instruction executed before branch is taken |
| D26 | 26-Bit Sign-Extended Displacement |

## Transcription notes

- The last sentence ("Therefore, **r1** contains the value of the XIP") is printed as
  such, although by the preceding text **r1** receives the address of **label**, i.e. the
  NIP of the **bsr** (the XIP of the following instruction).
