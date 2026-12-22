"""Finite checks for Scaling.md. Run python -B scaling.py in this directory.

Only the Python standard library and the local neutral.py are required.
The determinant table and sign checks use exact integer or rational arithmetic.
The displayed scaled quantities are floating point illustrations.
"""
from fractions import Fraction as Q
from math import cosh, factorial, sinh, tanh

from neutral import pointer, table


SIZES = (8, 12, 16, 20, 24, 28, 32)
RATIOS = (Q(1, 16), Q(1, 8), Q(1, 4), Q(3, 8), Q(1, 2))


def sinh_bounds(x):
    # For 0 < x <= 1, successive terms have ratio <= 1/6.
    assert 0 < x <= 1
    lo = sum(x**k/factorial(k) for k in range(1, 32, 2))
    return lo, lo+2*x**33/factorial(33)


def indicators(n, d, N):
    dim, prev = d[N], d[N-1]
    swap, rem = divmod(n*(N*prev-dim), N-1)
    assert not rem and 0 <= swap <= dim-2*prev
    assert dim*d[N-2] >= prev**2
    ratio = Q(dim, n*n*prev)
    assert 0 < ratio < 1
    # The complement weight is formed with exact subtraction.
    h = Q(N*prev-dim, N*prev)
    assert Q(swap, dim) == Q(n, N-1)*h/(1-h)
    return ratio, Q(n*swap, 2*prev), Q(swap, dim), Q(2*prev, dim)


def thresholds(n, d, stop):
    lo, hi = sinh_bounds(Q(1, n))
    low, high = sinh_bounds(Q(1))
    a, b = n*lo/high, n*hi/low
    assert 0 < a < b < 1
    first = [None, None]
    last_fail = [None, None]
    for N in range(2, stop+1):
        _, c, _, _ = indicators(n, d, N)
        assert c < a or c > b
        for i, passes in enumerate((c > b, c >= 1)):
            if passes:
                if first[i] is None:
                    first[i] = N
            else:
                last_fail[i] = N
    assert all(k is not None for k in first + last_fail)
    return first[0], last_fail[0], first[1], last_fail[1]


def main():
    stop = max(SIZES)**2//2
    rows = table(max(SIZES), stop)
    print("Exact counts from neutral.table. Fixed s=1. All t=N/n^2 exact.")
    print("rat = D_N/(n^2 D_(N-1)), code = 2 D_(N-1)/D_N")
    print("Scaled rows n*m above and at t=1/4, n^3*m below.")
    for t in RATIOS:
        r = t if 4*t <= 1 else (4*t/(1+4*t))**2
        signal = max(Q(0), 1-Q(1, 4)/t)**2
        limit = float(signal)*tanh(1.) if 4*t >= 1 else -2/(float(t)*cosh(1.))
        print(f"\nt={t}            rat        n^2 code    n F_N/D_N   scaled m")
        for n in SIZES:
            N = t*n*n
            assert N.denominator == 1
            N = int(N)
            ratio, _, fr, code = indicators(n, rows[n], N)
            m = pointer(n, float(fr), float(code), 1.)
            scale = n if 4*t >= 1 else n**3
            print(f"n={n:2d} N={N:3d} {float(ratio):.9f}  {float(n*n*code):11.7f} "
                  f" {float(n*fr):11.7f}  {scale*m:+12.7f}")
        print(f"limit      {float(r):.9f}  {float(2/r):11.7f} "
              f" {float(signal):11.7f}  {limit:+12.7f}")

    print(f"\nFirst positive N and last nonpositive N in 2..{stop}.")
    print("The second test asks for positivity for EVERY s>0.")
    print("First crossings divided by n^2 in parentheses. Both limits are 1/4.")
    print(" n   s=1 first    last       all s first   last")
    for n in SIZES:
        x, y, u, v = thresholds(n, rows[n], stop)
        print(f"{n:2d}   {x:3d} ({x/n**2:.5f}) {y:3d}       {u:3d} ({u/n**2:.5f}) {v:3d}")
    print("PASS exact finite sign brackets. No extrapolation of finite monotonicity.")


if __name__ == "__main__":
    main()
