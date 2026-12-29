"""R402. Synthetic finite checks for Word.md. Python 3 with NumPy."""
from itertools import combinations, permutations
from math import acos, cos, exp, pi, prod, sin, sqrt
import numpy as np

rng = np.random.default_rng(40227)


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=1e-10, atol=1e-11)


def partitions(m, d, low=1):
    if d == 1:
        if m >= low:
            yield (m,)
        return
    for n in range(low, m//d+1):
        for rest in partitions(m-n, d-1, n):
            yield (n,)+rest


def frame(m, d):
    p = d/m
    q, r = divmod(m, d)
    den = (q+1)**((q+1)*r)*q**(q*(d-r))
    assert den == min(prod(n**n for n in t)
                      for h in range(1, d+1) for t in partitions(m, h))
    assert (d**m*den == m**m) == (r == 0)
    assert d**m*den >= m**m
    v = np.exp((2j*pi/m)*np.outer(np.arange(m), np.arange(d)))/sqrt(d)
    basis = np.roll(v, -1, axis=0)
    w = sqrt(p)*np.einsum("yi,yj->yij", basis, v.conj()).reshape(m*d, d)
    close(w.conj().T@w, np.eye(d))
    for a in (0, .19, pi/2):
        theta = min(a, acos(sqrt(p)))
        win = 1.
        for x in range(m):
            f = np.zeros(m*d, complex)
            f[x*d:(x+1)*d] = basis[x]
            op = w.copy()
            if p < 1:
                g = (w@v[x]-sqrt(p)*f)/sqrt(1-p)
                close(np.vdot(f, g), 0.)
                close(np.vdot(g, g), 1.)
                row_f, row_g = f.conj()@w, g.conj()@w
                op += np.outer(f, (cos(theta)-1)*row_f+sin(theta)*row_g)
                op += np.outer(g, (cos(theta)-1)*row_g-sin(theta)*row_f)
            close(op.conj().T@op, np.eye(d))
            ops = op.reshape(m, d, d)
            # Every possible outcome y leaves the same prescribed next memory.
            rows = np.einsum("yi,yij->yj", basis.conj(), ops)
            close(ops, np.einsum("yi,yj->yij", basis, rows))
            win *= abs(rows[x]@v[x])**2
        close(win, cos(acos(sqrt(p))-theta)**(2*m))


def random_iso(n, d):
    return np.linalg.qr(rng.normal(size=(n,d))+1j*rng.normal(size=(n,d)))[0]


def bound(k, d):
    return 1. if k <= d else (d/k)**(k/2)


def adaptive(m, d):
    # Random pure entangled launch. A and B each emit one sealed label per slot.
    dim_a = 3
    size = dim_a*d
    start = random_iso(size, 1).ravel()
    b = random_iso(m*d, d).reshape(m, d, d)
    effects = np.array([np.linalg.norm(k, ord=2)**2 for k in b])
    assert effects.sum() <= d+1e-10
    actual, product, touched, deltas = [], [], [], []
    for _ in range(m):
        a = random_iso(m*dim_a, dim_a).reshape(m, dim_a, dim_a)
        uncoupled = np.array([np.kron(aa, bb) for aa, bb in zip(a, b)])
        # A global interaction precedes local output, with both directions allowed.
        alpha = rng.uniform(.002, .23)
        u = random_iso(size, size)
        motion = (u*np.exp(-1j*alpha*np.linspace(-1, 1, size)))@u.conj().T
        delta = 2*sin(alpha/2)
        v = (motion-np.eye(size))/delta
        close(np.linalg.norm(v, ord=2), 1.)
        actual.append(uncoupled@motion)
        product.append(uncoupled)
        touched.append(uncoupled@v)
        deltas.append(delta)

    def accepted(ops):
        # Rows are orthogonal record sectors, columns are final memories.
        z = np.tile(start, (len(order), 1))
        for i, op in enumerate(ops):
            z = np.einsum("rij,rj->ri", op[order[:, i]], z)
        return z
    order = np.array(list(permutations(range(m))))
    z = np.zeros((len(order), size), complex)
    upper = 0.
    for n in range(m+1):
        for s in combinations(range(m), n):
            term = accepted([touched[i] if i in s else product[i] for i in range(m)])
            assert np.linalg.norm(term) <= bound(m-n, d)+1e-10
            if not n:
                assert np.linalg.norm(term)**2 <= np.prod(effects)+1e-10
            scale = prod(deltas[i] for i in s)
            z += scale*term
            upper += scale*bound(m-n, d)
    close(z, accepted(actual))
    assert np.linalg.norm(z) <= upper+1e-10
    assert upper <= (sqrt(d/m)+sqrt(exp(1))*sum(deltas)/m)**m+1e-10


if __name__ == "__main__":
    for m in range(1, 14):
        for d in range(1, m+1):
            frame(m, d)
    print("91 memory/label pairs, classical groupings and 273 frame protocols passed.")
    print("d=2, m=3: classical 1/4 and quantum 8/27 without contact.")
    for m in range(2, 6):
        for d in (1, 2):
            for _ in range(8):
                adaptive(m, d)
    print("64 correlated launches and two-way motions, all subset terms checked.")
    for m, d in [(3,2), (8,3), (32,4)]:
        a = acos(sqrt(d/m))
        print(f"m={m} d={d}  no contact {(d/m)**m:.7g}  sealed perfect cap {a:.7f}")
