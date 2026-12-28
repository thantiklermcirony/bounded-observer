"""R338 forward pair test. Python 3 with NumPy. Floating point checks."""
from math import pi, sin, sqrt

import numpy as np

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
Z = np.diag([1., -1.])
PHI = np.array([1, 0, 0, 1, 0, 0, 0, 0], complex) / sqrt(2)
TOL = 2e-12


def generator(m, d, e):
    return np.block([[d+e, m*I], [m*I, d-e]])


def pulse(h, tau):
    vals, vecs = np.linalg.eigh(h)
    u = (vecs*np.exp(-1j*tau*vals)) @ vecs.conj().T
    # Explicit two-step experiment. Keep the successful state unnormalized.
    joint = np.kron(u, I)
    mid = joint @ PHI
    mid[:4] = 0
    p = np.vdot(mid, mid).real
    q = abs(np.vdot(PHI, joint @ mid))**2

    # Independent block formulas and the minimizing cosine.
    x, y = u[2:, :2], u[:2, 2:]
    tr = np.trace(y @ x)
    assert abs(p - np.vdot(x, x).real/2) < TOL
    assert abs(q - abs(tr)**2/4) < TOL and q <= p*p+TOL
    theta = (pi-np.angle(tr))/2
    cosine = (vecs*np.cos(tau*vals-theta)) @ vecs.conj().T
    defect = p-sqrt(q)
    assert abs(np.linalg.norm(cosine[2:, :2])**2-defect) < TOL
    return p, q, defect


def check(m, d, e, tau):
    h = generator(m, d, e)
    lam = np.ptp(np.linalg.eigvalsh(h))/2
    gamma = pi/2+tau*lam
    assert gamma < pi
    p, q, loss = pulse(h, tau)
    delta = np.linalg.norm(d-np.trace(d)*I/2, ord=2)
    hi = 2*m*m*tau**4*delta**2
    lo = hi*(sin(gamma)/gamma)**2
    assert lo-TOL <= loss <= hi+TOL
    return p, q, loss


def line(name, values):
    print(f"{name:18} "+" ".join(f"{max(x, 0.):.9f}" if x > TOL else "0.000000000"
                                for x in values))


def main():
    print("One duration, m=1, tau=0.6")
    print("case               p           q (joint)   p-sqrt(q)")
    a = check(1, 0*I, 0*I, .6)
    line("rest", a)
    line("balanced", check(1, .2*I, .3*X-.1*Y+.25*Z, .6))
    line("unequal traces", check(1, .2*I, .3*X+.1*I, .6))
    b = check(1, .4*Z, 0*I, .6)
    line("common splitting", b)
    assert abs(a[0]-b[0]) < TOL and b[2] > .001
    line("noncommuting", check(1, .17*Z+.1*Y, .2*X+.1*Z, .6))

    rng = np.random.default_rng(338)
    for _ in range(512):
        m = rng.uniform(.25, 2.)
        a, b = rng.normal(size=(2, 4))
        d, e = (r*I+x*X+y*Y+z*Z for r, x, y, z in (a, b))
        lam = np.ptp(np.linalg.eigvalsh(generator(m, d, e)))/2
        tau = rng.uniform(.15, 1.54)/lam
        check(m, d, e, tau)
    print("512 bounded random trials passed the block, cosine and stability checks.")

    print("Unbounded example designed to pass the first three durations")
    times = [1., sqrt(2), sqrt(3), sqrt(5)]
    d = np.diag([0., pi/times[2]])
    e = np.diag([sqrt((pi/t)**2-1) for t in times[:2]])
    for j, tau in enumerate(times):
        result = pulse(generator(1, d, e), tau)
        line(f"tau={tau:.7f}", result)
        assert result[0] > TOL
        assert abs(result[2]) < TOL if j < 3 else result[2] > 1e-5


if __name__ == "__main__":
    main()
