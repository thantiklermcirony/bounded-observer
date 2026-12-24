"""Two independent convex envelope constructions with exact rational knots."""
from fractions import Fraction as F
from itertools import product, combinations
from random import Random
from math import log
def line(x,y,i,k,j):
    return F((x[k]-x[j])*y[i]+(x[j]-x[i])*y[k],x[k]-x[i])
def chord(x,y):
    c=list(y)
    for i,j,k in combinations(range(len(y)),3):c[j]=min(c[j],line(x,y,i,k,j))
    return c
def stack(x,y):
    h=[]
    for k in range(len(y)):
        while len(h)>1 and y[h[-1]]>=line(x,y,h[-2],k,h[-1]):h.pop()
        h.append(k)
    c=list(y)
    for i,k in zip(h,h[1:]):
        for j in range(i+1,k):c[j]=line(x,y,i,k,j)
    return c
def check(x,y):
    c=chord(x,y)
    assert c==stack(x,y)
    e=max(F(a-b,2) for a,b in zip(y,c))
    z=[v+e for v in c]
    assert max(abs(a-b) for a,b in zip(z,y))==e
    assert all(z[j]<=line(x,z,j-1,j+1,j) for j in range(1,len(y)-1))
    return e
for y in product(range(-2,3),repeat=5):check([0,1,2,3,4],y)
rng=Random(107)
for _ in range(256):
    x=sorted(rng.sample(range(80),10))
    y=[rng.randint(-40,40) for _ in x]
    check(x,y)
assert check(range(5),[0,0,0,1,2])==0
assert check(range(3),[0,1,0])==F(1,2)
print('3125 equal-step and 256 irregular cases. Chord and stack envelopes agree.')
print('Centred v=2 minimum log tolerance %.9f, multiplicative factor %.9f'%(log(5)/6,5**(1/6)))
print('PASS')
