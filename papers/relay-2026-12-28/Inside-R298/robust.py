"""R298. Coherent split tests without resolving nearby phase lines.

Run with Python and NumPy. No random data are needed. The six frequencies
in the confidence example are a hypothetical table, not observations.
"""

from math import acos, asin, comb, cos, exp, log, pi, sin, sqrt
import numpy as np


def check(x, y):
    np.testing.assert_allclose(x, y, rtol=0., atol=5e-12)


def sector(n, m, height, angles):
    """Pair m dimensions with m of the n launch dimensions.
    Give each pair the chosen eigenphase difference. Leave extra levels
    stationary. The mixing angle sets the common peak probability factor.
    """
    assert len(angles) == m and 0 < height <= m/n
    t = .5*asin(sqrt(height*n/m))
    rot = np.array([[cos(t), -sin(t)], [sin(t), cos(t)]])
    u = np.eye(n+m, dtype=complex)
    for i, gap in enumerate(angles):
        pair = [i, n+i]
        u[np.ix_(pair, pair)] = rot @ np.diag([1., np.exp(1j*gap)]) @ rot.T
    check(u.conj().T @ u, np.eye(n+m))
    power = np.eye(n+m, dtype=complex)
    result = []
    for j in range(1, 10):
        power = u @ power
        p = np.linalg.norm(power[n:, :n])**2 / n
        check(p, height * np.mean(np.sin(j*np.array(angles)/2)**2))
        result.append(p)
    return np.array(result)


def predicted(x, y):
    return x*y / ((1-x)*(1-y)+x*y)


def odds(p):
    return p/(1-p)


def sine_square(p, b=1.):
    """Nonnegative on any single coherent contact's first three rates."""
    return (b*b+2*b)*p[0] - 2*b*p[1] + p[2]


def compare(q, r, a, b, d):
    s = q*r
    x, y, z = (1-(1+rho)*p/rho for rho, p in zip((q, r, s), (a, b, d)))
    L = (1+q)*x + (1+r)*y
    M = (1-s)*x*y
    N = 1+s + q*(1-r)*x + r*(1-q)*y + 2*s*x*y
    coeff = s/((1+q)*(1+r)*(1+s))
    residual = d*(1-a)*(1-b) - (1-d)*a*b
    check(residual, coeff*(L-M-N*z))
    return coeff, L, M, N, z


def filter_checks(a, b, d, radius):
    q = r = .5
    s = q*r
    coeff, L, M, N, z = compare(q, r, a, b, d)
    c = -.25
    # sin^2(theta/2) (cos(theta)-c)^2
    h = np.array([.25+c/2+c*c/2, -.375-c-c*c/2, .25+c/2, -.125])
    theta = np.linspace(-pi, pi, 401)
    check(h @ np.cos(np.outer(np.arange(4), theta)),
          np.sin(theta/2)**2 * (np.cos(theta)-c)**2)
    mass = 1+q+r+s
    budget = h @ np.r_[mass, (L-M)[:3]]
    check(h @ np.r_[mass, (N*z)[:3]] >= -1.e-12, True)
    floor = max(0., -budget) * coeff / sum(abs(h[1:]))
    assert max(abs(d[:3]-predicted(a[:3], b[:3]))) >= floor-1.e-12
    # No phase count or line location enters the uniform arc bound.
    W = sin(radius/2)**2
    gamma = 3-4*W
    means = np.array([a[0]*(1+q)/(2*q), b[0]*(1+r)/(2*r)])
    growth = 1+gamma*min(means)/W
    m = int(log(2*(2+q+r)/(1-s))/log(growth)) + 1
    assert m <= len(a)
    norm = 1-comb(2*m, m)/4**m
    prefactor = (1-s)*growth**m/2 - (2+q+r)
    arc = prefactor*max(means)**m*coeff/norm
    assert prefactor > 0 and max(abs(d[:m]-predicted(a[:m], b[:m]))) >= arc
    return floor, m, arc


def main():
    gap = acos(-.25)
    assert pi/2 < gap < 2*pi/3
    a = sector(8, 4, .36, [gap]*4)
    b = sector(4, 2, .36, [gap]*2)
    check(a[:3], [.225, .3375, .05625])
    u = predicted(a, b)
    direct_gap = acos(u[1]/(2*u[0])-1)
    height = u[0]/(1-u[1]/(4*u[0]))
    d = sector(8, 2, height, [direct_gap]*2)
    check(d[:2], u[:2])
    check(odds(d[:2]), odds(a[:2])*odds(b[:2]))
    check(d[2], (u[1]-u[0])**2/u[0])
    check(sine_square(d, u[1]/u[0]-1), 0.)
    floor = -sine_square(u)/6
    assert floor > .0292
    print("Two split edges with the same rates")
    print(" j       split    product prediction    actual direct")
    for j in range(3):
        print(f"{j+1:2d}   {a[j]:.8f}        {u[j]:.8f}       {d[j]:.8f}")
    print(f"Three-length discrepancy floor   {floor:.8f}")
    annihilator, m, arc = filter_checks(a, b, d, gap)
    print(f"Split filter floor               {annihilator:.8f}")
    print(f"Arc-only floor at m={m}            {arc:.10f}")
    # Arbitrarily close gap lines, with intact common preparations.
    print("Gap offset    three-length floor    split filter floor")
    for delta in (1.e-7, .001, .02, .10, .20):
        left = sector(8, 4, .36, [gap-delta, gap+delta]*2)
        right = sector(4, 2, .36, [gap-delta, gap+delta])
        target = predicted(left, right)
        coeff, L, M, N, z = compare(.5, .5, left, right, d)
        c = -.25
        h = np.array([.25+c/2+c*c/2, -.375-c-c*c/2, .25+c/2, -.125])
        val = -h @ np.r_[2.25, (L-M)[:3]] * coeff / sum(abs(h[1:]))
        assert val > 0 and sine_square(target) < 0
        print(f"{delta:10.7f}        {-sine_square(target)/6:.8f}          {val:.8f}")

    # A hypothetical table of integer counts with the displayed proportions.
    n, err = 9600, .02
    check(a[:3]*n, np.round(a[:3]*n))
    lower = predicted(a[:3]-err, b[:3]-err)
    upper = predicted(a[:3]+err, b[:3]+err)
    conservative = (2*lower[1]-3*upper[0]-upper[2])/6
    fail = 12*exp(-2*n*err**2)
    assert conservative > .0105 and fail < .01
    print(f"Synthetic table of {6*n} starts   floor={conservative:.8f}"
          f"   failure bound={fail:.8f}")


if __name__ == "__main__":
    main()
