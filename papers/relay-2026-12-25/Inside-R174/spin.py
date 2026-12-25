"""R174. Exact finite matrix checks and a finite-width lattice calculation.

Run with python -B spin.py (standard library only).
Realification embeds every Gaussian integer exactly as a real 2 by 2 block.
Rank reductions are rational. Only the last trigonometric check uses floats.
"""
from fractions import Fraction as F
from itertools import combinations
from math import cos, pi, sin


def mat(n, f):
    return tuple(tuple(f(i, j) for j in range(n)) for i in range(n))


def scale(a, x):
    return tuple(tuple(a * e for e in row) for row in x)


def plus(*terms):
    return tuple(tuple(map(sum, zip(*rows))) for rows in zip(*terms))


def times(x, y):
    yt = tuple(zip(*y))
    return tuple(tuple(sum(a * b for a, b in zip(r, c)) for c in yt) for r in x)


def comm(x, y):
    return plus(times(x, y), scale(-1, times(y, x)))


def anti(x, y):
    return plus(times(x, y), times(y, x))


def realify(r, b=None):
    n = len(r)
    if b is None:
        b = scale(0, r)
    return mat(2*n, lambda i, j: (r[i % n][j % n] if i//n == j//n else
                                  (1 if i >= n else -1) * b[i % n][j % n]))


def imag(x):
    n = len(x)//2
    return scale(-1, x[n:]) + x[:n]


def block(x, y):
    """Complex direct sum, with each operand already realified."""
    n, m = len(x)//2, len(y)//2

    def entry(i, j):
        a, b = divmod(i, n+m)
        c, d = divmod(j, n+m)
        if b < n and d < n:
            return x[n*a + b][n*c + d]
        if b >= n and d >= n:
            return y[m*a + b - n][m*c + d - n]
        return 0
    return mat(2*(n+m), entry)


def offdiag(x):
    n = len(x)//2
    return mat(4*n, lambda i, j: x[(i//(2*n))*n + i % n][(j//(2*n))*n + j % n]
               if i//n % 2 != j//n % 2 else 0)


def hermitian_basis(n):
    for s in range(n):
        yield realify(mat(n, lambda i, j: int(i == j == s)))
    for s, t in combinations(range(n), 2):
        e = mat(n, lambda i, j: int(i == s and j == t))
        et = tuple(zip(*e))
        yield realify(plus(e, et))
        yield realify(scale(0, e), plus(e, scale(-1, et)))


def flatten(matrices):
    return [v for a in matrices for row in a for v in row]


def rank(columns):
    pivots = {}
    for col in columns:
        r = {i: F(x) for i, x in enumerate(col) if x}
        while r:
            k = min(r)
            factor = r[k]
            if k not in pivots:
                pivots[k] = {i: x/factor for i, x in r.items()}
                break
            for i, x in pivots[k].items():
                y = r.get(i, 0) - factor*x
                if y:
                    r[i] = y
                else:
                    r.pop(i, None)
    return len(pivots)


def coefficients(m, a, q, c, d, b, h):
    """All coefficients of [H,Q] and twice J_i - 2(Bp + h)_i I."""
    n = len(m)
    identity = mat(n, lambda i, j: int(i == j))
    r = range(len(a))
    yield comm(m, q)
    for i in r:
        yield plus(comm(a[i], q), comm(m, c[i]))
        yield comm(a[i], c[i])
        for j in range(i):
            yield plus(comm(a[i], c[j]), comm(a[j], c[i]))
        yield plus(anti(a[i], q), scale(-2, imag(comm(m, d[i]))),
                   scale(-2*h[i], identity))
        for j in r:
            yield plus(anti(a[i], c[j]), scale(-2, imag(comm(a[j], d[i]))),
                       scale(-2*b[i][j], identity))


def check_space(name, m, a, intercept, expected):
    dim = len(a)
    r = range(dim)
    zero = scale(0, m)
    z = [zero]*dim
    b0 = mat(dim, lambda i, j: 0)
    h0 = [0]*dim

    def col(q=zero, c=z, d=z, b=b0, h=h0):
        return flatten(coefficients(m, a, q, c, d, b, h))

    ds, qs = [], []
    for f in hermitian_basis(len(m)//2):
        qs.append(col(q=f))
        for i in r:
            vec = [f if i == j else zero for j in r]
            qs.append(col(c=vec))
            ds.append(col(d=vec))
    hs = [col(h=[int(i == j) for j in r]) for i in r] if intercept else []
    bs = [col(b=mat(dim, lambda i, j: int(i == u and j == v))) for u in r for v in r]
    first = ds + qs + hs
    allcols = first + bs
    total = len(allcols) - rank(allcols)
    ans = total, len(ds) - rank(ds), total - (len(first) - rank(first))
    print(f"{name:37s} {len(allcols):3d} {ans[0]:4d} {ans[1]:4d} {ans[2]:4d}")
    assert ans == expected, (name, ans, expected)


def witness(m, a, q, c, b, h=None):
    z = [scale(0, m)] * len(a)
    assert not any(flatten(coefficients(m, a, q, c, z, b, h or [0]*len(a))))


def pencil_examples():
    print("Exact dimensions. D = pure divergence, B = image in B coordinates")
    print(f"{'class':37s} var  ker    D    B")
    i2 = realify(((1, 0), (0, 1)))
    x = realify(((0, 1), (1, 0)))
    y = realify(((0, 0), (0, 0)), ((0, -1), (1, 0)))
    z = realify(((1, 0), (0, -1)))
    assert times(x, y) == imag(z)
    i4 = block(i2, i2)
    t = [offdiag(s) for s in (x, y, z)]
    for j, k in ((0, 1), (1, 2), (2, 0)):
        assert anti(t[j], t[k]) == scale(0, i4)
        assert times(t[j], t[j]) == i4
    spins = [scale(-1, imag(times(t[j], t[k]))) for j, k in ((1, 2), (2, 0), (0, 1))]
    for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        assert times(spins[i], spins[i]) == i4
        assert comm(spins[i], spins[j]) == scale(2, imag(spins[k]))
        assert comm(spins[i], t[j]) == scale(2, imag(t[k]))
    a = (t[0], plus(t[0], scale(2, t[1])), t[2])
    mass = scale(3, block(i2, scale(-1, i2)))
    m = plus(mass, i4)
    g = ((1, 1, 0), (1, 5, 0), (0, 0, 1))
    witness(m, a, mass, a, g)
    check_space("oblique massive, offset 1", m, a, False, (4, 3, 1))
    check_space("tilt added to first direction", m, (plus(a[0], i4), *a[1:]),
                False, (3, 3, 0))
    check_space("extra mass term I tensor Z", plus(m, block(z, z)), a,
                False, (3, 3, 0))
    shifted = plus(mass, scale(-1, a[0]))
    witness(shifted, a, shifted, a, g, [-1, -1, 0])
    check_space("shifted, intercept forbidden", shifted, a, False, (3, 3, 0))
    check_space("shifted, neutral intercept allowed", shifted, a, True, (4, 3, 1))

    m2 = block(scale(3, z), scale(6, z))
    a2 = [block(s, scale(2, s)) for s in (x, y)]
    q2 = block(scale(12, z), scale(6, z))
    c2 = [block(scale(4, s), scale(2, s)) for s in (x, y)]
    witness(m2, a2, q2, c2, ((4, 0), (0, 4)))
    check_space("two squared speeds 1 and 4", m2, a2, False, (5, 4, 1))
    check_space("same with off-diagonal mixing", plus(m2, offdiag(i2)), a2,
                False, (2, 2, 0))
    print("Oblique squared frequencies minus mass squared, (1,1,0)/(1,-1,0): 8 / 4")
    for s, value in ((1, 8), (-1, 4)):
        v = plus(a[0], scale(s, a[1]))
        assert times(v, v) == scale(value, i4)
    print("Opposite unit momenta, weighted rate / energy rate:", 4 - 4, "/", 1 - 4)


def fock_examples():
    # Negative orbitals 0,1 occupied in the reference. Charge = occupation - 2.
    ref = 3
    pairs = [5, 6, 9, 10]
    charged = 7

    def elem(t, bra, ket):
        result = -(t[0][0] + t[1][1]) * (bra == ket)
        for j in range(4):
            if not (ket >> j) & 1:
                continue
            state = ket ^ (1 << j)
            for i in range(4):
                bit = 1 << i
                if state & bit or state | bit != bra:
                    continue
                crossings = ((ket % (1 << j)).bit_count() + (state % bit).bit_count())
                result += (-1)**crossings * t[i][j]
        return result

    def column(x, groups):
        parts = [x[:4], x[4:]]
        return [elem(t, b, k) for t in parts for g in groups for b in g for k in g]

    def study(groups):
        return 16 - rank([column(x, groups) for x in hermitian_basis(4)])

    neutral = [ref] + pairs
    ans = study([pairs, [ref]]), study([neutral]), study([neutral, [charged]])
    assert ans == (9, 1, 0)
    print("Bare Hermitian matrices invisible in four-orbital tomography")
    print("No vacuum-pair coherence / neutral / plus one charged reading:", *ans)


def lattice():
    k = pi/4
    w = pi/16
    eta = sin(2*w)/(2*w)*pi**2/(pi**2-4*w*w)
    current = lambda p: sin(p)*cos(p)
    centers = (k, k, -2*k, 0)
    assert sum(centers) == 0
    assert abs(sum(map(current, centers)) - 1) < 1e-14
    count = 4096
    total = 0.0
    norm = 0.0
    for j in range(count):
        d = w*(2*(j + 0.5)/count - 1)
        prob = (1 + cos(pi*d/w))/count
        norm += prob
        total += prob*sum(current(p+d) for p in centers)
    assert abs(total - eta) < 1e-12 and abs(norm-1) < 1e-12
    print("Lattice, k=pi/4, half-width pi/16, zero mean momentum")
    print(f"Rate: exact formula {eta:.10f}, midpoint quadrature {total:.10f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    pencil_examples()
    fock_examples()
    lattice()
