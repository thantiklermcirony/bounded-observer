"""R351. Fixed-tick preparations. Exact replay needs only the standard library."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

# Chronological letters. Each letter starts with U^5, flip e, U.
# The suffix E or H flips that coordinate. The suffix I does nothing.
# Word, upper bound on distance in units of 1e-9, failure in units of 1e-12.
WORDS = (
    ("EHEEEEHHHEHHEEEHEEHEEHI", 97011, 2033000),
    ("EEHHHEHEHEHEHHEEHEEEEHEEHHHHI", 16644, 59840),
    ("EHEEEHEEHHEEEEEEHHHHEEEHHHEHHHEEHEHI", 2448, 1294),
)


def prepare(word):
    # The orthonormal basis coefficients are x, sqrt(3)*y, z.
    x, y, z = F(1), F(0), F(0)
    for s in word:
        assert s in "EHI"
        d = (3*x+3*y+2*z)/8
        x, y, z = x-3*d, y-d, z-2*d
        if s == "E":
            x = -x
        if s == "H":
            y = -y
        assert x*x+3*y*y+z*z == 1
    return x, y, z


def root_bounds(n):
    m = 10**36
    t = isqrt(n*m*m)
    assert t*t < n*m*m < (t+1)**2
    return F(t, m), F(t+1, m)


# Independent replay with physical bond amplitudes b and site amplitudes
# -i sqrt(3) y. Use the first bond 01 and check either incident site.
edges = tuple(combinations(range(4), 2))


def tick(b, y):
    bt_b = [F(0)]*4
    for x, (i, j) in zip(b, edges):
        bt_b[i] += x
        bt_b[j] -= x
    return (
        [x-(bt_b[i]-bt_b[j]+6*(y[i]-y[j]))/8 for x, (i, j) in zip(b, edges)],
        [u+(2*x-4*u+sum(y))/8 for u, x in zip(y, bt_b)],
    )


def replay(word, h, target):
    b, y = [F(1)] + [F(0)]*5, [F(0)]*4
    for s in word:
        for _ in range(5):
            b, y = tick(b, y)
        b[0] = -b[0]
        b, y = tick(b, y)
        if s == "E":
            b[0] = -b[0]
        if s == "H":
            y[h] = -y[h]
    x, u, z = target
    row = (1, -1, 0, 0)
    assert b == [x] + [-z*(row[i]-row[j])/4 for i, j in edges[1:]]
    assert y == [a*(u if i == h else z/2) for i, a in enumerate(row)]


def verify(word, distance_limit, error_limit):
    x, y, z = prepare(word)
    for h in (0, 1):
        replay(word, h, (x, y, z))
    assert x > 0 and y > 0
    hi, lo = [2-a*x-b*y for a, b in zip(root_bounds(2), root_bounds(6))]
    assert 0 < lo < hi < F(distance_limit, 10**9)**2 < F(1, 10**8)
    assert 216*hi < F(error_limit, 10**12)
    k = len(word)
    questions, passes, echoes, frames = 2, 2, 3, 2
    copies = questions*passes*echoes
    ticks = copies*(9+frames*6*k)
    assert copies*frames == 24 and ticks == 108+144*k
    print(f"k={k}   {ticks} ticks   {word}")
    print(f"  x={x}   y={y}   z={z}")
    print(f"  distance < {distance_limit}e-9   joint failure < {error_limit}e-12")


def search(k):
    # Optional only. Floating-point nearest neighbour proposes a candidate.
    import numpy as np
    from scipy.spatial import cKDTree

    v = np.array([3., np.sqrt(3), 2.])/4
    reflection = np.eye(3) - 2*np.outer(v, v)
    signs = np.array([[-1., 1., 1.], [1., -1., 1.]])

    def branch(a):
        return (a[:, None, :]*signs[None, :, :]).reshape(-1, 3)

    left = np.array([[1., 0., 0.]])
    right = (np.array([[1., 1., 0.]])/np.sqrt(2)) @ reflection
    m, n = k//2, k-1-k//2
    for _ in range(m):
        left = branch(left @ reflection)
    for _ in range(n):
        right = branch(right) @ reflection
    d, i = cKDTree(left).query(right, k=1)
    j = int(np.argmin(d))

    def spell(z, size):
        return format(z, "0"+str(size)+"b").replace("0", "E").replace("1", "H")

    return spell(i[j], m) + spell(j, n)[::-1] + "I"


if __name__ == "__main__":
    for word, dist, err in WORDS:
        if "--search" in sys.argv:
            candidate = search(len(word))
            if candidate != word:
                print("Alternative search result. Checking it as well.")
                verify(candidate, dist, err)
        verify(word, dist, err)
    print("Exact reduced and ten-coordinate replays agree for both contact choices.")
