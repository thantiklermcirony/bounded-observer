"""Reciprocal.md. Analytical margins and a radial constraint check. Standard library."""
from fractions import Fraction as F
from math import cosh, exp, expm1, pi, sin, sinh, sqrt

if not __debug__:
    raise SystemExit("Enable assertions for these checks.")


def margins():
    # R = 0.1, k = 10^-32. Bound 1/F_metric using the larger k = 10^-3.
    pi_low = F("3.14")
    alpha = F(".99")
    a = F(".45")
    c = F(".7") * F(".1") * 4 / F(".998")
    kinetic_sq = c**2 / (20 * pi_low * a**5)
    static_sq = c**2 * 4 / (9 * 4 * pi_low * alpha * a**3)
    assert kinetic_sq < F(".27")**2 and static_sq < F(".18")**2
    assert F(".65")**2 * F(".27") * F(".18") / 2 < F(".11")**2
    lo, hi = F(".96"), F("1.72")
    u = (hi - lo) / (hi + lo)
    log_hi = 2 * (u + u**3 / (3 * (1 - u**2)))
    assert log_hi < F(".59")
    tv = 2 * (F(".53") + F(".35")) + 2 * F(".35") * log_hi
    assert tv < F("2.2")
    assert tv**2 < 4 * pi_low * lo
    k = F(1, 10**32)
    assert F(".1973")**2 > F(".0389")
    assert (F(".1973") + k)**2 / alpha < F(".2")**2
    assert k * 2 * 10**9 < F("1e-22")
    assert F(".1973") * (F("2e-6") + 2 * F("1e-16") * 10**9) < F("5e-7")
    print("Tail bounds per kD: kinetic < 0.27, stiffness < 0.18, integrated rms < 0.11")
    print("Pressure control: TV error < 2.2 k, stiffness dual < 0.2, integrated variance < 0.05")


def integrate(v, dy):
    """Cumulative quadratic interpolation at all nodes of paired panels."""
    result = [0.]
    for i in range(0, len(v)-1, 2):
        a, b, c = v[i:i+3]
        old = result[-1]
        result.extend([old + dy*(5*a+8*b-c)/12, old + dy*(a+4*b+c)/3])
    return result


def trial(n, sigma):
    """Two independent constraint solves on an analytic exterior, 4 pi G = 1."""
    dy = 1/n
    beta, K = sqrt(sigma), 1-sigma
    mass, charge = .04*K, .06
    d = sqrt(mass**2 + K*sigma*charge**2)
    rows, n_u, cumulative = [], [], []
    clock, refer = [], []
    for i in range(n+1):
        z = i*dy
        y = .25+z
        lapse = exp(-mass*y)
        radial = sinh(d*y)/d if d else y
        r = 1/(lapse*radial)
        root_f = cosh(d*y)-mass*radial
        metric = root_f**2
        red, speed = lapse/root_f, lapse*root_f
        dr = -speed*r*r
        hp, np = -charge/dr, -mass/dr
        sp, phip = sigma*hp, beta*hp
        assert abs(1 + 2*r*np - K*r*r*phip**2 - 1/metric) < 2e-14
        area = 4*pi*r*r
        # Compact stream function psi(t,r) = q(r)*(cos t + sin t) near t=0.
        q = (4*z*(1-z))**4
        qp = 1024*z**3*(1-z)**3*(1-2*z)/dr
        energy = qp/(area*red)
        flux = -q/(area*lapse**2)
        dt_flux = -flux
        pressure = (1+z)*q/(area*red)
        pp = ((1+z)*qp + q/dr)/(area*red) - pressure*(2/r+K*r*phip**2)
        twice_tangent = (dt_flux/speed + pp + np*(energy+pressure)
                         + 2*pressure/r + sp*(energy-pressure))/(1/r+sp)
        trace = -energy + pressure + twice_tangent
        v = (1-z/2)*q
        vp = (1-z/2)*qp - q/(2*dr)
        ell = K*r*phip*v
        # A separate pressure-only test. Difference the nonlinear energy
        # in angle and strain, with arbitrary nonzero label motion.
        twice_q = (pp + (np + 2/r - sp)*pressure)/(1/r + sp)
        common = 2*(abs(pressure) + abs(twice_q) + .01)
        q0 = (np+sp)/(2*(1/r+sp))
        lp = K*r*phip**2 - np
        xi = .2*r*r + .3*r
        u = ell + beta*v + (.4*r+.3) + (lp+sp)*xi
        w = beta*v + (1/r+sp)*xi

        def increment(angle, strain):
            p = sin(angle)*pressure/common
            tang = q0 + .5*sin(angle)*twice_q/common
            long, angular = strain*u, strain*w
            return expm1(-p*long-2*tang*angular +
                         .5*(1+p)*(.5-p)*long**2 + angular**2)

        step = 1.e-5
        diff = (increment(step, step) + increment(-step, -step)
                - increment(step, -step) - increment(-step, step))/(4*step**2)
        clock.append((-dr)*area*red*(-common*diff))
        refer.append((-dr)*area*red*(pressure*ell + beta*(pressure+twice_q)*v))
        # Integrate radial lapse gradient before integrating by parts.
        n_u.append(dr*((1/r + 2*np - K*r*phip**2)*ell + K*r*phip*vp))
        cumulative.append(area*red*energy*dr)
        rows.append((r, hp, phip, red, metric, area, dr, energy, pressure, trace, v, vp, ell, q))
    lapse_u = integrate(n_u, dy)
    # Signed energy integrated outwards from the inner end of the annulus.
    energy_t = [-x for x in integrate(cumulative[::-1], dy)[::-1]]
    mixed, direct, adjoint, no_tail = [], [], [], []
    for row, nu, enclosed in zip(rows, lapse_u, energy_t):
        r, hp, phip, red, metric, area, dr, energy, pressure, trace, v, vp, ell, q = row
        jac = -dr*area
        mixed.append(jac*red*(-energy*nu + pressure*ell + beta*trace*v))
        ell_t = K*enclosed/(4*pi*r*metric*red)
        np_t = ell_t/(r*metric)+K*r*pressure/metric
        direct.append(jac*red*(beta*trace*v + metric*phip*(ell_t*vp+np_t*v)))
        local = red*(trace + K*r*hp*(pressure-energy))
        tail = 2*K*hp*q/(area*metric)
        adjoint.append(jac*beta*v*(local+tail))
        no_tail.append(jac*beta*v*local)
    x, y, w, local = [integrate(v, dy)[-1] for v in (mixed, direct, adjoint, no_tail)]
    stream_err = max(abs(row[-1]-e) for row, e in zip(rows, energy_t))
    pointer_err = abs(integrate(clock,dy)[-1] - integrate(refer,dy)[-1])
    return w, max(abs(x-w), abs(y-w)), abs(local-w), stream_err, pointer_err


def main():
    margins()
    print("Analytic vacuum exterior check, artificial sources. No measurement data.")
    print("sigma    action         constraint mismatch   cost of dropping tail")
    for sigma in (0, 1/80000, .5, .99, 1):
        rough = trial(160, sigma)
        fine = trial(640, sigma)
        w, err, omitted, stream_err, pointer_err = fine
        assert pointer_err < 1.e-7
        assert stream_err < 2e-9 and stream_err < rough[3]/100
        assert abs(rough[0]-w) < 1e-8 and err < 1e-10
        if 0 < sigma < 1:
            assert omitted > 1e-6 and err < rough[1]/100
        else:
            assert omitted == 0
        print(f"{sigma:<8g} {w: .9f}      < 1e-10              {omitted:.7f}")
    print("Pointer test with nonzero label displacements: absolute mismatch < 1e-7")


if __name__ == "__main__":
    main()
