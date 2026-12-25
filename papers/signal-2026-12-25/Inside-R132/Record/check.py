"""Exact discrete checks plus a floating point finite ring."""
from fractions import Fraction as Q
from itertools import product
from math import pi,sin,cos
from random import Random
if not __debug__: raise RuntimeError('Assertions required')

def cost(f):
    return lambda j:(f(j+1)+f(j-1))*Q(1,2)-f(j)

def bound(g,B,n):
    c=Q(4*n*n-1,2*n*n+1)
    return Q(6,n*n-1)*(max(g/c,-g)-Q(B,n*n))

def check(table,n):
    f=lambda k:table[2*n+k]
    g,r=cost(f),cost(cost(f))
    peak=max(r(k) for k in range(2-2*n,2*n-1))
    B=max(table)-min(table)
    X=range(1-n,n)
    assert sum((n-abs(k))*g(k) for k in X)==Q(f(n)+f(-n),2)-f(0)
    e=max(0,peak)
    D=Q(B,n*n)+Q(e*(n*n-1),6)
    assert -D<=g(0)<=Q(4*n*n-1,2*n*n+1)*D
    lower=bound(g(0),B,n)
    assert lower<=0 or lower<=peak

for n in range(2,129):
    X=range(1-n,n)
    assert 3*sum((n-abs(k))**2 for k in X)==n*(2*n*n+1)
    assert 6*sum(abs(k)*(n-abs(k))**2 for k in X)==n*n*(n*n-1)
    assert 6*sum(k*k*(n-abs(k)) for k in X)==n*n*(n*n-1)
for row in product(range(3),repeat=9):
    check(row,2)
rng=Random(132)
for n in range(2,50):
    for _ in range(15):
        check([rng.randint(-100,100) for k in range(4*n+1)],n)
print('127 weight identities (three each), 19683 ternary orbits and 720 seeded orbits.')
print('Unit span, g=1/10, N=6: forced positive excess',bound(Q(1,10),1,6))

for j in range(-10,11):
    assert cost(cost(lambda k:k**4))(j)==6
    assert cost(cost(lambda k:1+7*k+15*k*k))(j)==0
    for i in range(-5,6):
        energy=lambda x,y:x*x*y*y
        for a,b,target in [(0,1,0),(1,0,0),(1,1,6)]:
            f=lambda k:energy(i+k*a,j+k*b)
            assert cost(cost(f))(0)==target
print('Axis-only fourth-order fake passes both axes. Diagonal excess = 6.')
for M in (4,8,16,32,64,128):
    f=lambda j:(1-cos(2*pi*j/M))/2
    g=cost(f)(0)
    r=max(cost(cost(f))(j) for j in range(M))
    assert abs(g-sin(pi/M)**2)<1e-14 and abs(r-2*g**2)<1e-14
    print('Ring',M,'first',format(g,'.9f'),'largest excess',format(r,'.9f'))
    n=round(2/g**.5)
    assert 0<bound(Q(g),1,n)<=r+1e-14
for u in [Q(1,2),Q(1),Q(2),Q(3,2)]:
    for v in [Q(1,3),Q(1),Q(3),Q(2)]:
        f=lambda j:4+u**j+3*v**j
        x,y=(u+1/u)/2-1,(v+1/v)/2-1
        assert cost(f)(0)==x+3*y
        assert cost(cost(f))(0)==x*x+3*y*y>=cost(f)(0)**2/4
assert cost(cost(lambda j:Q(2)**j))(0)==Q(1,16)
print('16 positive exponential mixtures and exact single-rate excess 1/16.')
