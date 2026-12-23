"""Rational interval replay of a finite tidal sampler, no external packages."""
from fractions import Fraction as Q
from itertools import product, combinations

if not __debug__:
    raise RuntimeError("Enable assertions")


class Box:
    def __init__(self, lo, hi=None):
        self.lo, self.hi = Q(lo), Q(lo if hi is None else hi)
        assert self.lo <= self.hi

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __add__(self, other):
        y = box(other)
        return Box(self.lo+y.lo, self.hi+y.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-other)

    def __rsub__(self, other):
        return -self+other

    def __mul__(self, other):
        y = box(other)
        a = [x*z for x in (self.lo, self.hi) for z in (y.lo, y.hi)]
        return Box(min(a), max(a))

    __rmul__ = __mul__

    def __truediv__(self, other):
        y = box(other)
        assert y.lo > 0
        return self*Box(1/y.hi, 1/y.lo)

    def dev(self, x):
        return max(abs(self.lo-x), abs(self.hi-x))

    def has(self, x):
        return self.lo <= x <= self.hi

    def expand(self, r):
        return Box(self.lo-r, self.hi+r)


def box(x):
    return x if isinstance(x, Box) else Box(x)


def det(A):
    if len(A) == 1:
        return A[0][0]
    return sum((-1)**j*x*det(minor(A, 0, j)) for j, x in enumerate(A[0]))


def minor(A, i, j):
    return [row[:j]+row[j+1:] for k, row in enumerate(A) if k != i]


def inverse(A):
    d = det(A)
    r = range(len(A))
    return [[(-1)**(i+j)*det(minor(A, j, i))/d for j in r] for i in r]


Z, ERR, H = Q(1, 8), Q(1, 10**8), Q(1, 16)


def estimate(base, fast, slow):
    d = fast-slow
    assert d >= -2*ERR
    fallback = Box(0, 2*(d+2*ERR)/Z)
    if d <= 2*ERR:
        return fallback
    u = min(1, max(0, (fast-2*slow+base)/d))
    x = ((1-u)*fast-base)/Z
    e = (2+6*abs(fast)/d)*ERR/Z
    return Box(max(0, x-e), min(fallback.hi, x+e))


def measure(point, k, noisy):
    n = len(point)
    r = range(n)
    x, y = point[:2]
    target = ([[1-k*x*x, 0], [0, 1+k*x*x]] if n == 2 else
              [[1-(1+k)*x*x, 0, -y], [0, 1+(1+k)*x*x, 0], [-y, 0, 1]])
    # The receiver does not use the spacetime leg lengths in the inversion.
    def read(i, j=None, sign=1):
        a = [int(l == i)+sign*int(l == j) for l in r]
        length = sum(a[u]**2 for u in r)
        value = sum(target[u][v]*a[u]*a[v] for u,v in product(r, repeat=2))
        assert Z*length < 1
        measured = [s*value/(1-s*length) for s in (0,Z,Z/2)]
        if noisy == "envelope":
            # Cover all reported intervals for any perturbations <= ERR.
            # The reference here belongs to the validation, not the reader.
            _,f,h = measured
            assert f-h > 4*ERR
            rmax = (2+6*(abs(f)+ERR)/(f-h-2*ERR))*ERR/Z
            return Box(value).expand(2*rmax)
        if noisy == "biased":
            measured = [m+ERR*(-1)**l for l,m in enumerate(measured)]
        b = estimate(*measured)
        assert b.has(value)
        return b
    M = [[None]*n for _ in r]
    for i in r:
        M[i][i] = read(i)
    for i,j in combinations(r, 2):
        M[i][j] = M[j][i] = (read(i,j)-read(i,j,-1))/4
    assert all(M[i][j].has(target[i][j]) for i,j in product(r, repeat=2))
    return M


def jets(n, k, noisy):
    r = range(n)
    sites = {}
    def m(i=None, a=0, j=None, b=0):
        p = tuple(H*(a*(l == i)+b*(l == j)) for l in r)
        if p not in sites:
            sites[p] = measure(p,k,noisy)
        return sites[p]
    g = m()
    d, dd = {}, {}
    for i,j,l in product(r, repeat=3):
        u, v = m(l,1)[i][j], m(l,-1)[i][j]
        d[i,j,l] = ((u-v)/(2*H)).expand(H**2/6)
        dd[i,j,l,l] = ((u+v-2*g[i][j])/(H**2)).expand(H**2/12)
    for i,j in product(r, repeat=2):
        for p,q in combinations(r, 2):
            w = sum(a*b*m(p,a,q,b)[i][j] for a,b in product([-1,1],repeat=2))
            dd[i,j,p,q] = dd[i,j,q,p] = (w/(4*H**2)).expand(H**2/3)
    assert len(sites) == 1+2*n*n
    return g,d,dd


def verify(n, k, noisy):
    g,d,dd = jets(n,k,noisy)
    r = range(n)
    delta = max(g[i][j].dev(int(i==j)) for i,j in product(r, repeat=2))
    assert 1-n*delta > 0
    inv = inverse(g)
    A = {(i,j,l):(d[i,l,j]+d[j,l,i]-d[i,j,l])/2 for i,j,l in product(r, repeat=3)}
    def inner(i,j,p,q):
        return sum(A[i,j,l]*inv[l][m]*A[p,q,m] for l,m in product(r, repeat=2))
    def R(i,j,p,q):
        if i==j or p==q:
            return Box(0)
        lin = (dd[i,q,j,p]+dd[j,p,i,q]-dd[i,p,j,q]-dd[j,q,i,p])/2
        return lin+inner(i,q,j,p)-inner(i,p,j,q)
    if n == 2:
        K = R(0,1,0,1)/det(g)
    else:
        # Pick a convenient diagonal reference by rounding interval midpoints
        # to half-integers. Charge the full distance from each interval.
        diag = [None]*3
        err = Q(0)
        for j,q in product(r, repeat=2):
            ric = sum(inv[i][p]*R(i,j,p,q) for i,p in product(r, repeat=2))
            if j == q:
                diag[j] = Q(round(ric.lo+ric.hi), 2)
            err = max(err, ric.dev(diag[j] if j == q else 0))
        rad = n*(err+max(map(abs, diag))*delta)/(1-n*delta)
        K = Box(min(diag)+max(diag)).expand(2*rad)
    assert K.has(-k) and K.dev(-k)<Q(1, 10)
    scale=10**6
    print(f"{n}D  k={k:+d}  {noisy:8s}  "
          f"[{(K.lo*scale//1)/scale:.6f}, {-(-K.hi*scale//1)/scale:.6f}]")


assert estimate(0,0,0).has(0)
assert estimate(ERR,-ERR,ERR).has(0)
print("Step 1/16, trace error <= 1e-8, all third and fourth component derivatives <= 1")
for n in (2,3):
    print((1+2*n*n)*(1+4*n*n), "timelike traces")
    for k in (-1,0,1):
        for noisy in ("nominal","biased","envelope"):
            verify(n,k,noisy)
print("Exact rational inclusions and zero-gap fallback passed.")
