"""Exact examples for Tilt.md. Standard Python 3.8+, with no external data."""

from fractions import Fraction as Q
from math import isqrt


def check(ok, label):
    if not ok:
        raise AssertionError(label)


def add(*terms):
    out = {}
    for scale, values in terms:
        for key, value in values.items():
            out[key] = out.get(key, 0) + scale*value
    return {k: v for k, v in out.items() if v}


def outer(a, b):
    return {(i, j): x*y for i, x in a.items() for j, y in b.items()}


class Jet:
    """Value, gradient and full Hessian, using rational differentiation."""
    def __init__(self, value, d=None, h=None):
        self.v, self.d, self.h = Q(value), d or {}, h or {}

    def __add__(self, other):
        y = jet(other)
        return Jet(self.v+y.v, add((1, self.d), (1, y.d)),
                   add((1, self.h), (1, y.h)))

    __radd__ = __add__

    def __neg__(self):
        return self*(-1)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        y = jet(other)
        return Jet(self.v*y.v, add((y.v, self.d), (self.v, y.d)),
                   add((y.v, self.h), (self.v, y.h),
                       (1, outer(self.d, y.d)), (1, outer(y.d, self.d))))

    __rmul__ = __mul__

    def compose(self, value, first, second):
        return Jet(value, add((first, self.d)),
                   add((first, self.h), (second, outer(self.d, self.d))))

    def __truediv__(self, other):
        y = jet(other)
        return self*y.compose(1/y.v, -1/y.v**2, 2/y.v**3)

    def sqrt(self):
        a = Q(isqrt(self.v.numerator), isqrt(self.v.denominator))
        check(a > 0 and a*a == self.v, "positive rational square root")
        return self.compose(a, 1/(2*a), -1/(4*a**3))


def jet(x):
    return x if isinstance(x, Jet) else Jet(x)


def variables(values):
    return [Jet(x, {i: Q(1)}) for i, x in enumerate(values)]


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


# Six independent entries, diagonals first. Differentiate off-diagonal
# slots with weight 1/2 to recover the Frobenius matrix gradient.
slots = ((0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2))
weights = (1, 1, 1, 2, 2, 2)


def trace(x):
    return sum(x[:3])


def square(x):
    return sum(w*a*a for w, a in zip(weights, x))


def cross(a, b):
    """Polarized cofactor as mixed 2-by-2 minors."""
    def entry(x, i, j):
        return x[slots.index((min(i, j), max(i, j)))]

    out = []
    for i, j in slots:
        r, s = [p for p in range(3) if p != i]
        u, v = [p for p in range(3) if p != j]
        terms = sum(entry(x, r, u)*entry(y, s, v)-entry(x, r, v)*entry(y, s, u)
                    for x, y in ((a, b), (b, a)))
        out.append(Q((-1)**(i+j), 2)*terms)
    return out


def rank(rows):
    rows = [list(map(Q, row)) for row in rows]
    r = 0
    for j in range(len(rows[0])):
        i = next((i for i in range(r, len(rows)) if rows[i][j]), None)
        if i is None:
            continue
        rows[i], rows[r] = rows[r], rows[i]
        pivot = rows[r][j]
        for i in range(r+1, len(rows)):
            scale = rows[i][j]/pivot
            rows[i] = [a-scale*b for a, b in zip(rows[i], rows[r])]
        r += 1
    return r


def gravity(f, expected_t):
    """Check Data (2), with s=0 here, in all 27 input directions."""
    def gradient(start, direction=None):
        d = f.d if direction is None else f.h
        return [Q(d.get(i if direction is None else (i, direction), 0), w)
                for i, w in enumerate(weights, start)]

    a, b = gradient(0), gradient(6)
    for i in range(27):
        left = cross(b, gradient(0, i))
        right = cross(a, gradient(6, i))
        check(all(l-r == (expected_t if i == j else 0)
                  for j, (l, r) in enumerate(zip(left, right))),
              f"gravitational response in slot {i}")
    return rank([gradient(0, i) for i in range(6)])


level = (Q(0),)*3
tilt = (Q(1, 2), Q(-1, 2), Q(1, 4))
rods = (1, 2, 0)
axes = (1, 0, 0, 0, 1, 0, 0, 0, 1)


def inputs(u, x, y):
    z = variables(x+y+u+rods+axes)
    return z[:6], z[6:12], z[12:15], z[15:18], [z[i:i+3] for i in (18, 21, 24)]


def current(f, u, expected_t, consistent=True):
    """Evaluate Data (3) at q0=-f, including the clock tilt derivative."""
    j = [q-f.v*ui for q, ui in zip(rods, u)]
    d = lambda i: f.d.get(i, Q(0))
    rod = [sum(d(15+a)*d(18+3*a+i) for a in range(3)) for i in range(3)]
    total = [rod[i]+d(12+i) for i in range(3)]
    check(dot(j, j) > 0, "nonzero projection vector")
    check(1-dot(u, [d(i) for i in range(15, 18)]) != 0, "regular rod chart rate")
    balance = [2*h+expected_t*ji for h, ji in zip(total, j)]
    check((not any(balance)) == consistent, "expected consistency or control failure")
    return dot(j, rod)/dot(j, j), dot(j, total)/dot(j, j)


def base(x, y, q, k):
    # -R = 2 tr(Y)
    return (square(x)-trace(x)*trace(x)/2+2*trace(y)
            +sum(qi*qi+dot(ki, ki) for qi, ki in zip(q, k))/2)


def compare(u):
    x, y, U, q, k = inputs(u, (1, -1, 2, 1, 0, -2), (0, 1, 0, 2, -1, 0))
    v = dot(U, U)
    w = [a+Q(2, 3)*b for a, b in zip(x, y)]
    p = square(w)/2
    for qi, ki in zip(q, k):
        z = qi-dot(U, ki)
        p += z*z/(2*(1-v))+dot(ki, ki)/2
    check(gravity(p, 0) == 6, "translated full-rank zero branch")
    rods_only, full = current(p, u, 0)
    check(full == 0 and (u != level or rods_only == 1), "misleading rod test")

    e = base(x, y, q, k)
    consistent = e/(1+v).sqrt()
    beta = 1/(1+v.v)
    check(gravity(consistent, -2*beta) == 6, "Einstein comparison rank")
    _, projection = current(consistent, u, -2*beta)
    check(projection == beta, "tilted projection")
    check(gravity(e, -2) == 6, "uncompensated rank")
    current(e, u, -2, consistent=(u == level))
    print(f"PASS  |u|^2={v.v}. Zero branch projection {full} (rods alone {rods_only}),"
          f" Einstein projection {projection}.")


def fold(u, seed):
    # Q(diag(1,0,0)) = 1/2. Rod energy is four. Choose Y to hit the
    # prescribed E exactly but vary Y independently in the following jets.
    v0 = dot(u, u)
    target = seed+(1+seed**2)*2*seed*v0
    y0 = (target-Q(9, 2))/2
    x, y, U, q, k = inputs(u, (1, 0, 0, 0, 0, 0), (y0, 0, 0, 0, 0, 0))
    energy, v = base(x, y, q, k), dot(U, U)
    check(energy.v == target, "fold energy")

    def residual(a):
        return a+2*a*(1+a*a)*v-energy

    # Starting with the exact constant term, each Newton step doubles the
    # first missing degree. Two steps therefore recover the entire 2-jet.
    a = Jet(seed)
    for _ in range(2):
        a -= residual(a)/(1+(2+6*a*a)*v)
    error = residual(a)
    check(not (error.v or error.d or error.h), "implicit inverse to order two")
    root = (1+4*a*a*v).sqrt()
    f = (1+a*a)*root
    ge = 2*seed/root.v
    gee = 2/(root.v**3*(1+(2+6*seed**2)*v0))
    check(f.d.get(0, 0) == ge, "g_E")
    check(f.h.get((0, 0), 0) == gee+ge, "g_EE contribution to X11 Hessian")
    for i, ui in enumerate(u):
        check(f.d.get(12+i, 0) == -f.v*ge**2*ui, "fixed-energy tilt derivative")
    t = -2*ge**2
    r = gravity(f, t)
    current(f, u, t)
    check(r == (1 if seed == 0 else 6), "rank at and across the fold")
    if not seed:
        check(f.h[0, 0] == 2/(1+2*v0) > 0, "persistent rank-one pivot")
    return t, r


def main():
    for u in (level, tilt):
        compare(u)
    print("PASS  The uncompensated clock passes at level start and fails when tilted.")
    for u in (level, tilt):
        samples = [fold(u, Q(i, 2)) for i in (-1, 0, 1)]
        print(f"PASS  Fold at |u|^2={dot(u,u)}, xi=-1/2,0,1/2."
              f"  t = {', '.join(str(t) for t, _ in samples)}."
              f"  Ranks = {', '.join(str(r) for _, r in samples)}.")


if __name__ == "__main__":
    main()
