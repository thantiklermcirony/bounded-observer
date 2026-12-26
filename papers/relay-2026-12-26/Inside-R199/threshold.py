"""R199. Synthetic checks of the contact bounds and two countermodels."""
from math import sqrt, hypot
import numpy as np


def bounds():
    # In units m=Q(n)=1 both endpoint examples have zero drift.
    for radius in (0.25, 1., 10., 100.):
        lo, hi = radius / hypot(1, radius), hypot(1, radius) / radius
        rfast = lo / sqrt(1 - lo**2)
        rslow = 2 / sqrt(hi**2 - 1)
        assert abs(rfast / radius - 1) < 1.e-10
        assert abs(rslow / (2*radius) - 1) < 1.e-10
        print(f"R/m={radius:g}. Allowed ratio [{lo:.8f}, {hi:.8f}]. "
              f"Endpoint contacts {rfast:.4f} charged and {rslow:.4f} neutral.")
    rng = np.random.default_rng(211)
    for _ in range(500):
        m, q = rng.uniform(0.3, 2., 2)
        ell = q + rng.uniform(0.05, 2.)
        delta = ell**2 - q**2
        t0 = 2*m/sqrt(delta)
        t = t0 + rng.uniform(0.0001, .1)
        gap = ell*t - hypot(2*m, q*t)
        assert 0 < gap and abs(gap - delta*(t*t - t0*t0)
                               / (ell*t + hypot(2*m, q*t))) < 1.e-12
        assert abs(ell - q*q*t0/hypot(2*m, q*t0) - delta/ell) < 1.e-12
    print("500 pair contacts. Exact deficits and slope jumps checked.")


def off_axis():
    # Q(p) = norm(C p). h(p)-d.p = max_i tau_i |(C p)_i|.
    # The velocity body in transformed coordinates is a weighted octahedron.
    C = np.array([[1., .4, -.2], [.1, 1.5, .2], [.2, .2, .9]])
    A = C.T @ C
    tau = np.array([.65, .71, .82])
    d = C.T @ np.array([.02, -.05, .01])
    m = 1.3
    E = lambda p: d@p + sqrt(m*m + p@A@p)
    h = lambda u: d@u + np.max(tau*np.abs(C@u))
    gauge = lambda v: np.sum(np.abs(np.linalg.solve(C.T, v-d))/tau)
    rng = np.random.default_rng(200)
    z = np.vstack([rng.normal(size=(300, 3)), np.eye(3), -np.eye(3)])
    z /= np.linalg.norm(z, axis=1)[:, None]
    eps = .03
    for y in z:
        lam = 1 / np.sum(np.abs(y)/tau)
        t = m*lam/sqrt(1-lam**2)
        p = np.linalg.solve(C, t*y)
        u = np.linalg.solve(C, np.where(y != 0, np.sign(y), .5)/tau)
        S = sqrt(m*m + p@A@p)
        vel = lambda x: d + A@x / sqrt(m*m + x@A@x)
        assert gauge(d) < 1 and gauge(vel(.99*p)) < 1 < gauge(vel(1.01*p))
        assert abs(gauge(vel(p))-1) < 1.e-12
        assert abs(h(u) - vel(p)@u) < 1.e-12
        # An off-axis supporting ray, including nonunique normals at vertices.
        assert np.linalg.norm(np.cross(p,u)) > 1.e-10
        b, c = u@A@p/S, u@A@u
        gap = E(p+eps*u)-E(p)-eps*h(u)
        den = sqrt(S*S+2*S*b*eps+c*eps**2) + S + b*eps
        assert gap > 0 and abs(gap-(c-b*b)*eps**2/den) < 1.e-12
    print(f"{len(z)} off-axis first contacts including 6 vertices. "
          "Positive second-order deficits checked.")


nodes, weights = np.polynomial.legendre.leggauss(96)


def integral(func, a, b):
    half = np.asarray((b-a)/2)
    return half*np.sum(weights*func(a + half[..., None]*(1+nodes)), axis=-1)


def smooth():
    # A smooth earlier bend. f'(r) is E'(r) below a and one above b.
    a, b = .1, .25
    rstar = 1/(2*sqrt(3))
    assert b < rstar
    def f(r):
        def deriv(x):
            u = np.clip((x-a)/(b-a), 1.e-10, 1-1.e-10)
            L, R = np.exp(-1/u), np.exp(-1/(1-u))
            return (L + R * 4*x/np.sqrt(1+4*x*x))/(L+R)
        edge = np.clip(r, a, b)
        return (np.sqrt(1+4*np.minimum(r, a)**2)
                + integral(deriv, a, edge) + np.maximum(r-b, 0))

    # Vectorized inputs. Keep quadrature node axis last.
    r = np.linspace(0., 2., 2049)
    values = f(r)
    assert np.max(np.abs(values[r <= a]-np.sqrt(1+4*r[r <= a]**2))) < 1.e-12
    assert np.min(np.diff(values, 2)) > -1.e-12
    assert np.max(np.diff(values)/np.diff(r)) < 1+1.e-11
    assert np.min(values-r) > 0

    def floor(q, p):
        k = np.maximum(1, np.abs(q))
        return np.where(q == 0, np.abs(p), k*f(np.abs(p)/k))
    rng = np.random.default_rng(229)
    j, k = rng.integers(-3, 4, (2, 6000))
    p, v = rng.normal(size=(2, 6000))
    assert np.max(floor(j+k,p+v)-floor(j,p)-floor(k,v)) < 1.e-11
    print(f"Smooth earlier bend. f(1)={f(np.array([1.]))[0]:.7f}, "
          f"raw E(1)={sqrt(5):.7f}. 6000 composition checks passed.")


def edge():
    # Integrated spectral mass x^alpha on [0,1], alpha=1/2. Split scaled
    # integral at one and invert the tail to keep both intervals compact.
    for eta in (1.e-2, 1.e-4, 1.e-6):
        weight = sqrt(eta)*(integral(lambda x: 1/(1+x**4), 0, 1)
                            + integral(lambda x: x*x/(1+x**4), sqrt(eta), 1))
        assert .5*sqrt(eta) < weight < 1.12*sqrt(eta)
        print(f"eta={eta:.0e}. Atom score {weight:.7f}. "
              f"Inverse return at most {eta/weight:.7f}.")


if __name__ == "__main__":
    bounds()
    off_axis()
    smooth()
    edge()
