"""R457. Finite rare-word certificates and the asymptotic memory bound.

Python 3.11, standard library. Each input port is an independent fair qubit.
The other n or fewer qubits can start jointly correlated, independently of
the ports. The qubit line carries t layers of nearest-neighbour pair gates.
The desired output is a product with probability 3/4 of the high letter.

The finite certificates use integers and fractions throughout. Floating
point is used only for the separate asymptotic rate table.
"""

from fractions import Fraction as F
from itertools import product
from math import comb, inf, log2


def target_count_tail(M, q, cut):
    """Exact probability of at least cut successes among M iid trials."""
    assert 1 <= cut <= M and 0 < q < 1
    a, b = q.numerator, q.denominator
    miss = sum(comb(M, j) * a**j * (b-a)**(M-j) for j in range(cut))
    return 1 - F(miss, b**M)


def certificate(N, n, t, b, n0, k, cut):
    """Use exactly k high letters among b outputs in a chosen interval."""
    assert N >= b >= k >= 0 and b >= 1 and min(n, n0, t) >= 0
    # Disjoint hulls of successive blocks of b ports, omitting leftovers.
    # Each bad hull consumes at least n0+1 private qubits.
    M = N // b - n // (n0 + 1)
    assert 1 <= cut <= M
    words = comb(b, k)
    q = F(words * 3**k, 4**b)
    # The pulled-back event projector has normalized rank words / 2**b.
    # A cone holds at most n0+2t private qubits, even if the cones overlap.
    # Its input density is bounded by identity divided by 2**(#input ports).
    r = min(F(1), F(words * 2**(n0 + 2*t), 2**b))
    target = target_count_tail(M, q, cut)
    # The ideal output counts are binomial. For the actual output only
    # the first moment is needed, since private qubits may be entangled.
    actual = min(F(1), M*r/cut)
    return M, q, r, target, actual, max(F(0), target - actual)


def decimal(x, up=False, places=8):
    """Directed decimal rounding of a nonnegative rational."""
    assert x >= 0
    scale = 10**places
    num, den = x.numerator * scale, x.denominator
    z = (num + (den-1 if up else 0)) // den
    assert (F(z, scale) >= x) if up else (F(z, scale) <= x)
    return f"{z // scale}.{z % scale:0{places}d}"


def finite():
    print("N ports, n private qubit cap, t layers, b ports per block")
    print("n0 internal private cap, k high letters, cut required block hits")
    print("M selected blocks, q ideal one-block probability, r actual upper bound")
    print("Count-event lower bounds round down and upper bounds round up.")
    print("TV uses the exact difference before rounding.")
    rows = [
        # N, n, t, b, n0, k, cut, asserted lower bound in thousandths
        (10_000, 2_000, 1, 15, 3, 15, 1, 730),
        (100_000, 20_000, 2, 21, 4, 21, 1, 743),
        (100_000, 20_000, 2, 60, 13, 52, 1, 879),
        (500_000, 100_000, 2, 22, 4, 22, 2, 871),
        (1_000_000, 200_000, 4, 139, 30, 116, 1, 943),
    ]
    for N, n, t, b, n0, k, cut, floor_milli in rows:
        M, q, r, ideal, actual, lower = certificate(N, n, t, b, n0, k, cut)
        assert lower > F(floor_milli, 1000)
        print(f"\nN={N} n={n} t={t} b={b} n0={n0} k={k} cut={cut} M={M}")
        print(f"q = {q}")
        print(f"r = {r}")
        print(f"ideal >= {decimal(ideal)}   actual <= {decimal(actual, up=True)}"
              f"   TV >= {decimal(lower)}")


def rate(alpha):
    """Return optimizing high fraction and lower memory rate in bits."""
    p = .75
    if alpha == 0:
        return 1., 1 + log2(p)
    if alpha == inf:
        return p, 1 + p*log2(p) + (1-p)*log2(1-p)
    order = 1 + 1/alpha
    z = p**order + (1-p)**order
    return p**order/z, 1 + alpha*log2(z)


def objective(v, alpha):
    # One empirical type v contributes L(v)-alpha*KL_2(v||p).
    pairs = ((v, .75), (1-v, .25))
    return 1 + sum(x*(log2(p) - alpha*log2(x/p)) for x, p in pairs if x)


def rates():
    print("\nAsymptotic rate, floating point")
    print("alpha = 2 t ln(2) / ln(N) in the limit")
    print("Required bits per port >= 1 - H_{1+1/alpha}(3/4,1/4)")
    print("  alpha     tilted high fraction     bits per port")
    last = inf
    for alpha in (0, .125, .25, .5, 1, 2, 4, 8, 16, inf):
        v, value = rate(alpha)
        if alpha != inf:
            assert abs(objective(v, alpha) - value) < 1e-12
            assert max(objective(i/1000, alpha) for i in range(1001)) <= value + 1e-12
        assert 0 < value < last
        last = value
        print(f"{alpha:7g} {v:24.10f} {value:17.10f}")


def small_check():
    # Compare the count formula with enumerating all 9-letter outputs.
    b, k, M = 3, 2, 3
    q = F(comb(b, k) * 3**k, 4**b)
    totals = [F(0)] * (M+1)
    for bits in product((0, 1), repeat=b*M):
        hits = sum(sum(bits[i:i+b]) == k for i in range(0, b*M, b))
        totals[hits] += F(3**sum(bits), 4**(b*M))
    assert sum(totals) == 1
    for cut in range(1, M+1):
        assert target_count_tail(M, q, cut) == sum(totals[cut:])
    print("Exact count tails agree on all 512 nine-letter words.")


if __name__ == "__main__":
    small_check()
    finite()
    rates()
