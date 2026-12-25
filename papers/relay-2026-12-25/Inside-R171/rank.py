"""Exact controls for Rank.md. Run with Python 3, assertions enabled."""

from fractions import Fraction as Q
from itertools import permutations
from random import Random


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def volume_square_jet(x, w):
    """Coefficients through h^2 of det Gram(x + h w)."""
    g = [[(dot(a, b), dot(u, b) + dot(a, v), dot(u, v))
          for b, v in zip(x, w)] for a, u in zip(x, w)]
    n = len(g)
    s0 = s1 = s2 = 0
    for p in permutations(range(n)):
        inv = sum(p[j] > p[i] for i in range(n) for j in range(i))
        f, d, t = (-1)**inv, 0, 0
        for i, j in enumerate(p):
            u, v, z = g[i][j]
            f, d, t = f*u, d*u + f*v, t*u + d*v + f*z
        s0, s1, s2 = s0+f, s1+d, s2+t
    return s0, s1, s2


def jet(x, w, lam=3):
    """Energy, directional derivative and directional second derivative."""
    D, dD, tD = volume_square_jet(x, w)
    Z, dZ, tZ = volume_square_jet(x[1:], w[1:])
    den = 1 + lam*Z
    h = Q(lam, 2)
    f = h*D/den
    d = (h*dD - lam*dZ*f)/den
    t = (h*tD - lam*(dZ*d+tZ*f))/den
    return (Q(sum(dot(a, a) for a in x), 2)-f,
            sum(dot(a, b) for a, b in zip(x, w))-d,
            sum(dot(b, b) for b in w)-2*t)


def row(m, i, a=1):
    return tuple(a if j == i else 0 for j in range(m))


def slot(m, s, i):
    return tuple(row(m, i if a == s else -1) for a in range(4))


def add(x, w):
    return tuple(tuple(u+v for u, v in zip(a, b)) for a, b in zip(x, w))


def scale(a, x):
    return tuple(tuple(a*t for t in r) for r in x)


def momentum(x):
    return tuple(dot(x[0], k) for k in x[1:])


def twelve(x):
    """Apply a charge-preserving orthogonal involution to 12 loads."""
    signs = ((1,1,1,1), (1,1,-1,-1), (1,-1,1,-1), (1,-1,-1,1))
    def entry(i, j):
        a, b = divmod(i, 4)
        c, d = divmod(j, 4)
        return Q(int(b == d), 3) + (int(a == c)-Q(1, 3))*Q(signs[b][d], 2)
    T = [[entry(i, j) for j in range(12)] for i in range(12)]
    for i in range(12):
        assert sum(T[i]) == 1
        for j in range(12):
            assert T[i][j] == T[j][i]
            assert dot(T[i], T[j]) == int(i == j)
    copies = [a for a in (1, Q(-1, 2), Q(-1, 2))]
    blank = scale(0, x)
    inputs = [tuple(tuple(2*a*t if b == l else 0 for t in v)
                    for l, v in enumerate(x)) for a in copies for b in range(4)]
    outputs = []
    for i, row_t in enumerate(T):
        result = blank
        for coeff, load in zip(row_t, inputs):
            result = add(result, scale(coeff, load))
        expected = tuple(tuple(copies[i//4]*signs[i%4][l]*t for t in v)
                         for l, v in enumerate(x))
        assert result == expected
        outputs.append(result)
    for group in (inputs, outputs):
        total = blank
        for load in group:
            total = add(total, load)
            assert not any(momentum(load))
        assert total == blank
        assert sum(jet(a, a, 0)[0] for a in group) == 21
    return sum(jet(a, a)[0] for a in outputs)-sum(jet(a, a)[0] for a in inputs)


def gradient(x):
    m = len(x[0])
    return tuple(tuple(jet(x, slot(m, a, i))[1] for i in range(m))
                 for a in range(4))


def rank(rows):
    a = [list(map(Q, r)) for r in rows]
    k = 0
    for j in range(len(a[0])):
        p = next((i for i in range(k, len(a)) if a[i][j]), None)
        if p is None:
            continue
        a[p], a[k] = a[k], a[p]
        for i in range(k+1, len(a)):
            c = a[i][j]/a[k][j]
            a[i] = [s-c*t for s, t in zip(a[i], a[k])]
        k += 1
    return k


def checks():
    # At q=0 the boost variation is delta q = sum_i eta_i k_i.
    ranks = []
    for m in range(1, 7):
        tangent = [row(4*m, j) for j in range(m, 4*m)]
        tangent += [row(m, j) + (0,)*(3*m) for j in range(3)]
        r = rank(tangent)
        assert r == 3*m+min(3, m)
        ranks.append((r, 4*m))
    print("Static + boost ranks / ambient dimension for 1..6 fields")
    print(*[f"{r}/{d}" for r, d in ranks])

    rng = Random(171)
    tests = hidden = 0
    for m in (4, 5):
        for n in range(16):
            x = tuple(tuple(rng.randint(-2, 2) for _ in range(m)) for _ in range(4))
            if n % 2:
                x = (tuple(a-2*b+c for a, b, c in zip(*x[1:])),) + x[1:]
            G = gradient(x)
            assert momentum(G) == momentum(x)
            tests += 1
            if rank(x) <= 3:
                assert G == x
                assert jet(x, x)[0] == jet(x, x, 0)[0]
                hidden += 1
            else:
                assert jet(x, x)[0] < jet(x, x, 0)[0]
    print(tests, "exact flux tests.", hidden, "rank-deficient loads match through first order.")

    # Three independent spatial gradients. The fourth field has a slow mode.
    z = (0,)*4
    k = tuple(row(4, i) for i in range(3))
    x = (z,)+k
    basis = [slot(4, a, i) for a in (0, 3) for i in range(4)]
    diag = [jet(x, w)[2] for w in basis]
    assert diag == [1, 1, 1, Q(1, 4), 1, 1, 1, 1]
    for i, w in enumerate(basis):
        for j in range(i):
            assert jet(x, add(w, basis[j]))[2] == diag[i]+diag[j]
    print("Rank-three background. Squared speeds", *[diag[i]*diag[i+4] for i in range(4)])

    # Add 4-r missing unit rows. The deficit starts at order h^(2*(4-r)).
    for r in range(4):
        for h in (Q(1, 5), Q(1, 3), Q(1, 2), Q(1)):
            y = (row(4, 3, h),)+tuple(row(4, j, 1 if j < r else h) for j in range(3))
            assert momentum(y) == (0, 0, 0)
            gap = jet(y, y, 0)[0] - jet(y, y)[0]
            assert gap == Q(3, 2)*h**(2*(4-r))/(1+3*h**(2*(3-r)))
    print("Rest paths verified for initial ranks 0..3. Leading powers 8, 6, 4, 2.")

    y = (row(4, 3, 2),) + k
    assert momentum(y) == (0, 0, 0)
    assert jet(y, y, 0)[0] == Q(7, 2) and jet(y, y)[0] == 2
    assert gradient(y)[0] == row(4, 3, Q(1, 2))
    for i in range(701):
        t = Q(i, 300)
        # Orthogonal optimal-shape bound for a fixed total gradient cost.
        deficit = Q(3, 2)*t**3*(7-3*t)/(1+3*t**3)
        assert deficit <= Q(3, 2) and (deficit == Q(3, 2)) == (t == 1)
    print("Rank-four resting load. Free energy 7/2, candidate 2, maximum deficit 3/2.")
    cost = twelve(y)
    assert cost == -Q(414, 67)
    print("Twelve copies. Conserved linear totals and momentum. Energy change", cost)
    # Uniform upper bounds on the analytic smoothing example. These are
    # inequalities on a full ball. No floating point square roots are used.
    lam, eps = Q(1, 100), Q(1, 1000)
    grad = eps**4/8
    curvature = 1-2*lam*grad-4*lam*3*7
    static = lam*(eps**4/16+7*grad)
    temporal = lam*(1-eps**4)/4
    assert curvature > Q(15, 100)
    assert static < Q(1, 10**14)
    # The alternative lower bound 7/4 - sqrt(3) exceeds this one.
    assert (Q(7, 4)-temporal)**2 > 3
    assert temporal > Q(249, 100000)
    print("Analytic smoothing. Static error at most", static)
    print("Pure temporal deficit at least", temporal)
    print("PASS")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    checks()
