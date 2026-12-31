"""Fixed and drifting qubits, R482. Use Python -B with assertions and NumPy."""
from fractions import Fraction as F
from itertools import product, permutations
from math import prod
import numpy as np

arms = range(3)
other = [(1, 2), (0, 2), (0, 1)]
perms = tuple(permutations(arms))
eye = np.eye(3, dtype=np.int64)


def sign(p):
    return (-1)**sum(
        p[a] > p[b] for a, b in other)


def rot(q):
    w, x, y, z = q
    return np.array([[w*w+x*x-y*y-z*z, 2*(x*y-z*w), 2*(x*z+y*w)],
                     [2*(x*y+z*w), w*w-x*x+y*y-z*z, 2*(y*z-x*w)],
                     [2*(x*z-y*w), 2*(y*z+x*w), w*w-x*x-y*y+z*z]])


def exact(q):
    u = rot(q)
    assert q @ q == 4 and np.all(u % 4 == 0)
    return u // 4


def cross(r, x, y, z, w):
    return np.trace(r[y] @ r[x].T @ r[z] @ r[w].T)


def pair(r, i, j):
    return np.trace(r[i].T @ r[j])


def all_tables(r):
    # Nontrivial blocks of the full real invariant pairing, dimension <= 5.
    # Even supports <= 4 only. Store pair supports then all 4-slot blocks.
    from itertools import combinations
    entries = [1] + [pair(r, i, j) for i, j in combinations(range(len(r)), 2)]
    for a, *tail in combinations(range(len(r)), 4):
        for i in arms:
            b = tail[i]
            for j in arms:
                if i == j:
                    c, d = (tail[m] for m in other[i])
                    entries.append(pair(r, a, b)*pair(r, c, d))
                else:
                    c, d = tail[j], tail[3-i-j]
                    entries.append(cross(r, a, b, c, d))
    return np.array(entries, dtype=np.int64)


def finite():
    a = np.array([2, 0, 0, 0])
    b = np.array([1, 1, 1, 1])
    ep = np.array([1, 1, 1, -1])
    em = np.array([1, -1, -1, -1])
    q = b - ep
    group = [np.diag(v) @ eye[list(p)] for p in perms
             for v in product([-1, 1], repeat=3) if prod(v)*sign(p) == 1]
    assert len(group) == 24
    tests = []
    for c, tag in [(ep, 1), (em, -1)]:
        assert (a @ b, a @ c, b @ c) == (2, 2, tag*2)
        assert (a @ q, b @ q, c @ q) == (0, 2, -2)
        r = [exact(z) for z in (a, b, c)]
        turned = [exact(q).T @ z for z in r]
        raw = F(int(1+cross(r+[eye], 0, 1, 2, 3)), 16)
        assert raw == (0 if tag == 1 else F(1, 4))
        single = all_tables(turned+[eye])
        assert single[-9:].tolist() == [0, -1, 0, -1, 0, 0, 0, 0, 0]
        double = all_tables(turned+[eye, eye])
        twirl = sum(all_tables([g @ z for z in r]+[eye, eye]) for g in group)
        tests.append([all_tables(r), single, double, twirl])
        print('T', tag, 'K', 1-tag, 'one spectator original raw parity', raw)
    masks = [np.array_equal(x, y) for x, y in zip(*tests)]
    assert masks == [True, True, False, True]
    print('Equal full tables: no reference, turned one, turned two, 24-frame two', masks)


def data(r):
    # Six pair settings, three two-reference settings and six one-reference settings.
    r = list(r)+[eye, eye]
    k = [(1+pair(r, j, l))/4 for j, l in other]
    s = [(1+pair(r, i, 3))/4 for i in arms]
    d = [(1+cross(r, 3, j, l, 4))/4 for j, l in other]
    w = [[(1+cross(r, 3, b, c, i))/4 for b, c in [(j, l), (l, j)]]
         for i, (j, l) in enumerate(other)]
    return np.concatenate([k, s, d, np.ravel(w)])


def recover(values, eta):
    k, s, d, w = np.split(np.clip(values, 0., 1.), [3, 6, 9])
    w = w.reshape((3, 2)).mean(axis=1)
    h = np.array([s[j]*s[l] for j, l in other])+(k-d)/4
    L = (sum(w)-2*w-1+sum(s+k-2*s*k)-2*sum(h))/2
    order = np.argsort(k)
    if k[order[1]] <= 255*eta:
        return 0., 0
    for i in order[1:]:
        if abs(k[i]-4*h[i]) >= k[i]/8:
            return k[i]*L[i]/(k[i]-4*h[i]), 1
    assert min(s) > 0
    return prod(h)/prod(s), 2


def alternating_weights():
    # All 64 sign pairs, under the independent reference distribution.
    sq = 0
    tie = 0
    c = F(1280, 17)
    norm = F(0)
    moments = [F(0)]*3
    for s in product([1, -1], repeat=6):
        m = F(3**s.count(1), 4096)
        z = [(2*s[i]-1)*(2*s[i+3]-1) for i in arms]
        v, u = prod(z), sum(z[j]*z[l] for j, l in other)
        a = 5*v-3*u
        norm += m*abs(F(a, 5))
        if not a:
            tie += 1
            f = -c*F(11, 15)
        else:
            f = c*(1 if a > 0 else -1)
        sq += m*f*v
        for i, (j, l) in enumerate(other):
            moments[i] += m*f*z[j]*z[l]
    assert norm == F(729, 1)/c and sq == 729 and moments == [0]*3 and tie == 6
    print('64 outcomes, exact dual norm', norm, 'optimal shared bound', c)


def alternating(r):
    # Direct contraction of the 6 full Pauli dot matchings.
    total = 0.
    for p in perms:
        total += sign(p)*sum(prod(r[i][v[p[i]], v[i]] for i in arms)
                             for v in product(arms, repeat=3))
    return total


def projector_test():
    # Check actual six-qubit parity readout independently of the Pauli dot contractions.
    def matrix(q):
        w, x, y, z = q
        return np.array([[w-1j*z, -y-1j*x], [y-1j*x, w+1j*z]])

    outcomes = list(product([1, -1], repeat=3))
    I = np.eye(64)
    def povm(p):
        swaps = []
        for i in arms:
            j = 3+p[i]
            order = list(range(6))
            order[i], order[j] = order[j], order[i]
            indices = np.arange(64).reshape((2,)*6).transpose(order).ravel()
            swaps.append(I[indices])
        return np.array([(I+s[0]*swaps[0]) @ (I+s[1]*swaps[1])
                         @ (I+s[2]*swaps[2])/8 for s in outcomes])
    def score(s, t):
        z = [(2*s[i]-1)*(2*t[i]-1) for i in arms]
        a = 5*prod(z)-3*sum(z[j]*z[k] for j, k in other)
        return (1280/17)*((1 if a > 0 else -1) if a else -11/15)
    f = np.array([[score(s, t) for t in outcomes] for s in outcomes])
    final = [povm(p).reshape(8, -1) for p in perms]
    initial = povm((0, 1, 2))
    rng = np.random.default_rng(1482)
    for _ in range(12):
        q = rng.normal(size=(3, 4))
        q /= np.linalg.norm(q, axis=1)[:, None]
        A, B, C = [matrix(v) for v in q]
        V = np.kron(np.kron(np.kron(A, B), C), np.eye(8))
        state = (V @ initial @ V.conj().T).reshape(8, -1)/64
        total = 0.
        for p, Y in zip(perms, final):
            prob = state @ Y.T
            assert np.max(abs(prob.imag)) < 1.e-12 and prob.real.min() > -1.e-12
            assert abs(prob.sum()-1) < 1.e-12
            total += sign(p)*np.sum(prob.real*f)
        x, y, z = A.conj().T @ B, B.conj().T @ C, C.conj().T @ A
        target = (np.trace(x)*np.trace(y)*np.trace(z)-np.trace(x @ z @ y)).real
        assert abs(total-target) < 1.e-10
    print('Direct six-qubit projection tables', 12*len(perms), 'each with 64 outcomes')


def stress():
    rng = np.random.default_rng(482)
    branches = [0, 0, 0]
    cases = 1000
    for n in range(cases):
        x = rng.normal(size=(3, 4))
        if n % 5 == 0:
            x[0, 0] = 0.
        if n % 5 == 1:
            x[:2, 0] *= 1.e-10
        if n % 5 == 2:
            x[1] = x[2]
        if n % 5 == 3:
            x = np.eye(4)[1:]
            x[:, 0] += rng.normal(size=3)*1.e-7
        if n % 5 == 4 and n < 150:
            # Three arms with g_ij = 1/2, p_i = sqrt(1/8).
            M = np.full((3, 3), 3/8)+np.eye(3)/2
            x = np.column_stack([np.full(3, np.sqrt(1/8)), np.linalg.cholesky(M)])
        x /= np.linalg.norm(x, axis=1)[:, None]
        r = [rot(v) for v in x]
        raw = data(r)
        t = prod(x[j] @ x[l] for j, l in other)
        g = x @ x.T
        assert abs(alternating(r)-(8*t-2+4*np.linalg.det(g))) < 1.e-10
        # Tiny tolerance for floating error even in the noiseless pass.
        assert abs(recover(raw, 1.e-15)[0]-t) < 2.e-12
        for eta in [1.e-12, 1.e-8, 1.e-5, 1.e-3]:
            for direction in (rng.choice([-1., 1.], 15), rng.uniform(-1, 1, 15)):
                value, branch = recover(raw+eta*direction, eta)
                assert abs(value-t) <= 256*eta + 2.e-12
                branches[branch] += 1
    assert all(branches)
    print('Exact-data floats and alternating identities', cases)
    print('Perturbed records', sum(branches), 'all three estimator branches exercised')


if __name__ == '__main__':
    finite()
    alternating_weights()
    projector_test()
    stress()
