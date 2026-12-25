"""R189. Numerical illustrations of Static.md. Standard Python, no input files."""

from cmath import exp
from itertools import product
from math import sqrt, sin, cos, pi

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def f(a, e):
    return 2 * e / (1 + sqrt(1 + 2 * e / a))


def slope(a, e):
    return 1 / sqrt(1 + 2 * e / a)


def split_cell():
    # Coordinates |11>, |02>, |20>, |00>. Last vector has a second total charge.
    a, d = 64, 1
    theta_rate = 2 * f(a, d) - f(a, 2 * d)
    duration = pi / theta_rate
    total = [2 * d, 2 * d, 2 * d, 0]
    common = [f(2 * a, e) for e in total]
    split = [2 * f(a, d), f(a, 2 * d), f(a, 2 * d), 0]
    mean = [slope(a, d) * e for e in total]
    plus = [sqrt(0.5), 0.5, 0.5, 0]
    minus = [sqrt(0.5), -0.5, -0.5, 0]

    def probability(ket, gen, effect, t):
        return abs(sum(x * exp(-1j * t * g) * y.conjugate()
                       for x, g, y in zip(ket, gen, effect))) ** 2

    for j in range(17):
        t = duration * j / 16
        p = probability(plus, split, minus, t)
        assert abs(p - sin(t * theta_rate / 2) ** 2) < 1e-12
        assert probability(plus, common, minus, t) < 1e-24
        assert probability(plus, mean, minus, t) < 1e-24
        # Coherences across charges are present at launch. The effect stays
        # inside a degenerate block and gives unchanged probabilities.
        launch = [0.5, 0.5j, 0.5, 0.5]
        for effect in [plus, minus]:
            assert abs(probability(launch, common, effect, t)
                       - probability(launch, mean, effect, t)) < 1e-12
    print("Static and split charge checks passed. Minus at pi: 0 common, 1 split.")


def width_checks():
    count = 0
    for a, offset, scale in product((1, 9, 123), (0, 1, 51), (0.1, 1, 100)):
        energy = [offset + scale * e for e in (0, 1, 3, 4)]
        for weights in product(range(4), repeat=4):
            if sum(weights) == 0:
                continue
            occupied = [(e, k / sum(weights)) for e, k in zip(energy, weights) if k]
            mu = sum(e * p for e, p in occupied)
            rate = slope(a, mu)
            x = [f(a, e) - rate * e for e, _ in occupied]
            avg = sum(y * p for y, (_, p) in zip(x, occupied))
            sd = sqrt(sum((y - avg) ** 2 * p for y, (_, p) in zip(x, occupied)))
            low, high = occupied[0][0], occupied[-1][0]
            w, width = f(a, high) - f(a, low), high - low
            assert sd <= w * width / (8 * a) + 1e-12
            assert w <= width + 1e-12
            count += 1
    print(count, "weighted distributions passed the instantaneous width bound.")


def record_checks():
    # Average a return projector analytically in windows whose starts differ.
    # The exponent n is the number of convolved uniforms in the average.
    energies = [0, 1, 2.5, 4, 9]
    p = [0.1, 0.3, 0.25, 0.15, 0.2]
    a = 8
    rate = slope(a, dot(energies, p))
    laws = [[f(a, e) for e in energies], [rate * e for e in energies]]
    gamma = min(right - left for g in laws for left, right in zip(g, g[1:]))
    diagonal = dot(p, p)
    for length, n in product((1, 10, 100, 1000), (1, 2, 3, 4)):
        for gen, start in zip(laws, (22.5, 5)):
            avg, bound = diagonal, 0
            for i in range(len(p)):
                for j in range(i):
                    gap = gen[i] - gen[j]
                    t = gap * length / (2 * n)
                    factor = cos((start + length / 2) * gap) * (sin(t) / t) ** n
                    avg += 2 * p[i] * p[j] * factor
                    bound += 2 * sqrt(p[i] * p[j]) / (length * gap)
            if n > 1:
                bound = 2 * (2 * n / (length * gamma)) ** n
            assert 0 <= avg <= 1
            assert abs(avg - diagonal) <= bound + 1e-14
    print("Unequal-start window and convolved-average checks passed.")


def dot(x, y):
    return sum(u * v for u, v in zip(x, y))


def cross(x, y):
    a, b, c = x
    d, e, g = y
    return b * g - c * e, c * d - a * g, a * e - b * d


def step(x, dt, v):
    return tuple(r + dt * s for r, s in zip(x, v))


def rotate(k, t, x):
    angle = t * sqrt(dot(k, k))
    n = tuple(u / sqrt(dot(k, k)) for u in k)
    return tuple(cos(angle) * u + sin(angle) * v + (1 - cos(angle)) * w * dot(n, x)
                 for u, v, w in zip(x, cross(n, x), n))


def integrate(rhs, start, t, steps):
    dt = t / steps
    x = start
    for i in range(steps):
        now = i * dt
        k1 = rhs(now, x)
        k2 = rhs(now + dt / 2, step(x, dt / 2, k1))
        k3 = rhs(now + dt / 2, step(x, dt / 2, k2))
        k4 = rhs(now + dt, step(x, dt, k3))
        x = step(x, dt / 6, (a + 2 * b + 2 * c + d for a, b, c, d in zip(k1, k2, k3, k4)))
    return x


def rotating_drive():
    # Independent evolution in the original frame. Recompute the nonlinear
    # mean from the numerical state throughout, never from its exact solution.
    c = s = sqrt(0.5)
    a, width = 2, 1
    n0, z = (s, 0, c), (0, 0, 1)
    rate = slope(a, width * (1 + c) / 2)
    omega = f(a, width) - rate * width
    k = rate * width * s, 0, c * (rate * width + omega)
    t = pi / (s * abs(omega))
    endpoint = rotate(k, t, z)

    def rhs(time, r, spectral):
        n = rotate(k, time, n0)
        mu = width * (1 + dot(n, r)) / 2
        speed = f(a, width) if spectral else width * slope(a, mu)
        return tuple(speed * u for u in cross(n, r))

    for spec, sign in [(True, -1), (False, 1)]:
        final = integrate(lambda u, x: rhs(u, x, spec), z, t, 8192)
        assert max(abs(x - sign * y) for x, y in zip(final, endpoint)) < 1e-8
    print("Original-frame numerical evolution reached opposite final vectors within 1e-8.")
    costs = []
    for a in (2, 20, 200, 2000, 20000):
        omega = f(a, width) - width * slope(a, width * (1 + c) / 2)
        cost = pi * width ** 2 / (s * abs(omega) * a)
        assert cost > 4 * pi
        costs.append(cost)
    assert all(x > y for x, y in zip(costs, costs[1:]))
    assert costs[-1] / (4 * pi) < 1.0001
    print("Dimensionless costs for A/W = 2 to 20000 by factors of ten:",
          " ".join(f"{v:.5f}" for v in costs))


if __name__ == "__main__":
    split_cell()
    width_checks()
    record_checks()
    rotating_drive()
