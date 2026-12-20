"""Independent moving-clock test for the synthetic optical experiment.

Each trial records an elapsed stationary time and two moving proper times.
The inverse receives those readings and coordinate labels only. The static
metric in radar.py generates the readings by numerical quadrature. The
return path has a different coordinate speed from the outbound path. The
two paths are controlled, not assumed to be exact geodesics at finite size.
"""
from pathlib import Path
import csv
import math
import numpy as np
import radar


# Six independent dyads for the metric, then four unused checks.
DIRECTIONS = np.array([
    [1., 0., 0.], [0., 1., 0.], [0., 0., 1.],
    [1., 1., 0.], [1., 0., 1.], [0., 1., 1.],
    [1., -1., 0.], [1., 0., -1.], [0., 1., -1.], [.5, -.75, .25]])
FIT = 6
STEPS = [2.**(-k) for k in range(3, 11)]
ALPHA, BETA = 2.5, 3.5
NODES, WEIGHTS = np.polynomial.legendre.leggauss(12)
NODES = (NODES+1)/2
WEIGHTS = WEIGHTS/2


def trip(x, u, step):
    """Return proper durations (stationary total, outbound, inbound).

    Each leg uses a parameter s in [0,1]. The time derivative is constant
    on each leg. Position derivatives are +step*u and -step*u respectively.
    The ideal instantaneous reversal contributes no proper duration.
    """
    gate = x + step*u
    def leg(origin, dx, dt):
        def rate(s):
            N = radar.lapse(origin + s*dx)
            g = N*N*radar.H0
            norm_squared = (N*dt)**2-float(dx @ g @ dx)
            assert norm_squared > 0
            return math.sqrt(norm_squared)
        return math.fsum(w*rate(s) for s,w in zip(NODES, WEIGHTS))
    T = leg(x, np.zeros(3), step*(ALPHA+BETA))
    a = leg(x, step*u, step*ALPHA)
    b = leg(gate, -step*u, step*BETA)
    return T, a, b


def recover(readings, step):
    """Metric along one labelled displacement. No trajectory speeds needed."""
    T, a, b = readings
    assert T > a+b > 0 and b > a
    return ((T*T-(a+b)**2)*(T*T-(a-b)**2))/(4*T*T*step*step)


def fit(values):
    """Reconstruct the spatial form using six entries by polarization."""
    xx, yy, zz, xy, xz, yz = values[:FIT]
    xy, xz, yz = (xy-xx-yy)/2, (xz-xx-zz)/2, (yz-yy-zz)/2
    g = np.array([[xx,xy,xz], [xy,yy,yz], [xz,yz,zz]])
    assert np.linalg.eigvalsh(g)[0] > 0
    return g


def relative(g, reference):
    return np.linalg.norm(g-reference)/np.linalg.norm(reference)


def run():
    rows = []
    for index,x in enumerate(radar.TARGETS):
        # Optical estimates are independent checks, never inputs to recover().
        _, clear, _ = radar.infer(radar.make_instrument("clear"), x, "A")
        _, medium, _ = radar.infer(radar.make_instrument("medium"), x, "A")
        truth = radar.lapse(x)**2*radar.H0
        previous = None
        previous_error = None
        for step in STEPS:
            plus = [trip(x,u,step) for u in DIRECTIONS]
            minus = [trip(x,-u,step) for u in DIRECTIONS]
            forward = np.array([recover(p,step) for p in plus])
            reverse = np.array([recover(p,step) for p in minus])
            centered = (forward+reverse)/2
            g = fit(centered)
            e_first = relative(fit(forward), truth)
            e_center = relative(g, truth)
            e_clear = relative(g, clear)
            e_medium = relative(medium, g)
            assert e_center < e_first and e_medium > .25
            if previous is not None:
                # Even powers after averaging. Compare with Richardson removal
                # of the leading error using the immediately coarser readings.
                assert 3.98 < previous_error/e_center < 4.02
                fine = (4*centered-previous)/3
                e_fine = relative(fit(fine),truth)
                assert e_fine < e_center
            else:
                fine = None
                e_fine = ""
            checks = []
            for i,u in enumerate(DIRECTIONS):
                q = float(u @ radar.H0 @ u)
                # Independent validation for this specific exponential lapse.
                # The line-average of N(x+s*step*u)/N(x) is expm1(z)/z.
                for direction, measured in [(1.,plus[i]),(-1.,minus[i])]:
                    z = math.log(radar.lapse(direction*step*u))
                    line_mean = math.expm1(z)/z if z else 1.
                    expected = step*radar.lapse(x)*np.array([
                        ALPHA+BETA, math.sqrt(ALPHA**2-q)*line_mean,
                        math.sqrt(BETA**2-q)*line_mean])
                    assert np.max(np.abs(np.array(measured)/expected-1)) < 5.e-14
                test = abs(float(u @ g @ u)-centered[i])
                if i >= FIT:
                    checks.append(test)
                else:
                    assert test < 1.e-13
                T,a,b = plus[i]
                T2,a2,b2 = minus[i]
                assert abs(T-T2) < 1.e-14
                rows.append(dict(target=index,direction=i,role="fit" if i<FIT else "check",
                    step=step,ux=u[0],uy=u[1],uz=u[2],stay=T,
                    out_plus=a,back_plus=b,out_minus=a2,back_minus=b2,
                    single=forward[i],opposite=reverse[i],centered=centered[i],
                    extrapolated="" if fine is None else fine[i],
                    truth=float(u @ truth @ u),clear=float(u @ clear @ u),
                    medium=float(u @ medium @ u),fit_abs_residual=test,
                    single_relative=e_first,centered_relative=e_center,
                    extrapolated_relative=e_fine,clear_relative=e_clear,
                    medium_relative=e_medium))
            print("target %d step %.8g  one side %.6g  paired %.6g  check %.6g" %
                  (index,step,e_first,e_center,max(checks)))
            previous = centered
            previous_error = e_center
        assert e_center < 1.e-6 and e_clear < 1.e-6 and max(checks) < 1.e-6
        assert e_fine < 1.e-11 and .26 < e_medium < .261
        print("target %d  clear %.7g  medium %.7g  extrapolated %.5g" %
              (index,e_clear,e_medium,e_fine))
    with Path("reunion.csv").open("w",encoding="utf-8",newline="") as target:
        writer=csv.DictWriter(target,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print("PASS  %d paired clock trials. Synthetic proper times without noise." % len(rows))


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    run()
