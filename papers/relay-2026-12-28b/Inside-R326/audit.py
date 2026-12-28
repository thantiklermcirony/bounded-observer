"""R326. Arithmetic consistency of the two public figure tables. Python 3.11+."""
import csv, hashlib, itertools
from decimal import Decimal as D, getcontext, ROUND_CEILING, ROUND_FLOOR
from pathlib import Path

getcontext().prec = 64
root = Path(__file__).resolve().parent
half = D("0.0000000005")
pad = D("1e-45")
pairs = list(itertools.combinations(range(5), 2))
k = [1]*5 + [2]*10 + [5]
def source(key, sha):
    p = root / ("Fig4" + key + ".csv")
    assert hashlib.sha256(p.read_bytes()).hexdigest() == sha
    rows = list(csv.reader(p.read_text(encoding='utf8').splitlines()))
    assert len(rows) == 26
    return rows[0], rows[1:]
ha, a = source("ab", "bcdea479ac0ebbd616f840be1ca781423014df21a56803715b084652df822051")
hc, c = source("c", "7e7f6c8e957d380267a230fd1863d8bd74e9d967b12b15b5d106a451e0a58efb")
shots = [int(row[0]) for row in a]
assert shots == [int(row[0]) for row in c]
def interval(x, entropy):
    lo, hi = D(x)-half, D(x)+half
    if not entropy:
        return lo, hi
    assert abs(lo) < 10 and abs(hi) < 10
    return (-hi*D(2).ln()).exp()-pad, (-lo*D(2).ln()).exp()+pad
def rows(kind, j, h):
    assert ha[h] == "purity SIC shadows "+kind+" individual"
    names = [str(i) for i in range(5)]+[str(i)+str(l) for i,l in pairs]
    assert hc[j:j+15] == ["SIC shadows "+kind+" "+name for name in names]
    return [[interval(x, True) for x in y[j:j+15]] + [interval(z[h], False)]
            for y,z in zip(c,a)]
U, L = rows("quadratic",1,4), rows("lin-inv",16,10)
def recover(m, bounds, d):
    lo, hi = bounds
    left = (m*(lo-5**d)/12).to_integral_value(rounding=ROUND_CEILING)
    right = (m*(hi-5**d)/12).to_integral_value(rounding=ROUND_FLOOR)
    assert right <= left
    if left == right:
        return m*5**d + 12*int(left)
def totals(row,m):
    return [recover(m,x,d) for x,d in zip(row,k)]
def congruences(w,m):
    z = [w[5+t]+w[i]+w[j]+m for t,(i,j) in enumerate(pairs)]
    guess = -m + sum(x+m for x in w[:5]) - sum(z)
    return sum(v%72 == 0 for v in z), ((w[-1]-guess)%432 if w[-1] is not None else None)
def check():
    print("Step 1. Common n, distinct individual shots. Compatible cells by subsystem size.")
    ok = [0]*16
    for n,lo,up in zip(shots,L,U):
        for j,((x,y),(a1,b1)) in enumerate(zip(lo,up)):
            ok[j] += int(n*x-(n-1)*b1 <= 5**k[j] <= n*y-(n-1)*a1)
    print(sum(ok[:5]),"/125,",sum(ok[5:15]),"/250,",ok[-1],"/25")
    print("Step 2. Componentwise grid hits. A hit is necessary only.")
    for data,bs in [(U,[1,2,4,5,10,20,25,50,100]),(L,[0])]:
        scores=[]
        for off in range(-200,301,100):
            for b in bs:
                grids = [totals(row,(s+off)*(s+off-b)) for s,row in zip(shots,data) if s+off>b]
                if len(grids)!=25: continue
                marginal = sum(x is not None for w in grids for x in w[:15])
                whole = sum(w[-1] is not None for w in grids)
                scores.append((marginal+whole,marginal,whole,off,b))
        print("Top (all, marginal, whole, offset, block)",sorted(scores,reverse=True)[:4])
        print("Nominal",next(v for v in scores if v[-2:] == (0,bs[0])))
    print("Step 3. Marginally complete schedules and cross-table tests.")
    print("s   U: pairs/10 residue   L: zero offset, +100 offset  (- means unavailable)")
    for s,u,l in zip(shots,U,L):
        def examine(row,n,b):
            m=n*(n-b)
            w=totals(row,m)
            if None in w[:15]: return "-"
            return congruences(w,m)
        print(s,examine(u,s,100),examine(l,s,0),examine(l,s+100,0))

    assert sum(ok)==0
    checks=0
    passing=[]
    eligible=0
    zero=[]
    for s,u,l in zip(shots,U,L):
        quadratic = s*(s-100)
        assert None not in totals(u,quadratic)
        assert totals(l,(s+100)**2)[-1] is not None
        fits=[n for n in (s,s+100) if None not in totals(l,n*n)[:15]]
        assert len(fits)==1
        n=fits[0]
        if n==s:zero.append(s)
        for data,m,label in [(u,quadratic,'U'),(l,n*n,'L')]:
            matched,rem = congruences(totals(data,m),m)
            checks+=matched
            if rem is not None:eligible+=1
            if rem==0:passing.append((label,s))
    print("Linear marginal rows with zero offset",zero)
    print("Local matches",checks,"out of 500. Whole matches",passing,"out of",eligible)
    assert checks==500 and eligible==46 and passing==[('U',8700)]
    assert zero==[300,1100,1500,5500]

if __name__ == "__main__":
    check()
