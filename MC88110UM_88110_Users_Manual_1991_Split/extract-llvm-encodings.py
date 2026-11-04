#!/usr/bin/env python3
"""Extract every M88k instruction encoding from the LLVM M88k backend.

This is an independent second source for the Section 10.2 opcode tables:
check-opcodes.py compares the manual's encodings against these. The output,
llvm-m88k-encodings.csv, is committed so the check runs without LLVM.

It runs `llvm-tblgen --print-records` over the backend's M88k.td and reads
the fully resolved `bits<32> Inst` of every record. The backend's tree is
newer than the installed llvm-tblgen, so two adaptations are made in a
temporary copy of M88k.td: the installed LLVM's Target.td is used, with the
tree's IntrinsicsM88k.td included explicitly; and M88kCombine.td, which
needs GlobalISel combiner rules the installed version lacks and carries no
encodings, is left out.

Usage: extract-llvm-encodings.py [path/to/llvm-m88k] [llvm-tblgen]
Defaults: ../../llvm-m88k (a sibling of this repository), llvm-tblgen.
"""
import csv
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TREE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', 'llvm-m88k')
TBLGEN = sys.argv[2] if len(sys.argv) > 2 else 'llvm-tblgen'
LLVM = os.path.join(os.path.abspath(TREE), 'llvm')
TARGET = os.path.join(LLVM, 'lib', 'Target', 'M88k')


def system_include():
    out = subprocess.run([TBLGEN, '--version'], capture_output=True, text=True).stdout
    m = re.search(r'version (\d+)', out)
    path = '/usr/lib/llvm-%s/include' % m.group(1)
    if not os.path.exists(os.path.join(path, 'llvm', 'Target', 'Target.td')):
        sys.exit('cannot find Target.td for %s under %s' % (TBLGEN, path))
    return path


def records():
    src = open(os.path.join(TARGET, 'M88k.td')).read()
    src = src.replace('include "llvm/Target/Target.td"',
                      'include "llvm/Target/Target.td"\ninclude "%s"'
                      % os.path.join(LLVM, 'include', 'llvm', 'IR', 'IntrinsicsM88k.td'))
    src = re.sub(r'^include "M88kCombine.td"\n', '', src, flags=re.M)
    with tempfile.TemporaryDirectory() as tmp:
        shim = os.path.join(tmp, 'M88k.td')
        open(shim, 'w').write(src)
        return subprocess.run([TBLGEN, '--print-records', '-I', system_include(),
                               '-I', TARGET, shim], check=True,
                              capture_output=True, text=True).stdout


def main():
    text = records()
    rows = []
    for m in re.finditer(r'^def (\w+) \{\t// ([^\n]*)\n(.*?)^\}', text, re.M | re.S):
        name, classes, body = m.groups()
        if 'InstM88k' not in classes.split():
            continue
        inst = re.search(r'bits<32> Inst = \{ (.*?) \};', body)
        if not inst:
            continue
        if re.search(r'bit isPseudo = 1;', body) or re.search(r'bit isCodeGenOnly = 1;', body):
            continue
        bits = [b.strip() for b in inst.group(1).split(',')]
        assert len(bits) == 32, name
        pattern = ''.join(b if b in '01' else '.' for b in bits)
        if pattern == '.' * 32:
            continue
        asm = re.search(r'string AsmString = "(.*?)";', body).group(1)
        preds = re.search(r'list<Predicate> Predicates = \[(.*?)\];', body).group(1)
        mask = int(''.join('0' if c == '.' else '1' for c in pattern), 2)
        match = int(pattern.replace('.', '0'), 2)
        rows.append({'record': name, 'asm': asm, 'mnemonic': asm.split()[0] if asm else '',
                     'predicates': preds, 'pattern': pattern,
                     'mask': '0x%08X' % mask, 'match': '0x%08X' % match})
    rows.sort(key=lambda r: (int(r['match'], 16), r['record']))
    rev = subprocess.run(['git', '-C', TREE, 'log', '-1', '--format=%H'],
                         capture_output=True, text=True).stdout.strip()
    out = os.path.join(HERE, 'llvm-m88k-encodings.csv')
    with open(out, 'w', newline='', encoding='utf-8') as f:
        f.write('# llvm-m88k %s, extracted by extract-llvm-encodings.py\n' % (rev or 'unknown'))
        w = csv.DictWriter(f, list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    print('%d encoded instruction records from llvm-m88k %s' % (len(rows), rev[:12]))


if __name__ == '__main__':
    main()
