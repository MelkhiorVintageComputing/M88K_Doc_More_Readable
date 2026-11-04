# MC88110 instruction descriptions — Section 10.1

One file per instruction description of Section 10.1 of the manual, transcribed from
the page images: operation, assembler syntax, exceptions, description, encoding and
field legend. Each encoding is written as an `encoding` block in the syntax of
[`../opcode-tables.txt`](../opcode-tables.txt) and checked against the opcode summary
([`../OPCODES.md`](../OPCODES.md)) by
[`../check-instruction-encodings.py`](../check-instruction-encodings.py).
Misprints and inconsistencies found on a page are listed in that file's
*Transcription notes*.

| Instruction | Title | Printed pages | Encodings | Notes |
|---|---|---|--:|:-:|
| [**add**](add.md) | Integer Add | [10-2](../13-section-10-instruction-set.pdf#page=2) | 2 | yes |
| [**addu**](addu.md) | Unsigned Integer Add | [10-3](../13-section-10-instruction-set.pdf#page=3) | 2 |  |
| [**and**](and.md) | Logical AND | [10-4](../13-section-10-instruction-set.pdf#page=4) | 2 |  |
| [**bb0**](bb0.md) | Branch On Bit Clear | [10-5](../13-section-10-instruction-set.pdf#page=5) | 1 |  |
| [**bb1**](bb1.md) | Branch On Bit Set | [10-6](../13-section-10-instruction-set.pdf#page=6) | 1 | yes |
| [**bcnd**](bcnd.md) | Conditional Branch | [10-7–10-8](../13-section-10-instruction-set.pdf#page=7) | 1 | yes |
| [**br**](br.md) | Unconditional Branch | [10-9](../13-section-10-instruction-set.pdf#page=9) | 1 |  |
| [**bsr**](bsr.md) | Branch To Subroutine | [10-10](../13-section-10-instruction-set.pdf#page=10) | 1 | yes |
| [**clr**](clr.md) | Clear Bit Field | [10-11–10-12](../13-section-10-instruction-set.pdf#page=11) | 2 | yes |
| [**cmp**](cmp.md) | Integer Compare | [10-13–10-14](../13-section-10-instruction-set.pdf#page=13) | 2 | yes |
| [**divs**](divs.md) | Signed Integer Divide | [10-15](../13-section-10-instruction-set.pdf#page=15) | 2 | yes |
| [**divu**](divu.md) | Unsigned Integer Divide | [10-16](../13-section-10-instruction-set.pdf#page=16) | 2 | yes |
| [**ext**](ext.md) | Extract Signed Bit Field | [10-17–10-18](../13-section-10-instruction-set.pdf#page=17) | 2 | yes |
| [**extu**](extu.md) | Extract Unsigned Bit Field | [10-19–10-20](../13-section-10-instruction-set.pdf#page=19) | 2 | yes |
| [**fadd**](fadd.md) | Floating-Point Add | [10-21–10-22](../13-section-10-instruction-set.pdf#page=21) | 1 |  |
| [**fcmp**](fcmp.md) | Floating-Point Compare | [10-23–10-25](../13-section-10-instruction-set.pdf#page=23) | 1 | yes |
| [**fcmpu**](fcmpu.md) | Unordered Floating-Point Compare | [10-26–10-28](../13-section-10-instruction-set.pdf#page=26) | 1 | yes |
| [**fcvt**](fcvt.md) | Convert Floating-Point Precision | [10-29](../13-section-10-instruction-set.pdf#page=29) | 1 | yes |
| [**fdiv**](fdiv.md) | Floating-Point Divide | [10-30–10-31](../13-section-10-instruction-set.pdf#page=30) | 1 |  |
| [**ff0**](ff0.md) | Find First Bit Clear | [10-32](../13-section-10-instruction-set.pdf#page=32) | 1 |  |
| [**ff1**](ff1.md) | Find First Bit Set | [10-33](../13-section-10-instruction-set.pdf#page=33) | 1 |  |
| [**fldcr**](fldcr.md) | Load From Floating-Point Control Register | [10-34](../13-section-10-instruction-set.pdf#page=34) | 1 |  |
| [**flt**](flt.md) | Convert Integer To Floating-Point | [10-35](../13-section-10-instruction-set.pdf#page=35) | 2 |  |
| [**fmul**](fmul.md) | Floating-Point Multiply | [10-36–10-37](../13-section-10-instruction-set.pdf#page=36) | 1 |  |
| [**fsqrt**](fsqrt.md) | Floating-Point Square Root | [10-38](../13-section-10-instruction-set.pdf#page=38) | 1 |  |
| [**fstcr**](fstcr.md) | Store To Floating-Point Control Register | [10-39](../13-section-10-instruction-set.pdf#page=39) | 1 | yes |
| [**fsub**](fsub.md) | Floating-Point Subtract | [10-40–10-41](../13-section-10-instruction-set.pdf#page=40) | 1 | yes |
| [**fxcr**](fxcr.md) | Exchange Floating-Point Control Register | [10-42](../13-section-10-instruction-set.pdf#page=42) | 1 | yes |
| [**illop**](illop.md) | Illegal Operation | [10-43](../13-section-10-instruction-set.pdf#page=43) | 1 | yes |
| [**int**](int.md) | Round Floating-Point To Integer | [10-44](../13-section-10-instruction-set.pdf#page=44) | 1 |  |
| [**jmp**](jmp.md) | Unconditional Jump | [10-45](../13-section-10-instruction-set.pdf#page=45) | 1 |  |
| [**jsr**](jsr.md) | Jump To Subroutine | [10-46](../13-section-10-instruction-set.pdf#page=46) | 1 | yes |
| [**ld**](ld.md) | Load Register From Memory | [10-47–10-49](../13-section-10-instruction-set.pdf#page=47) | 7 | yes |
| [**lda**](lda.md) | Load Address | [10-50–10-51](../13-section-10-instruction-set.pdf#page=50) | 1 | yes |
| [**ldcr**](ldcr.md) | Load From Control Register | [10-52](../13-section-10-instruction-set.pdf#page=52) | 1 | yes |
| [**mak**](mak.md) | Make Bit Field | [10-53–10-54](../13-section-10-instruction-set.pdf#page=53) | 2 | yes |
| [**mask**](mask.md) | Logical Mask Immediate | [10-55](../13-section-10-instruction-set.pdf#page=55) | 1 |  |
| [**mov**](mov.md) | Register-To-Register Move | [10-56–10-57](../13-section-10-instruction-set.pdf#page=56) | 2 | yes |
| [**muls**](muls.md) | Signed Integer Multiply | [10-58](../13-section-10-instruction-set.pdf#page=58) | 1 |  |
| [**mulu**](mulu.md) | Unsigned Integer Multiply | [10-59](../13-section-10-instruction-set.pdf#page=59) | 2 |  |
| [**nint**](nint.md) | Floating-Point Round To Nearest Integer | [10-60](../13-section-10-instruction-set.pdf#page=60) | 1 |  |
| [**or**](or.md) | Logical OR | [10-61](../13-section-10-instruction-set.pdf#page=61) | 2 |  |
| [**padd**](padd.md) | Pixel Add | [10-62](../13-section-10-instruction-set.pdf#page=62) | 1 | yes |
| [**padds**](padds.md) | Pixel Add and Saturate | [10-63](../13-section-10-instruction-set.pdf#page=63) | 1 | yes |
| [**pcmp**](pcmp.md) | Pixel Compare | [10-64](../13-section-10-instruction-set.pdf#page=64) | 1 | yes |
| [**pmul**](pmul.md) | Pixel Multiply | [10-65](../13-section-10-instruction-set.pdf#page=65) | 1 |  |
| [**ppack**](ppack.md) | Pixel Truncate, Insert and Pack | [10-66–10-67](../13-section-10-instruction-set.pdf#page=66) | 1 | yes |
| [**prot**](prot.md) | Pixel Rotate Left | [10-68](../13-section-10-instruction-set.pdf#page=68) | 2 | yes |
| [**psub**](psub.md) | Pixel Subtract | [10-69](../13-section-10-instruction-set.pdf#page=69) | 1 | yes |
| [**psubs**](psubs.md) | Pixel Subtract and Saturate | [10-70](../13-section-10-instruction-set.pdf#page=70) | 1 | yes |
| [**punpk**](punpk.md) | Pixel Unpack | [10-71](../13-section-10-instruction-set.pdf#page=71) | 1 | yes |
| [**rot**](rot.md) | Rotate Register | [10-72](../13-section-10-instruction-set.pdf#page=72) | 2 |  |
| [**rte**](rte.md) | Return From Exception | [10-73](../13-section-10-instruction-set.pdf#page=73) | 1 | yes |
| [**set**](set.md) | Set Bit Field | [10-74–10-75](../13-section-10-instruction-set.pdf#page=74) | 2 | yes |
| [**st**](st.md) | Store Register To Memory | [10-76–10-78](../13-section-10-instruction-set.pdf#page=76) | 5 | yes |
| [**stcr**](stcr.md) | Store To Control Register | [10-79](../13-section-10-instruction-set.pdf#page=79) | 1 |  |
| [**sub**](sub.md) | Integer Subtract | [10-80–10-81](../13-section-10-instruction-set.pdf#page=80) | 2 | yes |
| [**subu**](subu.md) | Unsigned Integer Subtract | [10-82](../13-section-10-instruction-set.pdf#page=82) | 2 |  |
| [**tb0**](tb0.md) | Trap On Bit Clear | [10-83](../13-section-10-instruction-set.pdf#page=83) | 1 |  |
| [**tb1**](tb1.md) | Trap On Bit Set | [10-84](../13-section-10-instruction-set.pdf#page=84) | 1 |  |
| [**tbnd**](tbnd.md) | Trap On Bounds Check | [10-85](../13-section-10-instruction-set.pdf#page=85) | 2 |  |
| [**tcnd**](tcnd.md) | Conditional Trap | [10-86–10-87](../13-section-10-instruction-set.pdf#page=86) | 1 | yes |
| [**trnc**](trnc.md) | Truncate Floating-Point To Integer | [10-88](../13-section-10-instruction-set.pdf#page=88) | 1 |  |
| [**xcr**](xcr.md) | Exchange Control Register | [10-89](../13-section-10-instruction-set.pdf#page=89) | 1 | yes |
| [**xmem**](xmem.md) | Exchange Register With Memory | [10-90–10-91](../13-section-10-instruction-set.pdf#page=90) | 1 | yes |
| [**xor**](xor.md) | Logical Exclusive OR | [10-92](../13-section-10-instruction-set.pdf#page=92) | 2 | yes |
