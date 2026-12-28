"""Exact finite checks for Batch.md. Python standard library only."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil, log2

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def levels(n, d, c):
    assert d >= 2*n >= 2 and 0 <= c <= 1
    a, b = c.numerator, c.denominator
    return [b+a]*n + [b-a]*n + [0]*(d-2*n), 2*b


def spectrum(n, d, c, N):
    scores, den = levels(n, d, c)
    ways = Counter({0: 1})
    for _ in range(N):
        tmp = Counter()
        for x, count in ways.items():
            for y in scores:
                tmp[x+y] += count
        ways = tmp
    assert sum(ways.values()) == d**N
    return sorted(ways.items(), reverse=True), N*den, d**N


def capacity(spec, K):
    rows, scale, D = spec
    left, value = D, 0
    for x, count in rows:
        use = min(left, K*count)
        value += x*use
        left -= use
        if left == 0:
            break
    assert left == 0
    return F(value, D*scale)


def minimum(spec, t):
    # Evaluate the supporting-line formula, in descending score order.
    rows, scale, D = spec
    top = F(rows[0][0], scale)
    if t > top:
        return None
    K, count, total = 1, 0, 0
    tnum = t.numerator*scale
    tden = t.denominator
    for x, size in rows:
        if x*tden < tnum:
            K = max(K, ceil(F(D*(tnum-x*tden), tden*(total-x*count))))
        total += x*size
        count += size
    assert capacity(spec, K) >= t
    assert K == 1 or capacity(spec, K-1) < t
    return K


def no_score_failure(spec, t):
    rows, scale, D = spec
    good = sum(count for x, count in rows if F(x, scale) >= t)
    return ceil(F(D, good)) if good else None


def orbit_check(n, d, c, N, K, expected):
    # Independent enumeration. A Fourier mode on an orbit has its orbit's
    # uniform diagonal at each site. Two strings of the same type cannot
    # have a one-coordinate off-diagonal survivor after a partial trace.
    scores, den = levels(n, d, c)
    reps = []
    for x in product(range(d), repeat=N):
        orbit = {x[j:]+x[:j] for j in range(N)}
        if x == min(orbit):
            reps.append((sum(scores[j] for j in x), orbit))
    rows = [[F(0)]*d for _ in range(N)]
    remaining = D = d**N
    for _, orbit in sorted(reps, key=lambda pair: -pair[0]):
        take = min(remaining, K*len(orbit))
        mass = F(take, D*len(orbit))
        for x in orbit:
            for j, label in enumerate(x):
                rows[j][label] += mass
        remaining -= take
        if not remaining:
            break
    assert not remaining and sum(rows[0]) == 1
    assert all(row == rows[0] for row in rows)
    assert sum(p*x for p, x in zip(rows[0], scores))/den == expected


def resources():
    count = 0
    for n in (1, 2):
        for d in range(2*n, 2*n+3):
            for c in (F(0), F(1, 3), F(1, 2), F(1)):
                for N in range(1, 5):
                    spec = spectrum(n, d, c, N)
                    top = (1+c)/2
                    g = n if c else 2*n
                    assert capacity(spec, 1) == F(n, d)
                    assert minimum(spec, top) == ceil(F(d**N, g**N))
                    assert minimum(spec, top+F(1, 1000)) is None
                    for t in (F(n, d), (top+F(n, d))/2, top):
                        K = minimum(spec, t)
                        assert K <= no_score_failure(spec, t)
                        orbit_check(n, d, c, N, K, capacity(spec, K))
                        count += 1
    print(count, "finite checks of minimal K and equal one-site marginals.")


def compare_product():
    # Scores are 4/5 on two modes, 1/5 on two others. Each count is a
    # number of occupied register labels on the ordered pair of modes.
    scores = [F(4, 5)]*2+[F(1, 5)]*2
    counts = [[int(i < 2)+int(j < 2) for j in range(4)] for i in range(4)]
    assert max(max(row) for row in counts) == 2
    marginal = [F(sum(row), 16) for row in counts]
    assert marginal == [F(3, 8)]*2+[F(1, 8)]*2
    t = sum(x*p for x, p in zip(scores, marginal))
    joint = F(sum(scores[i]*scores[j]*counts[i][j]
                  for i, j in product(range(4), repeat=2)), 16)
    assert t == F(13, 20) and joint == F(2, 5) and joint != t*t
    assert 16*max(marginal)**2 > 2
    print("Two equal marginals", t, "| joint success", joint, "| product", t*t)


def example():
    print("n=2 d=4 c=3/5 target=13/20. Costs in register levels.")
    print("N | mean K | no spectral failure K | exact iid K lower | mean bits/site")
    for N in (1, 2, 4, 8, 16, 32, 64, 128, 256):
        spec = spectrum(2, 4, F(3, 5), N)
        t = F(13, 20)
        K = minimum(spec, t)
        all_good = no_score_failure(spec, t)
        iid = ceil(F(3, 2)**N)
        if N == 2:
            assert capacity(spec, 2) == t
            assert (K, all_good, iid) == (2, 4, 3)
        print(N, K, all_good, iid, "%.7f" % (log2(K)/N), sep=" | ")
    print("Rate limits in bits/site: mean %.7f, exact iid %.7f."
          % (.75*log2(1.5)-.25, log2(1.5)))


if __name__ == "__main__":
    resources()
    compare_product()
    example()
