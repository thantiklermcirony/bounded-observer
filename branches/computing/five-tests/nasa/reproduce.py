"""Independent public-API check for https://github.com/nasa/MXMCPy/issues/9."""
import warnings

import numpy as np

from mxmc import Estimator, Optimizer


model_costs = np.array([10.0, 2.0, 1.0])
cost_per_level = np.array([12.0, 3.0, 1.0])
means = np.array([100.0, 95.0, 85.0])
# Each independent noise coordinate is shared by this and all finer models.
weights = np.triu(np.ones((3, 3))) * np.array([1.0, 0.01, 1.0])
covariance = weights @ weights.T
optimizer = Optimizer(model_costs, covariance)


def check_one_budget():
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        result = optimizer.optimize("mlmc", 120)
        allocation = result.allocation
        estimator = Estimator(allocation, covariance)
        sample_shape = (allocation.num_total_samples, len(means))
        draw = np.random.default_rng(413).choice([-1.0, 1.0], sample_shape)
        estimates = []
        for sign in (-1, 1):
            inputs = allocation.allocate_samples_to_models(sign * draw)
            outputs = [x @ coeff + center
                       for x, coeff, center in zip(inputs, weights, means)]
            estimates.append(estimator.get_estimate(outputs))
        observed = np.mean(estimates)
        estimated_variance = estimator.approximate_variance
    print("model budget 120, level counts", allocation.compressed_allocation[:, 0].tolist())
    print("actual cost", result.cost, "optimizer variance", result.variance.item())
    print("estimator variance", estimated_variance, "warnings", len(caught))
    print("paired estimate", observed, "exact mean", means[0])
    return (np.isclose(observed, means[0]) and not caught
            and np.isclose(estimated_variance, result.variance.item()))


def sweep():
    gaps = 0
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)
        for target in range(16, 1001):
            result = optimizer.optimize("mlmc", target)
            level_counts = result.allocation.compressed_allocation[:, 0]
            assert level_counts @ cost_per_level == result.cost <= target
            if min(level_counts) < 1:
                gaps += 1
            else:
                variance = np.sum(np.array([1, 0.0001, 1]) / level_counts)
                np.testing.assert_allclose(result.variance, variance)
    print("budgets missing at least one level", gaps, "of 985 (16 through 1000)")
    return gaps == 0


if __name__ == "__main__":
    faithful, complete = check_one_budget(), sweep()
    raise SystemExit(0 if faithful and complete else 1)
