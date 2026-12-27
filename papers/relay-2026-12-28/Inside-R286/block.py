"""R286 working calculation. Causal block averages with exact integer checks.
No tables of past input letters.
"""
from fractions import Fraction as F
from itertools import product
from math import comb
import random

def y0(d,w):
    return 4*w*(2*d+w)

def profile(D,w,y,z,initial):
    M=y0(D,w)+D
    assert z<=M
    return [sum(a*F(comb(y,k-j)*comb(M-z+j,j),comb(M+k,k))
                for k,a in enumerate(initial) if k>=j) for j in range(w+1)]

def fill(D,w,ones,zeros):
    # Reverse occupations and use a virtual target k with equal prior.
    M=y0(D,w)+D
    return [sum(F(comb(zeros,s)*comb(M-ones+k-s,k-s),comb(M+k,k)*(w+1))
                for k in range(s,w+1)) for s in range(w+1)]

def middle(d,w,signs,initial,short=False):
    H=4*d*d
    denom=16*d**3*H
    u=[min(i+1,w-i) for i in range(w)]+[0]
    B=A=c=P=G=t=0
    lo=hi=0
    # Only for independent replay. Actual register weights need not be stored.
    direct=[0]*(w+1)
    for y in signs:
        assert y in (-1,1)
        k=H*c-B
        assert abs(k)<=H*d
        A+=c
        c+=y
        t+=1
        lo,hi=min(lo,c),max(hi,c)
        assert hi-lo<=d
        P+=k
        G-=k*y
        if t%H==0:B,A=A,0
        assert P==H*A+(H-t%H)*B
        assert 4*abs(P)<=denom
        assert 4*G>=H*(t-6*d*d)
        if short:
            for i in range(w+1):
                direct[i]+=(-u[i] if y==1 else u[i-1])*k
                assert 2*direct[i]==(u[i-1]-u[i])*P+(u[i-1]+u[i])*G
                assert (2*direct[i]+denom//2)>=0
    out=[a+F((u[i-1]-u[i])*P+(u[i-1]+u[i])*G,2*(w+1)*denom) for i,a in enumerate(initial)]
    assert min(out)>=F(1,2*(w+1))
    if not short:
        assert t*w>=3072*d**3
        assert sum(out)>=12
    return out

def checks():
    seen=0
    for d in (2,3,4):
        for w in range(1,d+1):
            for y in product((-1,1),repeat=9):
                a=[0]
                for b in y:a.append(a[-1]+b)
                if max(a)-min(a)<=d:
                    middle(d,w,y,[F(1,w+1)]*(w+1),True)
                    seen+=1
    print('short bounded middle records',seen)
    rng=random.Random(286)
    for D,w in [(1,1),(2,1),(2,2),(4,4),(6,3)]:
        d=2*D+2
        n=y0(D,w)
        H=4*d*d
        T=H*((768*d+w-1)//w)
        for s in range(-D,D+1):
            R=fill(D,w,n+s,n-s)
            assert min(R)>=F(3,4*(w+1))
        def sample():
            c=0
            for _ in range(T):
                y=1 if c==0 else -1 if c==d else rng.choice((-1,1))
                yield y
                c+=y
        v=middle(d,w,sample(),fill(D,w,n+D,n-D))
        assert profile(D,w,n-D,n+D,v)[0]>=9
        assert F(3,4)**11<F(1,20)
        print('D w contacts per trial and full schedule',D,w,T//2+2*n,11*(T//2+2*n))

if __name__=='__main__': checks()
