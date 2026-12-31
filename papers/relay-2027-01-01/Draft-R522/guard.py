"""Exact twist filter, conservative fit margin and finite-group controls.
Standard library. Quadratic radical comparisons use integer arithmetic.
"""
from itertools import product
from math import sqrt, pi, cos
from cmath import exp
from fractions import Fraction as F

# Each triple denotes (a+b sqrt(2)+c sqrt(5))/4. Its squared
# components live in the basis 1,sqrt(2),sqrt(5),sqrt(10) over Q.
positive = [(4,0,0),(0,2,0),(2,0,0),(1,0,1),(-1,0,1)]
points = [(0,0,0)]+positive+[tuple(-x for x in v) for v in positive]
def square(v):
    a,b,c=v
    return a*a+2*b*b+5*c*c, 2*a*b, 2*a*c, 2*b*c
def sums(rows):
    return tuple(map(sum,zip(*rows)))
allowed=set()
for triple in product(points,repeat=3):
    if sums(triple)==(4,0,0) and sums(map(square,triple))==(16,0,0,0):
        allowed.add(tuple(sorted(triple)))
assert allowed=={((0,0,0),(0,0,0),(4,0,0)),((1,0,-1),(1,0,1),(2,0,0))}
print("Exact tests of three entries:",len(points)**3)
for example in sorted(allowed):
    print("admissible (integer,sqrt(2),sqrt(5)) numerators over 4:",example)
assert 1+F(27,2)*F(-1,8)==F(-11,16)

# For cubic block eigenphase products compare z^k with omega^q.
# z=(-11+3 i sqrt(15))/16, omega=(-1+i sqrt(3))/2
# Re(z^k)=a, Im(z^k)=b sqrt(15). The squared chordal gap is
# 2+a - sign*b*3sqrt(5), sign=+1 for q=1 and -1 for q=2.
def zpower(k):
    a,b=F(1),F(0)
    for _ in range(abs(k)):
        a,b=(-11*a-45*b)/16, (3*a-11*b)/16
    return a,b if k>=0 else -b
def positive_surd(a,b): # a+b sqrt(5)>0
    if b==0:return a>0
    if b>0:return a>=0 or a*a<5*b*b
    return a>0 and a*a>5*b*b
for q in [1,2]:
    diffs=[]
    for k in range(-q,q+1):
        a,b=zpower(k)
        c=-3*b*(3-2*q)
        assert positive_surd(2+a-F(23,100)**2,c)
        gap=sqrt(float(2+a)+float(c)*sqrt(5))
        assert abs(gap-abs(complex(-11,3*sqrt(15))**k/16**k-exp(2j*pi*q/3)))<1e-12
        diffs.append(gap)
    print(f"q={q} minimum determinant gap {min(diffs):.10f} > 23/100")
print("q<=2 operator norm error below 23/400 excludes an inactive block")
print("sufficient 4-level mean return",1-F(1,40)*F(23,100)**2)

# rth symmetric power of the spinor, dimension r+1. Its expected
# squared trace over finite rotation groups is its commutant dimension.
groups={
'T':[(1,0),(3,pi),(8,2*pi/3)],
'O':[(1,0),(9,pi),(8,2*pi/3),(6,pi/2)],
'I':[(1,0),(15,pi),(20,2*pi/3),(12,2*pi/5),(12,4*pi/5)]}
def chi(r,theta):
    return sum(cos((r-2*j)*theta/2) for j in range(r+1))
for group,counts in groups.items():
    size=sum(c for c,_ in counts)
    row=[]
    for r in range(1,7):
        dim=sum(c*chi(r,t)**2 for c,t in counts)/size
        assert abs(dim-round(dim)) < 1e-11
        row.append(round(dim))
    print(group,"symmetric power commutant dimensions",row)
    assert row.index(next(i for i in row if i>1))+1=={'T':3,'O':4,'I':6}[group]
    if group=='I':assert row==[1,1,1,1,1,2]
