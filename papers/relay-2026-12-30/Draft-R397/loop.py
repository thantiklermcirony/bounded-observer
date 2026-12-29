"""R397. A static triangle test. Exact rational positivity; floating point propagation."""
from math import isqrt, factorial, sqrt, pi
from fractions import Fraction as F
from itertools import product
import numpy as np
from blocks import component


def square_root(n):
    return F(isqrt(n*10**60),10**30)


def frequencies(a,b):
    pos = [i*(x+j)/2 for x,i,j in product([a,b],[-1,1],[-1,1])]
    neg = [i*(3+j*a)/2 for i,j in product([-1,1],repeat=2)]
    return pos,neg


def certify():
    # Distinct differences are collected symbolically as integer triples
    # representing (x + y sqrt(3) + z sqrt(19))/2, up to overall sign.
    triples = set()
    for r,i,j,u,v in product([0,1],[-1,1],[-1,1],[-1,1],[-1,1]):
        d = (i*j-3*u,i*(1-r)-u*v,i*r)
        triples.add(max(d,tuple(-x for x in d)))
    assert len(triples)==14
    # Norm here is the sum of absolute polynomial coefficients.
    # Each quadratic has norm <= 4 exactly. Approximate each within
    # 1e-22 using rational arguments and a Taylor bound.
    poly = [F(1)]
    for x,y,z in sorted(triples):
        t = F(7,4)*(x+y*square_root(3)+z*square_root(19))
        assert abs(t)<18 and abs(y)+abs(z)<=3
        # Argument error <6e-30, cosine is 1-Lipschitz.
        val = sum((-1)**i*t**(2*i)/factorial(2*i) for i in range(61))
        assert F(18**121,factorial(121)) < F(1,10**30)
        coef = F(round(-2*val*10**24),10**24)
        q = [F(0)]*(len(poly)+2)
        for k,w in enumerate(poly):
            q[k]+=w
            q[k+1]+=coef*w
            q[k+2]+=w
        poly = q
    margin = min(poly) - 14*F(1,10**22)*5**13
    assert margin>F(3,4) and poly==poly[::-1]
    print("14 quadratic factors, exact rational certificate: every coefficient exceeds 3/4.")
    print("Least coefficient lower bound %.6f, rounded for display"%float(margin))
    return np.array([float(x/sum(poly)) for x in poly])


def simulate():
    weights=certify()
    pos,neg=frequencies(sqrt(3),sqrt(19))
    d=3.5*np.arange(-14,15)
    def walk(values):
        return np.sqrt(weights[:,None])*np.exp(-1j*d[:,None]*np.array(values))
    plus,minus=walk(pos),walk(neg)
    assert np.linalg.norm(plus.conj().T@minus)<1.e-11
    flag=np.linalg.qr(minus)[0]
    flag=flag@flag.conj().T
    assert np.linalg.norm(flag@plus)<1.e-11
    assert np.linalg.norm(flag@minus-minus)<1.e-11
    B=49.
    source=[]
    for sgn,chi in [(1,1),(1,-1),(-1,0)]:
        h,q,l,r,s=component(.5*sgn*(np.ones((3,3))-np.eye(3)),chi)
        v=q[0]+q[1]+2*q[2]
        avg=(v+l[0]+l[1]+2*l[2])/2
        spec=np.linalg.eigvalsh(avg)
        target=pos if sgn==1 else neg
        assert max(min(abs(x-y) for y in target) for x in spec)<1.e-10
        print("Cycle %+d orientation %+d, d=%d, averaged spectrum"%(sgn,chi,len(h)),
              " ".join("%.6f"%x for x in np.unique(spec.round(8))))
        source.append((sgn,h,v))
    print("Periods, T, contact norm, worst-input error (+,+), (+,-), (-,0), analytic cap")
    for n in [10,100,1000,10000,100000,1000000]:
        T=n*pi/sqrt(2)
        bound=min(1.,(2*(4+2*sqrt(2))*B*B/T)**2)
        row=[]
        for sgn,h,v in source:
            eig,U=np.linalg.eigh(T*h[None,...]+d[:,None,None]*v)
            state=(U*np.exp(-1j*eig)[:,None,:])@U.conj().transpose(0,2,1)
            state*=np.sqrt(weights)[:,None,None]
            W=state.reshape(-1,len(h))
            assert np.linalg.norm(W.conj().T@W-np.eye(len(h)))<1.e-10
            wrong=flag if sgn==1 else np.eye(len(d))-flag
            effect=W.conj().T@(wrong@W.reshape(len(d),-1)).reshape(W.shape)
            err=np.linalg.eigvalsh(effect)[-1]
            assert err < bound+1.e-9
            row.append(err)
        print("%7d %.5f %.8f "%(n,T,4*B/T)+" ".join("%.6g"%v for v in row+[bound]))
    print("Triangle decision: ideal 96-interval error %.9f"%(.5*(15/16)**96))
    print("Support of sum with equal weights overlaps at zero.")
    for sign in [1,-1]:
        h,q,l,_,_=component(sign*.5*(np.ones((3,3))-np.eye(3)),int(sign==1))
        assert min(abs(np.linalg.eigvalsh((q+l).sum(axis=0)/2)))<1.e-10


if __name__=="__main__":
    simulate()
