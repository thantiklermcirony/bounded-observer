"""Power.md. Offline DR12 comparison, Python 3, NumPy and SciPy."""
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, least_squares, minimize
from scipy.stats import t as student

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"Selection"))
import multipoles as survey


A, C, Y, y = .00080594, .00034124, 10600, 1.61
H2 = A+C*y**3
KSTAR = .05
SCALE = (101.021839**2*100.516238)**(1/3)
TEST = (4., 1., -.5825757)
UNIT = 1e4


def cold():
    def rhs(loga, p):
        return -p + 1.5*(1-p)/(1+A/C*np.exp(3*loga))
    sol = solve_ivp(rhs, [-np.log(Y), -np.log(y)], [.6], rtol=1e-11, atol=1e-13)
    assert sol.success
    p = sol.y[0, -1]
    f = 1.5*C*y**3/H2*(1-p)/p
    velocity = (KSTAR*SCALE*y)**2/H2*(1-p)
    assert abs(f - .78182285) < 1e-7
    assert abs(velocity - f*2*(KSTAR*SCALE)**2*p/(3*C*y)) < 1e-8
    return p, f, velocity, KSTAR**3/(2*np.pi**2*velocity**2)


P, F, VEL, FACTOR = cold()


def sample(unpacked, lo=.02, hi=.10, noise=0):
    k = survey.CENTRES[(survey.CENTRES > lo) & (survey.CENTRES < hi)]
    d, cov = survey.subband(unpacked, lo, hi, noise)
    return k, d.ravel()/UNIT, cov/UNIT**2


def design(n):
    return np.kron([[1., 2/3, 1/5], [0., 4/3, 4/7], [0., 0., 8/35]], np.eye(n))


def common(data, tilt):
    """Coherent linear loading. Profile amplitude, then solve the stationary polynomial."""
    k, d, cov = data
    shape = (k/KSTAR)**tilt
    # At t=beta/(1+beta), [A,B,D] is amplitude times [(1-t)^2,t(1-t),t^2].
    J = design(len(k)) @ np.kron([[1., -2., 1.], [0., 1., -1.], [0., 0., 1.]],
                                 shape[:, None])
    W = np.linalg.solve(cov, J)
    dot = np.polynomial.Polynomial(d @ W)
    G = J.T @ W
    norm = np.polynomial.Polynomial([sum(G[i, j] for i in range(3) for j in range(3)
                                         if i+j == p) for p in range(5)])
    stationary = 2*dot.deriv()*norm-dot*norm.deriv()
    roots = stationary.coef[:5]
    choices = [0., 1.] + [z.real for z in np.polynomial.polynomial.polyroots(roots)
                           if abs(z.imag) < 1e-7 and 0 < z.real < 1]
    t = max(choices, key=lambda x: max(dot(x), 0.)**2/norm(x))
    amp = max(0., dot(t)/norm(t))
    r = d-amp*(J @ [1., t, t*t])
    return r @ np.linalg.solve(cov, r), t/(1-t) if t < 1 else np.inf, amp*t*t*UNIT


def slope(data):
    return survey.minimum(lambda n: common(data, n)[0], -4., 6., 61)[1]


def deterministic(data, tilt):
    """One motion field, independent positive tracer loading at each node."""
    k, d, cov = data
    X = design(len(k))
    W = np.linalg.solve(np.linalg.cholesky(cov), np.eye(len(d)))
    root = (k/KSTAR)**(tilt/2)
    def residual(t):
        a, b = t[:-1], root*t[-1]
        return W @ (X @ np.r_[a*a, a*b, b*b]-d)
    def fit(guess):
        init = np.r_[np.sqrt(d[:len(k)]), guess]
        return least_squares(residual, init, bounds=(0., np.inf),
                             ftol=1e-12, gtol=1e-12, xtol=1e-12)
    results = [fit(v) for v in (.1, .5, 1.)]
    best = min(results, key=lambda result: result.cost)
    assert best.success
    bias = F*best.x[:-1]/(root*best.x[-1])
    return 2*best.cost, best.x[-1]**2*UNIT, bias.min(), bias.max()


def flexible(data, tilt):
    """PSD fit. Return independent lower and upper bounds on the squared distance."""
    k, d, cov = data
    n = len(k)
    X = design(n)
    root = (k/KSTAR)**(tilt/2)
    # A_i=a_i, B_i=c_i*root_i, D_i=h*root_i^2, with a_i*h >= c_i^2.
    Z = np.column_stack([X[:, :n], X[:, n:2*n]*root, X[:, 2*n:] @ (root**2)])
    inv = np.linalg.inv(cov)
    def grad(t):
        return Z.T @ inv @ (Z @ t-d)
    def score(t):
        r = Z @ t-d
        return r @ inv @ r
    def constraint(t):
        return t[:n]*t[-1] - t[n:2*n]**2
    def jac(t):
        return np.column_stack([t[-1]*np.eye(n), -2*np.diag(t[n:2*n]), t[:n]])
    result = minimize(lambda t: score(t)/100, np.r_[d[:n], np.zeros(n), .25],
                      jac=lambda t: grad(t)/50, method="SLSQP",
                      bounds=[(0, None)]*n+[(None, None)]*n+[(0, None)],
                      constraints={"type": "ineq", "fun": constraint, "jac": jac},
                      options={"ftol": 1e-13, "maxiter": 1000})
    t = result.x.copy()
    assert t[-1] > 0
    t[:n] = np.maximum(t[:n], t[n:2*n]**2/t[-1]) + 1e-12
    assert constraint(t).min() >= 0
    upper = score(t)
    # Force a supporting linear functional into the dual cone. No assumption
    # of convergence of the primal optimizer enters the resulting lower bound.
    u = inv @ (Z @ t-d)
    dual = Z.T @ u
    a, c = np.maximum(dual[:n], 1e-6), dual[n:2*n]
    h = max(dual[-1], sum(c*c/(4*a))) + 1e-8
    u += np.linalg.lstsq(Z.T, np.r_[a, c, h]-dual, rcond=None)[0]
    dual = Z.T @ u
    assert dual[:n].min() > 0
    assert dual[-1] >= sum(dual[n:2*n]**2/(4*dual[:n]))
    lower = min(u @ d, 0.)**2/(u @ cov @ u)
    assert -.00001 < upper-lower < .001
    return lower, upper, t[-1]*UNIT


def pivot(data):
    """Free node amplitudes with one coherent beta. No power-law assumption."""
    k, d, cov = data
    n = len(k)
    weights = .5*(np.abs(k-KSTAR) < .006)
    assert np.isclose(weights.sum(), 1.) and abs(weights @ k-KSTAR) < 1e-12
    inv = np.linalg.inv(cov)
    def stats(t):
        u = survey.angular(t, 1.)
        X = np.kron(u[:, None], np.eye(n))
        ca = np.linalg.inv(X.T @ inv @ X)
        a = ca @ X.T @ inv @ d
        r = X @ a - d
        velocity = 35*u[-1]/8
        h = weights*velocity
        return r @ inv @ r, a*velocity, np.sqrt(h @ ca @ h)
    q, topt = survey.minimum(lambda t: stats(t)[0], 0., 1.)
    amp = stats(topt)[1]*UNIT
    assert amp.min() > 0
    ends = []
    for level in (1., 3.84):
        def excess(t):
            return stats(t)[0]-q-level
        left, right = brentq(excess, 0., topt), brentq(excess, topt, 1.)
        def edge(t, sgn):
            value, a, sd = stats(t)
            return sgn*(weights @ a) - sd*np.sqrt(max(0., q+level-value))
        lo = survey.minimum(lambda t: edge(t, 1), left, right)[0]
        hi = -survey.minimum(lambda t: edge(t, -1), left, right)[0]
        ends.extend([lo*UNIT,hi*UNIT])
    return q, topt/(1-topt), amp, weights @ amp, np.array(ends)


def fourth_only(data, tilt=None):
    k, d, cov = data
    c = cov[2*len(k):, 2*len(k):]
    if tilt is None:
        weights = (35/8)*.5*(np.abs(k-KSTAR)<.006)
    else:
        template = 8/35*(k/KSTAR)**tilt
        weights = np.linalg.solve(c, template)
        weights /= template @ weights
    value = weights @ d[2*len(k):]*UNIT
    sigma = np.sqrt(weights @ c @ weights)*UNIT
    return value, sigma, (value + student.ppf(.95, 2047)*sigma)*FACTOR


def ceiling(data, verbose=True):
    """Deterministic fit-radius test. Arbitrary PSD loading and velocity shape."""
    k, d, cov = data
    n = len(k)
    angular = d[n:]
    w = np.linalg.solve(cov[n:, n:], angular)
    q0 = angular @ w
    zero_fit = d[:n]-cov[:n, n:] @ w
    assert zero_fit.min() > 0
    # Verify the full GLS zero-velocity fit, allowing a free nonnegative
    # tracer power at every node.
    r = d-np.r_[zero_fit, np.zeros(2*n)]
    assert abs(q0-r @ np.linalg.solve(cov, r)) < 1e-8
    # At fixed maximum rms, D_i <= g_i * rms^2 in rescaled power units.
    g = k/KSTAR/(FACTOR*UNIT)
    L = np.kron([[1., -.5, 3/8]], np.eye(n))
    sigma = np.sqrt(np.diag(L @ cov @ L.T))
    def coeffs(q):
        a = L @ d + np.sqrt(q)*sigma
        assert a.min() > 0
        lin = np.sum(4/3 * np.abs(w[:n]) * np.sqrt(a*g))
        quad = np.maximum(0., 4/7*w[:n]+8/35*w[n:]) @ g
        return lin, quad
    def required(q):
        lin, quad = coeffs(q)
        gap = max(0., q0-np.sqrt(q0*q))
        return 2*gap/(lin+np.sqrt(lin*lin + 4*quad*gap))
    lin, quad = coeffs(q0)
    def lower(e):
        return max(0., q0-lin*e-quad*e*e)**2 / q0
    if verbose:
        print("Free PSD loading, no assumed velocity shape")
        print(f"Q0={q0:.10f}   Qmin with rms<=1e-13 in [{lower(1e-13):.10f}, {q0:.10f}]")
        print(f"Ceiling coefficients at Q0: linear={lin:.9g} quadratic={quad:.9g}")
        for q in (24., 36., 48.):
            a, b = coeffs(q)
            h = required(q)
            assert abs(q0-np.sqrt(q0*q)-a*h-b*h*h) < 1e-8
            print(f"Q <= {q:.0f}   max rms >= {h:.9g}   linear={a:.8g} quadratic={b:.8g}")
    return q0, lower(1e-13), required(36.)


def report():
    print("Cold growing solution, z=0.61, k*=0.05 h/Mpc")
    print(f"p={P:.10f} f={F:.10f} sV={SCALE:.8f} k0*={KSTAR*SCALE:.9f}")
    print(f"|velocity/Ag|={VEL:.6f}  Delta^2_Ag per Pvelocity={FACTOR:.10g}")
    for cap in survey.CAPS:
        raw = survey.read(cap)
        main = survey.unpack(raw, "linear")
        data = sample(main)
        k = data[0]
        nfit = slope(data)
        print(f"\n{cap.upper()}")
        print("n            Q_common   beta    Pvel*    Q_det   b_min b_max    "
              "Q_PSD_lo   Q_PSD_hi   Pvel_PSD*  P4only_95_D2")
        for n in (*TEST, nfit):
            qc, b, amp = common(data, n)
            qd, _, bmin, bmax = deterministic(data, n)
            lb, ub, best = flexible(data, n)
            assert lb < qd+.001 and qd < qc+.001
            print(f"{n:11.7f} {qc:9.3f} {b:.4f} {amp:8.2f} {qd:8.3f} "
                  f"{bmin:6.3f} {bmax:6.3f} {lb:10.6f} {ub:10.6f} {best:10.2f} "
                  f"{fourth_only(data, n)[2]:.6g}")
        q, beta, amp, pvel, interval = pivot(data)
        print(f"Free node shape coherent Q={q:.5f} beta={beta:.6f} bias={F/beta:.6f}")
        print(f"Pvel*={pvel:.5f}   D2*={FACTOR*pvel:.8g}   D*={np.sqrt(FACTOR*pvel):.8g}")
        print("D2* profile endpoints at delta Q=1 then 3.84:",
              " ".join(f"{v:.8g}" for v in interval*FACTOR))
        v, sd, limit = fourth_only(data)
        print(f"P4-only free shape Pvel*={v:.3f} +/- {sd:.3f}; 95% D2* upper={limit:.9g}")
        print("k         Pvelocity      D2_Ag      D2_early_potential")
        for kn, a in zip(k, amp):
            d2 = FACTOR*a*KSTAR/kn
            print(f"{kn:.3f} {a:14.4f} {d2:14.7g} {d2*.36:14.7g}")
        print("Transfer amplitude ratio from k=0.025 to 0.095")
        for n in TEST:
            print(f"n={n:.7f} {np.sqrt((amp[-1]/amp[0])*(k[0]/k[-1])**n):.7f}")
        ceiling(data)
        print("case         n_fit   Q_fit   Q4    Q1   Qred   free_D2*    Qlow_1e-13   minmax_rms_Q36")
        for mode, low, high, noise in [
            ("linear",.02,.10,0.), ("linear",.03,.10,0.), ("linear",.02,.08,0.),
            ("linear",.02,.12,0.), ("linear",.02,.10,-.2), ("linear",.02,.10,.2),
            ("steps",.02,.10,0.), ("flat tail",.02,.10,0.), ("AP",.02,.10,0.),
        ]:
            alternative = sample(main if mode=="linear" else survey.unpack(raw,mode),
                                 low, high, noise)
            label = mode if mode != "linear" else f"{low:.2f}-{high:.2f}"
            if noise:
                label = f"N/SN={noise:+.1f}"
            b = slope(alternative)
            qs = [common(alternative, n)[0] for n in (b,*TEST)]
            _, qlow, need = ceiling(alternative, False)
            print(f"{label:11} {b:7.4f} "+" ".join(f"{x:8.2f}" for x in qs)
                  +f" {pivot(alternative)[3]*FACTOR:.7g} {qlow:.6f} {need:.7g}")
    print("\nAll checks passed. Distances use mock covariance without tail calibration.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the assertions are enabled.")
    report()
