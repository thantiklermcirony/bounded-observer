"""Exact work and source tests. Python 3 standard library, no external inputs."""
from itertools import combinations, combinations_with_replacement as pairs, product

D = range(4)
slots = list(pairs(D, 2))
g = (1, -1, -1, -1)


def rank(rows):
    """Rank modulo 1009. Every pivot gives a lower bound over the rationals."""
    basis = {}
    for z in rows:
        x = [v % 1009 for v in z]
        while any(x):
            i = next(j for j, a in enumerate(x) if a)
            if i not in basis:
                f = pow(x[i], -1, 1009)
                basis[i] = [(v*f) % 1009 for v in x]
                break
            x = [(a-x[i]*b) % 1009 for a, b in zip(x, basis[i])]
    return len(basis)


def carriers():
    for i in range(1, 26):
        a, b, c, d, e, f = [i**j % 29 - 14 for j in range(1, 7)]
        s = a*a + b*b + c*c
        r = 1024 - s
        u = (1024+s, 64*a, 64*b, 64*c)
        w = (-64*(a*d+b*e+c*f), u[0]*d, u[0]*e, u[0]*f)
        assert sum(g[j]*u[j]**2 for j in D) == r*r and r > 0
        assert sum(u[j]*w[j] for j in D) == 0
        yield u, w, (-1)**(i-1)*r


def beams():
    for u, w, qr in carriers():
        yield [u[j]*u[k] for j, k in slots], w


values, gradients = [], []
for u, w, qr in carriers():
    values.append([u[j]*u[k] for j, k in slots] + [qr*x for x in u])
    for i in (1, 2, 3):
        derivative = [-u[i]] + [u[0]*int(i == j) for j in (1, 2, 3)]
        assert sum(x*y for x, y in zip(u, derivative)) == 0
        gradients.append([x*y for x in values[-1] for y in derivative])
assert rank(values) == 14 and rank(gradients) == 51
assert rank(row[:40] for row in gradients) == 36
print("Rational streams: 25. Values 14. Joint gradients 51. Stress gradients 36.")


def restrictions():
    for v, w in beams():
        for nu in D:
            row = []
            for i, j in slots:
                a = (w[i] if j == nu else 0) + (w[j] if i == nu and i != j else 0)
                row.extend(a*x for x in v)
            assert sum(row[11*k] for k in range(10)) == 0
            yield row


assert rank(v for v, w in beams()) == 10 and rank(restrictions()) == 99
print("Source changes: 25. Stress span 10. Inverse constraints rank 99.")


antisym = list(combinations(D, 2))


def curvature(k, h):
    def q(a, b, c, d):
        return (k[a]*k[c]*h[b][d] - k[b]*k[c]*h[a][d]
                - k[a]*k[d]*h[b][c] + k[b]*k[d]*h[a][c])
    values = [q(*i, *j) for i, j in pairs(antisym, 2)]
    ric = [[sum(g[a]*q(a, i, a, j) for a in D) for j in D] for i in D]
    scalar = sum(g[i]*ric[i][i] for i in D)
    # Twice the Einstein tensor with both indices up.
    ein = [2*g[i]*g[j]*ric[i][j] - int(i == j)*g[i]*scalar for i, j in slots]
    for i in D:
        assert sum(k[j]*ein[slots.index(tuple(sorted((i, j))))] for j in D) == 0
    return values, ein


def wave(t):
    k = (1+t*t+t**4, 2*t, 2*t*t, 1-t*t-t**4)
    e = (0, 1-t*t+t**4, -2*t**3, -2*t)
    f = (0, -2*t**3, 1+t*t-t**4, -2*t*t)
    assert sum(g[i]*k[i]**2 for i in D) == 0
    for a in (e, f):
        assert sum(a[i]*k[i] for i in D) == 0 and sum(z*z for z in a) == k[0]**2
    assert sum(e[i]*f[i] for i in D) == 0
    for l, r in ((e, f), (f, [-z for z in e])):
        h = [[e[i]*l[j]-f[i]*r[j] for j in D] for i in D]
        v, ein = curvature(k, h)
        assert not any(ein)
        yield k, v


waves = [pair for t in range(1, 6) for pair in wave(t)]
assert rank(v for _, v in waves) == 10
assert rank([a*v[0] for a in k] for k, v in waves) == 4
print("Five matter-null normals, two polarizations. Ricci-free span 10.")
print("Their R0101 gradient changes span 4 at fixed Einstein gradient.")

axes = [tuple(int(i == j) for i in D) for j in D]
ks = axes + [tuple(int(i == a) + sign*int(i == b) for i in D)
             for (a, b), sign in product(antisym, [1, -1])]
ks.extend(tuple(int(i != a) for i in D) for a in D)
joint = []
for k, pair in product(ks, slots):
    h = [[int(tuple(sorted((i, j))) == pair) for j in D] for i in D]
    v, ein = curvature(k, h)
    joint.append([a*b for a in ein + [v[0]] for b in k])
assert rank(row[:40] for row in joint) == 36 and rank(joint) == 40
# F01=1. Twice S has entries 1,-1,1,1 on the diagonal.
S2 = [int(a == b)*(1 - 2*int(a == 1)) for a, b in slots]
assert rank([row[4*i+j]+S2[i]*row[40+j] for i in range(10) for j in D]
            for row in joint) == 40
print("Gradient ranks: Einstein 36. Einstein with scalar 40. Trial law 40.")

# Autonomous four-site experiment. All work and energies use half units.
xy = ((0, 0), (1, 0), (1, 1), (0, 1))


def store(q):
    x, y = xy[q]
    return (x+y)**2+x*x


def step(state):
    site, q, d, m, capacity = state
    nxt = (q+d) % 4
    x, y = xy[q]
    u, v = xy[nxt]
    visible = (x+y+u+v)*(v-y)
    hidden = (2*x+y+2*u+v)*(u-x)
    assert visible + hidden == store(nxt)-store(q)
    assert min(capacity-store(nxt), capacity-store(q)) >= 0
    return ((site+d) % 4, nxt, d, (m+visible) % 17, capacity)


def reverse(state):
    x, q, d, m, c = state
    return x, q, -d, m, c


states = list(product(D, D, [-1, 1], range(17), [5, 6]))
assert {step(x) for x in states} == set(states)
assert all(reverse(step(reverse(step(x)))) == x for x in states)
for d in [1, -1]:
    start = (0, 0, d, 0, 5)
    x = start
    for tick in range(68):
        x = step(x)
        if tick == 3:
            assert x == (0, 0, d, (2*d) % 17, 5)
    assert x == start
print("Reader permutations and time reversal:", len(states), "states.")
print("Visible work +1 or -1. Total work 0. Whole reader repeats at 68 ticks.")
