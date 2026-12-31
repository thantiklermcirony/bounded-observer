"""Exact checks for Optimal.md. Python 3.10+, standard library only."""
from itertools import combinations, product
from math import isqrt


DIM = 6
E = [tuple(int(i == j) for i in range(DIM)) for j in range(DIM)]
H = ((1, 1, 1, 1), (1, -1, 1, -1), (1, 1, -1, -1), (1, -1, -1, 1))


def dot(v, w):
    return sum(a*b for a, b in zip(v, w))


def norm2(x):
    return dot(x, x)


def inward(j, k, sine):
    """Lower dyadic approximation, error < 5/2^k at every stage."""
    assert j >= 1 and k >= 3
    q = 1 << k
    p = isqrt(3*q*q//4) if sine else q//2

    def triple(t):
        return t*(3*q*q-4*t*t) if sine else t*(4*t*t-3*q*q)

    for _ in range(j):
        lo, hi = (0, 3*q//8) if sine else (7*q//8, q)
        target = p*q*q
        assert triple(lo) <= target < triple(hi)
        while hi-lo > 1:
            m = (lo+hi)//2
            if triple(m) <= target:
                lo = m
            else:
                hi = m
        assert triple(lo) <= target < triple(lo+1)
        p = lo
    return p


def four_squares(n):
    """Try largest coordinates first. A replay guard bounds this small sample."""
    assert n >= 0
    probes = 0
    for x in range(isqrt(n), -1, -1):
        a = n - x*x
        residue = a
        while residue and residue % 4 == 0:
            residue //= 4
        if residue % 8 == 7:  # cannot be a sum of three squares
            continue
        for y in range(isqrt(a), -1, -1):
            b = a - y*y
            for z in range(isqrt(b), -1, -1):
                probes += 1
                assert probes <= 50000, "exercise limit exceeded"
                w = isqrt(b-z*z)
                if w*w == b-z*z:
                    return (x, y, z, w), probes
    raise AssertionError("no four-square representation")


# Integer Clifford algebra on five negative generators. Bit mask 0 means I.
def mul(a, b):
    out = {}
    for s, x in a.items():
        for t, y in b.items():
            # Number of swaps plus cancellations of equal generators.
            neg = sum((t & ((2 << i)-1)).bit_count()
                      for i in range(5) if s & (1 << i))
            mask = s ^ t
            out[mask] = out.get(mask, 0) + (-x*y if neg % 2 else x*y)
    return {s: x for s, x in out.items() if x}


MASKS = (0, 1, 2, 4, 8, 16)


def W(a, adj=False):
    return {s: (-x if adj and s else x) for s, x in zip(MASKS, a) if x}


def reflect(a, x):
    n, b = norm2(a), 2*dot(a, x)
    assert b % n == 0
    return tuple(t - (b//n)*u for u, t in zip(a, x))


def lift(a, b, x):
    """Apply R_a R_b by a word with four primitive unitary factors."""
    # Squared denominators combine, so no irrational arithmetic is needed.
    z = mul(mul(mul(mul(W(a), W(b, True)), W(x)), W(b, True)), W(a))
    v = reflect(a, reflect(b, x))
    assert z == {s: t*norm2(a)*norm2(b) for s, t in W(v).items()}
    return v


def walsh(ids):
    def embed(row):
        return tuple(row[ids.index(i)] if i in ids else 0 for i in range(DIM))
    return embed((0, 1, -1, 0)), embed((-1, 1, 1, 1))


def reduce_one(v):
    odds = [i for i, x in enumerate(v) if x % 2]
    if not odds:
        return tuple(x//2 for x in v), []
    assert len(odds) == 4
    flips = [i for i in odds if v[i] % 4 != 1]
    if len(flips) % 2:
        flips.append(next(i for i in range(DIM) if i not in odds))
    assert len(flips) <= 4
    pairs = [(E[i], E[j]) for i, j in zip(flips[::2], flips[1::2])]
    pairs.append(walsh(odds))
    for a, b in pairs:
        v = lift(a, b, v)
    assert all(x % 2 == 0 for x in v)
    return tuple(x//2 for x in v), pairs


def word(v, k):
    """Return pairs representing the synthesis starting at e_0."""
    assert norm2(v) == 4**k
    start = v
    descending = []
    for _ in range(k):
        v, pairs = reduce_one(v)
        descending.extend(pairs)
    assert norm2(v) == 1
    pairs = []
    if v != E[0]:
        normal = tuple(x-y for x, y in zip(E[0], v))
        spare = next(u for u in E if dot(u, v) == 0)
        pairs.append((spare, normal))
    pairs.extend((b, a) for a, b in reversed(descending))
    x = tuple(t << k for t in E[0])
    for a, b in pairs:
        x = lift(a, b, x)
    assert x == start
    assert 4*len(pairs) <= 12*k+4
    return pairs


def test_masks():
    # All choices of four odd coordinates and all odd residues mod 4.
    count = 0
    for ids in combinations(range(DIM), 4):
        a, b = walsh(ids)
        for u in E:
            two = tuple(2*t for t in u)
            target = list(two)
            for i, row in zip(ids, H):
                target[i] = sum(s*u[j] for s, j in zip(row, ids))
            assert lift(a, b, two) == tuple(target)
        for signs in product((-1, 1), repeat=4):
            v = tuple(signs[ids.index(i)] if i in ids else 0 for i in range(DIM))
            word(v, 1)
            count += 1
    for e in E:
        for sign in (-1, 1):
            word(tuple(sign*t for t in e), 0)
    print("Verified", count, "odd masks, 12 signed basis vectors and all Walsh lifts.")


def main():
    test_masks()
    print("j k   cosine_num sine_num   search_probes gates max_gates")
    for j in range(1, 7):
        k = 10*j+4
        x = inward(j, k, False)
        y = inward(j, k, True)
        rest, probes = four_squares(4**k-x*x-y*y)
        v = (x, -y, *rest)
        gates = 4*len(word(v, k))
        # Distance squared <= 10 sqrt(2) * 2^(-k) < 15 * 2^(-k).
        assert 15*32**(2*j) < 2**k
        assert 3**j * 9**j < 32**j
        print(j, k, x, y, probes, gates, 12*k+4)
    print("All six four-level words verified by exact Clifford products.")
    print("Step error < 32^(-j). Coarse-cycle error < (3/32)^j.")


if __name__ == "__main__":
    main()
