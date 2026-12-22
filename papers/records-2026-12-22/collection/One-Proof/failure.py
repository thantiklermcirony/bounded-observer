"""Exact two-level example. Run with Python 3.10+ and no external packages."""

from fractions import Fraction as F
from functools import lru_cache
from math import comb


# Gaussian rationals (real, imaginary), 2 x 2 matrices in row-major order.
def add(z, w):
    return z[0] + w[0], z[1] + w[1]


def mul(z, w):
    a, b = z
    c, d = w
    return a * c - b * d, a * d + b * c


def adj(m):
    return tuple((m[k][0], -m[k][1]) for k in (0, 2, 1, 3))


def product(m, n):
    return tuple(add(mul(m[r], n[c]), mul(m[r+1], n[c+2]))
                 for r in (0, 2) for c in (0, 1))


def tr(m):
    return add(m[0], m[3])


def update(op, state):
    return product(product(op, state), adj(op))


def mass(state):
    # state = Q Q*, twice the subnormalised state in the experiment.
    a, b = tr(state)
    assert b == 0 and 0 <= a <= 2
    return F(a, 2)


def real(*entries):
    return tuple((v, 0) for v in entries)


I = real(1, 0, 0, 1)
ZERO = real(0, 0, 0, 0)
P0 = real(1, 0, 0, 0)
P1 = real(0, 0, 0, 1)
FLIP = real(0, 1, 1, 0)
TA = ((1, 0), (0, 0), (0, 0), (0, 1))
TB = real(1, 0, 0, -1)
X = tuple(real(F(1, 2), F(s, 2), F(s, 2), F(1, 2)) for s in (1, -1))


def instruments(tick):
    return {"T": (tick,), "back": (adj(tick),), "flip": (FLIP,),
            "Z": (P0, P1), "X": X}


A, B = instruments(TA), instruments(TB)
restricted = ("T", "back", "flip", "Z")
extended = restricted + ("X",)


def check_instruments():
    for model in A, B:
        for effects in model.values():
            total = ZERO
            for k in effects:
                total = tuple(map(add, total, product(adj(k), k)))
            assert total == I
    assert tr(TA) == (1, 1) and tr(TB) == (0, 0)
    assert product(TA, TA) == TB and product(TB, TB) == I
    assert product(FLIP, P0) == real(0, 0, 1, 0)
    assert product(FLIP, P1) == real(0, 1, 0, 0)
    print("PASS completeness for each instrument in both models")
    print("W_A(T) = 1+i, W_B(T) = 0, W_A(1) = W_B(1) = 2")
    print("PASS all four matrix units available as individual branch products")


def check_invariant():
    # Exhaust transitions of the invariant set once. No depth cutoff.
    states = (I, P0, P1, ZERO)
    count = 0
    for state in states:
        for action in restricted:
            left = tuple(update(k, state) for k in A[action])
            right = tuple(update(k, state) for k in B[action])
            assert left == right and all(s in states for s in left)
            assert sum(map(mass, left)) == mass(state)
            count += len(left)
    print(f"PASS closure, agreement and mass conservation, {count} branch transitions")


@lru_cache(maxsize=None)
def best_tv(left, right, steps):
    # Stop now or choose an instrument and optimise each child independently.
    best = abs(mass(left) - mass(right)) / 2
    if steps:
        for action in extended:
            pairs = zip(A[action], B[action], strict=True)
            score = sum(best_tv(update(ka, left), update(kb, right), steps - 1)
                        for ka, kb in pairs)
            best = max(best, score)
    return best


def x_table(tick, ticks):
    # Contrast with the state recurrence by evaluating trace(Q*Q) directly.
    u = I
    for _ in range(ticks):
        u = product(tick, u)
    probabilities = []
    for first in X:
        for last in X:
            q = product(last, product(u, first))
            probabilities.append(mass(product(adj(q), q)))
    assert sum(probabilities) == 1
    return probabilities


def check_witness():
    tv = [best_tv(I, I, d) for d in range(5)]
    assert tv == [0, 0, 0, F(1, 2), 1]
    print("Best adaptive total variation for 0..4 steps =", " ".join(map(str, tv)))
    print("X, ticks, X joint probabilities in order ++ +- -+ --")
    h = F(1, 2)
    for name, t, n, target in (("A", TA, 1, [h*h]*4), ("B", TB, 1, [0,h,h,0]),
                               ("A", TA, 2, [0,h,h,0]), ("B", TB, 2, [h,0,0,h])):
        p = x_table(t, n)
        assert p == target
        print(name, n, ":", " ".join(map(str, p)))


def check_noise():
    # Each recorded sign has <= 1/10 chance of a classical readout error.
    p = 2 * F(1, 10)
    n = 21
    tail = sum(comb(n, j) * p**j * (1-p)**(n-j) for j in range(n//2+1, n+1))
    assert tail < F(1, 1000)
    print(f"21 independent pairs, majority error <= {tail} < 1/1000")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that all checks execute.")
    check_instruments()
    check_invariant()
    check_witness()
    check_noise()
