"""Rational audit of the b = 1/2, rank <= 4 exclusion. No measured data."""
from fractions import Fraction as F
from math import isqrt

nodes = [F(k, 100) for k in (10,12,18,28,44,63,85,103,127,167,230,330,444,500)]
powers = sorted({3*j-k for j in range(5) for k in range(5-j)})
print("Laurent powers", *powers)
print("100 times u", *(u*100 for u in nodes))
n = len(nodes)
assert n == len(powers) == 14
# Each row requests reproduction at i on one monomial.
def target(j):
    return ((1,0),(0,1),(-1,0),(0,-1))[j%4]
a = [[u**j for u in nodes]+list(target(j)) for j in powers]
for i in range(n):
    assert a[i][i]
    a[i] = [x/a[i][i] for x in a[i]]
    for k in range(n):
        if i != k:
            a[k] = [v-a[k][i]*w for v,w in zip(a[k],a[i])]
for j in powers:
    for h in (0,1):
        assert sum(u**j*r[n+h] for u,r in zip(nodes,a)) == target(j)[h]

def upper(x):
    assert x >= 0
    scale = 10**16
    y = F(1+isqrt(x.numerator*scale**2//x.denominator),scale)
    assert y**2 >= x
    return y

cost = F(0)
for u,r in zip(nodes,a):
    E = (u**3+1/u)/2
    p = E-u**3
    C = upper(1+E**2)+abs(p)
    cost += upper(r[n]**2+r[n+1]**2)*C**3
assert cost < 510000
assert F(1,510000) > F(196,10**8)
print("All 28 moment identities exact")
print("Integer upper bound on weighted sum",510000)
print("At least one normalized energy distance exceeds 0.00000196")

# One can hit all 14 samples if the rank budget is lifted.
# A diagonal pencil with slopes given by the tangents has one hit per branch.
lines = []
for u in nodes:
    E = (u**3+1/u)/2
    p = E-u**3
    v = (1-3*u**4)/(1+3*u**4)
    assert abs(v)<1
    lines.append((E-p*v,v))
for u in nodes:
    E = (u**3+1/u)/2
    p = E-u**3
    vals = [c+p*v for c,v in lines]
    assert max(vals) == E and vals.count(E) == 1
print("Rank 14 diagonal pencil hits all nodes as its largest eigenvalue")
