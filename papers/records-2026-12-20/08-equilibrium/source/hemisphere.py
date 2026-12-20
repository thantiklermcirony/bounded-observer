"""One-bit synthetic tomography of a boosted, isotropic massless population.

Each setting counts one tagged particle at an equal home-time snapshot. The
record is the sign of a chart covector on the ray. Counts are conditioned on
a particle being sampled, without extra flux, energy or acceptance weights.
Run here with Python and NumPy to write hemisphere.csv. No experimental data.
"""
import csv
import numpy as np


SITES = np.array([[0., 0., 0.], [.22, -.18, .14]])
H0 = np.array([[1.45, .25, -.16], [.25, .95, .18], [-.16, .18, 1.20]])
V = np.array([1., -.5, .6])
PLANES = np.array([[1., 0., 0.], [0., 1., 0.], [0., 0., 1.],
                   [1., 1., 0.], [1., 0., 1.], [0., 1., 1.],
                   [1., -1., 0.], [1., 0., -1.], [0., 1., -1.],
                   [.5, -.75, .25]])
FIT = 6
FIXED = np.array([1., .6, 1.8])
RADII = np.array([.40, .24, .12])  # First two fit, third tests the response.
SMALL = .001
LARGE = .24
SHOTS = (10_000, 100_000, 1_000_000)
REPEATS = 1000
SEED = 673
NODES, WEIGHTS = np.polynomial.legendre.leggauss(24)
T = (1+NODES[:, None])/2
COS = np.cos(np.arange(64)*2*np.pi/64)


def readings(g, planes, directions, steps):
    """Generate probabilities by angular quadrature, without derivative formulas.

    L maps chart vectors to orthonormal components. Rotate the polar axis to
    the plane normal and the azimuthal origin to the transverse velocity.
    Integrate both hemispheres separately, then normalize. Output indices
    are [direction, step, drift sign], with the positive sign first.
    """
    L = np.linalg.cholesky(g).T
    hs = np.outer(steps, [1., -1.])[:, :, None, None]
    probabilities = []
    for a, u in zip(planes, directions):
        w = L @ u
        normal = np.linalg.solve(L.T, a)
        normal /= np.linalg.norm(normal)
        parallel = normal @ w
        transverse = np.linalg.norm(w-parallel*normal)
        assert np.max(abs(hs))*np.linalg.norm(w) < 1
        def angular_integral(sign):
            projection = sign*T*parallel + np.sqrt(1-T*T)*COS*transverse
            return ((1-hs*projection)**(-3)).mean(axis=-1) @ (WEIGHTS/2)
        upper, lower = angular_integral(1), angular_integral(-1)
        p = upper/(upper+lower)
        assert np.max(abs(p.sum(axis=1)-1)) < 2e-14
        probabilities.append(p)
    return np.array(probabilities)


def slopes(p, step):
    """Opposite drifts at two radii cancel the leading secant bias."""
    d = p[..., 0]-p[..., 1]
    return (4*d[..., 1]-d[..., 0]/2)/(3*step)


def inverse_forms(p, step):
    # Drift u is the tabulated triple a, by choice of controls in this chart.
    s = slopes(p, step)
    return (.75*np.sum(PLANES**2, axis=1)/s)**2


def fit(q):
    """Polarize only the first six forms, for one or many replicates."""
    x, y, z, xy, xz, yz = np.moveaxis(q[..., :FIT], -1, 0)
    xy, xz, yz = (xy-x-y)/2, (xz-x-z)/2, (yz-y-z)/2
    return np.stack([x, xy, xz, xy, y, yz, xz, yz, z], axis=-1).reshape(
        q.shape[:-1]+(3, 3))


def forms(matrix):
    return np.einsum("ai,ij,aj->a", PLANES, matrix, PLANES)


def relative(g, reference):
    return np.linalg.norm(g-reference, axis=(-2, -1))/np.linalg.norm(reference)


def finite_bit(g):
    """One fixed detector. Generate data by angular integration, invert two radii."""
    planes = np.repeat(FIXED[None, :], len(PLANES), axis=0)
    data = readings(g, planes, PLANES, RADII)
    # Monotone inverse of p=(2+3*b-b**3)/4 on -1<b<1, with opposite
    # settings combined. The inverse uses only probabilities and drift labels.
    b = 2*np.sin(np.arcsin(data[..., 0]-data[..., 1])/3)
    assert np.min(abs(b)) > .001 and np.max(abs(b)) < 1
    z = (RADII/b)**2
    B = (z[:, 0]-z[:, 1])/(RADII[0]**2-RADII[1]**2)
    A = z[:, 0]-B*RADII[0]**2
    assert np.all(A > 0)
    q = (1-B)/A
    check_b = np.sign(b[:, 0])*RADII[2]/np.sqrt(A+B*RADII[2]**2)
    predicted = (2+3*check_b-check_b**3)/4
    check = abs(predicted-data[:, 2, 0])
    # Direct analytic validation against quadrature for all radii and signs.
    c = (PLANES @ FIXED)/np.sqrt(FIXED @ np.linalg.solve(g, FIXED))
    h = np.outer(RADII, [1., -1.])
    exact_b = h*c[:, None, None]/np.sqrt(1-h*h*(forms(g)-c*c)[:, None, None])
    exact = (2+3*exact_b-exact_b**3)/4
    mismatch = np.max(abs(exact-data), axis=(1, 2))
    assert max(mismatch) < 2e-13 and max(check) < 2e-13
    return q, data, mismatch, check


def single_partition(g):
    """Secondary check using first and third derivatives at zero drift.

    Interpolate the central secant as a cubic polynomial in squared radius.
    This check uses model probabilities only, without sampling noise.
    """
    radii = .04*2.**(-np.arange(4))
    planes = np.repeat(FIXED[None, :], len(PLANES), axis=0)
    p = readings(g, planes, PLANES, radii)
    secant = (p[..., 0]-p[..., 1])/(2*radii)
    vandermonde = np.vander((radii/radii[0])**2, 4, increasing=True)
    coeff = np.linalg.solve(vandermonde, secant.T)
    first, third = coeff[0], 6*coeff[1]/radii[0]**2
    assert np.min(abs(first)) > .01
    return 80*first**2/27+third/(3*first)


def counts_test(rng, p, g, clock, shots):
    """Independent Bernoulli draws for each plane, sign and radius."""
    counts = rng.binomial(shots, p, size=(REPEATS,)+p.shape)
    sample = counts/shots
    with np.errstate(divide="ignore", invalid="ignore"):
        q = inverse_forms(sample, LARGE)
    valid = np.all(np.isfinite(q[:, :FIT]) & (slopes(sample, LARGE)[:, :FIT] > 0), axis=1)
    matrices = fit(q[valid])
    matrices = matrices[np.linalg.eigvalsh(matrices)[:, 0] > 0]
    invalid = REPEATS-len(matrices)
    assert invalid < .05*REPEATS
    recovered = np.linalg.inv(matrices)
    errors = relative(recovered, g)
    discrepancies = relative(recovered, clock)
    return invalid, np.median(errors), np.quantile(errors, .95), np.median(discrepancies)


def run():
    rng = np.random.default_rng(SEED)
    rows = []
    for site, x in enumerate(SITES):
        N = np.exp(x @ [.11, -.08, .07])
        clock = N**2*H0
        for world in ("clear", "medium"):
            g = clock if world == "clear" else clock+N**2*.35*np.outer(V, V)
            small = readings(g, PLANES, PLANES, [SMALL, SMALL/2])
            large = readings(g, PLANES, PLANES, [LARGE, LARGE/2])
            q = inverse_forms(small, SMALL)
            inverse = fit(q)
            recovered = np.linalg.inv(inverse)
            error = relative(recovered, g)
            mismatch = relative(recovered, clock)
            check = abs(forms(inverse)-q)
            assert error < 1e-10 and max(check[FIT:]) < 1e-10
            assert mismatch < 1e-10 if world == "clear" else .26 < mismatch < .261
            finite, data, direct, third = finite_bit(g)
            finite_error = relative(fit(finite), g)
            finite_check = abs(forms(fit(finite))-finite)
            assert finite_error < 1e-10 and max(finite_check[FIT:]) < 1e-10
            print("  fixed bit finite: metric %.5g check %.5g formula %.5g third %.5g" %
                  (finite_error, max(finite_check[FIT:]), max(direct), max(third)))
            fixed = single_partition(g)
            fixed_error = relative(fit(fixed), g)
            fixed_check = abs(forms(fit(fixed))-fixed)
            assert fixed_error < 1e-7 and max(fixed_check[FIT:]) < 1e-7
            bias = relative(np.linalg.inv(fit(inverse_forms(large, LARGE))), g)
            assert bias < .01
            print("site", site, world, "metric %.4g check %.4g clock %.8g large_bias %.4g"
                  " fixed %.4g fixed_check %.4g" % (error, max(check[FIT:]), mismatch,
                  bias, fixed_error, max(fixed_check[FIT:])))
            stats = {}
            for n in SHOTS:
                vals = counts_test(rng, large, g, clock, n)
                print("  %7d shots  invalid %d  median %.5g  p95 %.5g  clock_median %.5g"
                      % ((n,)+vals))
                for label, value in zip(("invalid", "median", "p95", "clock_median"), vals):
                    stats[label+"_"+str(n)] = value
            for i, a in enumerate(PLANES):
                row = dict(site=site, world=world, index=i, role="fit" if i<FIT else "check",
                           a1=a[0], a2=a[1], a3=a[2], slope=slopes(small, SMALL)[i],
                           inverse_form=q[i], inverse_residual=check[i],
                           metric_relative=error, clock_relative=mismatch,
                           finite_form=finite[i], finite_relative=finite_error,
                           finite_residual=finite_check[i], finite_formula_defect=direct[i],
                           finite_third_defect=third[i],
                           fixed_direct_form=fixed[i], fixed_residual=fixed_check[i],
                           fixed_relative=fixed_error, large_bias=bias)
                for j, radius in enumerate(RADII):
                    for k, sign in enumerate(("plus", "minus")):
                        row["finite_"+str(radius)+"_"+sign] = data[i, j, k]
                for name, probs in [("small", small), ("large", large)]:
                    for label, value in zip(("plus", "minus", "half_plus", "half_minus"),
                                            probs[i].ravel()):
                        row[name+"_"+label] = value
                rows.append({**row, **stats})
    with open("hemisphere.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print("PASS", len(rows), "plane rows,", REPEATS, "simulated repeats per configuration")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
