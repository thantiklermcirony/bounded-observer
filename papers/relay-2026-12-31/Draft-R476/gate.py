"""Exact phase checks for the three parallel bonds. Standard library only.
Time choices were found numerically. Certification uses integer intervals.
"""
from fractions import Fraction as F
from math import isqrt

U=1<<192

def mul(a,b):
    w=[x*y for x in a for y in b]
    return min(w)//U, -(-max(w)//U)


def double(a,b,e):
    p,q=mul(a,b)
    return 2*p-e,2*q-e


def trace(j,t):
    x=U*(4+j)//8
    a,b=(U,U),(x,x)
    for d in bin(t)[2:]:
        both=double(a,b,x)
        if d=='0':
            a,b=double(a,a,U),both
        else:
            a,b=both,double(b,b,U)
    assert a[0]<=a[1] and a[1]-a[0]<1<<82
    return a


def floor_print(q,scale=10**9):
    a=q*scale
    return a.numerator//a.denominator


def certify(t):
    low=U
    for j,sign in enumerate([-1,1,1,-1]):
        a,b=trace(j,t)
        low=min(low,a if sign>0 else -b)
    # State norm distance per use, rounded outwards to 1e-9.
    r=F(2*(U-low),U)
    z=isqrt(r.numerator*10**18//r.denominator)+1
    delta=F(z,10**9)
    assert delta**2>r
    print("ticks",t,"per-use distance at most",z,"/ 10^9")
    for s,bound in [(1,99877666),(-1,99801183)]:
        e=F(10**8-bound,10**8)
        h=F(isqrt(e.numerator*10**18//e.denominator)+1,10**9)
        assert h*h>e and h+4*delta<1
        p=1-(h+4*delta)**2
        print(" sign %+d: probability above %d / 10^9"%(s,floor_print(p)))
    return p


if __name__=="__main__":
    for j in range(4):
        x=F(4+j,8)
        a,b=1,x
        for t in range(128):
            l,h=trace(j,t)
            assert l<=U*a<=h
            a,b=b,2*x*b-a
    for t in (36261,5154063,293763837,1170717591,4488951669):
        p=certify(t)
    assert p>F(9974,10000)
    # Ideal signed permutations in the travelling eigenbasis.
    for a in (-1,1):
        for b in (-1,1):
            for c in (-1,1):
                for x in (-1,1):
                    j=(3-x*(a+b+c))//2
                    assert [-1,1,1,-1][j]==(1 if a!=b else -a*c)
    print("512 exact short-time comparisons and all 16 spectral signs passed.")
