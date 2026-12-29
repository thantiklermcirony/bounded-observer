"""Recurrence.md. Deterministic synthetic channels and a closed qutrit example."""
from math import cos, pi, sqrt
import numpy as np

rng = np.random.default_rng(40709)


def adj(a):
    return a.conj().swapaxes(-1, -2)


def check(a, b):
    np.testing.assert_allclose(a, b, atol=2e-10, rtol=2e-10)


def channel(d, count):
    z = rng.normal(size=(d*count, d))+1j*rng.normal(size=(d*count, d))
    return np.linalg.qr(z, mode="reduced")[0].reshape(count, d, d)


def columns(K):
    d = K.shape[1]
    check(np.sum(adj(K)@K, axis=0), np.eye(d))
    return K.reshape(len(K), d*d).T/sqrt(d)


def fidelity(X, Y):
    # X,Y are ensemble columns for states XX* and YY*.
    return np.sum(np.linalg.svd(adj(X)@Y, compute_uv=False))**2


def distance(X, Y):
    return np.sum(abs(np.linalg.eigvalsh(X@adj(X)-Y@adj(Y))))/2


def bell(K):
    return np.sum(abs(np.trace(K, axis1=1, axis2=2))**2)/K.shape[1]**2


def audit(K):
    d = K.shape[1]
    X = columns(K)
    U, s, Vh = np.linalg.svd(K)
    unit = U@Vh
    t = np.sum(s, axis=1)/d
    score = t@t
    check(bell(adj(unit)@K), score)
    Y = columns(unit*(t/sqrt(score))[:, None, None])
    F = fidelity(X, Y)
    assert score <= F+1e-11 <= 1+1e-10
    assert distance(X, Y)**2 <= 1-score+1e-10
    # Align a Kraus list with a second, independent random unitary mixture.
    Y2 = columns(np.vstack([channel(d, 1) for _ in K])/sqrt(len(K)))
    L, _, Rh = np.linalg.svd(adj(X)@Y2)
    X2 = X@L@Rh
    check(X2@adj(X2), X@adj(X))
    K2 = X2.T.reshape(len(K), d, d)*sqrt(d)
    t2 = np.sum(np.linalg.svd(K2, compute_uv=False), axis=1)/d
    assert fidelity(X, Y2) <= t2@t2+1e-11
    # A general CPTP feedback map per early outcome.
    T = np.vstack([channel(d, 3)@k for k in K])
    columns(T)
    assert bell(T) <= score+1e-11
    return score


def qutrit():
    d = 3
    E = np.eye(d)
    K = np.stack([(np.outer(E[i], E[j])-np.outer(E[j], E[i]))/sqrt(2)
                  for i in range(d) for j in range(i+1, d)])
    check(np.sum(K@adj(K), axis=0), E)
    check(audit(K), 2/3)
    # The environment is the outer factor, blank first.
    blank = np.vstack([E, np.zeros((9, d))])
    image = np.vstack([np.zeros((d, d)), K.reshape(-1, d)])
    S = np.eye(12)-(blank-image)@adj(blank-image)
    check(S@S, np.eye(12))
    H = pi*(np.eye(12)-S)/2
    lam, Q = np.linalg.eigh(H)
    def observed(time):
        W = (Q*np.exp(-1j*lam*time))@adj(Q)
        return (W@blank).reshape(4, d, d)
    check(observed(1)[1:], K)
    check(observed(1)[0], 0.)
    check(bell(observed(2)), 1.)
    print("Qutrit: unital early channel, best classical Bell return 2/3, actual return 1.")


def limits():
    for s in (.0001, .2, .65, .98, 1.):
        K = np.array([np.outer(np.eye(2)[i], np.eye(2)[j])*sqrt(p)
                      for i, p in enumerate(((1+s)/2, (1-s)/2)) for j in range(2)])
        A = columns(K)
        B = np.eye(4)/2
        check(distance(A, B), s/2)
        check(fidelity(A, B), (1+sqrt(1-s*s))/2)
        # Change the Kraus list to the four weighted Paulis sqrt(sigma) P / sqrt(2).
        sigma = np.diag(np.sqrt([(1+s)/2, (1-s)/2]))
        z, x = np.diag([1., -1.]), np.eye(2)[::-1]
        K2 = np.array([sigma@u/sqrt(2) for u in (np.eye(2), z, x, x@z)])
        A2 = columns(K2)
        check(A@adj(A), A2@adj(A2))
        check(audit(K2), fidelity(A, B))
    print("Five reset channels attained the classical fidelity ceiling.")
    for d in (2, 3, 10, 100):
        e = np.eye(d)
        K = np.stack([e-np.outer(e[-1], e[-1]), np.outer(e[0], e[-1])])
        columns(K)
        check(bell(K), (1-1/d)**2)
        x = (np.outer(e[0], e[0])+np.outer(e[-1], e[-1]))/2
        y = np.sum(K@x@adj(K), axis=0)
        check(y, np.outer(e[0], e[0]))
    print("d=100: Bell probability 0.9801 while the worst-input distance is at least 1/2.")


def clock():
    for r in range(2, 6):
        for Q in (5, 7, 9):
            h = 1.31
            energy = np.sqrt([2., 3., 5., 7., 11.][:r])
            w = np.arange(1, r+1, dtype=float)
            w /= np.sum(w)
            boxes = {}
            for n in range(Q**(r-1)+1):
                box = tuple(np.floor((n*h*(energy[1:]-energy[0])/(2*pi) % 1)*Q))
                if box in boxes:
                    m = n-boxes[box]
                    assert 1 <= m <= Q**(r-1)
                    f = abs(np.exp(-1j*m*h*energy)@w)**2
                    assert f >= cos(2*pi/Q)**2-1e-12
                    break
                boxes[box] = n
            else:
                raise AssertionError("missing simultaneous return")
    print("All 12 finite-spectrum return checks met the deadline.")
    # Uniform continuous mass on [-pi,pi] and two atoms at commensurate frequencies.
    # At integer times the continuous Fourier term is zero.
    n = np.arange(1, 121)
    for w in (0., .4, .99, 1.):
        amp = (1-w)*np.sinc(n)+w*(.6*np.exp(2j*pi*n/5)+.4*np.exp(2j*pi*n/3))
        check(np.max(abs(amp)**2), w**2)
    print("Four mixed spectral measures reproduced the atomic return at integer times.")


if __name__ == "__main__":
    for d in (2, 3, 4, 7):
        for k in (2, 4, 9):
            for _ in range(8):
                audit(channel(d, k))
    print("96 channels: conditional corrections, Kraus alignment and Choi bounds passed.")
    qutrit()
    limits()
    clock()
    print("Synthetic tests only.")
