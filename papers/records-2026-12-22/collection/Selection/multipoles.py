"""Multipoles.md. Offline analysis of Beutler & McDonald 2106.06324.

Python 3 with NumPy and SciPy. Full-matrix reconstruction is optional, from
local original files only. See verify_sources() and the two text extracts.
"""
import gzip
import hashlib
import io
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import f

N = 25
CENTRES = 0.005 + 0.01*np.arange(N)
FINE = 0.0005 + 0.001*np.arange(400)
ROWS = np.r_[0:N, 80:80+N, 160:160+N]
CAPS = ("ngc", "sgc")


def verify_sources(folder, header, fine, cov, response):
    files = []
    for line in header.splitlines():
        if line.startswith("# https:"):
            _, url, digest = line.split()
            raw = (Path(folder) / url.rsplit("/", 1)[1]).read_bytes()
            assert hashlib.sha256(raw).hexdigest() == digest
            files.append(raw)
    assert len(files) == 4
    m, w, c = [np.loadtxt(io.BytesIO(gzip.decompress(d))) for d in files[:3]]
    p = np.loadtxt(io.StringIO(files[3].decode().split("### header ###")[2]))
    assert np.allclose(fine, p[:10*N, [0, 1, 2, 6, 10, 12]], rtol=1e-10, atol=1e-12)
    assert np.allclose(cov, c[np.ix_(ROWS, ROWS)], rtol=1e-10, atol=1e-12)
    assert np.allclose(response, w[ROWS] @ m, rtol=1e-8, atol=1e-13)


def read(cap, originals=None):
    path = Path(__file__).with_name(f"multipoles_{cap}.txt")
    header, *sections = path.read_text("ascii").split("## ")
    sn = float(header.split("# SN(data+ran) = ")[1])
    fine, cov, response = [np.loadtxt(io.StringIO(p.split("\n", 1)[1])) for p in sections]
    assert fine.shape == (10*N, 6)
    assert cov.shape == (3*N, 3*N) and np.array_equal(cov, cov.T)
    assert response.shape == (3*N, 1200)
    assert np.allclose(fine[:, 0], FINE[:10*N]) and np.all(fine[:, 5] >= 0)
    if originals:
        verify_sources(originals, header, fine, cov, response)
    # pk_tools.read_power(..., combine_bins=10) uses measured mode counts.
    counts = fine[:, 5].reshape(N, 10)
    p = fine[:, 2:5].reshape(N, 10, 3)
    y = (counts[:, :, None]*p).sum(axis=1)/counts.sum(axis=1)[:, None]
    np.linalg.cholesky(cov)
    return y.T.ravel(), cov, response, sn


def basis(k, step=False, tail=2):
    """Interpolation to the full input support, with a specified tail."""
    if step:
        return np.eye(N)[np.clip((k/0.01).astype(int), 0, N-1)]
    grid = np.eye(N)
    design = np.stack([np.interp(k, CENTRES, row) for row in grid], axis=-1)
    design *= np.minimum(1, CENTRES[-1]/k)[..., None]**tail
    return design


def ap_response(response, stretch, order=48):
    # Determinant-one AP map. Common dilation is absorbed in the free nodes.
    ar, at = stretch**(2/3), stretch**(-1/3)
    nodes, weights = np.polynomial.legendre.leggauss(order)
    mu, weights = (nodes+1)/2, weights/2
    scale = np.sqrt((1-mu**2)/at**2+mu**2/ar**2)
    def leg(x):
        return np.array([np.ones_like(x), (3*x*x-1)/2, (35*x**4-30*x*x+3)/8])
    f = leg(mu)*weights*np.array([1, 5, 9])[:, None]
    u = leg(mu/(ar*scale))
    b = basis(FINE[:, None]*scale)
    mat = np.einsum("ix,jx,kxa->ikja", f, u, b, optimize=True)
    return response @ mat.reshape(1200, 3*N)


def unpack(raw, mode):
    y, cov, response, sn = raw
    if mode == "no mask":
        mat = np.eye(3*N)
    elif mode == "AP":
        mat = ap_response(response, 101.021839/100.516238)
    else:
        b = basis(FINE, step=mode == "steps", tail=0 if mode == "flat tail" else 2)
        mat = response @ np.kron(np.eye(3), b)
    inv = np.linalg.inv(mat)
    x, cx = inv @ y, inv @ cov @ inv.T
    np.linalg.cholesky(cx)
    assert np.max(np.abs(mat @ x-y)) < 1e-7
    # A constant in the true monopole across the entire 0-.4 input range,
    # rather than another copy of the catalogue's nominal shot subtraction.
    white = inv @ response[:, :400].sum(axis=1)
    if mode == "no mask":
        white = np.r_[np.ones(N), np.zeros(2*N)]
    return x, cx, sn, np.linalg.cond(mat), mat, white


def angular(t, r):
    # Compact parameter t=beta/(1+beta), including beta=0 and infinity.
    p0 = (1-t)**2 + 2*r*t*(1-t)/3 + t*t/5
    p2 = 4*r*t*(1-t)/3 + 4*t*t/7
    p4 = 8*t*t/35
    return np.array([1., p2/p0, p4/p0])


def subband(unpacked, kmin, kmax, noise=0):
    x, cx, sn, _, _, white = unpacked
    i = np.flatnonzero((CENTRES > kmin) & (CENTRES < kmax))
    indices = np.r_[i, i+N, i+2*N]
    d = (x-noise*sn*white)[indices].reshape(3, -1)
    c = cx[np.ix_(indices, indices)]
    return d, c


def objective(sample, include4=True):
    d, cov = sample
    n = d.shape[1]
    m = 2 if include4 else 1
    a = cov[:n, :n]
    b = cov[:n, n:(1+m)*n]
    c = cov[n:(1+m)*n, n:(1+m)*n]
    def score(t, r):
        u = angular(t, r)[1:m+1, None]
        # Exact profile over one independent monopole amplitude per bin.
        z = (d[1:m+1]-u*d[0]).ravel()
        h = np.repeat(u, n, axis=0)
        hb = h*np.tile(b, (m, 1))
        v = c-hb-hb.T+(h @ h.T)*np.tile(a, (m, m))
        return z @ np.linalg.solve(v, z)
    return score


def direct_fit(sample, t, r):
    d, cov = sample
    h = np.kron(angular(t, r)[:, None], np.eye(d.shape[1]))
    ht = np.linalg.solve(cov, h).T
    a = np.linalg.solve(ht @ h, ht @ d.ravel())
    e = d.ravel() - h @ a
    return a, e @ np.linalg.solve(cov, e)


def minimum(fn, low, high, points=31):
    grid = np.linspace(low, high, points)
    values = [fn(v) for v in grid]
    best = min(zip(values, grid))
    for j in range(1, len(grid)-1):
        if values[j-1] >= values[j] <= values[j+1]:
            result = minimize_scalar(fn, bounds=(grid[j-1], grid[j+1]), method="bounded",
                                     options={"xatol": 1e-9})
            best = min(best, (result.fun, result.x))
    return best


def at_r(fn, r):
    return minimum(lambda t: fn(t, r), 0, 1)


def best_fit(fn):
    val, r = minimum(lambda r: at_r(fn, r)[0], -1, 1, 21)
    _, t = at_r(fn, r)
    return val, t, r


def ratio(t):
    return t/(1-t) if t < 1 else np.inf


def describe(sample, label):
    fn = objective(sample)
    q1, t = at_r(fn, 1.)
    q2, t2 = at_r(objective(sample, False), 1.)
    qstar, ts, rs = best_fit(fn)
    q0 = fn(0., 1.)
    a, check = direct_fit(sample, t, 1.)
    af, check_free = direct_fit(sample, ts, rs)
    assert abs(q1-check) < 1e-6 and abs(qstar-check_free) < 1e-6
    assert qstar <= q1+1e-6 and q2 <= q1+1e-6
    print(f"{label:<17} {len(a):2d} {q0:7.2f} {ratio(t2):6.3f} {q2:6.2f} "
          f"{ratio(t):6.3f} {q1:6.2f} {q1-q2:6.2f} {rs:6.3f} {ratio(ts):6.3f} "
          f"{qstar:6.2f} {q1-qstar:6.2f} {min(a.min(), af.min()):8.1f}")


def report(unpacked):
    print("case               n  Q_none   b_02   Q_02   b_coh Q_coh  add_4  r_fit  "
          "b_fit Q_free   gain    min_A")
    main = unpacked["linear"]
    describe(subband(main, .02, .10), "baseline")
    for a, b in [(.01, .10), (.03, .10), (.02, .08), (.02, .12), (.02, .15)]:
        describe(subband(main, a, b), f"k {a:.2f}-{b:.2f}")
    for noise in (-.2, .2):
        describe(subband(main, .02, .10, noise), f"N/SN={noise:+.2f}")
    for mode, sample in unpacked.items():
        if mode != "linear":
            describe(subband(sample, .02, .10), mode)
    fn = objective(subband(main, .02, .10))
    print("Profile with r fixed, full three multipoles")
    for r in [-1., 0., .25, .5, .75, .90, .95, 1.]:
        q, t = at_r(fn, r)
        print(f"r={r:+.2f} beta={ratio(t):.5f} Q={q:.5f}")
    cross_checks(unpacked)


def cross_checks(unpacked):
    # P_gtheta = 3 P2/4 - 15 P4/8, independent of the unknown P0 shape.
    print("B=0 diagnostic, allowing arbitrary velocity auto-power in each bin")
    print("case              n     Q_B       tail     B_k2      sd_k2")
    nu = 2047
    for mode, a, b, shot in [
        ("linear", .02, .10, 0), ("linear", .01, .10, 0),
        ("linear", .03, .10, 0), ("linear", .02, .08, 0),
        ("linear", .02, .12, 0), ("linear", .02, .15, 0),
        ("linear", .02, .10, -.2), ("linear", .02, .10, .2),
        ("steps", .02, .10, 0), ("AP", .02, .10, 0), ("no mask", .02, .10, 0)
    ]:
        d, cov = subband(unpacked[mode], a, b, shot)
        n = d.shape[1]
        contrast = np.kron([[0., .75, -1.875]], np.eye(n))
        B = contrast @ d.ravel()
        cb = contrast @ cov @ contrast.T
        q = B @ np.linalg.solve(cb, B)
        u = CENTRES[(CENTRES>a) & (CENTRES<b)]**2
        u /= u.sum()
        tail = f.sf(q*(nu-n+1)/(n*nu), n, nu-n+1)
        label = f"k {a:.2f}-{b:.2f}" if mode == "linear" else mode
        if shot:
            label = f"N/SN={shot:+.2f}"
        print(f"{label:<17} {n:2d} {q:8.3f} {tail:10.6g} {u@B:9.2f} "
              f"{np.sqrt(u@cb@u):9.2f}")

    # Conditional fourth-multipole test at fixed ratios. All three test
    # points have the quadrupole ratio of beta=0.30 at full coherence.
    print("Fixed ratios, conditional P4 diagnostic for the baseline band")
    d, cov = subband(unpacked["linear"], .02, .10)
    n = d.shape[1]
    target = angular(.3/1.3, 1.)[1]
    for r in (1., .5, 0.):
        _, t = minimum(lambda t: (angular(t,r)[1]-target)**2, 0, 1)
        u = angular(t, r)
        assert abs(u[1]-target) < 1e-7
        h = np.kron(np.array([[-u[1],1.,0.], [-u[2],0.,1.]]), np.eye(n))
        z = h @ d.ravel()
        c = h @ cov @ h.T
        a = c[n:, :n] @ np.linalg.inv(c[:n, :n])
        v = z[n:] - a @ z[:n]
        conditional = v @ np.linalg.solve(c[n:, n:] - a @ c[:n, n:], v)
        first = objective((d,cov), False)(t, r)
        assert abs(first + conditional - objective((d,cov))(t,r)) < 1e-8
        tail = f.sf(conditional*(nu-2*n+1)/(n*(nu+first)), n, nu-2*n+1)
        print(f"r={r:.2f} beta={ratio(t):.5f}  P2/P0={u[1]:.5f} P4/P0={u[2]:.5f}  "
              f"Q02={first:.4f} Q4|02={conditional:.4f} F-tail={tail:.5g}")


def run(originals=None):
    print("Beutler & McDonald BOSS DR12 z3. Even multipoles, pre-reconstruction.")
    print("Q uses the supplied covariance, with no likelihood calibration.")
    for cap in CAPS:
        raw = read(cap, originals)
        print(f"\n{cap.upper()} shot-noise reference {raw[3]:.2f}")
        modes = ["linear", "steps", "flat tail", "AP", "no mask"]
        results = {mode: unpack(raw, mode) for mode in modes}
        x, cx, _, _, mat, _ = results["linear"]
        assert np.max(abs(ap_response(raw[2], 1., 12)-mat)) < 1e-10
        print("Condition numbers", " ".join(f"{m}={v[3]:.2f}" for m,v in results.items()))
        print("k     projected P0     P2       P4      fitted-grid P0    P2       P4     sd(P4)")
        for i in range(1, 15):
            print(f"{CENTRES[i]:.3f} " + " ".join(f"{v:9.1f}" for v in
                  [*raw[0][i::N], *x[i::N], np.sqrt(cx[2*N+i, 2*N+i])]))
        report(results)
    print("\nRound trips and direct GLS checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the checks are enabled.")
    run(sys.argv[1] if len(sys.argv) > 1 else None)
