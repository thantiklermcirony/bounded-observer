"""R475. Exact stationary reflection and detector readout in a gap.

Only integer/rational arithmetic. Box endpoints are multiples of 2^-192.
Dual intervals also enclose the derivative with respect to E=2 sin(k/2).
No external packages or files. Run python -B root.py with assertions enabled.
"""
from fractions import Fraction as F
from math import isqrt


U = 1 << 192
K0 = F(1606133266289084, 10**15)
TINY = F(1, 10**15)
A, B = 245, 33
NORM = A*A+B*B


def ceil(a, b):
    return -((-a)//b)


class Box:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi):
        assert isinstance(lo, int) and isinstance(hi, int) and lo <= hi
        self.lo, self.hi = lo, hi

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __add__(self, v):
        return Box(self.lo+v.lo, self.hi+v.hi)

    def __sub__(self, v):
        return self+(-v)

    def __mul__(self, v):
        a, b, c, d = self.lo, self.hi, v.lo, v.hi
        p = (a*c, a*d, b*c, b*d)
        return Box(min(p)//U, ceil(max(p), U))

    def root(self):
        assert self.lo > 0
        return Box(isqrt(self.lo*U), isqrt(self.hi*U)+1)

    def inverse(self):
        assert self.lo > 0
        return Box(U*U//self.hi, ceil(U*U, self.lo))

    def absmax(self):
        return max(self.hi, -self.lo)


def rat(num, den=1):
    assert den > 0
    return Box((num*U)//den, ceil(num*U, den))


class Dual:
    __slots__ = ("x", "dx")

    def __init__(self, x, dx=rat(0)):
        self.x, self.dx = x, dx

    def __neg__(self):
        return Dual(-self.x, -self.dx)

    def __add__(self, v):
        return Dual(self.x+v.x, self.dx+v.dx)

    def __sub__(self, v):
        return self+(-v)

    def __mul__(self, v):
        return Dual(self.x*v.x, self.dx*v.x+self.x*v.dx)

    def root(self):
        r = self.x.root()
        return Dual(r, self.dx*(r+r).inverse())


def c(n, d=1):
    return Dual(rat(n, d))


def energy(k):
    """2 sin(k/2) between successive lower and upper alternating partial sums."""
    assert 0 < k < 2
    term = k
    val = term
    for j in range(1, 24):
        term = -term*k*k/(4*(2*j)*(2*j+1))
        val += term
    assert term < 0
    upper = val-term
    return Box((val.numerator*U)//val.denominator,
               ceil(upper.numerator*U, upper.denominator))


def product(l, r):
    a, b, x, y = l
    u, v, w, z = r
    return (a*u+b*w, a*v+b*z, x*u+y*w, x*v+y*z)


def solve(e):
    assert 0 < e.lo and e.hi < 2*U
    q = Dual(e, rat(1))
    vel = (c(1)-q*q*c(1, 4)).root()
    sine = Dual(rat(5).root())*c(1, 3)

    def cell(s):
        inv = c(3, 4) if s else c(1)
        d = c(s)*sine
        return inv, inv*(q+d), inv*(d-q), c(4)-inv*(c(3)+q*q)

    # The period has a negative cell followed by one empty cell.
    t = {s: cell(s) for s in (-1, 0, 1)}
    z = t[0]
    a, b, _, d = product(z, t[-1])
    tr = a+d
    assert tr.x.hi < -2*U and b.x.lo > 0
    lam = (tr+(tr*tr-c(4)).root())*c(1, 2)
    assert -U < lam.x.lo and lam.x.hi < 0
    # Stable line L = (b, lam-a). The lead vector is (1,-E/2+i*vel).
    def wedge(detector, source, ev=lam):
        p = product(product(z, t[source]), product(product(z, z), t[detector]))
        h = b*p[2]-(ev-a)*p[0]
        j = b*p[3]-(ev-a)*p[1]
        return h-j*q*c(1, 2), j*vel

    # C_source = w[-,source] * conjugate(w[+,source]).
    def phase(source):
        x, y = wedge(-1, source)
        u, v = wedge(1, source)
        return x*u+y*v, y*u-x*v

    x, y = phase(1)
    u, v = phase(-1)
    cross = x*u+y*v
    # Error amplitude from the balanced readout (A+iB)/(A-iB).
    # Bound |error|^2 and |d detector half-angle / dk|.
    def bounds(a, b, residual):
        norm2 = a.x*a.x+b.x*b.x
        assert norm2.lo > 0
        err = F(residual.x.absmax()**2, NORM*norm2.lo*U)
        rate = F(((a.x*b.dx-b.x*a.dx)*vel.x).absmax(), norm2.lo)
        return err, rate

    pos = bounds(x, y, c(A)*y-c(B)*x)
    neg = bounds(u, v, c(A)*u+c(B)*v)
    # Finite mirror with 16 periods. Compare the right-outgoing line
    # pulled back through the mirror with its limiting stable line.
    other = tr-lam
    def norm(pair):
        h, j = pair
        z = h.x*h.x+j.x*j.x
        assert z.lo > 0
        return z

    def lead(ev):
        return norm((a-ev-b*q*c(1, 2), b*vel))

    eta2 = F(lead(lam).hi, lead(other).lo)*F(lam.x.absmax(), U)**64
    eta2 *= max(F(norm(wedge(i, j, other)).hi, norm(wedge(i, j)).lo)
                for i in (-1, 1) for j in (-1, 1))
    eta = F(isqrt((U*U*eta2.numerator)//eta2.denominator)+1, U)
    assert eta < 1
    delta = 2*eta/(1-eta)
    # d arg(r)/dk for the limiting reflector, each branch separately.
    def speed(w):
        x, y = w
        return (x.x*y.dx-y.x*x.dx)*vel.x*rat(2)*norm(w).inverse()

    rates = [speed(wedge(i,j)) for i in (-1, 1) for j in (-1, 1)]
    return cross, lam.x, pos, neg, delta, min(x.lo for x in rates), max(x.hi for x in rates)


def span(lo, hi):
    assert lo <= hi
    return Box(energy(lo).lo, energy(hi).hi)


def scaled(x, digits):
    up = 10**digits
    return (x.lo*up)//U, ceil(x.hi*up, U)


def inspect():
    u, v = K0-TINY, K0+TINY
    left = solve(energy(u))[0].x
    right = solve(energy(v))[0].x
    assert left.hi < 0 < right.lo
    cross, lam, pos, neg, delta, _, _ = solve(span(u, v))
    assert cross.dx.lo > 0
    assert max(pos[0], neg[0])*10**12 < 3
    assert max(pos[0], neg[0])+2*delta < F(3, 10**10)
    assert delta < F(142, 10**12)
    print("k bracket [1606133266289083, 1606133266289085] / 10^15")
    print("cross at left and right, units 10^-15", scaled(left, 15), scaled(right, 15))
    print("stable eigenvalue in bracket, units 10^-12", scaled(lam, 12))
    print("cross derivative in E in bracket", scaled(cross.dx, 0))
    print("amplitude bound at 16 periods, upper units 10^-12",
          ceil(delta.numerator*10**12, delta.denominator))
    print("both stationary detector errors < 3 / 10^12 throughout bracket")


def band(radius, pieces, c0, slope, amplitude, error, gate):
    region = span(K0-radius, K0+radius)
    a = region.lo
    worst = [F(0)]*5
    rmin = rmax = None
    lo = 0
    hi = -U
    for j in range(pieces):
        b = region.lo+(region.hi-region.lo)*(j+1)//pieces
        assert a < b
        cross, lam, pos, neg, delta, d1, d2 = solve(Box(a, b))
        rmin = d1 if rmin is None else min(rmin, d1)
        rmax = d2 if rmax is None else max(rmax, d2)
        assert cross.dx.lo > 0
        lo, hi = min(lo, lam.lo), max(hi, lam.hi)
        worst = [max(x, y) for x, y in zip(worst, pos+neg+(delta,))]
        a = b
    assert a == region.hi
    print("band radius", radius, "pieces", pieces, "lambda (units 1/1000)",
          scaled(Box(lo, hi), 3))
    print("errors (+,-), upper units 10^-9",
          [ceil(worst[i].numerator*10**9,worst[i].denominator) for i in (0,2)])
    print("phase rates (+,-), upper units 1/100",
          [ceil(worst[i].numerator*100,worst[i].denominator) for i in (1,3)])
    print("amplitude bound at 16 periods, upper units 10^-12",
          ceil(worst[4].numerator*10**12, worst[4].denominator))
    print("reflection angle rates, all branches, units 1/100", scaled(Box(rmin, rmax), 2))
    rate = max(F(rmax, U)-c0, c0-F(rmin, U))
    assert rate <= slope and worst[4] < amplitude
    assert max(worst[0], worst[2])+2*worst[4] < error
    margin = gate-slope*(radius+TINY)
    assert margin > 0 and margin*margin > 2*worst[4]
    print("16 periods: total detector error <", error, "and isometry error <", gate)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    inspect()
    assert A*A-B*B == 2*29468 and A*B == 8085 and NORM == 2*30557
    band(F(1, 1000), 256, F(17, 2), F(571, 100), F(15, 10**11),
         F(33, 10**6), F(573, 10**5))
    band(F(1, 100), 256, F(47, 5), F(67, 10), F(202, 10**12),
         F(38, 10**4), F(6703, 10**5))
