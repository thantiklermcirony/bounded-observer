"""R183 Product.md. Exact counts, energy, reflection probabilities and error bounds."""
from fractions import Fraction as F


def convolution(u, v):
    result = [0] * (len(u) + len(v) - 1)
    for i, a in enumerate(u):
        for j, b in enumerate(v):
            result[i + j] += a * b
    return result


def power(v, n):
    a = [1]
    for _ in range(n):
        a = convolution(a, v)
    return a


def sector_success(weights):
    # weights are unnormalized joint counts for each A residue in one sector.
    if not all(weights):
        return F(0)
    return len(weights)**2 / sum(F(1, w) for w in weights)


def up_decimal(value, places=12):
    """Outward rounding by integer division."""
    scale = 10**places
    m = -(-value.numerator * scale // value.denominator)
    return f"{m//scale}.{m%scale:0{places}d}"


def trial(d, N):
    n = d + 1
    L = 4 * d
    a, b = power([1] * n, N), power([1] * L, N)
    mass = (n * L)**N
    assert sum(a) * sum(b) == mass
    joint = [[0] * n for _ in range(len(a) + len(b) - 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            joint[i+j][i % n] += x*y
    mean = F(sum(k * sum(row) for k, row in enumerate(joint)), mass)
    assert 2*mean == N*(5*d - 1)
    # Exact early cancellation. A nonzero shift mod n permutes a repeated
    # root-of-unity polygon, whose coefficients at its distinct roots are equal.
    for j in range(d):
        residues = [(j-d)*r % n for r in range(n)]
        occupied = sorted(set(residues))
        assert len(occupied) > 1 and len(set(residues.count(i) for i in occupied)) == 1
        assert occupied == list(range(0, n, n // len(occupied)))

    # Independent verification of the good mass within each sector.
    counts = convolution([1] * n, [1] * L)
    bad = power([0 if d <= k < L else w for k, w in enumerate(counts)], N)
    assert sum(bad) * 4**N == mass
    success = F(0)
    for k, row in enumerate(joint):
        good = sum(row) - bad[k]
        assert good % n == 0 and n * min(row) >= good
        part = sector_success(row)
        assert good <= part <= sum(row)
        success += part
    failure = 1 - success/mass
    assert 0 < failure <= F(1, 4**N)
    energy_pi = 2*mean/n
    print(f"d={d}, N={N}, dimensions {len(a)} x {len(b)}, "
          f"mean/(pi*hbar/tau)={energy_pi}, early=0, "
          f"miss <= {up_decimal(failure)}, universal cap={F(1,4**N)}")
    return failure


if __name__ == "__main__":
    for d in [2, 3, 5, 12]:
        for N in [1, 2, 5]:
            miss = trial(d, N)
            if (d, N) == (3, 5):
                assert miss < F(1, 1000)
    print("All finite ladder checks passed. Decimal upper bounds rounded upwards.")
