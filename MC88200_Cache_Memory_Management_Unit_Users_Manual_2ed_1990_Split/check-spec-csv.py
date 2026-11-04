#!/usr/bin/env python3
"""Cross-check the MC88200 AC specifications (ac-specs.txt).

  1. every number from 1 to 76 is either specified or a known gap, and
     the two specifications printed twice (66, 67: P bus and M bus master
     tables) carry the same limits both times;
  2. the clock tables agree with themselves: cycle time = 1/frequency at
     both ends of each grade, and the 33 MHz pulse width (given as numbers)
     against the (CT/2) +/- 1 formula of the slower grades;
  3. grade ordering: going from 20 to 25 to 33 MHz no limit should loosen -
     a maximum should not grow, a setup/hold minimum should not grow; every
     exception is listed;
  4. every limit against the source's own OCR text layer (pdftotext): the
     user's manual for 20/25 MHz, the data sheet for 33 MHz. The values were
     read off the page images; the text layer is an independent second
     reading, so any disagreement is either an OCR error or a slip.
"""
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('m', os.path.join(HERE, 'make-spec-csv.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

GAPS = {6, 60, 63}


def num(v):
    try:
        return float(v)
    except ValueError:
        return None


def main():
    rows = m.load()
    bad = 0
    # 1
    seen = {}
    for r in rows:
        for s in re.findall(r'\d+', r['spec']):
            seen.setdefault(int(s), []).append(r)
    missing = sorted(set(range(1, 77)) - set(seen) - GAPS)
    print('1. specifications 1-76: %d present, gaps %s (known: %s), missing %s'
          % (len(seen), sorted(set(range(1, 77)) - set(seen)), sorted(GAPS), missing))
    bad += len(missing)
    for s, rs in sorted(seen.items()):
        if len(rs) > 1:
            same = all(x['limits'] == rs[0]['limits'] for x in rs)
            print('   spec %d printed %d times (%s): %s' % (
                s, len(rs), ', '.join(x['table'] for x in rs), 'same limits' if same else 'DIFFERENT LIMITS'))
            bad += not same

    # 2
    clock = {r['spec']: r for r in rows if r['table'] == 'clock'}
    freq, cyc, pw = clock[''], clock['1'], clock['2, 3']
    for g in m.GRADES:
        fmin, fmax = map(float, freq['limits'][g])
        cmin, cmax = map(float, cyc['limits'][g])
        ok = abs(1000 / fmax - cmin) < 0.5 and abs(1000 / fmin - cmax) < 0.5
        print('2. %s MHz: %.2f-%.2f MHz <-> cycle %g-%g ns: %s' % (
            g, fmin, fmax, cmin, cmax, 'consistent' if ok else 'INCONSISTENT'))
        bad += not ok
    lo, hi = map(float, pw['limits']['33'])
    cmin, cmax = map(float, cyc['limits']['33'])
    print('   33 MHz pulse width %g-%g ns; the formula (CT/2)-1..(CT/2)+1 over CT = %g-%g gives %g-%g'
          % (lo, hi, cmin, cmax, cmin / 2 - 1, cmax / 2 + 1))

    # 3
    loosen = []
    for r in rows:
        if r['table'] == 'clock':
            continue
        for i in (0, 1):
            vals = [num(r['limits'][g][i]) for g in m.GRADES]
            for a, b, ga, gb in zip(vals, vals[1:], m.GRADES, m.GRADES[1:]):
                if a is None and b is not None:
                    loosen.append((r, ga, gb, 'min max'.split()[i], '-', b))
                elif a is not None and b is not None and b > a:
                    loosen.append((r, ga, gb, 'min max'.split()[i], a, b))
    for r, ga, gb, which, a, b in loosen:
        print('3. spec %s %s: %s MHz %s -> %s MHz %s  (%s)' % (r['spec'], which, ga, a, gb, b,
                                                           r['characteristic']))
    print('3. %d places where a faster grade has a looser or new limit' % len(loosen))

    # 4: the source text layers (pdftotext) against the transcribed limits:
    # the user's manual for 20/25 MHz, the data sheet for 33 MHz
    def text(directory, pages):
        return ''.join(open(os.path.join(directory, '%03d.txt' % p), encoding='utf-8').read()
                       for p in pages).replace('—', '-')
    root = os.path.dirname(HERE)
    sources = [('20/25 MHz, user\'s manual', text(os.path.join(HERE, 'text'), range(252, 262)), ['20', '25'])]
    tdir = os.path.join(root, 'MC88100_RISC_Microprocessor_Users_Manual_2ed_1990_Split', 'text')
    if os.path.isdir(tdir):
        sources.append(('33 MHz, data sheet', text(tdir, range(324, 328)), ['33']))
    for name, src, grades in sources:
        found = agree = 0
        for r in rows:
            if not r['spec'].isdigit():
                continue
            # a specification line starts with its number and ends with its unit
            for mt in re.finditer(r'^\s*%s\s+[A-Za-z(](.*)\bns\s*$' % r['spec'], src, re.M):
                found += 1
                toks = re.findall(r'(?<![\w.])(-|\d+(?:\.\d+)?)(?![\w.])', mt.group(1))
                want = [v for g in grades for v in r['limits'][g]]
                if toks[-len(want):] == want:
                    agree += 1
                else:
                    print('4. %s, spec %s: transcribed %s, text layer reads %s'
                          % (name, r['spec'], want, toks[-len(want):]))
        print('4. %s: %d of %d rows agree with the text layer' % (name, agree, found))
    print('FAIL' if bad else 'OK')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
