"""Load R351. Independent ten-coordinate propagation on a weighted K4."""
from itertools import combinations, permutations
from math import cos, pi, sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

EDGES = tuple(combinations(range(4), 2))
INDEX = {a: i for i, a in enumerate(EDGES)}
ROWS = np.array([[int(i == a)-int(i == b) for i in range(4)] for a, b in EDGES], float)
KINDS = ("S", "T", "M", "E")
CASES = tuple(permutations(range(6), 3))
S, T, M, E = (0, 1, 2), (0, 1, 3), (0, 1, 4), (0, 1, 5)
EXAMPLES = (S, T, M, E)


def kind(triple):
    degree = np.sum(np.abs(ROWS[list(triple)]), axis=0)
    if max(degree) == 3:
        return "S"
    if min(degree) == 0:
        return "T"
    return "M" if all(degree[i] == 2 for i in EDGES[triple[0]]) else "E"


def loads(triple, delta, base=1.0):
    weights = np.broadcast_to(base, (6,)).astype(float, copy=True)
    weights[list(triple[1:])] += delta
    return weights


def propagate(e, weights, t):
    assert np.all(weights > 0)
    b = np.sqrt(weights)[:, None]*ROWS
    h = np.block([[np.zeros((4, 4)), b.T], [b, np.zeros((6, 6))]])
    val, vec = np.linalg.eigh(h)
    out = vec @ (np.exp(-1j*t*val)*vec[4+e, :])
    assert abs(np.linalg.norm(out)-1) < 1.e-12
    return out[4+e]


def reference(delta, t):
    c0, c1, c2, c3 = [(1-cos(t*sqrt(4+j*delta)))/(4+j*delta) for j in range(4)]
    return np.array([1-(4*c0+2*c3)/3, 1-2*c1, 1-c0-c2, 1-4*c0/3-c3/6-c1/2])


def observed(delta, t, base=1.0):
    return np.array([abs(propagate(e, loads((e, f, g), delta, base), t))**2
                     for e, f, g in EXAMPLES])


assert tuple(kind(m) for m in EXAMPLES) == KINDS


def ideal_checks():
    print("Ideal probability at e, full propagation. S T M E")
    print("120 ordered triples per row, including both orders of f and g.")
    worst = 0.
    for n in (0, 1, 10, 100, 256, 1000):
        delta, t = (1., 9.57) if not n else (8/(3*n), n*pi)
        expected = reference(delta, t)
        for m in CASES:
            got = propagate(m[0], loads(m, delta), t)
            worst = max(worst, abs(got-expected[KINDS.index(kind(m))]))
        label = "d=1 t=9.57" if not n else f"n={n}"
        print(label.ljust(12), *(f"{p:.8f}" for p in observed(delta, t)))
    assert worst < 1.e-10
    print("720 complex amplitude comparisons. All errors below 1e-10.")


def stress():
    delta, t = 1/96, 256*pi
    p = observed(delta, t)
    threshold = (p[1]+p[2])/2
    print("Triangle / path threshold %.8f" % threshold)
    for drift in (-0.06, -0.125):
        base = 1+drift*delta
        wrong = observed(delta, t, base)
        period = pi/sqrt(base)
        assert abs(propagate(0, np.full(6, base), period)-1) < 1.e-12
        restored = observed(delta, 256*period, base)
        assert wrong[1] > threshold and max(abs(restored-p)) < .0015
        print("Common drift / delta", drift)
        print("  Original wait", *(f"{x:.8f}" for x in wrong))
        print("  Revised wait ", *(f"{x:.8f}" for x in restored))

    # Hidden edge 13, static for every launch. Vertex map (01)(23).
    background = np.ones(6)
    background[INDEX[(1, 3)]] += delta
    perm = (1, 0, 3, 2)
    shuffle = [INDEX[tuple(sorted((perm[i], perm[j])))] for i, j in EDGES]
    sw, tw = loads(S, delta, background), loads(T, delta, background)
    assert np.array_equal(sw[shuffle], tw)
    for wait in (.1, 1., pi, 9.57, t, 2*t):
        assert abs(propagate(0, sw, wait)-propagate(0, tw, wait)) < 1.e-10
    print("One static surplus on 13. Bare return at pi %.8f" %
          abs(propagate(0, background, pi))**2)
    print("Loaded star and triangle", *(f"{abs(propagate(0, w, t))**2:.8f}" for w in (sw, tw)))


# Matrix cosine on bond space. Integer weights have denominator 96*256.
# Exact floor operations use Python integers, never fixed-width products.
DEN, Q = 96*256, 10**27
P = 3141592653589793238
GRID = np.arange(257, dtype=object)


def probability_grid(e, f, g, h):
    ws = np.full((3, 257, 6), DEN, dtype=object)
    ws[:, :, h] += GRID
    ws[:, :, f] += np.array([128, 256, 512], dtype=object)[:, None]
    ws[:, :, g] += np.array([128, 256, 512], dtype=object)[:, None]
    rows = np.array([[int(a == j)-int(b == j) for j in range(4)]
                     for a, b in EDGES], dtype=object)
    gram = rows @ rows.T
    a = gram * ws[:, :, None, :]
    n, d = P**2, (4096*10**18)**2 * DEN
    eye = np.eye(6, dtype=int).astype(object)*Q
    c = eye + (Q*(n*n*(a @ a)-12*n*d*a))//(24*d*d)
    for _ in range(20):
        c = (2*(c @ c))//Q-eye
    return np.asarray(c[:, :, e, e]**2 * 10**6 // Q**2, dtype=np.int64).T


def orbit(triple, hidden):
    e, f, g = triple
    def label(i, p):
        return INDEX[tuple(sorted(p[j] for j in EDGES[i]))]
    return min((label(e, p), *sorted((label(f, p), label(g, p))), label(hidden, p))
               for p in permutations(range(4)))


def scan():
    reps = sorted({orbit(m, h) for m in CASES for h in set(range(6))-set(m)})
    assert len(reps) == 9
    vals = [probability_grid(*rep) for rep in reps]
    labels = [min(KINDS.index(kind(rep[:3])), 2) for rep in reps]
    def separation(i, j):
        return abs(vals[i][:, None, :]-vals[j][None, :, :]).max(axis=2).min()
    gap = min(separation(i, j) for i, j in combinations(range(9), 2)
              if labels[i] != labels[j])
    assert gap == 48379 and gap > 48000
    print("Nine equivalence classes, 257 strengths, three loads. Integer grid gap", gap, "millionths.")
    return reps, vals


def check_rounding():
    # Machin identity and alternating arctangent brackets.
    from fractions import Fraction as F
    def partial(a, m):
        return sum(F((-1)**j, (2*j+1)*a**(2*j+1)) for j in range(m))
    lo = 16*partial(5, 16)-4*partial(239, 5)
    hi = 16*partial(5, 17)-4*partial(239, 4)
    assert F(P, 10**18) < lo < hi < F(P+1, 10**18)
    # Operator norm errors. Round upward to 36 decimal places each time.
    err = F(125, 720*10**18)+F(7, Q)
    for _ in range(20):
        err = 2*(2+err)*err+F(7, Q)
        err = F(-(-err*10**36//1), 10**36)
    err += F(3*256, 10**18)
    assert err < F(2, 10**7)
    assert (2+err)*err+F(1, 10**6) < F(2, 10**6)
    # t*delta/(2*256*sqrt(2)) bounds drift to the nearest grid value.
    rounding = 256*hi*F(1, 96*2*256)*F(708, 1000)
    assert F(708, 1000)**2 > F(1, 2)
    assert rounding+F(2, 10**6)+F(12, 1000) < F(24, 1000)


def crosscheck(reps, vals):
    for (e, f, g, h), controls in zip(reps, vals):
        for j, row in enumerate(controls):
            base = np.ones(6)
            base[h] += j/DEN
            for gain, target in zip((.5, 1, 2), row):
                p = abs(propagate(e, loads((e, f, g), gain/96, base), 256*pi))**2
                assert abs(p-target/1.e6) < 2.e-6
    print("6,939 grid values checked against full propagation within 2e-6.")


if __name__ == "__main__":
    ideal_checks()
    stress()
    check_rounding()
    crosscheck(*scan())
