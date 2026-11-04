# fadd — Floating-Point Add

*MC88110 User's Manual §10.1, printed pages 10-21–10-22
([PDF](../13-section-10-instruction-set.pdf#page=21)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 + Source 2

## Assembler syntax

```
fadd.sss  rD,rS1,rS2          fadd.sss  xD,xS1,xS2
fadd.ssd  rD,rS1,rS2          fadd.ssd  xD,xS1,xS2
fadd.sds  rD,rS1,rS2          fadd.sds  xD,xS1,xS2
fadd.sdd  rD,rS1,rS2          fadd.sdd  xD,xS1,xS2
fadd.dss  rD,rS1,rS2          fadd.dss  xD,xS1,xS2
fadd.dsd  rD,rS1,rS2          fadd.dsd  xD,xS1,xS2
fadd.dds  rD,rS1,rS2          fadd.dds  xD,xS1,xS2
fadd.ddd  rD,rS1,rS2          fadd.ddd  xD,xS1,xS2
                              fadd.ssx  xD,xS1,xS2
                              fadd.sdx  xD,xS1,xS2
                              fadd.sxs  xD,xS1,xS2
                              fadd.sxd  xD,xS1,xS2
                              fadd.sxx  xD,xS1,xS2
                              fadd.dsx  xD,xS1,xS2
                              fadd.ddx  xD,xS1,xS2
                              fadd.dxs  xD,xS1,xS2
                              fadd.dxd  xD,xS1,xS2
                              fadd.dxx  xD,xS1,xS2
                              fadd.xss  xD,xS1,xS2
                              fadd.xsd  xD,xS1,xS2
                              fadd.xsx  xD,xS1,xS2
                              fadd.xds  xD,xS1,xS2
                              fadd.xdd  xD,xS1,xS2
                              fadd.xdx  xD,xS1,xS2
                              fadd.xxs  xD,xS1,xS2
                              fadd.xxd  xD,xS1,xS2
                              fadd.xxx  xD,xS1,xS2
```

## Exceptions

Floating-Point Reserved Operand<br>
Floating-Point Overflow<br>
Floating-Point Underflow<br>
Floating-Point Inexact (if not masked)<br>
Floating-Point Unimplemented

## Description

The **fadd** instruction checks the data in the S1 and S2 registers for reserved operands
(NaNs, denormalized or unnormalized numbers). If reserved operands are found, a floating-point
reserved operand exception is taken. If no reserved operands are found, the S1 and S2 operands
are added according to the IEEE 754 standard, and the result is placed in the D register.
Exception conditions occur when an overflow, underflow, or inexact result is detected. If
execution of **fadd** is attempted while SFU1 is disabled, a floating-point unimplemented
exception is taken.

Any combination of single- and double-precision operands can be specified in the general
register file and any combination of single-, double-, or double-extended-precision operands
can be specified in the extended register file.

> **NOTE**
>
> The MC88110 performs IEEE 754 infinity arithmetic directly in hardware. Thus, unlike the
> MC88100, the MC88110 does not treat infinity (∞) as a reserved operand and infinity does not
> cause an exception.

When the processor is in TCFP mode (i.e., one of the TCFP bits in the FPCR is set), reserved
operands do not cause SFU1 exceptions; instead, when a reserved operand is detected, the
hardware delivers a default result approximating the IEEE defined result. See **Section 4
Floating-Point Implementation** for more details on TCFP mode.

## Instruction encoding

### Floating-Point Category—Triadic Register

```encoding
fadd : 100001 D S1 R 0101 T1:2 T2:2 TD:2 S2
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
