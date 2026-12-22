"""Solar response audit and synthetic optical checks for Rays.md.

Python 3 standard library. Read-only, no network, no simulated observations.
All reported geometry and fitting assumptions are specified in Rays.md.
"""
from math import acos, acosh, ceil, cos, degrees, log1p, pi, sin, sqrt
from json import dumps

# Published inputs. Source links and interpretation in Rays.md.
C = 299792458.0
GM = 1.32712440041279419e20  # JPL DE440 reference, m^3/s^2
R = 6.957e8                 # IAU nominal solar radius, m
MU = GM / C**2
UNIT = MU / R
ARC = degrees(1.0)*3600
CASSINI = (1.000021, 0.000023)
VLBA = (0.9998, 0.0003)
LINES = (638.0, 6.0, 633.1)  # m/s observed, reported uncertainty, reference


def simpson(f, hi, n):
    assert n > 0 and n % 2 == 0
    step = hi/n
    return (f(0.0) + f(hi) + sum((4 if i % 2 else 2)*f(i*step)
                                   for i in range(1, n))) * step/3


def z_of_x(x):
    """For A^2=1-2m/R solve x=m/u=z sqrt(1-2z), z=m/R, weak branch."""
    assert 0 <= x <= .04
    z = x
    for _ in range(14):
        z = x/sqrt(1-2*z)
    assert abs(z*sqrt(1-2*z) - x) < 2.e-15
    return z


def optic_excess(x, stretch):
    """F(u)=H/(1-w)-1 for two exact metrics with identical clock laws."""
    z = z_of_x(x)
    A = sqrt(1-2*z)
    w = z/(1-2*z)
    # H=1/A or H=1. Avoid catastrophic cancellation when H is close to 1.
    Hminus = 2*z/(A*(1+A)) if stretch else 0.
    return (Hminus + w)/(1-w)


def bend(x, stretch, n=128):
    """Exact asymptotic bend by quadrature, x=m/b."""
    return 2*simpson(lambda t: optic_excess(x*sin(t), stretch), pi/2, n)


def abel(x, stretch, max_angle, n):
    """Direct nested integration on b=b0 sec(phi), x=m/b0."""
    def integrand(phi):
        w = cos(phi)
        if abs(w) < 1.e-14:
            return 2*(1+int(stretch))*x
        return bend(x*w, stretch, n)/w
    return simpson(integrand, max_angle, n)/pi


def log_optical_index(x, stretch):
    z = z_of_x(x)
    log_wait = -.5 * log1p(-2*z)
    # Isotropic B=R/r=4/(1+A)^2 where H=1/A.
    A = sqrt(1-2*z)
    log_B = -2*log1p(-z/(1+A)) if stretch else 0.
    return log_wait + log_B


def audit_abel(stretch):
    # Use strong enough curvature to expose any missing nonlinear factors.
    x, ratio = .03, .08
    analytic = log_optical_index(x, stretch)
    coarse = abel(x, stretch, pi/2, 64)
    integrated = abel(x, stretch, pi/2, 128)
    assert abs(analytic - integrated) < 1.e-9
    assert abs(analytic - integrated) < abs(analytic - coarse)/8
    segment = abel(x, stretch, acos(ratio), 128)
    exterior = segment - analytic + log_optical_index(x*ratio, stretch)
    cap = sqrt(1-ratio**2)*bend(x*ratio, stretch)/pi
    assert 0 < exterior < cap
    solar_bend = bend(UNIT, stretch)*ARC
    leading = 2*(1+int(stretch))*UNIT*ARC
    assert 0 < solar_bend/leading - 1 < 1.e-5
    return dict(full_analytic=analytic, full_numeric=integrated,
                finite_band_tail=exterior, tail_cap=cap,
                exact_test_metric_bend_at_nominal_b_arcsec=solar_bend)


def band(inner, outer, frac):
    """Forecast only. Assume a pointwise fractional envelope around 4 mu/b."""
    t = inner/outer
    k = 4*UNIT*C/(pi*inner)
    assert 0 < t < 1 and 0 <= frac < 1
    observed_min = k*(1-frac)*acos(t)
    tail_max = k*(1+frac)*t*sqrt(1-t*t)
    return dict(inner_solar_radii=inner, outer_solar_radii=outer,
                fractional_envelope=frac, integral_lower_m_s=observed_min,
                tail_upper_m_s=tail_max,
                required_clock_lower_m_s=observed_min-tail_max)


def audit():
    gamma, err = CASSINI
    v, dv, ref = LINES
    # Synthetic stationary endpoints, not a Cassini pass or JPL navigation model.
    def two_way_us(b):
        return 2e6*MU/C*(acosh(215/b)+acosh(1500/b))
    lag = two_way_us(6) - two_way_us(12)
    forecasts = [band(1.6, 20., 0), band(1.6, 20., .05), band(6., 20., 0)]
    assert forecasts[1]["required_clock_lower_m_s"] > 660
    assert forecasts[2]["required_clock_lower_m_s"] < v
    assert 43000 < gamma/err < 44000
    assert 0.87 < 2*UNIT*ARC < 0.88 and 1.74 < 4*UNIT*ARC < 1.76
    return {
        "reference_scales": dict(mu_m=MU, mu_over_nominal_radius=UNIT,
                                 c_mu_over_nominal_radius_m_s=C*UNIT,
                                 mu_over_c_microseconds=1e6*MU/C,
                                 integer_baseline_for_one_increment=ceil(1/UNIT)),
        "conditional_ppn_comparison": {
            "lapse_only_gamma": 0,
            "cassini_gamma_and_reported_width": CASSINI,
            "vlba_gamma_and_reported_width": VLBA,
            "cassini_widths_from_zero_not_a_p_value": gamma/err,
            "cassini_optical_response_over_prediction": 1+gamma,
            "vlba_optical_response_over_prediction": 1+VLBA[0],
            "reference_bend_at_nominal_b_arcsec_lapse_only": 2*UNIT*ARC,
            "reference_bend_at_nominal_b_arcsec_gamma_one": 4*UNIT*ARC,
            "illustrative_delay_change_us_lapse_only": lag,
            "illustrative_delay_change_us_gamma_one": 2*lag,
            "line_clock_scale_and_width": [v/ref, dv/ref],
            "clock_shift_if_lapse_fitted_to_cassini_only_m_s": (1+gamma)*ref,
        },
        "proposed_band_tests_not_data": forecasts,
        "synthetic_abel_lapse_only": audit_abel(False),
        "synthetic_abel_radial_stretch": audit_abel(True)
    }


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without optimisation.")
    print(dumps(audit(), indent=2, allow_nan=False))
