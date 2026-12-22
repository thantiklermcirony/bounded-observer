"""Chapter 21. Rational examples for Factorization.md. Python 3.10+, no packages.

Each printed interval is computed with rational rounding outwards.
Analytic universal bounds and operational assumptions are in the paper.
"""
from fractions import Fraction as F
from itertools import permutations
from math import factorial, isqrt


def check(ok):
    if not ok:
        raise ArithmeticError("failed exact bound")


def dec(t, digits=10, upper=False):
    scale = 10 ** digits
    k = -((-t * scale) // 1) if upper else (t * scale) // 1
    a, b = divmod(abs(k), scale)
    return ("-" if k < 0 else "") + f"{a}.{b:0{digits}d}"


def show(label, l, h):
    check(l <= h)
    print(f"{label} in [{dec(l)}, {dec(h, upper=True)}]")


def sqrt_floor(x, scale=10**22):
    n = isqrt((x * scale**2) // 1)
    r = F(n, scale)
    check(r*r <= x < (r+F(1, scale))**2)
    return r


eps = F(1, 10**22)
X = [F(1), F(4), F(9)]
Y = [F(0), F(3), F(105, 16)]
n = len(X)
# Phase floor approximation. True unwrapped phase lies in [ph-eps,ph].
ph = [[-sqrt_floor(x+y) for y in Y] for x in X]


def mixed(i, j, k, l):
    return ph[k][l] - ph[k][j] - ph[i][l] + ph[i][j]


def sine(x):
    check(0 <= x <= 1)
    # Taylor through degree 15 and degree 17.
    low = sum((-1)**k * x**(2*k+1) / factorial(2*k+1) for k in range(8))
    return low, low + x**17/factorial(17)


def spectrum():
    print("Three-by-three phase test, tau = 1")
    w = {(i, j): mixed(i, j, i+1, j+1)
         for i in range(n-1) for j in range(n-1)}
    check(min(w.values()) > 2*eps)
    D = mixed(0, 0, n-1, n-1)
    check(sum(w.values()) == D)
    # Sign decomposition on the rational surrogate.
    def s(i, a):
        return 1 if i > a else -1
    def residual(i, j):
        return ph[i][j] - sum(d*s(i, a)*s(j, b)/4 for (a, b), d in w.items())
    for i in range(n):
        for j in range(n):
            check(residual(i, j) == residual(i, 0)+residual(0, j)-residual(0, 0))
    lo, hi = (D-2*eps)/4, (D+2*eps)/4
    check(0 < lo < hi < F(2, 5))
    show("D", 4*lo, 4*hi)
    show("distance to product unitaries", sine(lo)[0], sine(hi)[1])
    show("distance to nonsignalling channels", sine(2*lo)[0]/2, sine(2*hi)[1]/2)


def mul(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c


def approx(x):
    # Degree 44 Taylor expansion of exp(i*x) at zero.
    check(abs(x) <= 4)
    t = [x**k / factorial(k) for k in range(45)]
    def component(i):
        y = sum(t[i::4]) - sum(t[i+2::4])
        return F((y/eps)//1)*eps
    return component(0), component(1)


def pointer():
    # Entry error <= phase error + Taylor remainder + two coordinate errors.
    check(F(4**45, factorial(45)) < eps)
    z = [[approx(x) for x in row] for row in ph]
    re = im = F(0)
    for p in permutations(range(n)):
        inversions = sum(p[i] > p[j] for i in range(n) for j in range(i+1, n))
        value = (F((-1)**inversions), F(0))
        for i, j in enumerate(p):
            value = mul(value, z[i][j])
        re += value[0]
        im += value[1]
    # Six triple products of entries within 4 eps of unit complex numbers.
    err = 18 * 4*eps * (1+4*eps)**2
    show("real part of det Z", re-err, re+err)
    show("imaginary part of det Z", im-err, im+err)
    lower = max(abs(re), abs(im)) - err
    check(lower > 0)
    # Each cofactor has modulus <= 2.
    print("infinity norm of inverse Z <=", dec(6/lower, 4, True))


def pulse():
    for j, target in enumerate((F(1), F(1, 2))):
        base = 1 + j * F(105, 16)
        left, right = sqrt_floor(base), sqrt_floor(base+3)
        check(left**2 == base and right**2 == base+3 and right-left == target)
        print(f"plateau gap for j = {j} equals {target}")
    d = F(1, 100)
    print("minimum bit-probability separation", 1-2*d*d)
    print("lower bound on worst nonsignalling error", (1-2*d*d)/2)


def variance():
    a, p = F(1, 3), F(1, 5)
    r = (F(1), F(4))
    V = 2*sqrt_floor(p*(1-p))
    check(V**2 == 4*p*(1-p))
    cost = F(0)
    for probs in [(1-p, p), (p, 1-p)]:
        t = sum(w*x for w, x in zip(probs, r))
        print("conditional remote root", t)
        for w, x in zip(probs, r):
            global_sq = a*x*x + (1-a)*t*t
            local = a*x+(1-a)*t
            cost += w*(global_sq-local**2)/2
    check(cost == a*(1-a)*(r[1]-r[0])**2 * V**2/4 == F(8, 25))
    print("visibility", V, "squared-generator cost", cost)


if __name__ == "__main__":
    spectrum()
    pointer()
    pulse()
    variance()
    print("All rational examples passed. No physical data.")

