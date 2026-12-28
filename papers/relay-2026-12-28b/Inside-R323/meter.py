"""R323. Sign-controlled meter, exact reset and discrimination at a whole tick."""
from math import sqrt, pi, sin, cos
import numpy as np

assert __debug__, "Run without -O so checks execute."

I = np.eye(2)
X = I[::-1]
Z = np.diag([1., -1.])
plus, minus = np.array([[1., 1.], [1., -1.]])/sqrt(2)
dark = np.outer(minus, minus)
F = np.diag([-1., 2.])
ready = np.kron(plus, I[:, 0])
other = np.kron(minus, I[:, 1])
C = np.kron(Z, X)


def outer(x):
    return np.outer(x, x.conj())


def norm(A):
    return np.linalg.norm(A, 2)


def gate(H, t):
    e, U = np.linalg.eigh(H)
    return (U*np.exp(-1j*e*t))@U.T


def settings(m):
    N = 2*m*m
    n = N-1
    d = 3/n
    k = np.array([n+2, 2*N, 2*N+1])
    x = np.sqrt(k**2-4*N)
    delta = 4*N/(k+x)
    assert delta[0] == 2 and 1 < delta[1] < 1.5 and .5 < delta[2] < 1
    assert (2*N)**2-4*N < (2*N-1)**2 and (2*N+1)**2-4*N > (2*N)**2
    alpha, beta = pi*(delta[1]-1), pi*(1-delta[2])
    p = np.array([sin(alpha+beta), sin(beta), sin(alpha)])
    p /= p.sum()
    z = np.array([1., -np.exp(1j*alpha), -np.exp(-1j*beta)])
    assert min(p) > 0 and abs(p@z) < 1.e-12
    g = d*(x-n)
    assert g[0] == 0 and g[1] > 0 and g[2] > g[1]
    assert abs(g[2]-d*(sqrt((2*n+3)**2-4*N)-n)) < 1.e-11
    return n, d, k, g, p, z


def matrices(G, v):
    M = len(G)
    A = np.kron(np.kron(I, F), np.eye(M))+np.kron(np.kron(dark, I), G)
    D = np.kron(C, np.eye(M))
    return A, A+v*D, D


def exact(m):
    n, d, k, g, p, z = settings(m)
    G, v, T = np.diag(g), d*sqrt(n+1), 2*pi/d
    blank = np.sqrt(p)
    answer = blank*z
    P = outer(blank)
    read = np.kron(np.eye(4), P)
    A, B, D = matrices(G, v)
    initial = np.kron(ready, blank)
    target = np.kron(ready, answer)
    assert abs(np.vdot(initial, target)) < 1.e-11
    assert norm(A@initial+initial) < 1.e-12
    assert norm(B@initial+initial-v*np.kron(other, blank)) < 1.e-12
    assert abs(np.linalg.eigvalsh(B)[0]+1+d) < 1.e-11
    assert abs(np.linalg.eigvalsh(A)[0]+1) < 1.e-11
    witness = A-D@A@D
    sigma = norm((G-(p@g)*np.eye(3))@blank)
    copy = np.kron(read, I)+np.kron(np.eye(12)-read, X)
    for H, state, pointer in [(A, initial, 0), (B, target, 1)]:
        out = gate(H, T)@initial*np.exp(-1j*T)
        assert norm(out-state) < 1.e-9
        assert norm(read@out-(1-pointer)*out) < 1.e-9
        assert abs(np.vdot(out, H@out)+1) < 1.e-10
        assert norm(copy@np.kron(out, I[:, 0])-np.kron(out, I[:, pointer])) < 1.e-9
        Htot = np.kron(H, I)
        assert abs(norm(copy@Htot-Htot@copy)-2*sigma) < 1.e-10
    for j in range(3):
        u = np.kron(ready, np.eye(3)[:, j])
        assert norm(witness@u+(3+g[j])*u) < 1.e-12
    for dt in (-.10, -.03, .02, .10):
        error = norm(read@gate(B, T+dt)@initial)**2
        bound = dt**4*v*v*(v*v+p@((3+g)**2))/4
        assert error < bound+1.e-16
    print(f"{m:3d} {n:6d}  {g[-1]:10.7f}  "+" ".join(f"{w:.9f}" for w in p))


def no_reset():
    rows = 0
    for n in (7, 17, 31, 71, 199):
        N = n+1
        x = np.linspace(n, 2*N-.5, 10001)[1:-1]
        k = np.sqrt(x*x+4*N)
        phase = np.exp(-1j*pi*x)
        a = phase*(np.cos(pi*k)+1j*x/k*np.sin(pi*k))
        r = -2j*phase*sqrt(N)/k*np.sin(pi*k)
        assert np.max((a-r/(2*sqrt(N))).imag) < 0
        assert np.max(np.abs((a/r).real+x/(2*sqrt(N)))) < 1.e-7
        rows += len(x)
    print(rows, "interior checks on the no-reset separating functional.")


def averaging(m, M):
    n = 2*m*m-1
    d, v, T = 3/n, 3*sqrt(n+1)/n, 2*pi*n/3
    J = d/5
    g = np.linspace(J/2, J, M)
    p = np.arange(1, M+1, dtype=float)
    p /= p.sum()
    blank = np.sqrt(p)
    _, B, _ = matrices(np.diag(g), v)
    initial = np.kron(ready, blank)
    read = np.kron(np.eye(4), outer(blank))
    # Independent expansion as a sum of 2M amplitudes with shifted frequencies.
    freq, coeff = [], []
    for gj, w in zip(g, p):
        e, U = np.linalg.eigh(np.array([[0., v], [v, 3+gj]]))
        for value, u in zip(e, U.T):
            freq.append(value)
            coeff.append(w*u*u[0])
    freq, coeff = np.array(freq), np.array(coeff)
    assert abs(np.sum(coeff*coeff)-p@p) < 1.e-12
    phase_diff = np.abs((freq[:, None]-freq[None, :]+d/2) % d-d/2)
    np.fill_diagonal(phase_diff, d)
    h = .5*(1-(3+J)/sqrt((3+J)**2+4*v*v))
    rho = h*J/(2*(M-1))
    assert phase_diff.min() >= rho-1.e-12
    # Geometric series for integer read times 1,...,L, and direct finite checks.
    for L in (7, 211, 1000000):
        phases = np.exp(-1j*T*(freq[:, None]-freq[None, :]))
        np.fill_diagonal(phases, 0)
        average = phases*(1-phases**L)/(L*(1-phases))
        np.fill_diagonal(average, 1)
        prob = np.sum((coeff@coeff.T)*average).real
        assert abs(prob-p@p) <= d/(rho*L)
        if L <= 211:
            state = initial
            U = gate(B, T)
            sample = 0.
            for _ in range(L):
                state = U@state
                sample += norm(read@state)**2/L
            assert abs(prob-sample) < 2.e-9


if __name__ == "__main__":
    print(" m      n    norm(G)         p0          p1          p2")
    for m in (2, 3, 4, 7, 10, 20, 32):
        exact(m)
    print("Reset and discrimination verified on seven full sign-orbital-qutrit pairs.")
    print("Ground offsets, pointer copy, energy incompatibility and timing bounds checked.")
    no_reset()
    for m in (2, 3, 7):
        for M in (2, 3, 6):
            averaging(m, M)
    print("Nine weak meters checked at finite whole-tick averaging horizons.")
