"""R398. Exact-model examples checked on small matrices. Run with Python -B."""
from functools import reduce
from itertools import product
from math import pi, sqrt
import numpy as np

I = np.eye(2, dtype=complex)
X = I[::-1]
Z = np.diag([1., -1.])
Y = 1j * X @ Z
letter = dict(I=I, X=X, Y=Y, Z=Z)


def p(word):
    return reduce(np.kron, (letter[s] for s in word))


def near(a, b):
    assert np.max(np.abs(a - b)) < 1.e-9


def propagator(h, t):
    e, s = np.linalg.eigh(h)
    return (s * np.exp(-1j * t * e)) @ s.conj().T


def evolved(q, u):
    return u.conj().T @ q @ u


def span(h, q):
    # Krylov space of the real infinitesimal generator on Hermitian operators.
    basis = []
    x = q
    for _ in range(len(h)**2 + 1):
        for _ in range(2):
            for b in basis:
                x = x - np.vdot(b, x).real * b
        if np.linalg.norm(x) < 1.e-10:
            return np.array(basis)
        x = x / np.linalg.norm(x)
        basis.append(x)
        x = 1j * (h @ x - x @ h)
    raise AssertionError("span did not stabilize")


def defect(h, qs):
    # Condition (C) after cancelling the auxiliary letters, over all times.
    groups = [span(h, q) for q in qs]
    worst = 0.
    for i, j, k in product(range(len(qs)), repeat=3):
        for a, b in product(groups[i], groups[j]):
            d = a @ b + (1 if i == j else -1) * b @ a
            sign = 1 if i != j and k in (i, j) else -1
            c = groups[k]
            worst = max(worst, np.max(np.abs(d @ c + sign * c @ d)))
    return worst


def block(h, qs):
    near(h, h.conj().T)
    near(propagator(h, 2.), -np.eye(len(h)))
    # The supplied signs label individual basis words. Every commuting
    # operator is diagonal, hence scalar if the matrix graph is connected.
    assert len({tuple(q[j, j] for q in qs) for j in range(len(h))}) == len(h)
    seen = {0}
    for _ in range(len(h)):
        seen.update({j for i in seen for j in range(len(h)) if abs(h[i, j]) > 1.e-9})
    assert len(seen) == len(h)
    near(defect(h, qs), 0.)
    return propagator(h, 1.)


def coherent():
    h = pi / (2 * sqrt(2)) * (-p("YI") - p("ZZ") + 2*p("XX") - 2*p("IY"))
    qs = [p("ZI"), p("IZ")]
    u = block(h, qs)
    near(evolved(qs[0], u), p("YZ"))
    near(evolved(qs[1], u), qs[1])
    for err in (0., .01, .1, .25, .5):
        b = np.array([sqrt(1-err), 1j*sqrt(err)])
        target = .5 + sqrt(err*(1-err))
        for bit, x in enumerate([1, -1]):
            state = np.kron(b, I[bit])
            out = u @ state
            near((1 - np.vdot(state, qs[0] @ state))/2, err)
            near(qs[1] @ out, x * out)
            near((1 + x * np.vdot(out, qs[0] @ out))/2, target)
        print("blank error %.2f, balanced success %.9f" % (err, target))


def parity():
    h = (pi/4 * (p("YXI") - p("XII") + p("IYZ") + p("ZZZ"))
         + pi/sqrt(2) * (p("YZX") - p("IIY")))
    qs = [p("ZII"), p("IZI"), p("IIZ")]
    u = block(h, qs)
    for q, image in zip(qs, [-p("XZZ"), p("ZYI"), p("IIZ")]):
        near(evolved(q, u), image)
    r = p("ZZI")
    near(evolved(r, u), p("YXZ"))
    bell = np.array([1., 0., 0., 1j])/sqrt(2)
    for bit, x in enumerate([1, -1]):
        state = np.kron(bell, I[bit])
        near(r @ state, state)
        out = u @ state
        near(r @ out, x*out)
        near(qs[2] @ out, x*out)
        # A parity-only read has a certain answer and leaves the vector intact.
        near(u @ out, -state)
        # Reading both signs instead kills the initial coherence.
        rho = np.outer(state, state.conj())
        rho = (rho + qs[0] @ rho @ qs[0])/2
        near(np.trace(rho @ evolved(r, u)), 0.)
    print("Parity write and source retention perfect, period two.")
    print("Initial physical dephasing reduces parity success to 1/2.")
    # A comparison of the full destination sign histories, with an unread
    # source measurement and different final times for the two first outcomes.
    n = 0
    for i, j, x, y in product(range(2), range(2), [1, -1], [1, -1]):
        a = evolved(qs[i], propagator(h, .17))
        b = evolved(qs[2], propagator(h, .31))
        c = evolved(qs[j], propagator(h, .6 + x*.05))
        f = (np.eye(8) + x*a)/2
        e = (np.eye(8) + y*c)/2
        e = f @ ((e + b @ e @ b)/2) @ f
        for offset in range(0, 8, 2):
            part = e[offset:offset+2, offset:offset+2]
            near(part, part[0, 0] * I)
            n += 1
    print(n, "initial word and transcript checks passed.")
    changed = [r, qs[1], p("IZZ")]
    assert defect(h, changed) > 1.e-5
    # Word 000 goes directly to 010. All three recoded signs reverse.
    near(abs(h[2, 0])**2, pi**2/16)
    for q in changed:
        near(q[0, 0]*q[2, 2], -1.)
    assert defect(h, [r, qs[2]]) > 1.e-5
    print("Both original systems pass (C) in one block.")
    print("Parity and source alone fail (C). The invertible recoding also fails.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    coherent()
    parity()
