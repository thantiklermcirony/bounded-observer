"""R358. Exact classical side distributions and two-dimensional amplitudes."""
from fractions import Fraction as F
from itertools import product
from math import prod


def tv(p, q):
    return sum(abs(p[r]-q[r]) for r in p)/2


def law(n, b):
    p = {r: (1+b*prod(r))/2**n for r in product((-1, 1), repeat=n)}
    assert min(p.values()) >= 0 and sum(p.values()) == 1
    # Uniformity on each n-1 subset implies uniformity on all proper subsets.
    for j in range(n):
        for r in p:
            flip = r[:j]+(-r[j],)+r[j+1:]
            assert p[r]+p[flip] == F(2, 2**n)
    assert sum(p[r]*prod(r) for r in p) == b
    return p


def square(z):
    # Complex amplitudes here are Gaussian integers with separately tracked scale.
    assert z.real.is_integer() and z.imag.is_integer()
    return int(z.real)**2 + int(z.imag)**2


def click(z, bit):
    return F(square(1 - 1j*bit*z), 4)


def home(z):
    return F(square(z - 1j), 4)


def check():
    grid = [F(k, 8) for k in range(-8, 9)]
    for n in range(2, 9):
        family = [(b, law(n, b)) for b in grid]
        for (b, p), (c, q) in product(family, repeat=2):
            assert 2*tv(p, q) == abs(b-c)
        cal, main = law(n, F(1)), law(n, F(0))
        assert [click(1, 1), click(-1, 1),
                sum(cal[r]*click(1j*prod(r), 1) for r in cal)] == [F(1, 2)]*2+[1]
        assert [home(1), home(-1),
                sum(main[r]*home(1j*prod(r)) for r in main)] == [F(1, 2)]*3
    u = ((1+0j, -1j), (1+0j, 1j))  # matrix divided by sqrt(2)
    assert [sum(u[a][j].conjugate()*u[a][k] for a in range(2))
            for j, k in product(range(2), repeat=2)] == [2, 0, 0, 2]
    assert [F(square(u[a][0]*u[b][a]), 4)
            for a, b in product(range(2), repeat=2)] == [F(1, 4)]*4
    for rho in grid[8:]:
        joint, independent = law(2, rho), law(2, F(0))
        assert sum(e*joint[e, b] for e, b in joint) == 0
        assert 2*tv(joint, independent) == rho
        idle, sign, pulse = [sum(joint[e, b]*click(z(e), b) for e, b in joint)
                             for z in (lambda e: 1, lambda e: -1, lambda e: 1j*e)]
        assert idle == sign == F(1, 2)
        assert 2*(pulse-idle) == rho
    print('Joint control comparisons:', 7*len(grid)**2, 'with 2 through 8 signs.')
    print('All proper marginals uniform. Both factor-two losses attained.')
    print('Perfect false calibration: (1/2, 1/2, 1). Main gate probabilities all 1/2.')
    print('Four joint site probabilities all 1/4. No physical observations.')


if __name__ == '__main__':
    check()
