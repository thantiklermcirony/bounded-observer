"""Unequal-time Poisson bracket of the linearized ring, checked two ways.

g = K = 1, q0 = 1/2, circumference = 1, so c^2 = 1/2 and h = 1/n.
Only the standard library is used. The Fourier expression is evaluated
with ordinary floating point. An independent power series uses rational
arithmetic and an explicit tail bound, including all periodic paths.
"""
from fractions import Fraction as F
from math import cos, fsum, pi, sin, sqrt


def fourier(n, gap, t):
    """Exact mode formula, evaluated in finite precision."""
    t = float(t)
    terms = [t]  # zero mode
    for k in range(1, n):
        omega = sqrt(2) * n * sin(pi * k / n)
        terms.append(cos(2 * pi * gap * k / n) * sin(omega * t) / omega)
    return -2 * fsum(terms)


def enclosed(n, gap, t):
    """Bracket center and absolute error as exact fractions, t rational."""
    if not (n >= 5 and 0 <= gap < n and isinstance(t, F) and t > 0):
        raise ValueError("Require n>=5, valid gap and positive rational t.")
    # -2K/h sum_{j>=0} t^{2j+1}/(2j+1)! (c^2/h^2)^j (Delta^j)_{0,gap}
    row = [1] + [0] * (n-1)
    z = (n*t)**2 / 2
    coeff = -2*n*t
    total = F(0)
    for j in range(2000):
        total += coeff * row[gap]
        coeff *= z / ((2*j+2)*(2*j+3))
        # Absolute row sum of Delta is 4. Bound the terms geometrically,
        # starting with j+1, using decreasing ratios once the bound is <1.
        ratio = 4*z / ((2*j+4)*(2*j+5))
        if ratio < 1:
            tail = abs(coeff) * 4**(j+1) / (1-ratio)
            if tail * 10**15 < abs(total):
                return total, tail
        row = [row[i-1]-2*row[i]+row[(i+1) % n] for i in range(n)]
    raise ArithmeticError("Tail did not converge within test budget.")


def check(n, gap, t):
    value, err = enclosed(n, gap, t)
    if value + err >= 0:
        raise ArithmeticError("Sign not certified")
    mode = fourier(n, gap, t)
    # Absolute comparison only. Cancellation can fully erase tiny values.
    if abs(mode - float(value)) > 2e-12:
        raise ArithmeticError("Fourier disagreement")
    return value, err, mode


if __name__ == "__main__":
    print("Ring g=K=1, q0=1/2, c^2=1/2. Sign certified by rational tail bounds.")
    print("gap two, n=16. T=t/h. Leading bracket= -T^5/240")
    print("T           bracket          ratio to leading     absolute tail bound")
    for d in (2, 4, 8, 16, 32, 64):
        T = F(1, d)
        val, err, _ = check(16, 2, T/16)
        print(f"{float(T):.6f}   {float(val): .10e}    {float(-240*val/T**5):.10f}         {float(err):.3e}")

    print("Fixed spacelike separation 1/4, t=1/8, h=1/n")
    print(" n      bracket           absolute tail bound   abs. float Fourier error")
    for n in (16, 32, 64, 128, 256):
        val, err, mode = check(n, n//4, F(1,8))
        print(f"{n:3d}   {float(val): .10e}      {float(err):.3e}             {abs(float(val)-mode):.3e}")
    print("A tiny bracket at fixed distance is compatible with exact failure at every tested grid.")
