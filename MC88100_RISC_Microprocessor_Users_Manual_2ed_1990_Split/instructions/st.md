# st — Store Register to Memory

*MC88100 User's Manual §3.4, printed pages 3-79–3-80
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=79)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Memory Location ← Source Register (specified as **rD**)

## Assembler syntax

| UNSCALED | UNSCALED | SCALED |
|---|---|---|
| `st.b    rD,rS1,IMM16` | `st.b      rD,rS1,rS2` | `st.b      rD,rS1[rS2]` |
| `st.h    rD,rS1,IMM16` | `st.h      rD,rS1,rS2` | `st.h      rD,rS1[rS2]` |
| `st      rD,rS1,IMM16` | `st        rD,rS1,rS2` | `st        rD,rS1[rS2]` |
| `st.d    rD,rS1,IMM16` | `st.d      rD,rS1,rS2` | `st.d      rD,rS1[rS2]` |
| | `st.b.usr  rD,rS1,rS2` | `st.b.usr  rD,rS1[rS2]` |
| | `st.h.usr  rD,rS1,rS2` | `st.h.usr  rD,rS1[rS2]` |
| | `st.usr    rD,rS1,rS2` | `st.usr    rD,rS1[rS2]` |
| | `st.d.usr  rD,rS1,rS2` | `st.d.usr  rD,rS1[rS2]` |

## Exceptions

Data Access Exception<br>
Misaligned Access Exception (if not masked)<br>
Privilege Violation (**.usr** option only)

## Description

This instruction writes the contents of the specified register to the specified
memory location. The **rD** field is used to specify the register data that will be stored
in memory. The memory base address is contained in the **rS1** register. Added to this
base is either a zero-extended 16-bit immediate index or the signed 32-bit word index
contained in the **rS2** register. The index in the **rS2** register can be scaled or unscaled.

Exceptions are recognized between any two memory transactions on the P bus. There-
fore, the double-word instruction (**st.d**) can encounter a data access exception between
word accesses. Also, if the source register is **r31** for the **st.d** instruction, the data is
taken from **r31** and **r0**. The two bus transactions required for a double-word store do
not lock the P bus. Therefore, in a system that interfaces the data P bus to CMMUs,
the double-word store to memory may be interrupted by an alternate memory bus
master.

The **st** instruction with no options specifies a 32-bit operation. The **.b** option specifies
byte (8 bits), **.h** specifies half word (16 bits), and **.d** specifies double word (64 bits,
registers **rD** and **rD**+1). For the scaled index modes, the scale factor is determined by
the size option of the instruction. Operations that are byte, half word, word, and double
word in size define scale factors of 1, 2, 4, and 8, respectively, when the **rS2** field is
specified within square brackets **[ ]**.

When the MODE bit of the PSR is set, the memory address is normally to supervisor
memory space; when MODE is clear, the memory address is normally to user memory
space, and the value of the MODE bit is reflected on the DS/U̅ P bus signal. The **.usr**
option specifies that the memory access must be to the user address space regardless
of the mode bit (user or supervisor) in the PSR. The **.usr** option is privileged and only
available in supervisor mode.

## Instruction encoding

### Load/Store/Exchange Category — Register Indirect with Zero-Extended Immediate Index

```encoding
st (imm) : 0010 TY:2 D S1 I16:16
```

### Load/Store/Exchange Category — Register Indirect with Index

```encoding
st (uns) : 111101 D S1 0010 TY:2 0 U 000 S2
```

### Load/Store/Exchange Category — Register Indirect with Scaled Index

```encoding
st (scl) : 111101 D S1 0010 TY:2 1 U 000 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | For the store instruction, this destination field actually specifies the data (source) that is stored |
| TY | 00 – Double Word<br>01 – Word<br>10 – Half Word<br>11 – Byte |
| S1 | Source 1 Register |
| I16 | 16-Bit Immediate Index |
| U | 0 – Access per User/Supervisor Bit in PSR (normal mode)<br>1 – Access User Space Regardless of PSR |
| S2 | Source 2 Register |
