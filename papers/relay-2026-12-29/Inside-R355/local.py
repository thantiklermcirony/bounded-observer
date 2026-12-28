"""Exact finite checks for Local.md. Standard library, integer arithmetic."""

from collections import Counter
from itertools import product
from math import comb

if not __debug__:
    raise RuntimeError("Assertions required.")


def micro(length, layers):
    """Build the full directed hopping relation before reducing to shells."""
    L, k = length, layers
    state = [(mask, w) for mask in range(1 << L)
             for w in product(range(k), repeat=mask.bit_count())]
    index = {x: i for i, x in enumerate(state)}
    assert len(index) == len(state) == (1 + k)**L
    position = [len(w) for _, w in state]
    near = [set() for _ in state]
    for a, (mask, w) in enumerate(state):
        for bit in range(L):
            if (mask >> bit) & 1:
                continue
            for colour in range(k):
                b = index[mask | (1 << bit), w + (colour,)]
                near[a].add(b)
                near[b].add(a)
    for a, row in enumerate(near):
        j = position[a]
        # Incoming counts determine the action on uniform shell sums.
        assert sum(position[b] == j-1 for b in row) == j
        assert sum(position[b] == j+1 for b in row) == k * (L-j)
        for b in row:
            i = position[b]
            assert (i+j) % 2 == 1  # sign reversal of the real hopping
            # V^* i[K,P_{>r}] V in units of g. Factor i^(1+j-i).
            phase = (1+j-i) % 4
            assert phase in (0, 2)
            for r in range(L):
                term = (1-phase) * (int(i > r) - int(j > r))
                assert term == int(min(i, j) == r)
    two = Counter(b for a in near[0] for b in near[a] if position[b] != 0)
    assert set(two.values()) == ({2} if L >= 2 else set())
    assert sum(x*x for x in two.values()) == 2 * L * (L-1) * k*k
    return len(state)


def multiply(left, right):
    cols = list(zip(*right))
    return [[sum(x*y for x, y in zip(row, col)) for col in cols]
            for row in left]


def rotation(L, c, s):
    """Symmetric power of [[c,-s],[s,c]], omitting scalar normalization.

    Entry (r,j) sums amplitudes from all input strings of weight j to
    one fixed output string of weight r. h is the size of the overlap.
    """
    def entry(r, j):
        return sum(comb(r, h)*comb(L-r, j-h)*(-1)**(j-h) *
                   s**(r+j-2*h)*c**(L-r-j+2*h)
                   for h in range(max(0, r+j-L), min(r, j)+1))
    return [[entry(r, j) for j in range(L+1)] for r in range(L+1)]


def shell(L):
    """Use unnormalized shell sums with Gram entries binomial(L,j).

    D_j=(-i)^j. In this basis D^* U D is a real symmetric power
    rotation, and the active probe uses V=D. Position commutes with D.
    """
    ix = range(L+1)
    weight = [comb(L, j) for j in ix]
    X = [[r*int(j == r-1)+(L-r)*int(j == r+1) for j in ix] for r in ix]
    W = rotation(L, 1, 1)
    full = rotation(L, 0, 1)
    assert multiply(W, W) == [[2**L * x for x in row] for row in full]
    for i in ix:
        for j in ix:
            assert full[i][j] == (-1)**j * int(i+j == L)
    # The measured shifted position 2J-L after the active rotation.
    matrix = [[sum(W[r][i]*weight[r]*(2*r-L)*W[r][j] for r in ix)
               for j in ix] for i in ix]
    for i in ix:
        for j in ix:
            assert sum(W[r][i]*weight[r]*W[r][j] for r in ix) == (
                2**L * weight[i] * int(i == j))
            assert matrix[i][j] == 2**L * weight[i] * X[i][j]
    # Regional energy in units of a, with a positive offset mu/a=L+1.
    H = [[matrix[i][j] + 2**L*weight[i]*(L+1)*int(i == j)
          for j in ix] for i in ix]
    tested = 0
    for start in ix:
        for last in range(start, L+1):
            P = [int(start <= r <= last) for r in ix]
            for i in ix:
                for j in ix:
                    signed = P[i]*P[j] - (1-P[i])*(1-P[j])
                    target = (P[i]+P[j])*(X[i][j]+(L+1)*int(i == j))
                    assert (1+signed)*H[i][j] == 2**L*weight[i]*target
            tested += 1
    # A real initial packet on the left and its staggered twin.
    # After rephasing by D^*, the twins are complex conjugates.
    # Check two real and imaginary columns with a mid-flight filter.
    packet = [j+1 if 2*j < L else 0 for j in ix]
    def columns(sign):
        return [[packet[j]*sign**j*(1, 0, -1, 0)[j % 4],
                 packet[j]*sign**j*(0, 1, 0, -1)[j % 4]] for j in ix]
    a, b = columns(1), columns(-1)
    for c, s, mult in [(3, 4, [1]*len(ix)), (4, 3, [j % 3 for j in ix])]:
        O = rotation(L, c, s)
        a = multiply(O, [[x*mult[j] for x in a[j]] for j in ix])
        b = multiply(O, [[x*mult[j] for x in b[j]] for j in ix])
        assert all(x == v and y == -w for (x, y), (v, w) in zip(a, b))
    return tested


def minor_signs(L, p, q):
    """Leading determinants of p I - q X_left, X in units of a."""
    older, last = 1, p
    yield last
    for i in range(1, (L-1)//2+1):
        older, last = last, p*last - q*q*i*(L-i+1)*older
        yield last


def bound(L):
    if L == 1:
        assert list(minor_signs(L, 0, 1)) == [0]
        return "0"
    d = list(minor_signs(L, L-2, 1))
    if L % 2 == 0:
        assert d[-1] == 0 and all(x > 0 for x in d[:-1])
        return f"{L-2}/{L}"
    assert d[-1] < 0
    # Sylvester criterion, testing p/q = L * trial ratio.
    low, high, scale = 0, 100000, 100000
    while high-low > 1:
        mid = (low+high)//2
        if all(x > 0 for x in minor_signs(L, L*mid, scale)):
            high = mid
        else:
            low = mid
    assert not all(x > 0 for x in minor_signs(L, L*low, scale))
    assert all(x > 0 for x in minor_signs(L, L*high, scale))
    return f"[{low}/{scale},{high}/{scale})"


if __name__ == "__main__":
    cases = [(1, 3), (2, 1), (3, 2), (4, 4), (5, 2), (6, 3), (7, 2)]
    sizes = [micro(L, k) for L, k in cases]
    print(f"Microscopic hopping, phase currents, two-step leakage: {cases}")
    print(f"Component sizes: {sizes}")
    tests = sum(shell(L) for L in range(1, 17))
    print(f"Shell reflection, energy assay, filtered twins: L=1 to 16.")
    print(f"Regional energy reconstruction: {tests} intervals.")
    print("Passive minimax error divided by bandwidth radius B:")
    for length in (1, 2, 3, 4, 5, 8, 15, 16, 31, 32, 63, 64, 127, 128):
        print(f"L={length}: {bound(length)}")
