"""R159 paired test. Exact rational enclosures for the two cubic examples.
Only the printed decimal centres are rounded. No observational data."""
from fractions import Fraction as F
from math import factorial, isqrt


GRID = 10**16


def sin_bounds(q):
    # On [0, 1] consecutive partial sums bracket sin, by alternating terms.
    assert 0 <= q <= 1
    upper = sum((-1)**j * q**(2*j+1) / factorial(2*j+1) for j in range(15))
    return upper - q**31 / factorial(31), upper


def root_floor(q):
    return F(isqrt(q.numerator * GRID**2 // q.denominator), GRID)


def central_floor(energy, x2, heavy):
    # Positive root below the heavy pole. Strictly increasing in energy
    # and decreasing in x2. The endpoint heavy is never evaluated.
    assert 0 < energy < heavy and x2 >= 0
    low, high = 0, heavy*GRID
    while high - low > 1:
        mid = (low + high)//2
        z = F(mid, GRID)
        if z + x2*z/(heavy**2-z*z) <= energy:
            low = mid
        else:
            high = mid
    return F(low, GRID)


def readings(b, r, t, heavy):
    a = F(1, b**6 if heavy else b**3)
    low, high = sin_bounds(a*r*t)
    x2, y2 = (low/a)**2, (high/a)**2
    assert 0 < x2 <= y2
    lower, upper = root_floor(1+x2), root_floor(1+y2)+F(1, GRID)

    def shifted(offset):
        l, h = lower+offset, upper+offset
        if heavy:
            l = central_floor(l, y2, b**3)
            h = central_floor(h, x2, b**3)+F(1, GRID)
        assert 0 < l <= h
        return l, h

    # U, highest hole U^h, L, V. Multiplicities do not affect extrema.
    return [shifted(d) for d in (F(1, 2), F(1, 4), F(-1, 4), F(-1, 2))]


def surplus(b, r, heavy):
    p = readings(b, r, 1, heavy)
    q = readings(b, r, 3, heavy)
    for tag in (0, 1):
        yield tuple(q[tag][i]-sum(p[j][1-i] for j in (tag, 2, 3))
                    for i in (0, 1))


def decimal(interval):
    low, high = interval
    m = round(10**8 * (low+high)/2)
    assert low <= high
    assert max(abs(k - F(m, 10**8)) for k in interval) <= F(1, 10**8)
    return f"{'-' if m < 0 else ''}{abs(m)//10**8}.{abs(m)%10**8:08d}"


if __name__ == '__main__':
    print("Each printed number has absolute error at most 1e-8.")
    print("Model       b        D(b)        Dh(b)         D(b^2)       Dh(b^2)")
    for heavy in (False, True):
        for b in (4, 8, 16, 64, 256, 1024):
            u, v = surplus(b, b, heavy)
            w, z = surplus(b, b*b, heavy)
            assert min(u[0], v[0]) > 0 and max(w[1], z[1]) < 0
            print(f"{'heavy' if heavy else 'sine':6s} {b:6d}",
                  ' '.join(f"{decimal(k):>13s}" for k in (u, v, w, z)))
        target = F(-93 if heavy else -13, 4)
        for l, h in (w, z):
            assert target - F(1, 1000) < l <= h < target + F(1, 1000)
    print("PASS. Both orientations coincide. Synthetic spectra only.")
