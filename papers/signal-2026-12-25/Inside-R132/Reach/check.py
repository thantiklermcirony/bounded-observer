"""Binary decision headroom. Anonymous session counts, no EEG or outcome data.
python -B check.py
python -B check.py 0:86 1:1 7:16 4:1 2:2 6:2 22:1
Keys are bit masks for O1, OZ, O2, AF7, AF8 (weights 1,2,4,8,16).
"""
import ast
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys

LEADS = ["O1","OZ","O2","AF7","AF8"]

def mask(names):
    return sum(1<<LEADS.index(s) for s in names)

def load():
    text=Path(__file__).with_name("audit.txt").read_text(encoding='utf8')
    pairs=ast.literal_eval(text.split("usable set and count ")[1].splitlines()[0])
    counts=Counter({mask(k):v for k,v in pairs})
    assert len(counts)==len(pairs) and sum(counts.values())==109
    for row in text.split("union of usable leads for each menu\n")[1].splitlines()[:31]:
        name, value=row.split()
        assert assess(counts,mask(name.split("+")))[0]==int(value)
    return counts

def assess(counts,menu):
    groups=Counter()
    for available,n in counts.items():
        groups[available & menu]+=n
    groups.pop(0,None)
    s=sum(groups.values())
    return s, s//2, sum(n//2 for n in groups.values())

def tests():
    # Exhaust all binary valued pairs of potential outcomes in one group.
    # A perfect reader chooses whichever action yields the higher outcome.
    cases=0
    for n in range(9):
        best=0
        for rows in product(((0,0),(0,1),(1,0),(1,1)),repeat=n):
            full=sum(max(a,b) for a,b in rows)
            fixed=max(sum(a for a,b in rows),sum(b for a,b in rows))
            best=max(best,full-fixed)
            assert 0<=full-fixed<=n//2
            cases+=1
        assert best==n//2
    # Obstruction when even the availability bit is withheld from the comparator.
    assert assess({0:8,1:2},1)==(2,1,1)
    assert 10-max(8,2)==2
    # Refining the quality-only comparator can only decrease the roster bound.
    for n in range(110):
        for k in range(n+1):
            assert k//2+(n-k)//2<=n//2
    print(cases,"binary outcome tables through eight rows. All group limits attained.")
    for bad in (["-1:2"],["1:-1"],["32:4"],["foo"],["2:2","2:4"],["1:0"]):
        try: parse(bad)
        except ValueError: continue
        raise AssertionError(bad)

def parse(args):
    counts=Counter()
    for pair in args:
        code,n=map(int,pair.split(":"))
        if not 0<=code<32 or n<=0 or code in counts:
            raise ValueError("Use distinct 0..31 masks and positive counts")
        counts[code]=n
    if not counts: raise ValueError("Supply at least one row")
    return counts

def main(args):
    if not __debug__: raise RuntimeError("Assertions required")
    if args:
        counts=parse(args)
    else:
        tests()
        counts=load()
    total=sum(counts.values())
    print("One decision per row. Equal weights. Binary offers. Free measurement.")
    print("Menu | pass | ceiling if pass flag known | if full usable set known | percent with set known")
    tail=[]
    for m in sorted(range(1,32),key=lambda k:(k.bit_count(),k)):
        s,b,c=assess(counts,m)
        tail.append(c)
        names="+".join(v for i,v in enumerate(LEADS) if m&(1<<i))
        print(f"{names} | {s} | {b} | {c} | {float(Q(c*100,total)):.3f}")
    if not args:
        assert max(tail)==10 and assess(counts,31)==(23,11,10)
        assert assess(counts,24)==(1,0,0)
        assert 10*max(tail)<total
    print("Largest set-aware ceiling",max(tail),"of",total)
    print("No effects measured. Hypothetical roster limits only.")
if __name__=="__main__":main(sys.argv[1:])
