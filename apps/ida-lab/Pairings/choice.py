"""Offline sensitivity analysis of fixed, previously aggregated study counts.

Python 3.10+. Run python -B choice.py. Use no participant-level files.
See Analysis.md for attribution, population, definitions and limitations.
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations_with_replacement, product
from math import log, sqrt
from pathlib import Path
import json

GROUPS = {"E3-1":55, "E3-2":56, "E3-3":52, "E4-1":53, "E4-2":53, "E4-3":51}
RUNS = ("E3", "E4")
RULES = [t for t in combinations_with_replacement(range(1,6),5) if t[0] < 5]


def read():
    raw = Path(__file__).with_name("aggregate.json").read_bytes().replace(b"\r\n",b"\n")
    assert sha256(raw).hexdigest()=="1cb4101db82a06b9be2b2d0b5a7e23512e74df518138a7370fc0e3b4e245227f"
    data = json.loads(raw)
    assert data.keys()==GROUPS.keys()
    for k,n in GROUPS.items():
        a = data[k]["counts"]
        assert len(a)==5 and all(len(row)==5 for row in a)
        assert all(type(x) is int and x>=0 for row in a for x in row)
        assert sum(map(sum,a))==n
    return {k:data[k]["counts"] for k in data}


def passes(m,t):
    ans = sum(sum(row[minimum:]) for row,minimum in zip(m,t))
    assert ans == sum(m[i][j] for i,j in product(range(5),repeat=2) if j>=t[i])
    return ans


def contrast(m,run,t):
    a,b = run+"-3",run+"-2"
    return F(passes(m[a],t),GROUPS[a])-F(passes(m[b],t),GROUPS[b])


def show(t):
    return "".join(map(str,t))


def main():
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled")
    m = read()
    assert len(RULES)==125
    assert set(RULES)=={t for t in product(range(1,6),repeat=5)
                        if tuple(sorted(t))==t and min(t)<=4}
    print("Dupre and Ball (2026) | session 2 | exploratory aggregate replay")
    print("E3 reminders shown, E4 absent for instructions 2 (50%) and 3 (100%).")
    print("1 is a separate no-reminder control. Numerators count people.")
    print("cell   n   rule 35555    44455    44445    44444   correct/targets")
    for name,n in GROUPS.items():
        matrix=m[name]
        hits=sum(j*x for row in matrix for j,x in enumerate(row))
        print(name, n, *(f"{passes(matrix,tuple(map(int,t))):8d}"
                          for t in ["35555","44455","44445","44444"]),f"   {hits}/{4*n}")
    print("Contrast 100% minus 50% | percentage points | caps are nested")
    for run in RUNS:
        print(run, "cap rules + tie -   min   max    witnesses")
        for cap in range(5):
            table=[(contrast(m,run,t),t) for t in RULES if cap==4 or t[cap+1]==5]
            assert len(table)==[4,14,34,69,125][cap]
            counts=[sum((x>0)-(x<0)==k for x,_ in table) for k in [1,0,-1]]
            a,lo=min(table)
            b,hi=max(table)
            print(cap,len(table),*counts,f"{100*float(a):+.4f} {100*float(b):+.4f}",
                  show(lo),show(hi))
            if cap==2 and run=="E3":
                assert a==F(1,104) and b==F(79,364)
                assert lo==(4,4,4,5,5)
                assert a-F(1,52)<0 and a-F(1,56)<0
                assert passes(m["E3-3"],lo)>0 and passes(m["E3-2"],lo)<56
        n1,n2=GROUPS[run+"-3"],GROUPS[run+"-2"]
        radius=sqrt(.5*(1/n1+1/n2)*log(2*250/.05))
        assert all(abs(contrast(m,run,t))<radius for t in RULES)
        print("Illustrative familywise radius",f"{100*radius:.3f} pp")
    print("All E3 rules with negative contrast, exact fractions")
    print(" ".join(show(t)+"="+str(contrast(m,"E3",t)) for t in RULES if contrast(m,"E3",t)<0))
    print("One E3 outcome crossing the 44455 boundary can change +1/104 to",
          F(1,104)-F(1,52),"or",F(1,104)-F(1,56))
    print("PASS | descriptions of the archived sample only")


if __name__=="__main__":
    main()
