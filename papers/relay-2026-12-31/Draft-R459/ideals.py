"""R459. Hidden qubit contacts from a Gram matrix of labelled Lie words.

Python 3.11, NumPy, SciPy. All systems here are synthetic. The data are
G(X,Y) = Re tr(rho X Y), with rho faithful and the bracket [X,Y]/(2i).
The only inputs to recover() are G and the number of visible coefficients.
The first words are the coefficients B_i, then all their pair brackets.
Call that list W. Append all pair brackets of W in lexicographic order.
Projection residuals test whether W suffices for these examples.

For a compact algebra of one-body qubit operators the nonabelian ideals
are copies of su(2), possibly embedded diagonally in multiple physical
qubits. Negative half the Killing form kills the centre and gives the
Euclidean Pauli coefficient metric on each such ideal. The symmetric
commutant of the adjoint action separates the ideals. Each recovered
matrix contains the dot products of all visible coupling vectors within
one ideal. Orientations, physical site names and multiplicities of locked
copies are outside that output. Scalar and commuting directions are
discarded. Access to the labelled Gram data is assumed.
"""

import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from scipy.optimize import linear_sum_assignment


def pairs(n):
    return np.triu_indices(n, 1)


def brackets(words):
    i, j = pairs(len(words))
    xy = words[i] @ words[j]
    return (xy - xy.conj().transpose(0, 2, 1)) / (2j)


def gram(B, rho, extended=True):
    """Only the data generator sees the Hilbert space and the state."""
    lam, V = np.linalg.eigh(rho)
    assert lam.min() > 0 and abs(lam.sum()-1) < 1e-12
    W = np.concatenate((B, brackets(B)))
    if extended:
        W = np.concatenate((W, brackets(W)))
    features = (W @ (V*np.sqrt(lam))).reshape(len(W), -1)
    G = (features.conj() @ features.T).real
    return (G + G.T)/2


def split(F):
    """Return orthonormal column frames for simple ideals in Killing units."""
    d = len(F)
    eye = np.eye(d)
    # F[k,i,j] is the kth coordinate of the bracket of basis i and j.
    adj = F.transpose(1, 0, 2)
    assert np.max(abs(adj + adj.transpose(0, 2, 1))) < 1e-7
    # Symmetric commutant in column-major vectorization.
    basis = []
    for i in range(d):
        for j in range(i, d):
            E = np.outer(eye[i], eye[j])
            basis.append((E + E.T) / (2 if i == j else np.sqrt(2)))
    sym = np.stack([M.ravel(order="F") for M in basis], axis=1)
    equations = np.vstack([np.kron(A.T, eye)-np.kron(eye, A) for A in adj])
    _, sing, Vh = np.linalg.svd(equations @ sym, full_matrices=False)
    null = sym @ Vh[sing < 1e-7].T
    count = null.shape[1]
    if d != 3*count or count == 0:
        raise ValueError("No resolved direct sum of qubit ideals")
    # A generic commuting symmetric operator is scalar on each ideal.
    # Draw several and retain the one with the largest separating gap.
    rng = np.random.default_rng(459)
    best, frames = -1, None
    for _ in range(12):
        T = (null @ rng.normal(size=count)).reshape(d, d, order="F")
        values, Q = np.linalg.eigh(T)
        gap = min(np.diff(values)[2::3], default=1.)
        if gap > best:
            best = gap
            frames = np.split(Q, count, axis=1)
    if best < 1e-5:
        raise ValueError("Unresolved ideal separation")
    for V in frames:
        assert np.max(abs((eye - V@V.T) @ adj @ V)) < 1e-7
    return frames


def recover(G, generators):
    """Reconstruct an abstract bracket, quotient its centre and split it."""
    m = generators*(generators+1)//2
    assert G.shape == (m*(m+1)//2,)*2
    lam, U = np.linalg.eigh(G[:m, :m])
    keep = lam > 1e-11*lam[-1]
    P = U[:, keep] / np.sqrt(lam[keep])
    # Columns of P represent a Gram-orthonormal frame as combinations of W.
    coords = P.T @ G[:m]
    residual = G[m:, m:] - coords[:, m:].T @ coords[:, m:]
    if np.max(abs(residual)) > 1e-8 * np.max(abs(G)):
        raise ValueError("Enlarge the word list or resolve the discarded modes")
    d = P.shape[1]
    C = np.zeros((d, m, m))
    i, j = pairs(m)
    C[:, i, j], C[:, j, i] = coords[:, m:], -coords[:, m:]
    F = P.T @ C @ P
    # For [v.sigma,w.sigma]/(2i), ad_v w = v cross w, giving
    # -tr(ad_v ad_w)/2 = v dot w. No state-dependent metric remains.
    K = -0.5*np.einsum("aib,bja->ij", F, F)
    lam, U = np.linalg.eigh((K+K.T)/2)
    keep = lam > 1e-8*lam[-1]
    assert lam.min() >= -1e-8*lam[-1]
    lift = U[:, keep] / np.sqrt(lam[keep])
    project = lift.T @ K
    Fq = np.einsum("ak,kij->aij", project, lift.T @ F @ lift)
    X = project @ coords[:, :generators]
    matrices = [(V.T @ X).T @ (V.T @ X) for V in split(Fq)]
    return d, d-len(Fq), matrices


# Synthetic contact model. Visible qubits A, B, C each supply X, Y, Z rows.
# A Hamiltonian with precisely these rows is sum_i P_i(visible) tensor B_i.
I = np.eye(2, dtype=complex)
PAULI = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
ROT = np.diag(np.exp(1j*np.array([-.37, .37])))


def coefficients(h, vectors):
    count = len(vectors)
    B = h[:, None, None]*np.eye(2**count, dtype=complex)
    for s, v in enumerate(vectors):
        xyz = ROT @ PAULI @ ROT.conj().T if count == 3 and s == 1 else PAULI
        lifted = np.kron(np.kron(np.eye(2**s), xyz), np.eye(2**(count-s-1)))
        B += np.einsum("ij,jab->iab", v, lifted)
    return B


def faithful(rng, dim):
    A = rng.normal(size=(dim, dim)) + 1j*rng.normal(size=(dim, dim))
    rho = A @ A.conj().T + dim*np.eye(dim)
    return rho / np.trace(rho)


def validate(label, G, truth):
    # Physical coefficient vectors enter only here, after reconstruction.
    d, centre, matrices = recover(G, 9)
    expected = [v@v.T for v in truth]
    assert len(matrices) == len(expected) and centre == 1
    error = np.array([[np.max(abs(M-E)) for M in matrices] for E in expected])
    rows, cols = linear_sum_assignment(error)
    worst = error[rows, cols].max()
    assert worst < 1e-7
    print(f"{label}  Lie dimension {d}  centre {centre}  ideals {len(matrices)}")
    # Canonical display by visible support and total strength, without names
    # for hidden sites. A positive block trace detects an incident edge.
    strengths = [np.diag(M).reshape(3, 3).sum(axis=1) for M in matrices]
    for a in sorted(strengths, key=lambda x: (tuple(x < 1e-9), x.sum())):
        support = "".join(name for name, y in zip("ABC", a) if y > 1e-9)
        print(f"  {support}  squared strengths A B C", *(f"{abs(y):.6f}" for y in a))
    print("  All coupling Gram entries agree up to permutation within 1e-7.")
    return matrices


def power_rank(axis, rho, order):
    # Extra data, outside the Lie Gram contraction. A unit ideal direction
    # lifted inside the derived algebra of k locked qubits has eigenvalues
    # -k,-k+2,...,k. A faithful state weights each level positively. Hence
    # the Hankel matrix of powers 0,...,order has rank min(order+1,k+1).
    powers = np.stack([np.linalg.matrix_power(axis, j) for j in range(order+1)])
    hankel = np.einsum("ij,ajk,bki->ab", rho, powers, powers).real
    return np.linalg.matrix_rank(hankel, tol=1e-10)


def main():
    rng = np.random.default_rng(459)
    h = .3*rng.normal(size=9)
    v, perturb, w = rng.normal(size=(3, 9, 3)) / 2
    v[6:] = perturb[6:] = 0
    w[:3] = 0
    split_vectors = [v, v+perturb, w]
    B = coefficients(h, split_vectors)
    rho = faithful(rng, 8)
    validate("Separate sites", gram(B, rho), split_vectors)
    validate("Same couplings, second state", gram(B, faithful(rng, 8)), split_vectors)

    # Locked pair with collective axes sigma + ROT sigma ROT*. In the
    # rotated singlet/triplet basis give the singlet mass 5/8 and each
    # triplet vector mass 1/8. The collective axes have zero means and
    # second moments delta_ij, exactly as for one maximally mixed qubit.
    # Every nested Lie word stays linear in collective axes and identity.
    singlet = np.kron(I, ROT) @ (np.array([0, 1, -1, 0])/np.sqrt(2))
    pair = np.eye(4)/8 + np.outer(singlet, singlet.conj())/2
    last = faithful(rng, 2)
    locked = gram(coefficients(h, [v, v, w]), np.kron(pair, last))
    single = gram(coefficients(h, [v, w]), np.kron(I/2, last))
    assert np.max(abs(locked-single)) < 1e-10
    validate("Locked pair plus third site", locked, [v, w])
    print("  Locked and single-copy Lie-word data agree within 1e-10.")
    Z = PAULI[2]
    collective = np.kron(Z, I) + np.kron(I, ROT@Z@ROT.conj().T)
    fourth = np.trace(pair @ np.linalg.matrix_power(collective, 4)).real
    assert abs(fourth-4) < 1e-12
    print("  Outside the data contract, fourth moments of a collective axis differ, 4 vs 1.")
    assert power_rank(collective, pair, 2) == 3 and power_rank(Z, I/2, 2) == 2
    print("  Adding the squared axis raises the power Gram rank to 3 vs 2.")

    print("\nApproach to locking, fixed faithful state, Gram on W")
    print(" epsilon   tenth eigenvalue / largest   rank at relative 1e-11")
    for eps in (1., .1, .01, .001, .0001, .00001, .000001, 0.):
        B = coefficients(h, [v, v+eps*perturb, w])
        spectrum = np.linalg.eigvalsh(gram(B, rho, extended=False))[::-1]
        ratios = spectrum/spectrum[0]
        rank = np.count_nonzero(ratios > 1e-11)
        ratio = f"{ratios[9]:.2e}" if ratios[9] > 1e-12 else "<1e-12"
        print(f"{eps:8.1e} {ratio:>25s} {rank:20d}")
        if eps == 0:
            assert rank == 7
    print("The numerical cutoff can merge distinct sites before exact locking.")


if __name__ == "__main__":
    main()
