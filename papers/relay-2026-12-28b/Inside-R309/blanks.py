"""Finite reversible two-sector return bounds from Blanks.md.
No sampling. NumPy checks of constructions plus exact rational examples.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

from fractions import Fraction as F
from math import sqrt
import numpy as np


def same(X, Y, tol=3e-10):
    assert np.max(np.abs(np.asarray(X)-np.asarray(Y))) < tol


def rotation(R, loads):
    # The first n input directions of F are paired with lower inputs.
    m, n = len(R), len(loads)
    q = np.asarray(loads)
    s, t = np.sqrt(1-q), np.sqrt(q)
    U = np.zeros((m+n, m+n), complex)
    U[:m, :m] = R*np.r_[s, np.ones(m-n)]
    U[:m, m:] = R[:, :n]*t
    U[m:, :n] = np.diag(t)
    U[m:, m:] = -np.diag(s)
    return U


def tuned(M, T, p):
    # A stationary block with the same survival for every initial direction.
    # Use one lower direction. Replication is by direct sum.
    assert T >= M and 0 < p < 1
    radius = (1-p)**(.5/M)
    lam = radius*np.exp(2j*np.pi*np.arange(M)/T)
    gram = 1/(1-np.outer(lam.conj(), lam))
    V = np.linalg.cholesky(gram).conj().T
    A = (V*lam)@np.linalg.inv(V)
    q, s, vh = np.linalg.svd(A)
    same(s, np.r_[np.ones(M-1), sqrt(1-p)])
    same(np.linalg.matrix_power(A, T), np.eye(M)*radius**T)
    return np.block([[A, sqrt(p)*q[:, -1:]],
                     [sqrt(p)*vh[-1:], np.array([[-sqrt(1-p)]])]])


def repeat(U, n):
    return np.kron(U, np.eye(n))


def check(units, m):
    # Literal first-return amplitudes from a blank stream and one-load
    # terminal-storage amplitudes, computed independently.
    K = np.eye(m)
    stored = []
    first = []
    for U in units:
        same(U.conj().T@U, np.eye(len(U)))
        A, Q = U[:m, :m], U[:m, m:]
        C = U[m:, :m]
        first.append(C@K)
        K = A@K
        stored = [A@h for h in stored]+[Q]
    R = np.vstack(first)
    B = np.hstack(stored)
    same(R.conj().T@R, np.eye(m)-K.conj().T@K)
    same(B@B.conj().T, np.eye(m)-K@K.conj().T)
    same(np.linalg.svd(B, compute_uv=False), np.linalg.svd(R, compute_uv=False))
    e = np.linalg.eigvalsh(R.conj().T@R)
    if all(U is units[0] for U in units):
        for f, h in zip(first, reversed(stored)):
            same(np.vdot(f, f), np.vdot(h, h))
    return np.array([e[0], e.mean(), e[-1]])


def regimes():
    M, n, p = 5, 3, .4
    m = M*n
    fixed = rotation(np.eye(m), [p]*n)
    cycle = rotation(np.roll(np.eye(m), n, axis=0), [p]*n)
    sparse = rotation(np.eye(m), [1, .2, 0])
    print("m 15, n 3, p 0.4. Minimum, uniform and maximum first-hit probabilities")
    for T in (3, 5, 7, 11):
        q = 1-(1-p)**T
        a = check([fixed]*T, m)
        same(a, [0, q/M, q])
        c = check([sparse]*T, m)
        same(c, [0, (1+1-.8**T)/m, 1])
        U = cycle if T <= M else repeat(tuned(M, T, p), n)
        b = check([U]*T, m)
        if T <= M:
            same(b, [0 if T < M else p, p*T/M, p])
        else:
            same(b, 1-(1-p)**(T/M))
        check([fixed, cycle, U], m)
        for label, out in (("aligned", a), ("spread", b), ("mean only", c)):
            print(T, label, *(f"{max(0, x):.9f}" for x in out))
    # Perfect immediate intake. At each possible insertion time a complete
    # n-dimensional load still survives to the deadline T=M.
    for T in (1, M-1, M, M+1):
        U = rotation(np.roll(np.eye(m), n, axis=0), [1]*n)
        same(check([U]*T, m), [int(T >= M), min(1, T/M), 1])


def weak_mix():
    # Simple rational bound. All nonzero phases are < 10^-10 radians.
    m, T = 1024, 10**8
    delta = F(1, 10**10)
    ceiling = (1+(T-1)*delta**2)/m
    assert ceiling < F(".000976563")
    print("Full reachability example, 100000000 blank contacts")
    print("Uniform hit probability at most", ceiling, "below 0.000976563")
    # Smaller numerical instance checks the same construction.
    m, eps = 8, .03
    j = np.arange(m)
    V = np.exp(2j*np.pi*np.outer(j, j)/m)/sqrt(m)
    R = (V*np.exp(1j*eps*j/m))@V.conj().T
    U = rotation(R, [1])
    for t in (1, 2, 4, 8):
        _, q, _ = check([U]*t, m)
        assert 1/m-1e-12 <= q <= (1+(t-1)*eps**2)/m+1e-12


def active():
    # Direct finite average of the unnormalized conditional state.
    from itertools import combinations
    m, n, p = 5, 2, .65
    j = np.arange(m)
    v = (j+1j*j[::-1])/np.linalg.norm(j+1j*j[::-1])
    rho = np.outer(v, v.conj())
    rotations = [np.roll(np.diag(np.exp(2j*np.pi*b*j/m)), a, axis=0)
                 for a in range(m) for b in range(m)]
    response = [np.diag([p if i in group else 0 for i in j])
                for group in combinations(range(m), n)]
    same(np.mean(response, axis=0), np.eye(m)*n*p/m)
    for t in range(1, 10):
        averaged = np.mean([U@rho@U.conj().T for U in rotations], axis=0)
        same(averaged, rho.trace()*np.eye(m)/m)
        K = rotation(np.roll(np.eye(m), t, axis=0), [p]*n)[:m, :m]
        rho = K@averaged@K.conj().T
        same(rho.trace(), (1-n*p/m)**t)
    print(f"Private rotations, nine contacts, hit probability {1-rho.trace().real:.9f}")


def main():
    regimes()
    weak_mix()
    # Exact numbers for the calibrated cyclic and aligned examples.
    M, T, p = 5, 7, F(2, 5)
    q_reset = 1-(1-p/M)**T
    print("Seven independent uniform re-preparations, hit probability", q_reset)
    print("Seven aligned contacts on one uniform start", (1-(1-p)**T)/M)
    active()
    print("All finite checks passed.")


if __name__ == "__main__":
    main()
