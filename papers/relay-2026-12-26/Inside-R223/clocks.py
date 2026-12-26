"""R223 Clocks.md. Synthetic tests of a pressure criterion. Python 3, NumPy.

Direct quadratures are diagnostics. They are not interval enclosures.
No data inputs or file writes.
"""
import numpy as np


def band(p, extra):
    """Three-dimensional E = sqrt(1+p.p) + extra*sqrt(4+p_1^2)."""
    x = p[0]
    s, r = np.sqrt(1 + p @ p), np.sqrt(4 + x*x)
    v = p/s
    v[0] += extra*x/r
    a = np.eye(3)/s - np.outer(p, p)/s**3
    a[0, 0] += 4*extra/r**3
    f = 1/s + 4*extra/r
    return v, a, f


def cold_axis(x, extra):
    """Fourth-jet prediction, with the first momentum axis longitudinal."""
    p = np.array([float(x), 0., 0.])
    v, A, f = band(p, extra)
    s, r = np.sqrt(1 + x*x), np.sqrt(4 + x*x)
    a, b = A[0, 0], A[1, 1]
    c111 = (-3*x/s**5 - 12*extra*x/r**5)/a**1.5
    c122 = -x/(s**3 * np.sqrt(a)*b)
    q1111 = ((12*x*x-3)/s**7 + extra*(48*x*x-48)/r**7)/a**2
    q1122 = (2*x*x-1)/(s**5*a*b)
    q = q1111 + 4*q1122 - 8/(s**3*b*b)
    c2 = c111**2 + 6*c122**2
    tr2 = (c111 + 2*c122)**2
    return v, A, f, f**2.5/np.sqrt(a*b*b), f*(-q/8+c2/12+tr2/8)


def scalar_identity(x, extra):
    """Independent finite differences of both sides in velocity variables."""
    v, A, f, _, coeff = cold_axis(x, extra)
    step = 0.0007

    def sample(i, j):
        goal = v + step*np.array([i, j, 0.])
        p = np.array([float(x), 0., 0.])
        for _ in range(6):
            w, a, _ = band(p, extra)
            p += np.linalg.solve(a, goal-w)
        w, a, g = band(p, extra)
        assert np.linalg.norm(w-goal) < 1e-13
        return np.array([g*g, np.log(g**2.5/np.sqrt(np.linalg.det(a)))])

    def yy(i):
        return (sample(i, 1)-2*sample(i, 0)+sample(i, -1))/step**2

    ax, ay = A[0, 0], A[1, 1]
    xx = (sample(1, 0)-2*sample(0, 0)+sample(-1, 0))/step**2
    dx = (sample(1, 0)-sample(-1, 0))/(2*step)
    rhs = 15/8-coeff + f/4*(ax*xx[1]+2*ay*yy(0)[1])-x*ax*dx[1]/2
    xxx = (sample(2, 0)-2*sample(1, 0)+2*sample(-1, 0)-sample(-2, 0))/(2*step**3)
    xyy = (yy(1)-yy(-1))/(2*step)
    lhs = (ax**3 * xxx[0]**2 + 6*ax*ay**2*xyy[0]**2)/(96*f)
    assert abs(lhs-rhs) < 2e-5, (lhs, rhs)
    if not extra:
        assert abs(lhs) < 1e-8
    return lhs, rhs


def pressure_axis(x, extra, beta, nodes, weights):
    # Transverse radial integral is analytic. Integrate the longitudinal
    # coordinate in units of the local Gaussian width.
    v, A, f, _, _ = cold_axis(x, extra)
    t = beta/f
    width = 16/np.sqrt(t*A[0, 0])
    y = x + width*nodes
    s = np.sqrt(1+y*y)
    en = s + extra*np.sqrt(4+y*y) - y*v[0]
    integrand = 2*np.pi*(s/t + 1/t**2)*np.exp(-t*(en-f))
    return f*(beta/(2*np.pi))**1.5 * width*(weights @ integrand)


def band_test(nodes, weights):
    for extra in (0, 1):
        for x in (0., 1.):
            _, _, _, lead, coeff = cold_axis(x, extra)
            lhs, rhs = scalar_identity(x, extra)
            vals = [pressure_axis(x, extra, beta, nodes, weights)
                    for beta in (400., 800.)]
            # Cancel the leading bias in beta*(scaled_pressure/L-1).
            estimate = 1600*(vals[1]/lead-1)-400*(vals[0]/lead-1)
            assert abs(estimate-coeff) < 0.0003
            print(f"extra={extra} p1={x:g}: L={lead:.8f} a={coeff:.8f}"
                  f" integral a={estimate:.8f} identity={lhs:.8f}/{rhs:.8f}")
            if not extra:
                assert abs(lead-1) < 1e-12 and abs(coeff-15/8) < 1e-12
    print("R222 extra term: leading ratio p1=1 to p1=0"
          f" {cold_axis(1., 1)[3]/cold_axis(0., 1)[3]:.8f}")


def simplex(beta, w, nodes, weights):
    # Parametrize log y_1, log y_2 around the energy minimum. Gauss nodes
    # are shared across settings. Integrate the original Jacobian.
    w = np.asarray(w, float)
    f = 3*np.prod(w)**(1/3)
    width = 16/np.sqrt(beta)
    u = width*nodes[:, None]
    v = width*nodes[None, :]
    y1 = np.exp(u)*f/(3*w[0])
    y2 = np.exp(v)*f/(3*w[1])
    y3 = 1/(y1*y2)
    jac = (1/y1+1/y2+1/y3)/3
    e = (w[0]*y1+w[1]*y2+w[2]*y3)/f
    scaled = jac*np.exp(-beta*(e-1))
    return f*beta/(2*np.pi)*width**2*(weights @ scaled @ weights)


def simplex_test(nodes, weights):
    vals = []
    for beta in (200., 400.):
        z0 = simplex(beta, [1/3]*3, nodes, weights)
        z1 = simplex(beta, [.1, .25, .65], nodes, weights)
        assert abs(z0-z1) < 2e-10
        vals.append(z1/np.sqrt(3))
    estimate = 800*(vals[1]-1)-200*(vals[0]-1)
    assert abs(estimate-2/3) < 1e-4
    print(f"Triangle: scaled pressures {z0:.9f}, {z1:.9f}"
          f" at beta=400, a={estimate:.8f}, quadratic target=1")
    for d in range(2, 9):
        u = np.vstack((np.eye(d), -np.ones(d)))
        A = u.T @ u/(d+1)
        inner = u @ np.linalg.solve(A, u.T)
        norm2 = 4*np.sum(inner**3)/(d+1)**2
        assert abs(norm2-4*d*(d-1)) < 1e-10
    print("Simplex cubic contraction checked for dimensions 2 through 8.")


def mixture(beta, v, speed, nodes, weights):
    # Two unresolved gases in d=3. Integrate the transverse radius exactly
    # and use c*p_1 = m*sinh(y) to integrate along the drift.
    f = np.sqrt(1-v*v)
    t = beta/f
    z = 6*nodes
    total = 0.
    for mass, c in ((1., 1.), (2., speed)):
        u = v/c
        S = mass*np.cosh(z+np.arctanh(u))
        gap = mass*np.sqrt(1-u*u)*np.cosh(z)
        integrand = S*(S/t+1/t**2)*np.exp(-t*(gap-f))
        total += 12*np.pi*(weights @ integrand)/c**3
    return total*f*(beta/(2*np.pi))**1.5


def mixture_test(nodes, weights):
    for speed in (1., 2.):
        moving = mixture(2., .8, speed, nodes, weights)
        rest = mixture(2., 0., speed, nodes, weights)
        ratio = moving/rest
        if speed == 1.:
            assert abs(ratio-1.) < 1e-11
        else:
            assert abs(ratio-1.) > .005
        print(f"Mixture: heavy speed={speed:g}, beta=2, v=0.8 to rest ratio {ratio:.8f}")


if __name__ == "__main__":
    quadrature = np.polynomial.legendre.leggauss(180)
    band_test(*quadrature)
    simplex_test(*quadrature)
    mixture_test(*quadrature)
    print("Pressure checks passed.")
