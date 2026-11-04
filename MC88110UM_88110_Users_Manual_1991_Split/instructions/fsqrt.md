# fsqrt — Floating-Point Square Root

*MC88110 User's Manual §10.1, printed page 10-38
([PDF](../13-section-10-instruction-set.pdf#page=38)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Square Root (Source 2)

## Assembler syntax

```
fsqrt.ss   rD,rS2          fsqrt.ss   xD,xS2
fsqrt.sd   rD,rS2          fsqrt.sd   xD,xS2
fsqrt.ds   rD,rS2          fsqrt.ds   xD,xS2
fsqrt.dd   rD,rS2          fsqrt.dd   xD,xS2
                           fsqrt.sx   xD,xS2
                           fsqrt.dx   xD,xS2
                           fsqrt.xs   xD,xS2
                           fsqrt.xd   xD,xS2
                           fsqrt.xx   xD,xS2
```

## Exceptions

Floating-Point Unimplemented

## Description

The **fsqrt** instruction calculates the square root of the floating-point
value contained in the S2 register and places the result in the specified D register. The
S2 and D registers must reside in the same register file.

> **NOTE**
>
> The MC88110 does not implement the square root instruction
> in hardware. Instead, executing the **fsqrt** instruction causes a
> floating-point unimplemented exception, and a software
> handler is provided to emulate the square root operation.

## Instruction encoding

### Floating-Point Category—Triadic Register

```encoding
fsqrt : 100001 D 00000 R 111100 T2:2 TD:2 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD or xD) |
| S2 | Source 2 Register (rS2 or xS2) |
| R | 0—Source Operand in GRF<br>1—Source Operand in XRF |
| T2 | Source 2 Operand Size |
| TD | Destination Operand Size<br>Note: For the T2 and TD Fields:<br>00—Single-Precision<br>01—Double-Precision<br>10—Double-Extended-Precision<br>11—Unused |
