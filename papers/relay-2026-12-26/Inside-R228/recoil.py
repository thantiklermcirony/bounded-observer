"""R228. One driven wave ratio, a finite quantum counter and a pair of tags.

The success bounds are analytical. Small N runs solve the full two-sector
clock equation, without replacing its gate by the prescribed trajectory.
"""
from math import pi, sqrt, hypot, sin, isqrt, factorial
import numpy as np
from scipy.integrate import solve_ivp, quad

r = 3
a = pi / (2*r)
assert 8*a/(3*sqrt(3)) < 1 and abs(sin(r*a)-1) < 1.e-14


def signal(u, label):
    if not 0 < u < 1:
        return 1.
    c = 2*pi*u
    return 1 + label*4*a*np.cos(c)*np.sin(c)**2


def profile(u):
    if 0 <= u <= 1:
        return np.cos(2*pi*u), -2*pi*np.sin(2*pi*u)
    return np.cos(pi*u)**2, -pi*np.sin(2*pi*u)


def integral(f):
    return quad(f, -.5, 1.5, points=[0, .25, .5, .75, 1],
                epsabs=5.e-13, epsrel=5.e-13)[0]


def ideal():
    diff = lambda u: signal(u, 1)-signal(u, -1)
    primitive = lambda u: 4*a*np.sin(2*pi*u)**3/(3*pi) if 0 <= u <= 1 else 0.
    for h in (-1, 1):
        length = integral(lambda u: signal(u, h))
        phase = integral(lambda u: signal(u, h)*profile(u)[0])
        kick = integral(lambda u: signal(u, h)*profile(u)[1])
        assert abs(length-2) < 1.e-13
        assert abs(phase-(1+h*a)/2) < 1.e-13
        assert abs(kick) < 1.e-13
    source = r*integral(lambda u: abs(diff(u)*profile(u)[0]))
    force = r*integral(lambda u: abs(primitive(u)*profile(u)[1]))
    assert max(abs(source-pi/2), abs(force-pi/2)) < 1.e-13
    print("Prescribed clock. Both net impulses vanish. Source and force angles %.8f, %.8f." %
          (source, force))


def bounds(n):
    k = round(sqrt(pi*n)/2)
    assert n % 2 == 0 and 2*r <= n and 0 < k < n//2
    d = hypot(pi/(2*k+2), (2*k-1)/n)
    error = 2*pi**2*r*d
    return k, error, max(0., 1-error**2)


def finite(n, max_step):
    """Check finite matrices, free clock width and joint write fidelity."""
    k, error, _ = bounds(n)
    j = np.arange(-k, k+1)
    size = j.size
    p = n//2+j
    e = j+j*j/n
    delta = j[None, :]-j[:, None]
    x = delta/(2*pi)
    b = (.5*np.sinc(x)+.25*np.sinc(x-1)+.25*np.sinc(x+1))/(2*pi)
    g_a = b*(1+np.exp(1j*delta))
    g_b = b*np.exp(.5j*delta)
    g_s = np.eye(size)-g_a-g_b
    for matrix in (g_a, g_b, g_s):
        assert np.max(abs(matrix-matrix.conj().T)) < 1.e-14
        assert np.linalg.eigvalsh(matrix)[0] > -1.e-12
    gate = g_a-g_b
    assert np.max(abs(np.linalg.eigvalsh(gate))) < 1+1.e-13
    assert np.max(abs(np.linalg.eigvalsh(-1j*delta*gate))) <= 2*pi+1.e-13
    angle = pi/(2*k+2)
    coeff = np.cos(angle*j)/sqrt(k+1)
    assert abs(coeff@coeff-1) < 2.e-15
    assert abs(coeff[1:]@coeff[:-1]-np.cos(angle)) < 2.e-15
    at_center = coeff*np.exp(-.5j*j)
    for u in np.linspace(-.5, 1.5, 81):
        free = at_center*np.exp(-1j*(u-.5)*e)
        chord2 = 2-2*np.real(np.vdot(free[1:], free[:-1])*np.exp(-1j*u))
        width2 = angle**2+((2*k-1)*(u-.5)/n)**2
        assert -1.e-13 < chord2 <= width2+1.e-13
        assert np.linalg.norm(gate@free-profile(u)[0]*free) <= pi*pi*sqrt(width2)
    z = np.array([1., -1.])
    input_clock = at_center*np.exp(1j*e)
    output_free = at_center*np.exp(-1j*e)
    outcomes = []
    for label in (1, -1):
        def rhs(u, y):
            pair = y.reshape(size, 2)
            return (-1j*(e[:, None]*pair+r*signal(u, label)*(gate@pair)*z)).ravel()
        y = np.outer(input_clock, np.ones(2)/sqrt(2)).ravel()
        for lo, hi in [(-.5, 0.), (0., 1.), (1., 1.5)]:
            sol = solve_ivp(rhs, (lo, hi), y, method='DOP853', max_step=max_step,
                            atol=1.e-13, rtol=2.e-12)
            assert sol.success
            y = sol.y[:, -1]
        actual = y.reshape(size, 2)
        target = np.exp(-1j*r*z*(1+label*a)/2)/sqrt(2)
        wrong = np.exp(-1j*r*z*(1-label*a)/2)/sqrt(2)
        assert abs(np.vdot(target, wrong)) < 1.e-14
        correct = np.linalg.norm(actual@target.conj())**2
        bad = np.linalg.norm(actual@wrong.conj())**2
        assert abs(correct+bad-1.) < 1.e-9
        deviation = np.linalg.norm(actual-np.outer(output_free, target))
        assert sqrt(bad) <= deviation+1.e-10 <= error+1.e-8
        kicks = 2*(p-n//2)@(abs(actual)**2)
        assert max(abs(kicks)) <= 4*pi*r+1.e-8
        outcomes.extend([correct, *kicks])
    return np.array(outcomes)


def certify():
    """Dyadic witness independent of the floating ODE solve. See Recoil section 5."""
    C = 1 << 180
    B = 1 << 26
    M = 1024
    assert 21**161 * 10**65 < factorial(161)
    def atan(q):
        return sum((-1)**j*(C//((2*j+1)*q**(2*j+1))) for j in range(48))

    P = 16*atan(5)-4*atan(239)
    assert 31415*C < 10000*P < 31416*C

    def trig(x):
        """Ordered pair C times (cos x/C, sin x/C), up to fixed-point error."""
        assert abs(x) <= 21*C
        t = [C, 0, 0, 0]
        term = C
        for m in range(1, 161):
            term = term*x//(m*C)
            t[m % 4] += term
        return t[0]-t[2], t[1]-t[3]

    # Translate the circle origin to 1/2. The gate matrix is real symmetric.
    g = [C*C//(4*P)]
    for d in range(1, 41):
        co, si = trig(d*C//2)
        denominator = d*(4*P**2-(d*C)**2)
        assert abs(denominator) > 10*C**2
        b = 2*P*si*C//denominator
        g.append(b*(2*co-C)//C)

    def drive(m, label):
        if not 0 <= m < M:
            return C
        angle = (2*m+1)*P//M
        c1, c3 = trig(angle)[0], trig(3*angle)[0]
        return C+label*P*(c1-c3)//(6*C)

    ids = range(-20, 21)
    dif = np.array([[abs(j-k) for k in ids] for j in ids], dtype=np.int64)
    energies = [j*512+j*j for j in ids]
    diag = np.diag(np.array([e*B//512 for e in energies], dtype=np.int64))
    initial = []
    for j, e in zip(ids, energies):
        envelope = trig(j*P//42)[0]
        initial.append([B*envelope*x//(C*isqrt(21*C*C)) for x in trig(e*C//512)])

    assert 41*28*B*(11*B//10) < (1 << 63)-1
    for label in (1, -1):
        values = [drive(m, label) for m in range(-M//2, 3*M//2)]
        bank = []
        for z in (1, -1):
            state = np.array(initial, dtype=np.int64)
            for s in values:
                col = np.array([B*z*3*s*x//(C*C) for x in g], dtype=np.int64)
                assert max(abs(col)) <= 6*B
                H = col[dif]+diag
                assert np.max(abs(H)) <= 28*B
                term = state.copy()
                for j in range(1, 6):
                    assert np.max(abs(term)) <= 11*B//10
                    raw = H@term
                    term[:, 0] = raw[:, 1]//(B*M*j)
                    term[:, 1] = -raw[:, 0]//(B*M*j)
                    state += term
            assert sum(x*x+y*y for x, y in state.tolist()) < (2*B)**2
            bank.append(state.tolist())
        co, si = trig(-3*(C-label*P//6))
        numerator = sum((C*x+co*v-si*w)**2+(C*y+co*w+si*v)**2
                        for (x, y), (v, w) in zip(*bank))
        denominator = (2*B*C)**2
        assert 1000**2*numerator < 117**2*denominator
        print("Dyadic witness (%+d). Wrong amplitude floor in millionths %d. Success > 0.9831." %
              (label, isqrt(10**12*numerator//denominator)))


if __name__ == '__main__':
    ideal()
    print("Finite Fourier counter. Analytic bounds for the driven experiment.")
    print("N, clock dimension, maximum relative source deviation, vector error bound, success floor")
    for n in (500000, 1000000, 10000000):
        k, err, floor = bounds(n)
        assert floor > .95
        print("%d %d %.3g %.7f %.7f" % (n, 2*k+1, 2*r/n, err, floor))
    print("Small clocks. Numerical evolution, prescribed waves, no wave feedback.")
    print("N, dimension, success(+), success(-), largest magnitude of a final branch mean kick")
    for n in (32, 128, 512):
        first = finite(n, .013)
        second = finite(n, .0065)
        assert max(abs(first-second)) < 2.e-8
        print("%d %d %.7f %.7f %.7f" % (n, 2*bounds(n)[0]+1, second[0],
                                       second[3], max(abs(second[[1, 2, 4, 5]]))))
    certify()
