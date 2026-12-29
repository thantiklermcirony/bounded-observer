"""Pool.md. Synthetic orbit tests and a hidden chain. Python 3.11 and NumPy."""
from math import comb, factorial, pi, sqrt

import numpy as np

from root import adj, assemble, close, components, eye, flow, frame, kron, n2
from root import rates, squares, star


def deficit(K, V, tensor, x, lam):
    """x contains unnormalized weighted preparation columns."""
    mass = n2(x)
    assert mass > 0
    u = x/sqrt(mass)
    m = len(V)
    mu, delta = squares(K, V, tensor, u)
    gamma = (1-1/m)*mu**2-delta
    value = 2*mu**2-gamma-2*(1+1/m)*lam*mu+(1+1/m)*lam**2
    close(value, delta+(1+1/m)*(mu-lam)**2)
    assert value > -1e-11
    return mu, gamma, value


def shared_roots():
    # Four preparable roots, including a dark launch and a degenerate eigenspace.
    F, tensor = frame(2)
    m = len(F)
    g = np.array([0., .7, .7, 1.4])
    mix = np.zeros((4, 4))
    mix[1, 2] = mix[2, 1] = .45
    T = kron(eye(4), np.array([[0., 1.], [1., 0.]]))+kron(mix, np.diag([1., -1.]))
    K = kron(T, eye(m+1))
    V = np.array([kron(kron(np.diag(g), eye(2)), v) for v in star(m)])
    H = assemble(F, K, V)
    X = kron(eye(4), eye(2*(m+1))[:, :1])
    j = np.arange(4)
    U = np.exp(2j*pi*np.outer(j, j)/4)/2
    P = X @ U
    assert n2((eye(len(K))-P@adj(P))@K@P) > 1
    M = adj(P) @ np.sum(V@V, axis=0) @ P
    close(M, adj(U)@np.diag(g*g)@U)
    # Reconstruct M using single roots and two sets of pair superpositions.
    def mu(v):
        return n2(V @ v)
    rec = np.diag([mu(x) for x in P.T]).astype(complex)
    for i in range(4):
        for j in range(i+1, 4):
            x, y = P[:, i], P[:, j]
            base = (rec[i, i]+rec[j, j])/2
            rec[i, j] = (mu((x+y)/sqrt(2))-base
                         -1j*(mu((x+1j*y)/sqrt(2))-base))
            rec[j, i] = rec[i, j].conjugate()
    close(rec, M)
    for i, v in enumerate(P.T):
        mv, delta = squares(K, V, tensor, v[:, None])
        close(mv, M[i, i])
        close(delta, (1+1/m)*(n2(M[:, i])-mv**2))
    energies, vectors = np.linalg.eigh(rec)
    waits = [.11, .37, .93, 1.48]
    for strength in np.unique(g):
        lam = strength**2
        x = P @ vectors[:, np.isclose(energies, lam)]
        y = np.column_stack([components(flow(H, t), F, len(K))[0] @ x
                             for t in waits])/sqrt(len(waits)*x.shape[1])
        # The finite mean here is a quadrature example, not the support proof.
        close(deficit(K, V, tensor, y, lam), [lam, (1-1/m)*lam**2, 0.])
        assert np.linalg.matrix_rank(y, tol=1e-9) == 2*x.shape[1]
        for k in range(7):
            b = components(np.linalg.matrix_power(H, k), F, len(K))[0]
            predicted = sum(comb(k, 2*j)*lam**j*np.linalg.matrix_power(K, k-2*j) @ x
                            for j in range(k//2+1))
            close(b @ x, predicted)
    for t in (0., .13, 1., 2.56, 5., 12.7):
        B = components(flow(H, t), F, len(K))[0]
        expected = adj(U) @ np.diag(np.cos(t*g)) @ U
        close(B @ P, flow(K, t) @ P @ expected)
        close(adj(B@P) @ (B@P), expected @ expected)
    print("Four moving roots: complex polarization, dark and degenerate sectors passed.")
    print("21 derivative identities and six all-input matrix comparisons passed.")


def agreement_jet(L, eps):
    """Exact derivatives of the uninterrupted agreement at zero, g=1."""
    T = np.diag(np.ones(L, dtype=object), 1)
    T = T+T.T
    G = np.eye(L+1, dtype=object)
    G[-1, -1] += eps
    u = v = G[:, 0]
    b = []
    coeff = []
    for n in range(2*L+3):
        b.append((u+v)//2)
        assert np.array_equal(2*b[-1], u+v)
        u, v = (T+G)@u, (T-G)@v
        if n % 2 == 0:
            coeff.append((-1)**(n//2)*sum((-1)**j*comb(n, j)*(b[j]@b[n-j])
                                           for j in range(n+1)))
    return coeff


def bank_chain(L):
    F, tensor = frame(2)
    m = len(F)
    eps = 1.
    g = 1.
    T = np.diag(np.ones(L), 1)
    T += T.T
    G = g*eye(L+1)
    G[-1, -1] += eps
    K = kron(T, eye(m+1))
    V = np.array([kron(G, v) for v in star(m)])
    H = assemble(F, K, V)
    x = eye(len(K))[:, :1]
    close(squares(K, V, tensor, x), [1., 0.])
    jet = agreement_jet(L, 1)
    ref = agreement_jet(L, 0)
    assert jet[:-1] == ref[:-1] and jet[-1] != ref[-1]

    def bank(t):
        return ((flow(T+G, t)+flow(T-G, t))/2)[:, 0]

    for t in (.24, .91, pi/2):
        bx = components(flow(H, t), F, len(K))[0] @ x
        close(bx[:, 0], kron(bank(t), eye(m+1)[:, 0]))
    endpoint = n2(bank(pi/2))
    assert endpoint > 1e-15
    # Positive quadrature over a uniform waiting interval.
    u, w = np.polynomial.legendre.leggauss(32)
    h = 1.4
    z = np.column_stack([bank(t) for t in (u+1)*h/2])*np.sqrt(w/2)
    y = kron(z, eye(m+1)[:, :1])
    passed = n2(y)
    mu, gamma, d = deficit(K, V, tensor, y, 1.)
    explicit = eps**2*((1+1/m)*(2*g+eps)**2*n2(z[L])
                      +.5*(n2(z[L-1])+n2(z[L])))
    assert d > 0
    close(passed*d, explicit, 3e-12)
    # Integration independent of quadrature by exact spectral formula.
    vals, vec = np.linalg.eigh(np.block([[T+G, np.zeros_like(T)],
                                         [np.zeros_like(T), T-G]]))
    row = (vec[:L+1]+vec[L+1:])/sqrt(2)
    modes = row*row[0].conj()
    phase = (vals[:, None]-vals[None, :])*h/2
    kernel = np.exp(-1j*phase)*np.sinc(phase/pi)
    close(z@adj(z), modes@kernel@adj(modes))
    if L == 2:
        # Independently estimate the conditional coefficient from pair rates.
        def estimates(t):
            a, _, _, k = rates(F, H, y/sqrt(passed), t)
            return np.array([(1-a)/t**2, k/t**4])
        # Odd corrections can survive the conditioning. Use five positive nodes.
        estimate = sum((-1)**(j+1)*comb(5, j)*estimates(.0125*j)
                       for j in range(1, 6))
        close(estimate, [mu, gamma], 2e-5)
        # Leading short-window coefficient for the unnormalized deficit.
        short = .001
        z0 = np.column_stack([bank(t) for t in (u+1)*short/2])*np.sqrt(w/2)
        e = eps**2*((1+1/m)*(2*g+eps)**2*n2(z0[L])
                    +.5*(n2(z0[L-1])+n2(z0[L])))
        leading = eps**2*short**(2*L-2)/(2*(2*L-1)*factorial(L-1)**2)
        close(e/leading, 1., 1e-5)
    print(f"L={L}, first agreement derivative difference at {2*L+2}, "
          f"agreement at pi/2={endpoint:.8e}, pass={passed:.8f}, "
          f"conditional deficit={d:.8e}.")


if __name__ == "__main__":
    shared_roots()
    for length in range(2, 7):
        bank_chain(length)
    print("Uniform wait on [0,1.4]. Both spectral integration and 32-node quadrature passed.")
    print("Synthetic calculations only.")
