"""A deterministic green-probability certificate. No floating-point trig."""
from fractions import Fraction as F

import numpy as np


# A selected fixed list. The proof does not assume these are random samples.
K = (
    69503, 75005, 42928, 75126, 61223, 63128, 67840, 53718,
    82161, 44211, 53395, 57718, 65419, 58747, 47373, 43856,
    42041, 43999, 48101, 82967, 49830, 68747, 72761, 51615,
    53572, 59833, 52793, 81942, 49286, 78805, 74706, 76614,
)
P = 1 << 16
L = P - 1
R = 16
BINS = 2048
SCALE = 100000
BITS = 22


def arctan_bounds(d):
    """Alternating lower and upper bounds on arctan(1/d)."""
    terms = [F((-1) ** j, (2 * j + 1) * d ** (2 * j + 1))
             for j in range(15)]
    return sum(terms[:-1]), sum(terms)


def rounded_menu():
    low5, high5 = arctan_bounds(5)
    low239, high239 = arctan_bounds(239)
    lo = 16 * low5 - 4 * high239
    hi = 16 * high5 - 4 * low239
    assert F(314, 100) < lo < hi < F(22, 7)
    rounded = []
    for k in K:
        assert 1 <= lo * k / (2 * P) < hi * k / (2 * P) <= 2
        a = (lo * k * 2**BITS / (2 * P) + F(1, 2)) // 1
        b = (hi * k * 2**BITS / (2 * P) + F(1, 2)) // 1
        assert a == b and 2**BITS <= a <= 2**(BITS + 1)
        rounded.append(a)
    assert len(set(rounded)) == len(set(K)) == 32
    return rounded


def lower(j):
    """Integer lower bound in units of 1/SCALE at phase distance j/BINS."""
    x = F(314 * j, 100 * BINS)
    y = x - x**3 / 6 + x**5 / 120 - x**7 / 5040
    assert 0 <= y <= 1
    return (SCALE * y**4) // 1


def check():
    rounded = rounded_menu()
    table = np.array([lower(i) for i in range(BINS // 2 + 1)], dtype=np.int64)
    m = R * P
    assert m % BINS == 0 and max(K) < m
    assert max(m * max(K), SCALE * len(K)) < 2**63
    cells = np.arange(R, R * L, dtype=np.int64)
    total = np.zeros_like(cells)
    for k in K:
        # The phase in periods starts at residue/m and advances k/m.
        residue = (cells * k) % m
        distance = np.maximum(0, np.minimum(residue, m - residue - k))
        index = distance // (m // BINS)
        total += table[index]
    i = int(total.argmin())
    score = F(int(total[i]), SCALE * len(K))
    loss = F(3 * L, 2**(BITS + 1))
    assert score > F(9, 100) and score - loss > F(1, 16)
    assert all((k * P) % P == 0 for k in K)
    print("Settings", len(K), "window", 1, L, "closed cells", len(cells))
    print("Lowest certified cell numerator", int(total[i]), "out of", SCALE * len(K))
    print("First minimizing cell starts at", F(int(cells[i]), R))
    print("Exact menu lower bound", score)
    print("All exact settings have zero green at", P)
    print("Dyadic menu numerators over", 2**BITS)
    for j in range(0, len(rounded), 8):
        print(*rounded[j:j+8])
    print("Rounding loss at most", loss)
    print("Dyadic menu lower bound", score - loss, "> 1/16")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    check()
