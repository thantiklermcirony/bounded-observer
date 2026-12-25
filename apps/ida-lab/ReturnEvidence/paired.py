"""Paired descriptive audit of Chen et al., Scientific Reports, Experiment 2.

Usage: python -B paired.py "experimental data.xlsx"  (Python 3.10+, openpyxl 3.1.5)
Authors' workbook https://osf.io/download/xb2qn/ from https://osf.io/vfwcq/
Protocol and Table 2 https://doi.org/10.1038/s41598-025-09358-4

The workbook has 25 matched Experiment 2 rows with six interruption
conditions, plus a no-interruption reference. It supplies no matched
Experiment 1 ratings for the continuous cue. No individual records are printed.
"""
import hashlib
from io import BytesIO
from pathlib import Path
from statistics import mean, stdev
import argparse
import math
import openpyxl

SHA256 = 'bf568d758faf47ecdde4fde3b9c609fb0c86d3b76997ff4703355140b178100e'
LABELS = ('No Cue', 'Assistant cue', 'Retrieval cue')
NAMES = ('none', 'next', 'last')


def require(condition):
    if not condition:
        raise ValueError('Source, schema, or numeric check failed')


def read_rows(sheet):
    header, labels, *rows = sheet.values
    require(header[2] == 'Non-fatigue' and header[6] == 'Fatigue')
    require(labels[3:9] == LABELS * 2 and len(rows) == 25)
    keys = [r[1] for r in rows]
    require(None not in keys and len(set(keys)) == 25)
    values = [r[3:9] for r in rows]
    require(all(len(r) == 6 and all(type(x) in (int, float) and math.isfinite(x)
                                   for x in r) for r in values))
    return keys, values


def rm_f(rows):
    # One-factor repeated-measures F. Applying it to fatigue minus
    # non-fatigue scores by cue is the uncorrected 2 by 3 interaction.
    n = len(rows)
    avg = list(map(mean, zip(*rows)))
    grand = mean(avg)
    ss_factor = n * sum((x - grand) ** 2 for x in avg)
    ss_error = sum((x - mean(r) - m + grand) ** 2
                   for r in rows for x, m in zip(r, avg))
    require(n == 25 and len(avg) == 3 and ss_error > 0)
    return ss_factor * (n - 1) / ss_error


def interaction(rows):
    # Independent check using the whole 2 by 3 table, projecting out
    # row and column main effects in each participant's table.
    def residual(r, k):
        return (r[k] - mean(r[(k//3)*3:(k//3)*3+3])
                - mean(r[k%3::3]) + mean(r))
    a = [[residual(r, k) for k in range(6)] for r in rows]
    q = list(map(mean, zip(*a)))
    factor = len(rows) * sum(x*x for x in q)
    error = sum((x-y)**2 for r in a for x, y in zip(r, q))
    f = factor * (len(rows)-1) / error
    require(abs(f - rm_f([[r[k+3]-r[k] for k in range(3)] for r in rows])) < 1e-9)
    return f


def inspect(book):
    keys, load = read_rows(book['NASA'])
    k2, awareness = read_rows(book['SART'])
    require(keys == k2)
    print('Experiment 2. NASA and SART D3:I27, 25 matched participants.')
    print('Reported workload (NASA-TLX) and situation awareness (SART).')
    print('Cue        NASA mean   SD     SART mean    SD')
    for j, (x, y) in enumerate(zip(zip(*load), zip(*awareness))):
        if j % 3 == 0:
            print('Non-fatigue' if j == 0 else 'Fatigue')
        print(f'{NAMES[j % 3]:<10} {mean(x):8.2f} {stdev(x):6.2f}   {mean(y):8.2f} {stdev(y):6.2f}')
    print('Each comparison uses the same 25 people. Deltas are next minus comparator.')
    print('The final triplet partitions the lower-workload group by change in SART.')
    for start, state in [(0, 'Non-fatigue'), (3, 'Fatigue')]:
        for other in [0, 2]:
            i, j = start + 1, start + other
            dx = [r[i] - r[j] for r in load]
            dy = [r[i] - r[j] for r in awareness]
            better = [y for x, y in zip(dx, dy) if x < 0]
            counts = [sum(y > 0 for y in better), better.count(0), sum(y < 0 for y in better)]
            require(sum(counts) == len(better))
            print(f'{state}, next vs {NAMES[other]}')
            print(f'  NASA delta {mean(dx):+.2f}, paired SD {stdev(dx):.2f}, lower/tie/higher '
                  f'{len(better)}/{dx.count(0)}/{sum(x > 0 for x in dx)}')
            print(f'  SART delta {mean(dy):+.2f}, paired SD {stdev(dy):.2f}, '
                  f'SART higher/tie/lower among lower NASA {counts[0]}/{counts[1]}/{counts[2]}')
    print('NASA uncorrected repeated-measures F(2,48)')
    for name, rows in [('cue in non-fatigue', [r[:3] for r in load]),
                       ('cue in fatigue', [r[3:] for r in load]),
                       ('cue by fatigue', [[r[k+3] - r[k] for k in range(3)] for r in load])]:
        f = rm_f(rows)
        # Upper tail for F(2,48). Model-based, assumes sphericity.
        print(f'  {name:<20} {f:.5f}  nominal p={(1 + f/24)**-24:.7g}')
    print(f'Full 2 by 3 check, F(2,48) interaction, NASA {interaction(load):.5f}, '
          f'SART {interaction(awareness):.5f}')
    print('Published NASA interaction 20.97 matches the fatigue-only calculation here.')
    h1, h2, h3, *rows = book['EEG'].values
    require(h3[0] == 'Alpha' and h3[2:20:3] == ('Before interruption',) * 6)
    eeg_keys = {r[1] for r in rows}
    require(len(rows) == len(eeg_keys) == 23 and None not in eeg_keys)
    print('EEG alpha, 23 rows. Exact participant-label matches to NASA and SART',
          len(eeg_keys.intersection(keys)))
    print('Pre-interruption EEG is grouped by condition. No prospective choice rule tested.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Read the published workbook without editing it.')
    parser.add_argument('workbook', type=Path)
    data = parser.parse_args().workbook.read_bytes()
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError('Workbook differs from the checked OSF version')
    book = openpyxl.load_workbook(BytesIO(data), read_only=True, data_only=False, keep_links=False)
    try:
        inspect(book)
    finally:
        book.close()
