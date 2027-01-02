"""Exact return counts and two-grid designs. No matrices are stored."""
from itertools import product
from math import comb
from collections import Counter
if not __debug__:raise RuntimeError('Enable assertions')

def tallies(r):
    for a in product(range(-r,r+1),repeat=4):
        if sum(map(abs,a))+abs(sum(a))<=2*r:
            yield a

def B(r):
    return sum(comb(4,k)**2*comb(r+4-k,4) for k in range(5))

def check(r):
    j=2*r
    a=list(tallies(r))
    assert len(a)==B(r)
    # Aggregating by the annihilator leaves only a two-vector block.
    c=Counter((x[0]%j,*(y%(j+1) for y in x[1:])) for x in a)
    assert sorted(c.values())==[1]*(len(a)-2)+[2]
    assert c[r,0,0,0]==2
    assert len({(x[0]%(2*j),*x[1:]) for x in a})==len(a)
    assert len({(x[0]%j,*x[1:]) for x in tallies(r-1)})==B(r-1)
    assert len({sum(i*v for i,v in zip((1,2,4,7),x)) for x in a})==14*r+1
    return 2*j*(j+1)**3

print("radius, records, resolved rank, aliased rank, one-coordinate rank before wrapping")
for r in (1,2,3,4,5,6,8,10):
    print(r,check(r),B(r),B(r)-1,14*r+1)
print("Both grid designs separate every tally through radius r-1.")
print("At r there is exactly one colliding pair in the aliased design.")
print("Finite energy ordering requires the sign theorem. This script checks the ranks only.")
