"""Local moving record. Python + NumPy, no external data or plotting."""
from math import pi, sqrt
import numpy as np


def wall(x, v, center):
    d = sqrt(4 - v*v)
    z = 2 * (x - center) / d
    # Two-argument formula avoids exponentiating large positive arguments.
    phi = 4 * np.arctan(np.exp(-np.abs(z)))
    phi = np.where(z > 0, 2*pi - phi, phi)
    dx = 4 / (d * np.cosh(z))
    dxx = -2 / d * np.tanh(z) * dx
    return phi, dx, dxx


def potential(phi):
    return 8 * np.sin(phi / 2)**2


def floor(p, tension):
    return (sqrt((2*tension)**2 + 4*p*p) if abs(p) <= tension / sqrt(3)
            else abs(p) + sqrt(3) * tension)


def analytical_tests():
    speeds = [-1.99, -1.5, -1, -0.5, 0, 0.5, 1, 1.2, 1.5, 1.99]
    for v in speeds:
        d = sqrt(4 - v*v)
        x = d*np.linspace(-15, 15, 6001)
        phi, dx, dxx = wall(x, v, 0)
        dt = -v*dx
        k = (dt**2 - 4*dx**2) / 2
        pot = potential(phi)
        assert np.max(np.abs(k + pot)) < 5e-12
        assert np.max(np.abs((v*v-4)*dxx + 4*np.sin(phi))) < 5e-12
        e = sum((dt**2 + 4*dx**2)/2 + pot) * (x[1] - x[0])
        p = sum(-dt * dx) * (x[1] - x[0])
        assert abs(e - 64/d) < 2e-9 and abs(p - 16*v/d) < 2e-9
        assert abs(e*e-4*p*p-32**2) < 1e-7
        if abs(v) > 1:
            assert e > floor(p, 16) + 0.01
            wave_number = 1/sqrt(v*v - 1)
            assert abs((v*wave_number)**2 - wave_number**2 - 1) < 1e-12
        else:
            assert abs(e-floor(p, 16)) < 2e-9
    print("10 moving or resting walls passed both field equations, charge-one energy and floor tests.")

    # Random pointwise checks, including off-solution data with both couplings active.
    rng = np.random.default_rng(479)
    n = 4096
    psi, psi_x, psi_t, u = rng.uniform(-1, 1, (4, n))
    phi, phi_x, phi_t = rng.normal(size=(3, 2, n))
    a = np.exp(np.array([[0.5], [1.]])*np.tanh(psi))
    pot = potential(phi)
    energy = ((psi_t**2 + psi_x**2 + psi**2)/2
              + (a*(phi_t**2 + 4*phi_x**2)/2 + pot/a).sum(axis=0))
    p = -psi_t*psi_x - (a*phi_t*phi_x).sum(axis=0)
    rhs = np.sqrt(4-u*u) * (np.abs(phi_x)*np.sqrt(2*pot)).sum(axis=0)
    assert np.all(energy-u*p >= rhs-1e-12)
    print("4096 off-solution energy inequalities passed.")

    # A unit-momentum neutral trial packet has Gaussian shape exp(-k^2 x^2/2).
    # Exact excess is 1/k^2. Use the same profile to check momentum and energy.
    for k in [2, 4, 8, 16, 32]:
        x = np.linspace(-10, 10, 2001) / k
        psi = sqrt(2 / (k * sqrt(pi))) * np.exp(-(k*x)**2 / 2)
        dx = -x*k*k*psi
        p = np.sum(dx**2)*(x[1]-x[0])
        e = p + np.sum(psi**2)*(x[1]-x[0])/2
        assert abs(p-1) < 1e-11 and abs(e-1-1/k**2) < 1e-11
    print("5 neutral trial widths approach the required infimum.")

    # On-shell slow driving at k=sqrt(3) from two fast input frequencies 4 and 2.
    t = np.arange(256) * 2*pi/256
    # At x=0 the second beam has zero spatial derivative.
    source = 8*np.sin(4*t)*np.sin(2*t) + 4*np.cos(4*t)*np.cos(2*t)
    assert abs(2*np.mean(source*np.cos(2*t))-6) < 1e-12
    assert abs(2*np.mean(source*np.cos(6*t))+2) < 1e-12
    print("On-shell slow forcing coefficient 6 verified for the fast two-wave input.")


def rhs(z, dx, lam):
    """Semidiscrete coupled PDE. Fixed far edges, fourth-order interior."""
    d = np.zeros_like(z)
    y = z[:3]
    dy = (y[:, :-4] - 8*y[:, 1:-3] + 8*y[:, 3:-1] - y[:, 4:]) / (12*dx)
    ddy = (-y[:, :-4] + 16*y[:, 1:-3] - 30*y[:, 2:-2]
           + 16*y[:, 3:-1] - y[:, 4:]) / (12*dx**2)
    phi = z[:2, 2:-2]
    psi = z[2, 2:-2]
    dt = z[3:5, 2:-2]
    pt = z[5, 2:-2]
    th = np.tanh(psi)
    a = np.exp(lam * th)
    b = lam * (1-th*th)
    d[:3, 2:-2] = z[3:, 2:-2]
    d[3:5, 2:-2] = (4*ddy[:2] - 4*np.sin(phi)/a**2
                     - b*(pt*dt-4*dy[2]*dy[:2]))
    k = (dt**2-4*dy[:2]**2) / 2
    d[5, 2:-2] = ddy[2] - psi + (b*(a*k + potential(phi)/a)).sum(axis=0)
    return d


def evolve(z, dx, lam, step, count):
    for _ in range(count):
        k1 = rhs(z, dx, lam)
        k2 = rhs(z + step*k1/2, dx, lam)
        k3 = rhs(z + step*k2/2, dx, lam)
        k4 = rhs(z + step*k3, dx, lam)
        z = z + step*(k1 + 2*k2 + 2*k3 + k4)/6
    return z


def readout_test():
    x = np.linspace(-16, 16, 4001)
    dx, step = 0.008, 0.001
    v, a = 1.5, 1.5
    lam = np.array([[0.5], [1.]])
    h = np.zeros_like(x)
    support = abs(x+a) < 1
    h[support] = 0.1*np.exp(1-1/(1-(x[support]+a)**2))
    left = wall(x, v, -a)
    right = wall(x, v, a)
    z = np.vstack((left[0], right[0], np.zeros_like(h), -v*left[1], -v*right[1], h))
    other = z[[1, 0, 2, 4, 3, 5]]
    predicted = -2*(lam[0, 0]**2-lam[1, 0]**2)*dx*np.sum(h**2*(left[1]**2-right[1]**2))
    assert predicted > 0

    def difference(ticks, couplings, probe=True):
        out = []
        for start in [z, other]:
            start = start.copy()
            if not probe:
                start[5] = 0
            end = evolve(start, dx, couplings, step, ticks)
            out.append(end[5])
        return dx * np.dot(h, out[0]-out[1]) / (ticks*step)**2

    coarse = difference(40, lam)
    fine = difference(20, lam)
    no_probe = difference(20, lam, False)
    matched = difference(20, np.ones_like(lam))
    assert abs(matched) < 1e-11 and abs(no_probe) < predicted*1e-4
    assert abs(fine/predicted-1) < 0.01 and abs(fine-predicted) < abs(coarse-predicted)
    print(f"Probe contrast divided by t^2: t=0.04 {coarse:.5f}, t=0.02 {fine:.5f}, limit {predicted:.5f}.")
    print("Matched-coupling and absent-probe controls passed.")


if __name__ == "__main__":
    analytical_tests()
    readout_test()
