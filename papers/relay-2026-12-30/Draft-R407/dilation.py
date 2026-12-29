"""Finite Hamiltonian audit for Clock.md. Python 3.11 and NumPy.

The evolved channels below come from diagonalizing the full joint Hamiltonian.
An independent calculation uses only the clock probabilities and the target
Bloch maps. All four matrix units are compared, including the coherences.
"""

from math import cos, pi, sin, sqrt

import numpy as np


I = np.eye(2, dtype=complex)
Z = np.diag([1., -1.])
GROUND = np.diag([1., 0.])
UNITS = np.eye(4, dtype=complex).reshape(4, 2, 2)
TOL = 1e-8


def adj(u):
    return u.conj().swapaxes(-1, -2)


def check(x, y, tol=TOL):
    np.testing.assert_allclose(x, y, atol=tol, rtol=0.)


def axis(theta):
    return np.array([[0., np.exp(-1j*theta)], [np.exp(1j*theta), 0.]])


def active_gate(theta, eta):
    """Map the two input columns with ancilla 1 to a Stinespring isometry."""
    # Row order within the active sector is (outgoing qubit, ancilla 1..4).
    v = np.zeros((2, 4, 2), complex)
    if theta is None:
        v[0, :2] = I
    else:
        for z in range(2):
            for b in range(2):
                bra = np.array([1., (-1)**b*np.exp(-1j*theta)])/sqrt(2)
                v[z, 2*z+b] = sqrt((1+(-1)**(z+b)*eta)/2)*bra
    v = v.reshape(8, 2)
    check(adj(v) @ v, I, 2e-14)
    # Complete the columns without rotating their phases. The two idle
    # columns are fixed so that the conjugating gate fixes the launch.
    u = np.eye(8, dtype=complex)
    u[:, [0, 4]] = v
    u[:, [1, 2, 3, 5, 6, 7]] = np.linalg.qr(v, mode="complete")[0][:, 2:]
    g = np.eye(10, dtype=complex)
    active = [1, 2, 3, 4, 6, 7, 8, 9]
    g[np.ix_(active, active)] = u
    check(adj(g) @ g, np.eye(10), 2e-14)
    return g


def apparatus(n, d, eta):
    """Basis order: clock position, visible qubit, idle plus four active levels."""
    count = n+1
    k = np.arange(count)
    energies = 2*pi*n*k/(count*d)
    fourier = np.exp(2j*pi*np.outer(k, k)/count)/sqrt(count)
    clock = (fourier*energies) @ adj(fourier)
    clock_start = fourier @ np.exp(1j*(pi-d)*energies)/sqrt(count)
    flag = np.zeros((5, 5))
    flag[0, 1] = flag[1, 0] = .5
    free = np.kron(clock, np.eye(10))+np.kron(np.eye(2*count), flag)
    W = np.zeros_like(free)
    for j in range(count):
        where = slice(10*j, 10*(j+1))
        theta = None if j == 0 else (j-1)*pi/n
        W[where, where] = active_gate(theta, eta)
    H = W @ free @ adj(W)
    check(H, adj(H), 1e-10)
    launch = np.kron(clock_start[:, None], np.kron(I, np.eye(5)[:, :1]))
    check(adj(W) @ launch, launch, 2e-14)
    check(adj(launch) @ launch, I, 2e-14)
    spectrum, vectors = np.linalg.eigh(H)
    initial = adj(vectors) @ launch

    def evolve(t):
        columns = vectors @ (np.exp(-1j*t*spectrum)[:, None]*initial)
        check(adj(columns) @ columns, I, 2e-12)
        kraus = columns.reshape(count, 2, 5, 2).transpose(0, 2, 1, 3)
        kraus = kraus.reshape(-1, 2, 2)
        return lambda x: (kraus @ x @ adj(kraus)).sum(axis=0)

    return evolve


def formula(n, d, eta, t):
    # Squared modulus of the clock's finite geometric sum. Reduce the phase
    # first and use sinc to include its removable singularity at zero.
    j = np.arange(n+1)
    displacement = (n*(t-(pi-d))/d) % (n+1)
    offset = (j-displacement)/(n+1)
    offset -= np.rint(offset)
    probs = (np.sinc((n+1)*offset)/np.sinc(offset))**2
    check(probs.sum(), 1., 2e-12)
    direction = sum(probs[k+1]*axis(k*pi/n) for k in range(n))
    a = cos(t/2)**2

    def channel(x):
        active = np.trace(x)*(probs[0]*GROUND+(1-probs[0])*I/2)
        active += eta*np.trace(direction @ x)*Z/2
        return a*x+(1-a)*active

    return channel


def audit(n):
    half = pi/(2*n)
    c = 1/(n*sin(half))
    deletion = 1/((n-2)*sin(half)+sin(2*half))
    eta = (c+deletion)/2
    d = (eta-c)/2
    assert c < eta < deletion+1e-15 and deletion <= 1+1e-15
    evolve = apparatus(n, d, eta)
    knots = [pi-d+j*d/n for j in range(n+1)]
    knots[-1] = pi
    extra = [0., .127*pi, .5*pi, .891*pi, pi-d+.35*d/n, pi-.379213*d]
    for t in knots+extra:
        physical, predicted = evolve(t), formula(n, d, eta, t)
        for x in UNITS:
            check(physical(x), predicted(x))
    # Independent knot checks, with no clock interpolation in the target.
    correl = []
    reset = evolve(knots[0])
    a0 = 1-np.trace(Z @ reset(I/2)).real
    check(a0, sin(d/2)**2)
    assert a0 > 0.
    for j, t in enumerate(knots):
        physical = evolve(t)
        a = cos(t/2)**2
        for x in UNITS:
            if j == 0:
                target = np.trace(x)*GROUND
            else:
                u = axis((j-1)*pi/n)
                target = (np.trace(x)*I+eta*np.trace(u @ x)*Z)/2
            check(physical(x), a*x+(1-a)*target)
        if j > 0:
            correl.append(np.trace(Z @ physical(axis((j-1)*pi/n))).real/2)
    W = float(np.mean(correl))
    target_W = eta*sum(sin(t/2)**2 for t in knots[1:])/n
    check(W, target_W)
    # Also require a violation after perturbing both readings by TOL.
    assert W-TOL > c+sqrt(2*(a0+TOL))
    margin = target_W-c-sqrt(2)*sin(d/2)
    assert margin > 0
    print(f"n={n}, environment={5*(n+1)}, joint={10*(n+1)}, "
          f"target W={target_W:.8f}, target margin={margin:.8f}: passed.")
    return len(knots)+len(extra)


if __name__ == "__main__":
    total = sum(audit(n) for n in range(2, 9))
    print(f"{total} channels, {4*total} matrix-unit comparisons, absolute tolerance 1e-8.")
    print("Full joint diagonalization. All seven witness tests passed with tolerance.")
    print("Synthetic calculations only.")
