# xmem — Exchange Register With Memory

*MC88110 User's Manual §10.1, printed pages 10-90–10-91
([PDF](../13-section-10-instruction-set.pdf#page=90)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** (temp) ← Source Register (specified as rD)<br>
Source Register ← Memory Location<br>
Memory Location ← (temp)

## Assembler syntax

| UNSCALED | | SCALED | |
|---|---|---|---|
| xmem.bu | rD,rS1,rS2 | xmem.bu | rD,rS1[rS2] |
| xmem | rD,rS1,rS2 | xmem | rD,rS1[rS2] |
| xmem.bu.usr | rD,rS1,rS2 | xmem.bu.usr | rD,rS1[rS2] |
| xmem.usr | rD,rS1,rS2 | xmem.usr | rD,rS1[rS2] |

## Exceptions

Data Access Exception<br>
Misaligned Access Exception (if not masked)<br>
Privilege Violation (**.usr** option only)

## Description

The **xmem** instruction exchanges the contents of the D register with a memory location. The
memory address base is contained in the S1 register. The memory location is calculated by
adding the 32-bit word index contained in the S2 register to the base address. The index in
the S2 register can be scaled or unscaled. Scaled index mode is indicated by enclosing the S2
register within square brackets.

The **xmem** instruction with no options specifies word (32-bit) operation. The **.bu**
option specifies unsigned byte (8-bit) operation. For the scaled index modes, the scale
factor is determined by the size option of the instruction. Operations that are byte and word
in size define scale factors of 1 and 4 respectively.

Execution of the **xmem** instruction serializes the MC88110 and allows all previous
operations to complete (effectively clearing the register scoreboard and data unit pipeline)
before the **xmem** executes.

The current memory space is defined by the value of the MODE bit. When MODE is set, the
memory access is normally to supervisor memory space; when MODE is clear, the memory access
is to user memory space. The MODE bit is located in bit 31 of the PSR and the value of the
MODE bit is reflected on the DS/<span style="text-decoration:overline">U</span> external bus
signal. The **.usr** option specifies that the memory access must be to the user address
space regardless of the mode bit in the PSR. The **.usr** option is only available in
supervisor mode.

In most cases, the **xmem** accesses must be atomic—i.e., the load and the store must not be
interrupted. Therefore, the <span style="text-decoration:overline">LK</span> (bus lock)
signal on the external bus is asserted to indicate that the bus arbitration circuitry should
not allow another bus master to gain control of the bus between cycles. The only
interruption which will occur in this case is a data access exception caused by the store
operation after the load has already been performed. If a data access exception occurs, the
**xmem** instruction must be re-executed after the software handles the exception to ensure
operand consistency.

The **xmem** data accesses are normally implemented as a locked sequence of a load followed by
a store. If the **xmem** data access is referencing a remote location, it may be desirable to
break up the load and store accesses. This is possible if the XMEM bit in the data MMU/cache
control register (DCTL) is set, causing the access to be implemented as a store followed by a
load. In this reverse case, the memory system must latch the data in the memory location
before storing the data from the processor. Then, on the subsequent load, the latched data is
loaded into the D register.

## Instruction encoding

### Load/Store/Exchange Category—Register Indirect with Scaled or Unscaled Index

```encoding
xmem : 111101 D S1 00000 W S U 000 S2
```

### Fields

| Field | Meaning |
|---|---|
| TY | 00—Byte<br>01—Word |
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| S2 | Source 2 Register (rS2) |
| W | 0—Byte<br>1—Word |
| S | 0—Unscaled<br>1—Scaled |
| U | 0—access per user/supervisor bit in PSR (normal mode)<br>1—access user space regardless of PSR |

## Transcription notes

- The legend begins with a **TY** field (00—Byte, 01—Word), but the diagram has no TY field.
  The size is selected by the one-bit **W** field (bit 10).
- DS/U and LK are printed with an overbar on U and LK (active-low signals), rendered here
  with an overline style.
