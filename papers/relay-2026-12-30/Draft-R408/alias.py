"""Exact alias of the four target channels with a hidden reset/return."""
from math import pi, sqrt
import numpy as np
from device import hamiltonian, I, UNITS, KNOTS, channel, close, adj


def alternative():
    # Order of factors: auxiliary clock, old clock, visible qubit, old flag, blank.
    H, init = hamiltonian(return_matrices=True)
    h, Q = np.linalg.eigh(H)
    u, v = KNOTS[0]+np.arange(1, 3)*pi/180
    reverse = (Q*np.exp(1j*h*v))@adj(Q)
    S = np.eye(80).reshape(4, 2, 5, 2, 80).swapaxes(1, 3).reshape(80, 80)
    close(S@S, np.eye(80))
    k = np.arange(3)
    basis = np.exp(-2j*pi*np.outer(k, k)/3)/sqrt(3)
    V = sum(np.kron(np.outer(z, z.conj()), gate) for z, gate in zip(
        basis.T, [np.eye(80), S, np.kron(reverse, I)]))
    close(adj(V)@V, np.eye(240))
    G = np.kron(np.diag(120*k), np.eye(80))+np.kron(np.eye(3), np.kron(H, I))
    full = V@G@adj(V)
    launch = np.kron(basis[:, :1], np.kron(init, I[:, :1]))
    close(adj(V)@launch, launch)
    e, U = np.linalg.eigh(full)
    close(np.ptp(e), 331)
    start = adj(U)@launch

    def at(t):
        y = U@(np.exp(-1j*t*e)[:, None]*start)
        ks = y.reshape(12, 2, 10, 2).transpose(0, 2, 1, 3).reshape(-1, 2, 2)
        return lambda x: (ks@x@adj(ks)).sum(axis=0)

    for t in KNOTS:
        for x in UNITS:
            close(at(t)(x), channel(t, x))
    for x in UNITS:
        close(at(u)(x), np.trace(x)*np.diag([1., 0.]))
        close(at(v)(x), x)
        close(at(0.)(x), x)
    return at


if __name__ == "__main__":
    alternative()
    print("Two autonomous Hamiltonians of spectral width 91 and 331.")
    print("All four sampled channels identical on a matrix basis.")
    print("The wider model hides a pure reset and perfect return inside the first gap.")
    # The two inserted times do not enter the original four-knot test.
    print("Hidden times in units of pi/60: 57+1/3 and 57+2/3.")


def arbitrary():
    # Products of two-level overlaps, without assembling the very large clock.
    t = np.array([0., np.exp(1.), sqrt(5), pi, 1., sqrt(2), 2.3])
    gaps = np.array([abs(v-u) for j, v in enumerate(t) for u in t[:j]])
    phase = np.exp(1j*pi*(t[:, None]-t)[..., None]/gaps)
    close(np.prod((1+phase)/2, axis=2), np.eye(len(t)))
    print("Seven irregular positions have orthonormal clock states. Synthetic only.")


if __name__ == '__main__':
    arbitrary()
