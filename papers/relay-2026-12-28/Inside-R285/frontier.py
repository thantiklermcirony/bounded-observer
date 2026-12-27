"""Exact minimax price with no reader charge, and the positive-error witness."""
from itertools import product,accumulate
from fractions import Fraction as F
from math import cos,pi,log,ceil,exp
from band import step

def price(d,n):
    # Each legal string has D+1-range starting levels. Subtract the smaller ladder.
    a,b=[1]*(d+1),[1]*d
    for _ in range(n):
        a,b=step(a),step(b)
        yield F(19*(sum(a)-sum(b)),20*4**(_+1))

def threshold(d,eps):
    a,b=[1]*(d+1),[1]*d
    n=1
    q=4
    while True:
        a,b=step(a),step(b)
        if 19*(sum(a)-sum(b))*eps.denominator<=20*q*eps.numerator:return n
        n+=1
        q*=4

def necessary(d,w,eps):
    # A conservative analytic lower threshold. Use floats for display only.
    L=d+2
    def loglam(L):return 2*log(cos(pi/(2*L)))
    h=loglam(L)
    g=2*log(.05**.5+eps**.5)/h # unrestricted, from the overlap
    if 2*w>d:return ceil(g)
    m=L-2*w
    slope=loglam(m)-h
    def ok(t):return (m/L)**.5*exp(slope*t/2) <= .05**.5+(eps*exp(-h*t))**.5
    if eps==0:
        if not w:return None
        return max(ceil(g),ceil(log(.05*L/m)/slope))
    b=ceil(log(eps)/h)
    a=0
    while a<b:
        t=(a+b)//2
        if ok(t):b=t
        else:a=t+1
    return max(ceil(g),a)

def brute():
    seen=0
    for n in range(1,9):
        ways=[0]*(n+1)
        for x in product((-1,0,0,1),repeat=n):
            p=list(accumulate(x,initial=0))
            ways[max(p)-min(p)]+=1
            seen+=1
        for d in range(n+1):
            assert list(price(d,n))[-1]==F(19*sum(ways[:d+1]),20*4**n)
    return seen

if __name__=='__main__':
    print("Range price checked on",brute(),"paired strings.")
    print("D   first horizon for 95% power at widths zero      width-one lower estimates")
    print("   false budget .05    .001   1e-6    1e-12            .001   1e-6  1e-12   zero")
    for d in (0,1,2,4,6,8,10,12,16,24):
        rows=[threshold(d,F(1,b)) for b in (20,1000,10**6,10**12)]
        low=[necessary(d,1,e) for e in (.001,.000001,1.e-12,0)]
        assert all(x<=y for x,y in zip(low,rows[1:]))
        print("%2d"%d," ".join("%7d"%v for v in rows),"   "," ".join("%6d"%v for v in low))
