# tcnd — Conditional Trap

*MC88100 User's Manual §3.4, printed pages 3-88–3-89
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=88)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** If Condition True: Trap

## Assembler syntax

```
tcnd    eq0,rS1,VEC9
tcnd    ne0,rS1,VEC9
tcnd    gt0,rS1,VEC9
tcnd    lt0,rS1,VEC9
tcnd    ge0,rS1,VEC9
tcnd    le0,rS1,VEC9
tcnd    M5,rS1,VEC9
```

## Exceptions

Trap VEC9<br>
Privilege Violation

## Description

The **tcnd** instruction examines the data contained in the **rS1** register to
determine the value of two bits: 1) the sign bit (most significant bit) and 2) the zero
bit (logical NORing of the 31 low-order operand bits). These two bits are concatenated
to form an index into the M5 field of the instruction. If the indexed bit is one, then
exception processing is initiated. This allows traps on conditions such as zero, neg-
ative, positive, greater than or equal to zero, and less than or equal to zero, without
preceding the trap instruction by a compare instruction. The exception vector address
is formed by concatenating the upper 20 bits of the vector base register with the 9-
bit VEC9 field followed by a 3-bit field of zeros.

The Motorola MC88100 assembler provides mnemonics for commonly used compar-
ison conditions. The following chart lists these mnemonics and their corresponding
bit values for the M5 field. The M5 field may also be indicated explicitly by a literal
value.

| Bit: | 25 | 24 | 23 | 22 | 21 |
|---|:-:|:-:|:-:|:-:|:-:|
| **eq0** (equals zero) | 0 | 0 | 0 | 1 | 0 |
| **ne0** (not equal to zero) | 0 | 1 | 1 | 0 | 1 |
| **gt0** (greater than zero) | 0 | 0 | 0 | 0 | 1 |
| **lt0** (less than zero) | 0 | 1 | 1 | 0 | 0 |
| **ge0** (greater than/equal zero) | 0 | 0 | 0 | 1 | 1 |
| **le0** (less than/equals zero) | 0 | 1 | 1 | 1 | 0 |

Execution of the **tcnd** instruction synchronizes the MC88100 in that all previous op-
erations are allowed to complete (effectively clearing the scoreboard register and data
unit pipeline) before the **tcnd** executes.

In the user mode, a trap to a hardware vector (vectors 0 through 127) causes a privilege
violation exception whether or not the trap condition is met.

## Instruction encoding

### Flow-Control Category — 9-Bit Vector Table Address

```encoding
tcnd : 111100 M5:5 S1 1110100 VEC9:9
```

### Fields

| Field | Meaning |
|---|---|
| M5 | 5-Bit Condition Match Field<br>bit 25: reserved, unused by the branch selection logic<br>bit 24: maximum negative number [Sign and Zero]<br>bit 23: less than zero [Sign and (not Zero)]<br>bit 22: equal to zero [(not Sign) and Zero]<br>bit 21: greater than zero [(not Sign) and (not Zero)] |
| S1 | Source 1 Register |
| VEC9 | Vector Number from the start of the Page Address in the Vector Base Register |

## Transcription notes

- The M5 legend says bit 25 is "unused by the branch selection logic" although this is a
  trap instruction (wording shared with **bcnd**); reproduced as printed.
