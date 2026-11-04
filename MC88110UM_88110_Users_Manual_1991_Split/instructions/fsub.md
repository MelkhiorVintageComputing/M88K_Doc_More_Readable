# fsub — Floating-Point Subtract

*MC88110 User's Manual §10.1, printed pages 10-40–10-41
([PDF](../13-section-10-instruction-set.pdf#page=40)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1–Source 2

## Assembler syntax

```
fsub.sss   rD,rS1,rS2      fsub.sss   xD,xS1,xS2
fsub.ssd   rD,rS1,rS2      fsub.ssd   xD,xS1,xS2
fsub.sds   rD,rS1,rS2      fsub.sds   xD,xS1,xS2
fsub.sdd   rD,rS1,rS2      fsub.sdd   xD,xS1,xS2
fsub.dss   rD,rS1,rS2      fsub.dss   xD,xS1,xS2
fsub.dsd   rD,rS1,rS2      fsub.dsd   xD,xS1,xS2
fsub.dds   rD,rS1,rS2      fsub.dds   xD,xS1,xS2
fsub.ddd   rD,rS1,rS2      fsub.ddd   xD,xS1,xS2
                           fsub.ssx   xD,xS1,xS2
                           fsub.sdx   xD,xS1,xS2
                           fsub.sxs   xD,xS1,xS2
                           fsub.sxd   xD,xS1,xS2
                           fsub.sxx   xD,xS1,xS2
                           fsub.dsx   xD,xS1,xS2
                           fsub.ddx   xD,xS1,xS2
                           fsub.dxs   xD,xS1,xS2
                           fsub.dxd   xD,xS1,xS2
                           fsub.dxx   xD,xS1,xS2
                           fsub.xss   xD,xS1,xS2
                           fsub.xsd   xD,xS1,xS2
                           fsub.xsx   xD,xS1,xS2
                           fsub.xds   xD,xS1,xS2
                           fsub.xdd   xD,xS1,xS2
                           fsub.xdx   xD,xS1,xS2
                           fsub.xxs   xD,xS1,xS2
                           fsub.xxd   xD,xS1,xS2
                           fsub.xxx   xD,xS1,xS2
```

## Exceptions

Floating-Point Reserved Operand<br>
Floating-Point Overflow<br>
Floating-Point Underflow<br>
Floating-Point Inexact (if not masked)<br>
Floating-Point Unimplemented

## Description

The **fsub** instruction checks the contents of the S1 and S2 registers for
reserved operands. If reserved operands are found, a floating-point reserved operand
exception is taken. If no reserved operands are found, the S2 operand is subtracted from
the S1 operand according to the IEEE 754 standard, and the result is placed in the D
register. If execution of **fsub** is attempted while the FPU is disabled, a floating-point
unimplemented exception is taken. Exception conditions also occur when an overflow,
underflow, or inexact result is detected.

> **NOTE**
>
> The MC88110 performs IEEE 754 infinity arithmetic directly in
> hardware. Thus, unlike the MC88100, the MC88110 does not
> treat infinity (∞) as a reserved operand and infinity does not
> cause an exception.

When the processor is in TCFP mode (i.e., one of the TCFP bits in the FPCR is set),
reserved operands do not cause SFU1 exceptions; instead, when a reserved operand is
detected, the hardware delivers a default result approximating the IEEE defined result.
See **Section 4 Floating-Point Implementation** for more details on TCFP mode.

## Instruction encoding

### Floating-Point Category—Triadic Register

```encoding
fsub : 100001 D S1 R 0110 T1:2 T2:2 TD:2 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD or xD) |
| S1 | Source 1 Register (rS1 or xS1) |
| R | 0—Source Operands in GRF<br>1—Source Operands in XRF |
| T1 | Source 1 Operand Size |
| T2 | Source 2 Operand Size |
| TD | Destination Operand Size<br>Note: For the T1, T2, and TD Fields:<br>00—Single-Precision<br>01—Double-Precision<br>10—Double-Extended-Precision<br>11—Unused |
| S2 | Source 2 Register (rS2 or xS2) |

## Transcription notes

- In the assembler syntax, most operand lists are typeset with subscript register numbers
  (rS₁,rS₂ / xS₁,xS₂), while a few lines (e.g. **fsub.dsd**, **fsub.ddd**) use ordinary
  digits; all are transcribed as rS1,rS2 / xS1,xS2.
- The description says "while the FPU is disabled", where the **fdiv** and **fmul** pages say
  "while SFU1 is disabled".
