"""Numerical checks for LineTest.md. Standard library only. See the note for inputs."""
from fractions import Fraction as F
from math import exp, factorial, isclose, log, pi, sin, sqrt
from cmath import exp as cexp


def close(x, y):
    assert isclose(x, y, rel_tol=1e-12), (x, y)


def recoil():
    # Natural units, (M_e,M_g)=(5,3), g-momentum along -z.
    # The two rational points are null transfer and spacelike transfer.
    a, b = F(1, 7), F(3, 11)
    eta = (-1, 1, 1, 1)

    def dot(v, w):
        return sum(s*x*y for s, x, y in zip(eta, v, w))

    for energy, momentum in [(F(17, 5), F(8, 5)), (F(5), F(4))]:
        p = (5+energy, 0, 0, -momentum)
        q = (5-energy, 0, 0, momentum)
        t, d = dot(q, q), dot(p, q)
        assert d == -16

        def matrix(i, j):
            g = eta[i] if i == j else 0
            return (a*(t*p[i]*p[j]-d*(p[i]*q[j]+q[i]*p[j])+d*d*g)
                    + b*(q[i]*q[j]-t*g))

        for j in range(4):
            assert dot(q, [matrix(i, j) for i in range(4)]) == 0
        assert matrix(1, 1) == matrix(2, 2) and matrix(1, 2) == 0
        if t == 0:
            trace = sum(eta[i]*matrix(i, i) for i in range(4))
            assert trace == 2*d*d*a
            jstar = -trace / 10
            assert jstar == -4*5*momentum**2*a
            assert momentum*trace**2/(2*25) == 2*momentum*jstar**2
    print("Spin-zero Ward, TT, null trace and recoil normalization checked.")


def box_test():
    # Choose nonunit hbar,c,G,sigma,V and complex line matrix elements.
    h, c0, g, sigma, volume, k, r = 2.2, 3.4, 4.5, 0.13, 143., 1.3, 2.9
    w = k*c0

    def rate(j):
        coupling2 = 4*pi*g*sigma*abs(j)**2*h*c0**2/(2*w*volume)
        up_area = (2*pi/h**2)*coupling2*volume/c0
        density = volume*4*pi*k**2/((2*pi)**3*c0)
        down = (2*pi/h**2)*coupling2*density
        close(down, 2*g*sigma*k*abs(j)**2/h)
        close(up_area, 2*pi**2*down/k**2)
        return down

    def kernel(a, b):
        return g*sigma*a.conjugate()*b*cexp(1j*k*r)/r

    a, b = 1.4-2.1j, -2.3+0.1j
    scale = sqrt(rate(a)*rate(b))
    close(abs(kernel(a, b))/h, scale/(2*k*r))
    damping = (kernel(a, b)-kernel(b, a).conjugate())/(1j*h)
    expect = scale*a.conjugate()*b/abs(a*b)*sin(k*r)/(k*r)
    assert abs(damping-expect) < 1e-13 * scale
    print("One-mode absorption, density of states and two-source kernel checked.")


# Rounded CODATA values. A charge printed in eV means j*c^2.
H = 6.582119569e-16  # hbar in eV s
C = 299792458
G = 6.67430e-11
MP = 1.220890e28
U = 931.49410372e6
ALPHA = 0.0072973525643
SIGMA_WINDOW = 1/80000


def rate(energy, charge):
    return 2*energy/H*(charge/MP)**2  # sigma = 1


def germanium():
    # Table I, published lab means (ms), Lorentz factors and rest half-lives.
    rows = [(410, 51.0, 1.3957, 25.4), (410, 47.7, 1.3954, 23.7),
            (245, 48.1, 1.3957, 23.9), (245, 44.5, 1.3954, 22.1)]
    print("\nGe-72, calculated vs published rest half-lives, ms")
    for mhz, tau_lab, gamma, half in rows:
        calc = tau_lab*log(2)/gamma
        assert abs(calc-half) < 0.1
        print(f"{mhz}: {calc:.3f} vs {half:.1f}")
    total = log(2)/0.0239
    gap = 691430.
    mg = 72*U  # rounded mass for scale
    me = mg+gap
    emitted = gap*(1-gap/(2*me))
    split = gap**2*(1/mg+1/me)/2
    cap = MP*sqrt(total*H/(2*emitted))
    close(rate(emitted, cap), total)
    print(f"Total rate {total:.6g} /s, hbar*rate {H*total:.6g} eV")
    print(f"Emission {emitted:.6f} eV, free absorption higher by {split:.6g} eV")
    print(f"Recoil separation / natural width {split/(H*total):.6g}")
    print(f"Central sqrt(sigma)*abs(j*) ceiling {cap/U:.6g} u")
    x = gap*6e-15/(H*C)
    print(f"kR for 6 fm {x:.6g}")
    for name, j in [("Whole mass scale", mg),
                    ("Conditional stationary envelope scale", 2*mg*x*x/3)]:
        branch = rate(emitted, j)/total
        print(f"{name}: {j:.6g} eV, branch/sigma {branch:.6g}, "
              f"at solar window edge {branch*SIGMA_WINDOW:.6g}")


def hydrogen():
    def moment(n):  # times sqrt(2)
        def integral(p):
            return factorial(p)*F(2, 3)**(p+1)
        return 2*integral(n+2)-integral(n+3)

    assert moment(0) == 0
    assert moment(-1) == F(8, 27) and moment(2) == -F(1024, 243)
    # In units mu alpha^2 / sqrt(2)
    j0 = -moment(-1)
    radius = -F(3, 8)**2*moment(2)/6
    j = j0+radius
    assert j == F(-16, 81) == F(3, 8)**2*moment(2)/3
    mu = 1/(1/510998.95 + 1/938272088.)
    gap = 3*mu*ALPHA**2/8
    charge = float(j)*mu*ALPHA**2/sqrt(2)
    down = rate(gap, charge)
    area = 2*pi**2*down*(H*C/gap)**2
    print(f"\nH 2S: Coulomb gap {gap:.6g} eV, abs(j) {abs(charge):.6g} eV")
    print(f"Rate/sigma {down:.6g} /s, branch/sigma {down*0.12:.6g}, "
          f"integrated absorption/sigma {area:.6g} m^2/s")
    print(f"Branch at solar window edge {down*0.12*SIGMA_WINDOW:.6g}")


def sum_rule():
    # Density inequality alone. Isotropic 3D oscillator hbar=m=omega0=1,
    # <r^2>=3/2. Radial states have Omega_n=2n. Vary c in this check.
    print("\nOscillator density inequality, fraction of the band ceiling")
    for n_max, k_max in [(1, .01), (1, .8), (4, .8), (10, 3.)]:
        lhs, rising = 0., 1.
        for n in range(1, n_max+1):
            rising *= n+.5
            k = k_max*n/n_max
            z = k*k/4
            element2 = exp(-2*z)*z**(2*n)/(factorial(n)*rising)
            lhs += 2*n*element2/(k*k)
        rhs = 1.5*k_max**2/18
        assert 0 < lhs <= rhs
        if n_max == 1:
            close(lhs/rhs, exp(-k_max**2/2))
        print(f"n_max={n_max}, k_max={k_max:g}: {lhs/rhs:.8g}")


def pressure_scales():
    print("\nPressure model, conditional ceilings at sigma=1")
    for name, m, r, w, q in [
        ("Lab example", 1e3, 1., 1e5, 1e12),
        ("Earth scale", 5.97e24, 6.37e6, 2*pi*.8146566e-3, 5506)]:
        x = w*r/C
        band_area = 8*pi**2*G*m*x*x/(9*C)
        cap = (4/9)*G*m/(r*C**2)*x**3
        close(band_area, 2*pi**2*cap*w/(w/C)**2)
        print(f"{name}: kR {x:.6g}, band area {band_area:.6g} m^2/s, "
              f"rate/omega {cap:.6g}, rate/damping {q*cap:.6g}")


if __name__ == "__main__":
    recoil()
    box_test()
    germanium()
    hydrogen()
    sum_rule()
    pressure_scales()
