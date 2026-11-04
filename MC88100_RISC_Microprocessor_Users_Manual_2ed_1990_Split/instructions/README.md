# MC88100 instruction descriptions — Section 3.4

One file per instruction description of Section 3.4 of the manual, transcribed from
the page images: operation, assembler syntax, exceptions, description, encoding and
field legend. Each encoding is written as an `encoding` block in the syntax of
[`../opcode-tables.txt`](../opcode-tables.txt) and checked against the opcode summary
([`../OPCODES.md`](../OPCODES.md)) by
[`../check-instruction-encodings.py`](../check-instruction-encodings.py).
Misprints and inconsistencies found on a page are listed in that file's
*Transcription notes*.

| Instruction | Title | Printed pages | Encodings | Notes |
|---|---|---|--:|:-:|
| [**add**](add.md) | Integer Add | [3-29–3-30](../06-section-03-addressing-modes-and-instruction-set.pdf#page=29) | 2 | yes |
| [**addu**](addu.md) | Unsigned Integer Add | [3-31](../06-section-03-addressing-modes-and-instruction-set.pdf#page=31) | 2 |  |
| [**and**](and.md) | Logical AND | [3-32](../06-section-03-addressing-modes-and-instruction-set.pdf#page=32) | 2 | yes |
| [**bb0**](bb0.md) | Branch On Bit Clear | [3-33](../06-section-03-addressing-modes-and-instruction-set.pdf#page=33) | 1 |  |
| [**bb1**](bb1.md) | Branch On Bit Set | [3-34](../06-section-03-addressing-modes-and-instruction-set.pdf#page=34) | 1 | yes |
| [**bcnd**](bcnd.md) | Conditional Branch | [3-35–3-36](../06-section-03-addressing-modes-and-instruction-set.pdf#page=35) | 1 | yes |
| [**br**](br.md) | Unconditional Branch | [3-37](../06-section-03-addressing-modes-and-instruction-set.pdf#page=37) | 1 |  |
| [**bsr**](bsr.md) | Branch To Subroutine | [3-38](../06-section-03-addressing-modes-and-instruction-set.pdf#page=38) | 1 | yes |
| [**clr**](clr.md) | Clear Bit Field | [3-39](../06-section-03-addressing-modes-and-instruction-set.pdf#page=39) | 2 | yes |
| [**cmp**](cmp.md) | Integer Compare | [3-40–3-41](../06-section-03-addressing-modes-and-instruction-set.pdf#page=40) | 2 | yes |
| [**div**](div.md) | Signed Integer Divide | [3-42](../06-section-03-addressing-modes-and-instruction-set.pdf#page=42) | 2 |  |
| [**divu**](divu.md) | Unsigned Integer Divide | [3-43](../06-section-03-addressing-modes-and-instruction-set.pdf#page=43) | 2 | yes |
| [**ext**](ext.md) | Extract Signed Bit Field | [3-44–3-45](../06-section-03-addressing-modes-and-instruction-set.pdf#page=44) | 2 | yes |
| [**extu**](extu.md) | Extract Unsigned Bit Field | [3-46–3-47](../06-section-03-addressing-modes-and-instruction-set.pdf#page=46) | 2 | yes |
| [**fadd**](fadd.md) | Floating-Point Add | [3-48–3-49](../06-section-03-addressing-modes-and-instruction-set.pdf#page=48) | 1 | yes |
| [**fcmp**](fcmp.md) | Floating-Point Compare | [3-50–3-51](../06-section-03-addressing-modes-and-instruction-set.pdf#page=50) | 1 | yes |
| [**fdiv**](fdiv.md) | Floating-Point Divide | [3-52–3-53](../06-section-03-addressing-modes-and-instruction-set.pdf#page=52) | 1 | yes |
| [**ff0**](ff0.md) | Find First Bit Clear | [3-54](../06-section-03-addressing-modes-and-instruction-set.pdf#page=54) | 1 |  |
| [**ff1**](ff1.md) | Find First Bit Set | [3-55](../06-section-03-addressing-modes-and-instruction-set.pdf#page=55) | 1 |  |
| [**fldcr**](fldcr.md) | Load from Floating-Point Control Register | [3-56](../06-section-03-addressing-modes-and-instruction-set.pdf#page=56) | 1 | yes |
| [**flt**](flt.md) | Convert Integer to Floating Point | [3-57](../06-section-03-addressing-modes-and-instruction-set.pdf#page=57) | 1 |  |
| [**fmul**](fmul.md) | Floating-Point Multiply | [3-58](../06-section-03-addressing-modes-and-instruction-set.pdf#page=58) | 1 |  |
| [**fstcr**](fstcr.md) | Store to Floating-Point Control Register | [3-59](../06-section-03-addressing-modes-and-instruction-set.pdf#page=59) | 1 | yes |
| [**fsub**](fsub.md) | Floating-Point Subtract | [3-60](../06-section-03-addressing-modes-and-instruction-set.pdf#page=60) | 1 | yes |
| [**fxcr**](fxcr.md) | Exchange Floating-Point Control Register | [3-61](../06-section-03-addressing-modes-and-instruction-set.pdf#page=61) | 1 |  |
| [**int**](int.md) | Round Floating Point to Integer | [3-62](../06-section-03-addressing-modes-and-instruction-set.pdf#page=62) | 1 |  |
| [**jmp**](jmp.md) | Unconditional Jump | [3-63](../06-section-03-addressing-modes-and-instruction-set.pdf#page=63) | 1 | yes |
| [**jsr**](jsr.md) | Jump to Subroutine | [3-64](../06-section-03-addressing-modes-and-instruction-set.pdf#page=64) | 1 | yes |
| [**ld**](ld.md) | Load Register from Memory | [3-65–3-66](../06-section-03-addressing-modes-and-instruction-set.pdf#page=65) | 3 |  |
| [**lda**](lda.md) | Load Address | [3-67–3-68](../06-section-03-addressing-modes-and-instruction-set.pdf#page=67) | 3 | yes |
| [**ldcr**](ldcr.md) | Load from Control Register | [3-69](../06-section-03-addressing-modes-and-instruction-set.pdf#page=69) | 1 |  |
| [**mak**](mak.md) | Make Bit Field | [3-70–3-71](../06-section-03-addressing-modes-and-instruction-set.pdf#page=70) | 2 |  |
| [**mask**](mask.md) | Logical Mask Immediate | [3-72](../06-section-03-addressing-modes-and-instruction-set.pdf#page=72) | 1 |  |
| [**mul**](mul.md) | Integer Multiply | [3-73](../06-section-03-addressing-modes-and-instruction-set.pdf#page=73) | 2 |  |
| [**nint**](nint.md) | Floating-Point Round to Nearest Integer | [3-74](../06-section-03-addressing-modes-and-instruction-set.pdf#page=74) | 1 |  |
| [**or**](or.md) | Logical OR | [3-75](../06-section-03-addressing-modes-and-instruction-set.pdf#page=75) | 2 |  |
| [**rot**](rot.md) | Rotate Register | [3-76](../06-section-03-addressing-modes-and-instruction-set.pdf#page=76) | 2 | yes |
| [**rte**](rte.md) | Return from Exception | [3-77](../06-section-03-addressing-modes-and-instruction-set.pdf#page=77) | 1 | yes |
| [**set**](set.md) | Set Bit Field | [3-78](../06-section-03-addressing-modes-and-instruction-set.pdf#page=78) | 2 | yes |
| [**st**](st.md) | Store Register to Memory | [3-79–3-80](../06-section-03-addressing-modes-and-instruction-set.pdf#page=79) | 3 |  |
| [**stcr**](stcr.md) | Store to Control Register | [3-81](../06-section-03-addressing-modes-and-instruction-set.pdf#page=81) | 1 |  |
| [**sub**](sub.md) | Integer Subtract | [3-82–3-83](../06-section-03-addressing-modes-and-instruction-set.pdf#page=82) | 2 |  |
| [**subu**](subu.md) | Unsigned Integer Subtract | [3-84](../06-section-03-addressing-modes-and-instruction-set.pdf#page=84) | 2 |  |
| [**tb0**](tb0.md) | Trap On Bit Clear | [3-85](../06-section-03-addressing-modes-and-instruction-set.pdf#page=85) | 1 |  |
| [**tb1**](tb1.md) | Trap On Bit Set | [3-86](../06-section-03-addressing-modes-and-instruction-set.pdf#page=86) | 1 |  |
| [**tbnd**](tbnd.md) | Trap On Bounds Check | [3-87](../06-section-03-addressing-modes-and-instruction-set.pdf#page=87) | 2 |  |
| [**tcnd**](tcnd.md) | Conditional Trap | [3-88–3-89](../06-section-03-addressing-modes-and-instruction-set.pdf#page=88) | 1 | yes |
| [**trnc**](trnc.md) | Truncate Floating-Point to Integer | [3-90](../06-section-03-addressing-modes-and-instruction-set.pdf#page=90) | 1 |  |
| [**xcr**](xcr.md) | Exchange Control Register | [3-91](../06-section-03-addressing-modes-and-instruction-set.pdf#page=91) | 1 | yes |
| [**xmem**](xmem.md) | Exchange Register with Memory | [3-92–3-93](../06-section-03-addressing-modes-and-instruction-set.pdf#page=92) | 3 | yes |
| [**xor**](xor.md) | Logical Exclusive OR | [3-94](../06-section-03-addressing-modes-and-instruction-set.pdf#page=94) | 2 |  |
