# bcnd — Conditional Branch

*MC88110 User's Manual §10.1, printed pages 10-7–10-8
([PDF](../13-section-10-instruction-set.pdf#page=7)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** If condition true, transfer program flow to (D16<<2) + (address of **bcnd**)

## Assembler syntax

```
bcnd     eq0,rS1,D16        bcnd.n   eq0,rS1,D16
bcnd     ne0,rS1,D16        bcnd.n   ne0,rS1,D16
bcnd     gt0,rS1,D16        bcnd.n   gt0,rS1,D16
bcnd     lt0,rS1,D16        bcnd.n   lt0,rS1,D16
bcnd     ge0,rS1,D16        bcnd.n   ge0,rS1,D16
bcnd     le0,rS1,D16        bcnd.n   le0,rS1,D16
bcnd     M5,rS1,D16         bcnd.n   M5,rS1,D16
```

## Exceptions

None

## Description

The **bcnd** instruction provides conditional branching in one instruction without requiring an explicit compare instruction. The **bcnd** instruction examines the data contained in the S1 register and branches if the value in the register meets the specified condition (**eq0** for equals zero, etc.). To form the branch target address, the 16-bit displacement is shifted left two bits and sign-extended to form a word displacement, and then this displacement is added to the address of the **bcnd** instruction. The **.n** (delayed branch) option causes the instruction following the **bcnd.n** instruction to be executed before the branch target instruction.

The MC88110 assembler provides mnemonics for commonly used comparison conditions. The following chart lists these mnemonics and their corresponding bit values for the M5 field. The M5 field may also be indicated explicitly by a literal value.

| Mnemonic | Bit 25 | Bit 24 | Bit 23 | Bit 22 | Bit 21 | |
|---|---|---|---|---|---|---|
| **eq0** (equals zero) | 0 | 0 | 0 | 1 | 0 | Not Taken |
| **ne0** (not equal to zero) | 0 | 1 | 1 | 0 | 1 | Taken |
| **gt0** (greater than zero) | 0 | 0 | 0 | 0 | 1 | Taken |
| **lt0** (less than zero) | 0 | 1 | 1 | 0 | 0 | Not Taken |
| **ge0** (greater than/equals zero) | 0 | 0 | 0 | 1 | 1 | Taken |
| **le0** (less than/equals zero) | 0 | 1 | 1 | 1 | 0 | Not Taken |

Static branch prediction conventions have been added such that specifying the not equal to zero, greater than zero, and greater than/equals zero conditions indicates that the branch is likely to be taken. Specifying the equals zero, less than zero, and less than/equals zero conditions indicates that the branch is not likely to be taken.

To ensure future compatibility, the instruction following a **bcnd.n** instruction should not be a trap, jump, branch or any other instruction that modifies the instruction pointer. Using such an instruction constitutes a programming error which is not detected.

## Instruction encoding

### Flow Control Category—Register with 16-Bit Displacement

```encoding
bcnd : 11101 N M5:5 S1 D16:16
```

### Fields

| Field | Meaning |
|---|---|
| N | 0—Next sequential instruction suppressed.<br>1—Next sequential instruction executed before branch is taken |
| M5 | 5-Bit Condition Match Field:<br>bit 25—reserved, unused by the branch selection logic (must be zero for future compatibility)<br>bit 24—maximum negative number [Sign and Zero]<br>bit 23—less than zero [Sign and (not Zero)]<br>bit 22—equal to zero [(not Sign) and Zero]<br>bit 21—greater than zero [(not Sign) and (not Zero)] |
| S1 | Source 1 Register (rS1) |
| D16 | 16-Bit Sign-Extended Displacement |

## Transcription notes

- The Operation line wraps in print as "… (address of" / "bcnd)"; joined here.
- The description says the displacement "is shifted left two bits and sign-extended", the reverse order of the wording on the **bb0**/**bb1**/**br** pages ("sign-extended and shifted left two bits"); the result is the same. Kept as printed.
- The six mnemonics in the chart all set bit 24 equal to bit 23, so the "maximum negative number" (0x80000000) case follows the "less than zero" case.
