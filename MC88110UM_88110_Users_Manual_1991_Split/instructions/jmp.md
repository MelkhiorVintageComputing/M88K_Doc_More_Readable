# jmp — Unconditional Jump

*MC88110 User's Manual §10.1, printed page 10-45
([PDF](../13-section-10-instruction-set.pdf#page=45)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Transfer program flow to Source 2

## Assembler syntax

```
jmp       rS2
jmp.n     rS2
```

## Exceptions

None

## Description

The **jmp** instruction performs an unconditional transfer of program flow to the absolute
address contained in the S2 register. The two least significant bits of that register are
masked in order to force the target address to an instruction (word) boundary. The **.n**
(delayed branch) option causes the instruction following the **jmp.n** instruction to
execute before the target instruction.

To ensure future compatibility, the instruction following a **jmp.n** instruction should
not be a trap, jump, branch or any other instruction that modifies the instruction
pointers. Using such an instruction constitutes a programming error which is not detected.

The **jmp** instruction can be used to return from subroutines as shown in the following
example:

```
jmp r1
```

When branching or jumping to a subroutine, the **bsr** and **jsr** instructions,
respectively, place the return address in register **r1** as a hardware convention;
therefore, specifying register **r1** as the S2 register for a subroutine **jmp**
instruction causes program flow to be transferred to the return address.

## Instruction encoding

### Flow Control Category—Triadic Register

```encoding
jmp : 111101 0000000000 11000 N 00000 S2
```

### Fields

| Field | Meaning |
|---|---|
| N | 0—Next sequential instruction suppressed<br>1—Next sequential instruction executed before branch is taken |
| S2 | Source 2 Register (rS2) |
