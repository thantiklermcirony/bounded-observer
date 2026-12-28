"""Finite passive reserve. Python -B and NumPy, deterministic, no input files."""

import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
from itertools import combinations
import numpy as np


def check(a, b, tol=3e-11):
    np.testing.assert_allclose(a, b, atol=tol, rtol=0)


def annihilator(j):
    a = np.zeros((8, 8))
    for word in range(8):
        mask = 1 << j
        if word & mask:
            a[word ^ mask, word] = (-1)**((word & (mask-1)).bit_count())
    return a


fermions = [np.kron(np.eye(2), annihilator(i)) for i in range(3)]
occupation = [c.T@c for c in fermions]
spin = np.diag(np.repeat([0., 1.], 8))
number = sum(occupation)+spin


def fock(h, rate):
    """Fermion half-sums plus a two-level positive half-sum companion."""
    out = sum(h[i, j]*(a.T@b) for i, a in enumerate(fermions)
              for j, b in enumerate(fermions))
    check(np.trace(h), 2*rate)
    shifted = out-.5*np.trace(h)*np.eye(16)+2*rate*(spin+.5*np.eye(16))
    check(shifted, out+2*rate*spin)
    return shifted


def lift(rotation):
    """Number-conserving exterior powers in the original occupation basis."""
    u = np.zeros((8, 8))
    u[0, 0] = 1.
    for n in (1, 2, 3):
        tags = list(combinations(range(3), n))
        for row in tags:
            i = sum(1 << j for j in row)
            for col in tags:
                j = sum(1 << k for k in col)
                u[i, j] = np.linalg.det(rotation[np.ix_(row, col)])
    return np.kron(np.eye(2), u)


def cell(n, np1, q, qp, beta, kappa):
    rate = .5*(n+np1)
    m = kappa*(np1-n)*(qp-q)/4
    x = np.sqrt(2)*rate*(q+qp)/2
    y = beta*rate*(qp-q)/2
    h = np.array([[-rate+m, x, y], [x, rate-m, 0.], [y, 0., 2*rate]])
    return h, rate


def homogeneous(n, q):
    return -n*np.sqrt(1+2*q*q)


def block_test():
    print("A three-orbital fermion block with one two-level companion. Dimension 16.")
    print("sample         port rank    ground      number    reserve     switch cost")
    e = np.eye(3)[0]
    start = np.eye(16)[1]
    for label, n, m, q, s, b in [
        ("flat", 1., 1., 0., 0., np.sqrt(6)),
        ("uniform", .94, .94, .12, .12, np.sqrt(6)),
        ("pattern off", 1.1, .92, .12, -.04, 0.),
        ("pattern on", 1.1, .92, .12, -.04, np.sqrt(6))]:
        h, rate = cell(n, m, q, s, b, 2.)
        vals, modes = np.linalg.eigh(h)
        full = fock(h, rate)
        check(number@full, full@number)
        costs, vec = np.linalg.eigh(full)
        check(costs[0], vals[0])
        assert costs[1] > costs[0] and vals[0] < 0 < vals[1]
        u = lift(modes)
        check(u.T@u, np.eye(16))
        check(u@number, number@u)
        ground = u@start
        check(abs(ground@vec[:, 0]), 1.)
        check(full@ground, costs[0]*ground)
        nr = ground@occupation[2]@ground
        check(nr, (ground@occupation[0]@ground)*(h[0, 2]/(2*rate-costs[0]))**2)
        cyclic = np.column_stack((e, h@e, h@h@e))
        rank = np.linalg.matrix_rank(cyclic, tol=1e-10)
        check(np.linalg.det(cyclic), h[0, 1]*h[0, 2]*(h[2, 2]-h[1, 1]))
        # Return samples at n=0,...,4 determine the three-column Gram matrix.
        times = np.arange(5)*.3
        returns = np.exp(-1j*times[:, None]*vals)@(modes[0]**2)
        gram = np.array([[returns[j-i] if j >= i else returns[i-j].conjugate()
                          for j in range(3)] for i in range(3)])
        assert np.linalg.matrix_rank(gram, tol=1e-10) == rank
        excess = start@full@start-costs[0]
        assert excess >= -1e-12
        if q == s and n == m:
            check(costs[0], homogeneous(n, q))
            check(nr, 0.)
        print(f"{label:13s}    {rank}      {costs[0]:.7f}    {ground@number@ground:.3f}"
              f"     {nr:.7f}   {excess:.7f}")
    for q in (-.21, 0., .3):
        for n in (.7, 1., 1.1):
            for b, kappa in [(0., -2.), (np.sqrt(6), 2.)]:
                h, rate = cell(n, n, q, q, b, kappa)
                check(np.linalg.eigvalsh(fock(h, rate))[0], homogeneous(n, q))


def response(L, p, q, beta, kappa):
    f = np.sqrt(2)*np.cos(2*np.pi*np.arange(L)/L)
    g = np.sin(np.pi/L)**2
    def evaluate(t):
        n, strain = 1+t*p*f, t*q*f
        # Transverse bonds are locally uniform, so cancel from the energy.
        h = np.array([cell(n[i-1], n[i], strain[i-1], strain[i],
                           beta, kappa)[0] for i in range(L)])
        vals, vecs = np.linalg.eigh(h)
        assert np.all(vals[:, 0] < 0) and np.all(vals[:, 1] > 0)
        return np.array([np.mean(vals[:, 0]-homogeneous(n, strain)),
                         np.mean(vecs[:, 2, 0]**2)])
    def fit(t):
        return (evaluate(t)+evaluate(-t))/(2*t*t*g)
    second = (4*fit(1/512)-fit(1/256))/3
    check(second, [kappa*p*q+(1-beta**2/3)*q*q, beta**2*q*q/9], 3e-7)
    return second


if __name__ == "__main__":
    block_test()
    print()
    print("Second coefficients divided by g. Fixed local uniform subtraction.")
    print(" L   beta^2  kappa      Q^2          P Q          P^2        reserve at Q=1")
    for L in (7, 16, 64):
        for b2, kappa in ((0, 0), (6, 0), (0, -2), (6, 2)):
            def run(p, q):
                return response(L, p, q, np.sqrt(b2), kappa)
            qq, nr = run(0, 1)
            pp, _ = run(1, 0)
            pq = run(1, 1)[0]-qq-pp
            run(-.75, .4)
            print(f"{L:2d}     {b2}     {kappa:2d}     {qq:z10.6f}   {pq:z10.6f}   "
                  f"{pp:z10.6f}      {nr:.6f}")
    print()
    print("Two-level example. Exact slope at the origin is zero at every positive gap.")
    print("epsilon      one-sided secant at bend 0.01")
    for eps in (1., .01, 1e-4, 1e-6):
        h = np.array([[-eps, .01], [.01, eps]])
        slope = (np.linalg.eigvalsh(h)[0]+eps)/.01
        check(slope, -.01/(np.hypot(eps, .01)+eps))
        print(f"{eps:.6f}     {slope:.8f}")
    print("All finite numerical checks passed.")
