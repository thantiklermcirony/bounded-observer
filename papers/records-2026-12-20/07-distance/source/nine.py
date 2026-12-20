"""Nine affinity contrasts recover three sectional corrections at a point.

Use simultaneous reversal of each comparison as a second nine-reading
experiment to cancel the odd bias. Only the affinity losses enter recover().
The independent targets use conditional derivatives at the origin. All
examples have zero first conditional derivative and orthonormal visible axes.
"""
import csv
from itertools import combinations
from math import log2, sqrt

import numpy as np
from twins import design, distribution


axes = np.eye(3)
planes = list(combinations(range(3), 2))


def nonproduct(rng, count):
    """Conditional softmax with label-specific baseline, quadratic and cubic terms."""
    bias = rng.normal(size=(8, count))
    b = rng.normal(size=(8, count, 3, 3))
    b = (b + b.swapaxes(-1, -2)) / 2
    cubic = rng.normal(size=(8, count, 3))

    def conditional(x):
        logits = bias + np.einsum('ohij,i,j->oh', b, x, x)/2 + cubic @ (x**3)/6
        q = np.exp(logits - logits.max(axis=1, keepdims=True))
        return q/q.sum(axis=1, keepdims=True)

    def amplitude(x):
        return distribution(x, "visible")[:, None] * np.sqrt(conditional(x))

    q = conditional(np.zeros(3))
    # Different hidden laws at different visible labels rule out independence.
    assert np.linalg.norm(q - q.mean(axis=0)) > .01
    # At zero, Hess q_oh = q_oh * (b_oh - mean_over_h b_oh).
    hess = b - np.einsum("oh,ohij->oij", q, b)[:, None]
    truth = np.array([np.sum(q * (hess[:, :, i, i] * hess[:, :, j, j]
                     - hess[:, :, i, j]**2))/8 for i, j in planes])
    assert np.ptp(truth) > 1.e-4
    return amplitude, truth


def cases():
    for world, section in (("plus", 1.), ("minus", -1.25)):
        yield world, lambda x, w=world: distribution(x, w).reshape(8, 8), np.full(3, section)
    rng = np.random.default_rng(9137)
    for i in range(24):
        yield f"mixed_{i:02}", *nonproduct(rng, 3+i % 7)


def contrasts(amplitude, t):
    """D_t = 4*(B_visible - B_full)/t^4. Derive both from probability tables."""
    cache = {}

    def observed(u):
        key = tuple(u)
        if key not in cache:
            full = amplitude(t*u)
            assert np.min(full) > 0 and abs(np.sum(full**2) - 1) < 2.e-14
            cache[key] = np.sqrt(np.sum(full**2, axis=1)), full
        return cache[key]

    def d(u, v):
        p, x = observed(u)
        q, y = observed(v)
        # Direct difference of the two affinities. No analytic derivatives.
        return 4*(p @ q - np.sum(x*y))/t**4
    return d


def nine(d, inner=0.):
    # Each tuple below contains 3 contrasts. With inner=1/2 the centre
    # is never prepared. The factor follows from H[su,su]=s^2 H[u,u].
    radial = [d(u, inner*u)/(1-inner**2)**2 for u in axes]
    side = [d(axes[i], axes[j]) for i, j in planes]
    turn = [d((axes[i]+axes[j])/sqrt(2), (axes[i]-axes[j])/sqrt(2)) for i, j in planes]
    return radial, side, turn


def recover(radial, side, turn):
    out = np.array([4*(radial[i]+radial[j]-s)-2*r
                    for (i, j), s, r in zip(planes, side, turn)])
    assert abs(sum(out)-(8*sum(radial)-4*sum(side)-2*sum(turn))) < 1.e-11
    return out


def design_trace(d):
    # Independent 14-direction estimate of half the scalar curvature jump.
    points = list(design())
    a = sum(w*d(u, np.zeros(3)) for u, w in points)
    b = sum(w*z*d(u, v) for u, w in points for v, z in points)
    return 24*a - 27*b


def run():
    rows = []
    peak = []
    for t in [2.**(-k) for k in range(2, 7)]:
        errors = []
        for name, amplitude, target in cases():
            forward = contrasts(amplitude, t)
            reverse = contrasts(amplitude, -t)
            one = recover(*nine(forward))
            avg = (one + recover(*nine(reverse)))/2
            shell = (recover(*nine(forward, .5))+recover(*nine(reverse, .5)))/2
            design_value = design_trace(forward)
            err = [max(abs(one-target)), max(abs(avg-target)), max(abs(shell-target)),
                   abs(sum(avg)-sum(target)), abs(design_value-sum(target))]
            errors.append(err)
            rows.append([name, t, *target, *one, *avg, *shell, sum(target), sum(avg),
                         design_value, *err])
        peak.append(np.max(errors, axis=0))
        print(f"step {t:g}  max errors (one, reversed mean, two shells, trace, design)",
              *(f"{v:.7g}" for v in peak[-1]))
    rates = [log2(a/b) for a, b in zip(*peak[-2:])]
    print("Last-halving rates", *(f"{v:.4f}" for v in rates))
    assert .85 < rates[0] < 1.15 and all(1.85 < v < 2.15 for v in rates[1:])
    assert max(peak[-1][1:]) < .005
    assert len(rows) == 130
    labels = [kind+pair for kind in ("truth", "forward", "mean", "shells")
              for pair in ("_12", "_13", "_23")]
    with open("nine.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["world", "step", *labels, "truth_J", "mean_J", "design_J",
                         "forward_max_error", "mean_max_error", "shells_max_error",
                         "mean_J_error", "design_J_error"])
        writer.writerows(rows)
    print("PASS  Both twins and 24 nonproduct families, 5 resolutions, 3 sectional corrections.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
