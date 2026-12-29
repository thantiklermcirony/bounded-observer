"""Reserve.md. Reconstruct the full Hamiltonian and verify the classical repairs."""
from math import pi, sqrt, cos
from fractions import Fraction as F
import numpy as np

I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = 1j*np.array([[0, -1], [1, 0]])
Z = np.diag([1, -1])
P = np.array([X, Y, Z])
SIGNS = np.array([b*s for s in P for b in [1, -1]])
STATES = (I+SIGNS)/2
M = STATES/3
DUAL = (I+3*SIGNS)/2
UNITS = np.eye(4).reshape(4, 2, 2)
KNOTS = np.arange(57, 61)*pi/60
L = .049


def close(a, b, tol=1e-11):
    np.testing.assert_allclose(a, b, atol=tol, rtol=0.)


def adj(a):
    return a.conj().swapaxes(-1, -2)


def B(j, x):
    read = np.trace(x) if not j else np.trace(P[j-1]@x)/sqrt(2)
    return (np.trace(x)*I+.95*read*Z)/2


def channel(t, x):
    a = cos(t/2)**2
    p = abs(np.mean(np.exp(-30j*np.outer(t-KNOTS, np.arange(4))), axis=1))**2
    close(p.sum(), 1.)
    return a*x+(1-a)*sum(p[j]*B(j, x) for j in range(4))


def hamiltonian(return_matrices=False):
    gates = np.eye(40, dtype=complex)
    for j in range(4):
        # Choi columns in (input, output) order. Stack Kraus operators.
        choi = sum(np.kron(u, B(j, u)) for u in UNITS)
        w, v = np.linalg.eigh(choi)
        assert min(w) > 0
        stack = (v*np.sqrt(w)).reshape(2, 8).T
        close(adj(stack)@stack, I)
        complete = np.zeros((8, 8), complex)
        complete[:, [0, 4]] = stack
        complete[:, [1, 2, 3, 5, 6, 7]] = np.linalg.qr(stack, mode='complete')[0][:, 2:]
        sel = 10*j+np.array([1, 2, 3, 4, 6, 7, 8, 9])
        gates[np.ix_(sel, sel)] = complete
    close(adj(gates)@gates, np.eye(40))
    l = np.arange(4)
    U = np.exp(2j*pi*np.outer(l, l)/4)/2
    G = (U*(30*l))@adj(U)
    flag = np.zeros((5, 5))
    flag[0, 1] = flag[1, 0] = .5
    H = gates@(np.kron(G, np.eye(10))+np.kron(np.eye(8), flag))@adj(gates)
    energies, v = np.linalg.eigh(H)
    close(np.ptp(energies), 91.)
    c0 = U@np.exp(30j*l*KNOTS[0])/2
    init = np.kron(c0[:, None], np.kron(I, np.eye(5)[:, :1]))
    if return_matrices:
        return H, init
    c = adj(v)@init

    def at(t):
        y = v@(np.exp(-1j*energies*t)[:, None]*c)
        k = y.reshape(4, 2, 5, 2).transpose(0, 2, 1, 3).reshape(-1, 2, 2)
        return lambda x: (k@x@adj(k)).sum(axis=0)
    return at


def score(maps):
    s = np.trace(Z@maps[0](I/2)).real
    w = sum(np.trace(Z@maps[j+1](P[j])).real/6 for j in range(3))
    return s, w, w+(2*s-3)/sqrt(3)


def rational():
    pi_hi = F(22, 7)
    a, b = F(1414214, 10**6), F(1732051, 10**6)
    assert a*a > 2 and b*b > 3
    s = F(95, 100)*(1-(pi_hi/40)**2)
    w = F(95, 100)*(1-((pi_hi/60)**2+(pi_hi/120)**2)/3)/a
    assert s > F(94413, 100000) and w > F(67098, 100000)
    assert F(173205, 100000)**2 < 3
    err = F(9, 1000)
    assert w-err+2*(s-err)/b-b > F(97, 10000)
    assert 3*b*err < F(49, 1000)


def main():
    rational()
    for x in UNITS:
        close(sum(np.trace(m@x)*F0 for m, F0 in zip(M, DUAL)), x)
    for i in range(3):
        for j in range(i+1, 3):
            joint = [(I+(b*P[i]+c*P[j])/sqrt(2))/4 for b in (1,-1) for c in (1,-1)]
            assert min(np.linalg.eigvalsh(joint).ravel()) >= -1e-14
            close(sum(joint), I)
            close(joint[0]+joint[1], (I+P[i]/sqrt(2))/2)
            close(joint[0]+joint[2], (I+P[j]/sqrt(2))/2)
    rng = np.random.default_rng(408)
    ev = hamiltonian()
    knots = [ev(t) for t in KNOTS]
    s, w, q = score(knots)
    print(f"Nominal s_z={s:.10f}, W={w:.10f}, violation={q:.10f}.")
    print(f"Worst enclosed excess {q-.009*(1+2/sqrt(3)):.10f}.")
    for t in np.r_[KNOTS, np.linspace(KNOTS[0], pi, 100)]:
        c = ev(t)
        for x in UNITS:
            close(c(x), channel(t, x))
        # Extreme signed deviations from an affine map can all be buffered.
        # An affine row on the Pauli inputs is b +/- v_j.
        bias = rng.uniform(-.009, .009, 3)
        A = rng.choice([-1., 1.], size=(3, 3))*(.009-abs(bias))[:, None]
        def diff(x):
            vals = bias*np.trace(x)+A@np.trace(P@x, axis1=1, axis2=2)
            return sum(a*sigma for a, sigma in zip(vals, P))/2
        Q = [I/2+diff(v)/L for v in DUAL]
        assert np.linalg.eigvalsh(Q).min() > .02
        for x in UNITS:
            out = c(x)-L*np.trace(x)*I/2+L*sum(np.trace(m@x)*v for m, v in zip(M, Q))
            close(out, c(x)+diff(x))
    print("104 channels, 416 matrix units and 104 affine repairs passed.")
    print("Three two-axis parents, spectral width 91 and rational margin checks passed.")
    print("Synthetic models only.")


if __name__ == '__main__':
    main()
