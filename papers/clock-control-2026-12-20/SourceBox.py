"""Finite stream preparation and continuum alias. Exact checks, standard library."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import isqrt

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

I = range(4)
S = list(combinations_with_replacement(I, 2))
P = 1009
assert all(P % a for a in range(2, isqrt(P) + 1))


def rank(rows):
    # Fraction inputs may have denominators, all invertible modulo P here.
    pivots = {}
    for row in rows:
        v = [(a.numerator * pow(a.denominator, -1, P)) % P for a in row]
        for j in sorted(pivots):
            if v[j]:
                v = [(x - v[j]*z) % P for x, z in zip(v, pivots[j])]
        if any(v):
            j = next(j for j, x in enumerate(v) if x)
            m = pow(v[j], -1, P)
            pivots[j] = [(x*m) % P for x in v]
    return len(pivots)


def box(r):
    return list(product(range(-r, r+1), repeat=3))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def along(x, n, b):
    return tuple(z + n*v for z, v in zip(x, b))


def radius(x):
    return max(map(abs, x))


zero = (0, 0, 0)
V = [b for b in box(2) if dot(b, b) in (5, 8)]
H = [d for d in box(1) if any(d)]
assert (len(V), len(H)) == (36, 26)
menu = [(V[5*i % 36], H[((i+1)**3+i) % 26]) for i in range(25)]
assert len(set(b for b, d in menu)) == 25


def scatter(bits, enabled):
    if enabled and bits in ((1, 0, 0), (0, 1, 1)):
        return tuple(1-a for a in bits)
    return bits


def label(bits, U, q):
    store, forward, partner = bits
    return ((2*store+forward+partner)*U[0],
            *((forward-partner)*a for a in U[1:]), (forward-partner)*q)


# Propagate a single nonzero command digit along the three broadcast axes.
# At each launch sites along the completed axes fan out simultaneously.
held = {zero}
time = -30
for axis in range(3):
    bases = sorted(held)
    for tick in range(1, 10):
        for base in bases:
            for sign in (-1, 1):
                step = tuple(sign*int(k == axis) for k in range(3))
                x = along(base, tick, step)
                assert x not in held and radius(x) <= 9
                held.add(x)
    time += 9
assert held == set(box(9)) and time == -3
assert len({n % 37 for n in range(-30, 3)}) == 33
for mod in (3, 20):
    for a, b in product(range(mod), repeat=2):
        assert ((a+b) % mod - a) % mod == b
print("Broadcast from one site: 27 ticks,", len(held), "destinations including the origin.")


values, columns, selected, inverse_rows = [], [], [], []
packet_pairs = energy = samples = 0
cube = set(box(1))
times = (-1, 0, 1)
for i, (b, d) in enumerate(menu):
    r = isqrt(9-dot(b, b))
    U = tuple(Q(z, r) for z in (3, *b))
    q = (-1)**i
    assert U[0]**2 - dot(U[1:], U[1:]) == 1 and U[0] > 0
    assert tuple(v/U[0] for v in U[1:]) == tuple(Q(a, 3) for a in b)
    for bits in product(range(2), repeat=3):
        for enabled in (False, True):
            out = scatter(bits, enabled)
            assert scatter(out, enabled) == bits
            assert label(out, U, q) == label(bits, U, q)
    # Unit physical masses. The spatial current is the transported charge.
    val = [U[j]*U[k] for j, k in S] + [q*z for z in U]
    values.append(val)
    for j in (1, 2, 3):
        grad = [-U[j], *(U[0]*int(k == j) for k in (1, 2, 3))]
        assert dot(grad, U) == 0
        columns.append([x*y for x in val for y in grad])

    reads = {}
    for sign in (-1, 0, 1):
        at = {n: {} for n in times}
        filled = pair_total = 0
        for y in box(3):
            source = along(y, -3, b)
            assert source in held and radius(source) >= 3
            count = 10 + sign*dot(d, y)
            assert 1 <= count <= 19
            filled += 19-count
            pair_total += count
            for n in times:
                x = along(source, n+3, b)
                partner = along(source, -n-3, b)
                assert radius(x) <= 17 and 7 <= radius(partner) <= 17
                assert x not in at[n]
                at[n][x] = count
        assert (pair_total, filled) == (3430, 3087)
        if sign == 0:
            packet_pairs += pair_total
            energy += 2*U[0]*(pair_total + filled)
        # Collect all three samples using separate record lanes for each x.
        hub = {}
        for x in cube:
            lane = tuple(-z for z in x)
            assert along(x, 1, lane) == zero and lane not in hub
            hub[lane] = tuple(at[n][x] % 20 for n in times)
        for x, n in product(cube, times):
            count = hub[tuple(-z for z in x)][n+1]
            assert count == 10 + sign*(dot(d, x)-n*dot(d, b))
            reads[sign, x, n] = count
            samples += 1
    # Extract the actual spatial and temporal differences from the records.
    assert all(reads[s, zero, 0] == 10 for s in times)
    grad = [Q(reads[1, zero, 1]-reads[1, zero, -1], 6)]
    for j in range(3):
        z = tuple(int(k == j) for k in range(3))
        grad.append(Q(reads[1, z, 0]-reads[1, along(z, -2, z), 0], 2))
    w = (-dot(b, d), *(3*x for x in d))
    assert tuple(3*x for x in grad) == w and dot(grad, U) == 0
    # The number count is per coordinate volume. Divide by U^0 for proper density.
    v = [x/U[0] for x in val[:10]]
    selected.append([x*y for x in v for y in grad])
    for nu in I:
        row = []
        for j, k in S:
            a = grad[k] if j == nu else grad[j] if k == nu else 0
            row.extend(x*a for x in v)
        assert sum(row[11*k] for k in range(10)) == 0
        inverse_rows.append(row)

print("Initial neutral stores:", len(menu)*343*19, "energy excluding hardware:", energy)
print("Pairs launched per run:", packet_pairs, "recoil partners:", packet_pairs)
print("Forward counts at hub over three settings per channel:", samples)
ranks = (rank(values), rank(columns), rank(row[:40] for row in columns),
         rank(row[:10] for row in values), rank(selected), rank(inverse_rows))
assert ranks == (14, 51, 36, 10, 25, 99)
print("Modular ranks (values, joint gradients, stress gradients, stress, selected, inverse):", ranks)

# For l=w.X with u.w=0 and |z|^2=(U.X)^2-X.X in rest space,
# calculate the third derivative tensor of f=l |z|^2/10 at the event.
# Covectors are arrays and X is contravariant.
g = (1, -1, -1, -1)
for b, d in menu:
    r = isqrt(9-dot(b, b))
    U = tuple(Q(z, r) for z in (3, *b))
    w = (-dot(b, d), *(3*x for x in d))
    B = [[g[i]*U[i]*g[j]*U[j]-g[i]*int(i == j) for j in I] for i in I]
    def third(i, j, k):
        return (w[i]*B[j][k]+w[j]*B[i][k]+w[k]*B[i][j])/5
    for i, j in product(I, repeat=2):
        assert sum(U[k]*third(i, j, k) for k in I) == 0
    for k in I:
        assert -sum(g[i]*third(i, i, k) for i in I) == w[k]
print("All 25 compact-profile cubic jets have zero transport derivative and the requested source gradient.")
print("Finite free transport and a separate linearized continuum calculation. No field measurement.")
