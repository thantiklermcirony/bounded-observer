"""Exact return-coefficient checks on positively weighted simple incidence graphs.

Run python ratio.py with assertions enabled. Only the standard library is used.
Weights are conductances. Both additions start at zero and are linear in j.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations
from math import factorial, lcm

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def gram(edges):
    assert all(a != b for a, b in edges)
    assert len({frozenset(edge) for edge in edges}) == len(edges)
    n = 1 + max(max(edge) for edge in edges)
    rows = [[int(v == a)-int(v == b) for v in range(n)] for a, b in edges]
    return [[sum(a*b for a, b in zip(x, y)) for y in rows] for x in rows]


def coefficients(G, e, w, denominator):
    # The diagonal of (GW)^m equals that of (sqrt(W) G sqrt(W))^m.
    # The vector below holds (G diag(w))^m applied to the launch vector.
    # Here w contains conductances multiplied by the common denominator.
    assert min(w) > 0
    v = [int(i == e) for i in range(len(w))]
    amp = [F(1)]
    for m in range(1, 5):
        z = [a*b for a, b in zip(w, v)]
        v = [sum(a*b for a, b in zip(row, z)) for row in G]
        amp.append(F((-1)**m*v[e], denominator**m*factorial(2*m)))
    return [sum(amp[i]*amp[m-i] for i in range(m+1)) for m in range(5)]


def ratios(G, triple, weights, hf, hg):
    e, f, g = triple
    D = lcm(*(z.denominator for z in (*weights, hf, hg)))
    base = [int(w*D) for w in weights]
    p = []
    for j in range(4):
        w = base.copy()
        w[f] += int(j*hf*D)
        w[g] += int(j*hg*D)
        p.append(coefficients(G, e, w, D))
    # Indices 1 to 4 mean coefficients of t^2, t^4, t^6 and t^8.
    u = p[0][1]
    v = p[1][2]-p[0][2]
    x = p[2][3]-2*p[1][3]+p[0][3]
    y = p[3][4]-3*p[2][4]+3*p[1][4]-p[0][4]
    assert u == -2*weights[e]
    if not v:
        assert not x and not y
        return None
    return F(5, 4)*u*x/v**2, F(35, 72)*u**2*y/v**3


def expected(G, triple):
    e, f, g = triple
    a, b, d = G[e][f], G[e][g], G[f][g]
    k = a*a+b*b
    if not k:
        return None
    return F(2*(2*k+2*a*b*d), k**2), F((4+d*d)*k+8*a*b*d, k**3)


def shape(edges, triple):
    e, f, g = [set(edges[i]) for i in triple]
    count = sum(bool(e & other) for other in (f, g))
    if count == 0:
        return "excluded"
    if count == 1:
        return "path end" if f & g else "isolated load"
    if not f & g:
        return "path middle"
    return "star" if e & f & g else "triangle"


ANSWERS = {"triangle": (1, F(1, 4)), "path middle": (2, 1),
           "star": (3, F(9, 4)), "path end": (4, 5),
           "isolated load": (4, 4), "excluded": None}


def check(label, edges, weights, h):
    G = gram(edges)
    counts = Counter()
    for triple in permutations(range(len(edges)), 3):
        guess = ratios(G, triple, weights, h, h)
        kind = shape(edges, triple)
        assert guess == expected(G, triple) == ANSWERS[kind], (label, triple, guess)
        counts[kind] += 1
    print(label, "| h", h, "| ordered", sum(counts.values()), "|",
          " ".join(str(counts[name]) for name in ANSWERS))
    return counts


def varied(edges):
    return [F(2+(17*i+5) % 29, 1+(3*i+2) % 11) for i in range(len(edges))]


four = list(combinations(range(4), 2))
six = list(combinations(range(6), 2))
# Mixed row orientations, hidden vertices, cycles and a separate component.
sparse = [(0, 1), (2, 0), (0, 3), (1, 2), (4, 2), (4, 3),
          (5, 1), (6, 5), (6, 3), (7, 6), (8, 7), (10, 9)]
surplus = [F(1)+F(i == 4, 96) for i in range(6)]
jobs = [("K4 uniform", four, [F(1)]*6, F(1)),
        ("K4 surplus on 13", four, surplus, F(1, 96)),
        ("K4 heterogeneous", four, varied(four), F(11, 17)),
        ("K6 heterogeneous", six, varied(six), F(7, 113)),
        ("Sparse 11 sites", sparse, varied(sparse), F(2, 9))]
print("Exact (R, S) by shape")
for name, ans in ANSWERS.items():
    print(name, " ".join(map(str, ans)) if ans else "zero denominator")
print("Counts in the same order")
total = Counter()
for job in jobs:
    total.update(check(*job))
assert all(total[k] > 0 for k in ANSWERS)
print("Checks passed", sum(total.values())-total["excluded"],
      "| zero denominators excluded", total["excluded"])

# Negative control. Keep the star and change the second actuator gain.
unequal = ratios(gram(four), (0, 1, 2), [F(1)]*6, F(1), F(2))
assert unequal[0] != 3 and unequal[1] != F(9, 4)
print("Unequal additions j and 2j on K4 star | R, S =", *unequal)
