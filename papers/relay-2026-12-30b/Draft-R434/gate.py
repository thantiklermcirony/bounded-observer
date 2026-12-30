"""R434 Gate and Local. Deterministic synthetic tests, Python 3.11.9, NumPy.
Run with assertions enabled. No external files, data or network required.
"""
import os
from functools import reduce
from itertools import product
from math import ceil
for variable in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[variable] = "1"
import numpy as np


I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])
PAULI = (I, X, Y, Z)
PHASES = np.array([0., .53, np.pi/2, 2.24, np.pi, 7.56])
TIMES = (-2.17, -.19, 0., .31, 1.85)
TOL = 2e-9


def equal(x, y):
    np.testing.assert_allclose(x, y, atol=TOL, rtol=TOL)


def below(x, y):
    assert np.all(np.asarray(x) <= np.asarray(y)*(1+TOL)+TOL), (x, y)


def tensor(*args):
    return reduce(np.kron, args)


def dag(M):
    return M.conj().T


def comm(M, N):
    return M @ N - N @ M


def hs(M):
    return np.linalg.norm(M)/np.sqrt(len(M))


def op(M):
    return np.linalg.norm(M, ord=2)


def evolve(G, t):
    # Positive exponent for Heisenberg conjugation.
    lam, V = np.linalg.eigh(G)
    return (V*np.exp(1j*t*lam)) @ dag(V)


def project(U, active):
    # Projection in normalized trace onto the spectator algebra.
    h = len(U)//active
    hidden = np.trace(U.reshape(active, h, active, h), axis1=0, axis2=2)/active
    return tensor(np.eye(active), hidden)


def joint(A, J, g, waits):
    """Both sign-memory blocks, each with detector and two live references.
    The columns are launch amplitudes, weighted by the sign probabilities.
    No echo, gap list or analytic reference probability is used here.
    """
    d = len(A)
    E = np.eye(d)
    plus = np.array([1., 1.])/np.sqrt(2.)
    zero = np.array([1., 0.])
    launch = tensor(plus, zero, zero).reshape(8, 1)
    red, green, both = np.zeros((3, len(waits)))
    for sign in (1, -1):
        P = (E+sign*J)/2
        R = tensor(P, launch)/np.sqrt(d)
        equal(dag(R) @ R, P/d)
        G = (tensor(A, I, I, I) + g*tensor(J-sign*E, Z, I, I)
             + 2*g*(tensor(E, I, X, I)+tensor(E, I, I, X)))
        lam, B = np.linalg.eigh(G)
        C = dag(B) @ R
        for k, t in enumerate(waits):
            out = (B @ (np.exp(-1j*t*lam)[:, None]*C)).reshape(d, 2, 2, 2, d)
            minus = (out[:, 0]-out[:, 1])/np.sqrt(2)
            red[k] += np.linalg.norm(minus)**2
            green[k] += np.linalg.norm(out[:, :, 1, 1])**2
            both[k] += np.linalg.norm(minus[:, 1, 1])**2
    equal(both, red*green)  # Fixed waits and independent reference qubits.
    return red, green


def cost(z, g, kappa=0.):
    return np.hypot(2+(2*g+kappa)*abs(z), 2*g*abs(z))


def instrument(A, J, g):
    """Compare direct measurements to the echo and the spectral measure.
    Return the defect probability data and the regularized approximant.
    """
    d = len(A)
    E = np.eye(d)
    equal(dag(A), A)
    equal(dag(J), J)
    equal(J @ J, E)
    waits = PHASES/(2*g)
    red, green = joint(A, J, g, waits)
    equal(green, np.sin(PHASES)**4)
    plus, minus = A+g*J, A-g*J
    a, B = np.linalg.eigh(plus)
    b, C = np.linalg.eigh(minus)
    overlap = dag(B) @ C
    x = (a[:, None]-b[None, :])/(2*g)
    mu = abs(overlap)**2/d
    equal(mu.sum(), 1)
    equal((mu*x*x).sum(), 1)
    eta2 = np.sum(mu*(x*x-1)**2/(1+x*x))
    below(green*eta2, 16*red)
    for k, (t, v) in enumerate(zip(waits, PHASES)):
        echo = evolve(minus, t) @ evolve(plus, -t)
        equal(4*red[k], hs(echo-evolve(J, -v))**2)
        f = np.exp(1j*v*x)-np.cos(v)-1j*x*np.sin(v)
        equal(4*red[k], np.sum(mu*abs(f)**2))
        equal(dag(echo), B @ (np.exp(1j*v*x)*overlap) @ dag(C))

    def L(M):
        return comm(A, M)/(2*g)+(J @ M+M @ J)/2

    equal(L(E), J)
    Q = B @ (2*x/(1+x*x)*overlap) @ dag(C)  # Y in the papers.
    equal(Q+L(L(Q)), 2*J)
    aa, bb = hs(Q-J), hs(L(Q)-E)
    equal(aa**2+bb**2, eta2)
    # Complete the square for an independent, generally non-Hermitian trial.
    trial = evolve(J, .38) @ evolve(A, -.24)
    equal(hs(trial-J)**2+hs(L(trial)-E)**2,
          eta2+hs(trial-Q)**2+hs(L(trial-Q))**2)
    below(hs(comm(A, Q)), 2*g*(aa+bb))
    for t in TIMES:
        motion = hs(comm(evolve(A, t), J))
        below(motion, 2*aa+2*g*abs(t)*(aa+bb))
        below(motion, cost(t, g)*np.sqrt(eta2))
    return red, green, eta2, Q, aa, bb


def compare(name, n, h, K, H, g, expected_dark):
    """H acts on active then hidden. The swap test appends the copy last."""
    d, env = 2**n, np.eye(h)
    pair = tensor(K, env)
    D = H-pair
    kappa = np.ptp(np.linalg.eigvalsh(K))
    active = np.eye(d)
    W = np.eye(d*h*d)[np.arange(d*h*d).reshape(d, h, d).transpose(2, 1, 0).ravel()]
    A = tensor(H, active)+tensor(np.eye(d*h), K)
    red, r, eta2, *_ = instrument(A, W, g)
    basis = [(sum(j != 0 for j in idx), tensor(*(PAULI[j] for j in idx)))
             for idx in product(range(4), repeat=n)]
    local = []
    for support, B in basis:
        if support != 1:
            continue
        P = tensor(B, env)
        perp = (pair-P @ pair @ P)/2
        para = pair-perp
        equal(para @ P, P @ para)
        equal(perp @ P, -P @ perp)
        below(np.ptp(np.linalg.eigvalsh(para)), kappa)
        equal(comm(H-perp, P), comm(D, P))
        p, green, e2, Q, a, b = instrument(H-perp, P, g)
        equal(green, r)
        below(hs(comm(D, Q)), 2*g*(a+b)+kappa*a)
        local.append((P, e2, p))
    assert len(local) == 3*n
    dark = sum(e2 < 1e-16 for P, e2, p in local)
    assert dark == expected_dark
    bar = np.mean([p for P, e2, p in local], axis=0)
    rho2 = np.mean([e2 for P, e2, p in local])
    below(r*rho2, 16*bar)
    if dark == 3*n:
        equal(red, 0)
        equal(bar, 0)
        equal(eta2, 0)
    else:
        assert red[2] > 1e-12 and bar[2] > 1e-12 and hs(comm(pair,D)) > 1e-6

    contractions = [tensor(B, env) for _, B in basis]
    contractions.extend([tensor(evolve(K, .37), env),
                         tensor(active[:, :1] @ active[:1, :], env)])
    M = np.triu(evolve(K, .63))
    contractions.append(tensor(M/op(M), env))
    for B in contractions:
        below(op(B), 1.)
    largest = 0.
    for T in TIMES:
        actual = evolve(H, T)
        proposal = evolve(pair, T)
        U = dag(proposal) @ actual
        U0 = project(U, d)
        below(op(U0), 1.)
        universal = 2*hs(U-U0)
        diff = hs(comm(evolve(A, T), W))
        ext = tensor(U, active)
        equal(diff, hs(comm(ext, W)))
        equal(np.trace(W @ ext @ W @ dag(ext))/len(W), hs(U0)**2)
        equal(diff**2, 2*hs(U-U0)**2)
        for B in contractions:
            err = hs(actual @ B @ dag(actual)-proposal @ B @ dag(proposal))
            equal(err, hs(comm(U, B)))
            below(err, universal)
            largest = max(largest, err)
        # This projection distance bounds every active contraction.
        below(universal**2, 2*cost(T,g)**2*eta2)
        below(r*universal**2, 32*cost(T,g)**2*red)

        for m in (1, 3, max(1, ceil((2*g+kappa)*abs(T)))):
            s = T/m
            V = evolve(D, s)
            V0 = project(V, d)
            C = cost(s, g, kappa)
            frame = 0.
            for P, e2, p in local:
                loss = hs(comm(V, P))**2
                below(loss, C*C*e2)
                frame += loss
            weighted = 0.
            for size, B in basis:
                coeff = np.trace((tensor(B, env) @ V).reshape(d,h,d,h),
                                 axis1=0, axis2=2)/d
                weighted += 8*size*hs(coeff)**2
            equal(frame, weighted)
            below(8*hs(V-V0)**2, frame)
            below(frame, 3*n*C*C*rho2)
            radius = np.sqrt(1.5*n*rho2)*C
            below(2*hs(V-V0), radius)
            below(hs(comm(V, pair)), kappa*radius/2)
            lift = evolve(H, s) @ dag(V)
            below(hs(lift-evolve(pair, s)), kappa*abs(s)*radius/2)
            step = evolve(pair, -s) @ evolve(H, s)
            step_upper = 2*hs(step-project(step, d))
            below(step_upper, (1+kappa*abs(s))*radius)
            # Projection distance is subadditive under composition. Replace
            # each relative unitary by its spectator projection, a contraction.
            below(universal, m*step_upper)
            F = (m+kappa*abs(T))*C
            below(r*universal**2, 24*n*F*F*bar)
    print(f"{name:18s} {n:1d} {h:1d}  {dark}/{3*n}    {red[2]:.7f}    "
          f"{bar[2]:.7f}    {largest:.7f}")
    return 1+len(local)


def main():
    assert __debug__, "Run without -O"
    rng = np.random.default_rng(434)
    print("Synthetic event probabilities at 2gt = pi/2 and largest sampled free error")
    print("case               n h  dark   swap red     local red    sampled error")
    K = .21*X+.39*Y-.72*Z
    K2 = tensor(Z,Z)+.3*tensor(X,I)+tensor(I,Y)
    equal((K2-tensor(X,I) @ K2 @ tensor(X,I))/2, tensor(Z,Z))
    base = tensor(K2,I)+.63*tensor(I,I,Y)
    random = rng.normal(size=(6,6))+1j*rng.normal(size=(6,6))
    cases = [
        ("matched hidden", 2, 2, K2, base, .81, 6),
        ("wrong field", 1, 1, K, K+.31*Z, .42, 1),
        ("hidden qutrit", 1, 3, K, .42*(random+dag(random)), 1.2, 0),
        ("one hidden link", 2, 2, K2, base+.77*tensor(X,I,Z), .91, 4),
        ("nonlocal residual", 2, 2, K2, base+.19*tensor(Z,Y,X)-.82*tensor(Y,Z,Z), .54, 0),
        ("fast spectator", 2, 2, K2, base+71*tensor(I,I,Z)+.7*tensor(X,X,Y), 1.5, 2),
    ]
    settings = sum(compare(*args) for args in cases)
    print("Dark counts refer to exactly commuting local settings in each model.")
    print("Joint red, green, coincidence, echo and spectral checks passed for",
          settings, "settings x", len(PHASES), "waits.")
    print("Y normal equation, minimum, commutators and prediction bounds passed.")
    print("Prediction times", *TIMES, "with three local splitting choices each.")


if __name__ == "__main__":
    main()
