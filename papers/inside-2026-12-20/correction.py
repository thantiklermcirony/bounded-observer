"""Exact checks for Correction.md. Standard Python only. Run with assertions enabled."""
from fractions import Fraction as F
from itertools import permutations, product
from math import log2

G = tuple(permutations(range(3)))
I = (0, 1, 2)
K = (I, (1, 0, 2))
D = (1, 1, 2)


def mul(g, h):
    return tuple(g[i] for i in h)


def inv(g):
    return tuple(g.index(i) for i in I)


def bit(g):
    return int(g not in K)


def echo(g):
    # Column i of sgn(g) D P_g D^-1 has one entry of modulus D[g(i)] / D[i].
    return sum(F(D[g[i]], D[i])**2 for i in I)


def check_relays():
    for g in G:
        assert echo(g) == (F(21, 4) if bit(g) else 3)
        assert bit(g) == bit(inv(g))
        for k, l in product(K, repeat=2):
            assert bit(mul(k, mul(g, inv(l)))) == bit(g)
    for t in (0, 1):
        assert sum(F(1, 4 * (1 + bit(g))) for g in G if bit(g) == t) == F(1, 2)
    print("Exact echo traces 3 and 21/4. Equal bit masses. Independent turns preserve both.")


def sign(x, y):
    return (-1)**((x & y).bit_count())


def check_chain(n):
    # Enumerate all left configurations, weighting each by the exact product of W/4.
    # The other chain has the identical distribution.
    size = 2**n
    prob = [F(0)]*size
    for chain in product(G, repeat=n):
        bits = sum(bit(g) << j for j, g in enumerate(chain))
        prob[bits] += F(1, (4**n) * 2**bits.bit_count())
    assert prob == [F(1, size)]*size
    # Conditional amplitude matrix compressed into disjoint normalized bit classes.
    rows = [[sign(i, j) for j in range(size)] for i in range(size)]
    for i, u in enumerate(rows):
        for j, v in enumerate(rows):
            assert sum(a*b for a,b in zip(u,v)) == (size if i == j else 0)
    assert rows[0][0]*rows[1][1] == -rows[0][1]*rows[1][0]
    if n <= 3:
        # Twice the purity deficit equals the mean squared four-phase difference.
        total = sum((rows[i][j]*rows[k][l] - rows[i][l]*rows[k][j])**2
                    for i,j,k,l in product(range(size), repeat=4))
        assert F(total, 2*size**4) == 1-F(1, size)
    print(f"n={n}, b=1, Schmidt rank {size}, purity 1/{size}, entropy {n} bits")


def check_triangle(t):
    def amp(a,b,c):
        return t if mul(c, mul(b,a)) == I else 1

    turns = tuple(product(K, repeat=3))
    for a,b,c in product(G, repeat=3):
        for i,j,k in turns:
            assert amp(mul(j,mul(a,inv(i))), mul(k,mul(b,inv(j))),
                       mul(i,mul(c,inv(k)))) == amp(a,b,c)
    rows = [[amp(a,b,c) for b,c in product(G, repeat=2)] for a in G]
    for i,u in enumerate(rows):
        for j,v in enumerate(rows):
            assert sum(a*b for a,b in zip(u,v)) == 6*(t*t+5 if i == j else 2*t+4)
    spectrum = [F((t+5)**2, 6*(t*t+5))] + [F((t-1)**2, 6*(t*t+5))]*5
    assert sum(spectrum) == 1
    # Only log display is floating point. The tail alone has rank 8 and 8 > 6.
    entropy = -sum(float(p)*log2(float(p)) for p in spectrum if p)
    assert 2**3 > len(G)
    print(f"t={t}: closure {F(t*t,t*t+5)}, triangle rank {sum(p>0 for p in spectrum)}, "
          f"triangle {entropy:.6f} bits, with n=3 signed tails {3+entropy:.6f} bits")


if __name__ == "__main__":
    check_relays()
    for n in range(1, 7):
        check_chain(n)
    for t in (1, 2, 100):
        check_triangle(t)
