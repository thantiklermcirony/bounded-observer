"""Synthetic Fisher information from endpoint labels in three space forms.

Unit-speed geodesics start in uniform tangent directions. The independent
stopping fraction R has R^2 ~ Beta(3/2, 5). Neither launch direction nor
stopping fraction is recorded. The metric is scalar in an orthonormal basis.
The derivative check holds the physical endpoint fixed, varying the source.
"""
import csv
import numpy as np


KERNEL_POWER = 4
LEADING = 44.0 / 3.0


def sn(r, K):
    if K == 0:
        return r
    u = np.sqrt(abs(K))
    return (np.sin(u*r) if K > 0 else np.sinh(u*r)) / u


def source_distance(r, step, mu, K):
    """Distance from displaced source to fixed endpoint, cosine law.

    mu is the cosine at the original source between its displacement
    axis and the original launch direction. Half angles avoid subtracting
    two numbers near 1 when both distances are tiny.
    """
    z = np.sqrt(sn((r-step)/2, K)**2 + (1-mu)*sn(r, K)*sn(step, K)/2)
    if K == 0:
        return 2*z
    u = np.sqrt(abs(K))
    return 2*(np.arcsin(u*z) if K > 0 else np.arcsinh(u*z))/u


def log_density(r, t, K):
    # Relative to the fixed volume measure. Omit terms independent of source.
    assert np.all((0 < r) & (r < t))
    return KERNEL_POWER*np.log1p(-(r/t)**2) - 2*np.log(sn(r, K)/r)


def correction(r, K):
    """B = 2*(cot_K(r) - 1/r), evaluated stably at short distance."""
    if K == 0:
        return np.zeros_like(r)
    u = np.sqrt(abs(K))
    cot = u/(np.tan(u*r) if K > 0 else np.tanh(u*r))
    z = K*r*r
    small = -2*K*r*(1/3 + z/45 + 2*z**2/945 + z**3/4725)
    return np.where(abs(z) < 1.e-3, small, 2*(cot-1/r))


def fixed_endpoint_error(t, K):
    ratios = np.array([.07, .31, .5, .8, .92])[:, None]
    mu = np.array([-1., -.67, 0., .3, .88, 1.])[None, :]
    r = t*ratios
    def value(step):
        return log_density(source_distance(r, step, mu, K), t, K)
    h = t*1.e-4
    derivative = (value(-2*h)-8*value(-h)+8*value(h)-value(2*h))/(12*h)
    score = mu*(2*KERNEL_POWER*ratios/(t*(1-ratios**2))+correction(r, K))
    # Scale by t to compare finite differences at different probe durations.
    return np.max(abs(t*(derivative-score)))


def radial_rule(order):
    nodes, weights = np.polynomial.legendre.leggauss(order)
    R = (1+nodes)/2
    w = weights/2*R**2*(1-R**2)**KERNEL_POWER*(3465/128)
    assert abs(sum(w)-1.) < 1.e-13
    return R, w


def information(t, K, rule):
    assert t > 0 and (K <= 0 or t*np.sqrt(K) < np.pi)
    R, w = rule
    s0 = 2*KERNEL_POWER*R/(t*(1-R**2))
    B = correction(t*R, K)
    # Uniform directions make E[n_i n_j] = identity/3.
    full = w @ ((s0+B)**2) / 3
    # Separate the curvature contribution before summing, for a numerical
    # reference only. It requires the Jacobian model and is not measured.
    delta = w @ (2*s0*B+B**2) / 3
    return full, delta


def run():
    fine, coarse = radial_rule(96), radial_rule(48)
    data = []
    for K in (0., 1., -1.25):
        for t in [1.25]+[2.**(-i) for i in range(21)]:
            first, intercept = information(t, K, fine)
            second, second_intercept = information(2*t, K, fine)
            near, near_intercept = information(t, K, coarse)
            far, far_intercept = information(2*t, K, coarse)
            # Two full endpoint information measurements. The true local
            # metric coefficient is one in this orthonormal synthetic test.
            metric = t*t*(first-second)/11
            inferred = (first-4*second)/(4*metric)
            score_err = max(fixed_endpoint_error(t, K), fixed_endpoint_error(2*t, K))
            err = max(abs(x+4*K/3) for x in
                      (intercept, second_intercept, near_intercept, far_intercept))
            rel = max(abs(first/near-1), abs(second/far-1),
                      abs(first/(LEADING/t**2-4*K/3)-1),
                      abs(second/(LEADING/(2*t)**2-4*K/3)-1))
            assert score_err < 5.e-8 and rel < 1.e-12
            assert err < 1.e-11 and abs(metric-1) < 1.e-12
            assert abs(inferred-K) < 2.e-13/(t*t)
            data.append(dict(curvature=K, t=t, I_t=first, I_2t=second,
                             inferred_metric=metric, inferred_K=inferred,
                             K_error=abs(inferred-K), intercept=intercept,
                             intercept_error_max=err, information_rel_error_max=rel,
                             scaled_score_error_max=score_err))
    with open("endpoints.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, list(data[0]))
        writer.writeheader()
        writer.writerows(data)
    for key in ("scaled_score_error_max", "intercept_error_max", "information_rel_error_max"):
        print(key, "%.6g" % max(r[key] for r in data))
    for floor in (1/16, 1/256, 1/4096, 2.**-20):
        worst = max(r["K_error"] for r in data if r["t"] >= floor)
        print("t >= %.8g  worst two-duration absolute K error %.6g" % (floor, worst))
    print("PASS  66 space-form cases. Both durations and 30 fixed-endpoint derivatives per duration.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
