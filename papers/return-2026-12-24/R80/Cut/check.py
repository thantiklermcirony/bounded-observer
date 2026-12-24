"""R80 cut, carrier and idler tests. Python 3.10+ with NumPy."""
from itertools import product
from math import comb, sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Run without -O so that all checks are active.")

I = np.eye
charges = np.array([x.bit_count() for x in range(8)])
edges = ((1, 2), (3, 6))  # 001,010 and 011,110 in S1,R,S2 order


def close(x, y):
    np.testing.assert_allclose(x, y, atol=2e-12, rtol=0)


def cuts():
    visited = cases = 0
    for n in range(2, 9):
        for left in range(1, n):
            right = n-left
            s = min(left, right)
            hist = [0]*(2*s+1)
            mask = ((1 << left)-1) << right
            for x, y in product(range(1 << n), repeat=2):
                if x.bit_count() != y.bit_count():
                    continue
                visited += 1
                m = (x & mask).bit_count() - (y & mask).bit_count()
                hist[m+s] += 1
                a, b = (x, y) if m >= 0 else (y, x)
                gates = 0
                while (a & mask).bit_count() > (b & mask).bit_count():
                    i, j = a & ~b & mask, b & ~a & ~mask
                    assert i and j
                    flip = (i & -i) | (j & -j)
                    gates += 1
                    # Full swap both paths, except for an odd final gap.
                    # Select 10 after the half gate, so only b changes.
                    if (a & mask).bit_count() > (b & mask).bit_count()+1:
                        a ^= flip
                    b ^= flip
                assert (a & mask).bit_count() == (b & mask).bit_count()
                assert a.bit_count() == b.bit_count() == x.bit_count()
                assert gates == (abs(m)+1)//2
            expected = [comb(2*left, left+m)*comb(2*right, right+m)
                        for m in range(-s, s+1)]
            assert hist == expected and sum(hist) == comb(2*n, n)
            cases += 1
            if (left, right) == (2, 1):
                assert hist == [4, 12, 4]
                print("L=2 R=1: visible coordinates at k=0,1:", hist[s], sum(hist))
    print("Charge routing:", cases, "cuts,", visited, "ordered equal-charge pairs")


def family(u, v):
    e = I(8)/2
    for (i, j), w in zip(edges, (u, v)):
        e[i, j] = e[j, i] = w/2
    return e


def balanced(q):
    f = I(2*q)/2
    for n in range(q-1):
        f[2*n+1, 2*n+2] = f[2*n+2, 2*n+1] = 0.5
    return f


def compress(V, env, F):
    # V[carrier,environment,U] is the first isometry. F acts on carrier,S2.
    q, d, n = V.shape
    assert n == 4 and d == len(env)
    M = V.reshape(q*d, n)
    close(M.conj().T @ M, I(n))
    energy = np.add.outer(np.arange(q), env).reshape(-1)
    close(energy[:, None]*M, M*[0, 1, 1, 2])
    levels = np.add.outer(np.arange(q), [0, 1]).reshape(-1)
    close(levels[:, None]*F, F*levels)
    for A in (F, I(q*2)-F):
        close(A, A.conj().T)
        assert np.linalg.eigvalsh(A).min() >= -1e-12
    E = np.zeros((8, 8), complex)
    for K in V.transpose(1, 0, 2):
        A = np.kron(K, I(2))
        E += A.conj().T @ F @ A
    close(charges[:, None]*E, E*charges)
    if q == 2:
        p = np.linalg.norm(V[1, :, 1])**2
        assert 2*abs(E[edges[0]]) <= sqrt(p)+2e-12
        assert 2*abs(E[edges[1]]) <= np.linalg.norm(V[0, :, 1])+2e-12
    return E


def qubit(u, v):
    V = np.zeros((2, 4, 4))
    V[0, 0, 0] = V[1, 1, 3] = V[0, 3, 2] = 1
    V[1, 0, 1], V[0, 1, 1] = u, v
    V[0, 2, 1] = sqrt(max(0., 1-u*u-v*v))
    return compress(V, [0, 1, 1, 1], balanced(2))


def qutrit():
    V = np.zeros((3, 2, 4))
    V[0, 0, 0] = V[1, 0, 1] = V[2, 0, 3] = V[0, 1, 2] = 1
    return compress(V, [0, 1], balanced(3))


def idlers(E):
    X3 = I(8)[::-1]
    # Expand the three paired one-excitation states in interleaved order.
    pair = np.array([[0., 1.], [1., 0.]])/sqrt(2)
    psi = np.einsum("ij,kl,mn->ikmjln", pair, pair, pair).reshape(8, 8)
    S = psi.T @ E.T @ psi.conj()
    close(S, X3 @ E.T @ X3/8)
    for i, j in edges:
        a, b = I(8)[7-i], I(8)[7-j]
        obs = np.outer(a, b)+np.outer(b, a)
        close(charges[:, None]*obs, obs*charges)
        plus, minus = (a+b)/sqrt(2), (a-b)/sqrt(2)
        ps = np.array([w @ S @ w for w in (plus, minus)]).real
        w = 2*E[i, j].real
        close(8*(ps[0]-ps[1]), w)
        if np.allclose(E.diagonal(), .5):
            close(ps, [(1+w)/16, (1-w)/16])

def tomography(left, right):
    # One contact suffices for the small cuts tested here (maximum gap two).
    nl, nr = 1 << left, 1 << right
    n = nl*nr
    mask = (nl-1)*nr
    omega = np.exp(2j*np.pi/3)
    pairs = 0
    for x, y in product(range(n), repeat=2):
        if x.bit_count() != y.bit_count():
            continue
        pairs += 1
        m = (x & mask).bit_count()-(y & mask).bit_count()
        a, b = (x, y) if m >= 0 else (y, x)
        U = I(n)
        l, r = a, b
        if m:
            i, j = a & ~b & mask, b & ~a & ~mask
            i, j = i & -i, j & -j
            h = np.array([[1., 1.], [1., -1.]])/sqrt(2)
            for t in range(n):
                if t & i and not t & j:
                    z = [t, t ^ i ^ j]
                    U[np.ix_(z, z)] = h if abs(m) == 1 else [[0., 1.], [1., 0.]]
            l, r = (a if abs(m) == 1 else a ^ i ^ j), b ^ i ^ j
        close(U.T @ U, I(n))
        def test(d, i, j):
            assert i.bit_count() == j.bit_count()
            return I(d)[i] if i == j else (I(d)[i]+I(d)[j])/sqrt(2)
        bra = np.kron(test(nl, l//nr, r//nr), test(nr, l%nr, r%nr)) @ U
        assert bra[a]*bra[b] > 0
        recovered = np.zeros((n, n), complex)
        L, R = np.arange(n)//nr, np.arange(n)%nr
        for p, q, s, t in product(range(3), repeat=4):
            phase = omega**(p*(L == a//nr)+q*(R == a%nr)+s*(L == b//nr)+t*(R == b%nr))
            vector = phase*bra
            recovered += np.outer(vector, vector.conj())*phase[b]/phase[a]/81
        close(recovered, np.outer(I(n)[a], I(n)[b])*bra[a]*bra[b])
    print("L=%d R=%d: explicit local phase scans isolated all %d ordered entries" %
          (left, right, pairs))



def random_check():
    rng = np.random.default_rng(80211)
    for _ in range(96):
        def unitary(n):
            return np.linalg.qr(rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)))[0]

        env = np.repeat([0, 1, 2], 2)
        rows = np.add.outer([0, 1], env).reshape(-1)
        V = np.zeros((12, 4), complex)
        F = np.zeros((4, 4), complex)
        for charge in range(3):
            r = np.flatnonzero(rows == charge)
            c = np.flatnonzero(np.array([0, 1, 1, 2]) == charge)
            V[np.ix_(r, c)] = unitary(len(r))[:, :len(c)]
            u = unitary(len(c))
            F[np.ix_(c, c)] = (u*rng.random(len(c))) @ u.conj().T
        idlers(compress(V.reshape(2, 6, 4), env, F))
    print("96 seeded complex isometries and effects passed carrier and idler tests")


def targets():
    for u, v in product(np.linspace(-1, 1, 21), repeat=2):
        a, b = abs(u), abs(v)
        delta = 0. if u*u+v*v <= 1 else (a+b-sqrt(2-(a-b)**2))/2
        x, y = np.sign(u)*max(0., a-delta), np.sign(v)*max(0., b-delta)
        assert x*x+y*y <= 1+1e-12
        if delta > 0:
            close(x*x+y*y, 1)
        fitted = qubit(x, y)
        close(fitted, family(x, y))
        close(np.linalg.norm(family(u, v)-fitted, ord=2), delta/2)
        idlers(fitted)
        idlers(family(u, v))
    print("441 signed targets passed nearest-qubit construction, TV and probability tests")
    E = qutrit()
    close(E, family(1, 1))
    idlers(E)
    t = 1/sqrt(2)
    dist = np.linalg.norm(E-qubit(t, t), ord=2)
    close(dist, (1-t)/2)
    print("Three-level target (1,1), best two-level fit (%.12f, %.12f)" % (t, t))
    print("Minimum worst-input TV %.12f" % dist)


if __name__ == "__main__":
    cuts()
    tomography(2, 1)
    tomography(2, 2)
    random_check()
    targets()
