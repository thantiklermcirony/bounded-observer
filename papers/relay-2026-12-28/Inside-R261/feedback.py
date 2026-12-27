"""Single-excitation contacts with returning and fresh modes. Standard library."""

from cmath import exp
from math import asin, atan2, cos, expm1, fsum, log1p, pi, sin, sqrt


def rotate(a, b, c, s):
    # A phase in s changes the direction of transfer without changing |s|.
    return c * a - s.conjugate() * b, s * a + c * b


def compare(n):
    assert n > 0 and n % 2 == 0
    theta = pi / (2 * n)
    c, s = cos(theta), sin(theta)
    p = s * s
    a, b = 1.0, 0.0
    u, v = 1.0, 0.0
    r = 1.0
    emitted = 0.0
    for j in range(n):
        a, b = rotate(a, b, c, s)
        u, v = rotate(u, v, c, -s if j % 2 else s)
        r, out = rotate(r, 0.0, c, s)
        emitted += out * out
    fresh = -expm1(n * log1p(-p))
    tol = 4e-10
    assert abs(a) < tol and abs(b - 1) < tol
    assert abs(u - 1) < tol and abs(v) < tol
    assert abs(r * r + emitted - 1) < tol
    assert abs(emitted - fresh) < tol * fresh
    assert abs(asin(sqrt(p)) * n - pi / 2) < 1e-12
    print(f"{n:7d}  {p:.7e}  {b*b:.7f}  {v*v:.7f}  {fresh:.7e}  {n*fresh:.7f}")


def check_angles():
    # Return one selected port, permitting different phases and other ports.
    a = 1.0 + 0j
    ports = [0j] * 5
    total = alpha = 0.0
    for j in range(1, 241):
        k = (j * j + 3 * j + j // 7) % len(ports)
        theta = (1 + j % 5) / 200
        s = exp(0.71j * j) * sin(theta)
        a, ports[k] = rotate(a, ports[k], cos(theta), s)
        q = fsum(abs(z) ** 2 for z in ports)
        assert abs(q + abs(a) ** 2 - 1) < 1e-12
        last = alpha
        alpha = atan2(sqrt(q), abs(a))
        total += theta
        assert abs(alpha - last) <= theta + 1e-12
        assert alpha <= min(total, pi / 2) + 1e-12
    print("240 phased contacts across five ports passed both angle bounds")


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print("      n  p              aligned    reversed   fresh          n fresh")
    for n in (2, 10, 100, 1000, 10000, 1000000):
        compare(n)
    check_angles()


if __name__ == "__main__":
    main()
