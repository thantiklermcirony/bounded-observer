"""Finite exact checks for the passive copy theorem. Standard library only."""
from functools import lru_cache
from itertools import product


def swaps(q, s):
    return tuple(i ^ 1 if i < 2 * s else i for i in range(q))


def sectors(sigma):
    """Sparse unnormalized integer rays. Keys are ordered pairs of labels."""
    q = len(sigma)
    bins = [[] for i in sigma]
    for u, v in enumerate(sigma):
        if u == v:
            bins[u].extend({(u, b): 1} for b in range(q))
        elif u < v:
            columns = list(range(q))
            if q % 2:
                columns.remove(v)
                bins[u].append({(u, v): 1, (v, u): 1})
                bins[v].append({(u, v): 1, (v, u): -1})
            for i, b in enumerate(columns):
                a = u if i % 2 == 0 else v
                bins[a].extend([{(u, b): 1}, {(v, sigma[b]): 1}])
    return bins


def dot(x, y):
    return sum(c * y.get(k, 0) for k, c in x.items())


def move(ray, sigma, left, right):
    return {(sigma[a], sigma[b]): c * left[a] * right[b]
            for (a, b), c in ray.items()}


def check(q, s):
    sigma = swaps(q, s)
    bins = sectors(sigma)
    assert [len(block) for block in bins] == [q] * q
    rays = [r for block in bins for r in block]
    for i, r in enumerate(rays):
        assert dot(r, r) > 0 and all(dot(r, v) == 0 for v in rays[:i])
    count = 0
    # Exhaust all sign vectors through q=7, then identity and single sign changes.
    signs = (product((-1, 1), repeat=q) if q <= 7 else
             [tuple(-1 if a == i else 1 for a in range(q)) for i in range(-1, q)])
    for sign in signs:
        for block in bins:
            for r in block:
                y = move(r, sigma, sign, sign)
                assert any(dot(y, t)**2 == dot(y, y) * dot(t, t) for t in block)
                count += 1
    if s:
        for p, t, j in product(range(2), repeat=3):
            errors = 0
            for a in range(q):
                x = sigma[a] if j else a
                x = sigma[x] if p else x
                x = sigma[x] if t ^ j else x
                errors += x != a
            assert errors == 2 * s * (p != t)
    return count


def brute_pack(q, blocks):
    assert sum(blocks) == q * q
    blocks = sorted(blocks, reverse=True)

    @lru_cache(None)
    def search(k, free):
        if k == len(blocks) or blocks[k] == 1:
            return True
        w = blocks[k]
        for i, n in enumerate(free):
            if n >= w and (not i or n != free[i - 1]):
                nxt = list(free)
                nxt[i] -= w
                if search(k + 1, tuple(sorted(nxt))):
                    return True
        return False

    return search(0, (q,) * q)


def orbits(sigma, separate):
    unseen = set(product(sigma, repeat=2))
    sizes = []
    while unseen:
        a, b = next(iter(unseen))
        group = {(a, b), (sigma[a], sigma[b])}
        if separate:
            group |= {(a, sigma[b]), (sigma[a], b)}
        unseen -= group
        sizes.append(len(group))
    return sizes


def main():
    instances = checks = 0
    for q in range(2, 13):
        for s in range(q // 2 + 1):
            instances += 1
            checks += check(q, s)
            sigma = swaps(q, s)
            f = q - 2 * s
            equal = brute_pack(q, orbits(sigma, False))
            separate = brute_pack(q, orbits(sigma, True))
            assert equal == (f * f >= q * (q % 2))
            assert separate == (equal and s * s <= q * (q // 4))
            if (q, s) in [(2, 1), (3, 1), (4, 2), (6, 3)]:
                print(f"q={q} s={s}: shared=True equal={equal} independent={separate}")
    # R562 triangle example, plus a fixed third level. The two odd
    # transports X and XZ send the symmetric ray into the opposite sector.
    sigma = swaps(3, 1)
    bins = sectors(sigma)
    r = bins[0][0]
    y = move(r, sigma, (1, 1, 1), (1, -1, 1))
    assert dot(y, r) == 0 and abs(dot(y, bins[1][0])) == 2
    print("q=3 separate odd phases: symmetric -> antisymmetric verified")
    print(f"{instances} cases: sectors, doublet parity law and two packing rules passed")
    print(f"{checks} shared sign-transport ray checks passed")


if __name__ == "__main__":
    main()
