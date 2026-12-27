"""Certified upper schedules. No optimality claim for the family of all readers."""
from fractions import Fraction as F
from math import comb,ceil,pi,log
from functools import lru_cache
from band import step

def cover(d,g):
    return [min(i+g,d) for i in range(0,d+1,g+1)]

def tail(d,w,t):
    return F(comb(t-d,w),comb(t+d+w,w)) if t>=d+w else F(0)

def ratio_ok(A,B,S,r):
    return all(B[a]*r.denominator>=r.numerator*A[a] for a in S)

@lru_cache(None)
def plan(d,w,amp=78):
    # First feasible total, within these covers and the displayed lower tests.
    assert 1<=w<=d
    best=None
    for g in range(d+1):
        S=cover(d,g)
        m=d+g
        assert all(any(a-g<=i<=a for a in S) for i in range(d+1))
        A=[1]*(m+1)
        B=[1]*(m+w+1)
        target=F(amp**2*len(S))
        n=0
        while best is None or n+d+w<best[0]:
            if all(B[a]>target.numerator*A[a] for a in S):
                t0=d+w
                t1=(best[0]-1-n if best else t0)
                if best is None:
                    while not ratio_ok(A,B,S,target/tail(d,w,t1)):
                        t1*=2
                if ratio_ok(A,B,S,target/tail(d,w,t1)):
                    while t0<t1:
                        t=(t0+t1)//2
                        if ratio_ok(A,B,S,target/tail(d,w,t)):t1=t
                        else:t0=t+1
                    best=(n+t1,g,n,t1)
            A,B=step(A),step(B)
            n+=1
    return best

def check(d,w,budget):
    T,g,n,t=budget
    S=cover(d,g)
    A=[1]*(d+g+1)
    B=[1]*(d+g+w+1)
    for _ in range(n):
        A,B=step(A),step(B)
    r=min(F(B[a],A[a]) for a in S)*tail(d,w,t)/len(S)
    assert n+t==T and r>=78**2 and 20*4*78<79**2
    return float(r)

if __name__=='__main__':
    print("D  w  total  slack  prefix  clear  likelihood floor")
    for d in (1,2,3,4,6,8,10,12):
        for w in sorted({1,(d+1)//2,d}):
            b=plan(d,w)
            print(d,w,*b,"%.3f"%check(d,w,b))
    print("D^3/w lower and constructive asymptotic coefficients at w=o(D)")
    print("%.8f %.8f"%(log(20)/pi**2,2*(37/36)**3*log(36*78**2)/(pi*pi)))
