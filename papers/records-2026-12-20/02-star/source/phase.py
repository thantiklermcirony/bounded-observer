"""Run with Python and NumPy. Conditional diagonal dynamics, hbar = 1.

M is postulated as a coherent branch energy. A classical equilibrium equation
alone does not imply that phase rule or prevent which-branch decoherence.
"""
import numpy as np


# Five interior vertices, with unequal couplings to a boundary fixed at 1.
ground = np.array([1., 0., 2., 0., 3.])
L = np.diag(ground)
for u, v, weight in [(0, 1, 2), (1, 2, 1), (2, 3, 3), (3, 4, 1), (1, 3, 2)]:
    d = np.eye(5)[u] - np.eye(5)[v]
    L += weight * np.outer(d, d)
G = np.linalg.inv(L)
kappa = 0.4
i, j = 0, 4


def solve(m):
    # Newton in the original grounded equation. G is used only for checks.
    psi = np.ones(5)
    for _ in range(30):
        residual = L @ (psi - 1) - kappa * m / psi
        if np.max(abs(residual)) < 5e-15:
            break
        psi -= np.linalg.solve(L + np.diag(kappa*m/psi**2), residual)
        if np.any(psi <= 0):
            raise ArithmeticError("Nonpositive field")
    else:
        raise ArithmeticError("No convergence")
    a = m / psi
    np.testing.assert_allclose(psi, 1 + kappa * G @ a, atol=2e-14, rtol=0)
    np.testing.assert_allclose(a.sum(), ground @ (psi-1)/kappa, atol=2e-14, rtol=0)
    return a


def concurrence(energies, t):
    # Start from |+>|+>. Singular values are the two Schmidt coefficients.
    state = np.exp(-1j*t*energies)/2
    return 2*np.prod(np.linalg.svd(state, compute_uv=False))


def main():
    print(f"Grounded graph: G[{i},{j}] = {G[i,j]:.12g}, kappa = {kappa}")
    print("scale      Delta             weak Delta        ratio")
    for s in (1., .1, .01, .001, .0001, .00001):
        left, right = s*np.eye(5)[i], 1.5*s*np.eye(5)[j]
        m = np.array([[x*left + y*right for y in (0, 1)] for x in (0, 1)])
        charges = np.array([[solve(row) for row in block] for block in m])
        M = charges.sum(axis=2)
        delta = M[1,1] - M[1,0] - M[0,1] + M[0,0]
        weak = -2*kappa*G[i,j]*left[i]*right[j]
        a, b = charges[1,1], charges[1,0] + charges[0,1]
        exact = -kappa*G[i,j]*a[i]*a[j]*sum(
            1/(1 + kappa*G[r,r]*(a[r]+b[r])) for r in (i,j))
        np.testing.assert_allclose(delta, exact, rtol=2e-9, atol=0)
        print(f"{s:7g}  {delta: .10e}  {weak: .10e}  {delta/weak:.9f}")
        if not weak < delta < 0:
            raise AssertionError("Mixed-energy sign or bound failed")
        if s == 1:
            # A common field sourced by equal occupation probabilities.
            # Any fixed additive one-site phases would give the same zero.
            psi_bar = 1 + kappa*G @ solve((left+right)/2)
            mean_M = (m/psi_bar).sum(axis=2)
            t_star = np.pi/abs(delta)
            for t in np.linspace(0, 2*t_star, 33):
                np.testing.assert_allclose(concurrence(M, t), abs(np.sin(delta*t/2)), atol=2e-12, rtol=0)
                np.testing.assert_allclose(concurrence(mean_M, t), 0, atol=2e-12, rtol=0)
            print(f"At t = {t_star:.9f}: coherent C = {concurrence(M,t_star):.12f}, "
                  f"common-field C = {concurrence(mean_M,t_star):.3g}")
    np.testing.assert_allclose(delta/weak, 1, rtol=2e-5, atol=0)
    print("PASS  Six scales, exact mixed-energy identity, boundary flux, 33 gate times.")


if __name__ == "__main__":
    main()
