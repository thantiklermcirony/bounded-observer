"""Exact checks for the finite Bell-pair construction. Python standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import isqrt

settings = list(product((0, 1), repeat=3))  # L = 0, S = 1
orders = list(permutations(range(3)))
bits = list(product((0,1), repeat=2))


def scores(x, a, b):
    return ((8,0,2,6)[2*x[0]+a], (9,1,3,7)[2*x[1]+b], 4)


def check_game():
    for x in settings:
        if sum(x) in (0,3):
            continue
        site = x.index(1 if sum(x)==1 else 0)
        for a,b in bits:
            r = scores(x,a,b)
            assert len(set(r)) == 3
            middle = min(r) < r[site] < max(r)
            win = middle if sum(x)==1 else not middle
            assert win == (a!=b if sum(x)==1 else site!=2 or a==b)
    print("24 strict-order tests passed: three XOR, one equality, two automatic wins")


def sym(law):
    """The permutation sends each physical site to its preassigned role."""
    out = Counter()
    for x,roles in product(settings, orders):
        local = tuple(x[roles.index(j)] for j in range(3))
        for r,p in law(local):
            assert len(set(r)) == 3
            for sign in (-1,1):
                order = tuple(sorted(range(3), key=lambda i: sign*r[roles[i]]))
                out[x,order] += p/12
    return out


def poly(z):
    return z*max(0,4*z-3)**2/3


def bell(z):
    # cos(delta)=2z-1. SS correlation is -cos(3 delta).
    c = 2*z-1
    assert F(1,2) <= c <= 1
    def law(x):
        correlation = -(4*c**3-3*c) if x[0] == x[1] == 1 else -c
        for a,b in bits:
            yield scores(x,a,b), (1+(-1)**(a+b)*correlation)/4
    return sym(law)


def local(row):
    return sym(lambda x: [(tuple(row[i+3*x[i]] for i in range(3)), F(1))])


def target(z,v,x,order):
    if sum(x) in (0,3):
        return F(1,6)
    different = x[order[1]] == (sum(x)==1)
    p = z if sum(x)==1 else v
    return p/2 if different else (1-p)/4


def mixture(terms,z,v):
    assert sum(w for w,_ in terms) == 1 and min(w for w,_ in terms) >= 0
    for x,order in product(settings,orders):
        p = sum(w*d[x,order] for w,d in terms)
        assert p == target(z,v,x,order)


D0 = local((5,4,3,2,1,0))
D1 = local((5,4,2,3,1,0))
D3 = local((5,3,0,2,1,4))


def recovery(curve, z0, z, v):
    """Interpolate with local rank laws while retaining the same z."""
    t = z/z0
    low = t*poly(z0)
    u = (3*z-1)/2
    r = F(0) if low == F(1,3) else (v-low)/(F(1,3)-low)
    mixture([((1-r)*t,curve), ((1-r)*(1-t),D0),
             (r*(1-u),D1), (r*u,D3)],z,v)


def roots(x):
    den = 10**16
    k = isqrt((x.numerator*den*den)//x.denominator)
    a,b = F(k,den),F(k+1,den)
    assert a*a <= x <= b*b
    return a,b


def atan(x):
    assert 0 <= x <= F(1,2)
    a = sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(20))
    return a,a+x**41/41


def tangent(t):
    # Machin's identity and the alternating arctangent series.
    a,b = atan(F(1,5))
    c,d = atan(F(1,239))
    pi_lo,pi_hi = 16*a-4*d,16*b-4*c
    def scaled(x):
        a,b = roots(x)
        return 2*atan(a)[0]/pi_hi,2*atan(b)[1]/pi_lo
    a,b = scaled((2*t+1)/(t*t))
    return (1-b,1-a),scaled(1/(t*(t+2)))


def bracket(x):
    a,b = x
    k = 10**11
    return f"[{int(a*k)}/{k},{-((-b*k)//1)}/{k}]"


def main():
    check_game()
    lo,hi = roots(F(2))
    assert (4+lo)/6 > F(5,6)
    print("Bell score",bracket(((4+lo)/6,(4+hi)/6)))
    for d,z,v in [(D0,F(0),F(0)),(D1,F(1,3),F(1,3)),(D3,F(1),F(1,3))]:
        mixture([(F(1),d)],z,v)
    num = 0
    for i in range(8,25):
        z = F(i,24)
        z0 = max(z,F(3,4))
        law = bell(z0)
        for h in range(5):
            v = poly(z)+(F(1,3)-poly(z))*F(h,4)
            recovery(law,z0,z,v)
            num += 1
    print(num,"exact mixtures checked on every one of 8 settings and 6 rankings")
    # A fixed rational-cosine strategy covers the rectangle claimed in the note.
    t0 = F(2537,100)
    u = F(82412,100000)
    law = bell(u)
    mixture([(F(1),law)],u,poly(u))
    for t in [F(25),t0,F(25371,1000),F(26),F(512)]:
        z,v = tangent(t)
        print("t",t,"z",bracket(z),"v",bracket(v))
        assert z[0]-v[1] > F(2,3)
        if t<=t0:
            assert z[1] < u and v[0]*u > z[1]*poly(u)
            for a,b in product(z,v):
                recovery(law,u,a,b)
            print("  covered by the fixed rational-cosine strategy and three local laws")
        else:
            assert v[1] < poly(z[0])
            print("  outside this sufficient region; no exclusion of other strategies")


if __name__ == "__main__":
    main()
