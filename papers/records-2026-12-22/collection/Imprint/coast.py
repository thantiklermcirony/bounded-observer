"""Coast.md. Python 3, NumPy and SciPy. Uses the adjacent offline DR12 extracts."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import quad
from scipy.special import jv, eval_legendre, erf, erfc

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"Origin"))
from power import A, C, Y, y, SCALE, H2, survey as m

T = Y/y
h = Y*np.sqrt(H2)/(SCALE*y**2)
k = m.CENTRES[2:10]
raw = [m.read(cap) for cap in m.CAPS]
survey = [m.unpack(r, "linear") for r in raw]
data = [m.subband(r, .02, .10) for r in survey]


def q(s):
    return s/np.sqrt(1-(s/T)**2)


def travel_per_s(s, shift=0):
    def integrand(z):
        return z/Y/np.sqrt((A+C*(1+shift)*z**3)*(1+(s/Y)**2*(z**2-y**2)))
    return quad(integrand, y, Y, epsabs=1e-12, epsrel=1e-11)[0]


def length(s):
    return s*travel_per_s(s)


def lower(s):
    # Lower sum, including background uncertainty. Each numerator evaluated
    # at the left endpoint and each positive denominator at the right.
    z = np.geomspace(y, Y, 8193)
    return s/Y*np.sum(np.diff(z)*z[:-1]/np.sqrt(
        (A+C*1.00003*z[1:]**3)*(1+(s/Y)**2*(z[1:]**2-y**2))))


def bounds():
    print("T %.5f  scale %.6f  h %.7f  L'(0) %.8f  light distance upper %.6f" %
          (T, SCALE, h, travel_per_s(0), T*travel_per_s(T, -.00003)))
    for s in (3.34, 2.28):
        g = np.hypot(1, q(s))
        x = 1.5
        p = erf(x*np.sqrt(1.5))-np.sqrt(6/np.pi)*x*np.exp(-1.5*x*x)
        p *= .5*erfc(x/(np.sqrt(2)*.447*k[0]*SCALE*lower(x*s)))
        print("s %.2f  q %.6f  gamma %.6f  speed %.6f  L %.6f  Llow %.6f  "
              "Llow(1.5s) %.6f  formal Gaussian fold fraction >= %.6f" %
              (s, q(s), g, q(s)/g, length(s), lower(s), lower(x*s), p))
    top = 0.
    prev = 0.
    for s in np.geomspace(1, T, 250):
        fac = 1.1 if not prev else min(1.1, np.hypot(1, 1/(1.5*lower(prev))))
        bound = fac*s/lower(s)-.014*(np.hypot(1, prev)-1)
        top = max(top, bound)
        prev = s
    print("isotropic current envelope intercept <= %.7f  capped <= %.6f" %
          (top, 1.1*31.2/lower(31.2)))
    assert top < 8 and 1.1*31.2/lower(31.2) < 3.66


def shared():
    cov = np.linalg.inv(sum(np.linalg.inv(v) for _, v in data))
    d = (cov@sum(np.linalg.solve(v, r.ravel()) for r, v in data)).reshape(3, -1)
    _, t = m.at_r(m.objective((d, cov)), 1.)
    beta = m.ratio(t)
    amps, _ = m.direct_fit((d, cov), t, 1.)
    pg = amps/(1+2*beta/3+beta**2/5)
    print("joint beta %.9f" % beta)
    print("k     ", " ".join("%.3f" % u for u in k))
    print("P_g   ", " ".join("%.3f" % u for u in pg))
    assert min(pg) > 0
    return beta, pg


def grid(nodes, n):
    x, w = np.polynomial.legendre.leggauss(n)
    return tuple(np.ravel(v) for v in
                 (nodes[:-1, None]+(x+1)*np.diff(nodes)[:, None]/2, w*np.diff(nodes)[:, None]/2))


def project(ang, mu, w):
    return np.array([ang@((2*l+1)*w*eval_legendre(l, mu)/2) for l in (0, 2, 4, 6)])


def waves(beta, pg, n):
    print("quadrature order", n)
    nodes = np.r_[.015, k, .105]
    p = np.r_[0., pg, 0.]
    r, wr = grid(nodes, n)
    masses = r**2*np.interp(r, nodes, p)*wr/(2*np.pi**2)
    a = np.sqrt(2*masses.sum())
    masses /= masses.sum()
    e = a*beta
    sb = e*h/nodes
    slope = e*h*SCALE
    assert 0 < a < 1 and 0 < e < 1 and sb.max() < 31.2
    print("a %.9f  e %.9f  S peak range %.6f to %.6f  terminal speed <= %.7f" %
          (a, e, sb.min(), sb.max(), sb.max()/T))
    print("b S_peak %.6f  b S_peak L'(0) %.6f  peak displacements %.6f to %.6f" %
          (slope, slope*travel_per_s(0), length(sb.min()), length(sb.max())))
    print("current needed %.7f  minimum isotropic mean gamma %.5f  minimum TV %.7f" %
          (slope/2, 1+(slope/2-8)/.014, (slope/2-3.66)/(2*slope)))
    # Symmetry eliminates the cosine loading for every even function of S.
    theta, wt = grid(np.array([0., np.pi/2]), n)
    wt *= 2/np.pi
    s = (e*h/r[:, None])*np.sin(theta)
    gamma = np.hypot(1, q(s))
    E = masses@gamma@wt
    w_i = (1-masses@(1/gamma)@wt/E)/3
    band = (r >= k[0]) & (r <= k[-1])
    band_rms = np.sqrt(masses[band]@(s[band]**2)@wt)
    print("rms S band %.8f full %.8f  mean gamma %.9f  w_i %.8f  "
          "rest fraction for 3e-5 kinetic excess %.9g" %
          (band_rms, np.sqrt(masses@(s*s)@wt), E, w_i, 3e-5/(E-1)))
    mu, wm = np.polynomial.legendre.leggauss(n)
    eps = e*mu**2
    linear = np.interp(m.FINE, nodes, p)[:, None]*(1+beta*mu**2)**2
    exact = np.zeros_like(linear)
    for j in range(1, 1+int(m.FINE.max()/nodes[0])):
        fac = (2*(1+a/eps)*jv(j, j*eps)/a)**2/j**3
        exact += np.interp(m.FINE/j, nodes, p, left=0, right=0)[:, None]*fac
    values = [E, w_i]
    for tag, angular in (("first", linear), ("mapped", exact)):
        pred = project(angular, mu, wm)
        ix = (m.FINE >= k[0]) & (m.FINE <= k[-1])
        print(tag, "max |P6/P0| in band %.8f" % np.max(np.abs(pred[3, ix]/pred[0, ix])))
        for cap, rr, sys_, (d, cov) in zip(m.CAPS, raw, survey, data):
            # Apply the same forward survey response and 25-node recovery.
            est = np.linalg.solve(sys_[4], rr[2]@pred[:3].ravel()).reshape(3, -1)[:, 2:10]
            diff = (d-est).ravel()
            score = diff@np.linalg.solve(cov, diff)
            print(cap, tag, "squared distance %.8f" % score)
            values.append(score)
            assert score < 36
    return np.array(values)


if __name__ == "__main__":
    bounds()
    beta, pg = shared()
    low = waves(beta, pg, 48)
    high = waves(beta, pg, 96)
    assert np.max(np.abs(high-low)) < 1e-9
    print("largest change in mean gamma, pressure ratio or scores below 1e-9")
