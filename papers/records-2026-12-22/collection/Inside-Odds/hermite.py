"""Numerical challenges to the centered clock moment inequality.

Run with Python, NumPy and SciPy. The dual interpolation and primal LP
are independent calculations. Sampling cannot prove a global inequality.
"""

import numpy as np
from scipy.optimize import linprog


def target(k, s):
    return np.sinh(np.pi * s) / (k * np.sinh(np.pi * s / k))


def challenge_interpolant(k, s):
    """Solve for all 2k coefficients, including the constant and slope."""
    nodes = np.pi * (2 * np.arange(k) + 1 - k) / k
    freq = np.arange(1, k)
    a = target(k, s)

    def basis(x, derivative=0):
        x = np.atleast_1d(x)
        phase = np.outer(x, freq) + derivative * np.pi / 2
        scale = freq ** derivative
        constant = np.full_like(x, float(derivative == 0))
        linear = x if derivative == 0 else np.full_like(x, float(derivative == 1))
        return np.column_stack((constant, linear, scale * np.cos(phase),
                                scale * np.sin(phase)))

    matrix = np.vstack((basis(nodes), basis(nodes, 1)))
    values = np.exp(-s * nodes)
    coeff = np.linalg.solve(matrix, np.r_[values, -s * values])
    assert np.max(np.abs(coeff[:2] / a - [1, -s])) < 2e-12

    def residual(x, derivative=0):
        exact = (-s) ** derivative * np.exp(-s * x)
        return (exact - basis(x, derivative) @ coeff) / a

    assert np.max(np.abs(residual(nodes))) < 2e-12
    assert np.max(np.abs(residual(nodes, 1))) < 2e-12
    assert np.all(residual(nodes, 2) > 0)
    offsets = np.array([1e-4, 1e-3, 1e-2]) * np.pi / k
    near = nodes[:, None] + np.r_[-offsets, offsets]
    assert np.all(residual(near.ravel()) > 0)

    # Test the proposed minimizing period and four neighboring periods.
    z = np.pi * s / k
    c = -np.pi + np.log(np.sinh(z) / z) / s
    x = c + np.linspace(0, 2 * np.pi, 16385)
    g = residual(x)
    assert abs(g[0] - g[-1]) < 2e-12
    assert np.min(g) >= -2e-12
    for shift in (-2, -1, 1, 2):
        assert np.min(residual(x + shift * 2 * np.pi) - g) >= -2e-11


def solve_grid(s, last_frequency):
    """Minimize E exp(-s X) with E X = 0 and circular moments zero.

    The same irregular grid is used for every case. Neither the expected
    minimizers nor the interpolating coefficients enter this calculation.
    """
    n = 4096
    i = np.arange(n)
    x = -8 + (16 / n) * (i + 0.5 + 0.34 * np.sin(i * np.sqrt(2.0)))
    phase = np.outer(np.arange(1, last_frequency + 1), x)
    rows = np.vstack((np.ones(n), x, np.cos(phase), np.sin(phase)))
    rhs = np.zeros(len(rows))
    rhs[0] = 1
    costs = np.exp(-s * x)
    optimum = linprog(costs, A_eq=rows, b_eq=rhs, bounds=(0, None),
                      method="highs", options={"primal_feasibility_tolerance": 1e-9,
                                               "dual_feasibility_tolerance": 1e-9})
    assert optimum.success, optimum.message
    weights = optimum.x
    assert np.min(weights) >= -1e-9
    assert np.max(np.abs(rows @ weights - rhs)) < 2e-8
    return costs @ weights


def main():
    print("Centered moment test, s = 1/t. All costs are E exp(-s X).")
    print(" K     t       bound     grid LP   excess ppm")
    for k, t in [(2, 0.60), (3, 1.00), (4, 2.50), (5, 1.00),
                 (8, 0.80), (12, 1.50), (16, 4.00)]:
        s = 1 / t
        challenge_interpolant(k, s)
        a = target(k, s)
        cost = solve_grid(s, k - 1)
        excess = 1e6 * (cost / a - 1)
        assert -0.01 <= excess < 100
        print(f"{k:2d}  {t:4.2f}  {a:10.6f}  {cost:10.6f}  {excess:11.2f}")
    print("PASS: coefficients, node values/slopes, positive curvature,")
    print("near-node probes, central period and four exterior periods.")
    relaxed = solve_grid(1, 3)
    assert abs(relaxed / target(4, 1) - 1) < 1e-4
    assert relaxed < 0.98 * target(5, 1)
    print(f"Control K=5, t=1, drop moment 4: {relaxed:.6f} < {target(5, 1):.6f}")
    print("Finite numerical checks only. The grid restricts the distributions.")


if __name__ == "__main__":
    main()
