# pcmp — Pixel Compare

*MC88110 User's Manual §10.1, printed page 10-64
([PDF](../13-section-10-instruction-set.pdf#page=64)). Encodings checked against the
[opcode summary](../OPCODES.md) by [`check-instruction-encodings.py`](../check-instruction-encodings.py).*

**Operation:** Destination ← Source 1 :: Source 2

## Assembler syntax

```
pcmp    rD,rS1,rS2
```

## Exceptions

Graphics (SFU2) Unimplemented

## Description

The **pcmp** instruction compares the two 32-bit fields contained in the S1:S1+1 register
pair to the corresponding fields in the S2:S2+1 register pair using unsigned arithmetic. An
8-bit result string is returned in the D register. The format of the result string is as
follows:

```
rD[3:0]:     0
rD[4]:       (rS1[63:32]  ≥ rS2[63:32])  and  (rS1[31:0]  ≥ rS2[31:0]])
rD[5]:       (rS1[63:32]  < rS2[63:32])  and  (rS1[31:0]  < rS2[31:0]])
rD[6]:       (rS1[63:32]  ≥ rS2[63:32])  and  (rS1[31:0]  < rS2[31:0]])
rD[7]:       (rS1[63:32]  < rS2[63:32])  and  (rS1[31:0]  ≥ rS2[31:0]])
rD[8]:       !rD[4]
rD[9]:       !rD[5]
rD[10]:      !rD[6]
rD[11]:      !rD[7]
rD[31:12]:   0
```

## Instruction encoding

### Graphics Category—Triadic Register

```encoding
pcmp : 100010 D S1 00111 0000 11 S2
```

### Fields

| Field | Meaning |
|---|---|
| D | Destination Register (rD) |
| S1 | Source 1 Register (rS1) |
| S2 | Source 2 Register (rS2) |

## Transcription notes

- Each of the rD[4]–rD[7] lines ends with an unbalanced extra bracket, printed
  "rS2[31:0]])"; kept as printed (the intended text is "rS2[31:0])").
