"""Synthetic times only. Rational interval arithmetic with integer square roots."""
from fractions import Fraction as F
from math import isqrt, comb, prod
from dataclasses import dataclass
from itertools import product, permutations
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Please enable assertions")


@dataclass(frozen=True)
class Box:
    lo: F
    hi: F

    def __post_init__(self):
        assert self.lo <= self.hi

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __add__(self, other):
        b = box(other)
        return Box(self.lo + b.lo, self.hi + b.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        b = box(other)
        vals = [x*y for x in (self.lo, self.hi) for y in (b.lo, b.hi)]
        return Box(min(vals), max(vals))

    __rmul__ = __mul__

    def __truediv__(self, other):
        b = box(other)
        assert b.lo > 0
        return self * Box(F(1)/b.hi, F(1)/b.lo)

    def show(self):
        scale = 10**8
        # Rounded outwards on a decimal grid, printed exactly.
        l, h = self.lo*scale//1, -(-self.hi*scale//1)
        def dec(x):
            return ("-" if x < 0 else "") + f"{abs(x)//scale}.{abs(x)%scale:08d}"
        return "[" + dec(l) + ", " + dec(h) + "]"


def box(x):
    return x if isinstance(x, Box) else Box(F(x), F(x))


def root(x):
    m = 10**22
    n = isqrt((x*m*m)//1)
    assert F(n*n, m*m) <= x < F((n+1)**2, m*m)
    return Box(F(n, m), F(n+1, m))


def inverse(mat):
    n = len(mat)
    a = [list(row)+[F(i == j) for j in range(n)] for i, row in enumerate(mat)]
    for j in range(n):
        row = next(k for k in range(j, n) if a[k][j])
        a[j], a[row] = a[row], a[j]
        a[j] = [x/a[j][j] for x in a[j]]
        for i in range(n):
            if i != j:
                a[i] = [x-a[i][j]*y for x, y in zip(a[i], a[j])]
    inv = [row[n:] for row in a]
    for i, j in product(range(n), repeat=2):
        assert sum(mat[i][k]*inv[k][j] for k in range(n)) == (i == j)
    return inv


def six_matches():
    # Each absolute radiation addition s=n+j/3 is uniform. Hidden dust contributes a.
    s = [F(n)+F(j, 3) for n in range(3) for j in (0, n+1)]
    t = [F(k, 1000) for k in (17, 146, 371, 629, 854, 983)]
    mat = [[1/(1+x*y) for y in t] for x in s]
    inv = inverse(mat)
    target = [box(1)/root(1+x) for x in s]
    w = [sum(x*y for x, y in zip(row, target)) for row in inv]
    print("Six absolute one-clock times, hidden conserved dust")
    for x, y in zip(t, w):
        print("t =", x, "weight", y.show())
        assert y.lo > 0
    for x, tar in zip(s, target):
        terms = [z/(1+x*y) for y, z in zip(t, w)]
        R = sum(terms)
        D = sum((1/y-1)*p for y, p in zip(t, terms))
        err = (1+x)*R+D-sum(z/y for y, z in zip(t, w))
        assert R.lo <= tar.lo <= tar.hi <= R.hi
        assert err.lo <= 0 <= err.hi and err.hi-err.lo < F(1, 10**12)
    a, b, c = [target[i]-target[i+1] for i in (0, 2, 4)]
    ratio = b/a+b/c
    print("R131 ratio", ratio.show())
    assert ratio.hi < 2


def delta(y):
    return [b-a for a, b in zip(y, y[1:])]


def det(u, v, w):
    a, b, c = u
    d, e, f = v
    g, h, i = w
    return a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)


eps = F(1, 10**5)
# Every reading may move by eps and then acquire a reported radius eps.
err = Box(-2*eps, 2*eps)


@lru_cache(None)
def read(x):
    q = 1+x
    a, b = root(q+1), root(q+4)
    R = 2*(b-a)
    W = F(2, 3)*((q+4)*b-(q+1)*a)
    Y = (W-q*R)/2
    return R+err, Y+err


def area(a, b, n):
    h = F(b-a, n)
    # Hermite-Hadamard bounds, requiring convexity on each panel.
    mid = sum(h*read(a+(k+F(1, 2))*h)[0] for k in range(n))
    trap = sum(h*(read(a+k*h)[0]+read(a+(k+1)*h)[0])/2 for k in range(n))
    return Box(mid.lo, trap.hi)


def four_settings():
    xs = [0, 3, 15, 63]
    print("Four settings with radiation offset and companion scale both unknown")
    for x in xs:
        R, Y = read(x)
        print("x =", x, "R", R.show(), "Y", Y.show())
    A = delta([x*read(x)[0] for x in xs])
    B = delta([read(x)[0] for x in xs])
    C = delta([read(x)[1] for x in xs])
    N = det(A, B, C)
    print("det(A,B,C)", N.show())
    assert N.lo > 0
    for n in (4, 16, 64):
        I = [area(a, b, n) for a, b in zip(xs, xs[1:])]
        J = det(I, B, C)
        assert J.lo > 0
        r = 1-N/J
        z = det(A, I, C)/J
        m = det(A, B, I)/J
        print(6*n+1, "R readings and 4 Y readings")
        print("det(I,B,C)", J.show(), "r", r.show())
        print("offset", z.show(), "scale", m.show())
        assert r.lo <= F(1, 2) <= r.hi
        assert z.lo <= 1 <= z.hi and m.lo <= 2 <= m.hi
    assert r.lo > F(47, 100) and r.hi < F(53, 100)
    # If the two readouts are proportional, ideal determinants vanish.
    exact = [F(1, x+1) for x in xs]
    assert det(delta([x*y for x, y in zip(xs, exact)]),
               delta(exact), delta([2*y for y in exact])) == 0
    print("Proportional-clock control has zero determinant.")


def det5(A, B, C, D, E):
    # Combine linear errors by cofactor. Bound higher orders term by term.
    rows = (A, B, C, D, E)
    idx = range(5)
    mid = [[(v.lo+v.hi)/2 for v in row] for row in rows]
    rad = [[(v.hi-v.lo)/2 for v in row] for row in rows]
    cof = [[F(0)]*5 for _ in idx]
    center = rem = F(0)
    for p in permutations(idx):
        sign = (-1)**sum(i < j and p[i] > p[j] for i, j in product(idx, repeat=2))
        v = [mid[i][p[i]] for i in idx]
        z = [rad[i][p[i]] for i in idx]
        center += sign*prod(v)
        rem += prod(abs(a)+b for a, b in zip(v, z))-abs(prod(v))
        for i in idx:
            minor = prod(v[j] for j in idx if j != i)
            cof[i][p[i]] += sign*minor
            rem -= abs(minor)*z[i]
    assert rem >= 0
    radius = rem+sum(abs(cof[i][j])*rad[i][j] for i, j in product(idx, repeat=2))
    return Box(center-radius, center+radius)


def moment_boxes(x, n, e):
    # Synthetic generator U=q+a. Equal radiation-time segments and two guards.
    q = x+1
    u, v = root(q+F(1, 10)), root(q+16)
    h = (v-u)/n
    assert (u.lo-h.hi)**2 > q and h.lo > e
    amax = (v.hi+h.hi)**2-q
    eta = e*(1+amax)/(h.lo-e)
    spread = 4*h.hi*(v.hi+h.hi)+2*eta
    bound = amax+eta
    total = 2*n*h

    def power(t, k):
        return Box(t.lo**k, t.hi**k)

    def moment(j):
        # Exact integral, changing variables to t=sqrt(q+a).
        truth = sum(F(2*comb(j, k)*(-q)**(j-k), 2*k+1) *
                    (power(v, 2*k+1)-power(u, 2*k+1)) for k in range(j+1))
        radius = 2*n*e
        if j >= 2:
            rem = j*(j-1)*bound**(j-2)*spread**2/8
            radius = radius*bound**j + (total.hi+radius)*(j*bound**(j-1)*eta+rem)
        return truth+Box(-radius, radius)
    return [moment(j) for j in (0, 1, 2, 4)]


def curvature_test():
    xs = [0, 1, 3, 8, 20, 60]
    print("Six settings allowing arbitrary fixed curvature and vacuum coefficients")
    print("Per-segment absolute error 1e-10, two additional guard segments")
    for n in (1024, 2048, 4096, 8192, 16384):
        R, Y, M2, M4 = zip(*(moment_boxes(x, n, F(1, 10**10)) for x in xs))
        A = [x*y for x, y in zip(xs, R)]
        d = det5(*(delta(t) for t in (A, R, Y, M2, M4)))
        print(n, "segments per route", d.show())
        if n in (2048, 4096):
            assert d.lo > 0


if __name__ == "__main__":
    six_matches()
    four_settings()
    curvature_test()
