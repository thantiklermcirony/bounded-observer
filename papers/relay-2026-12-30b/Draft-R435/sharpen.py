"""R435 exponential average. Python 3.11 and NumPy. No experimental input."""

import os
from math import exp, expm1, log, log2, pi, sqrt

for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np


def check(x, y):
    np.testing.assert_allclose(x, y, atol=2e-12, rtol=2e-12)


def optimum(L):
    tau = (L - 1) / log(L)
    loss = -expm1(-1 / tau) + exp(-L / tau)
    check(loss, 1 - (1 - 1 / L) * exp(-1 / tau))
    assert loss <= (1 + log(L)) / L
    return tau, loss


def windows():
    alpha = 1 / 16
    print("Window guarantee at a miss ceiling of 1/16")
    print("L          mean wait       weight outside     minimum bits")
    for L in (2, 10, 100, 1000, 65535, 1000000):
        tau, loss = optimum(L)
        for scale in (0.25, 0.5, 0.99, 1.01, 2, 4):
            m = scale * tau
            assert loss <= -expm1(-1/m) + exp(-L/m)
        bits = -log2(alpha + (1-alpha) * loss)
        print(f"{L:<8d} {tau:>14.6f} {loss:>19.10f} {bits:>16.8f}")


def nonuniform():
    # Three Fourier vectors in a four-level space. The last energy is repeated.
    energies = (2 * pi / 3) * np.array([0, 1, 2, 1])
    H = np.diag(energies)
    rows = np.arange(3)
    v = np.zeros((4, 3), dtype=complex)
    v[:3, :] = np.exp(2j * pi * np.outer(rows, rows) / 3) / sqrt(3)
    check(v.conj().T @ v, np.eye(3))
    p = np.array([15/16, 1/16, 0.])
    rho = (v * p) @ v.conj().T
    root = (v * np.sqrt(p)) @ v.conj().T
    P = v[:, :2] @ v[:, :2].conj().T
    check(P @ rho, rho)

    def state(t):
        phases = np.exp(-1j * t * energies)
        return phases[:, None] * rho * phases.conj()[None, :]

    def miss(t):
        return np.trace(P @ state(t)).real

    check(miss(1), 1/16)
    check(miss(-1), 15/16)
    L = 1.25
    alpha = 0.25
    assert (15/16) * (1 + sqrt(3))**2 / 9 > 1 - alpha
    assert max(miss(t) for t in np.linspace(1, L, 501)) <= alpha
    tau, loss = optimum(L)

    X = rho / (1 + 1j * tau * (energies[:, None] - energies[None, :]))
    check(X + 1j * tau * (H @ X - X @ H), rho)
    # Separate quadrature directly on states. Tail trace norm is exp(-40).
    nodes, weights = np.polynomial.legendre.leggauss(16)
    quad = np.zeros_like(X)
    for start in range(40):
        for node, weight in zip(nodes, weights):
            u = start + (1 + node) / 2
            quad += 0.5 * weight * exp(-u) * state(tau * u)
    check(quad, X)

    levels, basis = np.linalg.eigh(X)
    check(np.diag(basis.conj().T @ rho @ basis), levels)
    assert min(levels) >= -2e-12
    active = levels > 1e-12
    R = np.count_nonzero(active)
    assert R == 3
    U, lam = basis[:, active], levels[active]
    Xroot = (U * np.sqrt(lam)) @ U.conj().T
    inverse_root = (U / np.sqrt(lam)) @ U.conj().T
    Y = inverse_root @ root
    check(np.vdot(Y, Y), R)
    z = np.trace(root).real
    survival = np.trace(P @ X).real
    diff = Xroot @ P - (z/R)*Y
    check(np.vdot(diff, diff), survival - z*z/R)
    entropy = -sum(q * log2(q) for q in p if q > 0)
    assert 2**entropy / R <= z*z/R <= survival <= alpha + (1-alpha)*loss
    print("Nonuniform launch with a dark fourth level")
    print(f"miss at +1 and -1                   {miss(1):.8f} {miss(-1):.8f}")
    print(f"rank of exponential average          {R}")
    print(f"entropy and square root floors       {2**entropy/R:.8f} {z*z/R:.8f}")
    print(f"average survival and window ceiling  {survival:.8f} {alpha+(1-alpha)*loss:.8f}")
    print("Resolvent, quadrature, support and squared residual checks passed")


if __name__ == "__main__":
    windows()
    nonuniform()
