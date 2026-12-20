"""Finite reciprocal shear web.  Run python -B HiddenMode.py (standard library)."""
from fractions import Fraction as R
from math import prod

N = 7
sites = range(N)


def dot(a, b):
    assert len(a) == len(b)
    return sum(x * y for x, y in zip(a, b))


def total(*vectors):
    assert len({len(x) for x in vectors}) == 1
    return list(map(sum, zip(*vectors)))


def times(t, x):
    return [t * v for v in x]


def lap(x):
    return [2 * x[i] - x[i - 1] - x[(i + 1) % N] for i in sites]


def unit(i):
    return [R(i == x) for x in sites]


zero = [R(0)] * N
e = unit(0)
h, m, z = range(3)
directed = [(1, 1, 0), (1, 0, 1), (0, 1, 0), (0, 0, 1)]
negative = [(0, 2, 0)] * 2 + [(0, 0, 2)]
positive = ([(1, -1, 0), (1, 0, -1), (2, 0, 0), (0, 1, 0), (0, 0, 1)] * 2
            + [(0, 0, 2)])
rows = [times(R(1, 4), row) for row in directed * 2 + negative + positive]
cols = list(zip(*rows))
assert len(rows) == 22
for a in range(3):
    for b in range(3):
        assert dot(cols[a], cols[b]) == int(a == b)


def embed(q):
    return [[dot(row, w) for row in rows] for w in zip(*q)]


def read(v):
    return [[dot(col, u) for u in v] for col in cols]


def coin(v):
    return [total(times(2, x), times(-1, y)) for x, y in zip(embed(read(v)), v)]


def shift(v):
    return [v[(i + 1) % N][4:8] + v[i - 1][:4] + times(-1, v[i][8:11])
            + v[i][11:] for i in sites]


def step(v):
    return shift(coin(v))


def reverse(v):
    return coin(shift(v))


def sq(v):
    return sum(dot(x, x) for x in v)


def stiffness(q, c, gaps):
    out = [times(R(1, 4), lap(x)) for x in q]
    for i, gap in enumerate(gaps, 1):
        out[0] = total(out[0], times(c, lap(q[i])))
        out[i] = total(out[i], times(c, lap(q[0])), times(gap, q[i]))
    return out


def energy(q, u, c, gaps):
    kq = stiffness(q, c, gaps)
    return sum(dot(d, d) + dot(y, b) for x, y, b in zip(q, u, kq)
               for d in [total(x, times(-1, y))]) / R(2)


# Check all projected basis preparations against the actual lane evolution.
c2 = R(1, 8)
gaps2 = [R(2), R(1)]
probes = []
for a in range(3):
    for x in sites:
        q0 = [unit(x) if i == a else zero for i in range(3)]
        v = embed(q0)
        u = step(v)
        w = reverse(v)
        assert reverse(u) == step(w) == v and sq(u) == sq(v) == 1
        q1 = [total(q, times(R(-1, 2), k))
              for q, k in zip(q0, stiffness(q0, c2, gaps2))]
        assert read(u) == read(w) == q1
        plus = [times(R(1, 2), total(b, d)) for b, d in zip(u, w)]
        assert plus == embed(q1)
        if a == h:
            p = sq(plus) - dot(q1[h], q1[h]) - dot(q1[m], q1[m])
            assert p == R(3, 128)
            probes.append((q1, read(step(u))[h]))

for x, (qx, two) in enumerate(probes):
    for y, (qy, _) in enumerate(probes):
        gram = (int(x == y) + two[y]) / R(2) - dot(qx[h], qy[h]) - dot(qx[m], qy[m])
        assert gram == dot(qx[z], qy[z]) == lap(lap(unit(x)))[y] / R(256)
print(f"Ring {N}, {len(rows)} lanes/site. All 21 port launches and 49 Gram entries verified.")
print(f"p = {p}. Forward reconstruction gives Z Z^T = L^2/256.")

# Signed pair, amplitudes stored in units of 1/sqrt(2).
v0 = embed([zero, times(-1, e), e])
v = w = v0
j = times(c2, lap(e))
for n in range(5):
    assert sq(v) == sq(w) == 2 and read(v) == read(w)
    if n < 2:
        assert read(v)[h] == zero
    elif n == 2:
        assert read(v)[h] == times(R(-1, 2), j)
    v, w = step(v), reverse(w)
print("Positive member, in units of 1/sqrt(2)")
print("j(0)     =", *j)
print("h(+-2)   =", *times(R(-1, 2), j))


def centered(x):
    return [(x[(i + 1) % len(x)] - x[i - 1]) / R(2) for i in range(len(x))]


def reconstruct_zero_mean(dx):
    # q[i+2] = q[i] + 2*dx[i+1] visits every site of an odd row.
    q = [R(0)] * N
    for i in range(0, 2 * (N - 1), 2):
        q[(i + 2) % N] = q[i % N] + 2 * dx[(i + 1) % N]
    return [u - sum(q) / N for u in q]


# r=2. Recover j from the mixed curvature change in the pair.
v2 = read(step(step(v0)))[h]
drift = centered(times(R(1, 2), v2))
assert reconstruct_zero_mean(times(-4, drift)) == j
assert not any(centered([(-1) ** i for i in range(8)]))
best = lap(e)
vmax = embed([zero, times(-1, best), best])
assert read(step(vmax))[h] == read(reverse(vmax))[h] == zero
gap_squared = (2 * c2 * lap(best)[0]) ** 2 / sq(vmax)
assert gap_squared == 8 * p == R(3, 16)
print("Mixed curvature recovery verified. Maximal squared source gap =", gap_squared)


# Check the higher-order reconstruction in the projected system.
def history(q, u, c, gaps, r):
    d = {0: q, 1: u}
    for sign in [1, -1]:
        for k in range(1 if sign == 1 else 0, r):
            n = sign * k
            d[n + sign] = [total(times(2, x), times(-1, y), times(-1, b))
                           for x, y, b in zip(d[n], d[n - sign], stiffness(d[n], c, gaps))]
    assert len({energy(d[n], d[n + 1], c, gaps) for n in range(-r, r)}) == 1
    return {n: qn[0] for n, qn in d.items()}


def apply_factor(d, mu):
    return {n: total(d[n + 1], d[n - 1], times(mu - 2, x), times(R(1, 4), lap(x)))
            for n, x in d.items() if n - 1 in d and n + 1 in d}


def recover(d, c, gaps):
    # Successively eliminate modes i>=1. After t steps each surviving y_i
    # has weight product_s (lambda_s - lambda_i).
    b = apply_factor(d, 0)
    weights = [R(1)] * len(gaps)
    for mu in gaps[1:]:
        b = {n: total(x, times(-sum(weights) * c * c, lap(lap(d[n]))))
             for n, x in apply_factor(b, mu).items()}
        weights = [w * (mu - gap) for w, gap in zip(weights, gaps)]
    assert all(w == 0 for w in weights[1:]) and weights[0] != 0
    return times(1 / weights[0], b[0])


for r in range(2, 9):
    gaps = [2 - R(i, r - 1) for i in range(r)]
    c = R(1, 8 * r)
    weights = [1 / prod(x - y for y in gaps if x != y) for x in gaps]
    q = [zero] + [times(t, e) for t in weights]
    u = [total(x, times(R(-1, 2), k)) for x, k in zip(q, stiffness(q, c, gaps))]
    d = history(q, u, c, gaps, r)
    assert all(d[k] == zero for k in range(1 - r, r))
    assert d[-r] == d[r] == times((-1) ** r * c / 2, lap(e))
    assert recover(d, c, gaps) == times(-c, lap(q[1])) != zero
    # Independent adjacent slices need not be even or normalized.
    q = [times(2 * i - 7, unit(i % N)) for i in range(r + 1)]
    u = [times(i + 4, unit((3 * i) % N)) for i in range(r + 1)]
    d = history(q, u, c, gaps, r)
    assert recover(d, c, gaps) == times(-c, lap(q[1]))
print("r = 2..8. First separation at radius r, recovery and energy verified.")
assert (1 - p) ** 127 < R(1, 20) < (1 - p) ** 126
print("No detections, fixed launch. (125/128)^127 < 1/20 < (125/128)^126.")


def scalar_source_visible(matrix):
    # h,m,u are scalar. Test whether j=m is identifiable by the two rows.
    u = [[R(x) for x in row] for row in matrix]
    assert all(dot(v, w) == int(i == k)
               for i, v in enumerate(u) for k, w in enumerate(u))
    plus, minus = u[0], [row[0] for row in u]
    d = dot(plus, minus)
    a, b = plus[h], minus[h]
    x, y = plus[m], minus[m]
    r00, r01, r11 = 1 - a*a - x*x, d - a*b - x*y, 1 - b*b - y*y
    assert (r00, r01, r11) == (plus[z]**2, plus[z]*minus[z], minus[z]**2)
    if r00 + r11 == 0:
        return x*x + y*y > 0
    return r11*x*x - 2*r01*x*y + r00*y*y > 0


assert scalar_source_visible([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
assert not scalar_source_visible([times(R(1, 25), row) for row in
                                  [[0, 15, 20], [15, 16, -12], [20, -12, 9]]])
print("General tick, scalar source. Cyclic permutation identifiable, mixed reflection ambiguous.")


def fit(matrix, rhs):
    """One exact solution, setting free entries to zero."""
    a = [row + [t] for row, t in zip(matrix, rhs)]
    pivots = []
    for k in range(len(rhs)):
        i = len(pivots)
        p0 = next((n for n in range(i, len(rhs)) if a[n][k]), None)
        if p0 is None:
            continue
        a[i], a[p0] = a[p0], a[i]
        a[i] = times(1 / a[i][k], a[i])
        for n, row in enumerate(a):
            if n != i and row[k]:
                a[n] = total(row, times(-row[k], a[i]))
        pivots.append(k)
    alpha = [R(0)] * len(rhs)
    for i, k in enumerate(pivots):
        alpha[k] = a[i][-1]
    assert [dot(row, alpha) for row in matrix] == rhs
    return alpha


# Forward transfers only. Use translation and evenness of the projected walk.
launch = embed([e, zero, zero])
target = embed([zero, times(-1, j), zero])
source_norm_sq = sq(target)
hh, hw = [], []
for lag in range(5):
    hh.append(read(launch)[h])
    hw.append(read(target)[h])
    launch, target = step(launch), step(target)
gaps_sq = []
for radius in range(3):
    indices = [(t, x) for t in range(-radius, radius + 1) for x in sites]
    matrix = [[hh[abs(t - s)][(x - y) % N] for s, y in indices] for t, x in indices]
    rhs = [hw[abs(t)][x] for t, x in indices]
    gaps_sq.append(4 * (source_norm_sq - dot(rhs, fit(matrix, rhs))))
assert gaps_sq == [R(3, 8), R(3, 16), 0]
print("Forward transfers, radii 0,1,2. Sharp squared gaps =", *gaps_sq)
