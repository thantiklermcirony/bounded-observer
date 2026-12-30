"""R420. Moment inversion, timing ambiguity and basis-independent cycle tests."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
from math import comb
from random import Random
import numpy as np


def differences(a,b,h):
    q = defaultdict(F)
    for x,y,z in product(h,repeat=3):
        q[a*x+b*y-(a+b)*z] += h[x]*h[y]*h[z]
    return dict(q)


def raw(h,k):
    return sum(p*x**k for x,p in h.items())


def inverse(a,b,ds):
    ans = [F(1),F(0)]
    for n in range(2,len(ds)):
        rest = F(0)
        for j in range(n):
            for k in range(n-j+1):
                l=n-j-k
                if k<n and l<n:
                    rest += comb(n,j)*comb(n-j,k)*ans[j]*ans[k]*ans[l]*a**j*b**k*(-a-b)**l
        ans.append((ds[n]-rest)/(a**n+b**n+(-a-b)**n))
    return ans


def moment_checks():
    rand=Random(420)
    runs=0
    for a,b in [(1,1),(1,3),(5,2)]:
        for n in range(2,9):
            for _ in range(4):
                h={t:rand.randint(1,12) for t in rand.sample(range(-9,15),n)}
                h={t:F(p,sum(h.values())) for t,p in h.items()}
                q=differences(a,b,h)
                d=[raw(q,k) for k in range(2*n+1)]
                mu=inverse(a,b,d)
                assert mu==[sum(p*(x-raw(h,1))**k for x,p in h.items()) for k in range(2*n+1)]
                runs+=1
    print(runs,'weighted reconstructions from centered difference moments')
    for n in range(2,10):
        r=2*n-1
        h=[{t:F(comb(r,t),2**(r-1)) for t in range(j,r+1,2)} for j in [0,1]]
        q=[differences(2,3,t) for t in h]
        assert raw(h[0],1)==raw(h[1],1)
        assert all(raw(q[0],k)==raw(q[1],k) for k in range(r))
        assert raw(q[0],r)!=raw(q[1],r)
    print('Sharp 2m-1 first distinction for m = 2,...,9')


def measured(h,j,x,rates):
    lam,v=np.linalg.eigh(h)
    phi=v.conj().T@j@x
    def state(r):
        return v@(np.exp(-1j*r*lam)*phi)
    p,q,r=map(state,rates)
    prod=np.einsum('i,j,k->ijk',p,q,r)
    B=np.vdot(prod,prod.transpose(1,2,0))
    assert abs(B-np.vdot(p,q)*np.vdot(q,r)*np.vdot(r,p))<1e-10
    return B


def calibrate():
    rng=np.random.default_rng(420)
    def ar(n,m):
        return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
    ts=np.array([0.,1.,-1.,2.,-2.,0.5,-0.5])
    ls=np.array([np.prod([(1j-x)/(y-x) for x in ts if x!=y]) for y in ts])
    for k in range(32):
        h=ar(4,4)/2
        h=h+h.conj().T
        j=np.linalg.qr(ar(4,2))[0]
        energy,v=np.linalg.eigh(h)
        m=j.conj().T@h@j
        a,b=rng.uniform(.4,2.,2)
        t2=a*a+b*b+(a+b)**2
        t3=-3*a*b*(a+b)
        for phase in [1,1j]:
            table=[]
            for t in ts:
                x=np.array([1,t*phase])/np.sqrt(1+t*t)
                prob=np.abs(v.conj().T@j@x)**2
                d=a*energy[:,None,None]+b*energy[None,:,None]-(a+b)*energy[None,None,:]
                weights=prob[:,None,None]*prob[None,:,None]*prob[None,None,:]
                table.append([np.sum(weights*d**power) for power in (2,3)])
                f=measured(h,j,x,(1,1+a,1+a+b))
                assert abs(f-np.sum(weights*np.exp(-1j*d)))<1e-10
                assert abs(f-measured(h,j,x,(9,9+a,9+a+b)))<1e-10
                assert abs(f.conjugate()-measured(h,j,x,(1+a+b,1+a,1)))<1e-10
            u,z=np.array(table).T
            A=-(ls@((1+ts**2)**2*u))
            B=ls@((1+ts**2)**3*z)/2
            ratio=-np.sqrt(B*B/A**3)
            assert abs(ratio-t3/t2**1.5)<1e-7
            ww=m[0,0]-m[1,1]+2j*(phase*m[0,1]).real
            assert abs(B/(ratio*A)-ww*np.sqrt(t2))<1e-7
            roots=np.sort(np.roots([1,0,-0.5,-ratio/3]).real)
            assert max(abs(roots-np.sort([a,b,-a-b])/np.sqrt(t2)))<1e-6
    print('64 complex circles. Recovered relative rates and scaled means.')
    print('448 cyclic comparisons. Common drift cancels and reversal conjugates.')


if __name__=='__main__':
    moment_checks()
    calibrate()
