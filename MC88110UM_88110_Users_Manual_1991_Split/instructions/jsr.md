# jsr — Jump To Subroutine

*MC88110 User's Manual §10.1, printed page 10-46
([PDF](../13-section-10-instruction-set.pdf#page=46)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Transfer program flow to Source 2<br>
**r1** ← address of first instruction (second if **.n**) after **jsr**

## Assembler syntax

```
jsr       rS2
jsr.n     rS2
```

## Exceptions

None

## Description

The **jsr** instruction performs an unconditional transfer of program control to a target
address and saves the return address in register **r1**. The **jsr** target address is
contained in the S2 register. The two least-significant bits of that register are masked,
forcing the target address to an instruction (word) boundary. The return address is the
address of the instruction following the **jsr** instruction. The **.n** (delayed branch)
option causes the instruction following the **jsr.n** instruction to execute before the
jump target instruction.

When the **.n** option is specified, the return address written to **r1** is the address
of the second instruction following the **jsr.n** instruction. If the instruction in the
delay slot uses **r1** as an operand, the contents of **r1** will be the new return
address. If the instruction in the delay.slot modifies **r1**, its result will supersede
the **jsr** return address.

To ensure future compatibility, the instruction following a **jsr.n** instruction should
not be a trap, jump, branch or any other instruction that modifies the instruction
pointers. Using such an instruction constitutes a programming error which is not detected.

## Instruction encoding

### Flow Control Category—Triadic Register

```encoding
jsr : 111101 0000000000 11001 N 00000 S2
```

### Fields

| Field | Meaning |
|---|---|
| N | 0—Next sequential instruction suppressed<br>1—Next sequential instruction executed before branch is taken |
| S2 | Source 2 Register (rS2) |

## Transcription notes

- The second description paragraph prints "delay.slot" (with a stray period) in "If the
  instruction in the delay.slot modifies **r1**"; kept as printed.
