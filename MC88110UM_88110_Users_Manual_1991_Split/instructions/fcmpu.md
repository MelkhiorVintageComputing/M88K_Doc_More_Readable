# fcmpu — Unordered Floating-Point Compare

*MC88110 User's Manual §10.1, printed pages 10-26–10-28
([PDF](../13-section-10-instruction-set.pdf#page=26)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 :: Source 2

## Assembler syntax

```
fcmpu.sss rD,rS1,rS2          fcmpu.sss rD,xS1,xS2
fcmpu.ssd rD,rS1,rS2          fcmpu.ssd rD,xS1,xS2
fcmpu.sds rD,rS1,rS2          fcmpu.sds rD,xS1,xS2
fcmpu.sdd rD,rS1,rS2          fcmpu.sdd rD,xS1,xS2
                              fcmpu.ssx rD,xS1,xS2
                              fcmpu.sdx rD,xS1,xS2
                              fcmpu.sxs rD,xS1,xS2
                              fcmpu.sxd rD,xS1,xS2
                              fcmpu.sxx rD,xS1,xS2
```

## Exceptions

Floating-Point Reserved Operand<br>
Floating-Point Unimplemented

## Description

The **fcmpu** instruction checks the contents of the S1 and S2 registers for reserved operands
(NaNs, denormalized or unnormalized numbers). If a reserved operand is found, a floating-point
reserved operand exception is taken.

> **NOTE**
>
> If the reserved operand is a NaN, the reserved operand exception handler only sets the FINV
> bit when a signaling NaN is found. For the **fcmp** instruction, the handler sets the FINV bit
> in the FPSR if either a nonsignaling or signaling NaN is found. This is the only difference
> between the **fcmp** and **fcmpu** instructions.

If no reserved operands are found, the **fcmpu** instruction subtracts the S2 operand from the S1
operand, and based on the result of this subtraction, evaluates a number of conditions
according to the IEEE 754 standard. The evaluation results are returned as a bit string in the
D register and the subtraction result is discarded (no arithmetic overflow or underflow
exceptions are ever generated). A comparison to zero and to the bound value in register S2 is
also performed, returning bits in the bit string that correspond to the following conditions:
ou (out of range or unordered), ib (in range or on boundary), in (in range), and ob (out of
range or on boundary or unordered). If the S2 operand is negative, ou, ib, in, and ob are set to
zero. If execution of **fcmpu** is attempted while SFU1 is disabled, a floating-point
unimplemented exception is taken.

The returned comparison results can be used by branch on bit instructions (**bb0**, **bb1**) to
synthesize conditional branch on comparison operations (branch equal, branch greater, etc).

> **NOTE**
>
> The MC88110 performs IEEE 754 infinity arithmetic directly in hardware. Thus, unlike the
> MC88100, the MC88110 does not treat infinity (∞) as a reserved operand and infinity does not
> cause an exception.

When the processor is in TCFP mode (i.e., one of the TCFP bits in the FPCR is set), reserved
operands do not cause SFU1 exceptions; instead, when a reserved operand is detected, the
hardware delivers a default result approximating the IEEE defined result.

See **Section 4 Floating-Point Implementation** for more information on the floating-point
implementation.

### Result String

```
 31                                     18  17  16  15  14  13  12  11  10   9   8   7   6   5   4   3   2   1   0
|0  0  0  0  0  0  0  0  0  0  0  0  0  0|uge|ul |ule|ug |lg |ue |ob |in |ib |ou |ge |lt |le |gt |ne |eq |leg|un |
```

Bits 31–18 are not guaranteed to be zeros in future implementations.

| Bit | Meaning |
|---|---|
| uge: | unordered or greater than or equal |
| ul: | unordered or less than |
| ule: | unordered or less than or equal |
| ug: | unordered or greater than |
| lg: | less than or greater than |
| ue: | unordered or equal |
| ob | out of range or on boundary (figure 1) |
| in | in range (figure 2) |
| ib | in range or on boundary (figure 3) |
| ou | out of range (figure 4) |
| ge: | true (1) if and only if (rS1) ≥ (rS2) (signed greater than or equal) |
| lt: | true (1) if and only if (rS1) < (rS2) (signed less than) |
| le: | true (1) if and only if (rS1) ≤ (rS2) (signed less than or equal) |
| gt: | true (1) if and only if (rS1) > (rS2) (signed greater than) |
| ne: | true (1) if and only if (rS1) ≠ (rS2) (not equal) |
| eq: | true (1) if and only if (rS1) = (rS2) (equal) |
| leg: | true (1) if and only if the two operands are less than, greater than, or equal |
| un: | true (1) if and only if the two operands are unordered (i.e., one or both operands is a NaN). |

The ob, in, ib, and ou entries are illustrated on the page by number lines marking 0 and
(rS2); a heavy line marks the region where the bit is set, a filled dot (●) an included end
point, an open dot (○) an excluded one:

```
                                  0          (rS2)
(1) ob   out of range or on boundary   ━━━━●──────────●━━━━

                                  0          (rS2)
(2) in   in range                      ────○━━━━━━━━━━○────

                                  0          (rS2)
(3) ib   in range or on boundary       ────●━━━━━━━━━━●────

                                  0          (rS2)
(4) ou   out of range                  ━━━━○──────────○━━━━
```

## Instruction encoding

### Floating-Point Category—Triadic Register

```encoding
fcmpu : 100001 D S1 R 0111 T1:2 T2:2 01 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1 or xS1) |
| S2 | Source 2 Register (rS2 or xS2) |
| R | 0—Source Operands in GRF<br>1—Source Operands in XRF |
| T1 | Source 1 Operand Size |
| T2 | Source 2 Operand Size<br>Note: For the T1 and T2 Fields:<br>00—Single-Precision<br>01—Double-Precision<br>10—Double-Extended-Precision<br>11—Unused |

## Transcription notes

- The labels ob, in, ib and ou in the result-string legend are printed without a trailing
  colon, unlike the other entries; reproduced as printed. The "(figure n)" references in the
  table are added by this transcription to tie each entry to its number-line drawing.
- The description says ob means "out of range or on boundary or unordered", while the
  result-string legend gives ob as only "out of range or on boundary" (and ou as "out of range"
  where the description says "out of range or unordered").
- The field legend prints the S1 and S2 labels with subscript digits ("S₁:", "S₂:") and lists
  S2 before R, T1 and T2; it has no "Register File:" line for R (the **fcmp** page has one).
