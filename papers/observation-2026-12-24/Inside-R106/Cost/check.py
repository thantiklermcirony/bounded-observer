"""R106 vacuum cost. Python 3, NumPy. No external data."""
from math import cos, cosh, exp, log, log1p, pi, sqrt
import numpy as np

q = 2**36
g = 6  # three Maxwell species times two polarizations
w, h = .05, log(2)
r = exp(2*h/3)
A = 2*pi/((r+1/r)*cosh(h)**(2/3)-2)
coeff = {-1: A*r, 0: 2*A, 1: A/r}


def shell(low, high):
    # Lower bound on number of lattice momenta per q, per polarization.
    delta = sqrt(3)*pi/(q**(1/3))
    return ((high-delta)**3-(low+delta)**3)/(6*pi*pi)


def odd(a, b, high):
    z = high**2*a*b
    assert z < 6
    return z/(2*(1-z/6))


def certificates():
    assert 21.92 < coeff[0] < 21.94 and 17.39 < coeff[-1] < 17.42
    assert 1+coeff[0]*4/(3*w)*exp(.01*(1+h+w)) < 600
    # Bootstrap from R105 for either active branch.
    assert sqrt(1-600*(1.3+1.3**(2/3))/q) > .999
    assert (600*(1.3+(2/3)*1.3**(2/3)))/(2*.999*q) < 1e-7
    assert 1.00001 + 1.8e-7 < 1.001
    assert 1/sqrt(1-600*(1.3+1.3**(2/3))/q) < 1.000001
    assert 1.00001*exp(-1+.006+1.000001*1.8)/2 < 1.3
    assert .5*exp(-1-.006) > .18
    assert sqrt(1+(.19+.19**(2/3))/q) < 1.00001
    areas = {}
    for j, low, high in [(-1,.18,.21), (0,.30,.33)]:
        vmin = exp(j*h-w-.006)/2
        vmax = 1.00001*exp(j*h+w+.006+1.8e-6)/2
        assert low < vmin**(2/3)/(2*1.001)
        assert vmax**(2/3)/(2*.999) < high
        base = coeff[j]*exp(2*j*h/3)/2**(5/3)
        gain = .01*(1+abs(j*h))+2*.006/3
        assert (1.00001*exp(1.8e-6))**(2/3) < exp(.00001)
        areas[j] = (base*exp(-gain)/1.001,
                    base*exp(gain+.00001)*cosh((2/3+.01)*w)/.999)
    assert .47 < vmin < vmax < .53
    assert (1.001/.47)**2 < 4.54
    # The reciprocal integral is small throughout the central 80% of the pulse.
    floor = coeff[0]*4/(3*w)*cos(.4*pi)**4*exp(-.0105)
    assert floor > 5.25
    assert .033*(.2+.8/(1+floor)) < .011
    assert areas[0][0] > 6.57 and areas[0][1]+.033 < 7.28
    delta = sqrt(3)*pi/(q**(1/3))
    print("Central pulse, finite box. Cutoff, |beta|/kappa floor, vacuum floor, larger endpoint floor")
    for high, ev, ea in [(1.3,5.1,.5), (1.5,11.5,1.), (2.5,150.,11.), (3.,275.,21.)]:
        slope = (6.57-(7.28+.011)*odd(7.28,.011,high))/2
        vac = g*slope**2*(high-2*delta)**6/(12*pi**2*.53**(4/3))
        arbitrary = vac/(2*(1+sqrt(1+slope**2*high**2)))
        assert vac > ev and arbitrary > ea
        print(f"{high:.1f} {slope:.7f} {vac:.5f} {arbitrary:.5f} (rounded)")
    print("unperturbed density < 4.54 at either endpoint")
    # First pulse relative to an idle branch.
    assert areas[-1][0] > 3.13 and areas[-1][1]+.021 < 3.69
    first = (3.13-(3.69+.021)*odd(3.69,.021,.2))/2
    assert first > 1.55 and shell(.1,.2) > .00011
    Dmin = g*.00011*q*log1p(.155**2)/4
    assert Dmin > 260000
    print("First pulse, .1 <= kappa <= .2, vacuum minus log overlap > 260000")
    print("Conservative continuum bound from central area alone")
    amplitude = log1p(6.57/.033)
    Qmin = (48*amplitude**2+amplitude**4)/.033**3
    energy = (9*pi*Qmin/8)**(4/3)/12
    print(f"Q >= {Qmin:.6e}, density >= {g*energy/(2*pi**2*.53**(4/3)):.6e}")
    # Suppressing idle-branch visibility loss to <=.005 by a larger baseline.
    eps = -log(.995)
    Rmin = (6.57/.033)/np.expm1(sqrt(64*pi*eps*.033**3/(48*g*q)))
    print(f"Continuum baseline multiplier necessary for idle visibility >= .995 at fixed q: {Rmin:.5e}")


def profile(j, n, amplitude=1.):
    # Midpoint samples on the limiting, prescribed background V/q=exp(s)/2.
    ds = 2*w/n
    u = -w + (np.arange(n)+.5)*ds
    omega = pi/(2*w)
    C, S = np.cos(omega*u), np.sin(omega*u)
    c = amplitude * coeff[j]*4/(3*w)
    F = c*C**4
    Fs = -4*c*omega*C**3*S
    Fss = 4*c*omega**2*C*C*(3*S*S-C*C)
    b = (.5*np.exp(j*h+u))**(2/3)/2
    f1 = -.5*Fs/(1+F)
    f2 = -.5*Fss/(1+F)+2*f1*f1
    U = (f2-(2/3)*f1+f1*f1)/(b*b)
    dt = ds*b
    Q = U**2 @ dt
    return F, dt, Q


def trace_check(n, cutoff, step):
    F, dt, Q = profile(0, n)
    # Exact evolution on each constant-coefficient slice. No potential U in this solve.
    k = np.arange(step/2, cutoff, step)
    a = np.ones(k.size, complex)
    b = a.copy()
    for z, duration in zip(1+F, dt):
        c, s = np.cos(k*duration), -1j*np.sin(k*duration)
        a, b = c*a+s*z*b, c*b+(s/z)*a
    beta = abs((a-b)/2)
    alpha = abs((a+b)/2)
    assert max(abs(alpha**2-beta**2-1)) < .0001
    trace = step*sum(k**2*np.log1p(beta**2))
    integral = step*sum(k**3*beta**2)
    relative = trace/(pi*Q/8)-1
    print(f"slices {n}, cutoff {cutoff}, dk {step}, trace relative error {relative:+.4e}, integral k^3 n {integral:.6e}")
    assert integral > (9*trace)**(4/3)/12
    return relative


def tests():
    certificates()
    print("Limiting Einstein profile on a prescribed background")
    Q = {}
    for j in [-1,0,1]:
        F, dt, Q[j] = profile(j, 8192)
        print(f"stage {j:+d}, duration {dt.sum():.7f}, area {F@dt:.7f}, Q {Q[j]:.6e}")
    loss = g/(64*pi)*(sqrt(Q[-1]+Q[1])-sqrt(Q[0]))**2
    print(f"Continuum lower bound on final minus log relative overlap / q {loss:.6e}")
    assert loss > 1.e6
    for m in [100, 10000, 1000000, 100000000]:
        F, dt, Qm = profile(0,8192,1/m)
        assert abs(m*(F@dt)-(profile(0,8192)[0]@dt)) < 1.e-10
        print(f"Baseline {m:9d}, central Q {Qm:.6e}, scaled Q {m*m*Qm:.6e}")
    coarse = trace_check(2048, 6000, 4.)
    fine = trace_check(4096, 12000, 2.)
    assert abs(fine) < abs(coarse) and abs(fine) < .002
    print("PASS")


if __name__ == "__main__":
    tests()
