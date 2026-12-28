"""R351. Blind sign protocols. Exact certificates using only the standard library."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


# Polynomials in q from constant to leading coefficient, exact over Q.
def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return tuple(a)


def add(*terms):
    r = [F(0)] * max(map(len, terms))
    for t in terms:
        for i, a in enumerate(t):
            r[i] += a
    return trim(r)


def mul(*terms):
    r = (F(1),)
    for t in terms:
        p = [F(0)] * (len(r) + len(t) - 1)
        for i, a in enumerate(r):
            for j, b in enumerate(t):
                p[i+j] += a*b
        r = trim(p)
    return r


def diff(a, b):
    return add(a, mul((-1,), b))


def sq(a):
    return mul(a, a)


def divrem(a, b):
    out = [F(0)] * (len(a) - len(b) + 1)
    while len(a) >= len(b):
        k = len(a) - len(b)
        out[k] = F(a[-1], b[-1])
        a = diff(a, mul((0,)*k+(out[k],), b))
    return trim(out), a


def gcd(a, b):
    while b:
        a, b = b, divrem(a, b)[1]
    return mul(a, (F(1, a[-1]),))


one, q, r = (1,), (0, 1), (1, -1)
s2 = mul((4,), q, r)
s3 = mul(q, sq((3, -4)))
s4 = mul((4,), s2, diff(one, s2))
E = mul(q, q, r)
D = mul((F(1, 2),), q, q, q)
alpha = diff(one, s3)
CASES = {"star": (1, 1, -1), "triangle": (1, 1, 1),
         "path_middle": (1, 1, 0), "path_end": (1, 0, 0)}


def amplitudes(A, B, c):
    X = add(alpha, mul((-2*(A+B),), E), mul((c,), D))
    Y = add(mul((2,), X), mul((-1,), alpha), mul((A+B,), E))
    Z = add(diff(one, s4), mul((F(-A-B, 2),), q, s3), mul((F(c, 2),), q, q, s2))
    return X, Y, Z


def strip(p):
    n, m = 0, 0
    while p[0] == 0:
        n += 1
        p = p[1:]
    while sum(p) == 0:
        m += 1
        p, rem = divrem(p, r)
        assert not rem
    return n, m, p


amp = {k: amplitudes(*v) for k, v in CASES.items()}


def bernstein(p):
    # Convert a degree n power series to the degree n Bernstein basis.
    n = len(p)-1
    return [sum(p[i]*F(comb(j, i), comb(n, i)) for i in range(j+1))
            for j in range(n+1)]


def bisect(b):
    left, right = [b[0]], [b[-1]]
    while len(b) > 1:
        b = [(x+y)/2 for x, y in zip(b, b[1:])]
        left.append(b[0])
        right.append(b[-1])
    return left, right[::-1]


def certify(forms, depth=0):
    if any(min(b) >= 0 for b in forms):
        return 1, depth
    assert depth < 20
    halves = zip(*(bisect(b) for b in forms))
    results = [certify(half, depth+1) for half in halves]
    return sum(n for n, _ in results), max(d for _, d in results)


def check_pair(u, v):
    g = gcd(u, v)
    i, j, rem = strip(g)
    assert len(rem) == 1 and i <= 3 and j <= 1
    scale = mul(*([q]*i + [r]*j))
    target = mul((F(1, 32),), *([q]*(3-i) + [r]*(1-j)))
    tests = []
    for d in (u, v):
        p, rest = divrem(d, scale)
        assert not rest
        for sign in (1, -1):
            tests.append(bernstein(diff(mul((sign,), p), target)))
    n, depth = certify(tests)
    return i, j, n, depth


for name, m in (("common cut", 1), ("separate cuts", 2)):
    print(name.ljust(27), "q 1-q leaves depth")
    for k, l in combinations(CASES, 2):
        if k.startswith("path") and l.startswith("path"):
            continue
        delta = [diff(sq(amp[k][j]), sq(amp[l][j])) for j in (0, m)]
        a, b, n, d = check_pair(*delta)
        print(f"{k} / {l}".ljust(27), f"{a}  {b}  {n:4d} {d:4d}")
    print("All different tree values separated by at least q^3(1-q)/32.")


# Exact derivative certificate in the same basis.
for row in amp.values():
    for a in row:
        p = sq(a)
        deriv = tuple(i*b for i, b in enumerate(p) if i)
        for sign in (-1, 1):
            certify([bernstein(add((32,), mul((sign,), deriv)))])
print("All signed-programme probabilities have absolute derivative <= 32.")


# Independent incidence dynamics. Physical bond amplitude is b, site
# amplitude is -i sin(2t) y/2. Site y remains orthogonal to constants.
edges = tuple(combinations(range(4), 2))


def step(b, y, x):
    z = [0]*4
    for a, (i, j) in zip(b, edges):
        z[i] += a
        z[j] -= a
    return ([a-x*(z[i]-z[j])/2-x*(1-x)*(y[i]-y[j]) for a, (i, j) in zip(b, edges)],
            [a+(1-2*x)*u for a, u in zip(z, y)])


def value(poly, x):
    out = 0
    for term in reversed(poly):
        out = out*x + term
    return out


def test(e, f, g, x):
    d = [0]*4
    for k in (e, f, g):
        for i in edges[k]:
            d[i] += 1
    if max(d) == 3:
        k = "star"
    elif min(d) == 0:
        k = "triangle"
    else:
        k = "path_middle" if all(d[i] == 2 for i in edges[e]) else "path_end"

    def read(*cuts):
        b, y = step([int(i == e) for i in range(6)], [0]*4, x)
        for mask in cuts:
            for i in mask:
                b[i] = -b[i]
            b, y = step(b, y, x)
        assert sum(y) == 0
        assert sum(a*a for a in b) + x*(1-x)*sum(a*a for a in y) == 1
        return b[e]

    assert read() == 1-x
    adjacent = bool(set(edges[e]) & set(edges[f]))
    assert read([f]) == (1-2*x)**2 - adjacent*x*x/2
    out = read([f], [g]), read([f, g], [f, g]), read([f], [], [g])
    assert out == tuple(value(p, x) for p in amp[k])


count = 0
for i in range(9):
    for e, f, g in permutations(range(6), 3):
        test(e, f, g, F(i, 8))
        count += 1
print(count, "ordered triple and tick cases, five exact return checks per case.")


# Interior separation and noisy calibration constants in the note.
assert F(1, 4)**3*F(3, 4)/32 == F(3, 8192)
eps = F(1, 2**21)
assert eps < F(1, 16)**2
assert 2*(1+32*F(16, 5))*eps < F(3, 16)**3*F(13, 16)/32
for i in range(1, 19):
    for x in (F(1, 2**i), 1-F(1, 2**i)):
        for _ in range(i+2):
            if F(1, 4) <= x <= F(3, 4):
                break
            x = 4*x*(1-x)
        else:
            raise AssertionError("Dyadic waiting failed.")
print("Exact and noisy separation constants verified. 36 dyadic waits checked.")
