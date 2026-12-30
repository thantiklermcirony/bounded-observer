"""R423 synthetic launch-site test. Python 3.11 standard library only."""
from math import ceil, cos, e, fsum, log, log2, pi, sin, sqrt

HOP = 0.25


def design(eps):
    a = eps / 16
    beta = a / (1 + a)
    g = sqrt(beta / 8)
    end = 10 * log(4 / sqrt(eps)) / (3 * a)
    n = ceil(e * end / 2)
    assert 0 < eps <= 0.25 and g < 0.05
    assert 2*n >= log2(4 / sqrt(eps))
    assert max(7/8 + g, 1/4 + HOP + g, 1/4 + 2*HOP) <= 1
    low = (16 * g / 3)**2
    diff = (1 + a) * a / pi * (12 + log(1 + (5 / (12*a))**2))
    assert diff < sqrt(eps) / 5
    infinite = (1 + a) * sqrt(eps) / 4 + diff
    assert infinite < sqrt(eps) / 2
    # Use a larger bound to avoid underflow in the tiny truncation term.
    assert 2*n >= log2(2048 / eps)
    high = (infinite + eps / 1024)**2
    assert max(low, high) < eps
    return n, g, end, low, high


def modes(n, g, d):
    """Finite matrix H-I. Find one root between consecutive bath poles."""
    shift = d - 1
    h = HOP
    assert abs(shift) <= 1/8
    for k in range(n + 1):
        lo, hi = pi*k/(n+1), pi*(k+1)/(n+1)
        for _ in range(52):
            x = (lo + hi) / 2
            f = ((2*h*cos(x) - shift) * sin((n+1)*x)
                 - (g*g/h) * sin(n*x))
            if (f > 0) == (k % 2 == 0):
                lo = x
            else:
                hi = x
        x = (lo + hi) / 2
        norm = n/2 - sin(n*x) * cos((n+1)*x) / (2*sin(x))
        weight = 1 / (1 + norm*(g/h / sin((n+1)*x))**2)
        yield 2*h*cos(x), weight


def moment_checks(n, g, d, spectrum):
    """Independently apply the finite tridiagonal matrix through degree 8."""
    v = [1.0] + [0.0]*n
    for m in range(9):
        actual = fsum(w * energy**m for energy, w in spectrum)
        assert abs(actual - v[0]) < 1e-9
        nxt = [(d-1)*v[0] + g*v[1], g*v[0] + HOP*v[2]]
        nxt.extend(HOP*(v[j-1] + v[j+1]) for j in range(2, n))
        nxt.append(HOP*v[n-1])
        v = nxt


def probability(spectrum, t):
    real = fsum(w*cos(energy*t) for energy, w in spectrum)
    imag = fsum(w*sin(energy*t) for energy, w in spectrum)
    return real**2 + imag**2


def run():
    print("Design bounds, rounded for display")
    print("epsilon    hops          g            T       low bound    high bound")
    for eps in (1/4, 1/8, 1/16, 1/100, 1/1000, 1/10000):
        n, g, end, low, high = design(eps)
        print("%7.4f %7d  %.8f  %12.3f    %.7f     %.7f" %
              (eps, n, g, end, low, high))

    print("Independent finite return calculation, high band")
    print("9 signal values x 17 times per design, moments 0..8 checked")
    for eps in (1/4, 1/8, 1/16):
        n, g, end, _, high = design(eps)
        largest = 0
        for j in range(-4, 5):
            d = 1 + j/32
            spectrum = list(modes(n, g, d))
            moment_checks(n, g, d, spectrum)
            for k in range(17):
                p = probability(spectrum, end*(3/4 + k/64))
                largest = max(largest, p)
        assert largest < high
        print("epsilon %.4f  largest sampled miss %.7f" % (eps, largest))


if __name__ == "__main__":
    run()
