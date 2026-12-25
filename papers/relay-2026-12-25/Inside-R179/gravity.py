"""Two homogeneous clocks on flat expanding slices. Python standard library."""
from fractions import Fraction as Q
from math import cosh, exp, expm1, log, pi, sinh, sqrt

# In the example p0 = Omega = hbar = 1 in field, time and action units.
ETA = 1.0e-5  # H_initial/Omega
R = 0.2        # a/p0
N = 10000      # relative classical action / hbar
L = 2*pi
G = 6          # independent real modes in the isotropic first shell


def rhs(state, eta):
    log_a, y, v, mean = state[:4]
    scale = exp(log_a)
    drift = scale**-3
    h = eta*sqrt((1+drift**2+R**2*(y*y+v*v))/(2+R**2))
    out = [h, v, -y-3*h*v, drift]
    for i, sign in enumerate((1, -1)):
        p = drift + sign*R*v
        f = 2*drift/(1+p*p)
        j = 4+4*i
        a, b, c, d = state[j:j+4]
        out.extend((f*c/2, f*d/2, -scale*a/2, -scale*b/2))
    return out


def step(s, dx, eta):
    def shift(v, amount):
        return [y+amount*z for y, z in zip(s, v)]
    a = rhs(s, eta)
    b = rhs(shift(a, dx/2), eta)
    c = rhs(shift(b, dx/2), eta)
    d = rhs(shift(c, dx), eta)
    return shift([i+2*j+2*k+l for i, j, k, l in zip(a, b, c, d)], dx/6)


def turn(steps, eta):
    s = [0, 1, 0, 0] + [1, 0, 0, 1]*2
    for _ in range(steps):
        s = step(s, L/steps, eta)
    delay = 0.0
    if eta:
        lo = 0
        hi = 45*pi*eta**2/(4*(1-1.5*eta))
        assert s[2] > 0 > step(s, hi, eta)[2]
        for _ in range(52):
            delay = (lo+hi)/2
            if step(s, delay, eta)[2] > 0:
                lo = delay
            else:
                hi = delay
        s = step(s, delay, eta)
    a, b, c, d, e, f, g, j = s[4:]
    assert max(abs(a*d-b*c-1), abs(e*j-f*g-1), abs(s[2])) < 1e-9
    # Relative transfer S_minus^{-1} S_plus.
    t11, t12, t21, t22 = j*a-f*c, j*b-f*d, e*c-g*a, e*d-g*b
    beta = abs(complex(t11-t22, t12+t21))/2
    return (delay, exp(s[0]), s[1], s[3], beta, (1+beta**2)**(-G/4))


def bounds():
    upper_t = L/(1-1.5*ETA)
    lo = 3*pi*ETA/((1+1.5*ETA)*(1+3*ETA*upper_t))
    hi = 3*pi*ETA/(1-1.5*ETA)
    delay = 45*pi*ETA**2/(4*(1-1.5*ETA))
    assert exp(-3*ETA*upper_t) > R
    p, q = pi*R**2/4, 2*R
    odd = exp(p)*sinh(q)-q
    even = exp(p)*cosh(q)-1
    lin = pi*R/(4*(1+R**4/4))
    assert odd < lin < 1
    flat = 2*(sqrt(1-odd**2)*(lin-odd)-odd*even)
    lip = 9/(8*sqrt(3))
    err = ETA*L**2/4*max(6*(1+lip*(1+R)), exp(ETA*L))
    err += delay/2*max(2, exp(ETA*upper_t))
    curved = flat-2*exp(2*(p+q+err))*err
    vclock = exp(-2*N*expm1(hi)**2)
    upper = (1+curved**2)**(-G/4)
    assert curved > 0.25 and upper < 0.92 and vclock > 0.999
    print("Bounds for eta=1e-5, a/p0=1/5, N=10000, B p0^2=1")
    print(f"  turn delay <= {delay:.12g}, -log r in [{lo:.12g}, {hi:.12g}]")
    print(f"  flat |beta_rel| >= {flat:.9f}, generator error <= {err:.9f}")
    print(f"  expanding |beta_rel| >= {curved:.9f}, six-mode V <= {upper:.9f}")
    print(f"  exchange model, two copies, V <= {upper*upper:.9f}")
    print(f"  translation-only clock visibility >= {vclock:.9f}")
    return lo, hi, delay, flat, curved, upper


def numerical():
    lo, hi, delay, flat, curved, upper = bounds()
    print("RK4 propagation to the first positive return turn")
    for eta in (0.0, ETA):
        row = turn(2048, eta)
        assert max(abs(x-y) for x, y in zip(row, turn(1024, eta))) < 1e-9
        shift, scale, radius, mean, beta, vis = row
        print(f"  eta={eta:g}, delay={shift:.10g}, scale={scale:.10f}, "
              f"r={radius:.10f}, common advance={mean:.10f}")
        print(f"    |beta_rel|={beta:.9f}, V_single={vis**(1/G):.9f}, V_six={vis:.9f}")
        if eta:
            assert lo < -log(radius) < hi and 0 < shift < delay
            assert beta > curved and vis < upper
            print(f"    T mismatch={2*R*(1-radius):.10f} in p0/Omega units")
            print(f"    relative comoving energy ratio={scale**3*radius**2:.10f}")
            print(f"    translational clock visibility={exp(-2*N*(1/radius-1)**2):.9f}")
            print(f"    exchange model, two copies, V={vis*vis:.9f}")
        else:
            assert beta > flat
    side = 4*pi/sqrt(2)
    volume = side**3
    energy_unit = N/(R**2*volume)  # p0^2/(hbar Omega^4)
    g_omega = 3*ETA**2/(8*pi*(2+R**2)*energy_unit)
    print("One periodic box realization")
    print(f"  side*Omega={side:.9f}, side*H0={side*ETA:.9g}")
    print(f"  p0^2/(hbar Omega^4)={energy_unit:.8f}, hbar G_N Omega^2={g_omega:.9g}")


def jets(b, signed_a):
    # At the marked point p_T = p_X = Omega = 1. Initial covariances are
    # ground-state ones. The first two derivatives of the canonical variances
    # vanish at this point. h' is common to both branches.
    h, hp = Q(1, 100), Q(-1, 10000)
    w = Q(1, 1000)
    D, K = w/b, 1+b
    grad = K*D
    ell = 1+w-4*b*w/K
    p1 = (-3*h*(1-w)-signed_a)/ell
    x1 = -3*h+signed_a
    k1 = 2*b*p1
    rate = -6*h-2*k1/K
    d1 = D*rate
    g1 = -2*h*grad
    # First form the constant term of D'' with p'' set to zero.
    d20 = D*(rate**2-6*hp-4*b*p1**2/K+2*(k1/K)**2)
    q1 = -3*h*(1+w)-signed_a
    q2 = -3*hp*(1+w)-3*h*q1
    p2 = (q2-2*b*p1*d1-b*d20)/ell
    x2 = -3*hp-3*h*x1
    k2 = 2*b*(p1*p1+p2)
    d2 = d20-4*b*D*p2/K
    g2 = grad*(4*h*h-2*hp)
    assert (1+w)*p1+b*d1 == q1
    assert (1+w)*p2+2*b*p1*d1+b*d2 == q2
    pressure1 = p1+x1+(k1*D+K*d1)/2-g1/6
    pressure2 = (p1*p1+p2+x1*x1+x2-signed_a*(p1-x1)
                 +(k2*D+2*k1*d1+K*d2)/2-g2/6)
    rho1 = p1+x1+(3*k1*D+(1+3*b)*d1+g1)/2
    return rho1, pressure1, pressure2


def source_test():
    print("Exact finite semiclassical source derivatives, p0=Omega=1")
    h, a, w = Q(1, 100), Q(1, 5), Q(1, 1000)
    for b in (Q(1, 2), Q(1), Q(2)):
        dr, dp, ddp = [r-l for r, l in zip(jets(b, a), jets(b, -a))]
        ell = 1+w-4*b*w/(1+b)
        assert not dr and dp == 4*a*w*(1-b)/((1+b)*ell)
        if b == 1:
            assert dp == 0 and ddp == 24*a*h*w/ell
            print(f"  B p0^2={b}  delta pressure'={dp}  delta pressure''={ddp}")
        else:
            print(f"  B p0^2={b}  delta pressure'={dp}")


def projected_resonance():
    # Operator estimate on the companion paper's actual reference columns.
    # pi < 22/7, duration <= 18 pi * 10^4.
    end = 18*Q(22, 7)*10**4
    hmax = Q(8, 10**18)
    assert hmax*end < Q(1, 100)
    bound = 4 + Q(3*29, 2) + Q(4*29, 2) + 4*17 + Q(9*4*17, 4)
    assert bound*(1+Q(134, 100*10000)) < 330
    err = 165*hmax*end**2
    assert err + Q(746, 100000) < Q(8, 1000)
    # e^(3/100) <= 100/97.
    assert 7*Q(100, 97) < 8
    print("Projected Resonance companion, H(t) <= 8e-18 in its units")
    print(f"  rational evolution-error addition below {float(err)+1e-9:.9f}")
    print("  combined evolution norm error below 0.008")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to retain assertions")
    numerical()
    source_test()
    projected_resonance()
    print("PASS. Six-mode propagation uses a prescribed common classical geometry.")
