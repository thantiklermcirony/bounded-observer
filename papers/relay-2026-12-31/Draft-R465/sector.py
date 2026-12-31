"""R465. Synthetic sector readout. Python 3.11 and NumPy.

The first check propagates a rectangular vertex-edge generator directly.
The lattice check sums translated link operators with actual winding phases.
The sample calculation uses a seeded random source and no measured data.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"

from itertools import product
from math import ceil, log, pi
import numpy as np


def close(x, y, tol=1e-10):
    assert np.max(abs(x-y)) < tol


def direct():
    rng = np.random.default_rng(465)
    v, e = 8, 11
    C = rng.normal(size=(e, v))+1j*rng.normal(size=(e, v))
    C *= pi/(2*np.linalg.norm(C, 2))
    f = np.ones(v)/np.sqrt(v)
    H = np.block([[np.zeros((v, v)), C.conj().T], [C, np.zeros((e, e))]])
    energies, Q = np.linalg.eigh(H)
    start = np.concatenate((f, np.zeros(e)))
    lam, W = np.linalg.eigh(C.conj().T @ C)
    p, omega = abs(W.conj().T @ f)**2, np.sqrt(lam)
    close(omega.max(), pi/2)
    ticks = np.arange(101)
    columns = Q @ ((Q.conj().T @ start)[:, None]*np.exp(-1j*np.outer(energies, ticks)))
    z = 2*(abs(columns[:v])**2).sum(axis=0)-1
    close(z, p @ np.cos(2*np.outer(omega, ticks)))
    patch_only = abs(f @ columns[:v])**2
    assert np.max(abs(patch_only-(1+z)/2)) > .1
    print("Direct rectangular evolution agrees with doubled-frequency moments at 101 ticks.")
    return z, np.linalg.norm(C @ f)**2


def lattice(theta, omega, N=4):
    coords = np.array(list(product(range(N), repeat=3)))
    I = np.eye(N**3)
    A = .014
    b = (omega**2 - 2*A)/4
    assert b > 0 and 4*(A+b) < 4

    def term(v):
        end = coords + v
        j = np.ravel_multi_index((end % N).T, (N,)*3)
        phase = np.exp(1j*theta*(end[:, 0]//N))
        diff = I - phase[:, None]*I[j]
        return diff.conj().T @ diff

    extra = np.array([N, 0, 0])
    L = b*term(extra)
    for s in product((0, 1), repeat=3):
        if any(s):
            L += A/14*(term(s) + term(extra+s))
    return L, np.all(coords < 2, axis=1)/np.sqrt(8)


def lattice_check():
    a, b = pi-1.99, 1.99
    L0, f = lattice(0, a)
    close(L0, lattice(0, b)[0])
    assert np.count_nonzero(abs(L0[0]) > 1e-12) == 15
    high, low = lattice(pi, b)[0], lattice(pi, a)[0]
    close(high, b*b*np.eye(len(f)))
    close(low, a*a*np.eye(len(f)))
    ticks = np.arange(129)
    close(np.cos(2*a*ticks), np.cos(2*b*ticks))
    gap = np.vdot(f, (high-low) @ f).real
    close(gap, b*b-a*a)
    print("Seven-residue room, band 2. Same untwisted stiffness and same sector")
    print(f"probabilities at twist pi through tick 128. Twisted energy gap {gap:.9f}.")
    readings = []
    for omega in (a, b):
        val, W = np.linalg.eigh(lattice(pi/2, omega)[0])
        readings.append(abs(W.conj().T @ f)**2 @ np.cos(np.sqrt(val))**2)
    assert abs(readings[0]-readings[1]) > .01
    print(f"At twist pi/2 the tick-one vertex probability gap is {abs(readings[0]-readings[1]):.9f}.")


def capped(z, energy):
    print(" cap    mean wait   second moment about pi^2/12    absolute bias")
    for J in (1, 5, 10, 25, 50, 100):
        ell = np.arange(1, J+1, dtype=float)
        B, S = (ell**-2.5).sum(), (ell**-1.5).sum()
        probabilities = ell**-2.5/B
        scores = B*np.sqrt(ell)*(-1.)**ell
        wait = probabilities @ ell
        second = probabilities @ scores**2
        bias = abs(energy-(pi*pi/12 + (probabilities*scores) @ z[1:J+1]))
        close(wait*second, S*S)
        assert wait < 3 and second < 5 and bias <= 1/J
        print(f"{J:4d}    {wait:9.6f}   {second:27.8f}    {bias:13.8f}")
    eps, beta = .1, .01
    blocks = ceil(8*log(1/beta)) | 1
    trials = ceil(20/eps**2)
    rng = np.random.default_rng(4650)
    idx = rng.choice(J, size=(blocks, trials), p=probabilities)
    plus = rng.random(idx.shape) < (1+z[idx+1])/2
    results = pi*pi/12 + scores[idx]*np.where(plus, 1., -1.)
    estimated = np.median(results.mean(axis=1))
    print(f"Seeded simulation. {blocks} blocks of {trials} launches, {int(ell[idx].sum())} ticks.")
    print(f"Exact energy {energy:.7f}, median estimate {estimated:.7f},"
          f" 99% theoretical allowance {eps+1/J:.2f}.")


def finite_obstruction():
    print(" cap    identical ticks 0..cap    energy gap times cap")
    for J in (1, 2, 4, 8, 16, 32, 64):
        M = 8*J
        phase = 2*pi*np.arange(M)/M
        omega = np.abs(pi-phase)/2

        def fejer(a):
            return abs(np.exp(1j*np.outer(phase, np.arange(a))).sum(axis=1))**2/(a*M)

        left = fejer(J)/2
        left[0] += .5
        right = fejer(2*J)
        close(left.sum(), 1.)
        close(right.sum(), 1.)
        ticks = np.arange(2*M+1)
        signed = ((left-right) @ np.cos(2*np.outer(omega, ticks)))*(-1.)**ticks
        dist = np.minimum(ticks % M, (-ticks) % M)
        expected = (1+np.maximum(1-dist/J, 0))/2 - np.maximum(1-dist/(2*J), 0)
        close(signed, expected)
        close(signed[:J+1], 0.)
        gap = (left-right) @ omega**2
        assert gap >= 1/(8*J)
        print(f"{J:4d}    {J+1:22d}    {J*gap:20.10f}")


if __name__ == "__main__":
    z, energy = direct()
    lattice_check()
    capped(z, energy)
    finite_obstruction()
