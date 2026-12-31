"""Small, independent checks of Menu.md. Enumerates explicit sector strategies.

Only the Bell score uses floating point. All response budgets are integer
multiples of (3*sqrt(3)-4)/(sum of word weights * sum of mask weights).
The lower bound for arbitrary quantum strategies is a paper argument.
"""
from bisect import bisect_right
from itertools import accumulate, combinations, product
from math import cos, pi, sqrt


def character(x, u):
    return (-1)**((x & u).bit_count())


def tables():
    """Enumerate three independent lists of signs before imposing additivity."""
    hits = 0
    for size in (2, 4):
        labels = range(size)
        signs = list(product((-1, 1), repeat=size))
        accepted = set()
        for a, b, c in product(signs, repeat=3):
            if not all(a[s ^ t] == b[s]*c[t] for s, t in product(labels, repeat=2)):
                continue
            x, = [j for j in labels if all(
                row[u]*row[0] == character(j, u)
                for row in (a, b, c) for u in labels)]
            assert a[0]*b[0]*c[0] == 1
            assert all(a[s ^ t ^ v]*b[s]*c[t] == character(x, v)
                       for s, t, v in product(labels, repeat=3))
            accepted.add((x, a[0], b[0], c[0]))
            hits += 1
        assert len(accepted) == 4*size
    assert hits == 24
    return hits


def edge_scores():
    signs = list(product((-1, 1), repeat=3))
    for ref, best in ((1, 6), (-1, 4)):
        scores = [sum(a[i]*(b[i] + ref*b[(i+1) % 3]) for i in range(3))
                  for a, b in product(signs, repeat=2)]
        assert max(scores) == best
    # Real Bell correlations cos(a-b), with three trine settings on each side.
    left = [i*2*pi/3 for i in range(3)]
    right = [a + pi/6 for a in left]
    score = sum(cos(a-right[i]) - cos(a-right[(i+1) % 3])
                for i, a in enumerate(left))
    assert abs(score - 3*sqrt(3)) < 1e-12


def masks():
    count = 0
    for n in (1, 2, 3):
        size = 1 << n
        smallest = size + 1
        # Every nonempty menu, including menus without the zero label.
        for k in range(1, size+1):
            for menu in combinations(range(size), k):
                span = {0}
                for u in menu:
                    span |= {v ^ u ^ menu[0] for v in span}
                # Independently ask which labels admit an always-plus convention.
                free = sum(any(all(sign*character(x, u) == 1 for u in menu)
                               for sign in (-1, 1)) for x in range(size))
                assert free * len(span) == size
                if free == 1:
                    smallest = min(k, smallest)
                count += 1
        assert smallest == n+1
    return count


def compare(words, menu, fair=False, uniform=False):
    """Compare the sorted prefix formula with every choice of intercept and
    product line or Bell pair per word, at every integer budget breakpoint.
    The optional fair check adds a separate constraint at zero deficit.
    """
    denom = sum(words.values()) * sum(menu.values())
    d = len(words)
    options = []
    prices = []
    for x, mass in words.items():
        # The formula uses the character bias, without choosing an intercept.
        bias = sum(weight*character(x, u) for u, weight in menu.items())
        prices.append(mass*((sum(menu.values())-abs(bias))//2))
        branches = []
        for intercept, bell in product((-1, 1), (False, True)):
            negative = mass*sum(weight for u, weight in menu.items()
                                if intercept*character(x, u) < 0)
            branches.append((1 + bell, 0 if bell else negative, negative))
        options.append(branches)

    best = [2*d+1]*(denom+1)
    fair_best = 2*d+1
    candidates = 0
    for choice in product(*options):
        dim, loss, minus = map(sum, zip(*choice))
        best[loss] = min(best[loss], dim)
        if loss == 0 and 2*minus == denom:
            fair_best = min(fair_best, dim)
        candidates += 1
    assert candidates == 4**d

    prices = list(accumulate(sorted(prices)))
    for budget, optimum in enumerate(accumulate(best, min)):
        assert optimum == 2*d - bisect_right(prices, budget)
        if uniform:
            assert optimum == max(d, 2*d-1-(2*d*budget)//denom)
    if fair:
        assert len(menu) == 1 and best[0] == 8 and fair_best == 12
    return candidates, denom + 1, best[0]


def main():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    edge_scores()
    print(f"{tables()} perfect sign triples for 1-2 bits. Edge scores 6, 4 and 3*sqrt(3).")
    print(f"{masks()} menus for 1-3 bits. Minimum full-cost sizes 2, 3, 4.")
    flat = dict.fromkeys(range(8), 1)
    checks = [
        compare(flat, flat, uniform=True),
        compare(flat, {1: 1}, fair=True),
        compare(flat, {0: 1, 1: 1, 2: 1, 4: 1}),
        compare({1: 1, 3: 4, 4: 2, 6: 3, 7: 6}, {1: 3, 2: 2, 5: 4, 7: 1}),
        compare({0: 7, 2: 1, 3: 1, 4: 1}, {2: 1, 3: 3, 4: 2}),
    ]
    assert [row[2] for row in checks[:3]] == [15, 8, 15]
    # Uneven word and mask weights, with every nonempty pair of supports.
    for word_set, mask_set in product(range(1, 16), repeat=2):
        words = {x: x+1 for x in range(4) if word_set & (1 << x)}
        menu = {u: 4-u for u in range(4) if mask_set & (1 << u)}
        checks.append(compare(words, menu))
    print(f"{sum(row[0] for row in checks)} assignments and "
          f"{sum(row[1] for row in checks)} budget checks in {len(checks)} cases.")
    print("Uniform three-bit minima: one free mask 8/8/8, one fair 8/12/12, spanning 8/15/15.")


if __name__ == "__main__":
    main()
