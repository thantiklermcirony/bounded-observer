"""Independent 320-oscillator strip calculation. Python, NumPy and SciPy."""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
            "BLIS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[key] = "1"

import json
import math
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import eigh, eigh_tridiagonal, solve_triangular, svd
from scipy.optimize import minimize, root


N, GAP, DIST = 320, 8, 20
H, D, K = N//2, (N-GAP)//2, (N+GAP)//2
FLOOR = 1e-13
SITES = np.arange(N)+0.5-H
HEAP = np.exp(-((SITES-DIST)/4)**2)
J = np.arange(1, N+1)
SINE = np.sqrt(2/(N+1))*np.sin((np.pi/(N+1))*np.outer(J, J))
HEAP_MODES = SINE.T@(HEAP[:, None]*SINE)


def covariances(m, offset=None):
    """Sine modes at zero, separate tridiagonal solver off centre."""
    if offset is None:
        q = SINE
        freq = np.hypot(m, 2*np.sin(np.pi*J/(2*(N+1))))
    else:
        vals, q = eigh_tridiagonal(2+m*m+offset*HEAP, -np.ones(N-1),
                                   lapack_driver="stev")
        assert vals.min() > 0
        freq = np.sqrt(vals)
    x = (q*(0.5/freq))@q.T
    p = (q*(0.5*freq))@q.T
    if offset is not None:
        return x, p
    root_change = HEAP_MODES/(freq[:, None]+freq[None, :])
    dp = 0.5*q@root_change@q.T
    dx = -0.5*(q/freq)@root_change@(q/freq).T
    return x, p, dx, dp


def direct(m, dx, dp):
    diag = np.diag(dx)
    unit = np.diag(dp)+m*m*diag
    spring = diag[1:]+diag[:-1]-2*np.diag(dx, 1)
    return np.pi*(SITES[H:]@unit[H:]+np.arange(1, H)@spring[H:])


def frames(par, k):
    u, z = par.reshape(2, k, GAP-k)
    return (np.column_stack((np.eye(k), u)),
            np.column_stack((np.eye(k)-z@u.T, z)))


def reduce(matrix, frame):
    """Project only the final eight rows and columns."""
    n = D+len(frame)
    short = np.empty((n, n))
    short[:D, :D] = matrix[:D, :D]
    short[D:, :D] = frame@matrix[D:K, :D]
    short[:D, D:] = short[D:, :D].T
    short[D:, D:] = frame@matrix[D:K, D:K]@frame.T
    return short


def entropy(x, p, floor):
    """Value and symmetric gradients, with a tangent extension at the floor."""
    l = np.linalg.cholesky(x)
    sq, vec = eigh(l.T@p@l, check_finite=False, driver="evd")
    excess = sq-0.25
    assert excess.min() > -2e-10
    safe = np.maximum(excess, floor)
    nu = np.sqrt(0.25+safe)
    occ = safe/(nu+0.5)
    logratio = np.log1p(1/occ)
    slope = logratio/(2*nu)
    value = np.sum(np.log1p(occ)+occ*logratio+(excess-safe)*slope)
    a = l@vec
    b = p@a
    return value, (b*(slope/sq))@b.T, (a*slope)@a.T


class Split:
    def __init__(self, x, p, keep=4, floor=FLOOR):
        self.x, self.p, self.k, self.floor = x, p, keep, floor
        self.zero = np.zeros(2*keep*(GAP-keep))

    def evaluate(self, par, direction=None):
        k = self.k
        t, q = frames(par, k)
        value, gx, gp = entropy(reduce(self.x, t), reduce(self.p, q), self.floor)
        if direction is not None:
            dx, dp = direction
            return value, np.sum(gx*reduce(dx, t)+gp*reduce(dp, q))

        def grad(g, frame, matrix):
            return 2*(g[D:, :D]@matrix[:D, D:K]
                      + g[D:, D:]@frame@matrix[D:K, D:K])

        gt = grad(gx, t, self.x)
        gq = grad(gp, q, self.p)
        du = gt[:, k:]-gq[:, :k].T@q[:, k:]
        dz = gq[:, k:]-gq[:, :k]@t[:, k:]
        return value, np.stack((du, dz)).ravel()

class Pure(Split):
    """Canonical completion and whitened cross-block SVD. No entropy floor."""

    def evaluate(self, par, direction=None):
        k, n = self.k, D+self.k
        u, z = par.reshape(2, k, GAP-k)
        rotation = np.vstack((frames(par, k)[1],
                              np.column_stack((-u.T, np.eye(GAP-k)))))
        transformed = self.p.copy()
        transformed[D:K, :] = rotation@self.p[D:K, :]
        transformed[:, D:K] = transformed[:, D:K]@rotation.T
        l = np.linalg.cholesky(transformed[:n, :n])
        r = np.linalg.cholesky(transformed[n:, n:])
        def solve(a, b, trans=False):
            return solve_triangular(a, b, lower=True, trans=int(trans),
                                    check_finite=False)
        cross = solve(r, solve(l, transformed[:n, n:]).T).T
        left, s, right = svd(cross, full_matrices=False, check_finite=False)
        denom = np.sqrt(1-s*s)
        occ = s*s/(2*denom*(1+denom))
        logratio = np.zeros_like(occ)
        nonzero = occ > 0
        logratio[nonzero] = np.log1p(1/occ[nonzero])
        value = np.sum(np.log1p(occ)+occ*logratio)
        slope = logratio*s/(2*denom**3)
        a, b = solve(l, left, True), solve(r, right.T, True)
        # Twice the symmetric gradient with respect to transformed P.
        gp = np.empty_like(transformed)
        gp[:n, :n] = -(a*(s*slope))@a.T
        gp[n:, n:] = -(b*(s*slope))@b.T
        gp[:n, n:] = (a*slope)@b.T
        gp[n:, :n] = gp[:n, n:].T
        if direction is not None:
            dp = direction[1].copy()
            dp[D:K, :] = rotation@dp[D:K, :]
            dp[:, D:K] = dp[:, D:K]@rotation.T
            return value, 0.5*np.sum(gp*dp)
        columns = self.p[:, D:K].copy()
        columns[D:K] = rotation@columns[D:K]
        g = gp[D:K, :]@columns
        du = -g[k:, :k].T-g[:k, :k].T@z
        dz = g[:k, k:]-g[:k, :k]@u
        return value, np.stack((du, dz)).ravel()

    def fit(self, start=None):
        x0 = self.zero if start is None else start
        fit = minimize(self.evaluate, x0, method="BFGS", jac=True,
                       options={"gtol": 1e-10, "maxiter": 700})
        return fit.x, int(fit.nit), float(np.max(abs(fit.jac)))

    def symmetric(self, u0, return_par=False):
        """Restrict the search to reflected complementary position planes."""
        u = u0.reshape(4, 4)
        v = u[::-1, ::-1]
        a = np.linalg.inv(np.eye(4)-v@u)
        b = np.linalg.inv(np.eye(4)-u@v)
        par = np.stack((u, -(v@b).T)).ravel()
        if return_par:
            return par
        value, grad = self.evaluate(par)
        gu, gz = grad.reshape(2, 4, 4)
        gv = -a.T@gz.T@b.T
        return value, (gu+gv[::-1, ::-1]+v.T@gv@v.T).ravel()

    def balanced(self):
        trial = minimize(self.symmetric, np.zeros(16), method="BFGS", jac=True,
                         options={"gtol": 1e-9, "maxiter": 300})
        polish = root(lambda u: self.symmetric(u)[1], trial.x, method="hybr",
                      options=dict(eps=1e-14, maxfev=80, xtol=1e-9))
        par = self.symmetric(polish.x, True)
        return par, int(trial.nit), float(np.max(abs(self.evaluate(par)[1])))


def hessian(split, par, step):
    dirs = np.eye(len(par))*step
    h = np.array([(split.evaluate(par+d)[1]-split.evaluate(par-d)[1])/(2*step)
                  for d in dirs])
    symmetric = (h+h.T)/2
    eig = np.linalg.eigvalsh(symmetric)
    return symmetric, dict(step=step, minimum=eig[0], maximum=eig[-1],
                           antisymmetry=np.linalg.norm(h-h.T, 2))


def stability(m, split, par, slope):
    h, coarse = hessian(split, par, 4e-7)
    g, fine = hessian(split, par, 2e-7)
    v = np.linalg.eigh(g)[1][:, 0]
    curvatures = []
    for step in (2e-5, 1e-5, 5e-6):
        direction = step*v
        delta = split.evaluate(par+direction)[1]-split.evaluate(par-direction)[1]
        curvatures.append(dict(step=step, slope_change=delta@v/(2*step)))
    tests = []
    for step in (2e-5, 1e-5):
        values, grad, shifts = [], [], []
        for sign in (-1, 1):
            perturbed = Pure(*covariances(m, sign*step))
            moved, _, norm = perturbed.fit(par)
            values.append(perturbed.evaluate(moved)[0])
            grad.append(norm)
            shifts.append(np.linalg.norm(moved-par))
        tests.append(dict(step=step, derivative=(values[1]-values[0])/(2*step),
                          max_gradient=max(grad), max_movement=max(shifts)))
    rivals = []
    for k in (3, 5):
        other = Pure(split.x, split.p, k)
        trial, count, norm = other.fit()
        rivals.append(dict(retained=k, entropy=other.evaluate(trial)[0],
                           iterations=count, max_gradient=norm))
    return dict(mass=m, stationary_derivative=slope, hessian=[coarse, fine],
                hessian_change=np.linalg.norm(g-h, 2), perturbed=tests, rivals=rivals,
                directional_curvature=curvatures)


def run():
    nodes, w = np.polynomial.legendre.leggauss(12)
    z = (nodes+1)/2
    masses = (5/DIST)*z*z
    weights = w*(5/DIST)*z*masses
    rows = []
    for index, (m, weight) in enumerate(zip(masses, weights), 1):
        x, p, dx, dp = covariances(m)
        split = Pure(x, p)
        par, steps, norm = split.balanced()
        start, sharp = split.evaluate(split.zero, (dx, dp))
        value, room = split.evaluate(par, (dx, dp))
        second = Split(x, p)
        _, check_sharp = second.evaluate(split.zero, (dx, dp))
        check_value, check_room = second.evaluate(par, (dx, dp))
        assert max(abs(value-check_value), abs(check_room-room), abs(sharp-check_sharp)) < 1e-7
        assert value < start and norm < 1e-8
        t, q = frames(par, 4)
        projector = q.T@t
        assert np.max(abs(t@q.T-np.eye(4))) < 1e-12
        assert np.max(abs(projector@projector-projector)) < 1e-12
        reach = max(abs(projector[0, -1]), abs(projector[-1, 0]))
        u, zz = par.reshape(2, 4, 4)
        assert abs(reach-max(abs(zz[0, -1]), abs((u-u@zz.T@u)[0, -1]))) < 1e-12
        row = dict(node=index, mass=m, weight=weight, isolated_entropy=start,
                   retained_entropy=value, sharp=sharp, room=room,
                   direct=direct(m, dx, dp), iterations=steps, max_gradient=norm,
                   reach=reach, projector_1_8=projector[0, -1],
                   projector_8_1=projector[-1, 0], Z_1_4=zz[0, -1],
                   second_sharp=check_sharp, second_room=check_room,
                   U=u.tolist(), Z=zz.tolist())
        print(f"{index:2} m={m:.7f} residual={norm:.2g} reach={reach:.8g}"
              f" signed={zz[0,-1]:.14g} entropy={value:.9g} steps={steps}", flush=True)
        rows.append(row)
        if index == 6:
            control = stability(m, split, par, room)
    totals = {k: math.fsum(r["weight"]*r[k] for r in rows)
              for k in ("direct", "sharp", "room")}
    for a, b in (("room", "sharp"), ("direct", "sharp"), ("room", "direct")):
        totals[a+"_over_"+b] = totals[a]/totals[b]
    print(json.dumps(dict(totals=totals, control=control), indent=2))
    return dict(cross_check_floor=FLOOR, modes=rows, totals=totals, control=control)


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:] not in ([], ["--record"]):
        raise SystemExit("Use python -B strip.py [--record] with assertions enabled.")
    data = run()
    record = Path(__file__).with_suffix(".json")
    if sys.argv[1:]:
        record.write_bytes((json.dumps(data, indent=2, allow_nan=False)+"\n").encode())
    else:
        expected = json.loads(record.read_text(encoding="utf8"))
        assert len(expected["modes"]) == 12
        for now, old in zip(data["modes"], expected["modes"]):
            for key in ("node", "mass", "weight", "sharp", "room", "direct",
                        "retained_entropy", "isolated_entropy", "reach",
                        "projector_1_8", "projector_8_1", "Z_1_4", "U", "Z"):
                np.testing.assert_allclose(now[key], old[key], rtol=1e-6, atol=1e-7)
            assert old["Z_1_4"] == old["Z"][0][-1] == old["projector_8_1"]
        for k, number in data["totals"].items():
            assert abs(number-expected["totals"][k]) < 1e-6
        c = data["control"]
        for trial in c["perturbed"]:
            assert abs(trial["derivative"]-c["stationary_derivative"]) < 1e-5
        for trial in c["rivals"]:
            assert abs(trial["entropy"]-data["modes"][5]["retained_entropy"]) < 1e-6
        assert all(abs(h["minimum"]) < 1e-6 and 23 < h["maximum"] < 25
                   for h in c["hessian"])
        assert all(abs(t["slope_change"]) < 1e-6 for t in c["directional_curvature"])
        print("Saved modes, candidate frames, ratios and stability checks agree.")
