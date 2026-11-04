# fmul — Floating-Point Multiply

*MC88110 User's Manual §10.1, printed pages 10-36–10-37
([PDF](../13-section-10-instruction-set.pdf#page=36)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 * Source 2

## Assembler syntax

```
fmul.sss   rD,rS1,rS2      fmul.sss   xD,xS1,xS2
fmul.ssd   rD,rS1,rS2      fmul.ssd   xD,xS1,xS2
fmul.sds   rD,rS1,rS2      fmul.sds   xD,xS1,xS2
fmul.sdd   rD,rS1,rS2      fmul.sdd   xD,xS1,xS2
fmul.dss   rD,rS1,rS2      fmul.dss   xD,xS1,xS2
fmul.dsd   rD,rS1,rS2      fmul.dsd   xD,xS1,xS2
fmul.dds   rD,rS1,rS2      fmul.dds   xD,xS1,xS2
fmul.ddd   rD,rS1,rS2      fmul.ddd   xD,xS1,xS2
                           fmul.ssx   xD,xS1,xS2
                           fmul.sdx   xD,xS1,xS2
                           fmul.sxs   xD,xS1,xS2
                           fmul.sxd   xD,xS1,xS2
                           fmul.sxx   xD,xS1,xS2
                           fmul.dsx   xD,xS1,xS2
                           fmul.ddx   xD,xS1,xS2
                           fmul.dxs   xD,xS1,xS2
                           fmul.dxd   xD,xS1,xS2
                           fmul.dxx   xD,xS1,xS2
                           fmul.xss   xD,xS1,xS2
                           fmul.xsd   xD,xS1,xS2
                           fmul.xsx   xD,xS1,xS2
                           fmul.xds   xD,xS1,xS2
                           fmul.xdd   xD,xS1,xS2
                           fmul.xdx   xD,xS1,xS2
                           fmul.xxs   xD,xS1,xS2
                           fmul.xxd   xD,xS1,xS2
                           fmul.xxx   xD,xS1,xS2
```

## Exceptions

Floating-Point Reserved Operand<br>
Floating-Point Overflow<br>
Floating-Point Underflow<br>
Floating-Point Inexact (if not masked)<br>
Floating-Point Unimplemented

## Description

The **fmul** instruction checks the contents of the S1 and S2 registers for
reserved operands. If reserved operands are found, a floating-point reserved operand
exception is taken. If no reserved operands are found, the S1 and S2 operands are
multiplied according to the IEEE 754 standard, and the result is placed in the D register.
Exception conditions also occur when an overflow, underflow, or inexact result is
detected. If execution of **fmul** is attempted while SFU1 is disabled, a floating-point
unimplemented exception is taken.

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
fmul : 100001 D S1 R 0000 T1:2 T2:2 TD:2 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD or xD) |
| S1 | Source 1 Register (rS1 or xS1) |
| R | 0—Source Operands in GRF<br>1—Source Operands in XRF |
| T1 | Source 1 Operand Size |
| T2 | Source 2 Operand Size |
| TD | Destination Operand Size<br>Note: For T1, T2, and TD Fields:<br>00—Single-Precision<br>01—Double-Precision<br>10—Double-Extended-Precision<br>11—Unused |
| S2 | Source 2 Register (rS2 or xS2) |
