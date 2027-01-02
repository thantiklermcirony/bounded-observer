"""Three radar fixes in R590. Run with Python 3.11, NumPy and SciPy."""
from itertools import product
from math import acosh, atan2, cos, cosh, exp, sin, sinh, sqrt

import numpy as np
from scipy.optimize import brentq


def fit_chart(x, y):
    """Return coefficients for P in ascending order, fitting F(0)=0."""
    x, y = np.asarray(x), np.asarray(y)
    h = max(x)
    powers = np.arange(1, len(x) + 1)
    coefs = np.linalg.solve((x[:, None] / h) ** powers, y / h) / h ** (powers - 1)
    m, n, ell = coefs[:3]
    assert m > 1.01
    u = n / (m - m**2)
    w = (ell + 2 * u * m * n) / (m - m**3)
    chart = [0, 1, u, w]
    if len(x) == 4:
        j = (coefs[3] + u * (2*m*ell + n*n) + 3*w*m*m*n) / (m - m**4)
        chart.append(j)
    return chart


def readout(stamps, chart=(0, 1)):
    """The raw five entries are B, D-, D+, C-, C+ on a single hand."""
    b, dm, dp, cm, cp = np.polynomial.polynomial.polyval(stamps, chart)
    t = np.array([b, (dp + dm)/2, (cp + cm)/2])
    x = np.array([0., (dp - dm)/2, (cp - cm)/2])
    assert t[0] < t[1] < t[2] and np.all(np.diff(t) > abs(np.diff(x)))
    n = np.linalg.det(np.column_stack((np.ones(3), t, x)))
    den = np.linalg.det(np.column_stack((t*t - x*x, t, x)))
    return 4*n/den, abs(den), np.max(np.abs(np.r_[t, x]))


def error_bound(estimate, absden, radius, error):
    dn = 6 * error * (2*radius + error)
    dd = 12 * error * (2*radius + error) * ((radius + error)**2 + radius**2)
    if absden <= dd:
        return np.inf
    return (4*dn + abs(estimate)*dd) / (absden - dd)


def space_form(k, a, d=.65):
    """Get observed null times directly from an embedded timelike triangle."""
    b = 3*a
    assert b/a > exp(d)
    if k == 0:
        bb = np.array([a, 0.])
        cc = b*np.array([cosh(d), sinh(d)])
        y = np.array([bb, (bb+cc)/2, cc])
    else:
        c, s = (cos, sin) if k == 1 else (cosh, sinh)
        g = np.diag([1, k, -k])
        bb = np.array([c(a), s(a), 0.])
        cc = np.array([c(b), s(b)*cosh(d), s(b)*sinh(d)])
        mid = bb + cc
        mid /= sqrt(mid @ g @ mid)
        # Conformal plane. Central hand agrees with conformal time on X=0.
        y = np.array([2*h[1:]/(1+h[0]) for h in (bb, mid, cc)])
    (t0, _), (t1, x1), (t2, x2) = y
    return np.array([t0, t1-x1, t1+x1, t2-x2, t2+x2])


def check_exact():
    print("Hidden space forms, lambda=1. Worst absolute error at three sizes")
    for k in (-1, 0, 1):
        err = max(abs(readout(space_form(k, a))[0] - k)
                  for a in (.05, .025, .0125))
        print(f"K={k:+d}  max_error={err:.3e}")
        assert err < 2e-9
    print("K=1. Test all 32 signed corners at fixed chart, stamp error 1e-10")
    eta = 1e-10
    for a in (.05, .025, .0125):
        seq = space_form(1, a)
        k, den, r = readout(seq)
        bound = error_bound(k, den, r, eta)
        worst = max(abs(readout(seq + eta*np.array(signs))[0] - k)
                    for signs in product((-1, 1), repeat=5))
        print(f"a={a:.5f}  max_corner_shift={worst:.6g}  "
              f"a^3*shift/eta={a**3*worst/eta:.6f}  bound={bound:.6g}")
        assert worst < bound < .1
        assert np.isinf(error_bound(k, den, r, a))
    seq = space_form(0, .025)
    seq[1:3] += np.array([-1, 1]) * .025**3
    fake = readout(seq)[0]
    print(f"Flat, displace middle event outwards by a^3 at a=.025 -> {fake:.6f}")
    assert abs(fake) > .1


# Minkowski plane times negative unit two-sphere, with flat spatial component 0.
speed = .7
lam = 1.7
p = np.array([sqrt(1 + speed**2), 0., speed, 0.])
q = np.array([sqrt(1 + speed**2), 0., 0., speed])
g = np.diag([1., -1., -1., -1.])
pq = p @ g @ q
target = -speed**4 / (1 - pq**2) / lam**2


def hand(t):
    return lam*t + .31*t*t - .07*t**3


def at(v, t):
    return v[0]*t, np.r_[cos(speed*t), sin(speed*t)/speed*v[2:]]


def interval(h, j):
    u, x = h
    v, y = j
    theta = atan2(np.linalg.norm(np.cross(x, y)), x @ y)
    return (u - v)**2 - theta**2


def late(t, v, w):
    h = at(v, t)
    return brentq(lambda s: interval(h, at(w, s)), t, 4*t, xtol=1e-16)


def echoes(a, count):
    ts = a*np.arange(1, count+1)/count
    ret = np.array([late(late(t, p, q), q, p) for t in ts])
    return hand(ts), hand(ret)


def radar(h):
    def f(t):
        return interval(h, at(p, t))
    coeval = h[0]/p[0]
    return hand(brentq(f, 0., coeval, xtol=1e-16)), hand(
        brentq(f, coeval, 10*h[0], xtol=1e-16))


def product_stamps(a):
    b, c = at(p, a), at(q, 4*a)
    v = b[1] + c[1]
    mid = ((b[0]+c[0])/2, v/np.linalg.norm(v))
    # Normal coordinates of mid. The launch plane obeys t=p0*(x+y)/speed.
    u, x = mid
    res = np.linalg.norm(x[1:])
    xy = (atan2(res, x[0])/res) * x[1:]
    departure = u - p[0]*sum(xy)/speed
    return np.array([hand(a), *radar(mid), *radar(c)]), departure


def check_product():
    assert 4 > exp(acosh(pq))
    print(f"Product, d={acosh(pq):.8f}  K/lambda^2={target:.10f}")
    print("a             cubic         quartic       plane_residual/a^3")
    last = None
    for a in (.00625, .003125, .0015625, .00078125, .000390625):
        stamps, departure = product_stamps(a)
        est = []
        for count in (3, 4):
            x, y = echoes(a, count)
            est.append(readout(stamps, fit_chart(x, y))[0])
        print(f"{a:.9f}  {est[0]: .9f}  {est[1]: .9f}  {departure/a**3: .8f}")
        if last is not None:
            old_b, old_k = last
            new_b, new_k = stamps[0], est[0]
            improved = (old_b * new_k - new_b * old_k)/(old_b - new_b)
            assert abs(improved - target) < abs(new_k - target)
            assert 1.8 < (old_k - target)/(new_k - target) < 2.2
        last = stamps[0], est[0]
    print(f"Last two cubic fits extrapolated by displayed B -> {improved:.10f}")
    assert abs(improved - target) < .0001
    assert abs(est[1] - target) < .0001 and abs(departure/a**3) > .01
    # Enumerate errors on both inputs and outputs of the cubic fit and all fixes.
    eta, a = 1.e-12, .003125
    seq, _ = product_stamps(a)
    x, y = echoes(a, 3)
    base = readout(seq, fit_chart(x, y))[0]
    worst = 0.
    for signs in product((-1, 1), repeat=11):
        e = eta*np.array(signs)
        chart = fit_chart(x+e[:3], y+e[3:6])
        worst = max(worst, abs(readout(seq+e[6:], chart)[0] - base))
    print(f"Product, all 2048 cubic fit + fix noise corners, eta={eta:.0e}, "
          f"a={a}, max_corner_shift={worst:.7g}")
    assert worst < .1


if __name__ == "__main__":
    check_exact()
    check_product()
    print("PASS")
