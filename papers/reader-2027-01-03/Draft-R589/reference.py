"""R589. Finite readers under three different conservation assumptions."""
import numpy as np
from numpy.linalg import eigh, norm, svd

if not __debug__:
    raise RuntimeError("enable assertions")
I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
a, b = 1 / np.sqrt(3), np.sqrt(2/3)
A = a*Z+b*X
P = np.kron(A, A)
rng = np.random.default_rng(589)
tol = 3e-11


def kron(*xs):
    v = np.array([[1.]])
    for x in xs:
        v = np.kron(v, x)
    return v


def op(x):
    return norm(x, 2)


def comm(x, y):
    return x@y-y@x


def same(x, y):
    assert np.max(np.abs(x-y)) < tol


def evolution(h, t):
    w, u = eigh(h)
    return (u * np.exp(-1j*t*w)) @ u.conj().T


def traced_readout(o, rho, n):
    return np.einsum('iajb,ba->ij', o.reshape(n, len(rho), n, len(rho)), rho)


def signed_dilation(o):
    # append a degenerate two-level pointer, then read Z
    e, v = eigh(o)
    assert np.max(np.abs(e)) <= 1+tol
    e = np.clip(e, -1, 1)
    p = (v * np.sqrt((1+e)/2))@v.conj().T
    q = (v * np.sqrt((1-e)/2))@v.conj().T
    u = kron(p, I) - 1j*kron(q, Y)
    same(u.conj().T@u, np.eye(len(u)))
    read = u.conj().T@kron(np.eye(len(o)), Z)@u
    same(read[::2, ::2], o)
    return u, read[::2, ::2]


def floor(c):
    return np.hypot(b, max(0., a-c/b))/2


def gap_cost(rho, energies):
    total = 0.
    for e in np.unique(energies):
        block = rho[np.ix_(energies == e, energies == e+2)]
        if block.size:
            total += svd(block, compute_uv=False).sum()
    return total


def exact():
    # Order spin 0, spin 1, reference, pointer. The spins are in h bases.
    for c in list(np.linspace(0., .5, 101)) + [a*b]:
        rho = (I+2*c*X)/2
        d = min(c, a*b)
        J = np.zeros((4, 4))
        J[0, 3] = J[3, 0] = 1. if c <= a*b else a*b/c
        J[1, 1] = 2*a*d/b
        J[2, 2] = -J[1, 1]
        o = kron(J, Z)
        o = o.reshape((2,)*6).transpose(0, 2, 1, 3, 5, 4).reshape(8, 8)
        u, read = signed_dilation(o)
        for s in [-1, 1]:
            h = kron(Z, I, I) + s*kron(I, Z, I) + kron(I, I, np.diag([0., 2.]))
            same(comm(u, kron(h, I)), 0.)
        B = traced_readout(read, rho, 4)
        same(B, (d/b)*kron(A, Z))
        same(op(P-B)/2, floor(c))
    print("Exact additive conservation | 102 two-level constructions")
    for c in [0., .2, .4, a*b, .5]:
        print(f"  gap budget {c:.8f}   worst probability error {floor(c):.8f}")


def random_blocks():
    # Jointly block diagonal contractions. Include degenerate levels and holes.
    for k in range(320):
        en = rng.integers(0, 6, size=1+k%9)*2
        n = len(en)
        rngmat = lambda d: rng.normal(size=(d, d))+1j*rng.normal(size=(d, d))
        w = rngmat(n)
        rho = w@w.conj().T
        rho /= np.trace(rho)
        c = gap_cost(rho, en)
        d0 = np.diag(kron(Z, I, np.eye(n)) + kron(I, I, np.diag(en))).real
        d1 = np.diag(kron(I, Z, np.eye(n))).real
        O = np.zeros((4*n, 4*n), dtype=complex)
        for e, s in np.unique(np.stack([d0, d1], axis=1), axis=0):
            ix = np.flatnonzero((d0 == e) & (d1 == s))
            W = rngmat(len(ix))
            Q, _ = np.linalg.qr(W)
            O[np.ix_(ix, ix)] = (Q*rng.choice([-1., 1.], len(ix)))@Q.conj().T
        B = traced_readout(O, rho, 4)
        assert op(P-B)/2 >= floor(c)-tol
        Bt = B.copy()
        for w in [kron(I, Y), kron(Y, I)]:
            Bt = (Bt-w@Bt@w)/2
        u, v = [np.trace(Bt@kron(t, Z)).real/4 for t in [Z, X]]
        same(Bt, kron(u*Z+v*X, Z))
        assert abs(v) <= c+tol
        same(op(P-Bt)**2, b*b+(a*a-u)**2+(a*b-v)**2+2*b*abs(b*u-a*v))
    print("Exact additive conservation | 320 random invariant effects checked")


def approx():
    for r in np.linspace(0, 1, 81):
        theta = min(np.arcsin(r), np.arcsin(b)/2)
        t, z = np.sin(2*theta), np.cos(2*theta)
        mix = (1+a/z)/2
        combo = np.zeros((2, 2), dtype=complex)
        for sig, p in [(1, mix), (-1, 1-mix)]:
            u = evolution(Y, -sig*theta)
            assert op(comm(u, Z))/2 <= r+tol
            combo += p*sig*u.conj().T@Z@u
        same(combo, a*Z+t*X)
        for n in [2, 3, 7, 20]:
            j = np.zeros((2*n, 2*n), dtype=complex)
            for k in range(n-1):
                ix = [k, n+k+1]
                j[np.ix_(ix, ix)] = A
            same(comm(j, kron(Z, np.eye(n))+kron(I, np.diag(2*np.arange(n)))), 0.)
            part = traced_readout(j, np.ones((n, n))/n, 2)
            same(part, (1-1/n)*A)
            err = op(P-kron(part, combo))/2
            assert (b-t)/2-tol <= err <= (b-t)/2+1/(2*n)+tol
    print("Approximate additive conservation | 324 finite-ladder bounds")


def pulses():
    # R588 lab Z is A in this orientation of the h basis
    for r in np.linspace(0., 1., 61):
        theta = min(np.arcsin(r), np.pi/4)
        u = evolution(X, theta)
        same(op(comm(u, Z))/2, np.sin(theta))
        for t in np.linspace(0., np.pi, 33):
            ys = []
            for s in [-1, 1]:
                v = u@evolution(s*Z, t)
                ys.append(np.trace(Z@v@((I+A)/2)@v.conj().T).real)
            same(abs(ys[0]-ys[1])/2, b*abs(np.sin(2*t))*np.sin(2*theta))
    print("One sign-sensitive pulse | 2013 saturating trials")


def arbitrary_pulses():
    for k in range(300):
        n = 1+k % 4
        z = kron(Z, np.eye(n))
        r0 = kron(I, np.diag(rng.normal(size=n)))
        tmp = rng.normal(size=(2*n, 2*n))+1j*rng.normal(size=(2*n, 2*n))
        v = evolution(tmp+tmp.conj().T, (k+1)/1200)
        r = max(op(comm(v, s*z+r0)) for s in [-1, 1])/2
        j = kron(I, np.diag(rng.choice([-1., 1.], n)))
        W = v.conj().T@j@v
        bound = np.sin(2*np.arcsin(min(r, 1/np.sqrt(2))))
        assert op(W[:n, n:]) <= bound+tol
    print("One sign-sensitive pulse | 300 random unitary bounds")


def revival_cost():
    h = b*X+a*Z
    for k in (np.arange(8, 81)/8):
        t = np.pi*k/2
        total = 0.
        for parity in (0, 1):
            p = next(p for p in range(14) if p >= k and p % 2 == parity)
            size2 = (p*p+parity)/k**2-1
            # Independent enumeration, with both signs of the field projection.
            options = [(2*(m*m+n*n)/k**2-1) for m in range(16) for n in range(16)
                       if abs(m-n) <= k <= m+n and (m-n)%2 == parity]
            same(min(options), size2)
            along = p*parity/k**2
            B = along*h+np.sqrt(max(0., size2-along**2))*Y
            same(op(B)**2, size2)
            for s in [-1, 1]:
                same(evolution(B+s*h, t), (-1)**((p+s*parity)//2)*I)
            total += op(B)
        assert t*total >= np.pi*np.sqrt(6)/2-tol
    print("Revival costs | 73 exact read times checked against integer enumeration")
    W = .75*h+np.sqrt(15)*Y/4
    K = kron((I+Z)/2, W, I)+kron((I-Z)/2, I, W)
    same(op(K), np.sqrt(6)/2)
    for s0 in [-1, 1]:
        for s1 in [-1, 1]:
            F = kron(I, s0*kron(h, I)+s1*kron(I, h))
            U = evolution(K+F, np.pi)
            same(U, -kron(np.diag([s0, s1]), np.eye(4)))
            for phi in np.linspace(-np.pi, np.pi, 21):
                v = kron(np.array([[1.], [np.exp(1j*phi)]])/np.sqrt(2), np.eye(4))
                right = kron((I+s0*s1*X)/2, np.eye(4))
                same(v.conj().T@U.conj().T@right@U@v, np.cos(phi/2)**2*np.eye(4))
    print("Least action dwell | 4 operator identities and 84 phase controls")


def separated():
    h = b*X+a*Z
    W = .75*h+np.sqrt(15)*Y/4
    one = (I-Z)/2
    K = kron(one, I, W, I)+kron(I, one, I, W)
    same(op(K), np.sqrt(6))
    pair = (np.array([0, 1, 1, 0])/np.sqrt(2))[:, None]
    init = kron(pair, np.eye(4))
    for s0 in [-1, 1]:
        for s1 in [-1, 1]:
            F = kron(I, I, s0*kron(h, I)+s1*kron(I, h))
            v = evolution(F+K, np.pi)@init
            for axes in [(X, I), (I, X)]:
                same(v.conj().T@kron(*axes, I, I)@v, 0.)
            same(v.conj().T@kron(X, X, I, I)@v, s0*s1*np.eye(4))
            for _ in range(24):
                phases = rng.uniform(-6., 6., 2)
                vis = rng.uniform(0., 1., 2)
                rows = []
                for D, phi, w in zip([K, 0*K], phases, vis):
                    vals = []
                    for sign in [1., -1.]:
                        u = evolution(F+D, np.pi)@init
                        u = kron(I, np.diag([1, sign*np.exp(1j*phi)]), I, I)@u
                        vals.append([(1+sign*w)/2*u.conj().T@kron(X, R, I, I)@u
                                     for R in [X, Y]])
                    rows.append(np.sum(vals, axis=0))
                got = sum(M@N/2 for M, N in zip(*rows))
                want = s0*s1*np.prod(vis)*np.cos(phases[0]-phases[1])/2
                same(got, want*np.eye(4))
    print("Separated local readers | 4 sign pairs and 96 randomized phase controls")


def static():
    # All tensors now in lab axes. Pointer first. Check full propagators.
    h = b*X+a*Z
    beta = (13-np.sqrt(94))/(5*np.sqrt(3))
    alpha = np.sqrt(beta**2+2*a*beta)
    tf = 3*np.pi/np.hypot(1, alpha)
    for label, g0, g1, t in [('fast', np.sqrt(3)*Y, h, np.pi/2),
                             ('lab', alpha*Y, beta*Z, tf)]:
        print(f"Static {label} | duration {t:.9f} | strengths {op(g0):.9f}, {op(g1):.9f}")
        for ns in [1, 2, 3, 4]:
            def loc(x, i):
                return kron(np.eye(2**i), x, np.eye(2**(ns-i-1)))
            dim = 2**ns
            branches = [sum(loc(g, i) for i in range(ns)) for g in [g0, g1]]
            K = kron((I+Z)/2, branches[0])+kron((I-Z)/2, branches[1])
            for signs in np.ndindex(*([2]*ns)):
                signs = np.array(signs)*2-1
                F = kron(I, sum(s*loc(h, i) for i, s in enumerate(signs)))
                u = evolution(F+K, t)
                same(u, (-1)**ns*kron(np.diag([1, np.prod(signs)]), np.eye(dim)))
                same(comm(u, F), 0.)
                assert op(comm(K, F)) > .1
    print("Static detectors | 60 operator identities, arbitrary initial spin states")
    balanced = kron((I+Z)/2, np.sqrt(3)*kron(Y, I)+kron(I, h))
    balanced += kron((I-Z)/2, kron(h, I)+np.sqrt(3)*kron(I, Y))
    same(op(balanced), 1+np.sqrt(3))
    for s0 in [-1, 1]:
        for s1 in [-1, 1]:
            F = kron(I, s0*kron(h, I)+s1*kron(I, h))
            same(evolution(F+balanced, np.pi/2), kron(np.diag([s1, s0]), np.eye(4)))
    print('Balanced coupling | 4 operator identities at norm 1+sqrt(3)')
    h = b*X+a*Z
    K = kron((I+Z)/2, np.sqrt(3)*(kron(Y, I)+kron(I, Y)))
    K += kron((I-Z)/2, kron(h, I)+kron(I, h))
    for s0, s1 in np.ndindex(2, 2):
        F = kron(I, (2*s0-1)*kron(h, I)+(2*s1-1)*kron(I, h))
        for _ in range(32):
            w = rng.normal(size=(8, 8))+1j*rng.normal(size=(8, 8))
            D = w+w.conj().T
            D *= rng.uniform(0., .05)/op(D)
            t = np.pi/2 + rng.uniform(-.04, .04)
            u = evolution(F+K+D, t)
            init = kron(np.array([[1.], [1.]])/np.sqrt(2), np.eye(4))
            wrong = kron((I-(2*s0-1)*(2*s1-1)*X)/2, np.eye(4))
            failure = op(wrong@u@init)**2
            assert failure <= (t*op(D)+abs(t-np.pi/2)*op(F+K))**2+tol
    print("Perturbed static detectors | 128 uniform probability bounds")


if __name__ == '__main__':
    exact()
    random_blocks()
    approx()
    pulses()
    arbitrary_pulses()
    revival_cost()
    separated()
    static()

