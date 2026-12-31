"""Independent numerical checks for Frames.md. Python 3.11 and NumPy.

Run python -B frames.py. No file access, measurements or external services.
"""
from itertools import combinations
import numpy as np


I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.]).astype(complex)
pauli = [I, X, Y, Z]
eye = np.eye(4, dtype=complex)
basis = [np.kron(a, b) for a in pauli for b in pauli]
regular = [np.kron(I, a) for a in (X, Y, Z)]
twisted = [np.kron(Z, a) for a in (X, Y, Z)]
bell = np.array([1., 0., 0., 1.])/np.sqrt(2.)
bell_state = np.outer(bell, bell).astype(complex)


def close(x, y):
    np.testing.assert_allclose(x, y, atol=2e-11, rtol=2e-11)


def g(a, b):
    return np.trace(a@b).real/4


def j(a, b):
    return (a@b+b@a)/2


def coords(x):
    return np.array([g(b, x) for b in basis])


def linear(f):
    return np.stack([coords(f(b)) for b in basis], axis=1)


def loss(frame):
    d = 3*np.eye(16)
    for r in frame:
        a = linear(lambda x: j(r, x))
        d -= a.T@a
    return d


def twirl_test(frame, p):
    orbit = [p]+[2*j(r, j(r, p))-p for r in frame]
    for r, q in zip(frame, orbit[1:]):
        close(q, r@p@r)
    w = sum(4*g(x, y) for x, y in combinations(orbit, 2))
    avg = sum(orbit)/4
    purity = 4*g(p, p)
    close(w, 8*4*g(avg, avg)-2*purity)
    return w, purity, 4*g(avg, avg)


def sharp(x):
    return np.trace(x)*I-x


def project(x):
    a, b = x[:2, :2], x[2:, 2:]
    y = (a+sharp(b))/2
    z = np.zeros((2, 2), complex)
    return np.block([[y, z], [z, sharp(y)]])


def choi(f):
    units = np.eye(16).reshape(16, 4, 4)
    return sum(np.kron(e, f(e)) for e in units)/4


def random_density(rng, rank):
    a = rng.normal(size=(4, rank))+1j*rng.normal(size=(4, rank))
    p = a@a.conj().T
    return p/np.trace(p).real


def decode_matrix(d):
    return {int(k): int(n) for k, n in zip(*np.unique(np.rint(d).astype(int), return_counts=True))}


def check_frames(rng):
    for name, frame, counts in [("regular", regular, {0: 3, 2: 12}),
                                 ("twisted", twisted, {0: 1, 1: 6, 2: 6, 3: 2})]:
        for i, a in enumerate(frame):
            for k, b in enumerate(frame):
                close(j(a, b), int(i == k)*eye)
            plus, minus = (eye+a)/4, (eye-a)/4
            close(a, 2*(plus-minus))
            close(np.trace(plus), 1)
        d = loss(frame)
        close(d[0], 0)
        vals = np.linalg.eigvalsh(d[1:, 1:])
        close(vals, np.rint(vals))
        assert decode_matrix(vals) == counts
        print(name, "traceless loss eigenvalue multiplicities", counts)
        w, purity, avg = twirl_test(frame, bell_state)
        close(w, int(name == "twisted"))
        print(f"  Bell W={abs(w):.6f} purity={purity:.6f} average_purity={avg:.6f}")
        pair = [np.kron(Z, I), np.kron(X, I if name == "regular" else X)]
        score = sum(coords(x)@d@coords(x) for x in pair)
        close(score, int(name == "twisted"))
        print("  orthogonal pair loss", int(round(score)))
        for _ in range(128):
            o, _ = np.linalg.qr(rng.normal(size=(3, 3)))
            rotated = np.einsum("ij,jab->iab", o, np.array(frame))
            close(loss(rotated), d)
            p = random_density(rng, rng.integers(1, 5))
            w, purity, _ = twirl_test(rotated, p)
            if name == "twisted":
                assert w >= purity-1e-11
                b, c = rng.normal(size=(2, 15))
                b, c = b/np.linalg.norm(b), c/np.linalg.norm(c)
                assert b@d[1:, 1:]@b+c@d[1:, 1:]@c >= 1-abs(b@c)-1e-11
        print("  128 rotated frames and mixed or pure probes passed")


def check_projection(rng):
    e = linear(project)
    close(e, e.T)
    close(e@e, e)
    close(project(eye), eye)
    for r in twisted:
        close(project(r), r)
    assert np.linalg.matrix_rank(e, tol=1e-9) == 4
    for _ in range(128):
        p = random_density(rng, rng.integers(1, 5))
        out = project(p)
        close(np.trace(out), 1)
        assert np.linalg.eigvalsh(out).min() >= -1e-12
    smallest = np.linalg.eigvalsh(choi(project)).min()
    assert smallest < -1e-6
    print(f"twisted projection fixed dimension=4  normalized Choi minimum={smallest:.6f}")
    for strength in (1., 0.02):
        gap = np.linalg.svd(strength*(np.eye(16)-e), compute_uv=False)[11]
        close(gap, strength)
        print(f"  mixture weight={strength:.4f}  nonzero singular gap={gap:.4f}")


def check_perturbations(rng):
    for frame in (regular, twisted):
        d = loss(frame)
        q = np.stack([coords(x)[1:] for x in frame], axis=1)
        for _ in range(32):
            noisy, _ = np.linalg.qr(q+0.005*rng.normal(size=(15, 3)))
            est = np.einsum("ij,iab->jab", noisy, np.array(basis[1:]))
            eta = np.linalg.norm(q@q.T-noisy@noisy.T, 2)
            moved = loss(est)
            err = np.linalg.norm((moved-d)[1:, 1:], 2)
            assert err <= 7*eta+1e-11
            assert np.linalg.norm(moved-d, 2) <= 15*eta+1e-11
            assert 7*eta < 0.5
            assert (np.linalg.eigvalsh(moved[1:, 1:])[1] < 0.5) == (frame is regular)
    print("64 perturbed subspace checks passed")


if __name__ == "__main__":
    random = np.random.default_rng(519)
    check_frames(random)
    check_projection(random)
    check_perturbations(random)
