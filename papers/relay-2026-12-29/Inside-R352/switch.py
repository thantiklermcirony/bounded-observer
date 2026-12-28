"""R352. Exact time-ordered return derivatives. Python standard library only."""
from fractions import Fraction as F
from itertools import permutations
from math import comb, factorial
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

# Gaussian integers are pairs of Python integers. V is stored by column.
O, I = (0, 0), (1, 0)


def conj(z):
    return z[0], -z[1]


def mul(z, w):
    x, y = z
    a, b = w
    return x*a-y*b, x*b+y*a


def add(z, w):
    return z[0]+w[0], z[1]+w[1]


def scaled(a, z):
    return a*z[0], a*z[1]


def gram(V, i, j):
    z = O
    for a, b in zip(V[i], V[j]):
        z = add(z, mul(conj(a), b))
    return z


def sparse(V, gains):
    # Exposed coordinates first. H = [[0, A V*], [V A, 0]].
    m = len(V)
    edges = []
    for i, col in enumerate(V):
        for j, x in enumerate(col, m):
            if x != O:
                z = scaled(gains[i], x)
                edges.extend(((j, i, z), (i, j, conj(z))))
    return edges


def step(edges, v):
    out = [O]*len(v)
    for j, i, z in edges:
        out[j] = add(out[j], mul(z, v[i]))
    return out


def series(V, e, word, order):
    # Store r! / (-i)^r times the coefficient of t^r in the state.
    # List the segments chronologically. Each pair is (duration/t, gains).
    n = len(V)+len(V[0])
    old = [[O]*n for _ in range(order+1)]
    old[0][e] = I
    for duration, gains in word:
        edges = sparse(V, gains)
        new = [row[:] for row in old]
        for r, v in enumerate(old):
            if not any(z != O for z in v):
                continue
            for k in range(1, order+1-r):
                v = step(edges, v)
                c = comb(r+k, k)*duration**k
                new[r+k] = [add(a, scaled(c, b)) for a, b in zip(new[r+k], v)]
        old = new
    assert all(old[r][e] == O for r in range(1, order+1, 2))
    amp = [scaled((-1)**(r//2), row[e]) for r, row in enumerate(old)]
    prob = []
    for r in range(order+1):
        z = O
        for j in range(r+1):
            z = add(z, scaled(comb(r, j), mul(amp[j], conj(amp[r-j]))))
        assert z[1] == 0
        prob.append(z[0])
    return amp, prob  # ordinary derivatives, without factorial denominators


def mask(m, i=None, a=1):
    return tuple(a if j == i else 1 for j in range(m))


def mixed(V, e, f, g, af, ag):
    m = len(V)
    hf, hg = af*af-1, ag*ag-1
    total = [0]*7
    for u, v, sign in ((af, ag, 1), (1, ag, -1), (af, 1, -1), (1, 1, 1)):
        word = [(1, mask(m, f, u)), (1, mask(m, g, v))]
        _, prob = series(V, e, word, 6)
        total = [s+sign*x for s, x in zip(total, prob)]
    triple = mul(gram(V, e, g), mul(gram(V, g, f), gram(V, f, e)))
    predicted = -2*triple[0]*(F((ag-1)*hf+(af-1)*hg, 48)+F(hf*hg, 36))
    actual = F(total[6], factorial(6))
    assert total[:6] == [0]*6
    assert actual == predicted, (actual, predicted, triple, af, ag)
    return actual, triple


def incidence(edges):
    n = 1+max(max(a, b) for a, b in edges)
    return [[(int(i == a)-int(i == b), 0) for i in range(n)] for a, b in edges]


star = incidence([(0, 1), (0, 2), (0, 3)])
triangle = incidence([(0, 1), (0, 2), (1, 2)])
path = incidence([(0, 1), (0, 2), (1, 3)])
for name, V in (("star", star), ("triangle", triangle), ("path", path)):
    val, z = mixed(V, 0, 1, 2, 2, 3)
    print(name, "a_f=2 a_g=3 | real triple", z[0], "| coefficient t^6", val)

rng = Random(352)
count = imag = nonzero = 0
for trial in range(16):
    m, n = 3+trial % 4, 1+trial % 6
    V = [[(rng.randint(-3, 3), rng.randint(-3, 3)) for _ in range(n)] for _ in range(m)]
    for col in V:
        if all(x == O for x in col):
            col[0] = I
    for e, f, g in list(permutations(range(m), 3))[:18]:
        val, z = mixed(V, e, f, g, rng.randint(2, 6), rng.randint(2, 6))
        count += 1
        imag += z[1] != 0
        nonzero += val != 0
    # Conjugating all columns or reversing a word conjugates the return.
    word = [(j, tuple(rng.randint(1, 4) for _ in V)) for j in (1, 2, 3)]
    amp, p = series(V, 0, word, 10)
    Vbar = [[conj(x) for x in col] for col in V]
    assert series(Vbar, 0, word, 10) == ([conj(x) for x in amp], p)
    assert series(V, 0, word[::-1], 10) == ([conj(x) for x in amp], p)
print("Gaussian-integer checks", count, "| nonreal triples", imag,
      "| nonzero mixed coefficients", nonzero)
print("16 general words agree under conjugation and reversal through order 10.")


def cycle(m, twist):
    V = incidence([(i, (i+1) % m) for i in range(m)])
    V[-1][0] = scaled(-1, twist)
    return V


def winding(m, e, sign, word):
    # Independent enumeration of all ways of assigning the 2m consecutive
    # hops of one winding to time segments. The physical bond at hop q is
    # e + sign*floor(q/2), numbered from q=1. Output includes (2m)!.
    ways = [1]+[0]*(2*m)
    for duration, gains in word:
        nxt = ways[:]
        for j, weight in enumerate(ways):
            running = weight
            for q in range(j+1, 2*m+1):
                running *= duration*gains[(e+sign*(q//2)) % m]
                nxt[q] += comb(q, j)*running
        ways = nxt
    return ways[-1]


checks = directed = 0
for m in range(4, 10):
    plain = cycle(m, I)
    words = [
        [(1, mask(m))],
        [(1, mask(m, 1, 2)), (1, mask(m, 2, 3))],
        [(d, tuple(rng.randint(1, 4) for _ in range(m))) for d in (2, 1, 3)],
        [(rng.randint(1, 3), mask(m, i, 2+i % 3)) for i in (2, 0, m-1, 1)],
    ]
    for word in words:
        for e in (0, m//2):
            a0, p0 = series(plain, e, word, 2*m)
            wp, wm = (winding(m, e, direction, word) for direction in (1, -1))
            assert wp > 0 and wm > 0
            if len(word) == 1:
                assert wp == wm == 1
            tests = {}
            for twist in ((0, 1), (0, -1), (-1, 0)):
                a, p = series(cycle(m, twist), e, word, 2*m)
                assert a[:-1] == a0[:-1] and p[:-1] == p0[:-1]
                gap = (twist[0]-1)*(wp+wm)
                assert a[-1] == add(a0[-1], (gap, twist[1]*(wp-wm)))
                assert p[-1]-p0[-1] == 2*gap < 0
                tests[twist] = a, p
                checks += 1
            ap, pp = tests[0, 1]
            assert tests[0, -1] == ([conj(z) for z in ap], pp)
            directed += wp != wm
assert directed > 0
print("Cycles m=4..9 | twists i, -i, -1 | words per size 4 | launches 2")
print("Sharp order 2m checked", checks, "| unequal winding weights", directed, "of", checks//3)
print("Opposite twists conjugate return amplitudes and preserve return probabilities.")
