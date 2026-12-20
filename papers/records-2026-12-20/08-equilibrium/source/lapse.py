"""Synthetic joint Fisher inversion with unknown static lapse.

The retained label is the Cartesian endpoint. The source and log of its
own clock duration are controls. In each world the optical form h is
constant. A ray travels for a random fraction R of the available optical
time tau/N(x), where R^2 ~ Beta(3/2, 5) and direction is uniform in h.
The inverse uses only joint Fisher matrices and the home duration tau.
Run alongside endpoints.py with Python and NumPy to write lapse.csv.
"""
import csv
import numpy as np
from endpoints import radial_rule


SITES = np.array([[0., 0., 0.], [.22, -.18, .14]])
H0 = np.array([[1.45, .25, -.16], [.25, .95, .18], [-.16, .18, 1.20]])
V = np.array([1., -.5, .6])
K = np.array([.11, -.08, .07])  # d log N


def log_density(y, controls, h):
    """Relative to fixed chart volume dy, ignoring control-independent constants."""
    x, s = controls[:3], controls[3]
    log_t = s - x @ K
    r2 = np.einsum("ni,ij,nj->n", y-x, h, y-x)*np.exp(-2*log_t)
    assert np.all(r2 < 1)  # All difference stencils stay inside the support.
    return -3*log_t + 4*np.log1p(-r2)


def joint(x, tau, h, order, step):
    """Integrate score products at the nominal controls by deterministic quadrature."""
    controls = np.r_[x, np.log(tau)]
    t = tau*np.exp(-x @ K)
    R, w = radial_rule(order)
    # The exact scores are affine in direction at each radius. The six
    # signed axes integrate their products through second angular order.
    axes = np.vstack([np.eye(3), -np.eye(3)])
    dirs = np.linalg.solve(np.linalg.cholesky(h).T, axes.T).T
    y = x + t*(R[:, None, None]*dirs).reshape(-1, 3)
    weights = np.repeat(w/6, 6)
    columns = []
    for axis, delta in zip(np.eye(4), step*np.array([t, t, t, 1.])):
        def value(m):
            # The endpoint stays fixed while changing the control.
            return log_density(y, controls + m*delta*axis, h)
        columns.append((value(-2)-8*value(-1)+8*value(1)-value(2))/(12*delta))
    score = np.column_stack(columns)
    assert max(abs(weights @ score)) < 2e-8
    return score.T @ (weights[:, None]*score)


def invert(J, J2, tau):
    """Extract the signed gradient, two metric estimates and the intercept."""
    A, b, c = J[:3, :3], J[:3, 3], J[3, 3]
    B = J2[:3, :3]
    assert c > 0
    gradient = -b/c
    schur = 3*tau**2/44*(A - np.outer(b, b)/c)
    difference = tau**2/11*(A - B)
    intercept = (4*B - A)/3
    return gradient, schur, difference, intercept


def relative(M, reference):
    return np.linalg.norm(M-reference)/np.linalg.norm(reference)


def run():
    rows = []
    for site, x in enumerate(SITES):
        N = np.exp(x @ K)
        clock = N**2*H0
        for world, h in (("clear", H0), ("medium", H0+.35*np.outer(V, V))):
            target = N**2*h
            for tau in (.25, .5, 1.):
                J, J2 = [joint(x, u, h, 48, 1e-5) for u in (tau, 2*tau)]
                other = joint(x, tau, h, 24, 2e-5)
                grad, g, g2, intercept = invert(J, J2, tau)
                # Constant log-gradient permits this extrapolation between sites.
                displacement = SITES[1]-SITES[0]
                ratio = np.exp(grad @ displacement)
                row = dict(site=site, world=world, tau=tau, I_ss=J[3, 3],
                           k1=grad[0], k2=grad[1], k3=grad[2], lapse_ratio=ratio,
                           ss_error=abs(J[3, 3]-11), k_error=max(abs(grad-K)),
                           ratio_error=abs(ratio-np.exp(K @ displacement)),
                           shift_error=np.max(abs(intercept-11*np.outer(K, K))),
                           schur_relative=relative(g, target),
                           difference_relative=relative(g2, target),
                           clock_relative=relative(g, clock),
                           refinement_relative=relative(other, J))
                for i in range(3):
                    row[f"I_{i+1}s"] = J[i, 3]
                    for j in range(i, 3):
                        row[f"g_{i+1}{j+1}"] = g[i, j]
                        row[f"shift_{i+1}{j+1}"] = intercept[i, j]
                mismatch = row["clock_relative"]
                assert mismatch < 1e-8 if world == "clear" else .26 < mismatch < .261
                rows.append(row)
    for key in ("ss_error", "k_error", "ratio_error", "shift_error",
                "schur_relative", "difference_relative", "refinement_relative"):
        worst = max(r[key] for r in rows)
        print(key, "%.6g" % worst)
        assert worst < 1e-8
    with open("lapse.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print("PASS", len(rows), "synthetic cases. Lapse ratio %.12g, medium clock error %.9g"
          % (rows[0]["lapse_ratio"], rows[-1]["clock_relative"]))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
