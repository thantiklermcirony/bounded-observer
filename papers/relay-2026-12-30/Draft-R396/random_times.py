"""Synthetic checks. Analytic kernel against direct triangular quadrature."""
from math import pi, exp, sqrt
import numpy as np
from scipy.integrate import quad


def residual(y, J):
    return 1 - sum(np.sinc(y-k)**2 for k in J)


def direct(y, J):
    def integrand(u):
        w = sum(np.cos(2*pi*k*u) for k in J)
        return 2*(1-u)*(1-w*np.cos(2*pi*y*u))
    return quad(integrand, 0, 1, epsabs=1e-12, epsrel=1e-12, limit=200)[0]


rng = np.random.default_rng(39641)
grid = np.linspace(-10., 10., 20001)
for J in [(0,), (-1, 1), (-1, 0, 1)]:
    mass = residual(grid, J)
    distance = np.min([abs(grid-k) for k in J], axis=0)
    assert np.all(mass >= np.minimum(1., distance**2)/pi**2 - 1.e-14)
    assert np.all(mass[distance>.500001] >= 4/pi**2 - 1.e-14)
    assert np.max(mass) <= 1+1.e-14
    assert np.max(abs(mass[distance==0])) < 1.e-14
    ys = np.r_[np.arange(-6, 7), rng.uniform(-15, 15, 60)]
    assert max(abs(direct(y, J) - residual(y, J)) for y in ys)<1.e-11
    for _ in range(200):
        y = rng.uniform(-5,5,20)
        w = rng.dirichlet(np.ones(len(y)))
        ell = w @ residual(y, J)
        near = np.array(J)[np.abs(y[:,None]-np.array(J)).argmin(axis=1)]
        u = rng.uniform(0,4)
        error = w @ abs(np.exp(1j*u*y) - np.exp(1j*u*near))**2
        assert error <= pi*pi*max(4., u*u)*ell + 1.e-12
    print("J =", J, len(grid), "frequencies,",len(ys),"quadratures, 200 trajectory bounds")
print("Pure single-frequency rivals under the triangular clock")
for q in (1, 3, 9, 9668849):
    a = residual(q, (-1,1))
    assert abs(a - int(q != 1)) < 1.e-14
    print("Relative speed %8d. Expected score %.6f" % (q,a))
print("Tiny fast sector. Dimension fraction, mean score, rms error")
for n in (10,100,1000,10000):
    score = residual(2*n+1, (-1,1))/n
    err = sqrt((2*n)**2/n)
    assert abs(score-1/n) < 1.e-14 and abs(err-2*sqrt(n)) < 1.e-12
    print("1/%5d %12.6f %12.6f"%(n, score, err))
p = exp(-2*256*.45**2/16)
assert p < .00154
print("256 launches with score-mean uncertainty 0.05. Each tail at most %.8f"%p)
