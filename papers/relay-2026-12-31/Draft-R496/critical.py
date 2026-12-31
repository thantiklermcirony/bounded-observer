"""Exact toy run of the elimination argument. P=x^8 and g=x^2."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product


@lru_cache(None)
def reduce_power(j):
    # Keys are the exponents of x, u and v respectively.
    if j < 9:
        return {(j, 0, 0): 1}
    p = defaultdict(int)
    # x^9 = -u(8x^7 + 4x^3 - 4vx)
    for e, b, z in [(7, 0, -8), (3, 0, -4), (1, 1, 4)]:
        for (i, a, c), k in reduce_power(j-9+e).items():
            p[i, a+1, b+c] += z*k
    return p


def column(j):
    # H=10F-xF' = 2x^8+6x^4-16vx^2+10v^2.
    rows = [defaultdict(int) for _ in range(9)]
    rows[j][0, 0, 1] = 10
    for e, b, h in [(8, 0, 2), (4, 0, 6), (2, 1, -16), (0, 2, 10)]:
        for (i, a, c), k in reduce_power(j+e).items():
            assert 2*a+4*(b+c)+i <= 8+j
            rows[i][a, b+c, 0] -= h*k
    return rows


def determinant():
    # Expand by columns, combining equal sets of used rows.
    state = {0: {(0, 0, 0): 1}}
    for j in range(9):
        nxt = defaultdict(lambda: defaultdict(int))
        for i, row in enumerate(column(j)):
            if not row:
                continue
            for mask, old in state.items():
                if mask & (1 << i):
                    continue
                sign = (-1)**((mask >> (i+1)).bit_count())
                out = nxt[mask | (1 << i)]
                for (a, b, c), z in row.items():
                    for (d, e, f), k in old.items():
                        out[a+d, b+e, c+f] += z*k*sign
        state = nxt
    return {e: k for e, k in state[511].items() if k}


def evaluate(p, u, v, y):
    return sum(z*u**a*v**b*y**c for (a, b, c), z in p.items())


D = determinant()
assert D[0, 0, 9] == 10**9
assert all(2*a+4*b+8*c <= 72 for a, b, c in D)
M = 5  # coefficient norm of F
assert sum(abs(z) for z in D.values()) <= ((10+10*M)*(8*M)**4)**9
r = max(a for a, b, c in D)
Y = min(c for a, b, c in D if a == r)
R = {(0, b, c-Y): z for (a, b, c), z in D.items() if a == r}
q = {b: z for (_, b, c), z in R.items() if not c}
assert q and max(q) <= 18
for j, u in product(range(1, 9), map(Q, (1, 2, 3))):
    t = Q(j, 11)  # t=x^2
    v = 2*t**3+t+t**4/(4*u)
    y = t**4+(t-v)**2+t**5/(10*u)
    assert evaluate(D, u, v, y) == 0
    assert evaluate(D, u, -v, v**2) == 0
    v = 2*t**3+t
    assert evaluate(R, 1, v, t**4+(t-v)**2) == 0
    assert evaluate(R, 1, -v, v**2) == 0
print("Toy determinant dimension 9, terms", len(D), "highest u degree", r)
print("Common Y exponent removed", Y, "constant slice by v degree", sorted(q.items()))
print("Exact substitutions passed for 48 perturbed and 16 distinct limiting minima.")
