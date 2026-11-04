# st — Store Register To Memory

*MC88110 User's Manual §10.1, printed pages 10-76–10-78
([PDF](../13-section-10-instruction-set.pdf#page=76)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Memory Location ← Source Register (specified as rD)

## Assembler syntax

| UNSCALED | | UNSCALED | | SCALED | |
|---|---|---|---|---|---|
| st.b | rD,rS1,SIMM16 | st.b | rD,rS1,rS2 | st.b | rD,rS1[rS2] |
| st.h | rD,rS1,SIMM16 | st.h | rD,rS1,rS2 | st.h | rD,rS1[rS2] |
| st | rD,rS1,SIMM16 | st | rD,rS1,rS2 | st | rD,rS1[rS2] |
| st.d | rD,rS1,SIMM16 | st.d | rD,rS1,rS2 | st.d | rD,rS1[rS2] |
| | | st.b.usr | rD,rS1,rS2 | st.b.usr | rD,rS1[rS2] |
| | | st.h.usr | rD,rS1,rS2 | st.h.usr | rD,rS1[rS2] |
| | | st.usr | rD,rS1,rS2 | st.usr | rD,rS1[rS2] |
| | | st.d.usr | rD,rS1,rS2 | st.d.usr | rD,rS1[rS2] |
| | | st.b.wt | rD,rS1,rS2 | st.b.wt | rD,rS1[rS2] |
| | | st.h.wt | rD,rS1,rS2 | st.h.wt | rD,rS1[rS2] |
| | | st.wt | rD,rS1,rS2 | st.wt | rD,rS1[rS2] |
| | | st.d.wt | rD,rS1,rS2 | st.d.wt | rD,rS1[rS2] |
| | | st.b.usr.wt | rD,rS1,rS2 | st.b.usr.wt | rD,rS1[rS2] |
| | | st.h.usr.wt | rD,rS1,rS2 | st.h.usr.wt | rD,rS1[rS2] |
| | | st.usr.wt | rD,rS1,rS2 | st.usr.wt | rD,rS1[rS2] |
| | | st.d.usr.wt | rD,rS1,rS2 | st.d.usr.wt | rD,rS1[rS2] |
| st | xD,rS1,SIMM16 | st | xD,rS1,rS2 | st | xD,rS1[rS2] |
| st.d | xD,rS1,SIMM16 | st.d | xD,rS1,rS2 | st.d | xD,rS1[rS2] |
| st.x | xD,rS1,SIMM16 | st.x | xD,rS1,rS2 | st.x | xD,rS1[rS2] |
| | | st.usr | xD,rS1,rS2 | st.usr | xD,rS1[rS2] |
| | | st.d.usr | xD,rS1,rS2 | st.d.usr | xD,rS1[rS2] |
| | | st.x.usr | xD,rS1,rS2 | st.x.usr | xD,rS1[rS2] |
| | | st.wt | xD,rS1,rS2 | st.wt | xD,rS1[rS2] |
| | | st.d.wt | xD,rS1,rS2 | st.d.wt | xD,rS1[rS2] |
| | | st.x.wt | xD,rS1,rS2 | st.x.wt | xD,rS1[rS2] |
| | | st.usr.wt | xD,rS1,rS2 | st.usr.wt | xD,rS1[rS2] |
| | | st.d.usr.wt | xD,rS1,rS2 | st.d.usr.wt | xD,rS1[rS2] |
| | | st.x.usr.wt | xD,rS1,rS2 | st.x.usr.wt | xD,rS1[rS2] |

## Exceptions

Data Access Exception<br>
Misaligned Access Exception (if not masked)<br>
Privilege Violation (**.usr** option only)

## Description

The **st** instruction writes the contents of a specified register to a specified memory
location. The D register contains the data to be stored in memory. The memory base address
is contained in the S1 register. The memory location is calculated by adding to the base
address either a 16-bit immediate index or the signed 32-bit word index contained in the S2
register. An immediate index is sign-extended if the processor is in the signed immediate
mode or zero-extended if the processor is in the unsigned mode. An index in the S2 register
can be scaled or unscaled. Scaled index mode is indicated by enclosing the S2 register within
square brackets.

The **st** instruction with no options specifies word (32-bit) operation. The **.b** option
specifies byte (8-bit) operation, **.h** specifies half-word (16-bit), **.d** specifies double
word (64-bit), and **.x** specifies a quad word (128-bit). For the scaled index modes, the
scale factor is determined by the size option of the instruction. Operations that are byte,
half-word, word, double-word, and quad word in size have scale factors of 1, 2, 4, 8, and 16,
respectively. A **st** instruction with a **.wt** option causes the store operation to
write-through the cache and unconditionally update memory.

> **NOTE**
>
> Although the extended register file is 80 bits wide in the MC88110, all memory accesses
> from the extended register file must be aligned to quad-word (128-bit) boundaries. Thus,
> the **st.x** instruction provides a scale factor of 16.

Data transfers are always aligned on their size boundary in memory. If a misaligned access is
attempted with the MXM bit in the PSR cleared, a misaligned access exception is taken. If the
misaligned access exception is disabled (MXM bit is set), the least significant bits of the
address are ignored—i.e., the reference is performed to the next lower address boundary
which is size aligned.

When the MODE bit of the PSR is set, the memory access is normally to supervisor memory
space; when MODE is clear, the memory access is normally to user memory space. The **.usr**
option specifies that the memory access must be to the user memory space regardless of the
MODE bit in the PSR. The **.usr** option is only available in supervisor mode.

## Instruction encoding

### Load/Store/Exchange Category—Register Indirect with Immediate Index (GRF)

```encoding
st (GRF) : 0010 TY:2 D S1 SI16:16
```

### Load/Store/Exchange Category—Register Indirect with Immediate Index (XRF—Single)

```encoding
st (XRF) : 001101 D S1 SI16:16
```

### Load/Store/Exchange Category—Register Indirect with Immediate Index (XRF—Double)

```encoding
st.d (XRF) : 001100 D S1 SI16:16
```

### Load/Store/Exchange Category—Register Indirect with Immediate Index (XRF—Extended)

```encoding
st.x (XRF) : 001110 D S1 SI16:16
```

### Load/Store/Exchange Category—Register Indirect with Scaled or Unscaled Index (Signed Load)

```encoding
st : 11110 R D S1 0010 TY:2 S U T 00 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD or xD) |
| S1 | Source 1 Register |
| S2 | Source 2 Register |
| SIMM16 | 16-Bit Signed or Unsigned Immediate Operand |
| R | 0—Source Operands in XRF<br>1—Source Operands in GRF |
| S | 0—Unscaled Index<br>1—Scaled Index |
| T | 0—Normal Store<br>1—Store Through the Cache (Write-Through) |
| U | 0—Normal Access<br>1—Access User Space Regardless of PSR |
| TY (R=1) | 00—Double Word<br>01—Word<br>10—Half-Word<br>11—Byte |
| TY (R=0) | 00—Double Word<br>01—Word<br>10—Quad Word<br>11—Unused |

## Transcription notes

- The caption of the scaled/unscaled-index diagram reads "(Signed Load)", which looks like
  a leftover from the **ld** page; this is a store. Kept as printed.
- The immediate field is labelled **SI16** in the four immediate-index diagrams, while the
  legend and the assembler syntax call it **SIMM16**.
- The legend calls D "Destination Register (rD or xD)", although for **st** the D register is
  the source of the data (the Operation line says "Source Register (specified as rD)").
- The "TY (R=1)" legend also applies to the immediate-index GRF diagram, which has no R bit.
  In the immediate-index forms, the extended register file sizes are selected by the
  major opcode (XRF—Single/Double/Extended) instead of by TY.
- The legend gives R as 0—XRF, 1—GRF for this load/store form. That is the opposite of the
  R bit of the floating-point instructions (e.g. **trnc**: 0—GRF, 1—XRF).
