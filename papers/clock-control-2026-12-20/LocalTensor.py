"""Exact checks for LocalTensor.md. Run python -B LocalTensor.py beside Plane.py."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from Plane import apply, bare, c

axes = range(3)
slots = [(i, j) for i in axes for j in axes if i <= j]
zero = (0, 0, 0)


def clean(a):
    return {k: v for k, v in a.items() if v}


def plus(*terms):
    r = defaultdict(int)
    for a in terms:
        for k, v in a.items():
            r[k] += v
    return clean(r)


def scale(a, factor):
    return {k: factor*v for k, v in a.items() if factor*v}


def pos(x, i, step):
    return x[:i] + (x[i]+step,) + x[i+1:]


def diff(a, i):
    return plus(*({pos(x, i, s): s*v for x, v in a.items()} for s in (1, -1)))


def divide(a, i):
    """Return quotient by y_i-y_i^-1 and remainder of degree 0 or 1."""
    q, r = defaultdict(int), defaultdict(int)
    for x, v in a.items():
        delta = x[i] % 2 - x[i]
        sign = 1 if delta > 0 else -1
        for offset in range(sign, delta, 2*sign):
            q[pos(x, i, offset)] -= sign*v
        r[pos(x, i, delta)] += v
    q, r = clean(q), clean(r)
    assert plus(diff(q, i), r) == a
    return q, r


def curl(v):
    return [plus(diff(v[k], j), scale(diff(v[j], k), -1))
            for i, j, k in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]]


def lift(u):
    assert not plus(*(diff(u[i], i) for i in axes))
    a, rem = divide(u[2], 0)
    b, rem = divide(rem, 1)
    assert not rem
    p, rem = divide(plus(u[0], diff(a, 2)), 1)
    assert not rem
    result = [scale(b, -1), a, p]
    assert curl(result) == list(u)
    return result


def transpose(m):
    return [list(row) for row in zip(*m)]


def radius(m):
    return max((abs(n) for row in m for entry in row
                for x in entry for n in x), default=0)


def parity(i, j):
    return tuple((int(i == k)+int(j == k)) % 2 for k in axes)


def double_curl(h):
    # -C h C^t
    rows = [curl(row) for row in h]
    return transpose([[scale(f, -1) for f in curl(col)] for col in transpose(rows)])


def factor(b):
    assert transpose(b) == b
    bound = max(1, radius(b))
    a = transpose([lift(col) for col in transpose(b)])
    assert radius(a) <= bound+1
    tr = plus(*(a[i][i] for i in axes))
    v = []
    for i in axes:
        elem, tr = divide(tr, i)
        v.append(elem)
    assert not tr
    a = [[plus(a[i][j], scale(diff(v[j], i), -1)) for j in axes] for i in axes]
    assert radius(a) <= bound+2
    unsym = [lift(row) for row in a]
    h = [[{} for j in axes] for i in axes]
    for i, j in slots:
        p = scale(plus(unsym[i][j], unsym[j][i]), Q(-1, 2))
        h[i][j] = h[j][i] = {x: u for x, u in p.items()
                              if tuple(n % 2 for n in x) == parity(i, j)}
    assert radius(h) <= bound+3
    assert double_curl(h) == b
    return h


def nullspace(cols):
    """Eliminate columns and track all right-null vectors over the rationals."""
    pivots = {}
    for j, col in enumerate(cols):
        a, b = col, {j: Q(1)}
        while a:
            i = min(a)
            if i not in pivots:
                t = Q(1, a[i])
                pivots[i] = (scale(a, t), scale(b, t))
                break
            c0, d = pivots[i]
            t = -a[i]
            a = plus(a, scale(c0, t))
            b = plus(b, scale(d, t))
        else:
            assert b[j] == 1 and not plus(*(scale(cols[k], w) for k, w in b.items()))
            yield b


def full_box(r):
    variables, cols = [], []
    for x in product(range(-r, r+1), repeat=3):
        for i, j in slots:
            z = tuple(2*t+u for t, u in zip(x, parity(i, j)))
            variables.append((i, j, z))
            col = {(b, pos(z, a, s)): s
                   for a, b in {(i, j), (j, i)} for s in (1, -1)}
            cols.append(col)
    count = 0
    for vec in nullspace(cols):
        b = [[{} for _ in axes] for _ in axes]
        for k, w in vec.items():
            i, j, z = variables[k]
            b[i][j][z] = b[j][i][z] = w
        h = factor(b)
        assert radius(h) <= 2*r+4
        count += 1
    print("Cell radius", r, "variables", len(cols), "kernel dimension", count,
          "all basis elements factored.")
    return count


def tensor_source(f):
    field = {((0,)+x, i+1, j+1): v for i, j in slots for x, v in f[i][j].items()}
    src = apply(bare, field)
    result = [[{} for _ in axes] for _ in axes]
    for (x, i, j), v in src.items():
        assert x[0] == 0 and i*j
        result[i-1][j-1][x[1:]] = result[j-1][i-1][x[1:]] = v
    assert double_curl(f) == result
    return result


def trace_witness():
    # Six independent qubits. Traceless and trace projections in the
    # ordered tensor pairing give the exact one-tick response and variances.
    for i, j in slots:
        x = [[{} for _ in axes] for _ in axes]
        x[i][j] = x[j][i] = {parity(i, j): 1}
        y = tensor_source(x)
        factor(y)
    print("Six unit inputs matched to the original complementary loops.")
    f = [[{zero: 1} if i == j else {} for j in axes] for i in axes]
    J = tensor_source(f)
    tr = plus(*(J[i][i] for i in axes))
    norm = sum(w*w for row in J for entry in row for w in entry.values())
    trnorm = sum(w*w for w in tr.values())
    assert (norm, trnorm) == (84, 168)
    # R/4 = (I - P_trace)/4 - P_trace/8.
    for i, j, k, l in product(axes, repeat=4):
        sym = Q(int(i == k and j == l)+int(i == l and j == k), 2)
        dim = int(i == j and k == l)
        pt = Q(dim, 3)
        assert 2*(sym-pt)/8 - 2*pt/16 == (sym - Q(dim, 2))/4
    # K_{11,T} on the axial projection and exact trace response.
    q = defaultdict(Q)
    for x, v in plus(J[0][0], scale(tr, Q(-1, 2))).items():
        assert not x[0] % 2
        q[x[0]//2] += v/4
    assert clean(q) == {-1: Q(1, 4), 0: Q(-1, 2), 1: Q(1, 4)}
    assert sum(i*i*v for i, v in q.items()) == Q(1, 2)
    Rj = [[plus(J[i][j], scale(tr, Q(-1, 2))) if i == j else J[i][j]
           for j in axes] for i in axes]
    assert not any(entry for row in tensor_source(Rj) for entry in row)
    var = Q(norm, 8)-Q(trnorm, 48)
    assert var == 7
    print("One-tick six-qubit example: trace variance", var,
          "and mixed second moment 1/2. Matched trace response vanishes.")


def axial_checks():
    # Multiplication by m^2 on a finite axial period. A missing zero-frequency
    # condition cannot hide a polynomial when L-1 is larger than 2R.
    m = {-1: -1, 0: 2, 1: -1}
    sq = {-2: 1, -1: -4, 0: 6, 1: -4, 2: 1}
    for R in range(9):
        for L in (2*R+1, 2*R+2, 2*R+3):
            cols = []
            for x in range(-R, R+1):
                v = defaultdict(int)
                for t, w in sq.items():
                    v[(x+t) % L] += w
                cols.append(clean(v))
            nullity = len(list(nullspace(cols)))
            assert nullity == int(L == 2*R+1)
        # General zero-sum additions to the forced constant.
        for j in range(-R, R+1):
            p = plus({0: Q(-1, 4)}, {j: 1}, {0: -1})
            q = plus(*({i+k: v*w for k, w in m.items()} for i, v in p.items()))
            assert sum(k*k*v for k, v in q.items()) == Q(1, 2)
            assert all(abs(k) <= R+1 for k in q)
    print("Axial interpolation: 27 range and period pairs, including alias controls.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    trace_witness()
    axial_checks()
    for r, dimension in enumerate((0, 15, 171)):
        assert full_box(r) == dimension
