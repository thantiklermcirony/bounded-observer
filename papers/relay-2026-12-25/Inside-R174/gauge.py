"""Exact finite examples for Gauge.md. Run with python -B gauge.py."""
from fractions import Fraction as Q
from itertools import product


def t(a):
    return [list(row) for row in zip(*a, strict=True)]


def scale(x, a):
    return [[x*y for y in row] for row in a]


def add(*args):
    return [[sum(entries) for entries in zip(*rows, strict=True)]
            for rows in zip(*args, strict=True)]


def sub(a, b):
    return add(a, scale(-1, b))


def mul(a, *args):
    for b in args:
        cols = t(b)
        assert len(a[0]) == len(cols[0])
        a = [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in a]
    return a


def kron(a, b):
    return [[x*y for x in ar for y in br] for ar in a for br in b]


def diag(*entries):
    return [[x if i == j else 0 for i in range(len(entries))]
            for j, x in enumerate(entries)]


def eye(n):
    return diag(*([1]*n))


def block(a, b, c, d):
    return [r+s for r, s in zip(a+c, b+d, strict=True)]


def rank(a):
    a = [[Q(x) for x in row] for row in a]
    r = 0
    for i in range(len(a[0])):
        p = next((j for j in range(r, len(a)) if a[j][i]), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        a[r] = [x/a[r][i] for x in a[r]]
        for j in range(r+1, len(a)):
            if a[j][i]:
                a[j] = [x-a[j][i]*y for x, y in zip(a[j], a[r])]
        r += 1
    return r


def maximum(a):
    return max(abs(x) for row in a for x in row)


def jmat(s):
    z, i = scale(0, eye(s)), eye(s)
    return block(z, i, scale(-1, i), z)


def k(n, s):
    x, y, z = n
    return kron([[0, z, -y], [-z, 0, x], [y, -x, 0]], jmat(s))


def combine(n, blocks):
    return add(*(scale(x, b) for x, b in zip(n, blocks, strict=True)))


axes = eye(3)
directions = axes + [[1, 1, 0], [1, 0, 1], [0, 1, 1]]


def residuals(m, f, g):
    """Dipole equations on constrained variations v=K(n)y, including cross terms."""
    s = len(m)//6
    ks = [k(u, s) for u in axes]
    xs = [sub(mul(m, ki, f), k(gu, s)) for ki, gu in zip(ks, t(g))]
    dipole, radial = 0, 0
    for n in directions:
        kn, xn = k(n, s), combine(n, xs)
        un = sub(t(xn), xn)
        radial = max(radial, maximum(mul(kn, xn, kn)))
        for ki, xi in zip(ks, xs):
            err = mul(sub(mul(ki, un), mul(kn, xi)), kn)
            dipole = max(dipole, maximum(err))
    return radial, dipole, max(map(maximum, xs))


def check_symbol(m, g, s, include_entire=True):
    for n in directions + [[1, -1, 0], [2, -3, 7]]:
        kn = k(n, s)
        a = mul(kn, m)
        d = mul([n], g, t([n]))[0][0]
        # K(n) spans the transverse plane. Full-space squaring would be false.
        if include_entire:
            assert mul(a, a, kn) == scale(d, kn)
        else:
            for idx, c in [(0, 1), (1, 2)]:
                for label in [idx, idx+2]:
                    v = mul(kn, kron(eye(3), t([eye(4)[label]])))
                    assert mul(a, a, v) == scale(d*c*c, v)


def shear(x):
    r = [[x, x], [x, -x]]
    return block(eye(2), r, r, add(eye(2), mul(r, r)))


def epsilon(i, j, l):
    return (j-i)*(l-i)*(l-j)//2


def cubic_check():
    # Real part of the complex volume form on three gauge pairs.
    def theta(i, j, l):
        phase = (1, 0, -1, 0)[i//3+j//3+l//3]
        return phase*epsilon(i % 3, j % 3, l % 3)

    tensor = []
    for i, a in product(range(3), range(6)):
        spatial = [[epsilon(i, j, l) for l in range(3)] for j in range(3)]
        label = [[theta(a, b, c) for c in range(6)] for b in range(6)]
        tensor.append(kron(spatial, label))
    for idx, l in enumerate(tensor):
        assert t(l) == l
        for u in axes:
            ku = k(u, 3)
            # Coefficient linear in the plateau about M=F=I.
            x1 = add(mul(l, ku), mul(ku, l), combine(ku[idx], tensor))
            assert maximum(x1) == 0
    l, k1 = tensor[0], k(axes[0], 3)
    for u in axes[1:]:
        i = u.index(1)
        lk = mul(l, k(u, 3))
        assert maximum(lk[:6*i]+lk[6*i+6:]) == 0
    # The other two planes force Q=0. The first plane then fails.
    x2 = mul(l, k1, l)
    assert maximum(x2[6:]) == 1
    print("Three-pair determinant, all 18 basis loads and three rows")
    print("  linear coefficient = 0, second-order obstruction =", maximum(x2[6:]))


def main():
    if not __debug__:
        raise SystemExit("Enable Python assertions.")
    h = [[2, 1, 0], [1, 2, 0], [0, 0, 1]]
    g = [[2, -1, 0], [-1, 2, 0], [0, 0, 3]]
    assert mul(h, g) == scale(3, eye(3))
    for a in [0, Q(1, 3), -1]:
        s = shear(a)
        assert mul(s, jmat(2), s) == jmat(2)
        m = kron(h, s)
        assert residuals(m, m, g) == (0, 0, 0)
        check_symbol(m, g, 2)
    r = rank(sub(shear(Q(1, 3)), shear(0)))
    assert r == 4
    print("Two gauge pairs, oblique chart, three scalar settings")
    print("  rank of label change =", r, "of 4")
    print("  radial, dipole, full matrix residuals = 0 0 0")
    print("  squared frequencies for (1,1,0) and (1,-1,0) =",
          *(mul([n], g, t([n]))[0][0] for n in ([1, 1, 0], [1, -1, 0])))

    s0 = diag(1, 2, 1, 2)
    for a in [1, 3]:
        s, f = diag(a, 2, Q(1, a), 2), diag(a, Q(1, 2), Q(1, a), Q(1, 2))
        assert maximum(mul(sub(s, s0), jmat(2), sub(f, s))) == 0
        assert residuals(kron(h, s), kron(h, f), g) == (0, 0, 0)
        check_symbol(kron(h, s), g, 2, include_entire=False)
    print("One varying pair and one independent pair")
    print("  dipole residual = 0, squared speed ratios = 1 4, weights = 1 1/4")

    # Constrain the correction by the reference setting M=I and G=I.
    # Then F=M would be required at this second setting.
    m = kron(eye(3), diag(2, 1))
    err = residuals(m, m, eye(3))
    assert err[1] > 0
    print("Second setting with only electric cost doubled")
    print("  maximum dipole residual =", err[1])

    tilt = scale(Q(1, 2), k([0, 0, 1], 1))
    err = residuals(add(eye(6), tilt), sub(eye(6), tilt), diag(1, 1, Q(3, 4)))
    assert err[0] == 0 and err[1] > 0
    print("Tilted candidate, six normal directions")
    print("  radial residual =", err[0], "but full dipole residual =", err[1])

    s0 = diag(2, Q(1, 2), 2, Q(1, 2))
    d = scale(Q(3, 2), diag(-1, 1, -1, 1))
    z = scale(0, eye(2))
    for ch, sh in [(1, 0), (Q(5, 4), Q(3, 4))]:
        p = block([[ch, sh], [sh, ch]], z, z, [[ch, -sh], [-sh, ch]])
        assert mul(t(p), jmat(2), p) == jmat(2)
        assert mul(t(p), d, p) == d
        s = mul(t(p), s0, p)
        assert mul(s, jmat(2), add(s, d)) == jmat(2)
        assert residuals(kron(eye(3), s), kron(eye(3), add(s, d)), eye(3)) == (0, 0, 0)
        n_change = maximum(sub(mul(s, jmat(2), s), mul(s0, jmat(2), s0)))
        assert n_change == Q(15, 4)*ch*sh
    dp = block([[0, 1], [1, 0]], z, z, [[0, -1], [-1, 0]])
    ds = add(mul(t(dp), s0), mul(s0, dp))
    w = kron([axes[2]], [eye(4)[3]])
    v = kron([axes[1]], [eye(4)[0]])
    y = mul(w, kron(eye(3), ds), k(axes[0], 2), kron(eye(3), d), t(v))[0][0]
    assert y == Q(15, 4)
    print("Varying species basis, two frozen settings")
    print("  dipole residual = 0, local scalar variation =", y)
    print("  maximum change of S J S =", n_change)
    delta = Q(1, 10)
    bound = 2*delta*(2+8+delta)
    assert bound == Q(101, 50) < n_change == Q(225, 64)
    print("  allowed change with spectral error 1/10 at each setting <=", bound)

    cubic_check()

    for a, dx, by in product([1, 2], [0, 3, -1], [0, Q(4, 5)]):
        # D=(dx,1,0), B=(1,by,1), coefficient of D cross B.
        d2, b2, db = dx*dx+1, 2+by*by, dx+by
        assert (a+b2)*(Q(1, a)+d2)-db**2 == (1+a*d2)*(1+b2/Q(a))-db**2
    b, radius = Q(3, 4), Q(5, 4)
    assert radius**2 == 1+b*b
    dd = [radius, radius, 1/radius]
    bb = [1/radius, 1/radius, 1/radius**3]
    # Spatial index first, then the pair of field labels.
    m = diag(*(x for pair in zip(dd, bb) for x in pair))
    kn = k(axes[0], 1)
    assert mul(kn, m, kn, m, kn) == scale(Q(16, 25), kn)
    print("Nonlinear Born-Infeld control, B=(0,0,3/4)")
    print("  unit scalar speed squared, transverse gauge speed squared = 1 16/25")


if __name__ == "__main__":
    main()
