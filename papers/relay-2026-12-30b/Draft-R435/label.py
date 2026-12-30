"""R435. Exact checks for a correlated launch and a single residue readout."""
from fractions import Fraction as F
from itertools import product
from math import ceil, exp, log, log2, prod


def verify(m, accepted, leaks):
    n = len(leaks)
    strings = list(product((0, 1), repeat=n))
    # Joint tr(F_x U* F_y U) divided by dimension, including both directions.
    tables = [((3-l, l), (l, 1-l)) for l in leaks]
    joint = {(x, y): prod(t[a][b]/4 for a, b, t in zip(x, y, tables))
             for x in strings for y in strings}
    assert sum(joint.values()) == 1
    hits = {pair: 0 for pair in joint}
    for row in product(range(m), repeat=n+1):
        ok = [x for x in strings if
              (row[0] + sum(a*b for a, b in zip(row[1:], x))) % m < accepted]
        for x in ok:
            for y in ok:
                hits[x, y] += 1
    s = F(accepted, m)
    launch = sum(joint[x, y]*hits[x, x] for x, y in joint)/m**(n+1)
    assert launch == s
    miss = sum(joint[pair]*c for pair, c in hits.items())/m**(n+1)/s
    for (x, y), c in hits.items():
        assert F(c, m**(n+1)) == (s if x == y else s*s)
    formula = s + (1-s)*prod(1-l/2 for l in leaks)
    assert miss == formula
    print(f"{n} cells  fraction {str(s):>4}  exact acceptance {miss}")


def example():
    for ls in ((F(0), F(0)), (F(1), F(1)), (F(1, 9), F(2, 3), F(0)),
               (F(4, 5), F(1, 3), F(1, 4), F(7, 8))):
        for m, a in [(2, 1), (4, 1), (6, 2)]:
            verify(m, a, ls)
    # Fixed equal weights can cancel simultaneous changes even with an offset.
    # Modulo two with two cells and fixed equal weights misses a double change.
    assert (1+1) % 2 == 0
    print("Fixed equal weights miss the simultaneous change 00 -> 11.")
    print("One-spin example, 1/16 readiness. Relaxed exponential bound.")
    alpha = F(1, 20)
    delta = F(1, 384000)
    for q in (F(1, 21), F(499, 10000), F(49999, 1000000)):
        # Use a whole number of cycles of 3 axes.
        b = ceil(2*log(float((1-q)/(alpha-q)))/float(3*delta))
        miss = lambda cycles: float(q)+float(1-q)*exp(-float(3*cycles*delta/2))
        assert miss(b) < float(alpha) < miss(b-1)
        print(f"fraction {str(q):>14}  order {log2(1/q):.9f} bits  "
              f"replicas {3*b:,}  miss bound {miss(b):.14f}")
    L = 65535
    print(f"Uniform-support lower bound at L={L}: {log2((L+1)/(1+L*alpha)):.9f} bits")
    print(f"Long-window infimum limit: {log2(1/alpha):.9f} bits")
    print("Ideal model only. Replication, preparation and readout overheads are extra.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    example()
