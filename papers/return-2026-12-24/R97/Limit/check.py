"""Finite model checks. The universal obstruction is a written analytic argument."""
from math import sin, sqrt, pi
from fractions import Fraction as Q
import itertools
from random import Random
import numpy as np
from scipy.linalg import expm

if not __debug__: raise RuntimeError("Assertions required")

def det(powers):
    rows=[[Q(t)**p for p in powers] for t in (1,2,3,5)]
    total=0
    for perm in itertools.permutations(range(4)):
        m=(-1)**sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))
        for i,j in enumerate(perm):
            m*=rows[i][j]
        total+=m
    return total

for n in range(1,45):
    assert (det([0,2,n,n+2])==0)==(n==2)
    assert (det([0,2,n,4])==0)==(n in (2,4))

def cr(v):
    a,b,c,d=v
    return ((d-b)*(c-a))/((d-c)*(b-a))

rng=Random(30457)
xs=[1,4,9,25]
for i in range(48):
    c=Q(1+i,12)
    v=Q(i+1,102)
    u=1-v
    q=[]
    for x in xs:
        y=c*x*Q(7+i,4)**2
        q.append((u*y+v)/(1+y))
    assert cr(q)==cr(list(map(Q,xs)))
    z=rng.uniform(-4,4)
    t=rng.uniform(.1,3)
    a=sqrt(float(c))*z
    H=np.array([[0,a,1],[a,0,0],[1,0,0]])
    for rate in (1,sqrt(2)):
        w=abs(expm(-1j*t*rate*H)[:,0])**2
        p=sin(t*rate*sqrt(1+a*a))**2
        assert abs(sum(w[1:])-p)<2.e-12
        assert abs(w[1]*float(u)+w[2]*float(v)-p*(a*a*float(u)+float(v))/(1+a*a))<2.e-12
print('Powers through 44, 48 exact output ratios and 96 matrix propagations passed.')

def two(v):
    return (sin(pi*v)**2+sin(pi*sqrt(2)*v)**2)/2

for j in range(1,40001):
    v=j/1000
    n,m=round(v),round(sqrt(2)*v)
    low=6*v*v if n==m==0 else 2/(3*(2*sqrt(2)*v+(sqrt(2)+1)/2)**2)
    assert two(v)+1.e-13>=low
print('Two-speed lower bound passed at 40000 positive times.')
m,n=1,0
for j in range(1,9):
    m,n=m+2*n,m+n
    assert abs(2*n*n-m*m)==1
    print(f'  v={n:4d}   mean acceptance {two(n):.8f}')
assert abs(sin(pi*2))<1.e-14 and abs(sin(1.5*pi*2))<1.e-14
print('Rational speed 3/2 has a simultaneous zero at v=2.')
