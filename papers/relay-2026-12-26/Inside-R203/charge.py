"""Daniel John Murray · The Bounded Observer · R203 · 26 December 2026
Numerical checks for Charge.md. Standard Python only. No physical data.
"""
from math import log, sqrt
from random import Random


def unit(p):
    norm = sqrt(sum(x*x for x in p))
    return tuple(x/norm for x in p)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def spread(xs):
    return max(xs) - min(xs)


axes = [(1, 0, 0), (0, 1, 0), (0, 0, 1), unit((1, 1, 0))]
zero = (0, 0, 0)


def reading(v, n, b, c, shift):
    # Evaluate the four-momentum first, independently of the support formula.
    gamma = 1/sqrt(1-dot(v, v))
    q = gamma*(1-dot(n, v))
    if b == 1:
        weight, ray = c*q, -c*log(q)
        support = c*q*(1-log(q))/gamma
    else:
        weight = c*q**b
        ray = weight*b/((1-b)*q)
        support = weight/((1-b)*gamma)
    energy = shift[0] + weight*gamma + ray
    p = tuple(a + weight*gamma*x + ray*y for a, x, y in zip(shift[1:], v, n))
    ref = shift[0] + 12 - dot(v, shift[1:]) - dot(v, (0.2, -0.4, 0.1))
    value = ref - energy + dot(v, p)
    assert abs(value - (12 - dot(v, (0.2, -0.4, 0.1)) - support)) < 1e-11
    return value


def sample(n, b, c, r, shift=(0, 0, 0, 0)):
    vs = [zero] + [tuple(sign*r*x for x in e) for e in axes for sign in (1, -1)]
    return [reading(v, n, b, c, shift) for v in vs]


def contrasts(values, s):
    return [(values[j]+values[j+1]-2*values[0])/(2*(1-s)) for j in range(1, 9, 2)]


def main():
    rng = Random(203)
    r = 1/sqrt(2)
    s = sqrt(1-r*r)
    sharp = unit((1, 1, sqrt(2)))
    width = spread([dot(sharp, e)**2 for e in axes])
    assert abs(width-0.25) < 1e-13
    print(f"Sharp projection spread {width:.6f}")
    for b in (-0.5, 0.0, 0.5, 1.0):
        ms = contrasts(sample(unit((1, 1, 1)), b, 1, r), s)
        assert spread(ms[:3]) < 1e-12
        if b != 0:
            assert spread(ms) > 0.01
        print(f"b={b:4.1f}  three axes {spread(ms[:3]):.6f}  four directions {spread(ms):.6f}")
    factor = 16/(s*s*(1+s)*(1-s))
    assert abs(factor - 64) < 1e-10
    print(f"Zero observed spread multiplier {factor:.6f}")
    err = 0.002
    total = 0
    for _ in range(512):
        n = unit([rng.gauss(0, 1) for _ in range(3)])
        assert spread([dot(n, e)**2 for e in axes]) >= 0.25-1e-13
        c = rng.uniform(0.2, 2.5)
        r = rng.uniform(0.2, 0.95)
        s = sqrt(1-r*r)
        for b in (-0.9, -0.35, 0, 0.2, 0.8, 1):
            values = sample(n, b, c, r)
            shifted = sample(n, b, c, r, (4.2, 1.1, -2.3, 0.4))
            assert max(abs(a-d) for a, d in zip(values, shifted)) < 1e-11
            ms = contrasts(values, s)
            if b == 0:
                assert max(abs(x-c) for x in ms) < 1e-10
            assert spread(ms)+1e-10 >= c*abs(b)*s*s*(1+s)/8
            noisy = contrasts([x+rng.uniform(-err, err) for x in values], s)
            assert abs(spread(noisy)-spread(ms)) <= 2*err/(1-s)+1e-10
            assert c*abs(b) <= 8*(spread(noisy)+2*err/(1-s))/(s*s*(1+s))+1e-10
            total += 1
    print(f"{total} model checks passed for supports, offsets, contrasts and error bounds")


if __name__ == "__main__":
    main()
