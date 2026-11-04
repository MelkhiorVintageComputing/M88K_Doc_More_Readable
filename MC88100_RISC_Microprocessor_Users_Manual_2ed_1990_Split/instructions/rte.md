# rte — Return from Exception (Privileged Instruction)

*MC88100 User's Manual §3.4, printed page 3-77
([PDF](../06-section-03-addressing-modes-and-instruction-set.pdf#page=77)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** PSR ← EPSR<br>
NIP ← SNIP<br>
FIP ← SFIP<br>
SB ← SSBR

## Assembler syntax

```
rte
```

## Exceptions

Privilege Violation

## Description

This instruction provides an orderly termination of exception processing. It causes the exception
time and shadow registers to be restored into the appropriate execution units and pipelines.
Instruction execution resumes in the context defined by the SNIP, SFIP, EPSR, and SSBR registers.
An **rte** instruction executed in the user mode causes a privilege violation.

Execution of the **rte** instruction synchronizes the MC88100 in that all previous operations are
allowed to complete (effectively clearing the scoreboard register and data-unit pipeline) before
the **rte** executes.

See **SECTION 6 EXCEPTIONS** for more information on exceptions and the side effects of executing
an **rte** instruction. Refer to **SECTION 8 APPLICATIONS INFORMATION** for information on
serialization.

## Instruction encoding

### Flow-Control Catageory — Triadic Register

```encoding
rte : 111101 0000000000* 11111100000 00000*
```

\*The MC88100 does not decode these bits; however, they should be assembled as shown to guarantee
compatibility with future implementations.

## Transcription notes

- The encoding caption is printed "Flow-Control Catageory" (sic), kept as printed.
- The page prints no field legend (the encoding has no variable fields).
- The page marks bits 4–0 (`00000*`) with the "does not decode" asterisk, like Table 3-14
  (numeric listing); the rte row of Table 3-13 prints them without the asterisk.
