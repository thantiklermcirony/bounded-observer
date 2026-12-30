"""Separate.md. Python 3.11 and NumPy. Synthetic models with labelled clocks."""
from math import pi, sqrt

import numpy as np


I = np.eye(2)
X = I[::-1]
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])


def check(a, b):
    np.testing.assert_allclose(a, b, atol=3e-12, rtol=0.)


def adj(a):
    return a.conj().T


def outer(v):
    return np.outer(v, v.conj())


def clocks(phases, populations):
    psi = np.ones(1, complex)
    for theta, p in zip(phases, np.broadcast_to(populations, len(phases))):
        psi = np.kron(psi, [sqrt(1-p), sqrt(p)*np.exp(1j*theta)])
    check(np.vdot(psi, psi), 1.)
    return psi


def sectors(n):
    return np.array([k.bit_count() for k in range(2**n)])


def pinch(psi, energy):
    return outer(psi)*(energy[:, None] == energy)


def contrast(rho):
    return np.abs(np.linalg.eigvalsh(rho-rho.conj())).sum()/2


def signed_meter(psi, energy, n):
    D = np.zeros((len(psi), len(psi)), complex)
    for k in range(1, n):
        v = psi*(energy == k)
        v /= np.linalg.norm(v)
        check(v @ v, 0.)
        D += outer(v)-outer(v.conj())
    check(D.conj(), -D)
    check(D @ D @ D, D)
    return D


def states():
    # No use of the generating polynomial in the trace-norm calculation.
    cases = 0
    for n in range(2, 9):
        angles = pi*np.arange(n)/n
        energy = sectors(n)
        for p in (.25, .5, .7):
            psi = clocks(angles, p)
            rho = pinch(psi, energy)
            D = signed_meter(psi, energy, n)
            expected = 1-p**n-(1-p)**n
            check(contrast(rho), expected)
            check(np.trace(D @ rho), expected)
            check(pinch(clocks(angles+.827, p), energy), rho)
            # Relative phase errors with a common offset. Keep the meter fixed.
            delta = .57+.053*np.cos(1.37*np.arange(n))
            perturbed = pinch(clocks(angles+delta, p), energy)
            measured = np.trace(D @ perturbed).real
            bound = expected-2*p*(1-p)*np.sum((delta-delta.mean())**2)
            assert bound-3e-12 <= measured <= contrast(perturbed)+3e-12
            cases += 1
        print(f"N={n}, equatorial contrast {1-2.**(1-n):.8f}.")
    print(f"{cases} population and size cases. Common delays and relative errors checked.")


def meter():
    n = 4
    energy = sectors(n)
    psi = clocks(pi*np.arange(n)/n, .5)
    sigma = pinch(psi, energy)
    D = signed_meter(psi, energy, n)
    P = D @ D
    total = np.eye(2*len(psi))
    observable = np.kron(Y, D)
    support = np.kron(I, P)
    effects = [total-support, (support+observable)/2, (support-observable)/2]
    free = np.kron(I, np.diag(energy))
    U = np.zeros((3*len(total), 3*len(total)), complex)
    for outcome, E in enumerate(effects):
        check(E, adj(E))
        check(E @ E, E)
        check(E.imag, 0.)
        check(E @ free, free @ E)
        pointer = np.eye(3)
        pointer[[0, outcome]] = pointer[[outcome, 0]]
        U += np.kron(E, pointer)
    check(sum(effects), total)
    check(U.imag, 0.)
    check(adj(U) @ U, np.eye(len(U)))
    H = np.kron(free, np.eye(3))
    check(U @ H, H @ U)
    ready = np.kron(total, np.eye(3)[:, :1])
    for outcome, E in enumerate(effects):
        check((U @ ready)[outcome::3], E)
    path = (I+.3*X+.8*Y)/2
    good = 1-2.**(1-n)
    posterior = P @ sigma @ P/good
    for sign in (1, -1):
        source = path if sign == 1 else path.conj()
        full = np.kron(source, sigma)
        check(np.trace(effects[0] @ full), 1-good)
        for b, E in zip((1, -1), effects[1:]):
            post = E @ full @ E
            prob = good*(1+b*sign*.8)/2
            check(np.trace(post), prob)
            check(np.trace(post.reshape(2, 2**n, 2, 2**n), axis1=0, axis2=2), prob*posterior)
            check(np.trace(E @ full), np.trace(E @ full.conj()))
    print("Real energy-preserving pointer checked. Conditional clock state persists.")


def controls():
    # Different populations can beat the equatorial optimum.
    psi = clocks(pi*np.arange(6)/6, [.6, .4]*3)
    actual = contrast(pinch(psi, sectors(6)))
    check(actual, 1-(432+5005-sqrt(5005**2-665**2))/15625)
    assert actual > 31/32
    print(f"Unequal six-clock populations give {actual:.10f}, above 31/32.")
    # A real drive with a directed stopping time can synthesize an imaginary effect.
    drive = (I-1j*X)/sqrt(2)
    check(adj(drive) @ Z @ drive, Y)
    print("Directed real drive maps a Z readout to Y. Synthetic models only.")


if __name__ == "__main__":
    states()
    meter()
    controls()
