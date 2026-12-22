"""Independent finite-matrix checks for Interaction.md.

Local basis 00,10,01,11 (data bit first). The last factor is an optional
central memory. Each trial starts clean and reuses the same unitary twice.
"""
from math import acos, cos, pi, sin, sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

TOL = 3e-12
I = np.eye(4)
Y = np.zeros((4, 4), complex)
Y[1, 2], Y[2, 1] = -1j, 1j
Xread = np.kron(np.eye(2), [[0, 1], [1, 0]])
Yread = np.kron(np.eye(2), [[0, -1j], [1j, 0]])
Nread = np.diag([0, 1, 0, 1])
P11 = np.diag([0, 0, 0, 1])


def adj(M):
    return M.conj().T


def close(x, y):
    assert np.max(np.abs(x-y)) < TOL, (x, y)


def rotor(a):
    s = sqrt(1-a*a)
    M = I.copy()
    M[1:3, 1:3] = [[a, s], [-s, a]]
    return M


def indices(e):
    """Map data pair, tag pair and memory into the full circuit basis."""
    return np.array([[(4*(i//2+2*(j//2))+(i%2+2*(j%2)))*e+m
                      for j in range(4) for m in range(e)] for i in range(4)])


def embed(C, idx):
    A = np.zeros((idx.size, idx.size), complex)
    for row in idx:
        A[np.ix_(row, row)] = C
    return A


def trial(a, b, C, isolated=True, phi=None):
    """Full gate and channel calculation. The scalar formulas are targets."""
    e = len(C)//4
    case = indices(e)
    P = np.eye(16*e)[:, case[:, 0]]
    R = np.kron(np.kron(rotor(a), rotor(b)), np.eye(e))
    V = embed(C, case)
    W = V@R
    close(adj(W)@W, np.eye(16*e))
    clean = P
    once = W@clean
    twice = W@once
    A = adj(clean)@once
    F = adj(clean)@twice
    close(A, np.diag([1, b, a, a*b]))
    u, v = 1-a*a, 1-b*b
    close(F[2, 2], a*a-u*C[2*e, 2*e])
    close(F[1, 1], b*b-v*C[e, e])
    if not isolated:
        return F
    h = u*v
    z = C[3*e, 3*e]
    delta = h*(1-z)
    m, n = 2*a*a-1, 2*b*b-1
    close(F, np.diag([1, n, m, m*n-delta]))
    cost = np.linalg.norm((W+adj(W))@P-2*P@A)**2/4
    close(cost, h*(1+z.real)/2)
    for t, out in enumerate((once, twice), 1):
        for angle, observable in ((0, Xread), (pi/2, Yread)):
            q = []
            meter = np.kron(np.kron(I, observable), np.eye(e))
            for sender in (0, 1):
                # Expectation on plus and minus preparations. No conditioning.
                x, y = out[:, 2*sender:2*sender+2].T
                p = []
                for sign in (1, -1):
                    w = (x+sign*y)/sqrt(2)
                    p.append((1+np.vdot(w, meter@w).real)/2)
                q.append(p[0]-p[1])
            target = np.array([b, b]) if t == 1 else np.array([n, n+delta])
            close(np.array(q), (np.exp(-1j*angle)*target).real)
    if phi is None:
        return delta
    assert e == 1
    close(z, np.exp(1j*phi))
    populations = (adj(twice)@np.kron(I, Nread)@twice).diagonal()
    close(populations, np.array([0, n*n, 0, n*n + 2*b*b*delta.real]))
    # The state charged at the same point within uses one and two.
    rho = (P@adj(P)+once@adj(once))/8
    rot = R@rho@adj(R)
    tagrho = sum(rot[np.ix_(r, r)] for r in case)
    close(tagrho, np.diag(np.diag(tagrho)))
    f, g = acos(a), acos(b)
    H = -f*np.kron(Y, I)-g*np.kron(I, Y)
    spread = np.trace(rho@H@H)-np.trace(rho@H)**2
    p = np.trace(tagrho@P11)
    length, rot2, probability = formulas(a, b, phi)
    close(spread, rot2)
    close(p, probability)
    close(sqrt(spread.real)+abs(phi)*sqrt((p*(1-p)).real), length)
    return length, delta


def formulas(a, b, phi):
    s, t = sqrt(1-a*a), sqrt(1-b*b)
    f, g = acos(a), acos(b)
    A = (f*f+g*g)/2
    B = f*g*a*b*s*t/2
    M = (f*a*s*t*t+g*b*t*s*s)/4
    rot2 = A+B*(1-cos(phi))-(M*sin(phi))**2
    probability = (s*t)**2*(1+(a*b)**2*(10+6*cos(phi)))/8
    return sqrt(rot2)+abs(phi)*sqrt(probability*(1-probability)), rot2, probability


def central(phi):
    return np.diag([1, 1, 1, np.exp(1j*phi)])


def memory(z):
    """Unitary dilation of a scalar contraction, controlled by the tag pair."""
    C = np.eye(8, dtype=complex)
    s = sqrt(1-abs(z)**2)
    C[6:, 6:] = [[z, -s], [s, z.conjugate()]]
    return C


def random_u(rng, k):
    return np.linalg.qr(rng.normal(size=(k, k))+1j*rng.normal(size=(k, k)))[0]


def mixture(rng, a, b, z):
    """Hidden qubit vs a random phase fixed throughout all eight uses."""
    C = memory(z)
    phases, eigenbasis = np.linalg.eig(C[6:, 6:])
    close(adj(eigenbasis)@eigenbasis, np.eye(2))
    weights = abs(eigenbasis[0, :])**2
    R = np.kron(rotor(a), rotor(b))
    joint = embed(C, indices(2))@np.kron(R, np.eye(2))
    cases = [embed(np.diag([1, 1, 1, x]), indices(1))@R for x in phases]
    x = random_u(rng, 16)[:, 0]
    pure = np.kron(x, [1, 0])
    alternatives = [x, x]
    for _ in range(8):
        control = random_u(rng, 16)
        pure = joint@np.kron(control, np.eye(2))@pure
        alternatives = [U@control@y for U, y in zip(cases, alternatives)]
        state = pure.reshape(16, 2)
        visible = state@adj(state)
        predicted = sum(w*np.outer(y, y.conjugate()) for w, y in zip(weights, alternatives))
        close(visible, predicted)


def check():
    a = 299047/3125000
    print("Equal modes a=b=0.09569504, two uses, no reset.")
    print("phi/pi   P(X decoder)  P(Y decoder)  best axis    spread length")
    for c in (-.5, 0., .25, .5, .75, 1.):
        L, D = trial(a, a, central(c*pi), phi=c*pi)
        print("%6.2f   %.9f   %.9f   %.9f   %.9f" %
              (c, .5+D.real/4, .5+D.imag/4, .5+abs(D)/4, L))
    d = trial(a, a, memory(0))
    r = trial(a, a, central(pi/2))
    close(r.real, d.real)
    print("phi=pi/2 vs hidden z=0, Y scores %.9f vs %.9f" %
          (.5+r.imag/4, .5+d.imag/4))
    # Swap single occupancies after each pulse. It preserves all first returns.
    swap = I[[0, 2, 1, 3]]
    F = trial(a, a, swap, isolated=False)
    close(F[2, 2], a*a)
    print("Rejected central swap, isolated second amplitude %.9f instead of %.9f" %
          (F[2, 2].real, 2*a*a-1))
    rng = np.random.default_rng(184)
    for _ in range(120):
        a, b = rng.uniform(0, 1, 2)
        phi = rng.uniform(-pi, pi)
        trial(a, b, central(phi), phi=phi)
        trial(a, b, memory(rng.random()*np.exp(1j*phi)))
        # An arbitrary unitary on the complement of the three fixed inputs.
        C = np.eye(8, dtype=complex)
        ids = [1, 3, 5, 6, 7]
        C[np.ix_(ids, ids)] = random_u(rng, 5)
        trial(a, b, C)
        # Arbitrary central mixing while preserving the vacuum only.
        U = np.eye(4, dtype=complex)
        U[1:, 1:] = random_u(rng, 3)
        trial(a, b, U, isolated=False)
        lengths = np.array([formulas(a, b, x)[0] for x in np.linspace(0, pi, 101)])
        assert np.all(np.diff(lengths)>0)
    for a, b in ((0, 0), (.6, 0), (1, 0), (.7, 1), (1, 1)):
        trial(a, b, central(pi/2), phi=pi/2)
    print("480 random full-unitary tests and 5 endpoint cases passed at 3e-12.")
    print("Strict total cost increase at 101 ordered angles for each of 120 mode pairs.")
    for _ in range(12):
        mixture(rng, *rng.uniform(0, 1, 2), rng.random()*np.exp(2j*pi*rng.random()))
    print("12 hidden qubits and fixed phase mixtures matched visible states at all 8 uses.")


if __name__ == "__main__":
    check()
