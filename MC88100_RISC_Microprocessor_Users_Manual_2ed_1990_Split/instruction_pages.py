"""The instruction descriptions of MC88100 User's Manual Section 3.4.

(mnemonic, first PDF page, last PDF page, title) as printed in the running header,
which this manual repeats on every page of an entry. Read from the text layer
and corrected by eye against the page images (the text layer gives "bbO", "bend",
"temp", "fit", "Id" for bb0, bcnd, fcmp, flt, ld); split-mc88100um.py verifies
every page of every entry against its header before using it as a bookmark.
"""

FIRST_PAGE_OF_3_1 = 56          # printed folio 3-1, first page of Section 3

INSTRUCTIONS = [
    ('add',    84,  85, 'Integer Add'),
    ('addu',   86,  86, 'Unsigned Integer Add'),
    ('and',    87,  87, 'Logical AND'),
    ('bb0',    88,  88, 'Branch On Bit Clear'),
    ('bb1',    89,  89, 'Branch On Bit Set'),
    ('bcnd',   90,  91, 'Conditional Branch'),
    ('br',     92,  92, 'Unconditional Branch'),
    ('bsr',    93,  93, 'Branch To Subroutine'),
    ('clr',    94,  94, 'Clear Bit Field'),
    ('cmp',    95,  96, 'Integer Compare'),
    ('div',    97,  97, 'Signed Integer Divide'),
    ('divu',   98,  98, 'Unsigned Integer Divide'),
    ('ext',    99, 100, 'Extract Signed Bit Field'),
    ('extu',  101, 102, 'Extract Unsigned Bit Field'),
    ('fadd',  103, 104, 'Floating-Point Add'),
    ('fcmp',  105, 106, 'Floating-Point Compare'),
    ('fdiv',  107, 108, 'Floating-Point Divide'),
    ('ff0',   109, 109, 'Find First Bit Clear'),
    ('ff1',   110, 110, 'Find First Bit Set'),
    ('fldcr', 111, 111, 'Load from Floating-Point Control Register'),
    ('flt',   112, 112, 'Convert Integer to Floating Point'),
    ('fmul',  113, 113, 'Floating-Point Multiply'),
    ('fstcr', 114, 114, 'Store to Floating-Point Control Register'),
    ('fsub',  115, 115, 'Floating-Point Subtract'),
    ('fxcr',  116, 116, 'Exchange Floating-Point Control Register'),
    ('int',   117, 117, 'Round Floating Point to Integer'),
    ('jmp',   118, 118, 'Unconditional Jump'),
    ('jsr',   119, 119, 'Jump to Subroutine'),
    ('ld',    120, 121, 'Load Register from Memory'),
    ('lda',   122, 123, 'Load Address'),
    ('ldcr',  124, 124, 'Load from Control Register'),
    ('mak',   125, 126, 'Make Bit Field'),
    ('mask',  127, 127, 'Logical Mask Immediate'),
    ('mul',   128, 128, 'Integer Multiply'),
    ('nint',  129, 129, 'Floating-Point Round to Nearest Integer'),
    ('or',    130, 130, 'Logical OR'),
    ('rot',   131, 131, 'Rotate Register'),
    ('rte',   132, 132, 'Return from Exception'),
    ('set',   133, 133, 'Set Bit Field'),
    ('st',    134, 135, 'Store Register to Memory'),
    ('stcr',  136, 136, 'Store to Control Register'),
    ('sub',   137, 138, 'Integer Subtract'),
    ('subu',  139, 139, 'Unsigned Integer Subtract'),
    ('tb0',   140, 140, 'Trap On Bit Clear'),
    ('tb1',   141, 141, 'Trap On Bit Set'),
    ('tbnd',  142, 142, 'Trap On Bounds Check'),
    ('tcnd',  143, 144, 'Conditional Trap'),
    ('trnc',  145, 145, 'Truncate Floating-Point to Integer'),
    ('xcr',   146, 146, 'Exchange Control Register'),
    ('xmem',  147, 148, 'Exchange Register with Memory'),
    ('xor',   149, 149, 'Logical Exclusive OR'),
]

INSTRUCTION_PAGES = {m: p for m, p, _, _ in INSTRUCTIONS}
