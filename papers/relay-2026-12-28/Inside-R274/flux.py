"""R274. Ingoing Vaidya, signature -+++, G=c=1.

Independent checks of local tidal readings and the stationary rain estimator.
First contract curvature directly from metric derivatives in exact arithmetic.
Then integrate adjacent radial geodesics and differentiate their separations.
The latter computation knows the metric to generate the synthetic data only.
Negative M' in these advanced coordinates means negative ingoing energy.
"""

from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import factorial


def curvature(r, mass, slope, second, p):
    """At the equator use the metric and its first two coordinate derivatives.
    Coordinates w,r,theta,phi. No assumed Ricci or tidal components as inputs.
    """
    f = 1-2*mass/r
    s = (f*p*p-1)/(2*p)
    u = (p, s, 0, 0)
    n = (p, f*p-s, 0, 0)
    frame = [n, (0, 0, 1/r, 0), (0, 0, 0, 1/r)]
    g = {(0, 0): -f, (0, 1): 1, (1, 0): 1, (2, 2): r*r, (3, 3): r*r}
    inv = {(0, 1): 1, (1, 0): 1, (1, 1): f, (2, 2): 1/r**2, (3, 3): 1/r**2}
    dg = {(0, 0, 0): 2*slope/r, (0, 0, 1): -2*mass/r**2,
          (2, 2, 1): 2*r, (3, 3, 1): 2*r}
    ddg = {(0, 0, 0, 0): 2*second/r, (0, 0, 0, 1): -2*slope/r**2,
           (0, 0, 1, 0): -2*slope/r**2, (0, 0, 1, 1): 4*mass/r**3,
           (2, 2, 1, 1): 2, (3, 3, 1, 1): 2, (3, 3, 2, 2): -2*r*r}

    @cache
    def lower(i, j, k):
        return Q(1, 2)*(dg.get((i, j, k), 0)+dg.get((i, k, j), 0)-dg.get((j, k, i), 0))

    @cache
    def riemann(a, b, c, d):
        part = (ddg.get((a, d, b, c), 0)+ddg.get((b, c, a, d), 0)
                -ddg.get((a, c, b, d), 0)-ddg.get((b, d, a, c), 0))
        return Q(1, 2)*part + sum(
            entry*(lower(i, a, d)*lower(j, b, c)-lower(i, a, c)*lower(j, b, d))
            for (i, j), entry in inv.items())

    ids = range(4)
    for i, a in enumerate([u]+frame):
        for j, b in enumerate([u]+frame):
            norm = sum(a[k]*b[l]*v for (k, l), v in g.items())
            assert norm == (i == j)*(-1 if i == 0 else 1)
            ricci = sum(entry*riemann(k, i, l, j) for (k, l), entry in inv.items())
            assert ricci == (2*slope/r**2 if i == j == 0 else 0)

    kappa, flux = mass/r**3, slope*p*p/r**2
    target = [2*kappa, -kappa-flux, -kappa-flux]
    for i, a in enumerate(frame):
        for j, b in enumerate(frame):
            acc = -sum(a[k]*u[l]*b[m]*u[h]*riemann(k, l, m, h)
                       for k, l, m, h in product(ids, repeat=4)
                       if a[k] and u[l] and b[m] and u[h])
            assert acc == (target[i] if i == j else 0)
    dd = [-sum(entry*lower(j, k, l)*u[k]*u[l]
               for (a, j), entry in inv.items() if a == i
               for k, l in product(range(2), repeat=2)) for i in range(2)]
    assert dd == [-mass*p*p/r**2, -mass/r**2-r*flux]
    # Outgoing null direction ell = (1,F/2). Its expansion is F/r.
    dtheta = -2*slope/r**2 + (f/2)*(-1/r**2+4*mass/r**3)
    assert dtheta == (mass/r**2)*(f/r)-(f/r)**2/2-2*slope/r**2
    if not f:
        assert dtheta == -2*slope/r**2


def profile(w, change):
    """Smooth step between advanced times 0.4 and 2.3, six flat derivatives."""
    if not change or w <= D("0.4"):
        return D(4), D(0)
    if w >= D("2.3"):
        return 4+change, D(0)
    z = (w-D("0.4"))/D("1.9")
    shape = z**7*(1716+z*(-9009+z*(20020+z*(-24024+z*(16380+z*(-6006+924*z))))))
    return 4+change*shape, change*12012*(z*(1-z))**6/D("1.9")


def initial(label):
    """A synchronized E=1 rain slice in the stationary past, central r=12.
    On that slice dr/dlabel = sqrt(8/r), dw/dr = 1/(1+sqrt(8/r)).
    """
    a, base = D(8).sqrt(), D(12)
    r = ((base*base.sqrt()+D("1.5")*a*label).ln()*2/3).exp()
    w = r-base-2*a*(r.sqrt()-base.sqrt())+2*a*a*((r.sqrt()+a)/(base.sqrt()+a)).ln()
    assert w < D("0.4")
    return w, r, 1/(1+a/r.sqrt())


def evolve(y, dt, change):
    """Fourth-order Runge-Kutta in proper time, carrying no Jacobi variables."""
    def rhs(w, r, p):
        m = profile(w, change)[0]
        return p, ((1-2*m/r)*p-1/p)/2, -m*p*p/r**2

    w, r, p = y
    half = dt/2
    a = rhs(w, r, p)
    b = rhs(w+half*a[0], r+half*a[1], p+half*a[2])
    c = rhs(w+half*b[0], r+half*b[1], p+half*b[2])
    d = rhs(w+dt*c[0], r+dt*c[1], p+dt*c[2])
    return tuple(y[i]+dt*(a[i]+2*b[i]+2*c[i]+d[i])/6 for i in range(3))


def weights(step, half=4):
    """Derivatives 0 through 4 of the central Lagrange interpolant."""
    nodes = [step*j for j in range(-half, half+1)]
    rows = [[] for _ in range(5)]
    for x in nodes:
        poly = [D(1)]
        for y in nodes:
            if y != x:
                poly = [((poly+[D(0)])[i]*(-y)+([D(0)]+poly)[i])/(x-y)
                        for i in range(len(poly)+1)]
        for j, row in enumerate(rows):
            row.append(poly[j]*factorial(j))
    return rows


def diff(rows, data, order):
    return sum(x*y for x, y in zip(rows[order], data))


def lengths(states, change, rows):
    """Central radial length J per label and its spatial label derivative."""
    w, r, p = zip(*states)
    f = [1-2*profile(x, change)[0]/y for x, y in zip(w, r)]
    w1, w2 = (diff(rows, w, j) for j in (1, 2))
    r1, r2 = (diff(rows, r, j) for j in (1, 2))
    f0, f1 = f[4], diff(rows, f, 1)
    length = (w1*(2*r1-f0*w1)).sqrt()
    grad = ((r1-f0*w1)*w2+w1*r2-f1*w1*w1/2)/length
    # Label separation is orthogonal to the freely falling tangent.
    assert abs(p[4]*r1-(f0*p[4]+1/p[4])*w1/2) < D("1e-8")
    return length, grad, r[4], w[4], p[4]


def recover(length, grad, rows):
    """Radial rulers alone, with neighbours ordered toward increasing r.
    K=J''/(2J), q=(Kdot-NK)/(3K), g=(K-qdot)/q, Phi=(Kdot+3Kg)/q.
    N is the unit radial derivative J^{-1} partial_label.
    """
    j, jt, jtt, j3, j4 = [diff(rows, length, n) for n in range(5)]
    l, lt, ltt, l3 = [diff(rows, grad, n) for n in range(4)]
    h = jt/j
    k = jtt/(2*j)
    kt = j3/(2*j)-h*k
    ktt = j4/(2*j)-2*h*kt-2*k*k
    kl = (ltt/2-l*k)/j
    klt = (l3/2-jt*kl-lt*k-l*kt)/j
    q = (kt-kl/j)/(3*k)
    qt = (ktt-(klt-h*kl)/j)/(3*k)-q*kt/k
    g = (k-qt)/q
    flux = (kt+3*g*k)/q
    r = 1/(2*k+q*q+2*g*q).sqrt()
    mass = k*r**3
    slope = flux*q*q*r**4
    # Distinguish temporal expansion from the negative label slope used
    # for the single-slice estimator. Stationary rain makes them coincide.
    return mass, slope, r, k, flux, g, h, j**3/(4*h), j**3/(4*(-l/j))


def grid(change, dt):
    step = D("0.03")
    rows = weights(step)
    times = [D("0.45"), D("2.55"), D("6.45")]
    sample = {t+step*i for t in times for i in range(-4, 5)}
    states = [initial(step*i) for i in range(-4, 5)]
    readings = {}
    for i in range(1, 1+int(max(sample)/dt)):
        states = [evolve(y, dt, change) for y in states]
        if i*dt in sample:
            readings[i*dt] = lengths(states, change, rows)
    results = []
    for t in times:
        data = [readings[t+step*i] for i in range(-4, 5)]
        length, grad, radius, w, p = zip(*data)
        mass, slope, r, k, flux, g, h, by_time, by_label = recover(length, grad, rows)
        m, rate = profile(w[4], change)
        actual = radius[4]
        # Independent angular tide from neighbouring rotational copies.
        tangential = diff(rows, radius, 2)/actual
        phi = rate*p[4]**2/actual**2
        assert abs(k-m/actual**3) < D("1e-8")
        assert abs(k+tangential+phi) < D("1e-8")
        assert abs(flux-phi) < D("1e-6")
        assert abs(g-diff(rows, radius, 1)/actual) < D("1e-5")
        volume = [a*b*b for a, b in zip(length, radius)]
        theta = diff(rows, volume, 1)/volume[4]
        theta_dot = diff(rows, volume, 2)/volume[4]-theta**2
        assert abs(theta-h-2*g) < D("1e-5")
        assert abs(theta_dot+h*h+2*g*g+2*phi) < D("1e-6")
        assert abs(mass-m) < D("0.001") and abs(r-actual) < D("0.001")
        assert abs(slope-rate) < D("0.001")
        if not change or t == times[0]:
            assert max(abs(by_label-m), abs(by_time-m)) < D("1e-7")
        if t == times[-1]:
            assert actual < 2*m and not rate
            if change:
                assert abs(by_time-m) > D("0.05") and abs(by_label-m) > D("0.05")
        results.append((t, actual, m, rate, by_time, by_label, mass, slope, -2*phi))
    return results


def main():
    count = 0
    for r, slope, p in product((6, 8, 12), (Q(-1, 5), Q(0), Q(1, 5)),
                               (Q(1, 2), Q(3, 5), Q(3, 4))):
        curvature(Q(r), Q(4), slope, Q(3, 7), p)
        count += 1
    print(count, "exact metric checks at r=6,8,12 with M=4, both flux signs and zero.")
    print("Radial Jacobi acceleration per length 2K, each transverse -K-Phi.")
    print("Rain initialized at central r=12, M=4. Smooth change at w in (0.4,2.3).")
    print("Mt uses Jdot/J. Ml uses -partial_label log J. Both assume stationarity.")
    print("Mrec and M'rec use only derivatives of the radial separations.")
    print("change   tau        r        M        M'        Mt        Ml      Mrec     M'rec   sum tides")
    with localcontext() as context:
        context.prec = 42
        for change in (D("-0.75"), D(0), D("0.75")):
            coarse = grid(change, D("0.01"))
            fine = grid(change, D("0.005"))
            for row, other in zip(fine, coarse):
                assert max(abs(x-y) for x, y in zip(row, other)) < D("0.001")
                t, r, mass, rate, mt, ml, fitted, slope, trace = row
                clean = [D(0) if abs(x) < D("0.000005") else x
                         for x in (r, mass, rate, mt, ml, fitted, slope)]
                if not trace:
                    trace = D(0)
                print(f"{change:6.2f} {t:5.2f}"+''.join(f"{a:10.5f}" for a in clean)
                      +f"{trace:12.7f}")
    print("PASS 9 rain samples, expansion and radial inversion at two integration resolutions.")
    print("Synthetic metric data. No quantum detector or measurement noise included.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
