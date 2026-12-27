"""R277. What one length can fix, and clocks that it can miss.

Each letter i applies a fixed d by d unitary A_i to a unit vector a.
Words are written in time order. The observed data are the complex
Gram matrices of the output vectors. No letter is assumed to do nothing.
The gauge is B_i = z V A_i V*, b = V a, for one unitary V and one
unit scalar z. This gauge preserves every equal-length Gram.

Assume d is fixed and d independent words at length ell form a square
output frame X. Write A = A_0 and P[j,i] = A^(-j) (A* A_i) A^j.
Let C_s be the common matrix commutant of P[j,i] for 0 <= j < s.
We have C_0 = M_d and C_(s+1) = C_1 intersect A* C_s A. The first
plateau persists, so C_(d^2-1) is the limiting commutant C.

THEOREM. Under the frame assumption, all equal-length data identify
the model up to gauge exactly when C consists of scalars.

Positive direction. If C_s is scalar it suffices to use ONE length
ell+s+1. For each frame word append 0^(s+1), or append 0^j i 0^(s-j)
for j from 0 through s and i nonzero. Only d (1+(s+1)(r-1)) histories
are used for r letters. The reference block of their Gram is X* X.
Its cross blocks are X* P[j,i] X since a shared suffix cancels. Thus
X can be chosen as the positive square root of that reference block
in some unitary coordinates, and all these P are known there.
The equations P[j,i] A = A P[j+1,i] determine A up to phase since
any other unitary solution times A* is in C_s. Now A_i = A P[0,i]
and any frame word inverted recovers a, with the frame's common phase
chosen accordingly. No physical inverse operation is needed.

If C_s is scalar a full frame actually occurs by ell <= s(d-1).
Let K_n be the span at time n rotated back by A^(-n). Then K_(n+1)
is spanned by P[n,i] K_n and contains K_n. A plateau of s successive
steps makes K_n reducing for those unitaries. Its projector is in
A^(-n) C_s A^n, forcing K_n to be full. Start with dimension one.

Negative direction. For nonscalar C choose a nonscalar unitary Q in it
by exponentiating a nonscalar Hermitian member. Set B_i = Q A_i, b = a.
All P[j,i] are unchanged by induction from P[j+1,i] = A* P[j,i] A.
Hence B_w = T_n A_w for EVERY word of length n, T_n = (Q A)^n A^(-n).
This follows by writing A_w = A^n P[n-1,last] ... P[0,first].
All equal-length Grams agree even with arbitrary common input probes.
A gauge would imply T_n = z^n V on the full layers ell and ell+1.
But T_ell* T_(ell+1) = A^ell Q A^(-ell) is nonscalar.

Sharp lag obstruction. In dimension p use the cyclic shift S and the
diagonal Z with entries exp(2 pi i j/p). Take A_0 = S, A_1 = S Z,
Q = exp(pi i (p-1)/p) Z, and strictly positive initial entries.
The two letters generate the entire matrix algebra, since Z separates
sites and S cycles them. At p-1 steps the span is full by the Fourier
matrix. The diagonal translates of Q multiply to I over one cycle,
so T_(n+p) = T_n. Entire p-step words agree as matrices. All Gram
entries comparing lengths congruent modulo p agree. But the one-step
return modulus for the reference is strictly smaller in model B by
the strict triangle inequality. For p=2 this gives Q=iZ and even a
known two-step return does not resolve the ambiguity. The same failure
holds for complete instruments with Kraus letters A_i/sqrt(r) and
B_i/sqrt(r), since each word acquires the same known length factor.

Repair. Given a full frame X, equal-length blocks X* X and X* P[0,i] X,
measure just the cross blocks X* A^k X for two coprime positive lags.
They give A^k in common coordinates. Bezout's identity fixes A and
therefore all letters, even with a nonscalar C. Independent unknown
block phases leave only the gauge. For two candidate unitaries, errors
e_k in the recovered powers give an operator error at most sum |u_k| e_k
for Bezout coefficients u_k, by telescoping including negative powers.
Any common divisor p > 1 admits the cycle obstruction above.

Stability for one length. Suppose the reference and each cross block
differ by at most epsilon in operator norm between two physical models.
Put eta = epsilon / sigma_min(X)^2 < 1. For the second frame Y write
Y X^(-1) = V S with S positive. Rotate the second model by V*.
Then ||S^2-I|| <= eta, ||S-I|| <= f = 1-sqrt(1-eta). The cross blocks
give ||P - S P' S|| <= eta. Thus ||P - P'|| <= b0 = eta+(1+sqrt(1+eta)) f.
For Q = B_0 A* the shifted relations yield ||[Q,P[j,i]]|| <= 2 b0
for j < s. Let gamma be the minimum root mean squared Frobenius norm
of these commutators on traceless matrices of unit Frobenius norm,
omitting the zero letter. Gamma is positive exactly for scalar C_s.
Then ||Q-tr(Q) I/d||_F <= 2 sqrt(d) b0 / gamma. Rounding the scalar to
a unit phase z increases this bound by at most sqrt(2) in Frobenius
norm, by summing squared distances of the eigenvalues of Q.
Therefore max_i ||B_i-z A_i|| <= e = b0 (1+2 sqrt(2d)/gamma) and
||b-z^(-ell) a|| <= f+ell e in the rotated coordinates, by one frame
word. The bounds require calibrated complex amplitudes.

Scope. Full-layer identifiability is asserted at fixed dimension.
With no dimension control A_i tensor a common p-cycle, starting with
an extra basis register at zero, gives the same equal-length Gram and
an extra clock. No necessity claim is made for deficient layers.
"""

from itertools import product

import numpy as np


def adj(x):
    return x.conj().T


def op(x):
    return np.linalg.norm(x, 2)


def word(alphabet, w):
    out = np.eye(len(alphabet[0]), dtype=complex)
    for i in w:
        out = alphabet[i] @ out
    return out


def frame(alphabet, a, words):
    return np.column_stack([word(alphabet, w) @ a for w in words])


def one_length(alphabet, a, prefixes, s):
    """Only form the measured columns at the specified single length."""
    tails = [(0,) * (s + 1)]
    tails.extend((0,) * j + (i,) + (0,) * (s - j)
                 for j in range(s + 1) for i in range(1, len(alphabet)))
    x = [frame(alphabet, a, [w + tail for w in prefixes]) for tail in tails]
    return [adj(x[0]) @ block for block in x]


def recover(blocks, letters, s):
    """Recover relative matrices and solve for a unitary reference up to phase."""
    eig, u = np.linalg.eigh(blocks[0])
    assert eig[0] > 1e-10
    x = (u * np.sqrt(eig)) @ adj(u)
    xi = np.linalg.inv(x)
    p = [xi @ block @ xi for block in blocks[1:]]
    r, d = letters - 1, len(x)
    eye = np.eye(d)
    shifts, comm = [], []
    for j in range(s * r):
        shifts.append(np.kron(p[j], eye) - np.kron(eye, p[j + r].T))
        comm.append(np.kron(p[j], eye) - np.kron(eye, p[j].T))
    sing = np.linalg.svd(np.vstack(comm), compute_uv=False)
    gamma = sing[-2] / np.sqrt(len(comm))
    _, _, vh = np.linalg.svd(np.vstack(shifts), full_matrices=False)
    left, _, right = np.linalg.svd(vh[-1].conj().reshape(d, d))
    return x, left @ right, p, gamma


def cycle(p):
    shift = np.roll(np.eye(p), 1, axis=0)
    z = np.diag(np.exp(2j * np.pi * np.arange(p) / p))
    q = np.exp(1j * np.pi * (p - 1) / p) * z
    a = np.arange(1., p + 1.)
    a /= np.linalg.norm(a)
    alphabet = [shift, shift @ z]
    other = [q @ m for m in alphabet]
    outputs = [[], []]
    for n in range(p + 3):
        wa = [word(alphabet, w) for w in product(range(2), repeat=n)]
        wb = [word(other, w) for w in product(range(2), repeat=n)]
        if n == p:
            assert max(op(x - y) for x, y in zip(wa, wb)) < 1e-11
        for family, group in zip(outputs, (wa, wb)):
            family.append(np.column_stack([x @ a for x in group]))
    assert np.linalg.matrix_rank(outputs[0][p - 1]) == p
    for residue in range(p):
        a1, a2 = [np.hstack(family[residue::p]) for family in outputs]
        assert np.max(np.abs(adj(a1) @ a1 - adj(a2) @ a2)) < 1e-11
    ret = [abs(np.vdot(a, item[0] @ a)) for item in (alphabet, other)]
    assert ret[0] > ret[1] + 1e-4
    prefixes = [(1,) * k + (0,) * (p - 1 - k) for k in range(p)]
    x = frame(alphabet, a, prefixes)
    xi = np.linalg.inv(x)
    powers = [adj(xi) @ (adj(x) @ np.linalg.matrix_power(shift, k) @ x) @ xi
              for k in (p, p + 1)]
    assert op(adj(powers[0]) @ powers[1] - shift) < 1e-10
    print("p=%d    all p-step words agree    return moduli %.7f  %.7f" %
          (p, ret[0], ret[1]))


def positive():
    h = np.array([[1., 1.], [1., -1.]]) / np.sqrt(2)
    z = np.diag([1., -1.])
    alphabet = [h, h @ z]
    a = np.array([np.sqrt(3.), 1.]) / 2
    prefixes = [(0,), (1,)]
    s = 2
    blocks = one_length(alphabet, a, prefixes, s)
    x, ref, p, gamma = recover(blocks, 2, s)
    assert abs(gamma - np.sqrt(2)) < 1e-10
    # Compare directly with the hidden physical coordinates after reconstruction.
    v = frame(alphabet, a, prefixes) @ np.linalg.inv(x)
    phase = np.trace(adj(h) @ v @ ref @ adj(v)) / 2
    assert abs(abs(phase) - 1) < 1e-11
    for rebuilt, original in zip((ref, ref @ p[0]), alphabet):
        assert op(v @ rebuilt @ adj(v) - phase * original) < 1e-10
    print("Length 4 only, eight histories, commutator gap %.7f" % gamma)
    print("perturbation      block error     aligned error    certified bound")
    for t in (1e-6, 1e-5, 1e-4, 1e-3):
        rot = np.array([[np.cos(t), np.sin(t)], [-np.sin(t), np.cos(t)]])
        other = [np.exp(.2j) * z @ rot @ m @ z for m in alphabet]
        b = z @ a
        perturbed = one_length(other, b, prefixes, s)
        eps = max(op(x1 - x2) for x1, x2 in zip(blocks, perturbed))
        eta = eps / np.linalg.eigvalsh(blocks[0])[0]
        assert eta < 1
        f = 1 - np.sqrt(1 - eta)
        e = (eta + (1 + np.sqrt(1 + eta)) * f) * (1 + 4 / gamma)
        relation = frame(other, b, prefixes) @ np.linalg.inv(frame(alphabet, a, prefixes))
        l, _, r = np.linalg.svd(relation)
        w = l @ r
        rotated = [adj(w) @ m @ w for m in other]
        scale = np.trace(rotated[0] @ adj(h))
        phase = scale / abs(scale)
        err = max(op(m - phase * n) for m, n in zip(rotated, alphabet))
        assert err <= e + 1e-10
        assert np.linalg.norm(adj(w) @ b - a / phase) <= f + e + 1e-10
        print("%12.1e     %12.4e    %12.4e       %12.4e" % (t, eps, err, e))


if __name__ == "__main__":
    for size in (2, 3, 5):
        cycle(size)
    positive()
