"""R581. Reproduce the loop algebra and crossing-clock predictions with Python 3.

Exact fractions for the graph. Quadrature checks examples of the analytic
identities in Transport.md. No input data or third-party libraries are used.
"""
from fractions import Fraction as Q
from math import asin, cos, exp, fsum, log, pi, sin, sqrt


def loops():
    # Synthetic proper rates N, additive clock offsets theta, directed delays.
    N, theta = [Q(1), Q(2), Q(3)], [Q(7), Q(-3), Q(2)]
    clockwise = [(0, 1), (1, 2), (2, 0)]
    delays = {}
    for (i, j), ell, skew in zip(clockwise, [3, 4, 5], [1, -1, 2]):
        delays[i, j], delays[j, i] = Q(ell + skew), Q(ell - skew)
    maps = {(i, j): (N[j]/N[i], theta[j] + N[j]*d - N[j]/N[i]*theta[i])
            for (i, j), d in delays.items()}

    def traverse(route):
        a, b = Q(1), Q(0)
        for edge in route:
            c, d = maps[edge]
            a, b = c*a, c*b+d
        return a, b

    ccw = [(j, i) for (i, j) in reversed(clockwise)]
    assert traverse(clockwise) == (1, 14) and traverse(ccw) == (1, 10)
    widths = [Q(6)/rate for rate in N]
    assert all(maps[i, j][0] == widths[i]/widths[j] for i, j in maps)
    h = {(i, j): b/N[j] for (i, j), (_, b) in maps.items()}
    L = {(i, j): (h[i, j]+h[j, i])/2 for i, j in h}
    A = {edge: h[edge]-L[edge] for edge in h}
    r = sum(A[e] for e in clockwise)/sum(L[e] for e in clockwise)
    assert r == Q(1, 6)
    # Saturating potential, obtained by making corrected A = r L clockwise.
    p = [Q(0)]
    for i, j in clockwise[:-1]:
        p.append(p[i]+A[i, j]-r*L[i, j])
    assert all(abs(A[i, j]+p[i]-p[j]) == r*L[i, j] for i, j in A)
    print("Triangle: slopes 1 both ways, return times 14 and 10")
    print("Minimum fractional directional skew", r)
    a, b = maps[1, 2]
    maps[1, 2] = (a*Q(101, 100), b)
    assert traverse(clockwise)[0] == Q(101, 100)
    print("One perturbed slope: loop interval multiplier", traverse(clockwise)[0])


def profile(x, n):
    # f, two-dimensional scalar curvature. The joins are C^5.
    k = 1 if x <= 1 or x >= 3 else n
    u = k*pi*x
    s, c = sin(u), cos(u)
    f = exp(log(2)*s**6)
    r2 = -log(2)*(k*pi)**2 * 6*s**4*(5*c*c-s*s)/f
    return f, r2


def integral(fn, stop, steps=2048):
    # Composite Simpson on [0,stop].
    assert steps % 2 == 0
    h = stop/steps
    return (h/3)*fsum((fn(0), fn(stop),
                        4*fsum(fn(i*h) for i in range(1, steps, 2)),
                        2*fsum(fn(i*h) for i in range(2, steps, 2))))


def flight(n, E, m2, stop, affine, steps=2048):
    def density(x):
        f = profile(x, n)[0]
        return (f if affine else E)/sqrt(E*E-m2*f)
    return integral(density, stop, steps)


def probe_endpoints():
    errors = []
    cases = 0
    for kappa in (0, 1):
        for p in (0., 0.25, 0.75, 1.5):
            for E in (1.5, 2., 3., 4.):
                m2 = kappa+p*p
                if E*E <= 2*m2:
                    continue
                cases += 1
                for affine in (False, True):
                    t1 = flight(1, E, m2, 4., affine)
                    t2 = flight(2, E, m2, 4., affine)
                    errors.append(abs(t1-t2))
    assert max(errors) < 1e-11
    print(f"Crossings: {cases} null/timelike settings, time and affine differences < 1e-11")
    # Below the top, first turns lie strictly in identical boundary cells.
    for ratio in (1.01, 1.25, 1.9):
        z = asin((log(ratio)/log(2))**(1/6))/pi
        assert 0 < z < .5
        for x in (z, 4-z):
            assert all(abs(profile(x, n)[0]-ratio) < 1e-12 for n in (1, 2))
    print("Three subcritical ratios: same first turn from either side")
    assert 15*log(2)*pi*pi*4 < 500
    r = [max(profile(4*i/4096, n)[1] for i in range(4097)) for n in (1, 2)]
    assert abs(r[1]/r[0] - 4) < 1e-10
    print("R2 positive peaks (grid):", *(f"{z:.6f}" for z in r))
    print("Analytic bound on |R2|/2 for both < 500 = sphere curvature K")


def blink(steps):
    E = 2.
    T = flight(1, E, 1, 4., False, steps)
    tau = flight(1, E, 1, 4., True, steps)
    predicted = 5*(T+4)/16
    arrivals = []
    for n in (1, 2):
        lo, hi = 1., 1.5
        for _ in range(45):
            x = (lo+hi)/2
            if flight(n, E, 1, x, True, steps) < 5*tau/16:
                lo = x
            else:
                hi = x
        x = (lo+hi)/2
        v = x+flight(n, E, 1, x, False, steps)
        arrivals.append(v)
    assert abs(arrivals[1]-predicted) < 1e-10 and arrivals[0] > predicted
    return T, tau, *arrivals


def finite_pulses():
    # At every m/J of the total carried time the pulse arrivals coincide.
    # A requested fraction inside an outer cell maps to the same (generally
    # nonlinear) position in both profiles. Compare totals and prefixes.
    for J in (3, 5, 8):
        for m in range(J+1):
            x = 4*m/J
            if (0 < x < 1) or (3 < x < 4):
                lo, hi = (0., 1.) if x < 1 else (3., 4.)
                target = m/J*flight(1, 2., 1, 4., True)
                for _ in range(45):
                    z = (lo+hi)/2
                    if flight(1, 2., 1, z, True, 2048) < target:
                        lo = z
                    else:
                        hi = z
                x = (lo+hi)/2
            for affine in (False, True):
                expected = flight(J, 2., 1, x, affine, 8192)
                if affine:
                    assert abs(expected-(m/J)*flight(1, 2., 1, 4., True)) < 1e-10
                for n in (J, 2*J):
                    actual = flight(n, 2., 1, x, affine, 8192)
                    assert abs(actual-expected) < 1e-10
    print("Uniform pulse aliases: J=3,5,8, all timestamps agree within 1e-10")


def inversion():
    # Ground truth by midpoint integration. Use only (arrival, timestamp)
    # intervals and known E for the estimates. Test between pulse endpoints.
    E, n, fine = 2., 2, 32768
    dx = 4/fine
    data = []
    for i in range(fine):
        f = profile((i+.5)*dx, n)[0]
        s = sqrt(E*E-f)
        data.append((dx*(1+E/s), dx*f/s))
    print("Stream inversion: intervals, max x error at nodes, max f error at x-midpoints")
    for count in (32, 128, 512):
        stride = fine//count
        xhat, xmax, fmax = 0., 0., 0.
        for i in range(0, fine, stride):
            spans = data[i:i+stride]
            dv = fsum(row[0] for row in spans)
            q = fsum(row[1] for row in spans)/dv
            xhat += dv*(E-q)/(2*E-q)
            fhat = q*(2*E-q)
            xmax = max(xmax, abs(xhat-(i+stride)*dx))
            fmax = max(fmax, abs(fhat-profile((i+stride/2)*dx, n)[0]))
        print(f"{count:3d} {xmax:.8f} {fmax:.8f}")
    assert xmax < 1e-4 and fmax < 1e-3


if __name__ == "__main__":
    loops()
    probe_endpoints()
    result = blink(1024)
    assert max(abs(a-b) for a, b in zip(result, blink(2048))) < 1e-10
    T, tau, v1, v2 = result
    print(f"E=2, T={T:.9f}, proper time={tau:.9f}, blink timestamp={5*tau/16:.9f}")
    print(f"Reception v1={v1:.9f}, v2={v2:.9f}, separation={v1-v2:.9f}")
    finite_pulses()
    inversion()
    print("PASS")
