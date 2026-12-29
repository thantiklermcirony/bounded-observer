"""R410. Independent R408 target and oscillator rival. Python 3.11 and NumPy.

The physical channel is computed by diagonalizing each full Hamiltonian.
Use explicit Kraus rows for the active maps. The comparison formula and
the shifted-time contrast use a separate Fourier calculation.
"""
from math import cos, pi, sin, sqrt

import numpy as np


I = np.eye(2)
X = I[::-1]
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])
AXES = np.array([X, Y, Z])
UNITS = np.eye(4).reshape(4, 2, 2)
KNOTS = np.arange(57, 61)*pi/60
V = .95/sqrt(2)
AMP = .2
TOL = 2e-9


def check(actual, expected, tol=TOL):
    np.testing.assert_allclose(actual, expected, atol=tol, rtol=0.)


def adj(a):
    return a.conj().swapaxes(-1, -2)


def active(j, visibility):
    # When flag 1 arrives, produce bit o with probability (1+(-1)^o q)/2
    # conditional on axis eigenvector i. Record (o,i) in flags 1 through 4.
    # Reset uses the same q for both eigenvectors.
    basis = [I, np.array([[1., 1.], [1., -1.]])/sqrt(2),
             np.array([[1., 1.], [1j, -1j]])/sqrt(2), I][j]
    if j:
        check(basis @ Z @ adj(basis), AXES[j-1], 1e-14)
    rows = np.zeros((8, 2), complex)
    for o in (0, 1):
        for i in (0, 1):
            q = (-1)**i*visibility if j else .95
            rows[4*o+2*o+i] = sqrt((1+(-1)**o*q)/2)*basis[:, i].conj()
    check(adj(rows) @ rows, I, 1e-14)
    complete = np.zeros((8, 8), complex)
    complete[:, [0, 4]] = rows
    complete[:, [1, 2, 3, 5, 6, 7]] = np.linalg.qr(rows, mode="complete")[0][:, 2:]
    return complete


def gates(visibility):
    out = np.eye(40, dtype=complex)
    for j in range(4):
        select = 10*j+np.array([1, 2, 3, 4, 6, 7, 8, 9])
        out[np.ix_(select, select)] = active(j, visibility)
    check(adj(out) @ out, np.eye(40), 1e-14)
    return out


def diagonalize(omega=0):
    # Order of factors is oscillator (if present), clock, visible, flag.
    l = np.arange(4)
    fourier = np.exp(2j*pi*np.outer(l, l)/4)/2
    clock = (fourier*(30*l)) @ adj(fourier)
    flag = np.zeros((5, 5))
    flag[0, 1] = flag[1, 0] = .5
    generator = np.kron(clock, np.eye(10))+np.kron(np.eye(8), flag)
    c0 = fourier @ np.exp(30j*l*KNOTS[0])/2
    launch = np.kron(c0[:, None], np.kron(I, np.eye(5)[:, :1]))
    if omega:
        # Free oscillator state (exp(-i omega t),1)/sqrt(2) has positive
        # Y expectation sin(omega t). The two controlled sectors are orthogonal.
        generator = np.kron(I, generator)+np.kron(np.diag([omega, 0]), np.eye(40))
        launch = np.kron(np.ones((2, 1))/sqrt(2), launch)
        U = sum(np.kron((I+b*Y)/2, gates(V+b*AMP)) for b in (1, -1))
    else:
        U = gates(V)
    check(adj(U) @ U, np.eye(len(U)), 1e-14)
    check(adj(U) @ launch, launch, 1e-14)
    H = U @ generator @ adj(U)
    check(H, adj(H))
    energy, vectors = np.linalg.eigh(H)
    check(np.ptp(energy), omega+91)
    initial = adj(vectors) @ launch

    def at(t):
        y = vectors @ (np.exp(-1j*energy*t)[:, None]*initial)
        kraus = y.reshape(-1, 2, 5, 2).transpose(0, 2, 1, 3).reshape(-1, 2, 2)
        check((adj(kraus) @ kraus).sum(axis=0), I, 1e-12)
        return lambda x: (kraus @ x @ adj(kraus)).sum(axis=0)

    return at


def formula(t, omega, x):
    a = cos(t/2)**2
    p = np.abs(np.mean(np.exp(-30j*np.outer(t-KNOTS, np.arange(4))), axis=1))**2
    check(p.sum(), 1., 1e-13)
    v = V+AMP*sin(omega*t)
    r = .95*p[0]*np.trace(x)+v*sum(p[j+1]*np.trace(u @ x) for j, u in enumerate(AXES))
    return a*x+(1-a)*(np.trace(x)*I+r*Z)/2


def triple(at, shift):
    first = at(KNOTS[0])(I/2)
    bloch = np.trace(AXES @ first, axis1=1, axis2=2).real
    check(bloch, [0., 0., .95*sin(KNOTS[0]/2)**2])
    s = np.linalg.norm(bloch)
    w = sum(np.trace(Z @ at(t+shift)(u)).real/4 for t, u in zip(KNOTS[1:3], AXES[:2]))
    return w, sqrt(1-s*s/2)


def weight(shift):
    # At both selected knots the matching clock weight is the same.
    return (cos(15*shift)*cos(30*shift))**2*sum(sin((t+shift)/2)**2 for t in KNOTS[1:3])/2


def main():
    original = diagonalize()
    _, ceiling = triple(original, 0.)
    limit = (V+AMP)*weight(0.)
    # For omega >= 240 the two shifted identity complements only increase,
    # and the clock weight is bounded below by its value at shift pi/480.
    lower = limit*(cos(pi/32)*cos(pi/16))**2
    assert lower-ceiling > .084
    print(f"Classical ceiling {ceiling:.10f}. Limiting W2 {limit:.10f}.")
    print(f"Uniform excess lower bound for multiples of 120 from 240 up {lower-ceiling:.10f}.")
    probes = np.r_[0., .13, .74, 2.134, KNOTS, np.linspace(KNOTS[0], pi, 41)]
    for t in probes:
        target = original(t)
        for u in UNITS:
            check(target(u), formula(t, 0, u))
    for omega in (120, 240, 360, 480, 960, 1920, 7680, 30720):
        rival = diagonalize(omega)
        shift = pi/(2*omega)
        for t in np.r_[probes, KNOTS[1:3]+shift, KNOTS[1:3]+shift/2]:
            actual = rival(t)
            for u in UNITS:
                check(actual(u), formula(t, omega, u))
        for t in KNOTS:
            old, new = original(t), rival(t)
            for u in UNITS:
                check(new(u), old(u))
        w, h = triple(rival, shift)
        check(h, ceiling)
        check(w, (V+AMP)*weight(shift))
        base, _ = triple(original, shift)
        check(base, V*weight(shift))
        assert base < ceiling
        print(f"Omega {omega:5d}, width {omega+91:5d}, W2 {w:.9f}, excess {w-h:+.9f}.")
        if omega == 120:
            assert w < h
            alt, _ = triple(rival, shift/2)
            check(alt, (V+AMP/sqrt(2))*weight(shift/2))
            assert alt-h > .029
            print(f"  At 120 the shorter shift pi/(4 Omega) gives excess {alt-h:+.9f}.")
        else:
            assert w > lower
    assert abs(w-limit) < 1e-6
    print("40- and 80-dimensional Hamiltonians checked on all four matrix units.")
    print("Eight rivals match every original knot. Synthetic channel calculations only.")


if __name__ == "__main__":
    main()
