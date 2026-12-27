"""R297. Finite checks of Balance.md using exact fractions and NumPy."""

from fractions import Fraction as F
from math import pi, sin, sqrt

import numpy as np


def close(x, y, tol=5e-13):
    assert np.max(np.abs(np.asarray(x)-np.asarray(y))) < tol


def mass(B):
    return float(np.vdot(B, B).real)


def gate(n, m, strengths):
    """Basis-paired rotations in one constant-total-energy shell."""
    assert len(strengths) <= min(n, m)
    U = np.eye(n+m)
    for j, p in enumerate(strengths):
        I = [j, n+j]
        c, s = sqrt(1-p), sqrt(p)
        U[np.ix_(I, I)] = [[c, -s], [s, c]]
    close(U.T@U, np.eye(n+m))
    return U


def binary(U, n):
    return mass(U[n:, :n])/n, mass(U[:n, n:])/(len(U)-n)


def example():
    rows = []
    for n, m in ((4, 2), (2, 1), (4, 1)):
        U = gate(n, m, [.5]*m)
        E, A = F(m, 2*n), F(1, 2)
        close(binary(U, n), [float(E), float(A)])
        odds = E/(1-E)
        rows.append((E, odds, E/A))
    split = tuple(a*b for a, b in zip(*rows[:2]))
    assert rows[2] == (F(1, 8), F(1, 7), F(1, 4))
    assert split == (F(1, 16), F(1, 9), F(1, 4))
    print("Emission, forward odds, paired ratio")
    print("Direct", *rows[2], "   split", *split)

    U = gate(4, 2, [.5, .5])
    close([mass(U[4:, j]) for j in range(4)], [.5, .5, 0., 0.])
    # Complete mixing after the same gate. Phase averaging first removes
    # coherences, then circulate over the entire combined shell.
    dim = len(U)
    sigma = np.diag([.25]*4+[0.]*2)
    dephased = np.diag(np.diag(U@sigma@U.T))
    full = np.zeros_like(sigma)
    for j in range(dim):
        R = np.roll(np.eye(dim), j, axis=0)
        full += R@dephased@R.T/dim
    close(full, np.eye(dim)/dim)
    close(full[4:, 4:].trace(), 1/3)


def stir(X, n):
    # Average over a finite diagonal phase group followed by equal
    # within-sector cyclic shifts. No measurement outcome is selected.
    size = len(X)
    D = sum((np.exp(2j*pi*j*np.arange(size)/size)[:, None] * X *
             np.exp(-2j*pi*j*np.arange(size)/size)[None, :])
            for j in range(size))/size
    out = np.zeros_like(D)
    for a in range(n):
        for b in range(size-n):
            idx = np.r_[np.roll(np.arange(n), a), np.roll(np.arange(n, size), b)]
            out += D[np.ix_(idx, idx)]/(n*(size-n))
    return out


def stirred():
    n, m = 4, 2
    U = gate(n, m, [.5, .5])
    E, A = binary(U, n)
    lam = 1-E-A
    state = np.diag([1/n]*n+[0.]*m)
    probs = []
    for k in range(1, 9):
        state = U@state@U.T
        Ek = state[n:, n:].trace().real
        close(Ek, m/(m+n)*(1-lam**k))
        close(Ek/(1-Ek), (m/n)*(1-lam**k)/(1+(m/n)*lam**k))
        probs.append(Ek)
        state = stir(state, n)
        close(state, np.diag([(1-Ek)/n]*n+[Ek/m]*m))
    E2 = probs[1]
    q = E**2/(2*E-E**2-E2)
    close(q, m/n)
    coherent = binary(U@U, n)[0]
    close([E, E2, coherent], [.25, .3125, .5])
    print("Two contacts, stirred %.4f, coherent %.4f, inferred ratio %.4f" %
          (E2, coherent, q))


def stimulated():
    # Direct sum over Fock blocks with exchange angles proportional
    # to sqrt(n+1). Body dimensions are four above and two below.
    high, low = 4, 2
    angle = .37
    values = []
    for n in range(5):
        p = sin(angle*sqrt(n+1))**2
        E, A = binary(gate(high, low, [p]*low), high)
        close(E/A, .5)
        values.append([E, A])
    assert abs(values[1][0]/values[0][0]-2) > .05
    mix = np.array([.1, .3, .1, .2, .3])
    e, a = mix @ values
    close(e/a, .5)
    assert abs(e/(mix[::-1] @ np.array(values)[:, 1])-.5) > .01
    # Coarse packet degeneracies for two resolved boson modes, counted
    # together. Their multiplicity is n+1 at total occupation n.
    for n in range(5):
        N, M = high*(n+1), low*(n+2)
        E, A = binary(gate(N, M, [.4]*min(N, M)), N)
        close((n+1)*E/((n+2)*A), low/high)
    print("One-mode E(1)/E(0) %.8f, matched E/A %.8f" %
          (values[1][0]/values[0][0], e/a))


def reciprocity():
    # Three equal macrostates with a circulation, no microscopic
    # reciprocity for the identical forward gate on three ports.
    U = np.zeros((9, 9))
    for i in range(3):
        for j, step in enumerate((1, 1, -1)):
            U[3*((i+step) % 3)+j, 3*i+j] = 1.
    close(U.T@U, np.eye(9))
    for i in range(3):
        a, b = slice(3*i, 3*i+3), slice(3*((i+1) % 3), 3*((i+1) % 3)+3)
        close(mass(U[b, a])/mass(U[a, b]), 2.)
        close(mass(U[b, a])/mass(U.T[a, b]), 1.)
    print("Three-port ratio product, same step 8, adjoint reverse 1")

    rng = np.random.default_rng(297)
    def block(n, m):
        z = rng.normal(size=(n+m, n+m))+1j*rng.normal(size=(n+m, n+m))
        Q, _ = np.linalg.qr(z)
        E, A = binary(Q, n)
        close(n*E, m*A)
        return Q[n:, :n]
    X, Y = block(9, 5), block(5, 3)
    Fwd = mass(Y@X)/9
    Rev = mass(X.conj().T@Y.conj().T)/3
    close(Fwd/Rev, 1/3)
    independent = (mass(X)/9)*(mass(Y)/5)
    assert abs(Fwd-independent) > 1e-5
    print("Matched full path ratio %.8f, forward product error %.8f" %
          (Fwd/Rev, abs(Fwd-independent)))


def monitored():
    # Count misses up to a fixed depth with no in-sector stirring.
    n, m = 4, 2
    for weak in (0., 1e-7, .25):
        U = gate(n, m, [.5, weak])
        C, B = U[n:, n:], U[n:, :n]
        paths = B.copy()
        total = 0.
        for k in range(1, 41):
            total += mass(paths)/n
            close(total, (m-mass(np.linalg.matrix_power(C, k)))/n)
            close(total, (2-.5**k-(1-weak)**k)/n)
            paths = C @ paths
        limit = (.25 if weak == 0 else .5)
        if weak == 1e-7:
            assert total-.25 < 1.1e-6
        print("Second coupling %.7f, 40 miss tails %.8f, limit %.2f" %
              (weak, total, limit))


if __name__ == "__main__":
    example()
    stirred()
    stimulated()
    reciprocity()
    monitored()
