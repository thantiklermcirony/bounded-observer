"""Exhaust the neighborhood seeds for three finite directed graphs."""
from itertools import combinations
from math import comb, e


def check(n, offsets, depth):
    masks = tuple(sum(1 << ((j + h) % n) for h in offsets) for j in range(n))
    stars = tuple(m | (1 << j) for j, m in enumerate(masks))
    assert all(m.bit_count() == 3 and not m >> j & 1 for j, m in enumerate(masks))
    count = upper = peak = 0

    def voters(mask):
        return sum(1 << j for j, row in enumerate(masks) if (mask & row).bit_count() >= 2)

    # Translation preserves neighborhoods and the majority rule. Anchor one
    # of exactly depth distinct stars at 0. Smaller unions are contained.
    for seed in combinations(range(1, n), depth - 1):
        count += 1
        b = stars[0]
        for j in seed:
            b |= stars[j]
        while voters(b) & ~b:
            b |= voters(b)
        upper = max(upper, b.bit_count())
        rounds = 0
        while b:
            d = b & voters(b)
            assert d != b, "an induced set with minimum outdegree two survived"
            b = d
            rounds += 1
        peak = max(peak, rounds)
    assert count == comb(n - 1, depth - 1)
    print("vertices", n, "depth", depth, "anchored unions", count,
          "max closure", upper, "max pruning rounds", peak)


assert 16*e/256 < 1/4
for n, offsets, depth in [(11, (1, 3, 8), 1), (33, (1, 5, 28), 2),
                          (80, (33, 2, 47), 3)]:
    check(n, offsets, depth)
print("All smaller unions inherit the empty core by inclusion.")
