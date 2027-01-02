"""Threshold crossing by interval arithmetic and dyadic tests on Hermitian pencils."""
from math import isqrt
from fractions import Fraction as F
import numpy as np
from numpy.linalg import eigvalsh

# All interval endpoints are exact rational numbers.
S=10**24
def low(x):
    return F(isqrt(x.numerator*S*S//x.denominator),S)
def high(x):
    return low(x)+F(1,S)
def band(p,sign):
    avg=p*p+194
    rad=4225+16*p*p
    u,v=sorted([sign*2*low(rad),sign*2*high(rad)])
    return low(avg+u),high(avg+v)
def cost(h,x):
    lo,hi=band(4*h-2*x,1)
    a,b=band(x,-1)
    c,d=band(4*h,1)
    return lo+2*a-d,hi+2*b-c
h=F(22)
assert cost(h,h)[1]<0 and cost(h,F(0))[0]>0
a,b=F(0),h
for _ in range(42):
    u=(a+b)/2
    l,r=cost(h,u)
    assert r<0 or l>0
    if l>0:a=u
    else:b=u
assert cost(h,a)[0]>0 and cost(h,b)[1]<0 and b-a<F(1,10**11)
print("Incoming label 88, transfer pair (-s,s), outgoing carrier 88-2s")
print("Rigorous positive and negative margin endpoints",a,b)
print("s approximately %.9f, outgoing carrier approximately %.9f"%(float(a),float(4*h-2*a)))
print("Energy release at s=22 approximately %.9f"%float(-cost(h,h)[1]))

rng=np.random.default_rng(8844)
def rand(n):
    a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return (a+a.conj().T)/2
for n in [2,3,4,7]:
    for _ in range(50):
        A,B=rand(n),rand(n)
        W=np.ptp(eigvalsh(A))
        k=rng.integers(1,n)
        h0=rng.uniform(.01,1)
        for g in [B,-B]:
            top=eigvalsh(g)[-1]
            c=[]
            d=[]
            f=[]
            for j in range(12):
                h=h0*2**j
                v=eigvalsh(A+h*g)
                w=eigvalsh(A-h*g)
                neutral=v[k]-w[k-1]
                r=eigvalsh(A+2*h*g)[-1]
                s=eigvalsh(A+4*h*g)[-1]
                c.append(r-2*h*top)
                d.append(neutral-2*h*top)
                f.append(neutral+r-s)
            c.append(s-4*h*top)
            f,d,c=map(np.array,(f,d,c))
            assert max(abs(f-d+np.diff(c)))<1e-9
            assert max(np.diff(c))<1e-9 and max(np.diff(d))<1e-9
            assert sum(f-d)<=W+1e-9
            assert 12*d[0]+W+1e-9>=sum(f)
            assert sum(np.maximum(-f,0))+12*d[0]+W+1e-9>=0
print("400 directed random pencils, 12 scales each. Dyadic budget, error and monotonicity checks passed.")

# Positive controls with offset, arbitrary masses, rotations and drift.
for _ in range(400):
    z=rng.normal(size=3)
    u=rng.normal(size=3)
    drift=rng.normal()
    ms,mx=sorted(rng.uniform(.2,5,size=2))
    h=rng.uniform(.01,30)
    s=rng.uniform(.001,h) if h>.001 else h
    def e(p,m):
        return np.sqrt((z+p*u)@(z+p*u)+m*m)
    recoil=2*s*drift+e(4*h,mx)-e(4*h-2*s,mx)
    gap=2*s*drift+e(s,ms)+e(-s,ms)
    assert gap>recoil
print("400 translated two-mass controls have strictly positive emission cost.")
