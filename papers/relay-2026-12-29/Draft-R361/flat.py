"""Exact enclosures for two triangular tori. Standard library only.
Angles are multiples of pi/n for n in (4, 6, 8, 12), including twists.
All interval endpoints have denominator 10**18.
"""
from math import isqrt
from fractions import Fraction as F
from functools import lru_cache
from itertools import product

S = 10**18


class I:
    def __init__(self, a, b=None):
        if b is not None:
            self.a,self.b = a,b
        else:
            x = F(a)*S
            self.a, self.b = x//1, -((-x)//1)
        assert self.a <= self.b

    def __add__(self, other):
        y = box(other)
        return I(self.a+y.a,self.b+y.b)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.b,-self.a)

    def __sub__(self, other):
        return self + (-box(other))

    def __rsub__(self, other):
        return box(other) + (-self)

    def __mul__(self, other):
        y = box(other)
        p = [x*z for x in (self.a,self.b) for z in (y.a,y.b)]
        return I(min(p)//S, -((-max(p))//S))

    __rmul__ = __mul__

    def root(self):
        # Only used for provably nonnegative quantities.
        assert self.b >= 0
        lo = isqrt(max(0, self.a)*S)
        hi = isqrt(self.b*S)
        return I(lo, hi + (hi*hi < self.b*S))

    def square(self):
        if self.a <= 0 <= self.b:
            return I(0, self.b) * I(0,self.b) if self.b>=-self.a else I(0,-self.a)*I(0,-self.a)
        return self*self

    def decimal(self, n=8):
        unit = 10**(18-n)
        a,b = self.a//unit,-((-self.b)//unit)
        def fmt(x):
            return ("-" if x<0 else "")+str(abs(x)//10**n)+"."+str(abs(x)%10**n).zfill(n)
        return "["+fmt(a)+", "+fmt(b)+"]"


def box(x):
    return x if isinstance(x,I) else I(x)


@lru_cache(None)
def cosine(k,n):
    # First angle by half-angle; the rest by recurrence.
    k %= 2*n
    k = min(k, 2*n-k)
    if k == 0:
        return I(1)
    if k == 1:
        if n == 2:
            return I(0)
        if n == 3:
            return I(F(1,2))
        assert n in (4,6,8,12)
        return ((1+cosine(1,n//2))*F(1,2)).root()
    return 2*cosine(1,n)*cosine(k-1,n)-cosine(k-2,n)


def phase(k,n):
    assert n%2==0
    return cosine(k,n), cosine(n//2-k,n)


def mode(i,m,j,n):
    a,x = phase(i,m)
    b,y = phase(j,n)
    z = y*a-x*b
    lam = 6-2*(a+b+a*b+x*y)
    mag2 = x.square()+y.square()+z.square()+x*y-x*z+y*z
    return lam,mag2


@lru_cache(None)
def bands(m,n,tx,ty):
    return [mode(2*i+tx,m,2*j+ty,n) for i in range(m) for j in range(n)]


@lru_cache(None)
def light(m,n):
    return sum(8*t.root()+6*(F(71,10)*(6+2*t.root())).root()
               for t,_ in bands(m,n,0,0))


def energy(m,n,tx,ty,r):
    return light(m,n)-45*F(102,125)*sum(
        (F(r*r,4)*t.square()+h).root() for t,h in bands(m,n,tx,ty))

if __name__ == "__main__":
    hol = list(product((0,1), repeat=2))
    print("Difference in total energy. A = 4 x 12, B = 6 x 8. A minus B.")
    for r in [F(1,2), F(7,10), F(1), F(7,5)]:
        L = [energy(4,12,*pair,r) for pair in hol]
        R = [energy(6,8,*pair,r) for pair in hol]
        gaps = [x-y for x in L for y in R]
        for g in gaps:
            assert g.a*g.b > 0
        print("r =", str(r), "periodic", gaps[0].decimal())
        print("  same twists", *[(x-y).decimal(5) for x,y in zip(L,R)][1:])
        print("  all 16 cross-pairs, |gap| exceeds", min(min(abs(g.a),abs(g.b)) for g in gaps)*10**5//S/10**5)
    print("64 interval comparisons exclude zero")
    for m,n in [(4,12),(6,8)]:
        a = sum((6-t).square().square() for t,_ in bands(m,n,0,0))*F(1,m*n)
        print("Four-step returns",m,n,a.decimal(3))
