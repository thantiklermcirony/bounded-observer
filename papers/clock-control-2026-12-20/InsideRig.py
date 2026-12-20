"""Two self-triggered four-direction comparisons. Standard library, exact arithmetic."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb

# Site bit order x, y, p, r. Local matrix numerators are Gaussian integers.
A = ((1, -1), (1, 1), (2, 0), (3, 1))
V = tuple(1 + 3 * q // e for e, q in A)
assert V == (-2, 4, 1, 2)
ONE, ZERO = (1, 0), (0, 0)


def mul(a, b):
    return a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0]


def conj(a):
    return a[0], -a[1]


def add(d, k, a):
    r, i = d.get(k, ZERO)
    if (r+a[0], i+a[1]) == ZERO:
        d.pop(k, None)
    else:
        d[k] = r+a[0], i+a[1]


def charge(b):
    return tuple(sum(A[j][i] for j in range(4) if (b >> j) & 1)
                 for i in (0, 1))


def column(tag, b, h, m):
    """List of (outgoing pattern, numerator) and power of sqrt(2) below."""
    if tag == 'S' and b & 7 in (3, 4):
        return [((b ^ 7, h, m), ONE)], 0
    if tag in ('O', 'D') and b & 14 in (8, 6):
        read = int(tag == 'D')
        side = (b & 14) == 6
        u = (0, -1) if read and not side else ONE
        v = (-u[0], -u[1]) if side else u
        return [(((b & 1) | 8, h ^ read, m), u),
                (((b & 1) | 6, h ^ read, m ^ read), v)], 1
    return [((b, h, m), ONE)], 0


def check_gates():
    for tag in ['.', 'O', 'S', 'D']:
        cols = {}
        for key in product(range(16), range(2), range(2)):
            c, t = column(tag, *key)
            assert all(charge(y[0]) == charge(key[0]) for y, a in c)
            cols[key] = dict(c), t
        for k, (a, h) in cols.items():
            for l, (b, _) in cols.items():
                ip = {}
                for y, v in a.items():
                    if y in b:
                        add(ip, 0, mul(conj(v), b[y]))
                assert ip == ({0: (2**h, 0)} if k == l else {})


def rates(kind, e, q):
    # Powers of w=exp(i*g*delta/27) per full lattice tick.
    f = (Fraction(q**4, e**2), e*e, e*q, q*q)[kind]
    value = Fraction(27*f, e)
    assert value.denominator == 1
    return int(value)


def shift(field):
    """Compare simultaneous transport against serialized adjacent swaps."""
    L = len(field)
    a = [0]*L
    b = list(field)
    for j, v in enumerate(V):
        bit = 1 << j
        for i in range(L):
            a[(i+v) % L] |= field[i] & bit
        for _ in range(abs(v)):
            pairs = range(L-1) if v < 0 else range(L-2, -1, -1)
            for i in pairs:
                flip = (b[i] ^ b[i+1]) & bit
                b[i] ^= flip
                b[i+1] ^= flip
    assert a == b
    return tuple(a)


def run(n, kind, z):
    L = 16*n + 1
    sites = {0: 'O', 2*n: 'S', 4*n: 'S', 6*n: 'D'}
    data = [0]*L
    data[0], data[6*n] = 8, 1
    # Every entry is (occupation tuple, ready bit, memory, w-exponent).
    paths = {(tuple(data), 0, 0, 0): ONE}
    den = 0
    for k in range(3*n+1):
        for i in range(L):
            out, powers = {}, set()
            for (data, h, m, e), amp in paths.items():
                c, t = column(sites.get(i, '.'), data[i], h, m)
                powers.add(t)
                for (b, r, s), weight in c:
                    w = data[:i] + (b,) + data[i+1:]
                    add(out, (w, r, s, e), mul(amp, weight))
            assert len(powers) == 1
            den += powers.pop()
            paths = out
        out = {}
        for (data, h, m, e), amp in paths.items():
            assert h == int(k == 3*n)
            assert tuple(map(sum, zip(*(charge(b) for b in data)))) == (4, 0)
            if k == 3*n:
                assert data[0] == 1 and data[6*n] == (6 if m else 8)
                assert sum(data) == 1 + data[6*n]
                continue
            phase = L * rates(kind, 3, -1)
            for b in data:
                for j, a in enumerate(A):
                    if b & (1 << j):
                        phase += rates(kind, *a)
            add(out, (shift(data), h, m, e + z*phase), amp)
        if k < 3*n:
            paths = out
    assert den == 2
    return paths  # common amplitude denominator 2


def ip(left, right, sign=False):
    p = {}
    for (d, h, m, e), a in left.items():
        for (u, j, b, f), c in right.items():
            if (d, h, m) == (u, j, b):
                weight = mul(conj(a), c)
                if sign and m:
                    weight = -weight[0], -weight[1]
                add(p, f-e, weight)
    return p  # common denominator 4


def check_run(n, kind):
    blank, test = (run(n, kind, z) for z in (0, 1))
    assert ip(blank, blank) == ip(test, test) == {0: (4, 0)}
    assert ip(blank, blank, True) == {}
    expected = {-24*n: (0, -2), 24*n: (0, 2)} if not kind else {}
    assert ip(test, test, True) == expected
    overlap = ip(blank, test)
    square = {}
    for a, c in overlap.items():
        for b, d in overlap.items():
            add(square, a-b, mul(c, conj(d)))
    control = {0: (8, 0), -24*n: (4, 0), 24*n: (4, 0)}
    assert square == (control if not kind else {0: (16, 0)})


def check_clock():
    n, L = 1, 17
    M = (33*n+1)*L
    N = 2*M
    ready = 33*n*L + 6*n + 1
    assert ready < M
    # Squared inward/outward couplings in the symmetric spin representation.
    for j in range(N):
        assert (N-j)*comb(N, j) == (j+1)*comb(N, j+1)
    # Exact endpoint of the stated read window, p=3/4.
    weights = [comb(N, j)*3**j for j in range(N+1)]
    assert sum(weights) == 4**N
    tail = Fraction(sum(weights[:ready]), 4**N)
    assert 0 < tail < Fraction(3, 4)**M < Fraction(1, 10**72)
    print(f"Cursor n=1: {M} gates, {N+1} positions, ready at {ready}.")
    print("At p=3/4 the unready probability is below 10^-72.")


if __name__ == '__main__':
    check_gates()
    print("All four local rules are unitary and conserve both labels, all 64 inputs each.")
    for n in (1, 2, 3, 4, 5, 9):
        for kind in range(4):
            check_run(n, kind)
        print(f"n={n}: signal sin({-24*n} g delta/27), blank and three quadratic controls zero.")
    print("Local flags, serial swaps, normalization and selector coherence checked symbolically.")
    check_clock()
    print("Finite model checks only. No measurements.")
