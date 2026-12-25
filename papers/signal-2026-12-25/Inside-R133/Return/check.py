"""Independent descriptive replay of Dupre & Ball (2026), session 2.
Only aggregate counts are included. Private observations are never saved.
"""
import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import io
import json
from math import sqrt
from pathlib import Path
from urllib.request import urlopen

HERE = Path(__file__).resolve().parent
SOURCES = {
    'combined_data.csv': ('yb2t4', '741d569259ecf1e02db2598aed637cf1311b398efa5ba4430e51cebb0575966f'),
    'combined_ogt.csv': ('dnt6e', 'c5465e47abf04092c64981646b661ffb3c4886a94435d1dd4e27f11fde128c6f')
}
CELLS = ['E3-1', 'E3-2', 'E3-3', 'E4-1', 'E4-2', 'E4-3']


def rows(name, folder):
    key, digest = SOURCES[name]
    if folder is None:
        with urlopen('https://osf.io/download/' + key + '/', timeout=50) as response:
            raw = response.read(1_000_000)
    else:
        raw = (folder / name).read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError('Unexpected bytes for ' + name)
    return list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))))


def record_key(r):
    return r['Experiment'] + '-' + r['Condition'], r['Subject'], r['SessionNum']


def replay(folder):
    data = rows('combined_data.csv', folder)
    lexical = rows('combined_ogt.csv', folder)
    assert len(data) == 640 and len(lexical) == 1280
    ix = {record_key(r): float(r['OGTacc']) for r in lexical if r['BlockNum'] == '1'}
    lookup = {record_key(r): r for r in data}
    assert len(ix) == len(lookup) == 640 and lookup.keys() == ix.keys()
    assert all(s in ['1','2'] and (c,p,str(3-int(s))) in lookup for c,p,s in ix)
    assert len({(c[:2],p) for c,p,s in ix}) == 320
    result = {}
    groups = defaultdict(Counter)
    acc = defaultdict(list)
    for (cell, person, session), r in lookup.items():
        if session != '2':
            continue
        a,b,c,d = [4*float(r[k]) for k in ('ProbePM','ProbeOGT','ProbeOffTask','meanPMretrieve')]
        assert a+b+c == 4 and all(x in range(5) for x in (a,b,c,d))
        groups[cell][int(a),int(d)] += 1
        acc[cell].append(ix[cell,person,session])
    assert sorted(groups) == CELLS
    for cell in CELLS:
        result[cell] = {
            'counts': [[groups[cell][i,j] for j in range(5)] for i in range(5)],
            'lexical': round(sum(acc[cell])/len(acc[cell]), 8)
        }
    return result


def count(m, cap=4, floor=0):
    return sum(sum(row[floor:]) for row in m[:cap+1])


def interval(x, n):
    z = 1.96
    center = (x+z*z/2)/(n+z*z)
    half = z*sqrt(x*(1-x/n)+z*z/4)/(n+z*z)
    return f'{100*center-100*half:.1f} to {100*center+100*half:.1f}'


def report(sheet):
    print('Published student study | session 2 | exploratory descriptions')
    print('Groups 1 none, 2 told 50%, 3 told 100%. For 2 and 3: E3 shown, E4 absent.')
    print('All percentages use all retained people in that cell or their four responses.')
    print('cell    n   intention%   correct%   ongoing accuracy%  no mention   +0 right   +3 or 4 right  (95% Wilson %)')
    assert sorted(sheet) == CELLS
    for cell, n in zip(CELLS,(55,56,52,53,53,51)):
        m = sheet[cell]['counts']
        assert len(m) == 5 and all(len(r) == 5 for r in m)
        assert all(type(x) is int and x >= 0 for r in m for x in r)
        assert count(m) == n
        pm = sum(i*sum(row) for i,row in enumerate(m))/(4*n)
        got = sum(j*x for row in m for j,x in enumerate(row))/(4*n)
        ok = count(m,0,3)
        print(f"{cell:6s} {n:3d} {100*pm:10.2f} {100*got:11.2f} {100*sheet[cell]['lexical']:15.2f}"
              f" {count(m,0):12d} {m[0][0]:11d} {ok:12d}     ({interval(ok,n)})")
    print('Each row below counts a joint event. Left to right: require >=0,1,2,3,4 correct targets.')
    for cell in CELLS:
        m = sheet[cell]['counts']
        grid = [[count(m,cap,j) for j in range(5)] for cap in range(5)]
        print(cell, 'allowing at most 0,1,2,3,4 intention reports in turn')
        for i,row in enumerate(grid):
            print(' ',i,*[f'{x:3d}' for x in row])
            for j,x in enumerate(row):
                assert x == sum(m[a][b] for a in range(5) for b in range(5) if a<=i and b>=j)
    p, a = (sheet[x]['counts'] for x in ['E3-3','E4-3'])
    assert p[0] == [3,2,4,12,14] and a[0] == [29,2,2,3,1]
    assert all(count(p,i,j)*count(a) > count(a,i,j)*count(p)
               for i in range(5) for j in range(1,5))
    print('All 20 joint thresholds requiring some correct retrieval favor E3 over E4 in group 3.')
    print('These thresholds are correlated. No measure here identifies relief.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    p = argparse.ArgumentParser()
    g = p.add_mutually_exclusive_group()
    g.add_argument('--fetch', action='store_true', help='verify both public OSF files in memory')
    g.add_argument('--local', type=Path, help='folder with the two exact OSF files')
    args = p.parse_args()
    sheet = json.loads((HERE/'aggregate.json').read_text(encoding='utf-8'))
    if args.fetch or args.local is not None:
        assert replay(args.local) == sheet
    report(sheet)
