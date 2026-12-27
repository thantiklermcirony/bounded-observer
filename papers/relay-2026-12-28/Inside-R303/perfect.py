"""R303. Prefix ranks, signed merging and an integer no-emission witness."""

from math import comb, isqrt
from itertools import combinations, product
import numpy as np


def choose(n, w):
    return comb(n, w) if 0 <= w <= n else 0


def merge(n, w):
    """Enumerate canonical prefix labels through each signed merging step."""
    m = max(choose(n-1, w), choose(n-1, w-1))
    prefix = set()
    memory = {}
    for j in (0, 1, 2):
        for i, positions in enumerate(combinations(range(n-2), w-j) if w >= j else []):
            x = tuple(int(z in positions) for z in range(n-2))
            prefix.add(x[:-1])
            memory[x] = (j % 2, i)
    assert len(prefix) <= m and len(set(memory.values())) == m
    # Check the last two merges for all four branches. The common
    # amplitude magnitude 1/2 is suppressed until the final inner product.
    words = [x for x in product(range(2), repeat=n) if sum(x) == w]
    branch = []
    for r, s in product([1, -1], repeat=2):
        table = {}
        occupied = [set(), set()]
        amp = []
        for x in words:
            address = memory[x[:-2]], x[-2]
            assert address not in table or table[address] == x[:-1]
            table[address] = x[:-1]
            occupied[x[-1]].add(address)
            amp.append((r if sum(x[-2:]) == 2 else 1)*(s if x[-1] else 1))
        assert max(map(len, occupied)) == m
        assert not (occupied[0] & occupied[1])
        branch.append(amp)
    # Each final map is a signed injective relabeling followed by scale 1/2.
    assert np.all(np.sum(np.array(branch)**2, axis=0) == 4)


def counts():
    for n in range(3, 11):
        for w in range(1, n):
            merge(n, w)
    for n, w in [(8, 4), (48, 4)]:
        print(f"Full shell n={n}, w={w}, labels={comb(n,w)}, "
              f"persistent width={max(comb(n-1,w),comb(n-1,w-1))}")
    cap = sum(min(comb(47, j), 70*comb(7, 4-j)) for j in range(5))
    assert cap == 1689
    print("Eight-site source, 48 pieces, support width at most", cap)


# Integers in object arrays avoid fixed-width overflow. No floating point
# arithmetic enters the signs of the two strict probability certificates.
S = 10**30


def multiply(A, B):
    R, I = A
    X, Y = B
    return (R@X-I@Y)//S, (R@Y+I@X)//S


def power32(A):
    for _ in range(5):
        A = multiply(A, A)
    return A


def unitary(H):
    # Taylor terms at 1/32 of a tick, then five squarings.
    I = np.eye(len(H), dtype=object)*S
    R = I.copy()
    J = np.zeros_like(I)
    term = I
    for k in range(1, 41):
        term = (H@term)//(S*32*k)
        if k % 2:
            J += (-1 if k % 4 == 1 else 1)*term
        else:
            R += (-1 if k % 4 == 2 else 1)*term
    return power32((R, J))


def vacuum():
    basis = list(combinations(range(8), 4))
    n = len(basis)
    H = np.zeros((n, n), dtype=object)
    M = np.zeros_like(H)
    odd = [isqrt(p*S*S) % S for p in (2, 3, 5, 7, 11, 13, 17, 19)]
    for i, x in enumerate(basis):
        H[i, i] = 4*sum(odd[p] for p in x)//5
        M[i, i] = (13*S//10)*sum((p+1) % 8 in x for p in x)
        for p in x:
            for delta, a in ((1, S), (-1, S), (2, 3*S//5), (-2, 3*S//5)):
                q = (p+delta) % 8
                if q not in x:
                    y = tuple(sorted((set(x)-{p}) | {q}))
                    H[i, basis.index(y)] += a
    assert np.array_equal(H, H.T)
    assert all(sum(abs(a) for a in row) < 16*S for row in H)
    U = power32(multiply(unitary(H), unitary(M)))
    seeds = [(0, 2, 4, 6), (1, 3, 5, 7)]
    R = np.zeros((n, 2), dtype=object)
    for j, x in enumerate(seeds):
        R[basis.index(x), j] = S
    J = np.zeros_like(R)
    for beat in range(48):
        R, J = multiply(U, (R, J))
        blocked = [beat % 8 in x for x in basis]
        R[blocked] = J[blocked] = 0
    for j, seed in enumerate(seeds):
        mass = sum(x*x+y*y for x, y in zip(R[:, j], J[:, j]))
        low = isqrt(mass)-10**13
        assert low > 0 and low**2*10**14 > 13*S**2
        print("Vacuum", seed, "probability strictly greater than", low**2, "/ 10^60")


if __name__ == "__main__":
    counts()
    vacuum()
