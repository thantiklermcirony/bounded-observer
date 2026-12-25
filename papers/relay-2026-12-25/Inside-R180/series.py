"""Formal layer-series replay. Python 3.10+, standard library only.
Coefficient ring Q[z,z^-1] with z=1/pi, and x=1/s for the outer series.
"""
from fractions import Fraction as Q
from functools import lru_cache


def check(ok):
    if not ok:
        raise AssertionError("layer-series check failed")


class Laurent:
    """Only monomials are divided out. Every such division is checked."""

    def __init__(self, p):
        if isinstance(p, Laurent):
            self.p = p.p
        elif isinstance(p, dict):
            self.p = {i: Q(v) for i, v in p.items() if v}
        else:
            self.p = {0: Q(p)} if p else {}

    def __bool__(self):
        return bool(self.p)

    def __eq__(self, other):
        return self.p == Laurent(other).p

    def __neg__(self):
        return Laurent({i: -v for i, v in self.p.items()})

    def __add__(self, other):
        p = dict(self.p)
        for j, v in Laurent(other).p.items():
            p[j] = p.get(j, 0) + v
        return Laurent(p)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        p = {}
        q = Laurent(other).p
        for i, v in self.p.items():
            for j, w in q.items():
                p[i+j] = p.get(i+j, 0) + v*w
        return Laurent(p)

    __rmul__ = __mul__

    def __truediv__(self, other):
        q = Laurent(other).p
        check(len(q) == 1)
        (j, w), = q.items()
        return Laurent({i-j: v/w for i, v in self.p.items()})

    def rational(self):
        check(set(self.p) <= {0})
        return self.p.get(0, Q(0))

    def __str__(self):
        terms = []
        for i, v in sorted(self.p.items()):
            suffix = "" if i == 0 else "*z" if i == 1 else f"*z^{i}"
            terms.append(str(v) + suffix)
        return " + ".join(terms).replace("+ -", "- ") or "0"


one = Laurent(1)
zero = Laurent(0)
z = Laurent({1: 1})


@lru_cache(None)
def C(l):
    check(l >= 2)
    if l == 2:
        return one/2
    if l == 3:
        return z
    return C(l-2)*Q(l-3, l-2)


def reciprocal(a):
    """Output 1/a with the same list length (ordinary Taylor coefficients)."""
    if not a:
        return []
    g = [one/a[0]]
    for n in range(1, len(a)):
        total = sum((a[j]*g[n-j] for j in range(1, n+1) if a[j] and g[n-j]), zero)
        g.append(-g[0]*total)
    return g


def next_outer(child, edge):
    """Add one parent, keeping all orders through the input truncation."""
    mass2, spring, speed = edge
    check(min(edge) > 0)
    n = len(child)-1
    # 1/f_child=x^2*g. Need g through degree n-1 only.
    g = reciprocal(([one, zero] + child)[:n])
    den = [one/spring] + [C(j+2)*v/speed for j, v in enumerate(g)]
    r = reciprocal(den)
    r[0] = r[0]+mass2
    return r


def forward(edges, end_mass2, n):
    """Return coefficients of f_0-s^2 from x^0 through x^n."""
    check(end_mass2 > 0 and n >= 0)
    r = [Laurent(end_mass2)] + [zero]*n
    for e in reversed(edges):
        r = next_outer(r, e)
    return r


class Incomplete(Exception):
    """Insufficient order for a stopping decision."""


def inverse(r):
    """Receives only the coefficients. There is no depth input."""
    edges = []
    while True:
        if len(r) < 2:
            raise Incomplete
        h = r[0].rational()
        a = -r[1].rational()
        if a == 0:
            check(h > 0 and all(not x for x in r[1:]))
            return edges, h
        if len(r) < 3:
            raise Incomplete
        b = r[2].rational()
        check(a > 0 and b > 0)
        spring = a*a/b
        speed = a**3/(2*b*b)
        check(h > spring)
        edges.append((h-spring, spring, speed))
        # First coefficient of 1/(R-m^2) is 1/spring. Drop it.
        s = reciprocal([Laurent(spring)]+r[1:])[1:]
        g = [v*speed/C(j+2) for j, v in enumerate(s)]
        check(g[:2] == [one, zero])
        r = reciprocal(g)[2:]


def difference(edges, new_spring, new_speed):
    """Predicted first coefficient in the deeper minus shallower model."""
    ans = Laurent(-new_spring**2/(2*new_speed))
    for j, (_, spring, speed) in enumerate(reversed(edges), start=1):
        ans = ans*C(3*j+2)*spring**2/speed
    return ans


def test(edges, mass2, spring, speed):
    n = 3*len(edges)+1
    check(0 < spring < mass2)
    r = forward(edges, mass2, n)
    check(inverse(r) == (edges, mass2))
    longer = edges+[(mass2-spring, spring, speed)]
    t = forward(longer, Q(7, 3), n+3)
    check(inverse(t) == (longer, Q(7, 3)))
    check(t[:n] == r[:n])
    d = t[n]-r[n]
    check(bool(d) and d == difference(edges, spring, speed))
    try:
        inverse(r[:n])
    except Incomplete:
        pass
    else:
        raise AssertionError("short input incorrectly decided the depth")
    # For the actual point resolvent 1/f_0 there are four more powers.
    p = [zero, zero] + reciprocal([one, zero]+r)
    q = [zero, zero] + reciprocal([one, zero]+t)
    check(p[:n+4] == q[:n+4] and q[n+4]-p[n+4] == -d)
    return r, d


def replay():
    check(C(4) == Q(1, 4) and C(5) == Q(2, 3)*z and C(8) == Q(5, 32))
    for ell in range(2, 52):
        check(C(ell)*C(ell+1) == z/(2*(ell-1)))
    print("z=1/pi formal. Consecutive integral products verified for ell=2..51.")
    for d in range(9):
        edges = [(Q(2), Q(1), Q(1))]*d
        r, diff = test(edges, Q(2), Q(1), Q(1))
        print("Depth", d, "| first mismatch x^"+str(3*d+1), "| deeper minus shallower", diff)
        if d == 3:
            check(diff == Q(-4, 189)*z*z)
            print("Depth three unit-spring example R_0 through x^4:", ", ".join(map(str, r[:5])))
    for d in range(1, 7):
        edges = [(Q(j+2, j+1)**2, Q(j+3, j+2), Q(j+2, 3)) for j in range(d)]
        r, diff = test(edges, Q(5, 2), Q(4, 5), Q(5, 7))
        # Supplying three additional coefficients also preserves recovery.
        check(inverse(forward(edges, Q(5, 2), 3*d+4)) == (edges, Q(5, 2)))
    print("Unequal rational parameters, depths 1..6, recovered without depth input.")
    print("Every case matches a deeper positive model one order short.")
    print("All checked point resolvents first differ four powers later.")
    print("PASS. Formal coefficients only. Lengths are absent from the power series.")


if __name__ == "__main__":
    replay()
