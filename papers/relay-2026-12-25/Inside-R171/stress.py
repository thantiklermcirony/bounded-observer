"""Exact checks on reversible uniaxial work and countermodels. Python standard library."""
from fractions import Fraction as Q
from itertools import permutations

half = Q(1, 2)
axes = tuple(tuple(Q(i == j) for j in range(3)) for i in range(3))
e, f, g = axes
zero = (Q(0),)*3


def add(*xs):
    return tuple(map(sum, zip(*xs)))


def mul(c, v):
    return tuple(c*t for t in v)


def dot(u, v):
    return sum(a*b for a, b in zip(u, v))


def cross(u, v):
    return tuple(u[i-2]*v[i-1]-v[i-2]*u[i-1] for i in range(3))


def chunks(xs):
    return [tuple(xs[i:i+3]) for i in range(0, len(xs), 3)]


def unpack(x):
    return x[:4], chunks(x[4:16]), chunks(x[16:])


def pack(q, k, v):
    return tuple(q)+sum(k+v, ())


def momentum(x):
    q, k, v = unpack(x)
    return add(*(mul(a, r) for a, r in zip(q, k)), cross(v[0], v[2]), cross(v[1], v[3]))


def shear(x):
    q, k, v = unpack(x)
    # Each triple holds scalar labels, then a column in (D_1,D_2,B_1,B_2).
    l = [(0, 1, (1, 0, 0, 0)), (2, 3, (0, 0, 1, 0)), (0, 2, (0, 2, 0, 0))]
    om = [add(*(mul(r[i], cross(k[a], k[b])) for a, b, r in l)) for i in range(4)]
    mid = [add(t, mul(half, u)) for t, u in zip(v, om)]
    qp = list(q)
    for a, b, (c, d, h, j) in l:
        w = add(*(mul(t, u) for t, u in zip((-h, -j, c, d), mid)))
        qp[a] += dot(k[b], w)
        qp[b] -= dot(k[a], w)
    for p in permutations(range(4)):
        a, b, c, d = p
        inv = sum(x > y for i, x in enumerate(p) for y in p[i+1:])
        qp[a] += Q((-1)**inv, 9)*dot(k[b], cross(k[c], k[d]))
    return pack(qp, k, [add(t, u) for t, u in zip(v, om)])


def contraction(x, n, t):
    q, k, v = unpack(x)
    return pack(mul(t, q),
                [tuple(a*t if i == n else a for i, a in enumerate(r)) for r in k],
                [tuple(a if i == n else a*t for i, a in enumerate(r)) for r in v])


def energy(x):
    y = shear(x)
    return Q(7, 13)+half*dot(y, y)


def grad(x):
    # Exact at degree <= 6.
    def increment(i, h):
        return energy(x[:i]+(x[i]+h,)+x[i+1:])
    return tuple(sum(c*(increment(i, h)-increment(i, -h)) for h, c in
                     [(1, 45), (2, -9), (3, 1)])/60 for i in range(len(x)))


def signal(u, b, n=0):
    w = [u[i+1]-u[i] for i in range(n, n+3)]
    return w[0]-(b+1/b)*w[1]+w[2]


def mixed():
    cnt = 0
    for h in [1, 2, 3]:
        q = tuple(map(Q, (2, -1, 3, h)))
        k = [e, f, g, add(e, mul(h, f), g)]
        s = add(*(mul(c, r) for c, r in zip(q, k)))
        v = [e, f, (Q(1), -s[2], s[1]), (Q(0), Q(1), -s[0])]
        x = pack(q, k, v)
        assert momentum(x) == momentum(shear(x)) == zero
        assert momentum(grad(x)) == zero
        z = pack(q, k, v[:3]+[add(v[3], e)])
        assert momentum(z) != zero and momentum(z) == momentum(grad(z)) == momentum(shear(z))
        for n in range(3):
            for b in (half, Q(2, 3), Q(4, 5)):
                a = [contraction(x, n, b**m) for m in range(4)]
                assert all(momentum(y) == zero and shear(y) == contraction(shear(x), n, b**m)
                           for m, y in enumerate(a))
                u = [energy(y)/b**m for m, y in enumerate(a)]
                assert signal(u, b) == 0
                wall = [t+5*b**(-m)+11-2*b**m for m, t in enumerate(u)]
                assert signal(wall, b) == 0
                cnt += 1
    print("Mixed scalar and gauge strokes", cnt, "exact balances with and without walls.")
    print("Exact flux on 3 resting and 3 moving preparations.")


def hidden():
    b = half
    eps = Q(1, 10**6)
    assert 1-eps*(216+4*44064) > 0

    def defect(k):
        return eps*max(0, 1-(3-6*k*k)**2)**9

    def series(k):
        return [(half*(k*t)**2-defect(k*t))/t for t in (b**n for n in range(12))]

    a = series(Q(1))
    assert all(signal(a, b, n) == 0 for n in range(9))
    k = Q(3, 4)
    u = series(k)
    delta = signal(u, b)
    assert delta == defect(k) > 0
    masked = [a+defect(k*b**m)/b**m for m, a in enumerate(u)]
    assert signal(masked, b) == 0
    print("Hidden interaction. Nine triples at initial gradient 1 agree.")
    print("Initial gradient 3/4. Residual", delta, "wall-masked residual", signal(masked, b))


def finite():
    count = 0
    for b in (Q(1, 3), half, Q(4, 5)):
        a = 1+b+1/b
        h = {m: sum(b**(i-j) for i in range(m+1) for j in range(m+1-i))
             for m in range(-2, 13)}
        r = [Q(2, 3)*b**(3*m)-Q(1, 3)*b**(5*m) for m in range(15)]
        u = [v+7*b**(-m)+11+13*b**m for m, v in enumerate(r)]
        for n in range(1, 13):
            estimate = -sum(h[m]*signal(u, b, m) for m in range(n))
            weights = [h[n], h[n-2]-a*h[n-1], h[n-1]]
            tail = dot(weights, r[n:n+3])
            assert estimate+tail == r[0]
            assert abs(tail) <= sum(abs(c)*b**(3*(n+i)) for i, c in enumerate(weights))
            count += 1
    print("Finite remainder identities and bounds", count)
    print("PASS")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    mixed()
    hidden()
    finite()
