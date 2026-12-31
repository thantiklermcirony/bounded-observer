"""Finite exact checks of the unmarked stream acquisition protocol."""
from fractions import Fraction as F
from math import comb, prod


def crossing(k, r):
    # An old Dicke vector with i excitations, a fresh one with j.
    # Squared overlap with the full symmetric sector follows by counting
    # binary strings at total excitation i+j. Off-diagonals in i vanish
    # as distinct total excitations are orthogonal for each fixed j.
    p = F(k + 1, (r + 1) * (k - r + 1))
    for i in range(r + 1):
        measured = sum(
            F(comb(r, i) * comb(k - r, j), comb(k, i + j))
            for j in range(k - r + 1)
        ) / (k - r + 1)
        assert measured == p
    assert p <= F(k + 1, 2 * k) <= F(3, 4)
    return p


def sweep(k, offset):
    # Relative to Bob's arbitrary start, the first true boundary is offset.
    residues = [(j * (k + 1)) % k for j in range(k)]
    old_lengths = [(offset - start) % k for start in residues]
    assert sorted(old_lengths) == list(range(k))
    assert old_lengths[offset] == 0


def uncertain(probs, m):
    return 1 - prod(1 - p**m for p in probs)


def budget(label, k, probs):
    target = F(1, 10**6)
    m = 0
    while uncertain(probs, m) > target:
        m += 1
    assert uncertain(probs, m) <= target < uncertain(probs, m - 1)
    cost = m * k * (k + 1) + k - 1
    batch = m * k * k + 2 * (k - 1)
    assert batch <= cost
    # Summing all positive sweep tails from m=2 gives the uniform bound.
    bound = 2 + sum(p**2 / (1 - p) for p in probs)
    assert bound <= 11
    print(f"{label:>10} {k:3d}  {m:3d}  {cost:8d} {batch:7d}   "
          f"{float(uncertain(probs, m)):.6g}")


def singlet():
    # 2 |s><s| in the computational basis.
    vec = (0, 1, -1, 0)
    for a in range(2):
        for b in range(2):
            value = sum(F(vec[2*a+j] * vec[2*b+j], 4) for j in range(2))
            assert value == F(a == b, 4)
    # |00>_13 |11>_24 corresponds to the basis string 0101.
    assert F(vec[1] * vec[1], 2) == F(1, 2)
    p = F(1, 4)
    assert 6 / (1 - p) == 8
    return [p]


def main():
    print("Exact smallest sweep cap for an inconclusive probability <= 1e-6")
    print("Arrivals include the worst-case discard to the next boundary.")
    print("     pilot   k    m    sweeps   batch   inconclusive (rounded)")
    budget("singlet", 2, singlet())
    for k in range(2, 33):
        for offset in range(k):
            sweep(k, offset)
        probs = [crossing(k, r) for r in range(1, k)]
        for r, p in enumerate(probs, start=1):
            a = min(r, k-r)
            assert p**2 / (1-p) <= F(9, 2*a*(a+1))
        assert 2 + sum(p**2 / (1-p) for p in probs) <= 11
        if k in (2, 3, 4, 8, 16, 32):
            budget("symmetric", k, probs)
    print("PASS  k=2..32, all offsets and all old fragment Dicke states")
    print("PASS  singlet conditional false pass = 1/4, mean arrivals = 8")
    print("PASS  four-carrier competing preparations have overlap 1/2")


if __name__ == "__main__":
    main()
