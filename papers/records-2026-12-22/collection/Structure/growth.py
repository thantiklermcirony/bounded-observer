"""SDSS growth test for a fixed pressureless GR reference. No network access."""
from pathlib import Path
import math
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import block_diag
from scipy.stats import chi2

A, C, w = 0.00080594, 0.00034124, 1e-7


def load_sdss():
    text = Path(__file__).with_name("sdss.txt").read_text(encoding="utf-8")
    data = {}
    for section in text.split("## sdss_")[1:]:
        name, rows = section.strip().split("\n", 1)
        data[name] = rows.splitlines()

    def values(name):
        return np.loadtxt(data[name])

    def matrix(name):
        return np.loadtxt(data[name], usecols=(0, 1))

    rows, blocks = [], []
    for name, ext in [("DR12_LRG_FSBAO_DMDHfs8", ".txt"),
                      ("DR16_LRG_v12_baoFS", ".txt"),
                      ("DR16_QSO_FS_2pcf_pk_combined_JH_RN_v7d2", ".dat")]:
        rows.extend(data[name + ext])
        blocks.append(values(name + "_covtot" + ext))
    assert [r.split()[-1] for r in rows] == ["DM_over_rs", "DH_over_rs", "f_sigma8"] * 4
    redshift, joint = np.loadtxt(rows, usecols=(0, 1)).T
    joint_cov = block_diag(*blocks)

    zs, rsd = matrix("DR12_LRG_FS_fs8.txt").T
    z3, r3, s3 = values("DR16_LRG_rsd.dataset")
    z4, r4, s4 = values("DR16_QSO_rsd.dataset")
    z = np.r_[zs, z3, z4]
    assert np.array_equal(z.repeat(3), redshift)
    cov = block_diag(values("DR12_LRG_FS_fs8_covtot.txt"), s3**2, s4**2)
    for V in [cov, joint_cov]:
        assert np.array_equal(V, V.T)
        np.linalg.cholesky(V)
    return z, np.r_[rsd, r3, r4], cov, joint, joint_cov


def E(a):
    return math.sqrt(A + C/a**3)


def omega(a):
    return C/(A*a**3 + C)


def growing(a):
    # Heath growing solution and its log-scale-factor derivative, before normalization.
    integral = quad(lambda t: (t/(A*t**3+C))**1.5, 0, a,
                    epsrel=1e-12, epsabs=1e-12)[0]
    d = 2.5*C*E(a)*integral
    return d, -1.5*omega(a)*d + 2.5*C/(a*E(a))**2


def predictions(z):
    a = 1/(1+z)
    D, g = np.array([growing(t) for t in a]).T/growing(1.)[0]

    def rhs(x, y):
        d, v = y
        m = 1.5*omega(math.exp(x))
        return v, m*d - (2-m)*v

    # Independent evolution seeded with the dust growing mode inside the stated interval.
    ai = .001
    sol = solve_ivp(rhs, (math.log(ai), 0.), (ai, ai), method="DOP853",
                    dense_output=True, rtol=1e-12, atol=1e-14)
    assert sol.success
    assert np.max(abs(sol.sol(np.log(a))/sol.y[0, -1]-[D, g])) < 1e-10
    D_H = np.array([1/E(t) for t in a])
    chi = np.array([quad(lambda y: 1/E(1/(1+y)), 0, t)[0] for t in z])
    D_M = np.sin(math.sqrt(w)*chi)/math.sqrt(w)
    return D, g, np.column_stack([D_M, D_H]).ravel()


def score(residual, V):
    return residual @ np.linalg.solve(V, residual)


def profile(data, V, shape):
    wt = np.linalg.solve(V, shape)
    variance = 1/(shape @ wt)
    amplitude = variance*(data @ wt)
    return amplitude, math.sqrt(variance), score(data-amplitude*shape, V)


def show(label, n, result):
    amp, err, q = result
    print(f"{label:31s} {amp:.6f} +/- {err:.6f}   {q:9.5f} {n:2d} {chi2.sf(q,n):.5f}")


def quasar_test(data, cov, g):
    # Independent quasar block in the released covariance. Fit only the galaxies.
    assert not cov[:3,3].any()
    low = profile(data[:3], cov[:3,:3], g[:3])
    show("Galaxies only, pressureless", 2, low)
    pred, unc = g[-1]*low[0], g[-1]*low[1]
    err = math.sqrt(cov[-1,-1])
    combined = math.hypot(unc, err)
    pull = (data[-1]-pred)/combined
    assert abs(profile(data, cov, g)[2]-low[2]-pull**2) < 1e-10
    print(f"Quasar prediction {pred:.6f} +/- {unc:.6f}, comparison {data[-1]:.6f} +/- {err:.6f}")
    print(f"Combined error {combined:.6f}, pull {pull:+.5f}")


def main():
    z, rsd, V, full, W = load_sdss()
    D, g, dist = predictions(z)
    fit = profile(rsd, V, g)
    amp = fit[0]
    print(f"A={A} C={C} w={w} Omega_eff(1)={omega(1.):.8f}")
    print("Integral vs independent ODE for D and g at all bins: max abs < 1e-10")
    print("z       D         f         g         RSD       sigma     amp*g     D_M/rd    D_H/rd")
    for row in zip(z, D, g/D, g, rsd, np.sqrt(V.diagonal()), amp*g, *dist.reshape(-1,2).T):
        print("%5.3f  %.6f  %.6f  %.6f  %.6f  %.6f  %.6f  %8.5f  %8.5f" % row)
    print(f"DR12 RSD correlation={V[0,1]/math.sqrt(V[0,0]*V[1,1]):.6f}")
    print("RSD-only release                amplitude +/- error        chi2 df tail")
    show("Pressureless growth", 3, fit)
    show("Constant f*sigma8", 3, profile(rsd, V, np.ones(4)))
    show("f*sigma8 proportional to a", 3, profile(rsd, V, 1/(1+z)))

    quasar_test(rsd, V, g)
    print(f"Shape ratio g(1.48)/g(0.38)={g[3]/g[0]:.6f}")

    # Alternate compression of the same targets. Never add it to the first fit.
    f = np.arange(2, 12, 3)
    d = np.delete(np.arange(12), f)
    Vdd, Vff, Vdf = W[np.ix_(d,d)], W[np.ix_(f,f)], W[np.ix_(d,f)]
    delta = full[d]-dist
    q = score(delta, Vdd)
    shift = Vdf.T @ np.linalg.solve(Vdd, delta)
    Vcond = Vff - Vdf.T @ np.linalg.solve(Vdd, Vdf)
    cond = profile(full[f]-shift, Vcond, g)
    residual = full.copy()
    residual[d] -= dist
    direction = np.zeros_like(full)
    direction[f] = g
    direct = profile(residual, W, direction)
    assert np.max(abs(np.array([cond[0], cond[1], q+cond[2]])-direct)) < 1e-10
    print("Joint compression of overlapping data, separate diagnostic")
    show("Growth marginal", 3, profile(full[f], Vff, g))
    print(f"Distances only: chi2={q:.5f} df=8 tail={chi2.sf(q,8):.5f}")
    show("Growth given distances", 3, cond)
    quasar_test(full[f]-shift, Vcond, g)
    show("All 12 coordinates", 11, direct)
    print("Block decomposition checked against direct GLS to 1e-10.")


if __name__ == "__main__":
    main()
