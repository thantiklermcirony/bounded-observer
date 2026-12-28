"""Reproduce checks for Static.md with Python 3.10+ standard library only."""

from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import combinations
from math import pi, sqrt

if not __debug__:
    raise RuntimeError("Run without -O so assertions are active.")


def matrices(n, ring):
    # compare hard-core hops and the additive exterior-square generator
    # independently, column by column
    edges = [(j, j+1) for j in range(n-1)]
    if ring:
        edges.append((0, n-1))
    states = list(combinations(range(n), 2))
    A = [[0]*n for _ in range(n)]
    for u, v in edges:
        A[u][v] = A[v][u] = 1
    seam = [row[:] for row in A]
    if ring:
        seam[0][-1] = seam[-1][0] = -1
    cols = []
    for i, j in states:
        occ = {i, j}
        destinations = [tuple(sorted(occ ^ {u, v})) for u, v in edges
                        if len(occ & {u, v}) == 1]
        hops = [destinations.count(z) for z in states]
        wedge = [(seam[u][i]*(v == j)-seam[v][i]*(u == j)
                  + (u == i)*seam[v][j]-(v == i)*seam[u][j])
                 for u, v in states]
        assert hops == wedge
        cols.append(hops)
    return A, cols, states


def frequencies(n):
    # For powers of two, eta^n = -1, with eta a primitive 2n-th root.
    # Encode eta^j+eta^-j as a vector in the degree n power basis.
    assert n >= 4 and n & (n-1) == 0
    def vector(j):
        v = [0]*n
        for a in (j, -j):
            v[a % n] += (-1 if (a // n) % 2 else 1)
        return tuple(v)
    basis = [vector(j) for j in range(n//2)]
    assert all(v[j] > 0 and all(x == 0 for x in v[:j])
               for j, v in enumerate(basis))
    assert not any(vector(n//2))
    for j in range(2*n):
        z = vector(j)
        if not any(z):
            assert j % n == n//2
        else:
            v = z if next(x for x in z if x) > 0 else tuple(-x for x in z)
            assert v in basis
            k = basis.index(v)
            # even powers are ordinary. Their target signs coincide
            # also on negative and repeated frequencies
            assert k % 2 == j % 2
            if k % 2 == 0:
                assert (k//2 - j//2) % 2 == 0


def walk(M, start, t):
    # Direct matrix exponential by a Taylor sum. Diagnostic only.
    v = [D(i == start) for i in range(len(M))]
    re = v.copy()
    im = [D(0)]*len(v)
    for k in range(1, 501):
        v = [sum(x*y for x, y in zip(row, v))*t/k for row in M]
        sign = -1 if k % 4 in (1, 2) else 1
        arr = im if k % 2 else re
        for j, x in enumerate(v):
            arr[j] += sign*x
        if max(abs(x) for x in v) < D("1e-55"):
            break
    else:
        raise AssertionError("series did not settle")
    assert abs(sum(x*x+y*y for x, y in zip(re, im))-1) < D("1e-40")
    return [x*x+y*y for x, y in zip(re, im)]


def cosine(x):
    a = D(1)
    total = a
    for k in range(1, 251):
        a *= -x*x/((2*k)*(2*k-1))
        total += a
    return total


def square():
    A, H, states = matrices(4, True)
    # S=0, D=1, O=2
    with localcontext() as ctx:
        ctx.prec = 100
        for t in map(D, ("0.001", "1.25", "2.5", "9.0", "26.71")):
            s = walk(A, 0, t)[2]
            d = walk(H, states.index((0, 1)), t)[states.index((0, 1))]
            assert abs(s-(1-cosine(t)**2)**2) < D("1e-40")
            assert abs(d-((3+cosine(D(8).sqrt()*t))/4)**2) < D("1e-40")


def pell():
    # Exact rational upper bounds, time and asymptotic comparison for context
    r = F(141421356237, 10**11)
    assert r*r < 2
    print("   p     q      T (approx)    bound (up)      T^2 bound (approx)")
    p, q = 1, 1
    for _ in range(7):
        assert p*p-2*q*q == -1 and p % 2 == 1
        T = pi*(p+sqrt(2)*q)/4
        upper = F(22, 7)**2/(8*(p+r*q)**2)
        rounded = -((-upper*10**12)//1)
        assert F(rounded, 10**12) >= upper
        print(f"{p:5d} {q:5d} {T:14.6f}   0.{rounded:012d}   {pi**4/128:.10f}")
        p, q = 3*p+4*q, 2*p+3*q


if __name__ == "__main__":
    for n in range(2, 19):
        matrices(n, False)
        if n >= 3:
            matrices(n, True)
    print("Exact generator checks passed for paths 2..18 and rings 3..18.")
    for k in range(2, 9):
        frequencies(2**k)
    print("Exact power-basis checks passed for 4, 8, 16, 32, 64, 128 and 256.")
    square()
    print("Five high-precision direct evolution checks passed on the square.")
    print("Joint error bounds for both occupations and the original bit.")
    pell()

