"""R273. Invert real return moments using alternating nearest-neighbour layers.

The examples generate moments directly in their original representation.
Only the scalar moments enter the reconstruction. Stop at the first endpoint.
The numerical stopping tolerance is for the well-separated examples here.
"""

from math import prod, sqrt
import numpy as np


TOL = 2e-9
FUTURE = 24


def chain(c):
    """W = L M. M acts first, fixing site 1. L includes the first bond."""
    n = len(c)
    assert n and abs(c[-1]) == 1
    left, middle = np.eye(n), np.eye(n)
    for i, x in enumerate(c):
        layer = left if i % 2 == 0 else middle
        if i+1 == n:
            layer[i, i] = x
        else:
            assert abs(x) < 1
            y = sqrt(1-x*x)
            layer[i:i+2, i:i+2] = [[x, y], [-y, x]]
    assert np.array_equal(middle[:, 0], np.eye(n)[:, 0])
    w = left @ middle
    assert np.max(abs(w.T @ w-np.eye(n))) < 1e-13
    return w


def moments(w, v, last):
    v = v / np.linalg.norm(v)
    x = v
    values = []
    for _ in range(last+1):
        values.append(np.vdot(v, x).real)
        x = w @ x
    return np.array(values)


def line(prefix):
    """The two j-site endpoints determine the affine law for moment j."""
    j = len(prefix)+1
    minus, plus = [np.linalg.matrix_power(chain(prefix+[s]), j)[0, 0]
                   for s in (-1, 1)]
    centre = (plus+minus)/2
    slope = (-1)**(j-1)*prod(1-x*x for x in prefix)
    assert abs((plus-minus)/2-slope) < 1e-12
    # An interior coefficient with two different hidden continuations.
    for tail in ([1], [0.25, -0.4, -1]):
        w = chain(prefix+[0.37]+tail)
        assert abs(np.linalg.matrix_power(w, j)[0, 0]-centre-0.37*slope) < 1e-12
    return centre, slope


def reconstruct(f):
    if abs(f[0]-1) > TOL:
        raise ValueError("The zeroth moment must be one")
    c = []
    for target in f[1:]:
        centre, slope = line(c)
        if abs(slope) < 1e-8:
            raise ArithmeticError("This example needs higher precision")
        x = (target-centre)/slope
        if abs(x) > 1+TOL:
            raise ValueError("Return outside the admissible interval")
        if abs(x) >= 1-TOL:
            return c+[1 if x > 0 else -1]
        c.append(x)
    return None  # no endpoint among the moments seen


def unitary(rng, size, complex_case=False):
    w = rng.normal(size=(size, size))
    if complex_case:
        w = w+1j*rng.normal(size=w.shape)
    q, r = np.linalg.qr(w)
    diag = r.diagonal()
    return q*(diag/abs(diag))


def test(label, w, v, expected_rank, known=None):
    n = len(w)
    real_bound = 2*n if np.iscomplexobj(w) else n
    assert np.max(abs(w.conj().T @ w-np.eye(n))) < 1e-13
    f = moments(w, v, real_bound+FUTURE)
    if np.iscomplexobj(w):
        # Verify the real part against an independent real orthogonal orbit.
        real = np.block([[w.real, -w.imag], [w.imag, w.real]])
        x = np.r_[v.real, v.imag]
        assert np.max(abs(moments(real, x, len(f)-1)-f)) < 1e-12
    c = reconstruct(f[:real_bound+1])
    assert c is not None
    r = len(c)
    # The (r+1)-square orbit Gram uses no moment after the stopping index.
    indices = np.arange(r+1)
    gram = f[abs(indices[:, None]-indices[None, :])]
    assert np.linalg.eigvalsh(gram[:-1, :-1])[0] > 1e-9
    assert np.linalg.matrix_rank(gram, tol=1e-9) == r == expected_rank
    if known is not None:
        assert np.max(abs(np.array(c)-known)) < TOL
    fit = moments(chain(c), np.eye(r)[0], r+FUTURE)
    assert np.max(abs(fit[:r+1]-f[:r+1])) < TOL
    assert np.max(abs(fit[r+1:]-f[r+1:r+FUTURE+1])) < TOL
    print(f"{label:22s} {n:3d} {real_bound:5d} {r:5d} {c[-1]:+5d}  PASS")


def main():
    rng = np.random.default_rng(273)
    print("Source                   n bound  rank  last  next 24 returns")
    for s in (-1, 1):
        test(f"scalar {s:+d}", np.array([[s]]), np.ones(1), 1, [s])
    test("six-cycle", np.roll(np.eye(6), 1, axis=0), np.eye(6)[0],
         6, [0, 0, 0, 0, 0, -1])
    known = [0.25, -0.45, 0.3, 0.1, -0.15, -1]
    test("known chain", chain(known), np.eye(6)[0], 6, known)
    for n in (3, 4, 7, 8):
        test(f"orthogonal {n}", unitary(rng, n), rng.normal(size=n), n)
    g = np.array([[0.6, 0.8], [-0.8, 0.6]])
    hidden = np.eye(7)
    hidden[:2, :2], hidden[2:, 2:] = g, unitary(rng, 5)
    test("unseen complement", hidden, np.eye(7)[0], 2)
    repeated = np.eye(6)
    repeated[:2, :2], repeated[2:4, 2:4], repeated[5, 5] = g, g, -1
    test("repeated rotation", repeated, np.arange(1, 7), 4)
    for n in (2, 3, 4):
        w = unitary(rng, n, True)
        v = rng.normal(size=n)+1j*rng.normal(size=n)
        test(f"real part unitary {n}", w, v, 2*n)
    w = np.diag(np.exp(1j*np.array([0.3, -0.3, 0, np.pi, 1.7])))
    test("conjugate pair", w, np.arange(1, 6)+1j, 6)
    assert reconstruct([1, 0, 0]) is None
    for s in (-1, 1):
        assert reconstruct([1, 0, 0, s]) == [0, 0, s]
    try:
        reconstruct([1, 0.8, -0.6])
    except ValueError:
        pass
    else:
        raise AssertionError("An impossible bounded prefix was accepted")
    print("PASS 14 chains, affine slopes, two hidden tails per step, rank and 336 future moments.")
    print("PASS [1,0,0] admits both signs at step 3. [1,0.8,-0.6] is impossible.")
    print("Absolute return tolerance 2e-9. The rank and stopping tests use separate tolerances.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
