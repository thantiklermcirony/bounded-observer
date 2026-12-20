"""Exact checks for TransferAccess.md. Run with python -B TransferAccess.py."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product


def cs(n, k):
    t = Q(n+1, n)**k
    return (t+1/t)/2, (t-1/t)/2


def label(n, indices):
    (c, s), (d, r) = (cs(n, k) for k in indices)
    return c+d, s, r


def reflect(indices, center, radius):
    return tuple(2*a-i if abs(2*a-i) <= radius else i
                 for a, i in zip(center, indices))


def sum_labels(rows):
    return tuple(map(sum, zip(*rows)))


def small_grid(n=4, radius=6):
    indices = range(-radius, radius+1)
    states = list(product([i for i in indices if i % 2 == 0],
                          [i for i in indices if i % 2]))
    scale = 2*(n*(n+1))**radius
    labels = {p: tuple(scale*z for z in label(n, p)) for p in states}
    assert all(z.denominator == 1 for row in labels.values() for z in row)
    labels = {p: tuple(map(int, row)) for p, row in labels.items()}
    for size in (2, 3):
        blocks = {}
        for group in combinations_with_replacement(states, size):
            key = sum_labels(labels[p] for p in group)
            blocks.setdefault(key, []).append(group)
        for block in blocks.values():
            assert len({tuple(tuple(sorted(row)) for row in zip(*g)) for g in block}) == 1
        multi = [b for b in blocks.values() if len(b) > 1]
        for center in states:
            rev = {p: reflect(p, center, radius) for p in states}
            assert all(rev[rev[p]] == p for p in states)
            for block in multi:
                assert len({sum_labels(labels[rev[p]] for p in g) for g in block}) == 1
        print(f"N={n}, radius={radius}, k={size}, {len(states)} centers, "
              f"{len(blocks)} blocks, {len(multi)} nontrivial. All pass.")


def totals(n, legs, center=None):
    return sum_labels(tuple(mult*z for z in label(n, p if center is None else
                      reflect(p, center, n*n))) for mult, p in legs)


def deficit(n, inbound, outbound, center=None):
    return tuple(i-o for i, o in zip(totals(n, inbound, center),
                                      totals(n, outbound, center)))


def large_meeting(n):
    a = n*(n+1)
    k = 4*a+2
    # Assign the remaining y=1 spectators equally to the two outgoing x signs.
    left = [(a, (0, 3)), (a, (0, -3)), (2*a+2, (0, 1))]
    right = [(a, (2, 1)), (a, (-2, -1)),
             (a+1, (2, 1)), (a+1, (-2, 1))]
    assert all(sum(m for m, p in g) == k for g in (left, right))
    assert deficit(n, left, right) == (0, 0, 0)
    dx = deficit(n, left, right, (2, 1))[1]
    assert dx == -k*cs(n, 4)[1]*(cs(n, 2)[0]-1) < 0
    return a, k


def approaching(n):
    # Largest even m with t**m <= 2. All rational inequalities.
    m = 0
    while (n+1)**(m+2) <= 2*n**(m+2):
        m += 2
    assert m >= 2 and max(3*m, m+3) <= n*n
    left = [(1, (m, 1)), (1, (-m, -1))]
    right = [(1, (0, m+1)), (1, (0, -m-1))]
    de, dx, dy = deficit(n, left, right)
    assert de < 0 and dx == dy == 0
    assert de == -2*((cs(n, m)[0]-1)*(cs(n, 1)[0]-1) + cs(n, m)[1]*cs(n, 1)[1])
    after = deficit(n, left, right, (m, 1))[1]
    assert after == 2*cs(n, 2*m)[1]*(cs(n, m)[0]-1) > 0
    return m, de, after


if __name__ == "__main__":
    small_grid()
    print("N    k lower   k witness   even m     pair delta E   reversed delta px")
    for n in (4, 8, 16, 32, 64, 128, 256, 512):
        lo, witness = large_meeting(n)
        m, de, dp = approaching(n)
        print(f"{n:3} {lo:10} {witness:11} {m:8} {float(de):16.8f} {float(dp):19.8f}")
    c, s = Q(5, 4), Q(3, 4)
    assert c*c-s*s == 1 and 4*s*c*(c-1) == Q(15, 16)
    assert 3*s/c**5 == Q(2304, 3125)  # Z_21, transverse Hessian 1
    print("Pair limits: delta E = 0, reversed delta px = 15/16.")
