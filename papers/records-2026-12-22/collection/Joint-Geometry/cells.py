"""Flat local constraint data for the two tests in Cells.md. Standard library."""
from math import cos, exp, fsum, pi, sin, sqrt


def check(condition, description):
    if not condition:
        raise AssertionError(description)


def rod_flux(q, y, eta):
    return (q + eta * y) * (1 + eta * q)


def cancellation(eps):
    # F = -R/2 + Q - 4, h_r = q^2/2 + Y + eta*q*Y.
    # Here G = -D/2. Find the small root of g(q,Y) - q/2 = 0.
    eta = 0.7
    y = eps**2 / 2
    b = 0.5 + eta**2 * y
    q = -2 * eta * y / (b + sqrt(b * b - 4 * eta**2 * y))
    expected = 2 * (0.5 + 2 * eta * q + eta**2 * y)

    def flux(x, bend):
        # x lies on the first axis. Away from this axis the other
        # components are P^aa = eps*q*x^a/2, giving D^a = eps*q.
        p = eps * q * x / 2 + bend * x * x / 2
        d = eps * q + 2 * bend * x
        q1 = d / eps
        energy = p * p / 2 - 4
        energy += fsum(t * t / 2 + y + eta * t * y for t in (q1, q, q))
        q0 = sqrt(-2 * energy)
        check(q0 > 0 and abs(energy + q0**2 / 2) < 1e-12, "clock branch")
        check(abs(eps * q1 - d) < 1e-12, "rod momentum")
        return -d / 2 + eps * rod_flux(q1, y, eta)

    step = eps / 1024
    slopes = []
    for bend in (0, 1):
        check(abs(flux(0, bend)) < 1e-14, "zero flux at origin")
        slopes.append((flux(step, bend) - flux(-step, bend)) / (2 * step))
    change = slopes[1] - slopes[0]
    check(abs(change - expected) < 1e-11 and change > 0.9, "divergence change")
    print(f"epsilon {eps:.5f}  rod q {q:.8f}  change in divergence {change:.8f}")


amplitude, frequency = 0.5, 4


def moment(center, radius, samples=1024):
    # Compact smooth lapse. Transverse factors cancel in normalized ratios.
    weights, direct, integrated = [], [], []
    for i in range(samples):
        t = (2 * i + 1) / samples - 1
        x = center + radius * t
        n = exp(-1 / (1 - t * t))
        dn = -2 * t * n / (radius * (1 - t * t)**2)
        p = amplitude * (1 - cos(frequency * x)) / frequency
        dp = amplitude * sin(frequency * x)
        q1 = 2 * dp
        energy = p * p / 2 - 4 + 1.5 + q1 * q1 / 2
        q0 = sqrt(-2 * energy)
        check(q0 > 0 and abs(energy + q0**2 / 2) < 1e-12, "scalar constraint")
        check(abs(-2 * dp + q1) < 1e-12, "momentum constraint")
        weights.append(n * n)
        # M = (x-center)N. Metric term uses M N''-N M'' = -2N N'.
        direct.append(2 * p * n * dn + q1 * n * n)
        integrated.append(dp * n * n)
    norm = fsum(weights)
    observed = fsum(direct) / norm
    check(abs(observed - fsum(integrated) / norm) < 1e-11, "bracket routes")
    center_value = amplitude * sin(frequency * center)
    error = abs(observed - center_value)
    bound = amplitude * frequency * radius
    check(error <= bound + 1e-12, "resolution bound")
    return observed, error, bound


if __name__ == "__main__":
    print("One lapse at a zero of the flux")
    for eps in (0.25, 0.125, 0.0625, 0.03125):
        cancellation(eps)
    hidden = [moment(m * pi / frequency, pi / (2 * frequency))[0]
              for m in range(-8, 9)]
    check(max(map(abs, hidden)) < 1e-12, "symmetric cells")
    print("17 symmetric cells with all moments below 1e-12, peak flux 0.5")
    print("Cells centered at a peak")
    for radius in (0.25, 0.125, 0.0625, 0.03125):
        value, error, bound = moment(pi / (2 * frequency), radius)
        print(f"radius {radius:.5f}  moment {value:.8f}  "
              f"error {error:.8f}  bound {bound:.8f}")
