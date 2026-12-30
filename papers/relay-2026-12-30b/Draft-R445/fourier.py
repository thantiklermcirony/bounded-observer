"""Exact-list simulations of the device in R445 (floating matrix operations).

All calendar positions and all sign strings are represented. This tests
the circuit identity, including feedback, not the asymptotic sampling claim.
"""
from itertools import product
from math import ceil, sqrt
import numpy as np


def trials(n, p, f, c, phase, seed, switch=True):
    rng = np.random.default_rng(seed)
    G = rng.normal(size=(4, 4))+1j*rng.normal(size=(4, 4))
    lab = np.linalg.qr(G)[0]
    initial = lab[:, 0]
    ref = np.zeros((n, 2, 4, 4), complex)
    live = np.outer(initial, initial.conj())
    theta = np.exp(1j*phase)
    t = theta*c*sqrt(p[0]*p[1])
    filt = np.tile([[p[0], t], [t.conjugate(), p[1]]], (2, 2))
    for j in range(n):
        rho = lab@live@lab.conj().T
        live = rho*filt
        ref[j, 0] = live
        for i in (0, 1):
            ref[j, 1, ::2, ::2] += (1-p[i])*rho[i::2, i::2]
    q = [1-(1-x)/f for x in p]
    u = abs(t)/(1-f)
    assert 0 <= u <= 1 and min(q) > 0
    # The switch uses only elapsed ticks and marked ones.
    # At depth j advance when j + marked_ones >= H.
    H = ceil(n/2)
    r = 2**H
    m = max(r, 2**(n-ceil(H/2)))
    ell = np.arange(m)
    F = np.exp(2j*np.pi*np.outer(ell, ell)/m)/sqrt(m)
    assert np.max(abs(F.conj().T@F-np.eye(m))) < 1.e-12
    result = np.zeros_like(ref)
    cuts = sorted({0.} | {q[0]**(j-k)*q[1]**k for j in range(n+1)
                          for k in range(j+1)})
    splits = set()
    def add(j, event, X):
        mat = X.reshape(-1, 4)
        result[j,event] += mat.T@mat.conj()
    # Axes of X are current program label, initial mixture column, lab.
    # Trace over the first. Sum incoherently over the second.
    def follow(j, ones, marks, split, X):
        if j == n:
            return
        X = X@lab.T
        def quiet(Z, k, count):
            s = split
            if s == 0 and j+1+k >= H:
                s = j+1
                splits.add(s)
                if switch:
                    Z = (F@Z.reshape(m,-1)).reshape(m,r,4)
            add(j, 0, Z)
            follow(j+1, k, count, s, Z)

        if plan[j]:
            for i in (0, 1):
                keep = np.zeros_like(X)
                k = ones+i
                a = marks+1
                if threshold <= q[0]**(a-k)*q[1]**k:
                    keep[:, :, i::2] = X[:, :, i::2]
                    quiet(keep, k, a)
                else:
                    keep[:, :, ::2] = X[:, :, i::2]
                    add(j, 1, keep)
        else:
            bit = j-split
            assert 2**(bit+1) <= (m if split else r)
            sign = 1-2*((ell >> bit) & 1)
            # A0+i*s*A1 in a real gauge, followed by the phase.
            X[:, :, 1::2] *= (theta.conjugate()*(u+1j*sign*sqrt(1-u*u)))[:,None,None]
            quiet(X, ones, marks)

    for plan in product((0, 1), repeat=n):
        wt = f**sum(plan)*(1-f)**(n-sum(plan))
        for a,b in zip(cuts,cuts[1:]):
            threshold = (a+b)/2
            X = np.zeros((m,r,4), complex)
            X[:r] = np.eye(r)[:, :, None]*initial*sqrt(wt*(b-a)/r)
            follow(0,0,0,0,X)
    for j in range(n):
        total = result[j,0]+result[:j+1,1].sum(axis=0)
        assert abs(np.trace(total)-1) < 3.e-12
    diff = result-ref
    return max(abs(diff.flatten())), splits, r, m


if __name__ == "__main__":
    assert __debug__
    cases = [(5, (1.,49/64), .25, 5/6, .15, 126),
             (4, (.875,.9375), .25, .50, -.46, 442),
             (5, (.9375,.875), .25, 0., 1.23, 444),
             (5, (1.,1.), .25, .70, 0., 807)]
    print("depth  rank  register  switch times  correct Fourier  omitted Fourier")
    for case in cases:
        good, times, r, m = trials(*case)
        bad = trials(*case, switch=False)[0]
        assert good < 3.e-12 and bad > 1.e-5
        print(case[0],r,m,sorted(times),"<3e-12",f"{bad:.7f}")
    print("Errors are largest absolute matrix entries across all times and both flags.")
