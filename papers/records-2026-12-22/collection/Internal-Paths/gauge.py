"""Exact finite checks for Gauge.md, Python 3.10+ standard library."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

if not __debug__:
    raise SystemExit("Assertions must be enabled")


def pair_test():
    # A one-letter star-monoid with a^2 = 1 realizes both scalar channels.
    cases = [(a * a, a, F((1 + a)**2, 4), F((1 - a)**2, 4))
             for a in (1, -1)]
    assert cases == [(1, 1, 1, 0), (1, -1, 0, 1)]
    print("scalar (channel, G, plus, minus)", *[tuple(map(int, t)) for t in cases])

    # Tensor product of three pure normalized Choi states.
    # Matrices are stored in row-major order. The square roots cancel.
    X = (0, 1, 1, 0)
    Z = (1, 0, 0, -1)
    P = (0, -1, 1, 0)   # X Z
    gates = (X, Z, P)
    words = ((0, 1, 2), (0, 2, 1))
    dim = 2**len(gates)
    wires = list(product(range(4), repeat=3))
    psi = [X[i] * Z[j] * P[k] for i, j, k in wires]

    def link(order, ix):
        return int(all(ix[j] % 2 == ix[k] // 2
                       for j, k in zip(order, order[1:] + order[:1])))

    def dot(v, w):
        return sum(a*b for a, b in zip(v, w))

    f, g = [[link(w, ix) for ix in wires] for w in words]
    assert dot(psi, psi) == dot(f, f) == dot(g, g) == dim
    assert (dot(f, psi), dot(g, psi)) == (-2, 2)
    plus, minus = (F(dot([a+s*b for a, b in zip(f, g)], psi)**2, 4*dim**2)
                   for s in (1, -1))
    assert (plus, minus) == (0, F(1, 16))
    assert 16*(plus-minus) == -1
    print("X Z P and X P Z, Choi effects + and -", plus, minus,
          "recovered G", 16*(plus-minus))


def diamond():
    edges = ((0, 1), (1, 3), (0, 2), (2, 3))
    nodes = list(product(range(4), repeat=4))
    loops = defaultdict(set)
    for h in nodes:
        loops[(h[0]+h[1]-h[2]-h[3]) % 4].add(h)
    for fiber in loops.values():
        h = min(fiber)
        orbit = {tuple((e+x[t]-x[s]) % 4 for e, (s, t) in zip(h, edges))
                 for x in nodes}
        assert orbit == fiber and len(orbit) == 64
    assert len(loops) == 4
    print("diamond, phases modulo 4: assignments", len(nodes),
          "vertex gauge orbits", len(loops), "size each", len(orbit))


def real_index(z, n):
    # cos(2 pi z/n) is injective on the representatives 0,...,floor(n/2).
    return min(z % n, -z % n)


def lattice():
    # Unit phases of four coordinates a, b, ab, aab. This checks the
    # lattice calculation on abstract phase arrays, without a matrix fit.
    n = 6
    signatures = defaultdict(set)
    for a, b, c, d in product(range(n), repeat=4):
        u = c-a-b
        v = d-2*a-b
        sig = tuple(real_index(t, n) for t in (u, v, u-v))
        signatures[sig].add((a, b, c, d))
    for fiber in signatures.values():
        a, b, c, d = min(fiber)
        orbit = {((s*a+i) % n, (s*b+j) % n, (s*c+i+j) % n, (s*d+2*i+j) % n)
                 for i, j in product(range(n), repeat=2) for s in (-1, 1)}
        assert orbit == fiber
    assert len(signatures) == 20
    print("four-coordinate lattice test", n**4, "phase arrays",
          len(signatures), "orbits up to shifts and inversion")


def verify_group(mods):
    """Compare the kernel criterion with every real measurement menu."""
    n = lcm(*mods)
    elements = list(product(*(range(m) for m in mods)))

    def neg(x):
        return tuple(-a % m for a, m in zip(x, mods))

    reps = [x for x in elements if x <= neg(x)]
    chars = reps[1:]  # sign duplicates and the trivial character do nothing
    vals = {a: {x: real_index(sum(i*j*(n//m) for i, j, m in zip(a, x, mods)), n)
                for x in elements} for a in chars}
    full = (1 << len(chars)) - 1
    kernels = {}
    passed = 0
    extra = 0
    for mask in range(full+1):
        menu = [a for j, a in enumerate(chars) if mask >> j & 1]
        signatures = {tuple(vals[a][x] for a in menu) for x in reps}
        separates = len(signatures) == len(reps)
        passed += separates
        # Record images of NONZERO kernel elements in G/2G.
        def parity(x):
            return tuple(i % gcd(2, m) for i, m in zip(x, mods))
        kernels[mask] = {parity(x) for x in elements[1:]
                         if all(vals[a][x] == 0 for a in menu)}
        sub = mask
        criterion = True
        stricter = True
        while True:
            a, b = kernels[sub], kernels[mask ^ sub]
            if a and b:
                stricter = False
            if a & b:
                criterion = False
                break
            if not sub:
                break
            sub = (sub-1) & mask
        assert separates == criterion, (mods, menu)
        extra += criterion and not stricter
    print("group", mods, "menus", full+1, "separating", passed,
          "separating despite a split into two nonfaithful sets", extra)


def charges():
    n = 60
    for q in (2, 3, 5):
        assert gcd(q, n) > 1
    assert all(gcd(q, r) == 1 for q, r in ((2, 3), (3, 5), (2, 5)))
    for menu in ((2, 3), (2, 3, 5)):
        def signature(k):
            return tuple(real_index(q*k, n) for q in menu)
        sizes = Counter(signature(k) for k in range(n//2+1))
        if len(menu) == 2:
            assert signature(5) == signature(25) and 5 != n-25
        else:
            assert len(sizes) == 31 and max(sizes.values()) == 1
            assert signature(5) != signature(25)
        print("Z/60 charges", menu, "distinct real readings", len(sizes),
              "of 31 inversion classes, k=5,25", signature(5), signature(25))
    # Full complex phase readings with charges 2 and 3 already suffice.
    assert len({(2*k % n, 3*k % n) for k in range(n)}) == n


if __name__ == "__main__":
    pair_test()
    lattice()
    diamond()
    for group in ((12,), (2, 2), (2, 6), (4, 4)):
        verify_group(group)
    charges()
    print("All exact checks passed.")
