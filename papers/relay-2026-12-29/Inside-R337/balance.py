"""R337. A weak conversion contact on the regular triangular cover. Python + NumPy."""
import math as m
import numpy as np

# One primitive translation cell of the periodic cover. Taking a period of four
# cells each way gives an ordinary simplicial torus. Vertex multiplier is 1.
def blocks(k, b):
    x, y = k
    u, v = np.exp(1j*x), np.exp(1j*y)
    X = np.array([[u-1], [v-1], [u*v-1]])
    Y = m.sqrt(b)*np.array([[1, -v.conjugate()], [u.conjugate(), -1], [-1, 1]])
    assert np.linalg.norm(X.conj().T@Y) < 1.e-13
    return X, Y

def modes(k, b, face):
    x, y = k
    X, Y = blocks(k, b)
    # 9 - |1 + exp(ix) + exp(-iy)|^2, arranged to avoid cancellation.
    h = 4*sum(m.sin(t/2)**2 for t in (x, y, x+y))
    z = 1 + np.exp(1j*x) + np.exp(-1j*y)
    if face:
        w = m.sqrt(b*h/(3+abs(z)))
        site = np.array([0, z/abs(z), 1])/m.sqrt(2)
    else:
        w = m.sqrt(h)
        site = np.array([1, 0, 0])
    Q = np.column_stack((X, Y))
    edge = Q@site/w
    assert np.linalg.norm(Q.conj().T@edge-w*site) < 5.e-11
    assert abs(np.linalg.norm(edge)-1) < 5.e-11
    return w, np.concatenate((site, edge))/m.sqrt(2)

def contact(k, p, q, b):
    # Matrix element per cell with the volume factor removed.
    T = np.zeros((36, 6), complex)
    def ket(s, face):
        X, Y = blocks(s, b)
        return np.r_[0, Y[0].conj(), 0, 0, 0] if face else np.r_[X[0].conj(), np.zeros(5)]
    for face in (False, True):
        T += np.outer(np.kron(ket(p, not face), ket(q, not face)), ket(k, face).conj())
    return T

def root(b, h):
    # Equal G-norm axes for the marked horizontal bond.
    d, n = np.array([1., -.5]), np.array([0., m.sqrt(3)/2])
    face = b > 6
    if face:
        d, n = n, d
    k = h*d
    w0, state = modes(k, b, face)
    def values(t):
        p, q = k/2+h*t*n, k/2-h*t*n
        w1, u = modes(p, b, not face)
        w2, v = modes(q, b, not face)
        return (w1+w2-w0)/w0, p, q, np.kron(u, v)
    lo, hi = 0., 2.
    assert values(lo)[0] < 0 < values(hi)[0]
    for _ in range(60):
        t = (lo+hi)/2
        if values(t)[0] > 0:
            hi = t
        else:
            lo = t
    err, p, q, uv = values(t)
    match = abs(uv.conj()@contact(k, p, q, b)@state)
    assert np.linalg.norm(k-p-q) < 1.e-15 and abs(err) < 1.e-12
    assert match/h**3 > 1.e-3
    return t, abs(err), match/h**3

def sector(k, b, face):
    X, Y = blocks(k, b)
    Q = np.column_stack((np.zeros_like(X), Y) if face else (X, np.zeros_like(Y)))
    H = np.zeros((6, 6), complex)
    H[3:, :3], H[:3, 3:] = Q, Q.conj().T
    return H

def equilibrium(b):
    # Finite example restricted to one real momentum triple. This checks the
    # transpose argument on 6 + 36 amplitudes, not equilibrium of an infinite gas.
    p, q = np.array([m.pi, 0]), np.array([0, m.pi])
    k = p + q
    def energy(face):
        E = np.zeros((42, 42), complex)
        E[:6, :6] = sector(k, b, face)
        E[6:, 6:] = np.kron(sector(p, b, face), np.eye(6))+np.kron(np.eye(6), sector(q, b, face))
        return E
    V = np.zeros((42, 42), complex)
    V[6:, :6] = contact(k, p, q, b)
    V += V.conj().T.copy()
    A, B = energy(False), energy(True)
    assert np.linalg.norm(A@B-B@A) < 1.e-12
    K = A+B+.01*V
    assert np.linalg.norm(K.imag) < 1.e-12
    lam, U = np.linalg.eigh(K)
    prob = np.exp(-.2*lam)
    rho = (U*(prob/prob.sum()))@U.conj().T
    J = 1j*.01*(V@A-A@V)
    norm, residual = np.linalg.norm(J), abs(np.trace(rho@J))
    assert norm > .01 and residual < 1.e-12
    return norm, residual

if __name__ == "__main__":
    print("Regular triangular cover. V multiplier 1. F multiplier b.")
    print("Equilibrium check on a real 42-state momentum triple")
    for b in (1, 6, 24):
        norm, err = equilibrium(b)
        print(f"b={b:2d}  R={m.sqrt(b/6):.8f}  current Frobenius norm={norm:.6f}  |mean| < 1e-12")
    for b in (1, 24):
        ratio = m.sqrt(max(b/6, 6/b))
        target = m.sqrt(ratio**2-1)/2
        print(f"\nb={b}. Faster {'F' if b>6 else 'V'} to two slower. Limit t={target:.9f}")
        print("h           t           angle(deg)  relative mismatch    |reduced contact|/h^3")
        for h in (1/8, 1/32, 1/128, 1/512):
            t, err, val = root(b, h)
            print(f"{h:9.6f}   {t:.9f}   {m.degrees(2*m.atan(2*t)):9.5f}     {err:8.2e}             {val:.8f}")
        assert abs(t-target) < 1.e-5
    print("\nb=6. Fixed t=1/2. Relative gap tends to sqrt(2)-1.")
    for face in (False, True):
        h = 1/512
        k, r = h*np.array([1., -.5]), h*np.array([0., m.sqrt(3)/2])
        gap = sum(modes((k+s*r)/2, 6, not face)[0] for s in (-1, 1))/modes(k, 6, face)[0]-1
        print(f"Parent {'F' if face else 'V'}  relative gap={gap:.9f}")
        assert abs(gap-(m.sqrt(2)-1)) < 1.e-5
