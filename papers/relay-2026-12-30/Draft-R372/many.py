"""R372: exact ranks of local hard-core commutator maps in fixed fillings.
Run with Python 3.10+ and the standard library. No floating-point tolerance.
"""

from itertools import combinations
from math import comb, gcd


def masks(sites, k):
    return [sum(1 << i for i in subset) for subset in combinations(sites, k)]


def forced(n, region, edges):
    """Mark the exterior, then mark any unique remaining neighbor."""
    neighbors = [set() for _ in range(n)]
    for i, j, weight in edges:
        assert weight and i != j and j not in neighbors[i]
        neighbors[i].add(j)
        neighbors[j].add(i)
    white = set(region)
    while white:
        for i in range(n):
            if i not in white and len(neighbors[i] & white) == 1:
                white.difference_update(neighbors[i])
                break
        else:
            return False
    return True


def diagonal(mask, n):
    """An integer diagonal with single-site and two-site dependence."""
    active = [i for i in range(n) if (mask >> i) & 1]
    return sum(2 * i + 1 for i in active) + sum(
        ((i + 1) * (j + 2)) % 5 - 2 for i, j in combinations(active, 2)
    )


def hamiltonian(n, basis, edges, energy):
    """Real symmetric test matrices. A hop just exchanges occupied and empty."""
    index = {s: i for i, s in enumerate(basis)}
    H = [dict() for _ in basis]
    for row, state in enumerate(basis):
        value = energy(state, n)
        if value:
            H[row][row] = value
        for i, j, weight in edges:
            if ((state >> i) ^ (state >> j)) & 1:
                col = index[state ^ (1 << i) ^ (1 << j)]
                H[row][col] = weight
    assert all(H[j].get(i) == value for i, row in enumerate(H)
               for j, value in row.items())
    return H


def commutator(H, positions):
    """B has ones in positions and zeros elsewhere. Return sparse vec([H,B])."""
    out = {}
    for row, col in positions:
        for i, w in H[row].items():  # H[i,row] by symmetry
            out[i, col] = out.get((i, col), 0) + w
        for j, w in H[col].items():
            out[row, j] = out.get((row, j), 0) - w
    return {p: v for p, v in out.items() if v}


def columns(n, k, region, basis, H):
    """One column for each accessible local matrix unit, repeated across
    all compatible exterior configurations as an identity on the exterior.
    """
    index = {s: i for i, s in enumerate(basis)}
    exterior = sorted(set(range(n)) - set(region))
    for m in range(max(0, k - len(exterior)), min(k, len(region)) + 1):
        inside = masks(region, m)
        outside = masks(exterior, k - m)
        for a in inside:
            for b in inside:
                yield commutator(H, [(index[a | q], index[b | q]) for q in outside])


def exact_rank(vectors):
    """Fraction-free elimination using integer column operations."""
    pivots = {}
    count = 0
    for col in vectors:
        count += 1
        while col:
            p = min(col)
            if p not in pivots:
                pivots[p] = col
                break
            old = pivots[p]
            a, b = col[p], old[p]
            common = gcd(a, b)
            a, b = a // common, b // common
            col = {i: b * v for i, v in col.items()}
            for i, v in old.items():
                z = col.get(i, 0) - a * v
                if z:
                    col[i] = z
                else:
                    col.pop(i, None)
            assert p not in col
            if col:
                common = gcd(*col.values())
                if common > 1:
                    col = {i: v // common for i, v in col.items()}
    return count, len(pivots)


def check(name, n, region, edges, energy, expect_forced, twin=False):
    is_forced = forced(n, region, edges)
    assert is_forced == expect_forced
    print(f"{name}, N={n}, R={region}, exterior forces={is_forced}")
    print("  k   sector   local   rank   kernel")
    for k in range(n + 1):
        basis = masks(range(n), k)
        H = hamiltonian(n, basis, edges, energy)
        assert not commutator(H, [(i, i) for i in range(len(basis))])
        size, rank = exact_rank(columns(n, k, region, basis, H))
        r = len(region)
        assert size == sum(comb(r, m) ** 2
                           for m in range(max(0, k + r - n), min(r, k) + 1))
        nullity = size - rank
        if twin:
            # The two leaves are 1 and 2. Swap them in every basis state.
            perm = []
            index = {mask: i for i, mask in enumerate(basis)}
            for i, mask in enumerate(basis):
                exchanged = mask ^ 6 if ((mask >> 1) ^ (mask >> 2)) & 1 else mask
                perm.append((index[exchanged], i))
            assert not commutator(H, perm)
            assert any(i != j for i, j in perm) == (0 < k < n)
            assert nullity == (2 if 0 < k < n else 1)
        else:
            assert nullity == 1
        print(f"{k:3d} {len(basis):8d} {size:7d} {rank:6d} {nullity:8d}")
    print()


def main():
    for n, region in [(4, [1, 2, 3]), (6, [1, 2, 3, 4]), (7, [1, 2, 3, 4, 5])]:
        edges = [(i, i + 1, i % 3 + 1) for i in range(n - 1)]
        check("Path", n, region, edges, diagonal, True)
    fork = [(0, 1, 1), (0, 2, 1), (0, 3, 2), (3, 4, 1)]
    check("Twin leaves", 5, [1, 2], fork, lambda mask, n: 0, False, twin=True)
    check("Same graph, shifted leaf 1", 5, [1, 2], fork,
          lambda mask, n: 3 * ((mask >> 1) & 1), False)
    print("All 32 sector ranks and all six swap checks passed.")


if __name__ == "__main__":
    main()
