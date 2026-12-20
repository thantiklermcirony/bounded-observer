"""Exact checks for Coarse.md. Uses the sibling fronts.py and twins.py."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod


def convolution(a, b):
    c = Counter()
    for x, u in a.items():
        for y, v in b.items():
            c[x+y] += u*v
    return c


def axis(q, power):
    a = Counter({0: 1})
    for _ in range(power):
        a = convolution(a, dict.fromkeys(range(q), 1))
    return a


def stencil(q, indices):
    # Unnormalized counts. Two omitted means for tensors, one for divergence.
    axes = [axis(q, 2-indices.count(k)) for k in range(4)]
    return {h: prod(a[x] for a, x in zip(axes, h)) for h in product(*axes)}


def diff(p, i, step):
    out = Counter()
    for h, u in p.items():
        out[h] -= u
        out[h[:i]+(h[i]+step,)+h[i+1:]] += u
    return {h: u for h, u in out.items() if u}


def check_grid(q):
    for i, j in product(range(4), repeat=2):
        p = stencil(q, (i, j))
        assert p == stencil(q, (j, i)) and sum(p.values()) == q**6
        assert diff(p, i, q) == diff(stencil(q, (j,)), i, 1)
        for k in range(4):
            assert max(h[k] for h in p) == (2-(i == k)-(j == k))*(q-1)
    # A common mean fails with the conserved amplitude (2,1,0,0) squared.
    assert 2*(-1)+2 == 0 and (3**q-1)-2*(2**q-1) > 0


def front(q, a, signed):
    # Project the 00 stencil for J=(1,1,0,0)(1,1,0,0)^T onto each phase.
    p = Counter()
    for h, u in stencil(q, (0, 0)).items():
        p[sum(x*y for x, y in zip(a, h))] += u
    power = 2*sum(a[1:])
    assert p == {l: u*q**(6-power) for l, u in axis(q, power).items()}
    if signed:
        # Extra common finite filter 2 - E_0^(-3) E_2^2, preserving constants.
        p = convolution(p, {0: 2, -3*a[0]+2*a[2]: -1})
    den = q**6
    assert sum(p.values()) == den
    assert all(sum(u for k, u in p.items() if k % q == j)*q == den for j in range(q))
    def grouped(r, lag=0):
        return F(sum(u for l, u in p.items() if q*r+l >= lag), den)
    rad = max(map(abs, p))//q+3
    layers = range(-rad, rad+1)
    bias = sum(grouped(r)-(r >= 0) for r in layers)
    assert bias == F(sum((l//q)*u for l, u in p.items()), den)
    if a[0]:
        assert sum(grouped(r, 1)-grouped(r-1) for r in layers) == F(q-1, q)
    if q == 2 and a == (1, 1, 0, 0) and not signed:
        assert grouped(-1) == F(1, 4)
    return bias


def prepared():
    from fronts import ZERO, cell, flux, labels, times
    from twins import lattice, tick
    def group(u):
        sums = [u[r]+2*u[r+1]+u[(r+2) % len(u)] for r in range(0, len(u), 2)]
        assert all(v % 4 == 0 for v in sums)
        return [v//4 for v in sums]
    fine = [4]*8+[0]*8
    coarse = group(fine)
    assert coarse == [4, 4, 4, 3, 0, 0, 0, 1]
    for profile in (fine, coarse):
        size = len(profile)
        links = lattice((size,), ((1,), (0,), (0,)))
        cells = [labels(times(u, cell(2, 2))) for u in profile]
        baseline = flux(labels(ZERO))
        for u, pattern in zip(profile, cells):
            t = flux(pattern)
            for i, j in product(range(4), repeat=2):
                assert t[i][j]-baseline[i][j] == 16*u*int(i < 2 and j < 2)
        def at(t):
            gas = {(r,): cells[(r+t) % size] for r in range(size)}
            return gas, gas
        for t in range(size):
            assert tick(at(t), links) == at(t+1)
            assert tick(at(t+1), links, inverse=True) == at(t)
    delayed = group(fine[-1:]+fine[:-1])
    assert (16*delayed[0], 16*coarse[-1]) == (48, 16)
    print("Twin gas, 16 fine and 8 coarse ticks reversed. Delayed readings 48 vs 16.")


def run():
    for q in range(2, 7):
        check_grid(q)
        for n, p in product(range(3), range(2, 6)):
            second = {q*i: v for i, v in axis(p, n).items()}
            assert convolution(axis(q, n), second) == axis(p*q, n)
        for signed in (False, True):
            a, c, ac = (front(q, phase, signed)
                        for phase in [(1, 1, 0, 0), (0, 0, 1, 0), (1, 1, 1, 0)])
            assert ac-a-c == F(q-1, 2*q)
        print("q", q, "three-front bias difference", ac-a-c,
              "integrated delay mismatch", F(q-1, q))
    print("80 four-dimensional stencil identities and 60 composition checks passed.")
    print("30 projected fronts including signed offsets, 20 moving delay tests passed.")
    prepared()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    run()
