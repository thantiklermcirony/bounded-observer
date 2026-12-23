"""Finite numerical checks of the material principal symbol in Stability.md.

Run with Python 3 and NumPy. All stresses are in units of the local W_0.
The line load and coupling matrices probe the algebra independently.
They do not reconstruct the coefficients of a particular spacetime history.
"""

import numpy as np


SEED = 51003
COUNT = 256
TOL = 1e-10
TRACE = np.eye(3).ravel()


def matrix(n, W, bulk, mu, D):
    # Row-major vectorization gives L vec(Z) = Z n.
    L = np.kron(np.eye(3), n.reshape(1, 3))
    A = mu * np.eye(9) + (bulk + mu / 3) * np.outer(TRACE, TRACE)
    M = np.zeros((12 + D.shape[1],) * 2)
    M[:3, 3:12] = L @ A / W
    M[:3, 12:] = L @ D / W
    M[3:12, :3] = L.T
    return M, A


def run(clock, directions, rng):
    # r contains 9 momenta per line type, total stored energy and two clock variables.
    m = (27 if clock == "gated" else 9) + 3
    worst = np.zeros(5)
    least = np.inf
    max_speeds = np.zeros(2)
    for i, n in enumerate(directions):
        z = 1.0 if i == 0 else rng.uniform(1 / 8, 1)
        lines = 0.0 if i == 0 else rng.uniform(0, 0.5)
        # rho_chi / W_0 at C = 1 in the continuous model.
        chi = z ** (1 / 3) / (24 * (1 + z)) if clock == "continuous" else 0.0
        W = 1 + lines + 4 * chi / 3
        bulk = z / (1 + z) + 4 * chi / 9
        mu = 1 / 5
        D = rng.standard_normal((9, m)) / np.sqrt(m)
        M, A = matrix(n, W, bulk, mu, D)

        # Expand W |v|^2 + (AZ+Dr)^T A^-1 (AZ+Dr) + |r|^2.
        S = np.eye(12 + m)
        S[:3, :3] *= W
        S[3:12, 3:12] = A
        S[3:12, 12:] = D
        S[12:, 3:12] = D.T
        S[12:, 12:] += D.T @ np.linalg.solve(A, D)
        SM = S @ M
        least = min(least, np.linalg.eigvalsh(S)[0])
        # S = R^T R. Transform before eigvalsh and check symmetry first.
        R = np.linalg.cholesky(S).T
        H = np.linalg.solve(R.T, (R @ M).T).T
        skew = [np.max(np.abs(X - X.T)) for X in (S, SM, H)]
        if max(skew) > TOL:
            raise ArithmeticError("Symmetry check failed")
        cT = np.sqrt(mu / W)
        cL = np.sqrt((bulk + 4 * mu / 3) / W)
        expected = np.r_[-cL, -cT, -cT, np.zeros(6 + m), cT, cT, cL]
        speeds = np.linalg.eigvalsh((H + H.T) / 2)
        error = np.max(np.abs(speeds - expected))
        max_speeds = np.maximum(max_speeds, [speeds[-2] ** 2, speeds[-1] ** 2])

        # A transverse unit velocity maps to vec(v tensor n) with unit norm.
        # For mu = 0 its trace vanishes, so the next application gives zero.
        # This Jordan chain concerns the full displacement-gradient variables.
        fluid, _ = matrix(n, W, bulk, 0.0, D)
        v = np.cross(n, np.eye(3)[np.argmin(np.abs(n))])
        x = np.zeros(12 + m)
        x[:3] = v / np.linalg.norm(v)
        y = fluid @ x
        chain = max(abs(np.linalg.norm(y) - 1), np.linalg.norm(fluid @ y))
        worst = np.maximum(worst, [*skew, error, chain])

    if not (least > 0 and np.all(worst < TOL)
            and np.all(max_speeds <= np.array([1 / 5, 23 / 30]) + TOL)):
        raise ArithmeticError("Energy, characteristic speed or Jordan chain check failed")
    print(f"{clock}, r dimension {m}, minimum sampled eigenvalue of S = {least:.7g}")
    print("  maximum absolute skew entries of S, SM, R M R^-1 =",
          " ".join(f"{x:.3e}" for x in worst[:3]))
    print(f"  maximum absolute characteristic speed error = {worst[3]:.3e}")
    print(f"  maximum sampled c_T^2 = {max_speeds[0]:.9f}, c_L^2 = {max_speeds[1]:.9f}")
    print(f"  mu=0 maximum of abs(||Mx||-1) and ||M^2 x|| = {worst[4]:.3e}")


if __name__ == "__main__":
    rng = np.random.default_rng(SEED)
    directions = rng.standard_normal((COUNT, 3))
    directions /= np.linalg.norm(directions, axis=1)[:, None]
    print(f"Material principal symbol, seed {SEED}, {COUNT} unit directions per clock")
    print("Sampled line loads and arbitrary dense coupling matrices in W_0 units")
    for clock in ("gated", "continuous"):
        run(clock, directions, rng)
    print(f"PASS at absolute tolerance {TOL:g}.")
    print("Finite matrix checks only. The Jordan chain gives no growth rate for the full equations.")
