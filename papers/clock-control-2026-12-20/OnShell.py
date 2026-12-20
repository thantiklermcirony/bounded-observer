"""Rational mass, vertex and phase checks. Python 3, standard library."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import isqrt

zero = (Q(0), Q(0))
rest = (Q(1), Q(0))


def add(u, v):
    return tuple(x+y for x, y in zip(u, v))


def mul(a, u):
    return tuple(a*x for x in u)


def square(u):
    return u[0]**2 - u[1]**2


def verify(edges):
    # Each individual momentum has positive energy, even when subtracted.
    vertices = defaultdict(lambda: (*zero, 0))
    for n, o, p, l, c, m2 in edges:
        assert isinstance(n, int) and p[0] > 0 and l > 0 and square(p) == m2
        for x, k in ((o, -n), (add(o, mul(l, p)), n)):
            vertices[x] = add(vertices[x], mul(k, (*p, c)))
    assert not any(any(v) for v in vertices.values())
    for i, j in combinations_with_replacement(range(2), 2):
        for k in (None, 0, 1):
            assert sum(n*l*p[i]*p[j]*(1 if k is None else o[k]+l*p[k]/2)
                       for n, o, p, l, _, _ in edges) == 0
    for i in range(2):
        assert sum(n*c*l*p[i] for n, _, p, l, c, _ in edges) == 0


def bundle(o, p, sign):
    a = isqrt(int(square(p)))
    assert a*a == square(p)
    if a == 0:
        return (sign, o, p, Q(1), 0, 0)
    return (sign*a, o, mul(Q(1, a), p), Q(a), 0, 1)


def four(x, y):
    p = add(x, y)
    return [bundle(zero, add(p, y), 1), bundle(y, x, 1),
            bundle(zero, y, -1), bundle(p, y, -1),
            bundle(zero, p, -1), bundle(y, p, -1)]


def mark(o, v, d, sign, charge=1, mass=Q(3, 2)):
    # b particles of mass a/b vs a particles of mass 1, rest duration d.
    a, b = mass.numerator, mass.denominator
    return [(sign*b, o, mul(mass, v), d/mass, charge, mass**2),
            (-sign*a, o, v, d, 0, 1)]


def signal(edges):
    # A_1=X^0 and a competing squared-charge rate c^2 p^0.
    field = rival = Q(0)
    for n, o, p, l, c, _ in edges:
        field += n*l*c*p[1]*(o[0]+l*p[0]/2)
        rival += n*l*c*c*p[0]
    return field, rival


def routed_mark(x, y, o, d, sign):
    p = add(x, y)
    local = [(16, zero, mul(Q(1, 16), add(p, y)), Q(16), 1, 2),
             bundle(y, x, 1), bundle(zero, y, -1), bundle(p, y, -1),
             bundle(zero, p, -1), bundle(y, p, -1)]
    return [(sign*n, add(o, mul(d, start)), k, d*l, c, m2)
            for n, start, k, l, c, m2 in local]


def run():
    for x, y in (((Q(61), Q(60)), mul(7, rest)), ((Q(24), Q(24)), rest)):
        net = four(x, y)
        verify(net)
        print("Neutral squared masses x,y,x+y,x+2y:",
              *(square(p) for p in (x, y, add(x, y), add(x, mul(2, y)))))

    # Three replacements form one closed comparison, including every charge.
    x, y = (Q(10), Q(8)), mul(7, rest)
    z = (x[0], -x[1])
    def boost(p):
        t, s = p
        return ((25*t-7*s)/24, (25*s-7*t)/24)
    d, f = Q(5, 9), Q(7, 18)
    u = mul(d, add(x, mul(2, y)))
    v = mul(f, add(z, mul(2, y)))
    assert add(u, v) == boost(add(x, mul(2, y)))
    relay = (routed_mark(x, y, zero, d, 1) + routed_mark(z, y, u, f, 1)
             + routed_mark(boost(x), boost(y), zero, Q(1), -1))
    verify(relay)
    field, _ = signal(relay)
    assert field == 8*(u[0]*v[1]-u[1]*v[0])
    print(f"16 charges of squared mass 2 with neutral bundles 6,7,15. Flux = {field}")

    # A failed variant in two spatial coordinates. Both proposed composites
    # have unit mass, yet the bend cannot turn one into the other freely.
    r0=(Q(1,2), Q(1,2), Q(0))
    q1=(Q(1,2),-Q(1,2), Q(0))
    q2=(Q(1),Q(0),Q(1))
    def sq3(k):
        return k[0]**2-k[1]**2-k[2]**2
    p1,p2=[tuple(a+b for a,b in zip(r0,k)) for k in (q1,q2)]
    assert all(sq3(k)==0 for k in (r0,q1,q2)) and sq3(p1)==sq3(p2)==1
    error=tuple(a-b for a,b in zip(p1,p2))
    assert error==(-Q(1,2),-Q(1,2),-1)
    print('Failed independent bend, incoming minus outgoing:', *(str(x) for x in error))

    # A second match using null rays.
    r, q = (Q(1, 2), Q(1, 2)), (Q(1, 2), Q(-1, 2))
    p = add(r, q)
    relay = [(1, zero, add(p, q), Q(1), 0, 2), bundle(q, r, 1),
             bundle(zero, q, -1), bundle(p, q, -1),
             bundle(zero, p, -1), bundle(q, p, -1)]
    verify(relay)
    print("Squared mass 2 matched by two unit masses and null rays.")

    u, v = (Q(5, 4), Q(3, 4)), (Q(5, 4), Q(-3, 4))
    assert add(u, v) == mul(Q(5, 2), rest)
    for d in (Q(1), Q(1, 2), Q(1, 4)):
        triangle = (mark(zero, u, d, 1) + mark(mul(d, u), v, d, 1)
                    + mark(zero, rest, d*Q(5, 2), -1))
        verify(triangle)
        field, rival = signal(triangle)
        assert field == d*d*(u[0]*v[1]-u[1]*v[0]) and rival == 0
        print(f"d={d}  two-charge flux={field}")
    pair = mark(zero, u, Q(1), 1) + mark(zero, u, Q(1), -1, 2, Q(2))
    verify(pair)
    field, rival = signal(pair)
    assert field == 0 and rival == -2*u[0]
    print(f"Two singles minus one double for charge squared = {rival}")
    print("All mass shells, signed vertices, affine metric and constant charge checks passed.")
    print("Finite kinematic examples. No measurement or general field derivation checked.")


if __name__ == "__main__":
    run()
