"""R82 crossing and phase audit. Run with Python, mpmath and NumPy."""
from mpmath import mp
import numpy as np
from numpy.polynomial import Polynomial

if not __debug__:
    raise RuntimeError("Enable assertions")

mp.dps = 60
i, pi = mp.j, mp.pi
eps = mp.mpf('1e-48')
nodes = [mp.mpf(s) for s in ('.5', '1', '1.7')]
delays = [mp.mpf(s) for s in ('.125', '2', '11')]
# Unit mass, x = sinh u, E = 2 cosh(u/2).
def dx_dE(x):
    u = mp.asinh(x)
    return mp.cosh(u) / mp.sinh(u/2)


coeffs = [2*dx_dE(x)/delay for x, delay in zip(nodes, delays)]


def polynomial(x, rs, cs):
    # G=N/D with a=b=1. F extends analytically at every real zero of D.
    prod = (x*0 + 1)
    for r in rs:
        prod *= (r*r-x*x)
    n, d = (x*x-1)*prod, x*prod
    for j, c in enumerate(cs):
        term = x*x*2*c
        for k, r in enumerate(rs):
            if k != j:
                term *= (r*r-x*x)
        n += term
    return n, d


def factor(x):
    n, d = polynomial(x, nodes, coeffs)
    return (n-i*d)/(n+i*d)


def gamma_phase(u):
    z = u/(2*i*pi)
    def num(t):
        return mp.gamma(mp.mpf('.5')+t) * mp.gamma(1-t)
    return -num(z)/num(-z)


eye = mp.eye(4)
swap = mp.matrix([[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]])
c1 = mp.matrix([[0,0,1,0],[0,0,0,1],[-1,0,0,0],[0,-1,0,0]])


def turn(a):
    t = mp.matrix(4)
    for y in range(4):
        for z in range(4):
            t[y,z] = a[(z//2)*2 + y%2, (y//2)*2 + z%2]
    return c1*t*c1


def scatter(u, dressed):
    p = gamma_phase(u) * (factor(mp.sinh(u)) if dressed else 1)
    return (u*eye-i*pi*swap) * (p/(u-i*pi))


assert turn(eye) == -eye and turn(swap) == swap-eye
assert factor(mp.mpf(0)) == 1
grid = [mp.mpf(r)/4+i*pi*mp.mpf(k)/16
        for r in (-12,-4,-1,0,1,4,12) for k in (0,1,3,8,13,15)]
for dressed in (False, True):
    S = lambda u: scatter(u, dressed)
    assert S(mp.mpf(0)) == -swap
    assert mp.norm(S(i*pi-i*mp.mpf('1e-24'))-(eye-swap)) < mp.mpf('1e-21')
    for u in grid:
        x = mp.sinh(u)
        if u.imag:
            assert abs(factor(x)) < 1
        if u:
            assert mp.norm(turn(S(u))-S(i*pi-u)) < eps
        assert mp.norm(S(u)*S(-u)-eye) < eps
        assert mp.norm(S(u).H-S(-u.conjugate())) < eps
print("Gamma and dressed 4x4 matrices passed unitarity and Hermitian analyticity")
print("at 42 points each, crossing at 41 regular pairs each (tolerance 1e-48).")
print("Endpoints S(0)=-P and limiting S(i*pi)=I-P checked.")
# Changing the sign of g at fixed crossing strip fails the projective condition.
for g in [pi, -pi, pi/2]:
    u = mp.mpf('.8')
    residual = abs(i*u/g + i*(i*pi-u)/g + 1)
    assert abs(residual - abs(1-pi/g)) < eps
    print("g/pi = %4.1f  crossing ratio residual = %.1f" % (g/pi, residual))


def block(x,s):
    return (x-i*s)/(x+i*s)


a = lambda x: block(x,mp.mpf(1)/2)**2
b = lambda x: block(x,mp.mpf(1)/4)*block(x,mp.mpf(13)/16)
assert abs(a(1)-b(1)) < eps
slope = lambda f,x: mp.im(mp.diff(f,x)/f(x))
assert abs(slope(a,1)-slope(b,1)-mp.mpf(64)/425) < eps
print("Two-block test passed, equal phase at x=1, slope gap 64/425.")
print("Three-node interpolation, mass 1")
for x, delay in zip(nodes, delays):
    u = mp.asinh(x)
    assert mp.norm(scatter(u,False)-scatter(u,True)) < eps
    actual = slope(factor,x) * dx_dE(x)
    assert abs(actual-delay) < eps
    print("x = %.1f   complex matrix matched   added d(arg S)/dE = %.6f" % (x, actual))

# Differentiate the actual channel amplitudes without cancelling their scalar.
for dressed in (False, True):
    def eigen(u, odd):
        matrix = scatter(u, dressed)
        return matrix[1,1] - matrix[1,2] if odd else matrix[0,0]

    for u in map(mp.asinh, nodes):
        observed = (slope(lambda r: eigen(r,True),u)
                    - slope(lambda r: eigen(r,False),u)) / mp.sinh(u/2)
        assert abs(observed + 2*pi/((u*u+pi*pi)*mp.sinh(u/2))) < eps
print("The singlet minus triplet Smith delay matched the same curve in both models.")

# A finite-width Fourier test. Common outgoing profile after the bare collision.
N, D = polynomial(Polynomial([0.,1.]), list(map(float,nodes)), list(map(float,coeffs)))
count = 2**17
u0 = np.arcsinh(1.)
dE = 0.16/count
offset = dE*(np.arange(count)-count//2)
E = 2*np.cosh(u0/2)+offset
u = 2*np.arccosh(E/2)
x = np.sinh(u)
amp = np.where(abs(offset) < .04, np.cos(np.pi*offset/.08)**4, 0.)
F = (N(x)-1j*D(x))/(N(x)+1j*D(x))


def mean_time(wave, step=1):
    weight = np.abs(np.fft.fft(wave[::step]))**2
    t = np.fft.fftfreq(len(weight), dE*step)*2*np.pi
    return np.average(t, weights=weight)


measured = mean_time(amp*F)-mean_time(amp)
phase_x = 2*(N.deriv()(x)*D(x)-D.deriv()(x)*N(x))/(N(x)**2+D(x)**2)
expected = np.average(phase_x*np.cosh(u)/np.sinh(u/2), weights=amp**2)
assert np.max(abs(abs(F)-1)) < 1e-13
assert abs(measured-expected) < 1e-9 and measured > 0
assert abs(measured-(mean_time(amp*F,2)-mean_time(amp,2))) < 1e-8
assert np.max(phase_x*np.cosh(u)/np.sinh(u/2)) > 80000
phase = np.unwrap(np.angle(F))
assert np.min(np.diff(phase)) > 0
within = phase[np.abs(offset) < .04]
assert 2*np.pi < within[-1]-within[0] < 2.1*np.pi
print("Finite band FFT centroid shift %.8f, weighted phase derivative %.8f." %
      (measured, expected))
print("These are analytic-model checks, with no detector or experimental data.")
