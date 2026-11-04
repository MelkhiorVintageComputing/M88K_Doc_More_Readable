# ld — Load Register from Memory

*MC88100 User's Manual §3.4, printed pages 3-65–3-66
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=65)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination Register ← Source Data

## Assembler syntax

| UNSCALED | UNSCALED | SCALED |
|---|---|---|
| `ld.b      rD,rS1,IMM16` | `ld.b      rD,rS1,rS2` | `ld.b      rD,rS1[rS2]` |
| `ld.bu     rD,rS1,IMM16` | `ld.bu     rD,rS1,rS2` | `ld.bu     rD,rS1[rS2]` |
| `ld.h      rD,rS1,IMM16` | `ld.h      rD,rS1,rS2` | `ld.h      rD,rS1[rS2]` |
| `ld.hu     rD,rS1,IMM16` | `ld.hu     rD,rS1,rS2` | `ld.hu     rD,rS1[rS2]` |
| `ld        rD,rS1,IMM16` | `ld        rD,rS1,rS2` | `ld        rD,rS1[rS2]` |
| `ld.d      rD,rS1,IMM16` | `ld.d      rD,rS1,rS2` | `ld.d      rD,rS1[rS2]` |
| | `ld.b.usr  rD,rS1,rS2` | `ld.b.usr  rD,rS1[rS2]` |
| | `ld.bu.usr rD,rS1,rS2` | `ld.bu.usr rD,rS1[rS2]` |
| | `ld.h.usr  rD,rS1,rS2` | `ld.h.usr  rD,rS1[rS2]` |
| | `ld.hu.usr rD,rS1,rS2` | `ld.hu.usr rD,rS1[rS2]` |
| | `ld.usr    rD,rS1,rS2` | `ld.usr    rD,rS1[rS2]` |
| | `ld.d.usr  rD,rS1,rS2` | `ld.d.usr  rD,rS1[rS2]` |

## Exceptions

Data Access Exception<br>
Misaligned Access Exception (if not masked)<br>
Privilege Violation (**.usr** option only)

## Description

This instruction reads data from the specified memory location and loads it into the destination
register. The memory base address is contained in the **rS1** register. Added to this base is
either a zero-extended 16-bit immediate index or an unsigned 32-bit word index contained in the
**rS2** register. The index in the **rS2** register can be scaled or unscaled. The destination
register is marked 'in use' (in the scoreboard register) until the memory fetch completes.

Exceptions are recognized between any two memory transactions on the P bus. Therefore, the
double-word load (**ld.d**) can encounter a data access exception between word accesses. Also, if
the destination register is **r31** for the **ld.d** instruction, the most significant word of the
data is placed in **r31**. The least significant word is read from memory but is not written into
**r0**; **r0** always contains zero (due to hardware convention). The two bus transactions required
for a double-word load do not lock the P bus. Therefore, in a system that interfaces the data P bus
to CMMUs, the double-word load to memory may be interrupted by an alternate memory bus master.

The **ld** instruction with no options specifies a 32-bit operation. The **.b** option specifies
signed byte (8 bits), **.bu** specifies unsigned byte (8 bits), **.h** specifies signed half word
(16 bits), **.hu** specifies unsigned half word (16 bits), and **.d** specifies double word (64
bits). For the scaled index modes, the scale factor is determined by the size option of the
instruction. Operations that are byte, half word, word, and double word in size define scale
factors of 1, 2, 4, and 8, respectively, when the **rS2** field is specified within square
brackets [ ].

When the MODE bit of the PSR is set, the memory address is normally to supervisor memory space;
when MODE is clear, the memory address is normally to user memory space, and the value of the MODE
bit is reflected on the DS/U̅ P bus signal. The **.usr** option specifies that the memory access
must be to the user address space regardless of the mode bit (user or supervisor) in the PSR. The
**.usr** option is privileged and only available in supervisor mode.

## Instruction encoding

### Load/Store/Exchange Category — Register Indirect with Zero-Extended Immediate Index

```encoding
ld (imm) : 00 P:2 TY:2 D S1 I16:16
```

### Load/Store/Exchange Category — Register Indirect with Index

```encoding
ld (uns) : 111101 D S1 00 P:2 TY:2 0 U 000 S2
```

### Load/Store/Exchange Category — Register Indirect with Scaled Index

```encoding
ld (scl) : 111101 D S1 00 P:2 TY:2 1 U 000 S2
```

### Fields

| Field | Meaning |
|---|---|
| P | 00 – Load Unsigned (half-word and byte operation only)<br>01 – Load Signed |
| TY | 00 – Double Word<br>01 – Word<br>10 – Half Word<br>11 – Byte |
| D | Destination Register |
| S1 | Source 1 Register |
| I16 | 16-Bit Immediate Index |
| U | 0 – Access per User/Supervisor Bit in PSR (normal mode)<br>1 – Access User Space Regardless of PSR |
| S2 | Source 2 Register |
