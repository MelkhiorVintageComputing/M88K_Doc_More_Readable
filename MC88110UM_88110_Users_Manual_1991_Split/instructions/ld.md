# ld — Load Register From Memory

*MC88110 User's Manual §10.1, printed pages 10-47–10-49
([PDF](../13-section-10-instruction-set.pdf#page=47)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination Register ← Memory Location

## Assembler syntax

| UNSCALED | | UNSCALED | | SCALED | |
|---|---|---|---|---|---|
| ld.b | rD,rS1,SI16 | ld.b | rD,rS1,rS2 | ld.b | rD,rS1[rS2] |
| ld.bu | rD,rS1,SI16 | ld.bu | rD,rS1,rS2 | ld.bu | rD,rS1[rS2] |
| ld.h | rD,rS1,SI16 | ld.h | rD,rS1,rS2 | ld.h | rD,rS1[rS2] |
| ld.hu | rD,rS1,SI16 | ld.hu | rD,rS1,rS2 | ld.hu | rD,rS1[rS2] |
| ld | rD,rS1,SI16 | ld | rD,rS1,rS2 | ld | rD,rS1[rS2] |
| ld.d | rD,rS1,SI16 | ld.d | rD,rS1,rS2 | ld.d | rD,rS1[rS2] |
| | | ld.b.usr | rD,rS1,rS2 | ld.b.usr | rD,rS1[rS2] |
| | | ld.bu.usr | rD,rS1,rS2 | ld.bu.usr | rD,rS1[rS2] |
| | | ld.h.usr | rD,rS1,rS2 | ld.h.usr | rD,rS1[rS2] |
| | | ld.hu.usr | rD,rS1,rS2 | ld.hu.usr | rD,rS1[rS2] |
| | | ld.usr | rD,rS1,rS2 | ld.usr | rD,rS1[rS2] |
| | | ld.d.usr | rD,rS1,rS2 | ld.d.usr | rD,rS1[rS2] |
| ld | xD,rS1,SI16 | ld | xD,rS1,rS2 | ld | xD,rS1[rS2] |
| ld.d | xD,rS1,SI16 | ld.d | xD,rS1,rS2 | ld.d | xD,rS1[rS2] |
| ld.x | xD,rS1,SI16 | ld.x | xD,rS1,rS2 | ld.x | xD,rS1[rS2] |
| | | ld.usr | xD,rS1,rS2 | ld.usr | xD,rS1[rS2] |
| | | ld.d.usr | xD,rS1,rS2 | ld.d.usr | xD,rS1[rS2] |
| | | ld.x.usr | xD,rS1,rS2 | ld.x.usr | xD,rS1[rS2] |

## Exceptions

Data Access Exception<br>
Misaligned Access Exception (if not masked)<br>
Privilege Violation (**.usr** option only)

## Description

The **ld** instruction reads data from the specified memory location and loads it into the
D register. The memory base address is contained in the S1 register. Added to this base is
either an unsigned 32-bit word index contained in the S2 register or a 16-bit immediate
index. An immediate index is sign-extended if the processor is in signed immediate mode or
zero-extended if the processor is in unsigned mode. An index in the S2 register can be
scaled or unscaled. Scaled index mode is indicated by enclosing the S2 register within
square brackets. When a **ld** instruction is being executed, the D register is marked
"in use" in the register scoreboard until the memory fetch completes.

The **ld** instruction with no options specifies word (32-bit) operation. The **.b** option
specifies signed byte (8-bit) operation, **.bu** specifies unsigned byte (8-bit), **.h**
specifies signed half-word (16-bit), **.hu** specifies unsigned half-word (16-bit), **.d**
specifies double word (64-bit), and **.x** specifies quad word (128-bit). For the scaled
index modes, the scale factor is determined by the size option of the instruction.
Operations that are byte, half-word, word, double word, and quad word in size have scale
factors of 1, 2, 4, 8, and 16, respectively.

> **NOTE**
>
> Although the extended register file is 80 bits wide in the MC88110, all memory accesses
> from the extended register file must be aligned to quad-word (128-bit) boundaries. Thus,
> the **ld.x** instruction provides a scale factor of 16.

When the MODE bit of the PSR is set, the memory access is normally to supervisor memory
space; when MODE is clear, the memory access is normally to user memory space. The
**.usr** option specifies that the memory access must be to the user address space
regardless of the MODE bit. The **.usr** option is only available in supervisor mode.

If the D register is **r0**, a special cache control operation (touch, allocate, or flush)
may be performed. See **Section 6 Instruction and Data Caches** for more information on
these operations.

## Instruction encoding

### Load/Store/Exchange Category—Register Indirect with Immediate Index (GRF)

```encoding
ld (GRF) : 0001 TY:2 D S1 SI16:16
```

### Load/Store/Exchange Category—Register Indirect with Immediate Index (GRF—Unsigned Load)

```encoding
ld.u (GRF) : 00001 b:1 D S1 SI16:16
```

### Load/Store/Exchange Category—Register Indirect with Immediate Index (XRF—Single)

```encoding
ld (XRF) : 000001 D S1 SI16:16
```

### Load/Store/Exchange Category—Register Indirect with Immediate Index (XRF—Double)

```encoding
ld.d (XRF) : 000000 D S1 SI16:16
```

### Load/Store/Exchange Category—Register Indirect with Immediate Index (XRF—Extended)

```encoding
ld.x (XRF) : 001111 D S1 SI16:16
```

### Load/Store/Exchange Category—Register Indirect with Scaled or Unscaled Index (Signed Load)

```encoding
ld : 11110 R D S1 0001 TY:2 S U 000 S2
```

### Load/Store/Exchange Category—Register Indirect with Scaled or Unscaled Index (Unsigned Load)

```encoding
ld.u : 111101 D S1 00001 B S U 000 S2
```

### Fields

| Field | Meaning |
|---|---|
| TY (GRF, R=1) | 00—Double Word<br>01—Word<br>10—Half-Word<br>11—Byte |
| TY (R=0) | 00—Double Word<br>01—Word<br>10—Quad Word<br>11—Unused |
| B | 0—Half-Word<br>1—Byte |
| R | 0—Destination Register in XRF<br>1—Destination Register in GRF |
| S | 0—Unscaled Index<br>1—Scaled Index |
| D | Destination Register (rD or xD) |
| S1 | Source 1 Register (rS1) |
| SIMM16 | 16-Bit Immediate Index |
| U | 0—access per user/supervisor bit in PSR (normal mode)<br>1—access user space regardless of PSR |
| S2 | Source 2 Register (rS2) |

## Transcription notes

- The one-bit size field of the immediate-index GRF—Unsigned Load diagram (bit 26) is
  printed as a lowercase **b**, while the scaled/unscaled Unsigned Load diagram (bit 10)
  and the legend print **B**; the encoding line keeps the lowercase `b:1` as printed.
  Table 10-6 names this bit `B`.
- The immediate field is labelled **SI16** in all five immediate-index diagrams, but the
  legend calls it **SIMM16** ("16-Bit Immediate Index"). The assembler syntax uses SI16.
- The legend heading "TY (GRF, R=1)" applies to the immediate-index GRF diagram, which
  has no R bit; the "R=1"/"R=0" qualifiers refer to the R bit of the signed
  scaled/unscaled diagram. Kept as printed.
