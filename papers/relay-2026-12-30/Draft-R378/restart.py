"""Regenerative gaps between five blocks. Exact arithmetic only."""
from fractions import Fraction as F
from itertools import product
from cross import exact

def bound(gaps,z=F(1,2)):
    x=F(1,2)
    for n in gaps:
        x*=(1+z**n)/2
    return x

def reference(gaps):
    # Uniform initial orientation and phase. In a gap tick either keep
    # the current sign, or refresh to a fresh fair direction.
    p,m=F(1,2),F(1,2)
    for n in gaps:
        m=F(0)  # previous vote has to be positive
        for _ in range(n):
            p,m=(3*p+m)/4,(p+3*m)/4
    return p

assert __debug__
seen=0
for total in range(14):
    best=F(1)
    minimizers=[]
    for i in range(total+1):
        for j in range(total+1-i):
            for k in range(total+1-i-j):
                gaps=(i,j,k,total-i-j-k)
                seen+=1
                cost=bound(gaps)
                assert cost==reference(gaps)
                if cost<best:
                    best,minimizers=cost,[gaps]
                elif cost==best:
                    minimizers.append(gaps)
    assert all(max(g)-min(g)<=1 for g in minimizers)
    assert (best<=F(1,20))==(total>=13)
    if total>=12:
        print(total,minimizers[0],best,float(best),"minimizers",len(minimizers))
assert seen==2380
print("Schedules checked:",seen)
q=exact(26)
assert (1-q**5)<F(1,20)
print("Alternative miss when fresh internal steps start at any site: %.12f"%float(1-q**5))
assert F(1,2)*(1+F(1,2)**3)**4/16>F(1,20)
print("For identical gaps four ticks each:",bound([4]*4))
for z in [F(1,4),F(1,2),F(9,10)]:
    for a,b in product(range(10),repeat=2):
        if a>=b+2:
            assert bound((a,b),z)>bound((a-1,b+1),z)
print("Three clock ratios: all balancing checks passed.")
