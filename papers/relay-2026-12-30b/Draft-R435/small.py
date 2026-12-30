"""R435. Integer certificate for a continuous window of parity readiness."""
from fractions import Fraction as F
from itertools import product
from math import factorial

import numpy as np


M = 1 << 17
D = (21239, 8148, 3423, 3254, 3056, 2877, 1655, 32)
STEP = 96
BINS = 8192
SCALE = 10**6


def lower(j):
    """Round down a rational lower bound on sin(pi*j/BINS)^4."""
    x = F(314 * j, 100 * BINS)
    y = x - x**3 / 6 + x**5 / 120 - x**7 / 5040
    assert 0 <= y <= 1
    return (SCALE * y**4) // 1


def check():
    assert min(D) > 0 and 3 * sum(D) <= M
    assert 6 * 65535 * 100 < (M - 2) * 314 and 2 * 6 * 7 > 3 * 22
    assert STEP % 2 == 0
    weights = [M + sum(s * d for s, d in zip(signs, D))
               for signs in product((-1, 1), repeat=len(D))]
    assert 3 * min(weights) >= 2 * M and 3 * max(weights) <= 4 * M
    print("Coefficients including the leading one", len(D) + 1)
    print("Sum of other coefficients", F(3 * sum(D), 2 * M))
    print("Relative signs", len(weights), "distinct positive magnitudes", len(set(weights)))
    print("Magnitude range", F(3 * min(weights), 2 * M), F(3 * max(weights), 2 * M))

    # Filter entire neighborhoods by squared distance to the nearest integers.
    z = F(88, 125)
    assert z < F(314, 100)**2 / 14
    assert sum(z**j / factorial(j) for j in range(6)) > F(200, 99)
    skipped = F(101, 200)**2 / 4
    assert 7 * len(D) * M**2 < 2**63
    centers = np.arange(2, M - 1, dtype=np.int64)
    r = (centers[:, None] * np.array(D, dtype=np.int64) + M // 2) % M - M // 2
    keep = 7 * (r*r).sum(axis=1) < M**2 + sum(d*d for d in D)
    print("Integer centers", len(centers), "requiring detailed checks", int(keep.sum()))
    centers = centers[keep]

    # Evaluate certified node bounds for each surviving interval.
    nodes = STEP * centers[:, None] + np.arange(-STEP//2, STEP//2 + 1, dtype=np.int64)
    period = 2 * M * STEP
    assert max(STEP*M*max(weights), period*BINS, SCALE*len(weights)) < 2**63
    table = np.array([lower(j) for j in range(BINS//2 + 1)], dtype=np.int64)
    total = np.zeros_like(nodes)
    for w in weights:
        a = (nodes * w) % period
        index = (BINS * np.minimum(a, period-a)) // period
        total += table[index]
    i = int(total.argmin())
    floor = F(int(total.flat[i]), SCALE * len(weights))
    loss = F(18, 8 * STEP**2)
    print("Nodes", nodes.size, "first lowest bound at u =", F(int(nodes.flat[i]), STEP))
    print("Node floor", floor, "interpolation loss", loss)
    print("Detailed-interval floor", floor - loss, "skipped floor", skipped)
    assert min(skipped, floor - loss) > F(127, 2000)
    assert F(127, 2000) - F(3 * 65535, 200000000) > F(1, 16)
    print("Certified green probability above 127/2000 on [1,65535].")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    check()
