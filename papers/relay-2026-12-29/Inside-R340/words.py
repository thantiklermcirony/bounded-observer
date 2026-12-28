"""R340 Orders and Accuracy. Deterministic finite checks, no experimental data.

Run with Python 3.11, NumPy and SciPy. Products are written in matrix order.
A negative letter means the inverse of the same realized operation.
"""
import os
for var in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[var] = "1"

import numpy as np
from scipy.linalg import block_diag, expm

TOL = 3e-11
I = np.eye
kron = np.kron
pauli = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
spin = np.array([[[0, 1, 0], [1, 0, 1], [0, 1, 0]],
                 [[0, -1j, 0], [1j, 0, -1j], [0, 1j, 0]],
                 np.sqrt(2)*np.diag([1, 0, -1])]) / np.sqrt(2)
# The first four letters generate the twelve calibration operations.
# The last two introduce directions absent from every calibration word.
commands = [(np.pi, x) for x in I(3)] + [
    (2*np.pi/3, [1, 1, 1]), (.71, [1, -2, 3]), (-1.17, [2, 3, -1])]
frame = [p + (4,)*n for p in [(), (1,), (2,), (3,)] for n in range(3)]


def held_out():
    rng = np.random.default_rng(340)
    tests = [((5, 6, -5, -6), (6, 5, -6, -5)), ((-6, -5), (5, 6)),
             ((5, 4, -5), ()), ((), (-6, 1, 6))]
    for _ in range(28):
        def word(start):
            letters = rng.integers(1, 7, rng.integers(3, 11))
            return (start,) + tuple(letters * rng.choice([-1, 1], len(letters)))
        tests.append((word(5), word(-6)))
    return tests


tests = held_out()


def inv(w):
    return tuple(-i for i in reversed(w))


def apply(gates, w):
    a = I(len(gates[0]), dtype=complex)
    for s in w:
        g = gates[abs(s)-1]
        a = a @ (g if s > 0 else g.conj().T)
    return a


def order(l, m):
    # The two plus-route amplitudes interfere at the minus output.
    # Sum the probabilities over a uniform mixture of input basis states.
    minus = (l @ m - m @ l) / 2
    return np.vdot(minus, minus).real / len(l)


def swap(dims, i, j):
    assert dims[i] == dims[j]
    n = int(np.prod(dims))
    return I(n).reshape(*dims, n).swapaxes(i, j).reshape(n, n)


def read(g):
    # Raw order measurement with an explicit, equally mixed spare.
    d = len(g)
    p = 1 - 2*order(swap((d, d), 0, 1), kron(g, I(d)))
    assert abs(p - abs(np.trace(g)/d)**2) < TOL
    return p


def stationary_route(l, m):
    # Two length-two chains. The reverse hopping blocks are adjoints.
    n = len(l)
    H = np.zeros((2, 3, n, 2, 3, n), complex)
    for r, gates in enumerate(((m, l), (l, m))):
        for j, gate in enumerate(gates):
            H[r, j+1, :, r, j, :] = gate
            H[r, j, :, r, j+1, :] = gate.conj().T
    H = H.reshape(6*n, 6*n)
    initial = np.zeros((2, 3, n, n), complex)
    initial[:, 0] = I(n)/np.sqrt(2)
    out = expm(-1j*np.pi*H/np.sqrt(2)) @ initial.reshape(6*n, n)
    out = out.reshape(2, 3, n, n)
    assert np.linalg.norm(out[:, :2]) < TOL
    minus = (out[0, 2] - out[1, 2])/np.sqrt(2)
    prob = np.vdot(minus, minus).real / n
    assert abs(prob - order(l, m)) < TOL
    return prob


def basis(d):
    # Orthonormal under normalized trace, identity excluded.
    cols = []
    for i in range(1, d):
        vals = [1]*i + [-i] + [0]*(d-i-1)
        cols.append(np.diag(vals)*np.sqrt(d/(i*(i+1))))
        for j in range(i):
            x = np.zeros((d, d), complex)
            x[i, j] = np.sqrt(d/2)
            cols.extend((x+x.T, 1j*(x-x.T)))
    return np.array(cols)


def rotate(u, f):
    return np.einsum('iab,jab->ij', f.conj(), u @ f @ u.conj().T)/len(u)


def calibration(gates, contact, eps):
    d = len(gates[0])
    e = len(contact)//d
    n = d*d-1
    # Factor order is tested carrier, partner, spare tested carrier.
    strength = order(swap((d, e, d), 0, 2), kron(contact, I(d)))
    kappa = 2*strength
    assert kappa > 0
    f = basis(d)
    comp = np.einsum('iac,abcd->ibd', f.conj(),
                     contact.reshape(d, e, d, e)).reshape(n, e*e)/d
    gram = comp @ comp.conj().T/e
    assert abs(gram.trace()-kappa) < TOL
    c = strength*d*d/n
    # Compute F with spare-based probabilities, independently check the
    # full superoperator norm by constructing the conjugation matrices.
    F = np.mean([(d*d*read(apply(gates, inv(u)+v))-1)**2
                 for u in frame for v in frame])
    rotations = [rotate(apply(gates, u), f) for u in frame]
    twirl = np.mean([kron(r, r.conj()) for r in rotations], axis=0)
    assert abs(F - np.vdot(twirl, twirl).real) < TOL
    margin = None
    if F < 2:
        mean_budget = np.mean([length(u, eps) for u in frame])
        lam = np.sqrt(max(0, F-1))
        margin = 2*np.sqrt(n*kappa)*mean_budget/(1-lam)
        skew = np.linalg.norm(gram - kappa*I(n)/n)
        assert skew <= 4*np.sqrt(kappa)*mean_budget/(1-lam) + TOL
    return F, strength, c, margin, gram, f


def length(w, eps):
    return sum(eps[abs(s)-1] for s in w)


def gates(J):
    return [expm(-1j*theta*np.einsum('i,ijk->jk', v/np.linalg.norm(v), J))
            for theta, v in commands]


def disturb(u, rng):
    # Stationary coherent calibration errors. Each primitive is drawn once.
    h = rng.normal(size=u.shape) + 1j*rng.normal(size=u.shape)
    h += h.conj().T
    return expm(-2e-4j*h/np.linalg.norm(h, 2)) @ u


def experiment(name, J, noisy=False):
    d, e = 2, len(J[0])
    A, B = gates(pauli/2), gates(J)
    if e == 2:
        theta = .63
        V = np.cos(theta)*I(4) - 1j*np.sin(theta)*swap((2, 2), 0, 1)
    else:
        V = expm(-.47j*sum(kron(s, j) for s, j in zip(pauli, J)))
    if noisy:
        rng = np.random.default_rng(3400+e)
        A = [disturb(u, rng) for u in A]
        B = [disturb(w, rng) for w in B]
        V = disturb(V, rng)
    for u in [*A, *B, V]:
        assert np.linalg.norm(u.conj().T @ u - I(len(u))) < TOL

    def D(w, v):
        return order(V, kron(apply(A, w), apply(B, v)))

    eps = [np.sqrt(D((i,), (i,))) for i in range(1, len(commands)+1)]
    if not noisy:
        assert max(eps) < TOL
    other = V.reshape(d, e, d, e).transpose(1, 0, 3, 2).reshape(d*e, d*e)
    fa, sa, ca, ea, gram, f = calibration(A, V, eps)
    fb, sb, cb, eb, _, _ = calibration(B, other, eps)
    assert ea is not None
    if not noisy:
        assert abs(fa-1) < TOL
        assert (eb is not None) == (e == 2)
        if e == 2:
            assert abs(sa-sb) < TOL and abs(fb-1) < TOL

    err, hidden, both, one, bounds = [], [], [], [], []
    for w, v in tests:
        z = w + inv(v)
        for x in (w, v, z, inv(z)):
            assert np.sqrt(D(x, x)) <= length(x, eps) + TOL
        # Predictions use spare readings, with no eigenvalue fitting.
        u = apply(A, z)
        pa, pb = read(u), read(apply(B, z))
        target = ca*(1-pa)
        mixed, left, right = D(w, v), D(z, ()), D((), inv(z))
        gram_pred = sa - np.trace(rotate(u, f) @ gram).real/2
        assert abs(left-gram_pred) < TOL
        assert abs(np.sqrt(mixed)-np.sqrt(left)) <= length(v, eps)+TOL
        assert abs(np.sqrt(mixed)-np.sqrt(right)) <= length(w, eps)+TOL
        assert abs(left-target) <= ea + TOL
        assert abs(mixed-target) <= ea + 2*length(v, eps) + TOL
        assert abs(right-target) <= ea + 2*length(z, eps) + TOL
        assert abs(D((), z)-target) <= ea + 2*length(z, eps) + TOL
        if eb is not None:
            bound = ea+eb+2*length(z, eps)
            assert abs(ca*(1-pa)-cb*(1-pb)) <= bound + TOL
            pbound = min(1, (bound + abs(ca-cb))/max(ca, cb))
            assert abs(pa-pb) <= pbound + TOL
            bounds.append(pbound)
        err.append(abs(mixed/sa - d*d/(d*d-1)*(1-pa)))
        one.append(abs(left-target))
        both.append(abs(mixed-target))
        hidden.append(abs(pa-pb))

    if not noisy:
        assert max(err) < TOL
        if e == 2:
            assert max(hidden) < TOL
        else:
            assert max(hidden) > .1
        # An independent Hamiltonian implementation of one nontrivial test.
        w, v = tests[1]
        route = stationary_route(V, kron(apply(A, w), apply(B, v)))
        assert route > .01
        print(f"{name:14} {fa:6.3f} {fb:7.3f} {sa:.6f} {sb:.6f} "
              f"{max(err):.2e} {max(hidden):.6f} {route:.6f}")
    else:
        assert max(one) > 1e-10 and ea < .1
        print(f"{name:14} max eps {max(eps):.3e}   max one-sided error {max(one):.3e} "
              f"<= E_A {ea:.3e}   max mixed error {max(both):.3e}")
        if bounds:
            assert max(bounds) < 1
            print(f"  Return differences tested individually. Largest {max(hidden):.3e}, "
                  f"largest allowed bound {max(bounds):.3e}.")


def main():
    # The last carrier adds an inert singlet, retaining the full triplet.
    models = [("partial swap", pauli/2), ("spin 1", spin),
              ("spin 1 plus 0", np.array([block_diag(j, 0.) for j in spin]))]
    print("R340   Finite checks with explicit spare swaps and 12 calibration words")
    print(f"{len(tests)} held-out ordered word pairs per model, including inverses")
    print("Exact inputs    F_A     F_B      s_A      s_B  ratio err  max |PA-PB|  route")
    for name, J in models:
        experiment(name, J)
    print("Ratio errors and return differences are maxima. Route is the minus probability")
    print("from two static chains at pi/sqrt(2), checked against one direct order test.")
    print("Stationary perturbations of both letter sets and the contact")
    for name, J in models:
        experiment(name, J, True)
    print("All inequalities checked per word with absolute floating tolerance 3e-11.")
    print("Numerical consistency checks. No experimental counts.")


if __name__ == "__main__":
    main()
