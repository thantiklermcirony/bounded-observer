"""Arithmetic for Mobile.md. Run with Python 3, standard library only."""
from fractions import Fraction as F
from math import fsum, sqrt


def check_bounds():
    """All inequalities here are rational. Use 3.14 < pi < 22/7."""
    lo_pi, hi_pi = F("3.14"), F(22, 7)
    lo_root, hi_root = F("1.77"), F("1.773")
    assert lo_root**2 < lo_pi < hi_pi < hi_root**2
    w, w2, ell2 = 7, 40, F("1e-8")
    assert 2*hi_pi < w and 4*hi_pi**2 < w2
    amin, amax = F(".01"), F(".05")
    radial = (amax**2-amin**2)/2
    vol = 4*hi_pi*amax**3/3
    assert radial == F(".0012")
    invnorm = 4*lo_pi*(F(".035")**3-F(".025")**3)/3
    assert 1/invnorm < 10000 and 1/(invnorm*F(".0025")) < 4000000
    assert 4*hi_pi*F(".06")**3/3 < F(".001")
    assert w2*hi_pi*10000/(2*ell2) < F("6.3e13")
    print("Profile, initial energy and rest energy bounds hold")

    # Work uniformly in eta=10^20/M <= 1. A quantity multiplying eta
    # is tested by its coefficient. Products use eta^2 <= eta.
    mass = 10**20
    trial = F("1e-5")
    rinv, tilt = 101, F("1.01")
    relative = 2*trial/amin
    assert 1/(amin-2*trial) < rinv
    assert 1/((1-trial)*(1-relative)) < tilt  # exp(x) <= 1/(1-x)
    assert w2*tilt*radial < F(".05")
    assert 2*rinv*(1+trial)*F(".05") < 12
    q_bound = hi_root*10000/(1-15*ell2*12)
    osc, field = 20000, 300000
    assert q_bound < osc and 12*q_bound < field
    assert hi_root*10000+14*ell2*field < osc
    tz, q = 1000, 800000
    assert F(".05")*osc <= tz and w2*osc <= q
    p, g, dt, qt = 110000, 40000000, 110000, 150000
    assert rinv*tz < p and rinv*(tz+field) < g
    assert rinv*(tz+trial*(tz+field)) < dt
    assert w*(osc+ell2*field)+ell2*dt < qt
    acc = F("4e-7")
    assert F(q*(g+p), mass) < acc
    dx = 80000000
    assert 2*g <= dx

    # Material and cone derivatives
    cx, bx, nux = 500, F("6e-6"), F(".0002")
    assert ell2*cx/(1-ell2) < bx
    assert w*(bx+trial) < nux
    lx, qx, mx = 11000000, 900000000, 2*10**21
    assert (hi_root*4000000+2*(nux*(osc+ell2*field)
                               +w*ell2*(cx*field+dx))) < lx
    assert w2*(cx*osc+lx+ell2*(2*cx*field+dx)) < qx
    assert w2/ell2*(osc*lx+(osc+ell2*field)*(lx+ell2*(cx*field+dx))) < mx
    h, ht, tzx = 41000, 310000, 300000
    assert w2*tilt*amax*osc < h
    assert w2*tilt*amax*(qt+osc*(acc+rinv*trial)) < ht
    assert (8*h+2*(amax-amin)*ht*2/(1-trial))/2 < tzx
    px = gx = 2*10**10
    assert rinv*(tzx+2*p) < px and rinv*(tzx+dx+2*g) < gx
    accx = F(".001")
    assert (qx*(g+p)+q*(gx+px+p)+acc*mx)/mass < accx
    angle, offset = F("1e-6"), F("2e-6")
    assert 2*acc < angle < trial and 2*angle <= offset
    assert 2*accx == F(".002") and 4*accx == F(".004") < F(".5")
    assert osc*w*(ell2+angle**2)+w*ell2*field < F(".023")
    print("Two periods  |theta| <= 1e-6 eta  |R-a| <= 2e-6 eta"
          "  |R_a-1| <= 0.004 eta")
    print("Scaled oscillator return at one period < 0.023")

    # Compare at the same material labels
    amp = F(".00021")
    assert (offset+amax*angle**2)/(amin-offset) < amp
    assert 14*(osc+ell2*field)*angle**2 < F("3e-7")
    assert 15*ell2 == F("1.5e-7")
    chi_coef = w2*radial/2
    assert 2*chi_coef <= F(".048")
    assert chi_coef*(2*amp*osc+8*offset*osc) <= F(".21")
    assert rinv*F(".048") <= F("4.85")
    assert rinv*(F(".21")+offset*field) <= 82
    delta = (82+F("4.85")*F("3e-7"))/(1-F("4.85")*F("1.5e-7"))
    assert delta < 83
    dq = F("1.4e-5")
    assert F("3e-7")+F("1.5e-7")*83 < dq
    assert 14*((osc+ell2*field)*angle**2+ell2*83) < F("1.3e-5")
    print("Relative to pinned dynamics  delta d < 83 eta"
          "  delta Q < 1.4e-5 eta  delta L < 1.3e-5 eta")

    # Receiver, tilted times, and comparison of classical scores
    assert F("1.49")-F("1.04")-amax-offset > 0
    assert F("1.51")-F(".96")+amax+offset < 1
    assert F("1.51")+amax+offset < F("1.64")
    assert F("1.49")-F("1.04")-F(".04") == F(".41")
    assert F("1.51")-F(".96")+F(".04") == F(".59")
    assert angle/(1-angle) < F("2e-6")
    assert osc*F("2e-6")+dq+qt*offset < F(".35")
    scale = hi_pi*vol/F(".96")
    err = F(".00061")
    assert scale*F(".35") < err
    assert 15*ell2*field+osc*w*ell2 < F(".047")
    low = lo_pi*lo_root/F("1.04")*(1-20*F(".09")**2)-scale*F(".047")-err
    high = hi_pi*hi_root/F(".96")+scale*F(".047")+err
    assert low > F("4.45") and high < F("5.82")
    assert F(".2")*err == F(".000122")
    assert F(".2")*high < lo_pi/2
    x = F(".2")*F("4.45")
    assert F(".996")*(x-x**3/6) > F(".76")
    assert 4*lo_pi*F("4.45")**2/F(".55") > 450
    print("Energy beyond radius 0.5 at the end of one period > 450")
    print("Shell error < 0.00061 eta  4.45 < mu < 5.82")
    print("Score sensitivity < 0.000122 eta."
          " At assumed visibility 0.996, score > 0.76")


def simpson(f, a, b, n=512):
    h = (b-a)/n
    interior = fsum((4 if j % 2 else 2)*f(a+j*h) for j in range(1, n))
    return h*(f(a)+interior+f(b))/3


def cone_check():
    """Single expanding layer, q(s)=R(s)(1+s^2), radius a+v*s.
    Suppress the common label factor a^2. No coupled PDE is simulated.
    """
    a, v = .12, .075
    proper = sqrt(1-v*v)

    def chi(t, r):
        low = max(0., (t-r-a)/(1+v))
        high = min(t, (t-r+a)/(1-v), (t+r-a)/(1+v))
        if low >= high:
            return 0.
        return -proper/2*((high-low)+(high**3-low**3)/3)

    def gradients(t, r):
        # Table of direct and reflected crossings.
        plus = minus = image = 0.
        if r > a+v*t and t >= r-a:
            s = (t-r+a)/(1-v)
            plus = proper*(1+s*s)/(1-v)
        if r < a+v*t and t >= a-r:
            s = (t+r-a)/(1+v)
            minus = proper*(1+s*s)/(1+v)
        if t >= r+a:
            s = (t-r-a)/(1+v)
            image = proper*(1+s*s)/(1+v)
        return (-plus-minus+image)/2, (plus-minus-image)/2

    h = 1.e-5
    for t, r in ((.04, .8), (.7, .8), (1.2, .8), (.10, .06), (1., .06)):
        dt, dr = gradients(t, r)
        assert abs(dt-(chi(t+h, r)-chi(t-h, r))/(2*h)) < 2.e-9
        assert abs(dr-(chi(t, r+h)-chi(t, r-h))/(2*h)) < 2.e-9

    # Direct three-dimensional point Green function vs moving delay
    # average vs the odd one-dimensional closed integral.
    t, r = 1.2, .8

    def delay_weight(w):
        s = (t-r+w*a)/(1-w*v)
        return proper*(a+v*s)*(1+s*s)/(1-w*v)

    def angular_weight(u):
        def distance(s):
            radius = a+v*s
            return sqrt(r*r+radius**2-2*r*radius*u)

        low, high = 0., t
        for _ in range(60):
            s = (low+high)/2
            if s+distance(s) < t:
                low = s
            else:
                high = s
        radius, length = a+v*s, distance(s)
        jacobian = 1+v*(radius-r*u)/length
        return r*proper*radius*(1+s*s)/(length*jacobian)

    for kernel in (delay_weight, angular_weight):
        assert abs(chi(t, r)+simpson(kernel, -1., 1.)/2) < 2.e-10
    print("Moving layer checked on both sides and after central reflection.")
    print("Angle, delay and half-line integral agree to 2e-10 in the example.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    check_bounds()
    cone_check()
