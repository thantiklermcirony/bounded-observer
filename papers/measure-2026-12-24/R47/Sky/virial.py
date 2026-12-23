"""Small Fourier test of the time-dependent square root in Model.md.

Use a modest Gaussian in momentum, not the packet or scales of Bound.md.
Checks on finite matrices and convergence under refinement are diagnostics.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from numpy.linalg import eigh, norm

MU0, P, WIDTH = 45., 9., 2.3
D0 = (.00080594 / .00034124) * P**2
END = -.65


def anti(a, b):
    return a @ b + b @ a


def flow(r, b):
    return 1j * (r @ b - b @ r)


class Cut:
    def __init__(self, n, load):
        k = np.arange(-n, n + 1, dtype=float)
        self.eye = np.eye(len(k))
        self.p = np.diag(k)
        shift = np.eye(len(k), k=-1)
        self.cos = (shift + shift.T) / 2
        self.j = anti(self.p, (shift - shift.T) / (2j)) / 2
        self.load = load  # q/s
        f = np.exp(-.25 * ((k - P) / WIDTH)**2)
        self.start = f / norm(f)

    def at(self, alpha):
        mu2 = MU0**2 * np.exp(6 * alpha)
        d = D0 * np.exp(6 * alpha)
        v = 2 * mu2 * (self.eye - self.cos)
        a = self.p**2 + v  # p is diagonal
        ev, u = eigh(a)
        lam = np.sqrt(ev + d + self.load)
        return mu2, d, v, a, lam, u

    def matrices(self, alpha):
        _, _, _, a, lam, u = self.at(alpha)
        r = (u * lam) @ u.T
        ell = anti(r, self.j)
        return r, a + 1.5 * ell, a @ a + 1.5 * anti(a, ell)

    def check(self, alpha):
        mu2, d, v, a, lam, u = self.at(alpha)
        r, b1, b2 = self.matrices(alpha)
        ell = anti(r, self.j)
        # R R' + R' R = 6 (V + D). No scalar chain rule for R.
        g = 6 * (v + d * self.eye)
        dr = u @ ((u.T @ g @ u) / (lam[:, None] + lam)) @ u.T
        dl = anti(dr, self.j)
        w = -self.p @ v @ self.p / mu2 + self.cos / 2 + v @ v / (2 * mu2)
        lhs = flow(r, ell)
        rhs = 2 * (a - 2 * v) + w
        # The outer two Fourier modes at each end can contain cutoff terms.
        def error(x, y):
            return norm((x - y)[2:-2, 2:-2]) / max(norm(y[2:-2, 2:-2]), 1.)
        defect = norm(lhs - rhs) / norm(rhs)
        assert defect > 1e-3  # interior projection is essential
        db1 = 6 * v + 1.5 * dl + flow(r, b1)
        db2 = anti(a, 6 * v) + 1.5 * (anti(6 * v, ell) + anti(a, dl)) + flow(r, b2)
        e1 = error(db1 - 3 * b1, 1.5 * (w + dl - 3 * ell))
        e2 = error(db2 - 6 * b2, 1.5 * (anti(a, w + dl - 6 * ell) + 6 * anti(v, ell)))
        # Separately differentiate both moving observables along the state.
        # A generator frozen at the evaluation point gives the exact tangent.
        h = 1e-5
        def along(t):
            f = u @ (np.exp(-1j * t * lam) * (u.T @ self.start))
            return np.array([np.vdot(f, b @ f).real for b in self.matrices(alpha + t)[1:]])
        fd = (along(h) - along(-h)) / (2 * h)
        deriv = np.array([np.vdot(self.start, b @ self.start).real for b in (db1, db2)])
        tangent = np.max(abs(fd - deriv) / np.maximum(1., abs(deriv)))
        return norm(anti(r, dr) - g) / norm(g), error(lhs, rhs), e1, e2, tangent, defect

    def evolve(self, steps):
        h = END / steps
        f = self.start
        for j in range(steps):
            *_, lam, u = self.at((j + .5) * h)
            f = u @ (np.exp(-1j * h * lam) * (u.T @ f))
        assert abs(norm(f) - 1.) < 1e-10
        return f


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    print("Illustrative Gaussian only. mu0=45, P=9, width=2.3, alpha=0 to -0.65")
    tests = np.array([Cut(36, load).check(t) for load in (.25, 1.) for t in (-.05, -.31, -.60)])
    print("Max relative errors for Sylvester, virial, b1, b2, tangent")
    print(" ".join("%.3g" % x for x in tests.max(axis=0)[:5]))
    print("Min virial defect without interior projection %.4g" % min(tests[:, 5]))
    assert tests[:, :4].max() < 1e-10 and tests[:, 4].max() < 2e-6
    for load in (.25, 1.):
        cut = Cut(48, load)
        f = [cut.evolve(steps) for steps in (32, 64, 128, 256)]
        dt = [norm(x - y) for x, y in zip(f, f[1:])]
        small, medium = (Cut(n, load).evolve(256) for n in (24, 36))
        dn = [norm(np.pad(small, 12) - medium), norm(np.pad(medium, 12) - f[-1])]
        print("q/s=%.2f. State differences for 32/64/128/256 steps, then N=24/36/48" % load)
        print(" ".join("%.4g" % x for x in dt + dn))
        assert 3.8 < dt[0] / dt[1] < 4.2 and 3.8 < dt[1] / dt[2] < 4.2
        assert dt[-1] < 1e-4 and dn[-1] < min(dn[0] / 100, 1e-6)
        r, *_ = cut.matrices(END)
        *_, lam, u = cut.at(END / 2)
        frozen = u @ (np.exp(-1j * END * lam) * (u.T @ cut.start))
        ray = np.sqrt(2 - 2 * abs(np.vdot(frozen, f[-1])))
        r0, *_ = cut.matrices(0.)
        comm = norm(flow(r0, r) @ cut.start)
        print("Mean R at end %.8f. One frozen midpoint gives phase-aligned distance %.4g" %
              (np.vdot(f[-1], r @ f[-1]).real, ray))
        print("Endpoint commutator norm on input %.5g" % comm)
        assert ray > 100 * dt[-1] and comm > 1e-3


if __name__ == "__main__":
    main()
