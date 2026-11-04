# rte — Return From Exception (Privileged Instruction)

*MC88110 User's Manual §10.1, printed page 10-73
([PDF](../13-section-10-instruction-set.pdf#page=73)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:**<br>
PSR ← EPSR<br>
XIP ← EXIP<br>
NIP ← ENIP

## Assembler syntax

```
rte
```

## Exceptions

Privilege Violation

## Description

The **rte** instruction provides an orderly termination of exception processing. First,
the **rte** instruction causes the machine to be serialized to guarantee that all exception
handler instructions complete. Next, the PSR is restored from the EPSR, and the machine is
placed in the correct mode (user or supervisor). Finally, the XIP is restored from the EXIP
and the instruction at that address is fetched. If the excepting instruction was in the
delay slot of a branch as indicated by the D bit in the EXIP, then the NIP is restored from
the ENIP, the instruction at the address in the ENIP is fetched, and normal execution
resumes. If the instruction was not in a branch delay slot, the NIP is calculated by normal
instruction processing when execution resumes. An **rte** instruction executed in the user
mode causes a privilege violation.

See **Section 7 Exceptions** for more information on exceptions and the side effects of
executing an **rte** instruction.

## Instruction encoding

### Flow Control Category—Triadic Register

```encoding
rte : 111101 0000000000 11111100000 00000
```

## Transcription notes

- The page prints no field legend (the encoding has no variable fields), so there is no
  "Fields" section.
