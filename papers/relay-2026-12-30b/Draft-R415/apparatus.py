"""A fixed, real, finite program Hamiltonian. All outputs are model checks."""
import math

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply
from source import omega, star, B, E, close

# Working basis (P, R1, R2, tag). Battery energy is fixed by total energy.
energies = np.tile(E, 2)
d = 36
blank = np.eye(d)[0]


def preparation():
    t = omega(1)
    psi = np.zeros((18, 2))
    for e in range(5):
        idx = np.flatnonzero(energies == e)
        w, a = np.linalg.eigh(t[np.ix_(idx, idx)])
        active = w > 1e-12
        assert active.sum() == 2
        psi[idx] = a[:, active]*np.sqrt(w[active])
    close(np.linalg.norm(psi), 1.)
    # The trace over the battery discards all unequal battery energies.
    close((psi@psi.T)*(energies[:, None] == energies), t)
    v = blank-psi.ravel()
    O = np.eye(d)-2*np.outer(v, v)/(v@v)
    close(O@blank, psi.ravel())
    return O


def gates(s):
    I4, I16 = np.eye(4), np.eye(16)
    encode = np.diag(np.repeat([1., s], d//2))
    observe = np.zeros((16*d, 16*d))
    copy = np.zeros_like(observe)
    sq = B@B
    for i, P in enumerate(((sq+B)/2, (sq-B)/2, np.eye(18)-sq), 1):
        close(P@P, P)
        close(P*(energies[:, None]-energies), 0.)
        shift = np.roll(I4, i, axis=0)
        observe += np.kron(np.kron(P, np.eye(2)), np.kron(shift, I4))
    for i in range(4):
        copy += np.kron(np.eye(d), np.kron(np.diag(I4[i]), np.roll(I4, i, axis=0)))
    O = [sp.csr_matrix(g) for g in
         (np.kron(preparation(), I16), np.kron(encode, I16), observe, copy)]
    for g in O:
        close((g.T@g).toarray(), np.eye(g.shape[0]))
    return O


def machine(s, r):
    n = 4+r
    start = np.kron(blank, np.eye(16)[0])
    program = gates(s)+[sp.eye(len(start))]*(r-1)
    history = [start]
    H = sp.csr_matrix((len(start)*n,)*2)
    for j, g in enumerate(program):
        history.append(g@history[-1])
        hop = sp.csr_matrix(([np.sqrt((j+1)*(n-1-j))/2], ([j+1], [j])), shape=(n, n))
        H = H+sp.kron(hop, g, format="csr")
    A = H+H.T+4*sp.eye(H.shape[0])
    close(np.linalg.norm((A-A.T).data), 0.)
    return A, np.asarray(history)


def check(s, r):
    A, history = machine(s, r)
    n, w = history.shape
    target = np.array([0., 1/6+s*star/2, 1/6-s*star/2, 2/3])
    close((history[-1].reshape(d, 4, 4)**2).sum(axis=0), np.diag(target))
    x = np.kron(np.eye(n)[0], history[0])
    coeff = np.sqrt([math.comb(n-1, k) for k in range(n)])
    eta = (history*coeff[:, None]).ravel()*2**(-(n-1)/2)
    close(A@eta, (4+(n-1)/2)*eta)
    close(x@(A@x), 4.)
    close(np.linalg.norm(A@x-4*x)**2, (n-1)/4)
    scores = []
    for t in (0., .7, np.pi/2, np.pi, 2*np.pi):
        psi = expm_multiply(-1j*t*A, x)
        j = np.arange(n)
        predicted = coeff*(-1j*np.sin(t/2))**j*np.cos(t/2)**(n-1-j)
        close(psi.reshape(n, w), np.exp(-4j*t)*predicted[:, None]*history)
        joint = (abs(psi.reshape(n, d, 4, 4)[4:])**2).sum(axis=(0, 1))
        ready = np.linalg.norm(predicted[4:])**2
        close(joint, np.diag(target)*ready)
        scores.append(ready)
    print(f"s={s:+} r={r} dim={A.shape[0]}  "+
          " ".join(f"{z:.7f}" for z in scores))


if __name__ == "__main__":
    print("readiness at 0, 0.7, pi/2, pi, 2pi per sign block")
    for r in (1, 4, 8):
        for s in (-1, 1):
            check(s, r)
    print("All shell, gate, copy, energy, history and evolution checks passed.")
