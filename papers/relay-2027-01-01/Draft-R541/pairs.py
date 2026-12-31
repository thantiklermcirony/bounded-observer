"""Integer and rational checks for Pairs.md. Python 3.11+, standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, perm


N = 13
P, Q, D = 27, 101, 128
p, q = F(P, D), F(Q, D)
assert p + q == 1


def selector(k):
    """One representative matching suffices by simultaneous relabeling."""
    m = N - k
    # Pair i with k+i, leaving m through k-1 single.
    psi = {}
    for bits in product((0, 1), repeat=m):
        positions = [i + k * b for i, b in enumerate(bits)] + list(range(m, k))
        psi[frozenset(positions)] = (-1) ** sum(bits)
    assert sum(v * v for v in psi.values()) == 2**m
    labels = frozenset(range(N))
    for sites in combinations(range(N), k):
        chosen = frozenset(sites)
        adjacent = sum(psi.get((chosen - {i}) | {j}, 0)
                       for i in chosen for j in labels - chosen)
        v = psi.get(chosen, 0)
        assert k * m * v - adjacent == m * (k + 1) * v
    return list(psi)


def matching(k):
    """Count compatible matchings of each list and find partner frequencies."""
    m = N - k
    total = factorial(N) // (factorial(N - 2*m) * factorial(m) * 2**m)
    # Every matching emits 2**m lists, each list has perm(k,m) matchings.
    assert total * 2**m == comb(N, k) * perm(k, m)
    partners = Counter((i, j) for image in permutations(range(k), m)
                       for i, j in enumerate(image))
    assert len(partners) == m * k
    assert all(F(count, perm(k, m)) == F(1, k) for count in partners.values())
    with_fixed_pair = factorial(N-2) // (factorial(N - 2*m) *
                                         factorial(m-1) * 2**(m-1))
    assert F(with_fixed_pair, total) == F(m, comb(N, 2))
    print("matchings", total, "per list", perm(k, m),
          "lists per matching", 2**m, "uniform list mass", F(1, comb(N, k)))


def word_weight(word):
    hits = sum(word)
    return P**hits * Q**(len(word) - hits)


def audit(k, lists, paired):
    """Enumerate every flag word and every supported list using exact weights."""
    m = N - k
    groups = k if paired else N
    selected = [Counter() for _ in lists]
    omitted = [Counter() for _ in lists]
    complements = [sorted(set(range(N)) - ls) for ls in lists]
    all_blank = 0
    for word in product((0, 1), repeat=groups):
        mass = word_weight(word)
        flags = word + word[:m] if paired else word
        if not any(flags):
            all_blank += mass
        for a, ls in enumerate(lists):
            selected[a][tuple(flags[i] for i in ls)] += mass
            omitted[a][tuple(flags[i] for i in complements[a])] += mass
    for size, tables in ((k, selected), (m, omitted)):
        expected = {w: word_weight(w) * D**(groups-size)
                    for w in product((0, 1), repeat=size)}
        assert sum(expected.values()) == D**groups
        assert all(table == expected for table in tables)
    blank = F(all_blank, D**groups)
    assert blank == q**groups
    print("paired" if paired else "independent",
          "all blank", blank, "accuracy", f"{float(1-blank/2):.12f}")


def distance(a, b):
    assert sum(a.values()) == sum(b.values()) == 1
    return sum(abs(a[t]-b[t]) for t in a.keys() | b.keys()) / 2


def compare(k):
    independent = Counter({(x, y): wx*wy for x, wx in enumerate((q, p))
                           for y, wy in enumerate((q, p))})
    identical = Counter({(0, 0): q, (1, 1): p})
    for r in (F(N-k, 78), F(0), F(1, k), F(1)):
        paired = Counter({t: r*identical[t] + (1-r)*independent[t]
                          for t in independent})
        tv = distance(independent, paired)
        assert tv == 2*p*q*r
        assert paired[0, 1] + paired[1, 0] == 2*p*q-tv
        print("partner probability", r, "pair TV", tv,
              "equal-prior success", f"{float((1+tv)/2):.12f}")

    # Retain the entire count and read one omitted site. The partner of
    # that site is uniform over the k inspected labels by matching(k).
    a, b = Counter(), Counter()
    for word in product((0, 1), repeat=k):
        weight = F(word_weight(word), D**k)
        hits = sum(word)
        a[hits, 1] += weight * p
        a[hits, 0] += weight * q
        for bit in word:
            b[hits, bit] += weight / k
    for j in range(k+1):
        mass = comb(k, j) * p**j * q**(k-j)
        assert a[j, 0] + a[j, 1] == b[j, 0] + b[j, 1] == mass
        assert a[j, 1] == mass*p and b[j, 1] == mass*F(j, k)
    assert a[0, 1] == q**k*p and b[0, 1] == 0
    tv = distance(a, b)
    assert tv == sum(comb(k, j) * p**j * q**(k-j) * abs(F(j, k)-p)
                     for j in range(k+1))
    print("empty then hit", a[0, 1], "versus", b[0, 1])
    print("count and extra flag TV", tv, f"{float(tv):.12f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    for k in (8, 9):
        lists = selector(k)
        print("k", k, "checked", comb(N, k), "rows, eigenvalue", (N-k)*(k+1))
        matching(k)
        audit(k, lists, paired=False)
        audit(k, lists, paired=True)
        compare(k)
    print("All exact checks passed.")
