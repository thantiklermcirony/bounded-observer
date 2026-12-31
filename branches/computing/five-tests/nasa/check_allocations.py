"""Property checks on valid positive costs and positive-semidefinite covariances."""

import numpy as np
from mxmc import Optimizer


def check(seed=20261231):
    rng = np.random.default_rng(seed)
    tested, preserved = 0, 0
    for levels in range(1, 9):
        # Choose differences as independent random variables, then form
        # the corresponding coupled models via cumulative sums.
        factor = np.triu(np.ones((levels, levels)))
        for outputs in (1, 3):
            for _ in range(40):
                costs = np.sort(rng.choice(100, levels, replace=False) + 1)[::-1]
                row_costs = costs + np.r_[costs[1:], 0]
                order = np.r_[0, rng.permutation(np.arange(1, levels))]
                variances = np.exp2(rng.integers(-12, 8, (levels, outputs)))
                variances[rng.random((levels, outputs)) < 0.15] = 0
                covariance = np.stack(
                    [(factor * col) @ factor.T for col in variances.T], axis=2)
                opt = Optimizer(costs[order], covariance[order][:, order])
                for budget in (sum(row_costs), sum(row_costs) + 37, 200000):
                    result = opt.optimize("mlmc", budget)
                    n = result.allocation.compressed_allocation[:, 0]
                    assert n.min() >= 1
                    assert n @ row_costs == result.cost <= budget
                    expected = np.sum(variances / n[:, None], axis=0)
                    np.testing.assert_allclose(result.variance, expected)
                    tested += 1
                    # The lower bound should not perturb feasible legacy
                    # allocations, even for non-monotone input model order.
                    v = variances.max(axis=1)[order]
                    c = row_costs[order]
                    if np.all(v > 0):
                        scale = budget / sum(np.sqrt(v * c))
                        legacy = (scale * np.sqrt(v / c)).astype(int)
                        if min(legacy) > 0:
                            np.testing.assert_array_equal(legacy, n[order])
                            preserved += 1
    print("cost, minimum and variance checks", tested)
    print("already feasible legacy allocations unchanged", preserved)


if __name__ == "__main__":
    check()
