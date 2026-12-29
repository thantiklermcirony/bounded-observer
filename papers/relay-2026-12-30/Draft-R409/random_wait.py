"""Uniform return and motion check. Synthetic spectra only."""
from math import exp, log, pi, sqrt
import numpy as np


def kernel(y):
    # Average of 1-cos(uy), u uniform on [0,1].
    return np.where(abs(y) < .0005, y*y*(1/6-y*y/120+y**4/5040), 1-np.sinc(y/pi))


def tail(k, mean):
    return exp(k-mean-k*log(k/mean))


def main():
    rng = np.random.default_rng(409)
    y = np.geomspace(1e-8, 1e8, 20000)
    sup = 2*np.sin(np.minimum(y, pi)/2)**2
    assert np.max(sup/kernel(y)) < 3.00000001
    assert abs(sup[0]/kernel(y[0])-3) < 1e-12
    for i in range(125):
        n = 2+i % 13
        e = rng.normal(size=n)*10**rng.uniform(-3, 3)
        w = rng.dirichlet(np.ones(n))
        qbar = w@kernel(e[:, None]-e)@w
        q = 1-abs(np.exp(-1j*np.outer(np.linspace(0, 1, 301), e))@w)**2
        assert q.max() <= 3*qbar+5e-14
    print("20,000 frequency gaps and 125 positive launch spectra passed.")
    H = pi/20/8192
    e = np.array([g+f for g in [0,30,60,90] for f in [-.5, .5]])
    assert np.var(e)==1125.25
    q = np.mean(kernel(H*(e[:, None]-e)))
    assert q < np.var(e)*H**2/3 < 1.4e-7
    cap = .004+2*sqrt(6*3e-7)+91*H
    assert cap < .009
    print(f"Model mean failure {q:.10g}. Enclosed Pauli error {cap:.10f}.")
    cell = 2*4096*18*exp(-12000000*.0019**2/2)
    fp = cell+tail(210, 290)
    miss = cell+tail(211, 150)
    assert fp < .001 and miss < .001
    print(f"Total launches {4096*18*12000000+10**9:,}.")
    print(f"Error ceilings (rounded): false acceptance {fp:.8g}, target miss {miss:.8g}.")
    digital = np.arange(13)/12
    gap = 2*pi*12*250
    assert max(np.sin(gap*digital/2)**2)<1.e-20
    assert np.sin(gap*(1/6000)/2)**2>.999999
    print("Thirteen sampled digital delays miss a full orthogonal excursion.")
    print("Synthetic spectra, timing bounds and design probabilities. No physical data.")


if __name__ == '__main__':
    main()
