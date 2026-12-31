"""R459. Hidden drift from moving an identity outcome by one slot.

Python 3.11, NumPy and the sibling gram.py. Synthetic exact record densities.
Use the same pulse exp(-itH) in every slot, with no hidden reset. A record
with label II is a real interaction. The coefficient frame B is supplied.
The estimator uses record matrix elements, pulse durations and this frame.
It receives neither the hidden state nor the hidden drift.

With z=-it, K_II=I+z H_E+O(t^2), K_p=z B_p+O(t^2). Chronological words
(p,II) and (II,p) give a difference K_II K_p - K_p K_II. Dividing by z^2
leaves [H_E,B_p]+O(t). Padding both on the left by two more K_II factors
allows overlaps with a complete four-slot basis. Coherent off-diagonals
of the record are essential. This is a short-time identifiability check.
It makes no statistical precision claim.
"""

import sys
sys.dont_write_bytecode = True
from itertools import product
from gram import (np, adj, basis, close, d, evolution, labels, literal,
                  model, one, operators, P, products, readout)


ID = "II"
PROBES = ("XI", "ZI", "IX", "IZ")


def design(B, probes):
    """Linear map from 15 real traceless drift coefficients to commutators."""
    columns = []
    for Q in basis[1:]:
        comm = np.stack([Q @ B[p] - B[p] @ Q for p in probes])
        columns.append(np.einsum("aij,pij->ap", basis.conj(), comm).ravel()/d)
    A = np.stack(columns, axis=1)
    return np.vstack((A.real, A.imag))


def real_vector(C):
    return np.concatenate((C.real.ravel(), C.imag.ravel()))


def plan(B):
    # Products of the four specified axes span all hidden Pauli products.
    # The chronological pair X then Y produces YX, including its phase.
    local = [[(), (x,), (y,), (x,y)] for x, y in (PROBES[:2], PROBES[2:])]
    words = [a+b for a, b in product(*local)]
    monomials = products(words, B)
    scales = np.einsum("aij,aij->a", basis.conj(), monomials)/d
    assert min(abs(scales)) > .05
    close(monomials, scales[:, None, None]*basis)
    paths = [w + (ID,)*(4-len(w)) for w in words]
    # Each first path already appears among the 16 reference records.
    indices = [paths.index((p, ID, ID, ID)) for p in PROBES]
    paths += [(ID, p, ID, ID) for p in PROBES]
    assert len(set(paths)) == 20
    return paths, np.array(list(map(len, words))), scales, indices


def coefficients(R, t, layout):
    """Project commutators onto the measured basis via its weighted Gram."""
    paths, lengths, scales, indices = layout
    z = -1j*t
    T = np.zeros((len(paths), len(paths)), complex)
    T[:16, :16] = np.diag(1/(scales*z**lengths))
    for j, start in enumerate(indices, 16):
        T[start, j], T[j, j] = 1/z**2, -1/z**2
    # R[v,w] = tr(K_v rho K_w^dagger). G[w,v] uses that same entry.
    G = adj(T) @ R.T @ T
    ref = G[:16, :16]
    assert np.linalg.eigvalsh(ref).min() > 1e-5
    return np.linalg.solve(ref, G[:16, 16:])


def estimate(A, C):
    c, _, rank, _ = np.linalg.lstsq(A, real_vector(C), rcond=None)
    assert rank == 15
    return np.einsum("a,aij->ij", c, basis[1:])


def experiment(H, rho, B):
    layout = plan(B)
    A = design(B, PROBES)
    assert np.linalg.matrix_rank(A) == 15
    # Everything below involving truth is a check outside the estimator.
    drift = np.einsum("iaib->ab", H.reshape(d, d, d, d))/d
    truth = drift - np.trace(drift)*one/d
    direct = np.stack([drift @ B[p] - B[p] @ drift for p in PROBES])
    assert np.linalg.norm(drift @ rho - rho @ drift) > .01
    rng = np.random.default_rng(459)
    V, _ = np.linalg.qr(rng.normal(size=(d,d)) + 1j*rng.normal(size=(d,d)))
    W = np.kron(one, V)
    # Rotate all hidden operators and change the state. The physical hidden
    # basis and the density entering the weighted inner product can differ.
    other = V @ (.6*rho + .4*one/d) @ adj(V)
    rotated = W @ H @ adj(W)

    print("Two hidden qubits, 20 four-slot records, commutator map rank 15.")
    print("Frobenius errors, summed in quadrature over the four commutators")
    print("      t       raw two-slot    Gram coordinates      drift      refined drift")
    errors = []
    for t in (.08, .04, .02, .01, .005, .0025):
        K = operators(evolution(H, t))
        raw = np.stack([(K[ID] @ K[p] - K[p] @ K[ID])/(-1j*t)**2 for p in PROBES])
        C = coefficients(readout(layout[0], K, rho), t, layout)
        half = operators(evolution(H, t/2))
        C2 = coefficients(readout(layout[0], half, rho), t/2, layout)
        alternative = operators(evolution(rotated, t))
        Calt = coefficients(readout(layout[0], alternative, other), t, layout)
        close(Calt, C, tol=1e-8)
        predicted = np.einsum("ap,aij->pij", C, basis)
        errors.append((np.linalg.norm(raw - direct),
                       np.linalg.norm(predicted - direct),
                       np.linalg.norm(estimate(A, C) - truth),
                       np.linalg.norm(estimate(A, 2*C2-C) - truth)))
        print(f"{t:8.4f}    {errors[-1][0]:13.6e}    {errors[-1][1]:13.6e}"
              f"    {errors[-1][2]:10.4e}    {errors[-1][3]:10.4e}")
    first, last = map(np.array, (errors[0], errors[-1]))
    assert np.all(last[:3] < first[:3]/20) and last[3] < first[3]/500
    print("Changing the faithful state and rotating the hidden frame gives"
          " the same coefficients within 1e-8.")
    # Every equal-length record loses the same scalar Hamiltonian phase.
    K = operators(evolution(H, .19))
    shifted = operators(evolution(H + .71*np.eye(d*d), .19))
    close(readout(layout[0], K, rho), readout(layout[0], shifted, rho))
    print("A scalar shift of 0.71 leaves the four-slot record unchanged.")


def ambiguity(rho):
    # Couple only the first hidden qubit. A drift on the second can commute
    # with the entire Hamiltonian, even if it does not commute with rho.
    B = {"XI": .7*P["XI"], "ZI": .54*P["YI"]}
    D = .83*P["IX"]
    H = np.kron(one, .39*P["ZI"]) + sum(np.kron(P[p], b) for p, b in B.items())
    extra = np.kron(one, D)
    close(H @ extra, extra @ H)
    assert np.linalg.norm(rho @ D - D @ rho) > .01
    assert np.linalg.matrix_rank(design(B, tuple(B))) == 12
    t = .47
    K = operators(evolution(H, t))
    K2 = operators(evolution(H+extra, t))
    for p in labels:
        close(K2[p], evolution(D, t) @ K[p])
    # A common left unitary exp(-i L t D) cancels from all length-L overlaps.
    close(literal(evolution(H, t), rho, 2), literal(evolution(H+extra, t), rho, 2))
    print("First hidden qubit only, rank 12. An extra drift on the second"
          " gives identical two-slot records.")
    # Commuting with B alone only guarantees agreement of the leading test.
    coupled = H + np.kron(one, .53*P["ZZ"])
    for b in B.values():
        close(D @ b, b @ D)
    gap = np.linalg.norm(literal(evolution(coupled, t), rho, 2)
                         - literal(evolution(coupled+extra, t), rho, 2))
    assert gap > 1e-5
    print(f"With a hidden ZZ interaction the leading commutators still agree."
          f" Two-slot record gap {gap:.7f}.")


if __name__ == "__main__":
    H, rho, B = model()
    experiment(H, rho, B)
    ambiguity(rho)
