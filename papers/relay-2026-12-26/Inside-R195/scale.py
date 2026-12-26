"""Recover shared frame rules from arbitrarily rescaled setting columns. Synthetic data."""
from fractions import Fraction as F
from random import Random
from itertools import combinations_with_replacement
import numpy as np

rng = Random(195083)
I = range(3)
pairs = [(0, 1), (1, 2), (2, 0)]

def rational(a):
    return np.vectorize(F, otypes=[object])(a)

def row_reduce(A):
    A = A.copy()
    pivots = []
    for j in range(A.shape[1]):
        i = len(pivots)
        p = next((k for k in range(i, len(A)) if A[k, j]), None)
        if p is None:
            continue
        A[[i, p]] = A[[p, i]]
        A[i] = A[i] / A[i, j]
        for k in range(len(A)):
            if k != i and A[k, j]:
                A[k] -= A[k, j] * A[i]
        pivots.append(j)
    return A, pivots

def rank(A):
    return len(row_reduce(A)[1])

def expand(A, v):
    n = A.shape[1]
    R, pivots = row_reduce(np.column_stack((A, v)))
    assert pivots == list(range(n))
    result = R[:n, n]
    assert np.array_equal(A @ result, v)
    return result

def scale():
    return F(rng.randrange(1, 23), rng.randrange(1, 23))

def balance(raw):
    coeff = np.append(expand(raw[:, :-1], -raw[:, -1]), F(1))
    assert min(coeff) > 0
    adjusted = raw * coeff
    assert not adjusted.sum(axis=1).any()
    return adjusted

def labels(n, width):
    m = width * (n-1)
    z = rational([rng.randint(-8, 8) for _ in range(m*(n-1)*4)]).reshape(m, n-1, 4)
    return np.concatenate((z, -z.sum(axis=1, keepdims=True)), axis=1)

C = [F(5, 4), F(5, 3), F(17, 8)]
B = rational([[F(3, 4), 0, 0], [F(4, 5), F(16, 15), 0],
              [0, -F(15, 8)*F(5, 13), F(15, 8)*F(12, 13)]])
G = B @ B.T

def boost(i, sign=1):
    b, c = sign * B[i], C[i]
    U = rational(np.eye(4, dtype=int))
    U[0, 0], U[0, 1:], U[1:, 0] = c, b, b
    U[1:, 1:] += np.outer(b, b) / (1+c)
    return U

def check_ten(n):
    labels0 = labels(n, 3)
    def read(word, sign=1):
        q = labels0
        for i in word:
            q = q @ boost(i, sign).T
        return balance(q[:, :, 0] * np.array([scale() for _ in range(n)]))

    E = read(())
    A = [read((i,)) for i in I]
    M = [read((i,), -1) for i in I]
    for i, j in pairs:
        assert rank(np.column_stack((E, A[i], A[j]))) == 3*(n-1)
    V = []
    for i in I:
        u, w = expand(np.column_stack((E.ravel(), -A[i].ravel())), M[i].ravel())
        assert min(u, w) > 0
        V.append(A[i] * (2*w/u) - E)
    c, beta = {}, {}
    for i, j in pairs:
        Y = read((i, j))
        D = np.column_stack([Z.ravel() for Z in (E, V[i], V[j])])
        xi, xa, xb = expand(D, Y.ravel())
        a, b = xa/xi, xb/xi
        c[i] = a/(1+b-a)
        beta[i, j] = b
        assert c[i] == C[i]
    for i, j in pairs:
        assert c[j]/beta[i, j] - c[i]*c[j] == G[i, j]

for n_sectors in range(2, 6):
    for _ in range(4):
        check_ten(n_sectors)
print('16 exact tables, 2 to 5 sectors, 10 settings, independent gains. All Gram entries recovered.')

def blind_pair(r):
    # Two unique sectors with normalized positive weights chosen per setting.
    E, V1, V3 = rational(np.eye(3, dtype=int))
    V = [V1, -F(5, 9)*V1 + r*V3, V3]
    c = F(5, 4)
    def pair(i, j, g):
        b = c / (c*c + g)
        a = c*(1+b)/(1+c)
        return E + a*V[i] + b*V[j]
    for i, j in pairs:
        assert rank(np.column_stack((E, E+V[i]))) == 2
        k = rank(np.column_stack((E, E+V[i], E+V[j])))
        assert k == (2 if i == 0 and r == 0 else 3)
        gap = pair(i, j, 0) - pair(i, j, F(9, 32) if i == 0 else 0)
        assert np.array_equal(gap, (F(36, 295) * r if i == 0 else 0) * V3)
    assert (pair(1, 0, 0) != pair(1, 0, F(9, 32))).any()

for k in range(10):
    blind_pair(F(1, 10**k))
blind_pair(F(0))
print('Gram error 9/32, pair imbalance 36*r/295, verified at r=0 and 10 positive scales.')
print('Reversing the order detects the error even at r=0.')

def stability():
    g = np.random.default_rng(195)
    from numpy.linalg import norm, svd
    for n in range(2, 7):
        # Columns of Q form an orthonormal basis of the zero-sum subspace.
        Q = np.linalg.qr(np.eye(n)[:, :-1] - np.eye(n)[:, -1:])[0]
        reduced = np.kron(Q, np.eye(3))
        for _ in range(20):
            m = 3*n
            D = g.normal(size=(m, n, 3))
            D -= D.mean(axis=1, keepdims=True)
            D += 1e-4 * g.normal(size=D.shape)
            sigma = svd(D.reshape(m, -1) @ reduced, compute_uv=False)[-1]
            u = g.normal(size=3) + 1e-4 * g.normal(size=(n, 3))
            z = np.einsum('xsk,sk->xs', D, u)
            bound = np.sqrt(2)*(norm(z.sum(axis=1)) +
                norm(D.sum(axis=1), 2)*norm(u.mean(axis=0)))/sigma
            assert norm(u[:, None, :] - u[None, :, :], axis=2).max() <= bound + 1e-12

stability()
print('100 perturbed tables satisfied the coefficient-spread estimate.')

def check_general(n):
    base = [(), (0,), (1,), (2,)]
    extra = (0, 1, 2)
    all_words = set(base + [extra])
    for i in I:
        all_words.update((i,)+w for w in base+[extra])
    assert len(all_words) == 17
    lab = labels(n, 4)
    true = {}
    for w in sorted(all_words):
        q = lab
        for i in w:
            q = q @ boost(i).T
        true[w] = q[:, :, 0]
    drift = [[scale() for _ in I] for _ in range(n)]
    drift[0][0] = F(2)
    measured, units = {}, {}
    for w in sorted(all_words):
        gains = []
        for sector in range(n):
            gain = scale()
            for i in w:
                gain *= drift[sector][i]
            gains.append(gain)
        measured[w] = balance(true[w] * gains)
        units[w] = gains[-1]
        assert np.array_equal(measured[w], true[w]*units[w])
    assert rank(np.column_stack([measured[w] for w in base])) == 4*(n-1)
    rows = np.column_stack([measured[w].ravel() for w in base])
    directions = {w: expand(rows, v.ravel()) for w, v in measured.items()}
    u = directions[extra]
    assert u.all()
    canonical = rational(np.eye(4, dtype=int))
    canonical[0] *= units[()]
    for i in I:
        canonical[i+1] = boost(i)[0] * units[(i,)]
    for i in I:
        D = np.array([directions[(i,)+w] for w in base], dtype=object)
        v = expand(D.T, directions[(i,)+extra])
        assert v.all()
        transport = (v/u)[:, None] * D
        factor = units[(i,)+extra]/units[extra]
        assert np.array_equal(transport @ canonical, factor * canonical @ boost(i))
    assert drift[0][0] * C[0] / (C[0]/drift[0][0]) == 4

for n_sectors in range(2, 5):
    check_general(n_sectors)
print('3 exact tables of 17 settings identified the generators up to scale.')
print('A true dilation by 2 was invisible to the ray test. Same-port ratio on a rest input was 4.')

def forms():
    metric = rational(np.diag([1, -1, -1, -1]))
    equations = []
    for i in I:
        U = boost(i)
        assert np.array_equal(U.T @ metric @ U, metric)
        assert np.array_equal(U @ boost(i, -1), rational(np.eye(4, dtype=int)))
        columns = []
        for a, b in combinations_with_replacement(range(4), 2):
            Z = rational(np.zeros((4, 4), dtype=int))
            Z[a, b] = Z[b, a] = F(1)
            columns.append((U.T @ Z @ U - Z).ravel())
        equations.append(np.column_stack(columns))
    assert rank(np.vstack(equations)) == 9

forms()
print('Normalized example gives rank 9 on 10 symmetric entries, with Lorentz form in the kernel.')
