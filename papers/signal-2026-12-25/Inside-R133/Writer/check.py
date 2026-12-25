"""R133. Synthetic examples only. Exact arithmetic except for the RK4 check."""
from fractions import Fraction as F
from math import sqrt

if not __debug__:
    raise RuntimeError("Assertions required")


def quadratic(w):
    return w * w / 2


w0, q, d0 = F(2), F(0), F(1)
assert quadratic(w0) == q + d0 + 1
beta, count = F(1, 32), F(3)


def stock(d):
    heavy = (d - beta * count) / (1 - beta)
    light = (count - d) / (1 - beta)
    assert heavy > 0 and light > 0
    assert heavy + light == count and heavy + beta * light == d
    return (1 - beta) * light


signs = (F(1, 2), F(-1, 2))
changes = []
for h, expected, ratio in zip(signs, (F(9, 8), F(-7, 8)), (F(4, 5), F(4, 3))):
    w = w0 + h
    d = quadratic(w) - q - 1
    changes.append(d - d0)
    assert changes[-1] == expected and w0 / w == ratio
    assert stock(d) - stock(d0) == -expected
    print(f"h={h}  d_out={d}  delta d={expected}  sigma={ratio}  tau={ratio-1}")
assert sum(changes) / 2 == F(1, 8)
print("Mean change 1/8. Positive heavy/light stocks at launch and both exits.")


def slopes(v0, v1, hq, hd):
    # D = k(W(q,d) + H(q,d)) - q - C.
    dq = v1 * (1 / v0 + hq) - 1
    dd = v1 * (1 / v0 + hd)
    assert dd > 0
    sigma, tau = 1 / dd, -dq / dd
    assert 1 / (sigma * v1) - 1 / v0 == hd
    assert (sigma - 1 - tau) / (sigma * v1) == hq - hd
    assert (sigma * v1 == v0) == (hd == 0)
    assert (tau == sigma - 1) == (hq == hd)
    return sigma, tau


tests = 0
for v0 in (F(1, 2), F(2), F(5)):
    for v1 in (F(1), F(7, 4), F(3)):
        for hq in (F(-1, 10), F(0), F(1, 3)):
            for hd in (F(-1, 10), F(0), F(1, 3)):
                slopes(v0, v1, hq, hd)
                tests += 1
assert tests == 81
print("81 exact local derivative checks, including unequal slopes.")
t = F(1, 3)
sigma, tau = slopes(w0, w0 + t, t, F(0))  # H=tq at q=1
assert tau == sigma - 1 - t * w0
assert sigma * (w0 + t) == w0 and tau != sigma - 1
assert F(1) * F(5, 2) != w0  # fixed charge increment 9/8, sigma=1


def bad(t):
    return t + t**3


assert bad(-t) == -bad(t) and bad(2*t) != 2*bad(t)
print("Fixed charge, q-dependent shift and nonlinear setting separated.")

# k(w) = w^3/3. Simpson integration is exact for v(t)=(w0+c*t)^2.
c, transfer = F(2, 3), F(3, 7)
for j in range(-10, 11):
    t = F(j, 10)
    w = w0 + c*t
    area = t * (w0**2 + 4*(w0 + c*t/2)**2 + w**2)/6
    assert c * area == (w**3 - w0**3) / 3
    assert (transfer * 2*w)/(2*c*w) == transfer/c
print("21 cubic-law settings. Integrated speed and transfer ratio exact.")

# Two-point quadrature for the packet weighting identity.
v = [F(2), F(3)]
out = [u + F(1, 2) for u in v]
ratios = [a/b for a, b in zip(v, out)]
assert sum(a*b for a, b in zip(ratios, out)) == sum(v)
assert sum(ratios)*sum(out)/4 != sum(v)/2
print("Weighted displacement identity. Product of separate means fails.")


def pulse(a):
    # Integral one, supported on [3/4, 7/8]. C^3 at both ends.
    z = 8 * (a - 0.75)
    return 8 * 630 * (z * (1-z))**4 if 0 < z < 1 else 0.0


def integrate(h, f, offset, n=512):
    # Independent finite pulse trajectory. Integrate d directly, without W steps.
    def rhs(a, state):
        d, y, r = state
        vs = sqrt(2 * (d + 1))
        inv = 1 / sqrt(2 * (d*a + f + (1-f)*a))
        b = h * pulse(a)
        return b*vs, a*inv - b*y/vs, inv - b*y/vs

    def shift(u, du, step):
        return tuple(a + b*step for a, b in zip(u, du))

    u = (1., offset, 0.)
    da = 0.25/n
    for j in range(n):
        a = 0.75 + j*da
        k1 = rhs(a, u)
        k2 = rhs(a + da/2, shift(u, k1, da/2))
        k3 = rhs(a + da/2, shift(u, k2, da/2))
        k4 = rhs(a + da, shift(u, k3, da))
        u = shift(u, [x + 2*y + 2*z + w for x, y, z, w in zip(k1, k2, k3, k4)], da/6)
    return u


delta = 1/64
for h in (0., 0.5, -0.5):
    for f in (0., 0.25, 1.):
        d, y, r = integrate(h, f, 0.)
        d2, y2, r2 = integrate(h, f, delta)
        v1 = sqrt(2*(d+1))
        assert d == d2
        assert abs(v1 - (2+h)) < 1e-9
        assert abs((y2-y)/delta - 2/v1) < 1e-9
        assert abs((r2-r)/delta - (2/v1-1)) < 1e-9
print("18 RK4 trajectories. Exit speed and both origin slopes within 1e-9.")
