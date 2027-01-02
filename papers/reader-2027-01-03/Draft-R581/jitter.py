"""Metrology of the R577 two-step quantum return. Python 3 and NumPy."""
from fractions import Fraction as F
from math import asin, comb, cos, degrees, ldexp, log, pi, sin, sqrt, tan
import numpy as np

if not __debug__:
    raise RuntimeError("run without -O")

Y = 3 * pi / 8
PEAK = (3 + 2 * sqrt(2)) / 8


def envelope(n, q):
    """q=sin^2(4y). Normalize t_j by b_j^2 to avoid tiny initial values."""
    if n == 1:
        return q*q
    b = ldexp(pi, 1-n)
    s = q * (sin(b) / b if b else 1.)**2
    for j in range(1, n-1):
        b = ldexp(pi, j-n)
        s = (q*s)*(1. - b*b*s)
    return (q * ((pi/2)**2 * s))**2


def hit(n, offset):
    return sin(Y + offset)**4 * envelope(n, cos(4*offset)**2)


def compare_matrix():
    # Independent SU(2) realization of the nested commutator.
    X = np.array([[0., 1.], [1., 0.]])
    Z = np.array([[0., -1j], [1j, 0.]])  # second transverse Pauli
    y = np.linspace(0, 2*pi, 1024, endpoint=False)

    def step(V):
        a = 4*y[:, None, None]
        return np.cos(a)*np.eye(2) + 1j*np.sin(a)*V

    def adj(M):
        return M.conj().transpose(0, 2, 1)

    A = step(X)
    for n in range(1, 13):
        theta = ldexp(pi, 1-n)
        D = A @ step(-cos(theta)*X-sin(theta)*Z)
        for j in range(1, n):
            D = A @ D @ adj(A) @ adj(D)
        p = np.sin(y)**4 * abs(1 - np.trace(D, axis1=1, axis2=2)/2)**2/4
        q = np.sin(4*y)**2
        g = envelope(n, q)
        assert np.max(abs(p - np.sin(y)**4 * g)) < 1.e-10
        if n >= 2:
            r = np.sqrt(q)
            u = np.sin(pi/2 * r**(n-1))**2
            diff = q*u - np.sqrt(g)
            assert diff.min() > -1.e-11
            assert np.max(diff - pi**4/36*(1-q)*q**n) < 1.e-11
        if n <= 5:
            assert abs(p.mean() - mean(n, 2048)) < 1.e-11
    print("12288 matrix comparisons, 5 complete mean checks, scalar envelope bounds OK")


def exact_crossing():
    """Rational enclosure of both uniform means at the crossing."""
    def square(poly):
        result = [F(0)] * (len(poly)*2-1)
        for i, a in enumerate(poly):
            for j, b in enumerate(poly):
                result[i+j] += a*b
        return result

    for n in [5, 6]:
        # s=sin^2(theta) reaches 1/2 after n-3 doublings of theta.
        # Bisect on the increasing branch, stopping at first overshoot.
        lo, hi = F(0), F(1, 2)
        for _ in range(48):
            mid = w = (lo+hi)/2
            for _ in range(n-3):
                w = 4*w*(1-w)
                if w >= F(1, 2):
                    break
            if w < F(1, 2):
                lo = mid
            else:
                hi = mid
        poly = [0, (lo+hi)/2]
        for _ in range(n-2):
            b = square(poly)
            poly = [0] + [4*((poly[j] if j < len(poly) else 0) - v)
                          for j, v in enumerate(b)]
        g = [0, 0] + square(poly)
        m = F(3, 8)*sum(v*F(comb(2*j, j), 4**j) for j, v in enumerate(g))
        err = F(3, 4)*4**(n-2)*(hi-lo)/2
        cutoff = F(21, 250)
        assert (m-err > cutoff if n == 5 else m+err < cutoff)
        unit = 10**10
        a, b = ((m-err)*unit)//1, -((-(m+err)*unit)//1)
        print("n=%d rational enclosure [%d,%d]/10^10" % (n, a, b))


def profile(x):
    return np.sin(pi/2 * np.exp(-x*x/2))**4


def integrate(f, upper, steps):
    # Even functions. Integrate over the symmetric interval.
    x = np.linspace(0., upper, steps+1)
    y = f(x)
    return (2*upper/steps)*(y[1:-1].sum() + (y[0]+y[-1])/2)


def mean(n, steps):
    upper = min(8., pi*sqrt(n)/2)
    area = integrate(lambda x: envelope(n, np.cos(x/sqrt(n))**2), upper, steps)
    return 3*area/(8*pi*sqrt(n))


def power(p):
    return sum(comb(10, k)*p**k*(1-p)**(10-k) for k in range(4, 11))


def bisect_increasing(f, target, low, high):
    assert f(low) <= target <= f(high)
    for _ in range(55):
        mid = (low+high)/2
        if f(mid) < target:
            low = mid
        else:
            high = mid
    return (low+high)/2


def optimum(n):
    # Numerical maximization on the positive half of the bright cell.
    # Locate the best mesh point then refine its neighborhood.
    d = np.linspace(0., pi/8, 5121)
    p = np.sin(Y + d)**4 * envelope(n, np.cos(4*d)**2)
    i = int(np.argmax(p))
    assert 0 < i < len(d)-1
    a, b = d[i-1], d[i+1]
    for _ in range(58):
        z, w = (2*a+b)/3, (a+2*b)/3
        if hit(n, z) > hit(n, w):
            b = w
        else:
            a = z
    return (a+b)/2


def main():
    compare_matrix()
    exact_crossing()
    C = 3/(8*pi) * integrate(profile, 8., 8192)
    assert abs(C - 3/(8*pi) * integrate(profile, 8., 4096)) < 1.e-12
    print("Limit of sqrt(n) * uniform mean %.10f" % C)
    print(" n    uniform   sqrt(n)*mean   mixed     targeted    iid mean waits (U/M/T)")
    for n in [1,2,3,4,5,6,8,16,32,64,256,1024,4096]:
        m = mean(n, 4096)
        assert abs(m - mean(n, 2048)) < 1.e-10
        mix = (m + PEAK)/2
        assert abs(hit(n, 0) - PEAK) < 1.e-11
        print("%4d  %.8f   %.8f   %.8f  %.8f  %7.3f/%5.3f/%5.3f" %
              (n, m, sqrt(n)*m, mix, PEAK, 1/m, 1/mix, 1/PEAK))
    cut = bisect_increasing(power, .99, 0., 1.)
    print("Four of ten. P0=.084 power %.9f. Target %.9f. Required p %.10f" %
          (power(.084), power(PEAK), cut))
    x99 = sqrt(-2*log(2/pi*asin((cut/PEAK)**.25)))
    x50 = sqrt(-2*log(2/pi*asin(.5**.25)))
    u = (1/(tan(Y)*32*pi*pi))**(1/3)
    print("x99 %.9f  x50 %.9f  drift u %.9f  gain coeff %.9f" %
          (x99, x50, u, 3*u/tan(Y)))
    print("Asymptotic half-width deg * sqrt(n): %.8f" % degrees(x99/4))
    print(" n   safe +/-deg    ns at 1MHz    scaled x    best +deg    p(best)   scaled u    scaled gain")
    for n in [1,2,3,4,8,16,64,256,1024,4096]:
        d = bisect_increasing(lambda a: -hit(n, -a), -cut, 0., pi/8)
        assert abs(hit(n, -d)-cut) < 1.e-10 and hit(n, d) >= cut
        off = optimum(n)
        top = hit(n, off)
        scale = n**(2/3)
        assert top > PEAK
        print("%4d  %10.6f   %10.6f    %.6f    %9.6f   %.8f  %.6f    %.6f" %
              (n, degrees(d), 1000*d/(2*pi), 4*sqrt(n)*d,
               degrees(off), top, off*scale, (top/PEAK-1)*scale))


if __name__ == "__main__":
    main()

