#!/usr/bin/env python3
"""MC88200 electrical specifications as CSV and markdown.

Input:  ac-specs.txt (hand transcription, three speed grades), and the DC
        characteristics / maximum ratings / thermal data below (transcribed
        here directly: they are short, and identical in both sources).
Output: ac-electrical-specifications.csv  long form: one row per
                                           specification and speed grade
        dc-electrical-specifications.csv   maximum ratings, thermal, DC
        ELECTRICAL.md                      all of it readable, grades side by side

Sources:
  UM  MC88200 User's Manual, 2nd ed. 1990, Section 8 - 20 and 25 MHz
  DS  MC88K33EC/D, MC88100 and MC88200 Electrical Characteristics - 33 MHz,
      bound into the MC88100 User's Manual (PDF pages 323-327) - 33 MHz
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# table id -> (UM section, title, UM figure, UM printed page, DS page)
TABLES = {
    'clock':       ('8.4', 'AC Electrical Specifications - Clock Input', 'Figure 8-1', '8-3', '5'),
    'pbus':        ('8.5', 'P Bus AC Specifications', 'Figure 8-2', '8-4', '5'),
    'arbitration': ('8.6', 'M Bus AC Specifications: M Bus Arbitration', 'Figure 8-3', '8-6', '6'),
    'master':      ('8.7', 'M Bus AC Specifications: M Bus Master', 'Figure 8-4', '8-8', '6-7'),
    'slave':       ('8.8', 'M Bus AC Specifications: M Bus Slave', 'Figure 8-5', '8-10', '7'),
    'misc':        ('8.9', 'Miscellaneous Signal AC Specifications', 'Figures 8-6 and 8-7', '8-12', '8'),
}
GRADES = ['20', '25', '33']

NOTES = {
    'clock': ['CT = Cycle Time.',
              'NOTE 1: The PLLEN and RST signals must be asserted as specified (phase-locked '
              'operation). Otherwise, correct device operation cannot be guaranteed.'],
    'misc': ['NOTE 1: This specification must be met for the same clock edge for all M88000 '
             'devices operating synchronously. PCE, MCE, and SRAMMODE may ony [sic] transition '
             'during reset.'],
}

# (group, characteristic, symbol, min, max, unit) - UM 8.1-8.3 = DS page 4
DC = [
    ('Maximum Ratings', 'Supply Voltage', 'VCC', '-0.3', '+7.0', 'V'),
    ('Maximum Ratings', 'Input Voltage', 'Vin', '-0.3', '+7.0', 'V'),
    ('Maximum Ratings', 'Operating Temperature Range', 'TA', '0', '70', '°C'),
    ('Maximum Ratings', 'Storage Temperature Range', 'Tstg', '-55', '+150', '°C'),
    ('Thermal Characteristics - PGA Package', 'Thermal Resistance - Ceramic, Junction to Ambient', 'θJA', '', '25', '°C/W'),
    ('Thermal Characteristics - PGA Package', 'Thermal Resistance - Ceramic, Junction to Case (Estimated)', 'θJC', '', '10', '°C/W'),
    ('DC Electrical Characteristics', 'Clock Low Voltage', 'VCL', '-0.3', '0.2 VCC', 'V'),
    ('DC Electrical Characteristics', 'Clock High Voltage', 'VCH', '0.8 VCC', 'VCC +0.3', 'V'),
    ('DC Electrical Characteristics', 'Input Low Voltage (All Inputs Except CLK)', 'VIL', '-0.3', '0.8', 'V'),
    ('DC Electrical Characteristics', 'Input High Voltage (All Inputs Except CLK)', 'VIH', '2.0', 'VCC +0.3', 'V'),
    ('DC Electrical Characteristics', 'Output Low Voltage @ 8 mA IOL', 'VOL', '', '0.5', 'V'),
    ('DC Electrical Characteristics', 'Output High Voltage @ -4 mA IOH', 'VOH', '2.4', '', 'V'),
    ('DC Electrical Characteristics', 'Input Leakage Current', 'Iin', '', '10', 'µA'),
    ('DC Electrical Characteristics', 'High-Impedance Leakage Current', 'ITSI', '', '20', 'µA'),
    ('DC Electrical Characteristics', 'Typical Power Dissipation (TA = 0°C)', 'PD', '', '1.5', 'W'),
    ('DC Electrical Characteristics', 'Input Capacitance (Vin = 0 V, TA = 25°C, f = 1 MHz)', 'Ci', '', '15', 'pF'),
    ('DC Electrical Characteristics', 'Output Capacitance (Vin = 0 V, TA = 25°C, f = 1 MHz)', 'Co', '', '15', 'pF'),
    ('DC Electrical Characteristics', 'Output Load Capacitance, All P Bus Outputs', 'CL', '', '70', 'pF'),
    ('DC Electrical Characteristics', 'Output Load Capacitance, All M Bus Outputs', 'CL', '', '130', 'pF'),
    ('DC Electrical Characteristics', 'AC Output Delay Derating (See Note 1)', 'CLD', '', '1', 'ns/25 pF'),
]
DC_NOTE = ('Conditions: VCC = 5.0 Vdc ±5%; GND = 0 Vdc; TA = 0 to 70°C. NOTE 1: Only applies when '
           'exceeding the specified output load capacitance (CL). Absolute output load capacitance, '
           'per output for correct device operation, must be less than or equal to: 120 pF for P '
           'bus, 180 pF for M bus.')


def load():
    rows = []
    for line in open(os.path.join(HERE, 'ac-specs.txt'), encoding='utf-8'):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        f = [x.strip() for x in line.split('|')]
        assert len(f) == 10, line
        rows.append({'table': f[0], 'spec': f[1], 'characteristic': f[2], 'unit': f[3],
                     'limits': {'20': (f[4], f[5]), '25': (f[6], f[7]), '33': (f[8], f[9])}})
    return rows


def main():
    rows = load()
    with open(os.path.join(HERE, 'ac-electrical-specifications.csv'), 'w', newline='',
              encoding='utf-8') as fh:
        w = csv.writer(fh, lineterminator='\n')
        w.writerow(['section', 'table', 'spec', 'characteristic', 'grade_mhz', 'min', 'max', 'unit',
                    'source'])
        for r in rows:
            sec, title, fig, um, ds = TABLES[r['table']]
            for g in GRADES:
                lo, hi = r['limits'][g]
                src = ('MC88200 UM §%s p. %s' % (sec, um)) if g != '33' else ('MC88K33EC/D p. %s' % ds)
                w.writerow([sec, title, r['spec'], r['characteristic'], g,
                            '' if lo == '-' else lo, '' if hi == '-' else hi, r['unit'], src])
    with open(os.path.join(HERE, 'dc-electrical-specifications.csv'), 'w', newline='',
              encoding='utf-8') as fh:
        w = csv.writer(fh, lineterminator='\n')
        w.writerow(['group', 'characteristic', 'symbol', 'min', 'max', 'unit', 'source'])
        for d in DC:
            w.writerow(list(d) + ['MC88200 UM §8.1-8.3 pp. 8-1-8-2; MC88K33EC/D p. 4 (identical)'])

    md = ['# MC88200 electrical specifications', '',
          'Generated by [`make-spec-csv.py`](make-spec-csv.py) from the transcription in',
          '[`ac-specs.txt`](ac-specs.txt); checked by [`check-spec-csv.py`](check-spec-csv.py).',
          'See [README.md](README.md#the-electrical-specifications).', '',
          '| Grade | Source |', '|---|---|',
          '| 20 MHz, 25 MHz | *MC88200 User\'s Manual*, 2nd ed., Section 8 — '
          '[`11-section-08-electrical-characteristics.pdf`](11-section-08-electrical-characteristics.pdf) |',
          '| 33 MHz | data sheet `MC88K33EC/D`, *MC88100 and MC88200 Electrical Characteristics — '
          '33 MHz*, bound into the MC88100 manual — '
          '[`../MC88100_RISC_Microprocessor_Users_Manual_2ed_1990_Split/17-mc88k33ec-electrical-characteristics-33mhz.pdf`]'
          '(../MC88100_RISC_Microprocessor_Users_Manual_2ed_1990_Split/17-mc88k33ec-electrical-characteristics-33mhz.pdf) |',
          '', 'Signal names are written without their overbars (see the README for the active-low '
          'ones). All times in ns unless stated; "—" means no limit is specified.', '',
          'Machine-readable: [`ac-electrical-specifications.csv`](ac-electrical-specifications.csv) '
          '(long form), [`dc-electrical-specifications.csv`](dc-electrical-specifications.csv).', '']
    md += ['## Maximum ratings, thermal and DC characteristics (§8.1–8.3)', '',
           '| Group | Characteristic | Symbol | Min | Max | Unit |', '|---|---|---|--:|--:|---|']
    for g, c, s, lo, hi, u in DC:
        md.append('| %s | %s | %s | %s | %s | %s |' % (g, c, s, lo or '—', hi or '—', u))
    md += ['', DC_NOTE, '']
    for tid, (sec, title, fig, um, ds) in TABLES.items():
        md += ['## %s %s' % (sec, title), '',
               'Timing diagram: %s (manual page %s); 33 MHz values: data sheet page %s.' % (fig, um, ds), '',
               '| Num | Characteristic | 20 MHz min | 20 MHz max | 25 MHz min | 25 MHz max | 33 MHz min | 33 MHz max | Unit |',
               '|--:|---|--:|--:|--:|--:|--:|--:|---|']
        for r in rows:
            if r['table'] != tid:
                continue
            cells = []
            for g in GRADES:
                for v in r['limits'][g]:
                    cells.append('—' if v == '-' else v)
            md.append('| %s | %s | %s | %s |' % (r['spec'], r['characteristic'], ' | '.join(cells), r['unit']))
        md.append('')
        for n in NOTES.get(tid, []):
            md += [n, '']
    # Section 6.1 operations timing (cycle counts), from operations-timing*.csv
    ops = list(csv.DictReader(open(os.path.join(HERE, 'operations-timing.csv'), encoding='utf-8')))
    terms = list(csv.DictReader(open(os.path.join(HERE, 'operations-timing-terms.csv'), encoding='utf-8')))
    md += ['## §6.1 Operations timing (clock cycles)', '',
           'Not AC specifications but cycle counts for M bus activity and cache flushes, from',
           '[`09-section-06-operations-timing-and-register-descriptions.pdf`]'
           '(09-section-06-operations-timing-and-register-descriptions.pdf); machine-readable in',
           '[`operations-timing.csv`](operations-timing.csv) and',
           '[`operations-timing-terms.csv`](operations-timing-terms.csv).', '']
    for table in dict.fromkeys(o['table'] for o in ops):
        md += ['### Table %s' % table, '', '| Function | Variant | Clock cycles | Notes |', '|---|---|---|---|']
        for o in ops:
            if o['table'] == table:
                md.append('| %s | %s | %s | %s |' % (o['function'], o['variant'] or '', o['clock_cycles'].replace('*', '\\*'), o['notes']))
        md += ['', ' '.join('%s: %s.' % (t['term'], t['definition']) for t in terms if t['table'] == table.split()[0]), '']
    md += ['> Table 6-1 defines SCB (simple copyback) as 7 + memory waits + arbitration delays; Table 6-2',
           '> as 7. And invalidating the whole data cache ("All", 256 clocks) is quicker than a single',
           '> segment (1024): as printed.', '']
    with open(os.path.join(HERE, 'ELECTRICAL.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(md))
    print('%d AC specification rows x %d grades; %d DC/rating rows' % (len(rows), len(GRADES), len(DC)))


if __name__ == '__main__':
    main()
