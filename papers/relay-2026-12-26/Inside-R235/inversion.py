"""Exact algebra and illustrative quadratures for the R235 inverse question."""
from fractions import Fraction as F
from itertools import product
from math import tan, cos, exp, expm1, fsum

if not __debug__:
    raise RuntimeError("Enable assertions to run the checks.")


def transport():
    # Rational null rotation and exact conservation of the inner product.
    values = (F(-2, 3), F(0), F(1, 4))
    count = 0
    for u, v, x, y, p, q in product(values, repeat=6):
        a, b = x+p*u, y+q*u
        w = v+p*x+q*y+(p*p+q*q)*u/2
        assert 2*u*w-a*a-b*b == 2*u*v-x*x-y*y
        count += 1
    print("Rational transport norm identities", count)


def bump(z):
    """Smooth compactly supported function on the unit interval."""
    t = 3*(z-.5)
    if abs(t) >= 1:
        return (0., 0.)
    q = 1/(1-t*t)
    b = exp(1-q)
    return b, -6*t*q*q*b


def tiling(m):
    # Independent midpoint quadrature of the one- and two-tile densities.
    S = tan(1.)
    D = S/m
    delta = .005
    n = 3072
    t = [(j+.5)/n for j in range(n)]
    pulse = [bump(z) for z in t]
    doubled = [bump((2*z) % 1) for z in t]
    for sign in (-1, 1):
        a, b = [fsum(exp(sign*delta*D**2*v) for v, _ in p)/n
                for p in (pulse, doubled)]
        assert abs(a-b) < 2e-14
    predicted = .75*delta**2*D**2*(S+S**3/3)*fsum(y*y for _, y in pulse)/n
    vals = []
    for k, profile in ((1, pulse), (2, doubled)):
        energy = 0.
        for l in range(m):
            # Integral in s=tan u of W*(df/ds)^2 divided by four.
            energy += D*fsum((1+((l+z)*D)**2)*(delta*D*k*y)**2
                             for z, (_, y) in zip(t, profile))/(4*n)
        vals.append(energy)
    gap = vals[1]-vals[0]
    assert abs(gap-predicted) < 2e-13*predicted
    print("%3d %.10f %.10f" % (m, gap, gap*m*m))


def nodes(l, d, n):
    # Bump supports strictly ordered, widths 1/5.
    data = []
    for j in range(n):
        z = (j+.5)/n
        u = l+d*z
        w = 1/(cos(u)**2*n)
        p = [bump((z-c)/.3+.5) for c in (.2, .5, .8)]
        x, y, r = (a for a, _ in p)
        dx, dy, dr = (b/.3 for _, b in p)
        data.append((w*exp(u/2), w*exp(-u/2), x, y, r, dx, dy, dr))
    return data


def evaluate(data, d, delta, a, b):
    # Changes in both moments divided by signed delta*d^3.
    r1 = r2 = j11 = j12 = j21 = j22 = energy = peak = 0.
    eps = delta*d*d
    for wp, wm, p, f, q, dp, df, dq in data:
        y = eps*(f+a*p+b*q)
        r1 += wp*expm1(y)/eps
        r2 -= wm*expm1(-y)/eps
        j11 += wp*exp(y)*p
        j12 += wp*exp(y)*q
        j21 += wm*exp(-y)*p
        j22 += wm*exp(-y)*q
        change = delta*d*(df+a*dp+b*dq)
        energy += change*change
        peak = max(peak, abs(.5+change))
    return r1, r2, j11, j12, j21, j22, energy*d/(4*len(data)), peak


def repair(m):
    # Newton's method on midpoint quadrature. Check on a distinct finer mesh.
    total = 0.
    delta = .012
    d = 1/m
    for cell in range(m):
        l = cell*d
        data = nodes(l, d, 1024)
        a = b = 0.
        for _ in range(6):
            r, s, x, y, z, w, _, _ = evaluate(data, d, delta, a, b)
            det = x*w-y*z
            assert det < 0.
            a -= (w*r-y*s)/det
            b -= (x*s-z*r)/det
        checks = evaluate(nodes(l, d, 4096), d, delta, a, b)
        assert max(abs(checks[0]), abs(checks[1])) < 5e-11
        assert checks[6] > 0. and checks[7] < 2.
        total += checks[6]
    print("%3d %.10f %.10f" % (m, total, total*m*m))


if __name__ == "__main__":
    transport()
    for title, test in [("Periodic tiling", tiling), ("Two corrected moments", repair)]:
        print(title, "intervals, hidden mean difference, scaled by intervals squared")
        for count in [1, 2, 4, 8, 16]:
            test(count)
    print("Corrected normalized moment residuals below 5e-11 on a second grid.")
    print("Quadratures illustrate the analytical construction. No interval claim.")
