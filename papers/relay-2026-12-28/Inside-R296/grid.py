"""R296. Finite equidistant clock and return bounds. See Grid.md.

Only NumPy and the Python standard library are needed. Polynomial
identities and rational signs use exact arithmetic. Secants, widths and
Fourier projections are numerical checks. The asymptotic existence and
density statements use the paper proof, not a numerical extrapolation.
"""

from fractions import Fraction as Q
from math import acos, ceil, cos, floor, pi, sqrt

import numpy as np


def close(a, b, eps=2e-11):
    assert np.max(np.abs(np.asarray(a)-np.asarray(b))) < eps


def bisect(f, a, b):
    assert f(a)*f(b) < 0
    for _ in range(70):
        c = (a+b)/2
        if f(c) == 0:
            return c
        if f(a)*f(c) > 0:
            a = c
        else:
            b = c
    return (a+b)/2


def s(u):
    y = sqrt((1+u)/2)
    return 3/(4*y) + 1/(4*(1+y))


def cubic(y):
    return y**3 - 5*y**2 + 5*y + 1


def threshold_poly(z):
    return 64*z**6 + 96*z**5 - 32*z**4 - 72*z**3 + 10*z + 1


def arithmetic():
    # Rational root checks for 2v at the minimax and zero-floor transitions.
    assert all(4*x**3-11*x+1 != 0 for n in (1, 2, 4) for x in (Q(1, n), Q(-1, n)))
    assert all(x**4+2*x**3-x**2-6*x+1 != 0 for x in (-1, 1))
    assert all(z*2 != -6 for z in (-1, 1))  # no two monic quadratic factors
    assert all(cubic(z) != 0 for z in (-1, 1))
    assert -64*cubic(Q(-1, 4)) == 37
    assert cubic(2) < 0 < cubic(4)
    assert threshold_poly(Q(-109, 1000)) < 0 < threshold_poly(Q(-108, 1000))
    # Seven distinct rational evaluations certify equal degree-six polynomials.
    for n in range(-3, 4):
        assert threshold_poly(Q(n, 2)) == cubic(n*n+n)
    # Exact bounds used for the derivative-column independence proof.
    assert 3*((1+Q(60, 100))**2-Q(8, 100)) > 4*Q(8, 100)*(1+2*Q(61, 100))


V0 = bisect(lambda v: s(v)-1-4*v, 0., 1/8)
VZ = bisect(lambda v: s(v)-1-2*v, 0., 1/8)
T0 = V0/(1+V0)
ELL = bisect(threshold_poly, -.109, -.108)
INNER = sqrt((1-2*ELL**2)/(2*(1-4*ELL**2)))
WIDTH = 4*acos(ELL)


def secant(K, v):
    # The two adjacent interior nodes in increasing cosine order.
    j = max(1, min(K-2, floor(K*acos(v)/pi)))
    a, b = cos((j+1)*pi/K), cos(j*pi/K)
    assert -1 < a < b < 1 and a-1e-13 <= v <= b+1e-13
    d = (s(b)-s(a))/(b-a)
    c = s(a)-a*d
    assert d < 0 < c
    return a, b, c, d


def roots(K):
    if K == 2:
        return (sqrt(2)-1)/(7+sqrt(2)), (sqrt(2)-1)/(3+sqrt(2))
    out = []
    for v0, slope in ((V0, 4), (VZ, 2)):
        a, b, c, d = secant(K, v0)
        v = (c-1)/(slope-d)
        assert a < v < b and v0 < v <= 1/8+1e-13
        out.append(v/(1+v))
    return out


def check_measure(K, u, w, moments):
    # Construct the actual joint eigenstate with clock index n=2K-j.
    # Orders j can be half-integral in the four-zero width replay only.
    h = pi/K
    j = np.rint(np.arccos(u)/h).astype(int)
    close(np.cos(j*h), u)
    js = np.r_[j, -j]
    weights = np.r_[w, w]/2
    assert np.min(weights) > -1e-13
    keep = weights > 1e-14
    js, weights = js[keep], weights[keep]
    # Combine duplicated zero-energy sign entries.
    levels, inverse = np.unique(js, return_inverse=True)
    weights = np.bincount(inverse, weights=weights)
    close(weights.sum(), 1.)
    obs = [1., 1.5, 2., 3.]
    close(np.exp(-1j*np.outer(obs, h*levels)) @ weights, moments)
    return levels, weights


def stationary(K, levels, weights, moments):
    # The Fourier bras have positive phase. The clock ket convention is
    # exp(-2 pi i n l / (4K)). Check the whole state, not only probabilities.
    D = 4*K
    offset = float(levels[0] % 1)
    assert offset in (0., .5)
    n = np.rint(2*K+offset-levels).astype(int)
    assert np.all((0 <= n) & (n < D))
    close(n+levels, 2*K+offset)
    joint = np.zeros((D, len(levels)), complex)
    psi = np.sqrt(weights)
    joint[n, np.arange(len(levels))] = psi
    close(np.linalg.norm(joint), 1.)
    slices = np.fft.ifft(joint, axis=0)*sqrt(D)
    close(D*np.sum(abs(slices)**2, axis=1), 1.)
    ticks = np.array([0, 2, 3, 4, 6])
    state = slices[ticks]*sqrt(D)*np.exp(-2j*pi*ticks[:, None]*(2*K+offset)/D)
    close(state, np.exp(-2j*pi*np.outer(ticks, levels)/D)*psi)
    close(state @ psi, np.r_[1., moments])


def narrow():
    # An asymmetric, strictly narrower spectrum catches a reversed Fourier
    # convention that would be invisible in all symmetric return examples.
    K = 11
    h = pi/K
    levels = np.array([-4.5, -1.5, .5, 5.5])
    weights = np.array([.1, .2, .3, .4])
    times = np.array([1., 1.5, 2., 3.])
    moments = np.exp(-1j*np.outer(times, h*levels)) @ weights
    assert abs(moments[0].imag) > .1
    stationary(K, levels, weights, moments)
    shift = -K-levels.min()
    shifted = levels+shift
    assert shifted.min() == -K and shifted.max() < K
    stationary(K, shifted, weights, moments*np.exp(-1j*h*times*shift))
    close(abs(np.exp(-1j*np.outer(times, h*shifted)) @ weights), abs(moments))


def witness(K, t, full=False):
    if K == 2:
        u = np.array([-1., 0., 1.])
        w = np.array([(1-t)/4, (1-t)/2, (1+3*t)/4])
        F = (1+3*t-sqrt(2)*(1-t))/4
        m = np.array([t, F, t, t])
    else:
        v = t/(1-t)
        a, b, c, d = secant(K, v)
        rho = np.array([b-v, v-a])/(b-a)
        nodes = np.array([a, b])
        inner = (1-t)*rho/(2*(1-nodes**2))
        edges = [(1+sign*t-np.sum(inner*(1+sign*nodes)))/2 for sign in (-1, 1)]
        assert min(edges) > 0
        u = np.r_[-1., nodes, 1.]
        w = np.r_[edges[0], inner, edges[1]]
        F = (1+t-(1-t)*(c+d*v))/2
        m = np.array([t, F, t, -t])
        z = np.cos(np.arange(K+1)*pi/K)
        f = (2*z-1)*np.sqrt(np.maximum(0., (1+z)/2))
        major = (1+z)/2-(1-z*z)*(c+d*z)
        assert min(major-f) > -2e-12
        coeff = np.array([.5-c/2, .5-d/4, c/2, d/4])
        close(np.polynomial.chebyshev.chebval(z, coeff), major)
        close(F, coeff[0]+sum(abs(coeff[1:]))*t)
    levels, weights = check_measure(K, u, w, m)
    if full:
        stationary(K, levels, weights, m)
    return F


def column(x):
    return np.array([1., 2*x*x-1, 4*x**3-3*x, 8*x**4-8*x*x+1,
                     32*x**6-48*x**4+18*x*x-1])


def zero_width(K):
    h = pi/K
    steps = ceil(WIDTH/h+2*sqrt(h))
    offset = (steps % 2)/2
    indices = [offset]
    for x in (ELL, INNER):
        center = 2*acos(x)/h
        lower = floor(center-offset-sqrt(h))+offset
        upper = ceil(center-offset+sqrt(h))+offset
        assert lower < center < upper
        indices.extend((lower, upper))
    assert 2*indices[2] == steps and max(indices) == steps/2
    assert len(set(indices)) == 5 and min(indices) >= 0
    matrix = np.column_stack([column(cos(j*h/2)) for j in indices])
    w = np.linalg.solve(matrix, [1., 0., 0., 0., 0.])
    assert min(w) > 0
    close(w.sum(), 1.)
    pairs = [(j, p) for j, p in zip(indices, w) if j == 0]
    pairs.extend((sign*j, p/2) for j, p in zip(indices, w) if j > 0 for sign in (-1, 1))
    js, masses = np.array(pairs).T
    assert min(masses) > 0
    close((js.max()-js.min())*h, steps*h)
    moments = np.exp(-1j*np.outer([1., 1.5, 2., 3.], h*js)) @ masses
    close(moments, np.zeros(4))
    stationary(K, js, masses, np.zeros(4))
    return steps, min(w), max(abs(moments))


def main():
    arithmetic()
    narrow()
    close(4*(2*V0)**3-11*(2*V0)+1, 0.)
    close((2*VZ)**4+2*(2*VZ)**3-(2*VZ)**2-6*(2*VZ)+1, 0.)
    print("Continuum floor %.12f   first zero cap amplitude %.12f" % (T0*T0, VZ/(1+VZ)))
    print(" K    levels    minimax P     first zero t    P(3/2) at t=0")
    for K in range(2, 257):
        t, z = roots(K)
        assert T0 < t < z <= 1/9+1e-13
        close(witness(K, t, True), -t)
        close(witness(K, z, True), 0.)
        for cap in (0., .02, .04, .075, .09, .1, 1/9):
            y = witness(K, cap)
            if cap == 0.:
                zero = y*y
                if K % 2 == 0:
                    close(zero, (sqrt(2)-1)**2/16)
                else:
                    assert zero > (sqrt(2)-1)**2/16
        if K in (2, 3, 4, 5, 8, 9, 34, 35, 36, 64, 128, 256):
            print("%3d   %5d    %.10f  %.10f      %.10f" % (K, 4*K, t*t, z, zero))
    print("All secant and return checks passed for K=2 through 256.")
    print("Four-zero threshold B*/pi %.12f" % (WIDTH/pi))
    print("  K     ceil(B*/h)   constructed steps   min node weight   max residual")
    for K in (64, 65, 96, 97, 128, 129, 256, 257, 512, 513, 1024, 1025):
        steps, smallest, residual = zero_width(K)
        low = ceil(WIDTH*K/pi)
        assert low <= steps <= low+1
        print("%4d        %4d              %4d          %.6e      %.1e" %
              (K, low, steps, smallest, residual))


if __name__ == "__main__":
    main()
