"""Standalone exact certificate check. Run with python check_alignment.py [data_dir].
No solver, third-party dependency or imports from the generating program."""
import csv, json, sys
from bisect import bisect_right
from fractions import Fraction as Q
from itertools import accumulate, combinations
from pathlib import Path

def check(ok, context):
    if not ok:
        raise ValueError(context)

def rise(values):
    # Twice the error required in raw units for a nonincreasing fit.
    return max(y - lo for y, lo in zip(values, accumulate(values, min)))

def pair_fit(x, w):
    # a[t] - b[s] > w forces shift(a)-shift(b) < s-t. Find first
    # qualifying s by searching a nondecreasing array of negated prefix mins.
    neg = [list(accumulate((-v for v in a), max)) for a in x]
    def bound(i, j):
        r = len(x[i])
        return min((s-t for t,v in enumerate(x[i])
                    if (s := bisect_right(neg[j], w-v)) < r), default=r)
    return all(bound(i,j)+bound(j,i)>0 for i,j in combinations(range(len(x)),2))

def verify(d):
    def table(file):
        with (d/file).open(newline='') as f:
            return list(csv.DictReader(f))
    raw = table('currents.csv')
    cert = json.loads((d/'certificates.json').read_text())
    scores = table('scores.csv')
    keys = {f'{i}/{p}/{m}' for i in range(1,10) for p in range(5) for m in (5,10,30)}
    check(set(cert)==keys and len(scores)==len(keys), 'scope')
    for row in scores:
        cell,p,m = [int(row[c]) for c in ('cell','protocol','first_ms')]
        key = f'{cell}/{p}/{m}'
        keys.remove(key)
        x = [[int(b[f'y{t}']) for t in range(m,200,5)] for b in raw
             if int(b['cell'])==cell and (not p or int(b['protocol'])==p)]
        n,r = len(x),len(x[0])
        check(n==int(row['n'])==([41,9,9,7,16] if cell in (7,8) else [35,6,6,7,16])[p], (key,'count'))
        mono,pair,joint = [2000*Q(row[c+'_pA']) for c in ('mono','pair','joint')]
        check(all(v.denominator==1 for v in (mono,pair,joint)), (key,'units'))
        mono,pair,joint = map(int,(mono,pair,joint))
        check(max(map(rise,x))==mono<=pair<=joint, (key,'mono'))
        check(pair_fit(x,pair) and (pair==mono or not pair_fit(x,pair-1)), (key,'pair'))
        # Lower certificate excludes every real error below joint/2000.
        edges = cert[key]['lower']
        check(len(edges)==int(row['cycle']) and bool(edges)==(joint>0), (key,'cycle'))
        for l,(i,j,t,s,gap) in enumerate(edges):
            check(0<=i<n and 0<=j<n and 0<=t<r and 0<=s<r and
                  edges[l-1][1]==i and x[i][t]-x[j][s]==gap>=joint, (key,'edge'))
        check(sum(s-t for i,j,t,s,gap in edges)<=0, (key,'lags'))
        # Upper certificate. Sorting amplitudes ascending at tied times includes
        # the full within-tie range, ensuring one common fitted value per time.
        a = cert[key]['upper']
        h,z = a['ticks_per_bin'],a['shift_ticks']
        check(h==n+1 and len(z)==n and all(type(v) is int for v in [h,*z]),(key,'shifts'))
        ordered = sorted((z[i]+h*t,v) for i,b in enumerate(x) for t,v in enumerate(b))
        check(rise([v for _,v in ordered])==joint, (key,'joint'))
        span = max(map(max,x))-min(map(min,x))
        check(1000*Q(row['span_pA'])==span and 2000*Q(row['excess_pA'])==joint-mono and
              2000*Q(row['penalty_pA'])==joint-pair and
              abs(Q(row['relative'])-Q(50*joint,span))<Q(1,10**10), (key,'summary'))
    check(not keys,'missing')
    print(f'Verified {len(scores)} monotonicity, pair and joint scores with matching certificates.')

if __name__=='__main__':
    verify(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent)
