"""Anisotropy.md. Offline, requires NumPy. All statistics are diagnostics."""

from io import StringIO
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss


A, C, W = 0.00080594, 0.00034124, 1e-7
DEGREE = np.array([23843, 43480, 63086])
POWER = np.array([0.009839, 0.008717, 0.005528])
CENTRE = np.arange(27.5, 145, 5)
ZBINS = (0.38, 0.51, 0.61)
ROW = np.arange(26, 146).reshape(24, 5)


def read_data():
    data = Path(__file__).with_name("anisotropy_sdss.txt").read_text("ascii")
    parts = data.split("## ")[1:]
    assert len(parts) == 9
    for index, z in enumerate(ZBINS):
        triple = parts[3*index:3*index+3]
        for label, block in zip(("Monopole", "Quadrupole", "Covariance"), triple):
            assert f"Bin{index+1}_{label}" in block.splitlines()[0]
        m, q, cov = [np.loadtxt(StringIO(p.split("\n", 1)[1])) for p in triple]
        assert m.shape == q.shape == (202, 2)
        assert np.array_equal(m[:, 0], np.arange(1, 203))
        assert np.array_equal(m[:, 0], q[:, 0])
        assert cov.shape == (48, 48) and np.array_equal(cov, cov.T)
        np.linalg.cholesky(cov)
        yield z, (m[:, 1], q[:, 1], cov)


def compress(raw, shift=0, equal=False):
    m, q, cov = raw
    rows = ROW+shift
    weights = np.ones_like(rows) if equal else (rows-0.5)**2
    return [np.average(f[rows-1], axis=1, weights=weights) for f in (m, q)] + [cov]


def nodes(n):
    u, weights = leggauss(n)
    return (u+1)/2, weights/2


def dh(z, fid=False):
    if fid:
        return 2997.92458 / np.sqrt(0.69 + 0.31*(1+z)**3)
    return 1 / np.sqrt(A + C*(1+z)**3)


def radial(z, fid=False):
    t, w = nodes(16)
    return z*np.sum(dh(np.asarray(z)[..., None]*t, fid)*w, axis=-1)


def invert_fid(d, z):
    result = z + (d-radial(z, True))/dh(z, True)
    for _ in range(3):
        result -= (radial(result, True)-d)/dh(result, True)
    assert np.max(np.abs(radial(result, True)-d)) < 1e-8
    return result


def rulers(z):
    dm = np.sin(np.sqrt(W)*radial(z))/np.sqrt(W)
    return radial(z, True)/dm, dh(z, True)/dh(z)


def separation(s, mu, z, midpoint):
    if not midpoint:
        tp, rp = rulers(z)
        return s*np.sqrt((1-mu**2)/tp**2 + mu**2/rp**2)
    # The midpoint of the two positions in the flat fiducial coordinates
    # lies at the fiducial radial distance at the effective sample redshift.
    d = radial(z, True)
    plus = np.sqrt(d*d+s*s/4+d*s*mu)
    minus = np.sqrt(d*d+s*s/4-d*s*mu)
    cosine = (d*d-s*s/4)/(plus*minus)
    chi_p = np.sqrt(W)*radial(invert_fid(plus, z))
    chi_m = np.sqrt(W)*radial(invert_fid(minus, z))
    h = (np.sin((chi_p-chi_m)/2)**2
         + np.sin(chi_p)*np.sin(chi_m)*(1-cosine)/2)
    return 2*np.arcsin(np.sqrt(h))/np.sqrt(W)


def predict(z, midpoint=False, order=12):
    u, a = nodes(order)
    mu, b = nodes(order)
    s = CENTRE[:, None, None] + 5*(u[None, :, None]-0.5)
    weights = a[None, :, None]*s**2
    weights /= np.sum(weights, axis=1, keepdims=True)
    weights = weights*b[None, None, :]
    x = separation(s, mu[None, None, :], z, midpoint)
    ang = x*np.sqrt(W)
    modes = np.sinc(ang[..., None]*(DEGREE+1)/np.pi) / np.sinc(ang[..., None]/np.pi)
    profile = np.stack([modes @ POWER, *[(x-1)**i for i in range(4)]], axis=-1)
    projected = [np.einsum('ijk,ijkl->il', weights*kernel, profile)
                 for kernel in [1, 2.5*(3*mu**2-1)]]
    assert np.max(np.abs(projected[0][:, 1]-1)) < 1e-12
    assert np.max(np.abs(projected[1][:, 1])) < 1e-12
    return np.vstack(projected)


def chisquare(vector, covariance):
    return vector @ np.linalg.solve(covariance, vector)


def gls_map(design, cov):
    d = np.linalg.solve(cov, design)
    return np.linalg.solve(design.T @ d, d.T)


def compare(data, model, lower=50, upper=145):
    m, q, cov = data
    i = np.flatnonzero((CENTRE > lower) & (CENTRE < upper))
    s = CENTRE[i]
    indices = np.r_[i, i+24]
    cov = cov[np.ix_(indices, indices)]
    count = len(i)
    cm = cov[:count, :count]
    pm, pq = model[i], model[i+24]
    fm, fq = pm[:, 0], pq[:, 0]
    dm, dq = pm[:, 1:], pq[:, 1:]
    # Estimate the isotropic trend ONLY with the monopole.
    L = gls_map(dm, cm)
    assert np.max(np.abs(L @ dm - np.eye(4))) < 1e-9
    alpha = L @ (m[i]-fm)
    mono = fm + dm @ alpha
    quad = fq + dq @ alpha
    residual = q[i]-quad
    # Cancel any true cubic and propagate the full joint noise.
    projection = np.column_stack((-dq @ L, np.eye(count)))
    assert np.max(np.abs(projection @ np.vstack([dm, dq]))) < 1e-9
    cr = projection @ cov @ projection.T
    np.linalg.cholesky(cr)

    weights = -s**2/count
    summary = weights @ residual
    sigma = np.sqrt(weights @ cr @ weights)
    # Diagnostic controls, each fitted separately to the angular residual.
    trend = np.vander((s-100)/50, 4, increasing=True)
    inv = -s[:, None]**(-2)
    offset = gls_map(inv, cr)
    inv_amp = (offset @ residual).item()
    inv_error = np.sqrt((offset @ cr @ offset.T).item())
    fit = lambda design: chisquare(residual - design @ (gls_map(design, cr) @ residual), cr)
    return dict(count=count, obs=weights @ q[i], fixed=weights @ fq,
                model=weights @ quad, missed=summary, err=sigma, pull=summary/sigma,
                cm=chisquare(m[i]-mono, cm), cq=chisquare(residual, cr),
                trend=fit(trend), inv=fit(inv), inv_amp=inv_amp, inv_err=inv_error,
                mono=mono, quad=quad, alpha=alpha, cr=cr, i=i, w=weights @ dq @ L)


def spectrum_envelope(z, result, data):
    """Common log-slope cap for any positive isotropic spectrum, including
    leakage from the monopole nuisance fit. No upper harmonic cut."""
    m, q, _ = data
    i, w = result["i"], result["w"]
    s = CENTRE[i]
    t = -s**2/len(i)
    sp, sh = rulers(z)
    assert sp > sh and np.sqrt(W)*145/sh < 0.0005
    assert (np.sqrt(1.25)+0.0005**2/3)/(1-0.0005**2/6) < 1.12
    assert abs(w.sum()) < 1e-9
    # E[log s] in each bin with the same s^2 averaging as predict().
    edges = np.arange(50., 146., 5.)
    g = edges**3*(np.log(edges) - 1/3)
    mean_log = np.diff(g)/np.diff(edges**3)
    slope = 1.12
    cap_quad = np.sum(abs(t))*slope*((sp/sh)**2-1)/3
    cap_mono = slope*(np.abs(np.cumsum(w)[:-1]) @ np.diff(mean_log)) + abs(w.sum())
    cap = cap_quad + cap_mono
    observed = t @ q[i] - w @ m[i]
    p = sum(POWER)
    # Separate rms optical allowances for the three degrees and for any mix.
    assert 10/(3*np.sqrt(3)) < 1.925
    norm = 1.925*np.sum(abs(t))+np.sum(abs(w))
    opt = norm*p*(2*4e-8+(4e-8)**2)
    any_opt = norm*p*(2*0.00046+0.00046**2)
    assert opt < 0.00004 and any_opt < 0.46
    print(f"Trend-free data={observed:.6f}   quad cap/V={cap_quad:.6f}   "
          f"mono leakage cap/V={cap_mono:.6f}")
    print(f"Any frozen isotropic spectrum at variance {p:.6f}: "
          f"cap={cap*p:.6f}   gap/error={(observed-cap*p)/result['err']:.4f}")
    print(f"Variance necessary for central value={observed/cap:.6f}   "
          f"specific three-mode optical cap={opt:.8f}")
    print(f"Any standing spectrum incl. optics at V={p:.6f}: cap={cap*p+any_opt:.6f}   "
          f"gap/error={(observed-cap*p-any_opt)/result['err']:.4f}   "
          f"central value needs V >= {observed/(cap+any_opt/p):.6f}")


def report():
    print("Satpathy et al., pre-reconstruction, isotropic frozen spectrum")
    print("Three survey slices overlap. Do not sum them.")
    print("T is minus the equal-bin average of s_center^2 times xi_2.")
    print("Alternative nuisance models fit the quadrupole residual separately.")
    for z, raw in read_data():
        print(f"\nz_eff={z:.2f}  s_perp={rulers(z)[0]:.6f}  s_parallel={rulers(z)[1]:.6f}")
        data = compress(raw)
        model = predict(z)
        result = compare(data, model)
        refined = predict(z, order=24)
        difference = np.max(np.abs(model-refined))
        assert difference < 1e-11
        print("Max change 12 vs 24 Gauss nodes per direction below 1e-11.")
        print("Main 50 to 145  T_obs={obs:.5f}  T_fossil={fixed:.5f}  "
              "T_with_trend={model:.5f}".format(**result))
        print("T residual={missed:.5f} +/- {err:.5f}   ratio={pull:.5f}".format(**result))
        print("Covariance distances squared: mono (15)={cm:.4f}   angular (19)={cq:.4f}   "
              "angular + cubic (15)={trend:.4f}".format(**result))
        print("Angular + inverse square (18)={inv:.4f}    A={inv_amp:.5f} +/- "
              "{inv_err:.5f} for -A/s^2".format(**result))
        print("Fitted coefficients from pre-reconstruction monopole:",
              " ".join(f"{c:.8g}" for c in result["alpha"]))
        spectrum_envelope(z, result, data)
        print("Sensitivity              bins  T_obs   T_model  T_error  ratio  angular distance^2")
        for label, out in [
            ("finite pair midpoint", compare(data, predict(z, midpoint=True))),
            ("row shift -1", compare(compress(raw, -1), model)),
            ("row shift +1", compare(compress(raw, 1), model)),
            ("equal row weights", compare(compress(raw, equal=True), model)),
            ("75 to 145", compare(data, model, lower=75)),
            ("25 to 145", compare(data, model, lower=25)),
        ]:
            print(f"{label:<25}" + "{count:3d} {obs:8.3f} {model:8.3f} "
                  "{err:8.3f} {pull:7.3f} {cq:10.3f}".format(**out))
        print("s      mono_data   mono_pred   quad_data   quad_pred   quad_sigma_residual")
        for j, i in enumerate(result["i"]):
            print(f"{CENTRE[i]:5.1f}  {data[0][i]: .7f}  {result['mono'][j]: .7f}  "
                  f"{data[1][i]: .7f}  {result['quad'][j]: .7f}  "
                  f"{np.sqrt(result['cr'][j,j]):.7f}")
    print("\nChecks passed. Nominal covariance only, no survey likelihood.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the assertions are enabled.")
    report()
