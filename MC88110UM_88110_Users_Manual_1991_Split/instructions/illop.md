# illop — Illegal Operation

*MC88110 User's Manual §10.1, printed page 10-43
([PDF](../13-section-10-instruction-set.pdf#page=43)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** None

## Assembler syntax

```
illop1
illop2
illop3
```

## Exceptions

Unimplemented Opcode

## Description

The three **illop** instructions perform no user visible operation but
unconditionally cause an unimplemented opcode exception to be taken.

## Instruction encoding

### Flow Control Category—Triadic Register

```encoding
illop : 111101 0000000000 11111100000000 IL:2
```

### Fields

| Field | Meaning |
|---|---|
| IL | Identifies the illegal opcode instruction<br>01—Illegal Opcode 1<br>10—Illegal Opcode 2<br>11—Illegal Opcode 3 |

## Transcription notes

- The IL legend lists only 01, 10 and 11; IL = 00 is not an **illop** (with IL = 00 the
  word would be the encoding of **rte**, see [OPCODES.md](../OPCODES.md)).
