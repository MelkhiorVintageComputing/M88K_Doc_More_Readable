# fdiv — Floating-Point Divide

*MC88110 User's Manual §10.1, printed pages 10-30–10-31
([PDF](../13-section-10-instruction-set.pdf#page=30)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 / Source 2

## Assembler syntax

```
fdiv.sss   rD,rS1,rS2      fdiv.sss   xD,xS1,xS2
fdiv.ssd   rD,rS1,rS2      fdiv.ssd   xD,xS1,xS2
fdiv.sds   rD,rS1,rS2      fdiv.sds   xD,xS1,xS2
fdiv.sdd   rD,rS1,rS2      fdiv.sdd   xD,xS1,xS2
fdiv.dss   rD,rS1,rS2      fdiv.dss   xD,xS1,xS2
fdiv.dsd   rD,rS1,rS2      fdiv.dsd   xD,xS1,xS2
fdiv.dds   rD,rS1,rS2      fdiv.dds   xD,xS1,xS2
fdiv.ddd   rD,rS1,rS2      fdiv.ddd   xD,xS1,xS2
                           fdiv.ssx   xD,xS1,xS2
                           fdiv.sdx   xD,xS1,xS2
                           fdiv.sxs   xD,xS1,xS2
                           fdiv.sxd   xD,xS1,xS2
                           fdiv.sxx   xD,xS1,xS2
                           fdiv.dsx   xD,xS1,xS2
                           fdiv.ddx   xD,xS1,xS2
                           fdiv.dxs   xD,xS1,xS2
                           fdiv.dxd   xD,xS1,xS2
                           fdiv.dxx   xD,xS1,xS2
                           fdiv.xss   xD,xS1,xS2
                           fdiv.xsd   xD,xS1,xS2
                           fdiv.xsx   xD,xS1,xS2
                           fdiv.xds   xD,xS1,xS2
                           fdiv.xdd   xD,xS1,xS2
                           fdiv.xdx   xD,xS1,xS2
                           fdiv.xxs   xD,xS1,xS2
                           fdiv.xxd   xD,xS1,xS2
                           fdiv.xxx   xD,xS1,xS2
```

## Exceptions

Floating-Point Reserved Operand<br>
Floating-Point Divide-by-Zero<br>
Floating-Point Overflow<br>
Floating-Point Underflow<br>
Floating-Point Inexact (if not masked)<br>
Floating-Point Unimplemented

## Description

The **fdiv** instruction checks the contents of the S1 and S2 registers for
reserved operands (NaNs, denormalized or unnormalized numbers). If reserved
operands are found, a floating-point reserved operand exception is taken. If no reserved
operands are found, the S1 operand is divided by the S2 operand according to the IEEE
754 standard, and the result is placed in the D register. Any combination of single-,
double-, and double-extended-precision operands can be specified. Attempting to divide
by zero causes a floating-point divide-by-zero exception. Exception conditions also
occur when an overflow, underflow, or inexact result is detected. If execution of **fdiv** is
attempted while SFU1 is disabled, a floating-point unimplemented exception is taken.

> **NOTE**
>
> The MC88110 performs IEEE 754 infinity arithmetic directly in
> hardware. Thus, unlike the MC88100, the MC88110 does not
> treat infinity (∞) as a reserved operand and infinity does not
> cause an exception.

See **Section 4 Floating-Point Implementation** for more information on the
floating-point implementation.

## Instruction encoding

### Floating-Point Category—Triadic Register

```encoding
fdiv : 100001 D S1 R 1110 T1:2 T2:2 TD:2 S2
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
