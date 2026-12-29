"""Clock.md. Exact spectral certificates, small unitary checks and a robust count."""
from fractions import Fraction as Q
from math import comb, cos, pi, sin, sqrt
import numpy as np


def construction(n, parity):
    # Susceptibility weights v and transition weights w, mean frequency one.
    j = list(range(parity, 2*n, 2))
    x = [Q(2*i+1, 2*n) for i in j]
    v = [Q(comb(2*n-1, i), 2**(2*n-2)) for i in j]
    w = [a*b for a, b in zip(x, v)]
    assert sum(v) == sum(w) == 1
    assert all((2*n*a) % 4 == 1+2*parity for a in x)

    # Monic orthogonal polynomials evaluated on the nodes. Off-diagonal
    # entries of the symmetric Jacobi matrix are square roots of b2.
    prev, cur = [Q(0)]*n, [Q(1)]*n
    a, b2, table = [], [], []
    norm = Q(1)
    for i in range(n):
        table.append(cur)
        d = sum(c*z*r*r for c, z, r in zip(w, x, cur)) / norm
        a.append(d)
        b = b2[-1] if b2 else Q(0)
        nxt = [(z-d)*r-b*s for z, r, s in zip(x, cur, prev)]
        new = sum(c*r*r for c, r in zip(w, nxt))
        if i+1 < n:
            assert new > 0
            b2.append(new/norm)
        else:
            assert all(y == 0 for y in nxt)
        prev, cur, norm = cur, nxt, new

    # Entries before the common normalization of each polynomial.
    static = [[sum(c*p*q for c, p, q in zip(v, u, z))
               for z in table[:-1]] for u in table[:-1]]
    moments = [sum(c*z**h for c, z in zip(w, x)) for h in range(-1, 2*n-1)]
    M = np.diag([float(t) for t in a])+np.diag([sqrt(t) for t in b2], 1)
    M += np.triu(M, 1).T.copy()
    return a, b2, static, moments, M, np.array(x, float), np.array(w, float)


def chain(n):
    right = [construction(n, s) for s in (0, 1)]
    for idx in (0, 1, 3):
        even, odd = [item[idx] for item in right]
        assert even[:-1] == odd[:-1] and even[-1] != odd[-1]
    assert right[0][2] == right[1][2]
    inv = []
    for parity, (_, _, _, _, M, x, w) in enumerate(right):
        y, V = np.linalg.eigh(M)
        assert max(abs(x-y)) < 1e-12
        assert max(abs(w-V[0]**2)) < 1e-12
        inv.append(np.linalg.inv(M)[:-1, :-1])
        step = (2*(1-np.cos(y*pi*n))*V[0]**2/y).sum()
        signed = np.sin(y*pi*n)@(V[0]**2)
        assert abs(step-2) < 1e-11 and abs(signed-(-1)**parity) < 1e-12
    assert abs(inv[0]-inv[1]).max() < 1e-11
    t = np.linspace(0, 3*pi*n, 129)
    probs = [0.5+0.5*np.sin(np.outer(t, x))@w for *_, x, w in right]
    z = t/(2*n)
    contrast = ((-1)**(n-1)*np.sin(z)**(2*n-2)/(4*n)
                *(np.sin((2*n-1)*z)-(4*n-1)*np.sin((2*n+1)*z)))
    assert max(abs(probs[0]-probs[1]-contrast)) < 1e-12
    assert max(abs(contrast)-abs(np.sin(z))**(2*n-2)) < 1e-12
    if n == 4:
        for i, (a, b2, *_) in enumerate(right):
            print("n=4", "odd" if i else "even", "diagonal", *a, "bond squares", *b2)
    return [item[4] for item in right]


def spin_realization():
    # Two vertices, three layers each. Positive pinned graph and mode (1,-1).
    n, m = 3, 2
    N, D = n*m, 2**(n*m)
    B = np.array([[2., -1.], [-1., 2.]])
    lam = 3
    T = pi*n/lam
    down = np.zeros((N, D, D))
    for j in range(N):
        for k in range(D):
            if (k >> j) & 1:
                down[j, k-(1 << j), k] = 1
    vacuum = np.eye(D)[:, 0]
    # First-layer mode encoded by one two-site rotation and its inverse.
    i, j = 0, n
    G = np.eye(D)
    for k in range(D):
        if not ((k >> i) & 1 or (k >> j) & 1):
            pair = [k+(1 << i), k+(1 << j)]
            G[np.ix_(pair, pair)] = np.array([[1, -1], [1, 1]])/sqrt(2)
    A = G.T@(down[0]+down[0].T)@G
    local = (down[0]+down[0].T-down[n]-down[n].T)/sqrt(2)
    assert abs((A-local)@vacuum).max() < 1.e-13
    assert abs(A@A-np.eye(D)).max() < 1.e-13
    for parity, J in enumerate(chain(n)):
        K = np.kron(B, J)
        H = sum(K[a, b]*down[a].T@down[b]
                for a in range(N) for b in range(N) if K[a, b])
        w, V = np.linalg.eigh(H)
        assert abs(w[0]) < 1.e-12 and w[1] > 0.16
        transition = (V.T@A@vacuum)**2
        S = 2*transition[1:]/w[1:]
        step = S@(1-np.cos(w[1:]*T))
        assert abs(sum(S)-2/lam) < 1.e-12 and abs(step-2/lam) < 1.e-12
        assert abs(np.linalg.inv(K)[::n, ::n]-np.linalg.inv(B)).max() < 1.e-12
        evolved = lambda z, t: V@(np.exp(-1j*w*t)*(V.T@z))
        init = (vacuum+1j*A@vacuum)/sqrt(2)
        end = evolved(init, T)
        assert np.linalg.norm(end-(vacuum+(-1)**parity*A@vacuum)/sqrt(2)) < 1.e-12
        assert np.linalg.norm(evolved(A@vacuum, 2*T)+A@vacuum) < 1.e-12
        omega = lam*(4*n-1)/(2*n)
        for alpha in (-.05, 0., .05):
            for delta in (-.2/omega, 0., .2/omega):
                th = pi/4+alpha
                out = evolved(cos(th)*vacuum+1j*sin(th)*A@vacuum, T+delta)
                err = (1-(-1)**parity*np.vdot(out, A@out).real)/2
                assert err <= alpha**2+(omega*delta/2)**2+1.e-12
    print("Six spins, 64 states, mode 3. Static and step both 2/3.")
    print("One-bit pulse answers opposite at pi. Aliased at 2*pi. 18 pulse error checks.")


def alias():
    n = 4
    d = 2**n
    C = np.zeros((n, d, d))
    for i in range(n):
        for j in range(d):
            if j & (1 << i):
                C[i, j-(1 << i), j] = 1
    X = C[0]+C[0].T
    Z = np.eye(d)[:, 0]
    for parity in (0, 1):
        J = construction(n, parity)[4]
        H = sum(J[a, b]*C[a].T@C[b] for a in range(n) for b in range(n))
        z, V = np.linalg.eigh(H)
        V1 = (V*np.exp(-1j*z*pi*n))@V.T
        phases = [(-1j*(-1)**parity)**j.bit_count() for j in range(d)]
        assert abs(V1-np.diag(phases)).max() < 1e-12
        assert abs(V1@V1-np.diag([(-1)**j.bit_count() for j in range(d)])).max() < 1e-12
        x, W = np.linalg.eigh(J)
        for k in range(20):
            S = 2*(1-np.cos(x*k*pi*n))/x
            even = (W*S)@W.T
            assert abs(even-2*(1-cos(k*pi/2))*np.linalg.inv(J)).max() < 1.e-11
        # One sign, no randomization or auxiliary rotations required here.
        y = V1@(Z+1j*X@Z)/sqrt(2)
        assert np.linalg.norm(X@y-(-1)**parity*y)<1.e-12
    print("n=4 all 16 chain states have the same two-interval propagator.")
    print("20 step times per chain checked. Opposite one-interval bit outcomes.")


def tail(n, p, threshold):
    return sum(comb(n, j)*p**j*(1-p)**(n-j) for j in range(threshold, n+1))


def broad():
    # Two true examples with the same chi=5/2 and total transition weight one.
    for freqs, v in [([Q(1,10), Q(29,10)], [Q(3,4), Q(1,4)]),
                     ([Q(4,5)], [Q(1)])]:
        w = [Q(5,4)*x*c for x, c in zip(freqs, v)]
        assert sum(w) == 1
        U = sum(u*(sin(x/2)+sin(3*x/2))/2 for x, u in zip(freqs, w))
        F = sum(u*sin(x)*cos(x/2) for x, u in zip(freqs, w))
        assert abs(U-F) < 1.e-14
        print("Two-time example", " ".join(map(str, freqs)), "hit %.9f" % ((1+U)/2))
    slow = Q(3,256)+Q(11,7)*(Q(11,14)-Q(4,5)+Q(3,32))
    p0 = Q(1,2)+Q(5,8)*slow
    p1 = Q(1,2)+Q(5,8)*Q(19,40)
    print("Certified hit thresholds", p0, p1)
    for eps in (Q(0), Q(1,100)):
        for n in range(1, 250):
            u, v = Q(1), Q(0)
            for j in range(n+1):
                u -= comb(n,j)*(p0+eps)**j*(1-p0-eps)**(n-j)
                v += comb(n,j)*(p1-eps)**j*(1-p1+eps)**(n-j)
                if u <= Q(1,20) and v <= Q(1,20):
                    break
            else:
                continue
            assert u == tail(n, p0+eps, j+1)
            assert v == 1-tail(n, p1-eps, j+1)
            print("Allowance", eps, "trials", n, "threshold", j+1,
                  "upper errors %.9f %.9f" % (u, v))
            break
        else:
            raise AssertionError("no count rule")


if __name__ == "__main__":
    assert __debug__
    for n in range(2, 21):
        chain(n)
    print("n=2..20 exact parity weights, moments and projected static inverses passed.")
    print("Numerical chain spectra, phase responses and 129-time contrasts passed.")
    spin_realization()
    alias()
    broad()
    print("Constructed models only. No hardware measurements.")
