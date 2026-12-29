"""R397. Direct physical irreducible blocks. Python 3 and NumPy.
No tensor of auxiliary Clifford systems. All multiplicities checked directly.
"""
import os
for var in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[var] = "1"
from functools import reduce
from itertools import combinations, product
from math import comb, cos, cosh, pi, sin, sqrt
import numpy as np

I, X, Y, Z = np.eye(2), np.eye(2)[::-1], np.array([[0,-1j],[1j,0]]), np.diag([1.,-1.])
omega, tol = 2*sqrt(2), 2e-9
tau = pi/omega


def near(x, y):
    assert np.max(abs(x-y)) < tol


def gram(g):
    # Fixed order of independent rows fixes the two orientation conventions.
    a = np.zeros((len(g), 0))
    for j in range(len(g)):
        residue = g-a @ a.T
        if residue[j, j] > 1e-10:
            a = np.column_stack((a, residue[:,j]/sqrt(residue[j,j])))
    near(a @ a.T, g)
    return a


def generators(N, chi):
    # W_j = i Gamma_j Gamma_last. These N-1 matrices alone are required.
    h = (N-1)//2
    w = [reduce(np.kron, [Z]*j+[p]+[I]*(h-j-1))
         for j in range(h) for p in (X,Y)]
    if N % 2 == 0:
        # i^(N/2) times the original volume word equals chi times identity.
        w.append(((-1)**h * chi)*reduce(np.kron, [Z]*h))
    else:
        assert chi == 0
    assert len(w) == N-1
    return np.array(w)


def component(a, chi):
    m = len(a)
    u, v = gram((np.eye(m)+a)/2), gram((np.eye(m)-a)/2)
    s, r = u.shape[1], v.shape[1]
    R = s+2*r
    N = R+m
    w = generators(N, chi)
    eye = np.eye(len(w[0]))
    H = .5j*omega*sum(w[s+j] @ w[s+r+j] for j in range(r))
    def signs(t):
        coeff = np.column_stack((u, cos(omega*t)*v, sin(omega*t)*v))
        q = np.einsum("ij,jab->iab", coeff, w[:R])
        for i in range(m-1):
            q[i] = 1j*q[i] @ w[R+i]
        return q

    q, l = signs(0), signs(tau)
    # Reconstruct each W from physical signs at three delays on these
    # complete connected components. A singleton has no index bilinears.
    d = [((q[i] @ l[-1]-l[-1] @ q[i])/(2*a[i,-1])) for i in range(m-1)]
    d.append(eye)
    def extract(x, g):
        return np.einsum("ij,jab->iab", np.linalg.pinv(g), x @ d)
    mu = (q+l)/2
    recovered = [*extract(mu,u), *extract((q-l)/2,v), *extract(signs(tau/2)-mu,v)]
    recovered += [1j*b for b in d[:-1]]
    near(np.array(recovered), w)
    if chi:
        volume = 1j**(N//2-1)*reduce(np.matmul, recovered)
        near(volume, chi*eye)
    # Check the sign of the rotation in the actual Hamiltonian evolution.
    energies, S = np.linalg.eigh(H)
    for t in (.137, tau/2, tau):
        U = (S*np.exp(-1j*t*energies)) @ S.conj().T
        near(U.conj().T @ q @ U, signs(t))
    return H, q, l, r, s


def combine(parts):
    h, q, l, r, s = parts[0]
    for h2, q2, l2, r2, s2 in parts[1:]:
        one, other = np.eye(len(h)), np.eye(len(h2))
        def join(x, y):
            return np.array([np.kron(a,other) for a in x]+[np.kron(one,b) for b in y])
        q, l = join(q,q2), join(l,l2)
        h = np.kron(h,other)+np.kron(one,h2)
        r, s = r+r2, s+s2
    return h, q, l, r, s


def check(parts, expected_d):
    h, q, l, r, s = combine(parts)
    m, d = len(q), len(h)
    assert d == expected_d
    near(h, h.conj().T)
    near(np.trace(h), 0.)
    eye = np.eye(d)
    for i, a in enumerate(q):
        near(a, a.conj().T)
        near(a @ a, eye)
        near(a @ l[i]+l[i] @ a, 0.)
        for b in q:
            near(a @ b, b @ a)
    mult = [comb(r,j)*(d//2**r) for j in range(r+1)]
    eig = np.linalg.eigvalsh(h)
    near(eig, np.repeat((np.arange(r+1)-r/2)*omega, mult))
    for beta in (.1, .7, 1.3):
        near(np.mean(np.exp(-beta*eig)), cosh(beta*omega/2)**r)

    # Independent sign bases at 0 and tau. Compute the change count directly.
    def joint(operators):
        values, S = np.linalg.eigh(sum((1<<j)*a for j,a in enumerate(operators)))
        ids = np.rint((values+(1<<m)-1)/2).astype(int)
        for j, a in enumerate(operators):
            near(S.conj().T @ a @ S, np.diag(2*((ids>>j)&1)-1))
        return ids, S
    initial, R = joint(q)
    final, L = joint(l)
    xor = final[:,None]^initial[None,:]
    count = np.array([x.bit_count() for x in range(1<<m)])[xor]
    weights = abs(L.conj().T @ R)**2/d
    mass = np.bincount(count.ravel(), weights=weights.ravel(), minlength=m+1)
    near(mass.sum(), 1.)
    assert list(np.flatnonzero(mass > tol)) == list(range(m-s, r+1))
    return initial, R.conj().T @ h @ R, mult, (m-s, r), np.mean(np.exp(-.7*eig))


def intertwiner(left, right):
    # In the two joint sign bases, only entries with equal sign labels
    # can intertwine. Impose H_left M = M H_right on those entries.
    a, h = left[:2]
    b, g = right[:2]
    i, j = np.where(a[:,None] == b[None,:])
    units = np.zeros((len(i), len(h), len(g)), complex)
    units[np.arange(len(i)), i, j] = 1
    cols = (h @ units-units @ g).reshape(len(i), -1)
    return len(i)-np.linalg.matrix_rank(cols, tol=1e-8)


def examples():
    single = np.zeros((1,1))
    pair = np.eye(2)[::-1]
    tri = np.ones((3,3))-np.eye(3)
    print("Direct physical blocks, beta = 0.7, centered Hamiltonian")
    print("case           chi     d   energy counts   changes at tau   normalized Z")
    seen, comparisons = 0, 0
    for name, matrices, expected in [
            ("pair p=0", [single,single], 4),
            ("pair p=.25", [.5*pair], 8),
            ("pair p=1", [pair], 4),
            ("triangle +", [.5*tri], 16),
            ("triangle -", [-.5*tri], 32)]:
        choices = []
        for a in matrices:
            m = len(a)
            N = m+gram(np.eye(m)+a).shape[1]+2*gram(np.eye(m)-a).shape[1]
            choices.append((-1,1) if N%2 == 0 else (0,))
        data = []
        for signs in product(*choices):
            parts = [component(a,c) for a,c in zip(matrices,signs)]
            rec = check(parts, expected)
            assert intertwiner(rec, rec) == 1
            data.append(rec)
            seen += 1
            chi = "".join({1:"+", -1:"-", 0:"."}[x] for x in signs)
            print("%-14s %-3s   %2d   %-14s   %d..%d         %.9f" %
                  (name, chi, expected, ",".join(map(str,rec[2])), *rec[3], rec[4]))
        for a,b in combinations(data, 2):
            assert intertwiner(a,b) == 0
            comparisons += 1
    print(seen, "scalar commutants,", comparisons, "inequivalent orientation pairs")
    print("Dot denotes no chirality choice. All checks passed.")


if __name__ == "__main__":
    examples()
