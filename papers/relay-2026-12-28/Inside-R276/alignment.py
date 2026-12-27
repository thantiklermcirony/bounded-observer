"""R276. One common body unitary from approximate agreement of squared lengths.

Let A,B map to the same complex Hilbert space F of finite dimension m.
For Hilbert inputs and bounded maps, put delta = ||A* A - B* B||, the
largest absolute difference of squared lengths over unit inputs. All
norms of maps here are operator norms. One unitary U on F satisfies

    ||U A - B||^2 <= 2 delta.

Restrict first to the span of the two adjoint ranges. This is finite.
Choose U with (U A) B* positive by the polar decomposition of A B*
and unitary extension. Put C = U A + B and D = U A - B. Then
    C D* = D C*,      C C* >= D D*,      C* D + D* C = 2(A* A - B* B).
For top singular vectors D x = s y, D* y = s x, expansion gives
    4 delta^2 >= ||(C* D + D* C)x||^2
        = s^2 ||C* y||^2 + ||D* C x||^2 + 2 s^2 ||C x||^2 >= s^4.
The middle cross term uses D C* = C D*. No inverse was taken. The zero
case is immediate. For m < n use two m-row coisometries identical
except for orthogonal last rows. Then delta = 1 and for every U,
the last diagonal entry of D D* is 2. U = I attains the bound.

When all nonzero singular values of A and B are >= sigma > 0 and
delta < sigma^2, their ranks agree. Otherwise a unit vector in the
larger adjoint range and the other kernel contradicts the error bound.
Choose U to map ran A onto ran B as well, by performing the same polar
extension between those spaces first. On that common output range
C C* + D D* >= 4 sigma^2 I. Thus s^2 (4 sigma^2 - s^2) <= 4 delta^2.
Since s^2 <= 2 delta, the lower branch applies, giving
    s^2 <= 2 (sigma^2 - sqrt(sigma^4 - delta^2)).
Equality holds for the two coisometries scaled by sigma with a last-row
angle theta in [0,pi/2] and delta = sigma^2 sin(theta). Indeed for any U,
the last diagonal entry of D D* is >= 2 sigma^2 (1 - cos(theta)).

If the active input dimension rank([A over B]) <= m, one can instead
achieve ||U A - B||^2 <= delta. On that input choose isometries V,W with
A = V |A|, B = W |B|, extending the polar factors on their kernels.
Take U V = W. For P = |A|, Q = |B|, let x be a unit eigenvector of P-Q
with eigenvalue b of largest modulus. Then
    |<x,(P^2-Q^2)x>| = |b| <x,(P+Q)x> >= b^2.
This proves the estimate. A = 0, ||B|| = 1 attains it.

The additive statements without a singular floor also hold on a bare
complex vector space when the discrepancy on x is bounded by a positive
semidefinite quadratic form w(x). The conclusion is ||U A x - B x||^2
<= 2 w(x), or w(x) in the active-dimension case. On any finite input
span use w plus an arbitrarily small positive definite form as the
squared input norm. Pass to a limit using compactness of U(m). Each
finite list of constraints is now feasible. The closed constraints
have a common solution by compactness, even on an infinite domain.

For relative control | ||Ax||^2 - ||Bx||^2 | <= e ||Ax||^2 on all x,
C(Ax) = Bx is well-defined on ran A. Its singular values s_i lie in
[sqrt(max(0,1-e)), sqrt(1+e)]. Extend its polar isometry to a unitary
on F. Then ||UAx-Bx|| <= max_i |s_i-1| ||Ax||. This is optimal by
the reverse triangle inequality on a right singular vector of C.
For A = 0 also B = 0. In the symmetric version replace e ||Ax||^2 by
e (||Ax||^2 + ||Bx||^2), 0 <= e < 1. The same choice gives
    ||UAx-Bx||^2 <= (1-sqrt(1-e^2)) (||Ax||^2 + ||Bx||^2)
by applying (1-s_i)^2/(1+s_i^2) to each direction. A scalar rescaling
attains equality in either version. No input inner product is needed.

All-input control matters. Two orthogonal maximally entangled bras
have squared lengths differing by at most 1/d on unit product inputs
of two d-level spaces. Their distance after any output phase is sqrt(2).
The examples below are synthetic checks of these mathematical results.
"""

import numpy as np


def adj(a):
    return a.conj().T


def op(a):
    return np.linalg.norm(a, 2)


def delta(a, b):
    return op(adj(a) @ a - adj(b) @ b)


def check_unitary(u):
    assert op(adj(u) @ u - np.eye(len(u))) < 1e-10


def polar_match(a, b):
    """Match the two output ranges first when ranks agree."""
    va = np.linalg.svd(a)[0]
    vb = np.linalg.svd(b)[0]
    k = max(np.linalg.matrix_rank(a), np.linalg.matrix_rank(b))
    block = np.eye(len(a), dtype=complex)
    if k:
        ab = adj(va[:, :k]) @ a @ adj(b) @ vb[:, :k]
        l, _, rh = np.linalg.svd(ab)
        block[:k, :k] = adj(rh) @ adj(l)
    u = vb @ block @ adj(va)
    check_unitary(u)
    positive = u @ a @ adj(b)
    assert op(positive - adj(positive)) < 1e-9
    assert np.linalg.eigvalsh(positive)[0] >= -1e-9
    return u


def polar_basis(a):
    """First k columns give an isometric polar factor for a tall m by k map."""
    k = a.shape[1]
    assert k <= len(a)
    v, _, wh = np.linalg.svd(a)
    return np.column_stack((v[:, :k] @ wh, v[:, k:]))


def active_match(a, b):
    stack = np.vstack((a, b))
    rank = np.linalg.matrix_rank(stack)
    assert rank <= len(a)
    basis = adj(np.linalg.svd(stack, full_matrices=False)[2][:rank])
    u = polar_basis(b @ basis) @ adj(polar_basis(a @ basis))
    check_unitary(u)
    return u


def relative_match(a, b):
    v, s, wh = np.linalg.svd(a)
    k = np.linalg.matrix_rank(a)
    if k == 0:
        assert op(b) == 0
        return np.eye(len(a)), np.array([])
    c = (b @ adj(wh[:k])) / s[:k]
    assert op(c @ adj(v[:, :k]) @ a - b) < 1e-9
    u = polar_basis(c) @ adj(v)
    check_unitary(u)
    return u, np.linalg.svd(c, compute_uv=False)


def floor_bound(gap, sigma):
    """Upper bound on the squared alignment error, avoiding cancellation."""
    return 2 * gap**2 / (sigma**2 + np.sqrt(max(0., sigma**4 - gap**2)))


def rotated_rows(m, theta):
    a = np.eye(m, m + 1)
    b = a.copy()
    b[-1, -2:] = (0., 1.) if theta == np.pi / 2 else (np.cos(theta), np.sin(theta))
    return a, b


def fixed_examples():
    print("Three outputs, four inputs, unit nonzero singular floor")
    print("angle       Gram gap   error^2     floor bound     2 gap")
    for theta in (1e-3, .1, .6, 1., np.pi / 2):
        a, b = rotated_rows(3, theta)
        gap = delta(a, b)
        err = op(polar_match(a, b) @ a - b)**2
        target = floor_bound(gap, 1.)
        assert abs(err - target) < 1e-9
        print("%8.5f  %10.7f  %10.7f    %10.7f   %10.7f" %
              (theta, gap, err, target, 2 * gap))
    a, b = rotated_rows(1, np.pi / 2)
    a, b = (np.vstack((x, np.zeros_like(x))) for x in (a, b))
    err = op(active_match(a, b) @ a - b)**2
    assert abs(err - delta(a, b)) < 1e-10
    print("Orthogonal rows with spare output, gap 1, achieved squared error %.6f" % err)
    assert abs(op(active_match(0 * a, b) @ (0 * a) - b)**2 - delta(0 * a, b)) < 1e-10
    for d in (2, 8, 32):
        a = np.eye(d).reshape(1, -1) / np.sqrt(d)
        b = np.roll(np.eye(d), 1, axis=1).reshape(1, -1) / np.sqrt(d)
        assert abs((a @ adj(b)).item()) < 1e-12
        assert abs(op(a - b)**2 - 2) < 1e-10
        assert abs(op(a.reshape(d, d))**2 - 1 / d) < 1e-12
        assert abs(op(b.reshape(d, d))**2 - 1 / d) < 1e-12
        print("Local d=%2d    product gap %.6f    all-input gap 1    error^2 2" %
              (d, 1 / d))


def randomized_examples():
    rng = np.random.default_rng(276)

    def unitary(d):
        z = rng.standard_normal((d, d)) + 1j * rng.standard_normal((d, d))
        return np.linalg.qr(z)[0]

    counts = np.zeros(4, int)
    for m, n in ((1, 3), (3, 8), (6, 4), (5, 5), (9, 12)):
        for k in range(1, min(m, n) + 1):
            for _ in range(4):
                left, right = unitary(m), unitary(n)
                a = (left[:, :k] * rng.uniform(1., 2., k)) @ right[:k]
                j = rng.integers(min(m, n) + 1)
                b = (unitary(m)[:, :j] * rng.uniform(.1, 2., j)) @ unitary(n)[:j]
                gap = delta(a, b)
                assert op(polar_match(a, b) @ a - b)**2 <= 2 * gap + 1e-10
                counts[0] += 1
                if np.linalg.matrix_rank(np.vstack((a, b))) <= m:
                    assert op(active_match(a, b) @ a - b)**2 <= gap + 1e-10
                    counts[1] += 1
                b = unitary(m) @ a @ (.99 * np.eye(n) + .01 * unitary(n))
                gap = delta(a, b)
                assert gap < .98**2
                err = op(polar_match(a, b) @ a - b)**2
                assert err <= floor_bound(gap, .98) + 1e-10
                counts[2] += 1
                e = .36
                scales = rng.uniform(np.sqrt(1 - e), np.sqrt(1 + e), k)
                scales[0] = np.sqrt(1 - e)
                b = (unitary(m)[:, :k] * scales) @ adj(left[:, :k]) @ a
                u, sv = relative_match(a, b)
                c = max(abs(1 - sv))
                assert abs(c - .2) < 1e-10
                d = u @ a - b
                aa, bb = adj(a) @ a, adj(b) @ b
                assert np.linalg.eigvalsh(c**2 * aa - adj(d) @ d)[0] > -1e-10
                sym = max(abs(1 - sv**2) / (1 + sv**2))
                factor = 1 - np.sqrt(1 - sym**2)
                assert np.linalg.eigvalsh(factor * (aa + bb) - adj(d) @ d)[0] > -1e-10
                counts[3] += 1
    print("Complex checks    general %d    active %d    floor %d    relative %d" %
          tuple(counts))


if __name__ == "__main__":
    fixed_examples()
    randomized_examples()
