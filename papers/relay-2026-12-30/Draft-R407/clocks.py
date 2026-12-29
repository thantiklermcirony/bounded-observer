"""Clock, Costs and Rotor supplemental checks. Synthetic only."""
from math import ceil, cos, exp, log, pi, sin, sqrt
import numpy as np


def threshold(n):
    return 1/(n*sin(pi/(2*n)))


def one_sided(t):
    # Stable real and imaginary parts for 0 <= t << 1
    if abs(t) < .005:
        amp = 1-t*t/12+t**4/360-1j*(t/3-t**3/60+t**5/2520)
    else:
        amp = 2*((1-cos(t))+1j*(sin(t)-t))/t**2
    return abs(amp)**2


def reverse(w, energies):
    L = len(w)
    h = 1/(2*L)
    seq = np.exp(-1j*h*np.outer(np.arange(2*L-1, -1, -1), energies)) @ w
    # Increasing powers in the generating functions.
    Q = np.array([1.+0j])
    for e in energies:
        Q = np.convolve(Q, [1., -np.exp(1j*e*h)])
    assert np.max(abs(np.convolve(Q, seq)[L:2*L])) < 5e-11
    assert (32**L)*max(abs(seq[:L])) >= 1-1e-11


def main():
    u, wt = np.polynomial.legendre.leggauss(128)
    x = (u+1)/2
    t = np.linspace(0., 102., 409)
    amp = np.exp(-1j*np.outer(t,x)) @ (wt*(1-x))
    a = np.array([one_sided(v) for v in t])
    assert max(abs(abs(amp)**2-a)) < 2e-13
    deriv = 2*np.real(amp.conj()*(np.exp(-1j*np.outer(t,x)) @ (-1j*x*wt*(1-x))))
    v = t[1:]
    exact = -16*(v*np.cos(v/2)-2*np.sin(v/2))**2/v**5
    assert max(abs(deriv[1:]-exact)) < 2e-13
    assert max(np.diff(a)) <= 0
    print("409 spectral quadratures and 408 nonzero-time derivative checks passed.")
    rng = np.random.default_rng(407)
    for L in range(1, 14):
        for _ in range(10):
            reverse(rng.dirichlet(np.ones(L)), rng.uniform(0., 50., L))
    print("130 reverse recurrences from the second half of the interval passed.")
    for n in range(2, 101):
        c = threshold(n)
        eta = (threshold(n-1)+c)/2
        g = eta-c
        e = g*g/64
        r = ceil(log(e)/log(cos(pi/8)**2))
        assert (r+1)*log(32.) >= -.5*log(e)
        assert r*log(cos(pi/8)**2) <= log(e)
        for continuous in (False, True):
            if continuous:
                a = one_sided
                t0 = 4/sqrt(e)
                slow = sqrt(e)/t0
            else:
                a = lambda t: exp(-t)
                t0 = log(1/e)
                slow = e/t0
            start = 2*pi*ceil(t0/(slow*2*pi))
            # Some ideal angles below are separated by less than one
            # floating-point time step. Test envelopes, not angle synthesis.
            assert start > t0
            assert a(t0) <= e*(1+1e-11)
            assert 1-a(slow*t0) <= e+3e-15
            assert a(slow*start) <= e*(1+1e-11)
        if n in (2, 3, 4, 8, 16, 32, 64, 100):
            print(f"n={n:3d}, g={g:.8g}, switch power {r:3d}, W excess >= {23*g/32:.8g}")
        theta = pi/(2*n)
        eta_d = (c+1/((n-2)*sin(theta)+sin(2*theta)))/2
        alpha = sum(1/sin((j+.5)*pi/n)-sin((j+.5)*pi/n) for j in range(n))/n
        b = (eta_d-c)/(eta_d+alpha)
        assert sin(sqrt(2*b)/2)**2 <= b*.50000001
        assert (eta_d+alpha)*(1-b/2) > c+alpha
    print("99 discrete timing bounds and 198 whole-half-line envelopes passed.")
    print("Ideal switch models only. No data from physical clocks.")


if __name__ == '__main__':
    main()
