"""Checks for Background.md. All lengths in periods, c=hbar=1."""
from fractions import Fraction as F
from math import cos, exp, log, pi, sin, sqrt


def radial_moment(lo, hi, n):
    return 3*(hi**(n+3)-lo**(n+3))/((n+3)*(hi**3-lo**3))


def receiver():
    shells = [(F(a,100), F(a+8,100)) for a in (96,164,396)]
    v = [radial_moment(a,b,-1) for a,b in shells]
    mean = [radial_moment(a,b,1) for a,b in shells]
    w = (v[0]-v[2])/(v[1]-v[2])
    coef = [1,-w,w-1]
    assert sum(coef)==0 and sum(c*d for c,d in zip(coef,v))==0
    curvature = sum(c*d for c,d in zip(coef,mean))/2
    assert 0 < curvature < F(3,2)
    kappa = sqrt(4*pi)
    scale = (v[0]-v[1])/kappa
    print("Shell cancellation: constant and linear retarded terms vanish exactly")
    print(f"w={float(w):.9f}, curvature bound={float(curvature):.9g}")
    print(f"Two-shell phase per mass at a=.1: {-0.2*scale:.9g} rad")
    print(f"One full phase cycle every {2*pi/(.2*scale):.9g} Planck masses")
    print(f"Inner-only, bare free-wave phase per mass: {-0.2*v[0]/kappa:.9g} rad")
    vis = exp(-.02*.39)
    score = vis*sin(.8)
    print(f"Three-shell reference lower bound {score:.9g}")
    assert score > .711
    sigma = 1/80000
    lower = exp(-.0078*sigma)*sin(.8*sigma)
    upper = sin(1.2*sigma)
    gap = min(5e-6-1e-6,lower-1e-6-5e-6)
    trials = 1600000000000
    wrong = exp(-trials*gap**2/2)
    assert lower > 9.99e-6 and upper < 1.5e-5 and wrong < 3.1e-6
    print(f"At sigma=1/80000 the score interval is [{lower:.8g}, {upper:.8g}]")
    print(f"At {trials} trials with bias 1e-6, either error <= {wrong:.6g}")
    return score


def profile():
    # Separate factors of pi and d from radial integrals. w=A(1-x^2).
    A = F(15,8)  # A/(pi*d^3)
    assert 4*A*(F(1,3)-F(1,5))==1
    assert 4*A*A*(F(1,3)-F(2,5)+F(1,7))==F(15,14)
    assert 16*A*A/5==F(45,4)
    # Cumulative mass M(x) = (5*x^3 - 3*x^5)/2.
    inner = (F(25,5)-F(30,7)+F(9,9))/4
    assert inner+1 == F(10,7)
    # Squared derivative integral in units m^2/(2L) outside L.
    cut, original = 4*(1-F(1,2)), 1
    assert cut-original == 1
    print("Parabolic ball normalization, Coulomb energy and finite tail checked")


def cutoff_number(ratio):
    # Free gradient coordinate contribution pi*N/m^2. Ratio = L/d.
    # Midpoint integration on log(kL); asymptotic evidence only.
    n, low, high = 80000, -10., log(ratio*40)
    step = (high-low)/n

    def sinc(x):
        return sin(x)/x

    def w(x):
        if x < .2:
            # 15*j_2(x)/x^2 by even series.
            return 1+x*x*(-1/14+x*x*(1/504+x*x*(-1/33264+x*x/3459456)))
        return 15*((3-x*x)*sin(x)-3*x*cos(x))/x**5

    total = 0.
    for i in range(n):
        t = exp(low+(i+.5)*step)
        total += (w(t/ratio)+sinc(t)-2*sinc(2*t))**2
    return step*total


def energy_bounds(eps,m,s,d=.06,L=6):
    kappa = sqrt(4*pi)
    omega = 2*pi
    ell = 1e-4
    w2 = 15/(14*pi*d**3)
    grad = sqrt(45/(4*pi*d**5))
    D = 10/(7*4*pi*d)+ell**2*w2/omega**2
    A = sqrt(w2+ell**2*grad**2/omega**2)
    B = sqrt(grad*A/2)
    U = kappa*m*sqrt(D)
    e_bg = U**2/2+m*m/(2*L)
    e_sig = 2.15e14
    p = 1.5/s
    E = sqrt(eps*p*p/(2*m)+(sqrt(e_bg)+sqrt(e_sig)+U)**2)+.1*sqrt(3.5)
    T = 1.51
    force = kappa*m*(2*A*E+B)
    motion = s+eps*(p*T+force*T*T/2)/m
    integrated = s*T+eps*(p*T*T/2+force*T**3/6)/m
    error = .2*kappa*sqrt(.17)*m*grad*integrated
    potential = eps*m*(15/(8*d)+kappa**2*ell**2*15/(8*pi*d**3*omega**2))
    return D, A, B, U, e_bg, E, force, motion, error, potential


def stream_bounds():
    m, eps, v, r, ell, q0 = 1e6, 1e-30, 1e-7, .061, 1e-4, 2e4
    kappa, omega = sqrt(4*pi), 2*pi
    volume = 4*pi*.05**3/3
    potential = kappa*r*r*m/(2*volume)
    clock = omega**2*r*r  # inverse volume Jacobian <= 2
    alpha = ell**2*(1+omega)
    shift = q0*omega*(ell**2+v*v)
    err = (shift+alpha*(5*potential+clock*q0))/(1-alpha*clock)
    monopole = 2*v*m/(.96*kappa)
    signal = pi*volume/.96*(err+q0*(omega+2)*v)
    compact = kappa*eps*(4*potential+clock*(q0+err))
    print("Conditional mobile stream, m=1e6, maximum speed 1e-7")
    print(f"  U0={potential:.7g}, Q error={err:.7g}, metric amplitude <={compact:.7g}")
    print(f"  rest residual={monopole:.7g}, clock residual={signal:.7g}")
    print(f"  combined reading error <= {monopole+signal:.7g}")
    assert err < 4.7 and monopole+signal < .068


if __name__ == "__main__":
    score = receiver()
    profile()
    print("Free gradient coordinate: L/d, pi*N/m^2, remainder after log(L/d)")
    for ratio in (100, 1000, 10000):
        value = cutoff_number(ratio)
        print(f"  {ratio}: {value:.6f} {value-log(ratio):.6f}")
    print("Moving common mass. m=1e8, eps=1e-30, rms radius s=1e-18")
    names = ["D", "A", "B", "U", "background energy cap", "sqrt energy cap",
             "force rms cap", "position rms cap", "score error cap", "static potential cap"]
    vals = energy_bounds(1e-30,1e8,1e-18)
    for name,x in zip(names,vals):
        print(f"  {name}: {x:.8g}")
    assert score-vals[8] > .71
    print("Varying eps with s=sqrt(eps/m), m=1e8. Score error caps:")
    for p in (24,26,28,30,32):
        eps = 10.**(-p)
        error = energy_bounds(eps,1e8,sqrt(eps/1e8))[8]
        print(f"  1e-{p}: {error:.8g}")
    stream_bounds()
