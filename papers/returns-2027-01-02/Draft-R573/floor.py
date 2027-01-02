"""R573. Independent checks of the equal additive variance correction."""
from fractions import Fraction as F
from itertools import product
from math import log, prod, sqrt

import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def score(b, direction, x1, y1, x2, y2):
    u1, v1 = (2*x1-1)*y1, (1-x1)*(2*y1-1)
    u2, v2 = (2*x2-1)*y2, (1-x2)*(2*y2-1)
    return (2*direction-1)*((1-b)*u1*u2-b*v1*v2)


def distribution(r, sx, sy, sz):
    # Enumerate the entire six-bit law before comparing with the formula.
    p, q, t = r/(1+r), sx/(sx+sy), sy/(sy+sz)
    mass = [F(0), F(0), F(0)]  # minus, zero, plus
    for bits in product((0, 1), repeat=6):
        prob = prod(h if bit else 1-h
                    for bit, h in zip(bits, (p, p, q, t, q, t)))
        outcome = score(*bits)
        assert -1 <= outcome <= 1
        mass[outcome+1] += prob
    assert sum(mass) == 1
    c = sy/((sx+sy)*(sy+sz))
    mu = (r-1)*c**2*((sx-sy)**2-r*(sy-sz)**2)/(1+r)**2
    assert mass[2]-mass[0] == mu
    assert mass[2]+mass[0] == (1-p)*t**2+p*(1-q)**2
    return tuple(mass)


def law(d, h, reverse=False):
    # W_y/W_x = 2^d. The reference variance R_y is one.
    r, a = F(2**d), F(2**(d-2))
    if reverse:
        r, a = 1/r, 1/a
    return distribution(r, a+h, 1+h, 1/a+h)


def controls():
    total = 0
    for d in range(3, 11):
        for h in (F(0), F(1, 4), F(1), F(10), F(100)):
            pm = law(d, h)
            assert pm == law(d, h, True)
            mu = pm[2]-pm[0]
            assert mu == 0 if d == 4 else mu*(d-4) > 0
            if d == 4 and h:
                # Using the original two-volume test would give a false sign.
                p, q = F(16, 17), (4+h)/(5+2*h)
                assert (2*p-1)*((1-p)*q*q-p*(1-q)**2) < 0
            equal = distribution(F(1), 1+h, 1+h, 1+h)
            assert equal[2] == equal[0]
            total += 3
    print(total, "exact six-bit laws checked, including reversal and equal sizes")
    # Failure of the spacing rule. In d=4 let R_y=1 and R_z=1/2,
    # so the second volume ratio is four instead of sixteen.
    uneven = distribution(F(16), F(4), F(1), F(1, 2))
    assert uneven[2] > uneven[0]
    print("Uneven spacing in 4D gives a spurious positive sign")
    for h in (F(0), F(1, 4), F(1), F(10), F(100)):
        a, _, b = law(5, h)
        print("5D floor/signal %6.2f  mean %.9f  nonzero %.6f"
              % (h, b-a, a+b))


def raw_energies():
    # Test actual Gaussian signal plus independent Gaussian noise draws.
    rng = np.random.default_rng(573818)
    n = 150_000
    for a, b, h in [(4., 1., .25), (1., .25, .25), (.125, 1., 10.)]:
        def energy(signal):
            z = (sqrt(signal)*rng.standard_normal((n, 2))
                 + sqrt(h)*rng.standard_normal((n, 2)))
            return np.sum(z*z, axis=1)
        q = (a+h)/(a+b+2*h)
        measured = np.mean(energy(a) > energy(b))
        assert abs(measured-q) < .006
    print("Three Gaussian energy races within 0.006 of predicted probabilities")


def aggregate():
    rng = np.random.default_rng(573819)
    # Sample the exact score law in aggregate. Each entry is a separate design.
    h = F(1, 4)
    cases = [("3D", law(3, h), -1), ("4D", law(4, h), 0),
             ("5D", law(5, h), 1), ("5D high floor", law(5, F(10)), 0),
             ("4D raised middle floor",
              distribution(F(16), 4+h, F(7, 4), F(1, 4)+h), -1)]
    n = 6_000_000
    radius = sqrt(2*log(2*len(cases)/.01)/n)
    print(n, "synthetic scores per case, simultaneous 99%% radius %.8f" % radius)
    for name, law3, expected in cases:
        neg, zero, pos = rng.multinomial(n, np.asarray(law3, dtype=float))
        estimate = (pos-neg)/n
        true = float(law3[2]-law3[0])
        assert abs(estimate-true) < radius
        decision = 1 if estimate > radius else -1 if estimate < -radius else 0
        assert decision == expected
        print("%-22s mean % .8f  observed % .8f  - %d  0 %d  + %d"
              % (name, true, estimate, neg, zero, pos))


if __name__ == "__main__":
    controls()
    raw_energies()
    aggregate()
