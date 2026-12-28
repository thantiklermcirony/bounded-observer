"""Independent numerical checks for Access.md. Requires NumPy. No data files."""
from itertools import product
import numpy as np

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
P = [(I+X)/2, (I-X)/2]
phases = [1, -1, 1j]
inverse = np.linalg.inv(np.array([[z**k for k in (-1, 0, 1)] for z in phases]))
tol = 5e-11


def check(a, b):
    err = np.max(np.abs(a-b))
    assert err < tol, err
    return err


def tensor(factors):
    a = np.array(1.)
    for b in factors:
        a = np.kron(a, b)
    return a


def clifford(m, w):
    n, d = m+1, (m+1)//2
    g = [tensor([Z]*k + [a] + [I]*(d-1-k)) for k in range(d) for a in (X, Y)]
    if n % 2:
        g.append(tensor([Z]*d))
    eye = np.eye(2**d)
    x = np.linalg.cholesky(np.array([[np.real(w**abs(j-k)) for k in range(n)]
                                    for j in range(n)])).T

    def frame(a):
        q, r = np.linalg.qr(a, mode='complete')
        q[:, :-1] *= np.sign(np.diag(r))
        return q
    left, right = frame(x[:, :-1]), frame(x[:, 1:])
    if np.linalg.det(right @ left.T) < 0:
        right[:, -1] *= -1
    o = right @ left.T
    check(o @ x[:, :-1], x[:, 1:])
    v = eye
    for j in range(n-1):
        for k in range(n-1, j, -1):
            t = np.arctan2(-o[k, j], o[j, j])
            c, s = np.cos(t), np.sin(t)
            o[[j, k]] = np.array([[c, -s], [s, c]]) @ o[[j, k]]
            v = (np.cos(t/2)*eye - np.sin(t/2)*g[j]@g[k]) @ v
    check(o, np.eye(n))
    check(v.conj().T @ v, eye)
    gamma = [sum(a*b for a, b in zip(col, g)) for col in x.T]
    for now, after in zip(gamma, gamma[1:]):
        check(v.conj().T @ now @ v, after)
    state = np.linalg.eigh(gamma[0])[1][:, -1]
    return v, [(eye+gamma[0])/2, (eye-gamma[0])/2], state


def branch_machine(m, w):
    e, f = np.array([1., 0.]), np.array([w, np.sqrt(1-abs(w)**2)])
    h = [(e+f)/2, (e-f)/2]
    paths = list(product(range(2), repeat=m))

    def column(path):
        steps = [h[i ^ j] for i, j in zip((0,)+path, path)]
        return tensor([I[path[-1]]] + steps)
    a = np.column_stack([column(path) for path in paths])
    gram = a.conj().T @ a
    b = np.linalg.cholesky(gram).conj().T
    # Lexicographic order alternates final sites. Cholesky preserves that split.
    p = [np.diag([float(path[-1] == i) for path in paths]) for i in range(2)]
    for j, path in enumerate(paths):
        check(p[path[-1]] @ b[:, j], b[:, j])
    norm = np.linalg.norm(h[0])
    domain, image = b[:, :2**(m-1)]/norm, b[:, ::2]+b[:, 1::2]
    check(domain.conj().T @ domain, image.conj().T @ image)
    q, r = np.linalg.qr(domain, mode='complete')
    size = len(paths)//2
    first = image @ np.linalg.inv(r[:size])
    rest = np.linalg.qr(first, mode='complete')[0][:, size:]
    v = np.column_stack([first, rest]) @ q.conj().T
    check(v.conj().T @ v, np.eye(len(paths)))
    check(v @ domain, image)
    state = b[:, 0]/norm**m
    check(np.linalg.norm(state), 1.)
    return (v, p, state), gram


def reference(w, word):
    a = P[0].copy()
    for action, index in word:
        a[1, 0] *= w
        a[0, 1] *= w.conjugate()
        op = P[index] if action == 'read' else I+(phases[index]-1)*P[0]
        a = op @ a @ op.conj().T
    return np.trace(a).real


def emulate(device, word):
    v, p, a = device
    for action, index in word:
        a = v @ a
        if action == 'read':
            a = p[index] @ a
        else:
            a = a + (phases[index]-1)*(p[0] @ a)
    return np.vdot(a, a).real


def transcripts(device, w, m, phase_count):
    alphabet = [('gate', k) for k in range(phase_count)] + [('read', k) for k in range(2)]
    count, worst = 0, 0
    for length in range(1, m+1):
        for head in product(alphabet, repeat=length-1):
            for site in range(2):
                word = head + (('read', site),)
                worst = max(worst, check(reference(w, word), emulate(device, word)))
                count += 1
    return count, worst


def recover(m, w):
    # Only selected-record probabilities are queried.
    paths = list(product(range(2), repeat=m))
    matrix = np.zeros((2**m, 2**m), complex)
    cache = {}
    for j, b in enumerate(paths):
        for k, c in enumerate(paths):
            if b[-1] != c[-1]:
                continue
            choices = [[('read', u)] if u == v else [('gate', t) for t in range(3)]
                       for u, v in zip(b, c)]
            for word in product(*choices):
                coeff = 1.
                for u, v, (act, t) in zip(b, c, word):
                    if act == 'gate':
                        coeff *= inverse[1+u-v, t]
                if word not in cache:
                    cache[word] = reference(w, word)
                matrix[j, k] += coeff * cache[word]
    return matrix, len(cache)


if __name__ == '__main__':
    n_sign = n_phase = n_rec = n_queries = 0
    err_sign = err_phase = err_rec = 0.
    for w in (-1/3, -.53+.21j, 0., .4-.2j):
        for m in range(1, 7):
            n, delta = transcripts(clifford(m, w), w, m, 2)
            n_sign += n
            err_sign = max(err_sign, delta)
        for m in range(1, 6):
            machine, expected = branch_machine(m, w)
            n, delta = transcripts(machine, w, m, 3)
            n_phase += n
            err_phase = max(err_phase, delta)
            got, calls = recover(m, w)
            n_queries += calls
            n_rec += got.size
            err_rec = max(err_rec, check(got, expected))
            assert np.linalg.matrix_rank(got) == 2**m
            assert np.linalg.eigvalsh(got)[0] > ((1-abs(w))/2)**m - tol
    print('Four phase means. All positive horizons through the stated maximum.')
    print('Fixed Clifford unitary, signs and reads through 6:', n_sign, 'transcripts')
    print('Fixed compressed unitary, three phases and reads through 5:', n_phase, 'transcripts')
    print('Reconstructed entries:', n_rec, 'from', n_queries, 'probabilities. All ranks equal 2^m.')
    print('Each probability and matrix entry error below 5e-11:',
          bool(max(err_sign, err_phase, err_rec) < tol))
    print('At m=20, total dimensions from analytic constructions or bounds:')
    print('terminal signs at most', 2*21, '| signs and reads at most', 2**10,
          '| three phases and reads exactly', 2**20)
