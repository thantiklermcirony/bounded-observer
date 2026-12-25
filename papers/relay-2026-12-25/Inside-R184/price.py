"""Exact rational checks for Price.md. No floating-point optimization is needed."""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial, prod


def scalar_path(nodes):
    """Positive inverse Vandermonde weights. Units pi*hbar/T."""
    L = len(nodes) - 1
    p = [Q(1, abs(prod(x-y for y in nodes if y != x))) for x in nodes]
    p = [w / sum(p) for w in p]
    for k in range(L):
        assert sum(w * x**k * (-1)**x for w, x in zip(p, nodes)) == 0
    assert sum(w * x**L * (-1)**x for w, x in zip(p, nodes)) != 0
    return p, sum(w*x for w, x in zip(p, nodes))


p, mean = scalar_path([0, 1, 2, 5])
assert [32*w for w in p] == [6, 15, 10, 1] and mean == Q(5, 4)
print("L=3 scalar path, energies 0,1,2,5 in units pi*hbar/T")
print("Weights", *p, "mean", mean)
for L in range(3, 10):
    xs = [0, 1, 2] + [1000000*(i-2) + i for i in range(3, L+1)]
    q, v = scalar_path(xs)
    assert 1 < v < Q(1001, 1000)
print("Longer paths, 3 <= L <= 9, mean strictly between 1 and 1.001")

# Use degree 48 Taylor polynomials. Every sine or cosine error on [0,7]
# is bounded by r, since all their real derivatives have magnitude <= 1.
r = Q(7**49, factorial(49))
assert r < Q(1, 10**21)


def sc(x):
    assert 0 <= x <= 7
    term = Q(1)
    sine, cosine = Q(0), Q(0)
    for k in range(49):
        if k % 2:
            sine += term * (-1)**(k//2)
        else:
            cosine += term * (-1)**(k//2)
        term *= x/(k+1)
    return sine, cosine


# Lower certificate on the whole half-line by periodic comparison.
t = Q("0.1427596775815")
u, v = (1-t*t)/(1+t*t), 2*t/(1+t*t)
assert u*u + v*v == 1
m, b = Q("3.0742277986128"), Q("-2.727805827668")
tol = Q("0.000000001")
assert 2+7+abs(m)+abs(b) < 16
assert m-tol > Q("3.07422779")


@lru_cache(maxsize=None)
def lower(x):
    s, c = sc(x)
    return x-m+(m-x*u)*c-(b+x*v)*s - (abs(m-x*u)+abs(b+x*v))*r


def check(a, z, depth=0):
    # |g''| <= 16 gives a chord error <= 16*width^2/8.
    if min(lower(a), lower(z))-2*(z-a)**2 > -tol:
        return 1
    assert depth < 32
    mid = (a+z)/2
    return check(a, mid, depth+1) + check(mid, z, depth+1)


print("Whole-period lower bound verified with", check(Q(0), Q(7)), "intervals")

# An explicit triangle certifies the upper bound on the sharp constant.
a, z = Q("2.9813893755"), Q("5.719803139")
assert 0 < a < 3 and Q(22, 7) < z < a+3
sa, ca = sc(a)
sz, cz = sc(z)
w0, wa, wz = sc(z-a)[0], -sz, sa
assert min(w0, wa, wz) > r
den_lo = w0 + wa + wz - 3*r
mean_hi = a*(wa+r) + z*(wz+r)
# Products of two approximations of sine/cosine have error <= 2r+r^2.
err = (a+z)*(2*r+r*r)
U = abs(a*wa*ca + z*wz*cz) + err
V = abs(a*wa*sa + z*wz*sz) + err
spare = Q("3.07422780") * den_lo - mean_hi
assert spare > 0 and spare**2 > U**2 + V**2
print("Sharp general infimum, 3.07422779 < C < 3.07422780 in units hbar/T")
