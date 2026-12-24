"""R85 contact checks. Python standard library. Run with assertions enabled."""

from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import asinh, atan, cos, hypot, log, pi, sin, tan


def contacts():
    # Positive boundary block K = [[b+sum(g^2/t), g^*], [g, diag(t)]].
    # Any omitted zero eigenvectors are orthogonal to g and inert.
    count = 0
    for b, d, w1, w2 in product((F(0), F(1, 3), F(7)), repeat=4):
        modes = [(F(2), w1), (F(5), w2)]  # (t, squared coupling)
        a = b + sum(w / t for t, w in modes)
        for j in range(1, 91):
            E = F(j, 9)
            if any(t == E for t, _ in modes):
                continue
            beta = a - d * E - sum(w / (t - E) for t, w in modes)
            assert beta == b - d * E - sum(w * E / (t * (t - E))
                                             for t, w in modes)
            db = -d - sum(w / (t - E)**2 for t, w in modes)
            assert beta - E * db == b + sum(w * E**2 / (t * (t - E)**2)
                                             for t, w in modes)
            assert db <= 0 and beta - E * db >= 0
            assert beta - 2 * E * db >= abs(beta)
            # p(E) = beta^2/(E+beta^2).
            p = beta**2 / (E + beta**2)
            dp = beta * (2 * E * db - beta) / (E + beta**2)**2
            assert E * abs(dp) >= p * (1 - p)
            count += 1
    print(f"PASS {count} exact rational boundary, phase and probability checks")


def upward_zero(fun, left, right):
    assert fun(left) < 0 < fun(right)
    for _ in range(65):
        mid = (left + right) / 2
        if fun(mid) <= 0:
            left = mid
        else:
            right = mid
    return (left + right) / 2


def shell(k, R, h):
    # Direct continuity and jump at R for the inner cos(kr) solution.
    x = k * R
    C = k * cos(x)
    D = -k * sin(x) + h * cos(x)
    return exp(-2j * x) * (C - 1j * D) / (C + 1j * D)


def compare(c, mu, k):
    f = 2 * c * asinh(k / mu)
    a = atan(1 / f)
    g = 2 * c * k / (hypot(k, mu) * (1 + f**2))
    assert 0 < g < f / (1 + f**2) < atan(f)
    root = upward_zero(lambda x: x - g - abs(sin(2 * (a + x))) / 2,
                       g, atan(f))
    assert abs(root - g - abs(sin(2 * (a + root))) / 2) < 1e-13
    # Equality with a displaced endpoint mass, no free interior.
    d = tan(a + root) / k
    shifted = exp(-2j * root) * (1 + 1j * k * d) / (1 - 1j * k * d)
    q = (f + 1j) / (f - 1j)
    assert abs(shifted - q) < 1e-12
    assert abs(-root + d * k / (1 + (k * d)**2) + g) < 1e-12

    def residual(x):
        return (-x + (x / cos(x)**2 + tan(x) - tan(x + a))
                * cos(x + a)**2 + g)

    x = upward_zero(residual, atan(f) + 1e-9, pi / 2 - 1e-9)
    R, h = x / k, k * (tan(x) - tan(x + a))
    assert h > 0 and x > root
    assert abs(shell(k, R, h) - q) < 1e-12
    # Differentiate the direct matching formula separately.
    step = k * 1e-5
    s = lambda n: shell(k + step * n, R, h)
    dq = (s(-2) - 8 * s(-1) + 8 * s(1) - s(2)) / (12 * step)
    assert abs(k * dq / q + 2j * g) < 1e-8
    for j in range(1, 181):
        z = k * j / 40
        assert abs(abs(shell(z, R, h)) - 1) < 1e-12
    return 1 / (1 + f**2), -2 * g / k, root / k, R, h


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    contacts()
    for name, c in (("crossing", 1 / pi), ("R84 free", 1.5 / log(4))):
        mu = 4 / 3
        p, slope, low, R, h = compare(c, mu, 1.0)
        print(f"{name} k=1   p={p:.8f}  phase slope={slope:.8f}  "
              f"R_min={low:.8f}  shell R={R:.8f}  h={h:.8f}")
        p2 = abs(1 - shell(2.5, R, h))**2 / 4
        goal = 1 / (1 + (2 * c * log(4))**2)
        assert abs(p2 - goal) > 0.01
        print(f"at k=2.5   shell p={p2:.8f}  target p={goal:.8f}")
        for k in (0.1, 0.25, 0.75, 1.5, 2.5, 4.0):
            compare(c, mu, k)
    print("PASS 14 pointwise fits with separately designed finite shells")
