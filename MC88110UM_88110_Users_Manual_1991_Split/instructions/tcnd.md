# tcnd — Conditional Trap

*MC88110 User's Manual §10.1, printed pages 10-86–10-87
([PDF](../13-section-10-instruction-set.pdf#page=86)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** If Condition True: Trap

## Assembler syntax

```
tcnd    eq0,rS1,D16
tcnd    ne0,rS1,D16
tcnd    gt0,rS1,D16
tcnd    lt0,rS1,D16
tcnd    ge0,rS1,D16
tcnd    le0,rS1,D16
tcnd    M5,rS1,D16
```

## Exceptions

Trap VEC9<br>
Privilege Violation

## Description

The **tcnd** instruction provides conditional trapping in one instruction without requiring
an explicit compare instruction. The **tcnd** instruction examines the data contained in the
S1 register and initiates exception processing if the value in the register meets the
specified condition (**eq0** for equals zero, etc.). The exception vector address is formed
by concatenating the upper 20 bits of the vector base register with the 9-bit VEC9 field
followed by a 3-bit field of zeros. The **.n** (delayed trap) option causes the instruction
following the **tcnd.n** instruction to be executed before the branch target instruction.

> **NOTE**
>
> In user mode, a trap to a hardware vector (vectors 0–127) causes a privilege violation
> exception.

The Motorola MC88110 assembler provides mnemonics for commonly used comparison conditions.
The following chart lists these mnemonics and their corresponding bit values for the M5
field. The M5 field may also be indicated explicitly by a literal value.

| | Bit: 25 | 24 | 23 | 22 | 21 |
|---|:-:|:-:|:-:|:-:|:-:|
| **eq0** (equals zero) | 0 | 0 | 0 | 1 | 0 |
| **ne0** (not equal to zero) | 0 | 1 | 1 | 0 | 1 |
| **gt0** (greater than zero) | 0 | 0 | 0 | 0 | 1 |
| **lt0** (less than zero) | 0 | 1 | 1 | 0 | 0 |
| **ge0** (greater than/equals zero) | 0 | 0 | 0 | 1 | 1 |
| **le0** (less than/equals zero) | 0 | 1 | 1 | 1 | 0 |

The **tcnd** instruction serializes the MC88110 and allows all previous operations to
complete (effectively clearing the register scoreboard and data unit pipeline) before the
**tcnd** executes.

## Instruction encoding

### Flow Control Category—9-Bit Vector Table Address

```encoding
tcnd : 111100 M5:5 S1 1110100 VEC9:9
```

### Fields

| Field | Meaning |
|---|---|
| M5 | 5-Bit Condition Match Field<br>bit 25: reserved, unused by the condition selection logic<br>bit 24: maximum negative number [Sign and Zero]<br>bit 23: less than zero [Sign and (not Zero)]<br>bit 22 equal to zero [(not Sign) and Zero]<br>bit 21: greater than zero [(not Sign) and (not Zero)] |
| S1 | Source 1 Register (rS1) |
| VEC9 | Vector number from the start of the address in the vector base register |

## Transcription notes

- The assembler syntax gives the third operand as **D16**, but the instruction has no
  displacement. The encoding and the description use the 9-bit vector number **VEC9**.
- The description mentions a **.n** (delayed trap) option and a "branch target instruction",
  apparently carried over from **bcnd**. The syntax lists no **tcnd.n**, the encoding has no
  N bit, and Table 10-7 shows none either.
- The legend line for bit 22 has no colon after "bit 22", unlike the other lines. Kept as
  printed.
