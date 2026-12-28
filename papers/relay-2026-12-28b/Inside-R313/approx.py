"""R313. Exact rational certificate for the optimal one-query coin error.

Python 3.10+ standard library. No numerical optimizer or floating point in
the proof. The four approximate extremal nodes below are rational inputs.
The reported lower and upper bounds are rounded outwards.
"""
from fractions import Fraction as F
from math import comb, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

weights = [1+j*F(1489, 27000) for j in range(9)]
active = (0, 1, 4, 7, 8)
X = [weights[i] for i in active]
nodes = list(map(F, (
    "0.09705765700822890", "0.61448406299605440",
    "2.37491577634597384", "15.03553607757336508",
)))
eta = F(1, 10**16)
zeta = F(1, 10**10)


def polynomial(roots):
    """Ascending coefficients of the monic polynomial with these roots."""
    coeff = [F(1)]
    for r in roots:
        coeff = [a-r*b for a, b in zip([0]+coeff, coeff+[0])]
    return coeff


def evaluate(coeff, x):
    h = F(0)
    for v in reversed(coeff):
        h = h*x + v
    return h


def positive(c, depth=0):
    """Prove a Bernstein polynomial positive on [0,1] by bisection."""
    if min(c) > 0:
        return 1, depth
    assert depth < 60
    left, right = [c[0]], [c[-1]]
    while len(c) > 1:
        c = [(a+b)/2 for a, b in zip(c, c[1:])]
        left.append(c[0])
        right.append(c[-1])
    nl, dl = positive(left, depth+1)
    nr, dr = positive(right[::-1], depth+1)
    return nl+nr, max(dl, dr)


def certificate():
    Q = polynomial(-x for x in X)
    # U is the rational cubic interpolating F_U(t_l) = (-1)^l.
    pieces = []
    for l, t in enumerate(nodes):
        base = polynomial(v for v in nodes if v != t)
        scale = (-1)**l * evaluate(Q, t)/(t*evaluate(base, t))
        pieces.append([a*scale for a in base])
    U = [sum(col) for col in zip(*pieces)]
    num = [F(0)]+U+[F(0)]
    for l, t in enumerate(nodes):
        assert evaluate(num, t) == (-1)**l * evaluate(Q, t)
    for sign in (-1, 1):
        # Put q=y/(1-y), multiply by (1-y)^5.
        coeff = [((1+eta)*Q[i]+sign*num[i])/comb(5, i) for i in range(6)]
        leaves, depth = positive(coeff)
        print(f"Bernstein sign {sign:+d} passed, {leaves} leaves, depth {depth}.")
    den = [prod(v-x for v in X if v != x) for x in X]
    C = sum(evaluate(U, -x)/abs(d) for x, d in zip(X, den))
    assert all(evaluate(p, -x) > 0 for p in pieces for x in weights)
    # The extremal polynomial, oriented positive at -X[0], agrees
    # relatively with U at every negative point to within zeta.
    for p in pieces:
        assert eta*C*abs(den[0]) < zeta*evaluate(p, -X[0])
    return Q, U, den, C


class Box:
    """Closed rational interval."""
    def __init__(self, lo, hi=None):
        self.lo = F(lo)
        self.hi = self.lo if hi is None else F(hi)
        assert self.lo <= self.hi

    def __add__(self, other):
        t = box(other)
        return Box(self.lo+t.lo, self.hi+t.hi)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-box(other))

    def __rsub__(self, other):
        return box(other) + (-self)

    def __mul__(self, other):
        t = box(other)
        products = [x*y for x in (self.lo, self.hi) for y in (t.lo, t.hi)]
        return Box(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        t = box(other)
        assert t.lo*t.hi > 0
        return self * Box(1/t.hi, 1/t.lo)

    def upper_abs(self):
        return max(abs(self.lo), abs(self.hi))


def box(x):
    return x if isinstance(x, Box) else Box(x)


def rounded(q, places, up=False):
    scale = 10**places
    j = -(-q*scale//1) if up else q*scale//1
    return f"{j//scale}.{j%scale:0{places}d}"


def encodings(Q, U, den):
    def P_at_minus(w):
        u = evaluate(U, -w)
        assert u > 0
        return Box((1-zeta)*u, u)

    mass = [P_at_minus(x)/abs(d) for x, d in zip(X, den)]
    c = [(-1)**i*m for i, m in enumerate(mass)]
    C = sum(mass)
    base = (F(-1, 4), F(-1, 3), F(-3, 10))
    for j, w in enumerate(weights):
        if j in active:
            a = active.index(j)
            lam = [int(i == a)-(-1)**a*v/C for i, v in enumerate(c)]
        else:
            R = box(evaluate(Q, -w))/P_at_minus(w)
            S = sum(m/(x-w) for m, x in zip(mass, X))
            # Worst residual factor times C at the two ends in q.
            cap = max((R*S).upper_abs(), (R*(S+C/w)).upper_abs())
            assert cap < F(993, 1000)
            print(f"Omitted j={j}, scaled residual factor <= {rounded(cap, 6, True)}.")
            lam = [v*R*(box(1)/(x-w)-S/C) for v, x in zip(c, X)]
        y = [lam[i] for i in (0, 1, 4)]
        assert sum(a.upper_abs()**2 for a in y) < F(94, 100)**2
        assert all(a.lo >= b for a, b in zip(y, base))
        assert sum(a.hi for a in y) <= sum(base)+2

    for i in range(4):  # i=3 is the base point itself
        assert sum((b+2*int(i == j))**2 for j, b in enumerate(base)) < F(185, 100)**2
    diffs = [X[0]-X[2], X[1]-X[3], X[4]-X[2]]
    assert sum(d*d for d in diffs) < F(46, 100)**2
    assert X[3]/X[2] < F(114, 100)
    assert F(185, 100)*F(46, 100)*F(114, 100) < 1
    print("All nine qubit preparations and all four-label mixtures certified.")
    print("All positive queries covered. No clipping or postselection.")


if __name__ == "__main__":
    Q, U, den, C = certificate()
    encodings(Q, U, den)
    bottom, top = 1/C, (1+eta)/C
    print("Common optimal worst-case absolute error")
    print("lower", rounded(bottom, 23))
    print("upper", rounded(top, 23, True))
