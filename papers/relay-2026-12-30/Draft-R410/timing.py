"""R410 timing checks. Python 3.11 and NumPy. All channels and timings are synthetic."""
from fractions import Fraction as F
from math import ceil, cos, exp, pi, sin, sqrt

import numpy as np


TAU = pi/60
T0, T1, T2, T3 = [i*TAU for i in range(57, 61)]
V = .95/sqrt(2)


def close(x, y, tol=1.e-10):
    np.testing.assert_allclose(x, y, atol=tol, rtol=0.)


def contrast():
    s = .95*sin(T0/2)**2
    ceiling = sqrt(1-s*s/2)
    lower = (V+.2)*(cos(pi/32)*cos(pi/16)*sin((T1-pi/480)/2))**2
    # Independent rational check with pi < 22/7, sqrt(2) < 1.4143.
    p, rt = F(22, 7), F(14143, 10000)
    assert rt**2 > 2
    s_lo = F(19, 20)*(1-(p/40)**2)
    w_lo = (F(19, 20)/rt+F(1, 5))*(1-(p/32)**2)*(1-(p/16)**2)*(1-(17*p/960)**2)
    assert 1-s_lo**2/2 < F(745, 1000)**2 and w_lo > F(827, 1000)
    assert lower-ceiling > .0834
    print(f"Both signs, |k| >= 2. Ceiling {ceiling:.10f}, analytic floor {lower:.10f}.")
    print(f"Uniform excess bound {lower-ceiling:.10f}. Rational check gives excess > 0.082.")
    for k in (-2, -1, 1, 2):
        def value(delta):
            assert T0 < T1+delta < T2+delta < T3
            clock = (cos(15*delta)*cos(30*delta))**2
            result = 0.
            for t in [T1, T2]:
                coef = abs(sum(np.exp(-30j*l*delta) for l in range(4))/4)**2
                close(coef, clock)
                result += (V+.2*sin(120*k*(t+delta)))*coef*sin((t+delta)/2)**2/2
            return result
        delta = pi/(240*k)
        full, half = value(delta), value(delta/2)
        if abs(k) == 1:
            assert full < ceiling < half
        else:
            assert full >= lower
        print(f"k={k:+d}, excess at full shift {full-ceiling:+.9f}, half {half-ceiling:+.9f}.")


def midpoint(n):
    return (np.arange(n)+.5)*TAU/(2*n)


def normalized(x, y, k):
    # +X input, Z readout. Use full ages and subtract the reference predictions.
    t = T1+x[:, None]-y
    env = 1-np.cos(t/2)**2
    def prob(origin):
        return abs(sum(np.exp(-30j*l*(t-origin)) for l in range(4))/4)**2
    ell = env*prob(T1)
    assert ell.min() > .4
    ref = env*(.95*prob(T0)+V*prob(T1))
    actual = env*(.95*prob(T0)+(V+.2*np.sin(120*k*t))*prob(T1))
    z = (actual-ref)/ell
    close(z, .2*np.sin(120*k*(x[:, None]-y)))
    return z


def corners():
    floor = (sin((T1-TAU/2)/2)*cos(pi/8)*cos(pi/4))**2
    p = F(22, 7)
    assert (1-(p/48)**2)*(1-(p/8)**2)/2 > F(42, 100)
    print(f"Envelope lower bound {floor:.10f}.")
    # Four different midpoint grids. In units TAU/512 all offsets are integral.
    # Their two x values differ by 4 modulo 8, the two y values by 1 modulo 2.
    x, xx, y, yy = [midpoint(n) for n in (16, 32, 64, 128)]
    ix, ixx, iy, iyy = [np.rint(v*512/TAU).astype(int) for v in (x, xx, y, yy)]
    dx = ix[:, None]-ixx
    dy = iy[:, None]-iyy
    assert np.all(dx % 8 == 4) and np.all(dy % 2 == 1)
    ks = [sign*k for k in (1, 2, 3, 5, 11, 15, 17, 31, 63, 65, 127) for sign in (-1, 1)]
    for k in ks+[256]:
        A, B = normalized(x, y, k), normalized(x, yy, k)
        C, D = normalized(xx, y, k), normalized(xx, yy, k)
        Q = np.mean(A**2)
        # Sum over y, y' separately, then over x, x'. No four-dimensional array.
        R = np.mean((A@C.T/len(y))*(B@D.T/len(yy)))
        if k == 256:
            assert max(abs(Q), abs(R)) < 1e-18
            print("The same finite grids miss k=256, despite the continuous signal.")
        else:
            close([Q, R], [.02, .0002], 1.e-12)
            for z in (x, xx, y, yy):
                rows = np.array([np.cos(120*k*z), np.sin(120*k*z)])
                close(rows@rows.T/len(z), np.eye(2)/2)
            if k == ks[-1]:
                print(f"{len(ks)} signed frequencies on distinct-age midpoint rectangles. "
                      f"Q={Q:.7f}, R={R:.7f}.")


def interval_example():
    # Signed return of a uniform launch on a small list of energies.
    # Distinct integer frequencies 0, +/-2, +/-5, +/-7, +/-4 give rank nine.
    a = T = L = 2*pi
    def response(t, E):
        return 2*abs(sum(np.exp(1j*w*t) for w in E)/len(E))**2-1
    def f(t):
        return response(t, [0, 2, 7])-response(t, [0, 4])
    x = (np.arange(64)+.5)*(T+L)/64
    y = (np.arange(64)+.5)*L/64
    K = f(a+x[:, None]-y)
    s = np.linalg.svd(K/64, compute_uv=False)
    m = 1+3*2+2*1
    assert np.sum(s > 1e-10) == m
    Q, R = np.mean(K**2), np.mean((K@K.T/64)**2)
    close([Q, R], [sum(s**2), sum(s**4)])
    c = 1+T/L
    bound = sqrt(c)*min(sqrt(m*Q), m**.75*R**.25)
    t = np.linspace(a, a+T, 101)
    coupled = t[:, None]-a+y
    assert coupled.min() >= 0 and coupled.max() <= T+L
    close(f(a+coupled-y), np.broadcast_to(f(t[:, None]), coupled.shape))
    assert max(abs(f(t))) <= bound
    print("Nine-frequency model. Both route moments and 101 coupled ages checked.")


def budgets():
    # A one-sided error per setting <= exp(-z) at half-threshold separation.
    def count(threshold, B, z):
        n = ceil(8*z*B*B/threshold**2)
        assert n*threshold**2 >= 8*z*B*B > (n-1)*threshold**2
        return n
    m, c, e = 1+40*39+80*79, 2, F(9, 1000)
    q = e**2/(c*m)
    r = q*q/m
    assert 18*exp(-8) < .01 and exp(-5) < .01
    for name, u, b, size in (("Q", q, 4, 2), ("R", r, 16, 4)):
        n = count(u, b, 8)
        print(f"Whole interval {name}. Limit {float(u):.9g}, "
              f"groups per setting {n}, total launches {18*size*n}.")
    for name, u, b, size in (("Q", F(1, 50), 25, 2), ("R", F(1, 5000), 625, 4)):
        n = count(u, b, 5)
        print(f"Known rival family {name}. Groups {n}, total launches {size*n}.")


if __name__ == "__main__":
    contrast()
    corners()
    interval_example()
    budgets()
    print("Synthetic calculations and prospective budgets only.")
