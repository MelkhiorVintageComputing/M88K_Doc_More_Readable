# xmem — Exchange Register with Memory

*MC88100 User's Manual §3.4, printed pages 3-92–3-93
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=92)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** (temp) ← Source Register<br>
Source Register ← Destination<br>
Destination ← (temp)

## Assembler syntax

| UNSCALED | UNSCALED |
|---|---|
| `xmem.bu      rD,rS1,IMM16` | `xmem.bu      rD,rS1,rS2` |
| `xmem         rD,rS1,IMM16` | `xmem         rD,rS1,rS2` |
| | `xmem.bu.usr  rD,rS1,rS2` |
| | `xmem.usr     rD,rS1,rS2` |

| SCALED |
|---|
| `xmem.bu      rD,rS1[rS2]` |
| `xmem         rD,rS1[rS2]` |
| `xmem.bu.usr  rD,rS1[rS2]` |
| `xmem.usr     rD,rS1[rS2]` |

## Exceptions

Data Access Exception<br>
Misaligned Access Exception (if not masked)<br>
Privilege Violation (**.usr** option only)

## Description

The **xmem** instruction exchanges the contents of the destination register
with a memory location. The memory base address is contained in the **rS1** register.
Added to this base is either a zero-extended 16-bit immediate index or the unsigned
32-bit word index contained in the **rS2** register. The index in the **rS2** register can be
scaled or unscaled. If the instruction does not cause a priviledge exception, the contents
of the **rD** register are exchanged (load and store) with the memory location. The
destination register is marked 'in use' (in the scoreboard register) until the memory
fetch completes.

The memory accesses generated for the load and store are indivisible; that is, the
instruction cannot be interrupted by external interrupts, bus arbitration, or imprecise
exceptions. The only potential interruption occurs if the store causes a data access
exception after the load has already been performed. After the software handles the
exception, the **xmem** instruction must be executed again to ensure operand consist-
ency.

Execution of the **xmem** instruction synchronizes the MC88100 in that all previous
operations are allowed to complete (effectively clearing the scoreboard register and
data unit pipeline) before the **xmem** executes.

The **xmem** instruction with no options specifies a 32-bit operation. The **.bu** option
specifies an unsigned byte (8 bits).

For the scaled index modes, the scale factor is determined by the size option of the
instruction. Operations that are byte and word in size define scale factors of one and
four respectively, when the **rS2** field is specified within square [ ].

The current memory space is defined by the value of bit 31 (MODE) in the PSR. When
MODE is set, the memory address is normally to supervisor memory space; when
MODE is clear, the memory address is to user memory space, and the value of the
MODE bit is reflected on the DS/U̅ P bus signal. The **.usr** option specifies that the
memory access must be to the user address space regardless of the mode bit (user
or supervisor) in the PSR. The **.usr** option is privileged and only available in supervisor
mode.

The **xmem** instruction asserts the D̅L̅O̅C̅K̅ (bus lock) signal on the P bus to prevent
the memory accesses from being interrupted. Bus locking with the **xmem** instruction
is intended for semaphore operations and can have side effects on the on-chip cache
of an MC88200 (CMMU). Refer to **SECTION 8 APPLICATIONS INFORMATION** for more
information on synchronization operations.

## Instruction encoding

### Load/Store/Exchange Category — Register Indirect with Zero-Extended Immediate Index

```encoding
xmem (imm) : 0000 TY:2 D S1 IMM16
```

### Load/Store/Exchange Category — Register Indirect with Index

```encoding
xmem (uns) : 111101 D S1 0000 TY:2 0 U 000 S2
```

### Load/Store/Exchange Category — Register Indirect with Scaled Index

```encoding
xmem (scl) : 111101 D S1 0000 TY:2 1 U 000 S2
```

### Fields

| Field | Meaning |
|---|---|
| TY | 00 – Byte<br>01 – Word |
| D | Destination Register |
| S1 | Source 1 Register |
| IMM16 | 16-Bit Immediate Index |
| S2 | Source 2 Register |
| U | 0 – Access per User/Supervisor Bit in PSR (normal mode)<br>1 – Access User Space Regardless of PSR |

## Transcription notes

- "priviledge" is misspelled as printed.
- The description calls the **rS2** index "unsigned", whereas the **st** page (3-79) calls
  the same register index "signed"; reproduced as printed.
- The Assembler Syntax area has two column groups both headed UNSCALED (immediate and
  register index), with SCALED below the first.
- The immediate-index field is labelled "IMM16" in this page's diagram and legend; the
  summary table (3-12) labels it "I16" (as does the **st** page).
