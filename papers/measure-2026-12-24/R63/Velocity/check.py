"""Exact rational and interval checks of the rank-three Bianchi I example.
Only Python 3's standard library is needed. Run with assertions enabled.
"""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Assertions required")


class Box:
    def __init__(self, lo, hi=None):
        self.lo = Q(lo)
        self.hi = Q(hi) if hi is not None else self.lo
        assert self.lo <= self.hi

    def __add__(self, other):
        b = box(other)
        return Box(self.lo+b.lo, self.hi+b.hi)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        b = box(other)
        values = [x*y for x in (self.lo, self.hi) for y in (b.lo, b.hi)]
        return Box(min(values), max(values))

    __rmul__ = __mul__

    def inv(self):
        assert self.lo*self.hi > 0
        return Box(1/self.hi, 1/self.lo)

    def __truediv__(self, other):
        return self * box(other).inv()

    def __rtruediv__(self, other):
        return self.inv()*other

    def __str__(self):
        if self.lo == self.hi:
            return str(self.lo)
        # Round endpoints OUT for the printed certificate.
        d = 10**5
        return f"[{(self.lo*d)//1}/{d}, {-((-self.hi*d)//1)}/{d}]"


def box(a):
    return a if isinstance(a, Box) else Box(a)


class Jet:
    """Value, first and second derivative. Each entry is an interval."""
    def __init__(self, a, da=0, dda=0):
        self.v, self.d, self.dd = map(box, (a, da, dda))

    def __add__(self, other):
        b = jet(other)
        return Jet(self.v+b.v, self.d+b.d, self.dd+b.dd)

    __radd__ = __add__

    def __neg__(self):
        return Jet(-self.v, -self.d, -self.dd)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        b = jet(other)
        return Jet(self.v*b.v, self.d*b.v+self.v*b.d,
                   self.dd*b.v+2*self.d*b.d+self.v*b.dd)

    __rmul__ = __mul__

    def inv(self):
        r = self.v.inv()
        return Jet(r, -self.d*r*r, 2*self.d*self.d*r*r*r-self.dd*r*r)

    def __truediv__(self, other):
        return self * jet(other).inv()

    def __rtruediv__(self, other):
        return self.inv()*other


def jet(a):
    return a if isinstance(a, Jet) else Jet(a)


def flow(c, h, d):
    b = 2/(c*(c*c+2))   # logarithmic y expansion
    return d/2 - h*(h+b+1/c), -d*(h+b+c/(1+c*c))


def diagonal(radius):
    c0 = Box(1-radius, 1+radius)
    h0 = Box(1-4*radius, 1+4*radius)
    d0 = Box(Q(1,12)-radius/4, Q(1,12)+radius/4)
    h1, d1 = flow(c0, h0, d0)
    assert -4 < h1.lo <= h1.hi < 4
    assert Q(-1,4) < d1.lo <= d1.hi < Q(1,4)
    assert min(c0.lo, h0.lo, d0.lo) > 0
    c = Jet(c0, 1)
    hh, dd = flow(c, Jet(h0, h1), Jet(d0, d1))
    h, d = Jet(h0, h1, hh.d), Jet(d0, d1, dd.d)
    b2 = c*c/(c*c+2)
    beta = 2/(c*(c*c+2))
    s = 6/((c*c+2)*(c*c+2))
    T = h*(beta+1/c)+s
    Y = b2*(-s+beta*(h+1/c)-d/2)
    Z = c*c*((h+beta)/c-d/2)
    assert min(T.v.lo, Y.v.lo, Z.v.lo) > 0
    return d, T, Y, Z, 1+1/(c*c), 2*(1+1/(c*c))


def twist_flow(t, h, d, s):
    b = 1+t-t*t
    beta = (1-2*t)/b
    return (d/2-h*(h+2*beta)+2*s*s, -d*(h+2*beta-beta/(1+b*b)),
            -(2*h+beta)*s)


def sheared(radius):
    time = Box(-radius, radius)
    h0 = Box(2-8*radius, 2+8*radius)
    d0 = Box(Q(1,3)-2*radius, Q(1,3)+2*radius)
    s0 = Box(1-6*radius, 1+6*radius)
    h1, d1, s1 = twist_flow(time, h0, d0, s0)
    assert -8 < h1.lo <= h1.hi < 8
    assert -2 < d1.lo <= d1.hi < 2
    assert -6 < s1.lo <= s1.hi < 6
    t = Jet(time, 1)
    hh, dd, ss = twist_flow(t, Jet(h0,h1), Jet(d0,d1), Jet(s0,s1))
    h, d, s = Jet(h0,h1,hh.d), Jet(d0,d1,dd.d), Jet(s0,s1,ss.d)
    b = 1+t-t*t
    beta = (1-2*t)/b
    T = 2*h*beta-4*s*s+4/b
    Z = b*b*(-2/b+(h+beta)*beta-d/2)
    Y = Z+2*b*b*s*s
    assert min(d.v.lo, b.v.lo, T.v.lo, Y.v.lo, Z.v.lo) > 0
    return d, T, Y, Z, 1+1/(b*b), 1+1/(b*b)


def endpoint(data_set, y):
    # y=1 selects y dust, y=0 selects z dust.
    d, T, Y, Z, g0, g1 = data_set
    gamma2 = y*g1+(1-y)*g0
    penalty = d*(gamma2/T+y/Y+(1-y)/Z)
    U, V = Y-y*d, Z-(1-y)*d
    L = T-d*gamma2-d*d*gamma2*(y/U+(1-y)/V)
    assert min(U.v.lo, V.v.lo, L.v.lo) > 0
    A, B, E = U.d/U.v, V.d/V.v, L.d/L.v
    scalar = -(U.dd/U.v+V.dd/V.v-(A*A+B*B)/2-E*(A+B)/2+A*B/2)/L.v
    if d.v.lo == d.v.hi:
        print("U, U', U'' =", U.v, U.d, U.dd)
        print("V, V', V'' =", V.v, V.d, V.dd)
        print("L, L' =", L.v, L.d)
        assert scalar.lo == scalar.hi
    return penalty.v, scalar


def verify(model, radius):
    values = model(radius)
    print(model.__name__, "|t| <=", radius)
    for i, label in ((1, "y"), (0, "z")):
        penalty, sc = endpoint(values, i)
        print(label, "rank-one penalty", penalty, "target scalar", sc)
        assert penalty.hi < Q(3,5)
        if model is diagonal:
            assert (sc.lo > 1 if i else sc.hi < -1)
        else:
            assert (sc.hi < -25 if i else sc.lo > 15)


def shear_check():
    # Recover the central Ricci entries directly from coordinate gamma(t),
    # using gamma(0)=I and K=gamma'/2. This also checks the off-diagonal term.
    h, d, s = Q(2), Q(1,3), Q(1)
    dh, _, ds = twist_flow(Q(0), h, d, s)
    a, b = Jet(1,h,dh+h*h), Jet(1,1,-2)
    w = Jet(0,2*s,2*(ds+s*(1-h)))
    G = [[a*a, a*a*w, Jet(0)], [a*a*w, a*a*w*w+b*b, Jet(0)],
         [Jet(0), Jet(0), b*b]]
    K = [[x.d.lo/2 for x in row] for row in G]
    K1 = [[x.dd.lo/2 for x in row] for row in G]
    idx = range(3)
    tr = sum(K[i][i] for i in idx)
    r00 = sum(-K1[i][i]+sum(K[i][j]**2 for j in idx) for i in idx)
    R = [[K1[i][j]+tr*K[i][j]-2*sum(K[i][l]*K[l][j] for l in idx)
          for j in idx] for i in idx]
    assert r00 == Q(23,6) and R == [[Q(1,6),0,0],[0,3,0],[0,0,1]]
    print("Coordinate Ricci of sheared case at zero: diag(23/6,1/6,3,1).")


shear_check()
for model in (diagonal, sheared):
    verify(model, Q(0))
    verify(model, Q(1,20000))
print("The penalty is affine in squared y momentum. Both endpoint tests suffice.")
print("Enclosures use the ODE box, no numerical time stepping.")
