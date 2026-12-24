"""R104 Marker. Python 3.10+, standard library only. Synthetic, no external data."""
from bisect import bisect_left
from math import exp, expm1, log, sqrt


# P=N=V_b=1, Q=.3, mu=.2, rho_c=24 pi G=1.
# The generating functions below are unavailable to decode().
def material(z):
    r = exp(-z)
    E = 0.5 * (1 + r)
    log_F = 0.5 * r * (1 - r)
    y = exp(log_F - z) * E
    a = 0.2 - E * (r * r - 0.5 * r)
    return E, exp(log_F), y, a


def shape(c, y):
    return (1 - y) / y * (1 - c*y)**2


def invert(c, target):
    lo, hi = 0., 1.
    for _ in range(84):
        m = 0.5 * (lo + hi)
        if shape(c, m) > target:
            lo = m
        else:
            hi = m
    return 0.5 * (lo + hi)


def pair(c, rival):
    err, spread, gap = 0., 0., 0.
    for i in range(1, 4097):
        z = 8 * i / 4096
        r = exp(-z)
        E, F, y, _ = material(z)
        u = E * r
        alt = invert(rival, shape(c, y))
        F2 = alt / u
        # Compare actual expansion per phase tick, including changed density.
        v = sqrt(y * (1 - y)) * (1 - c*y) / F
        v2 = sqrt(alt * (1 - alt)) * (1 - rival*alt) / F2
        err = max(err, abs(v2/v - 1))
        spread = max(spread, abs(F2/F - 1))
        gap = max(gap, abs(alt - y))
    assert err < 2.e-10 and gap > 0.1
    # Verify the pressure response of the rival at the bounce.
    z = 1.e-7
    E, F, y, _ = material(z)
    n = ((1 - c)/(1 - rival))**2
    actual = (1 - invert(rival, shape(c, y))) / z
    assert abs(actual / n - 1) < 2.e-5
    print(f"c={c:g} rival={rival:g}  max speed mismatch <2e-10  "
          f"max |F2/F-1|={spread:.5f}  max |y2-y|={gap:.5f}  "
          f"rival 1+w at bounce={n:g}")


def two_preparations(c):
    # Common V_b=N=rho_c=1, E0,b=1. Change the stiff fraction by
    # setting P_i=sqrt(2*f_i), Q_i=1-f_i-mu, mu=.2, all positive.
    def speeds(h):
        r = 1-h
        D = exp(0.5*r*h)
        # Output physical expansion per tau tick, not material response.
        answer = []
        for f in (0.625, 0.25):
            y = D*r*(1-f*h)
            answer.append(sqrt(y*(1-y))*(1-c*y)/D)
        return answer

    def measured(h):
        v1, v2 = speeds(h)
        x1, x2 = [(1-h)*(1-f*h) for f in (0.625, 0.25)]
        m1, m2 = v1*v1/x1, v2*v2/x2
        return (m1-m2)/(x2-x1), m1+m2

    fits = []
    for h in (1.e-2, 1.e-3, 1.e-4):
        W, S = measured(h)
        W2, _ = measured(h/2)
        # Linear extrapolation W(0) ~ 2*W(h/2)-W(h).
        ratio = (W-W2)/S
        fits.append(ratio/(1+ratio))
    assert abs(fits[-1]-c) < .002
    print(f"c={c:g}  fitted c: " + "  ".join(f"{f: .7f}" for f in fits))


def four_preparations(c):
    """Exact arithmetic. Recover c and the gain at one nonzero expansion."""
    from fractions import Fraction as R
    from math import isqrt

    c = R(c)
    data = []
    for j in range(1, 6):
        f, h, D = R(j, 8), R(1, 2), R(9, 8)
        x = (1-h)*(1-f*h)
        y = x*D
        M = 2/D * (1-y)*(1-c*y)**2
        data.append((x, M))
    coeff = [R(0)]*4
    for x, m in data[:4]:
        poly = [m]
        for u, _ in data[:4]:
            if u == x:
                continue
            poly = [(b-u*a)/(x-u) for a, b in zip(poly+[0], [0]+poly)]
        coeff = [a+b for a, b in zip(coeff, poly)]
    p, s = -coeff[1]/coeff[0], coeff[2]/coeff[0]
    disc = p*p - 3*s
    gap = R(isqrt(disc.numerator), isqrt(disc.denominator))
    assert gap*gap == disc
    gain, fit = (p+2*gap)/3, (p-gap)/(p+2*gap)
    assert fit == c and gain == D and coeff[3] == -coeff[0]*gain**3*fit**2
    x, m = data[4]
    assert sum(v*x**i for i, v in enumerate(coeff)) == m
    print(f"c={c} recovered c={fit} D={gain}, exact fifth prediction")


def rates(s, c):
    # s=sqrt(log(V/V_b)). Evaluate 1-y accurately near the bounce.
    z = s*s
    r = exp(-z)
    E, F, y, a = material(z)
    log_y = 0.5*r*(-expm1(-z)) - z + log(E)
    rate = 2*s*F/(sqrt(y*(-expm1(log_y)))*(1-c*y)) if s else 2/(1-c)
    return rate, r*rate, a*rate


def synthetic(c, panels):
    # Simulate phases as functions of s by composite Simpson quadrature.
    # Store only internal phase ticks and the two accumulated displacements.
    tau, sigma, chi = [0.], [0.], [0.]
    h = 2.5 / panels
    p = rates(0., c)
    for j in range(1, panels + 1):
        m, e = rates((j-0.5)*h, c), rates(j*h, c)
        for k, values in enumerate((tau, sigma, chi)):
            values.append(values[-1] + h/6 * (p[k] + 4*m[k] + e[k]))
        if tau[-1] > 4:
            break
        p = e
    assert tau[-1] > 4
    return tau, sigma, chi


def records(curves, n, ticks):
    tau, sigma, chi = curves
    observed = []
    for j in range(n+1):
        t = 4*j/n
        k = max(1, bisect_left(tau, t))
        w = (t-tau[k-1]) / (tau[k]-tau[k-1])
        def read(x):
            value = x[k-1] + w*(x[k]-x[k-1])
            return round(value*ticks)/ticks
        observed.append((t, read(sigma), read(chi)))
    return observed


def derivative(x, step):
    mid = [(v-u)/(2*step) for u, v in zip(x, x[2:])]
    return [(-3*x[0]+4*x[1]-x[2])/(2*step), *mid,
            (3*x[-1]-4*x[-2]+x[-3])/(2*step)]


def decode(samples):
    # Only internal records and the known charge and calibration ratios enter.
    times, S, X = zip(*samples)
    n = len(times)-1
    dt = times[1]-times[0]
    b = derivative(S, dt)
    a = derivative(X, dt)
    z = [log(b[0]/v) for v in b]
    E = [v/2 + 0.5 for v in b]
    response = [(0.2-u)/v for u, v in zip(a, E)]
    log_gain = [0.]
    for j in range(1, n+1):
        log_gain.append(log_gain[-1] + (z[j]-z[j-1]) *
                        (response[j]+response[j-1])/2)
    gain = [exp(h) for h in log_gain]
    density = [g*v*e/(b[0]*E[0]) for g, v, e in zip(gain, b, E)]
    def interval(i):
        # Integrate the affine law, keeping second derivatives out of the fit.
        start, stop = i*n//8, (i+2)*n//8
        weights = [sqrt(density[k]*(1-density[k]))/gain[k] *
                   (0.5 if k in (start, stop) else 1)
                   for k in range(start, stop+1)]
        area = sum(weights)*dt
        moment = sum(w*density[start+j] for j, w in enumerate(weights))*dt
        return moment/area, (z[stop]-z[start])/area
    y1, w1 = interval(1)
    y2, w2 = interval(5)
    c = (w2-w1)/(w2*y1-w1*y2)
    y3, w3 = interval(3)
    pred = w1 * (1-c*y3) / (1-c*y1)
    return c, y1, y2, abs(pred/w3-1)


if __name__ == "__main__":
    print("Synthetic homogeneous histories. Fixed P,N,Q,mu and gravitational calibration.")
    print("Two phases alone. Comparison at 4096 values of log(V/V_b) in (0,8].")
    pair(0., -3.)
    pair(0., .75)
    print("\nTwo preparations, ideal expansion speeds at h and h/2, h=0.01,0.001,0.0001.")
    for c in (-3., 0., .75):
        two_preparations(c)
    print("\nFour matched preparations at r=1/2, rational arithmetic.")
    for c in (-3., 0., .75):
        four_preparations(c)
    print("\nThree phases. Tick size 1e-10. Fit [.5,1.5] and [2.5,3.5], check [1.5,2.5].")
    print(" c_true  intervals     c_fit        mean y1  mean y2    held-out relative error")
    for c in (-3., 0., .75):
        curves = synthetic(c, 131072)
        for n in (128, 512, 2048):
            fit, y1, y2, error = decode(records(curves, n, 10**10))
            print(f"{c:7g}  {n:8d}  {fit:12.7f}  {y1:8.5f} {y2:8.5f}   {error:.2e}")
            if n == 2048:
                other = decode(records(synthetic(c, 65536), n, 10**10))
                assert abs(fit-c) < 1.e-3 and error < 1.e-4
                assert abs(other[0]-fit) < 1.e-3
    print("PASS. The 2048-bin fits also change by <0.001 with half the simulation panels.")
