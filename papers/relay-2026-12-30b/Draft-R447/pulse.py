"""R447 finite echo calculations. Python 3.11 standard library.

Integrate the static law using its characteristic function, with no
frequency cutoff or sampled trajectories. Floating point illustration.
"""
from math import atan, cos, exp, expm1, fsum, pi, sin, sqrt, tanh


def minus(rate, time):
    return -expm1(-2 * rate * time) / 2


def direct(rate, angles):
    """Apply Rx(theta) then one noise interval at every tick."""
    n = len(angles)
    rho = exp(-2 * rate / n)
    # Delay the two factors of 1/sqrt(2) from preparation and projection.
    # Conditional on w, both components are polynomials in exp(i*w/N).
    zero, one = [1.0], [1.0]
    plus_weight = 1.0
    for theta in angles:
        c, s = cos(theta / 2), -1j * sin(theta / 2)
        pairs = list(zip(zero, one, strict=True))
        zero = [c * x + s * y for x, y in pairs] + [0j]
        one = [0j] + [s * x + c * y for x, y in pairs]
        # Fresh Z swaps the two X outcomes. An X rotation leaves them fixed.
        plus_weight = rho * plus_weight + (1 - rho) / 2
    coeff = [(x - y) / 2 for x, y in zip(zero, one, strict=True)]
    moments = [rho ** j for j in range(n + 1)]
    static = fsum((x * y.conjugate()).real * moments[abs(i - j)]
                  for i, x in enumerate(coeff) for j, y in enumerate(coeff))
    fresh = 1 - plus_weight
    assert abs(fresh - minus(rate, 1)) < 2e-12
    assert -2e-12 <= static <= 1 + 2e-12
    return static, fresh


def axis_bound(rate, n, angle):
    s = abs(sin(angle / (2 * n)))
    u = tanh(rate / n)
    return u / (s + u)


def scheduled(rate, width, offset, eta):
    """Static probability ceiling for a centered or displaced pulse."""
    assert width + 2 * abs(offset) <= 1
    outside = (sin(eta / 2) ** 2 * minus(rate, 1 - width)
               + cos(eta / 2) ** 2 * minus(rate, 2 * abs(offset)))
    s = rate * width
    leak = 2 / pi * (s + atan(s) - s ** 2 * atan(1 / s)) if s else 0.0
    return min(1, (sqrt(outside) + sqrt(leak)) ** 2)


def raised_cosine(n, ticks, shift, eta):
    """Integrate the control envelope over consecutive discrete ticks."""
    assert ticks > 0 and (n - ticks) % 2 == 0
    start = (n - ticks) // 2 + shift
    assert 0 <= start <= n - ticks
    angles = [0.0] * n

    def primitive(x):
        return x - sin(2 * pi * x) / (2 * pi)

    for i in range(ticks):
        angles[start + i] = (pi + eta) * (primitive((i + 1) / ticks) - primitive(i / ticks))
    assert abs(fsum(angles) - (pi + eta)) < 1e-13
    return angles


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("R447   duration 1, lambda 1, probability of minus")
    print("One scheduled rotation")
    print("N  ticks before   area error        static         fresh           gap")
    for n, before, eta in ((8, 4, 0), (9, 4, 0), (32, 15, 0.1), (256, 129, 0.02)):
        angles = [0.0] * n
        angles[before] = pi + eta
        static, fresh = direct(1, angles)
        exact = scheduled(1, 0, before / n - 0.5, eta)
        assert abs(static - exact) < 2e-12
        print(f"{n:3d} {before:9d} {eta:12.3f} {static:14.9f} {fresh:13.9f} {fresh-static:13.9f}")

    print("Repeated rotation of pi/N, no pulse selector")
    print("N        static         fresh    axis ceiling   gap floor")
    for n in (2, 3, 4, 8, 16, 64, 256):
        static, fresh = direct(1, [pi / n] * n)
        ceiling = axis_bound(1, n, pi)
        assert static <= ceiling + 2e-12 and ceiling <= 1 / (1 + sqrt(2))
        print(f"{n:3d} {static:13.9f} {fresh:13.9f} {ceiling:14.9f} {fresh-ceiling:13.9f}")
    checked = 0
    for rate in (0.1, 1, 3, 10):
        for n in (2, 3, 8, 32):
            for angle in (0.3, pi, 2 * pi):
                static, _ = direct(rate, [angle / n] * n)
                assert static <= axis_bound(rate, n, angle) + 2e-12
                checked += 1
    print("Additional axis bounds checked", checked)

    print("Raised cosine of width 1/32 at N = 256, control before noise")
    print("shift  area error        static         fresh    static ceiling   gap floor")
    for shift, eta in ((0, 0), (1, 0.02)):
        static, fresh = direct(1, raised_cosine(256, 8, shift, eta))
        ceiling = scheduled(1, 1 / 32, shift / 256, eta)
        assert static <= ceiling + 2e-12
        print(f"{shift:5d} {eta:11.3f} {static:14.9f} {fresh:13.9f} {ceiling:17.9f} {fresh-ceiling:13.9f}")
    print("Final gap floor with a further 0.005 event error per model",
          f"{fresh-ceiling-0.010:.9f}")


if __name__ == "__main__":
    main()
