"""R427. Synthetic reconstruction from a normalized three-letter table.

Run with Python 3.11 and NumPy. The recovery functions never receive the
letters as matrices, the number of sites or the allowed supports.
"""

import os

for variable in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
                 "BLIS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[variable] = "1"

from collections import Counter
from itertools import permutations, product
from math import isqrt, prod

import numpy as np


TOL = 1e-7


def check_zero(matrix):
    assert np.linalg.norm(matrix) < TOL


def jacobi_gram(f):
    """Real coefficients of the commutator divided by i. Two brackets
    introduce an overall minus sign that cancels in the Gram matrix.
    Sum the first-input Gram over one output coordinate at a time.
    """
    n = len(f)
    gram = np.zeros((n, n))
    for output in range(n):
        # a[x,y,z] = sum_e f[output,x,e] f[e,y,z].
        a = (f[output] @ f.reshape(n, n*n)).reshape(n, n, n)
        jac = a + a.transpose(2, 0, 1) + a.transpose(1, 2, 0)
        flat = jac.reshape(n, n*n)
        gram += flat @ flat.T
    return gram


def ad(f, basis):
    """Adjoint actions for the supplied orthonormal column vectors."""
    return np.einsum("bi,abc->iac", basis, f, optimize=True)


def separate_ideals(f, kernel):
    # The first coordinate is the supplied identity. Remove it from the
    # computed kernel before solving for the commutant of the adjoint action.
    check_zero(kernel[0] @ kernel.T - np.eye(len(f))[0])
    q, _ = np.linalg.qr(kernel[0, :, None], mode="complete")
    traceless = kernel @ q[:, 1:]
    check_zero(traceless[0])
    action = ad(f, traceless)
    reduced = traceless.T @ action @ traceless
    check_zero(action @ traceless - traceless @ reduced)
    k = traceless.shape[1]
    gram = np.zeros((k*k, k*k))
    for a in reduced:
        # Row-major vectorization of L -> a L - L a.
        test = np.kron(a, np.eye(k)) - np.kron(np.eye(k), a.T)
        gram += test.T @ test
    values, axes = np.linalg.eigh(gram)
    assert values.min() > -TOL
    commutant = axes[:, values < TOL].T.reshape(-1, k, k)
    # Under the promise each commuting map acts as a scalar on each ideal.
    # Refine the common eigenspaces using every map, avoiding random weights.
    parts = [np.eye(k)]
    for a in commutant:
        check_zero(a - a.T)
        check_zero(a @ reduced - reduced @ a)
        refined = []
        for span in parts:
            vals, vecs = np.linalg.eigh(span.T @ ((a + a.T)/2) @ span)
            cuts = np.flatnonzero(np.diff(vals) > TOL) + 1
            refined.extend(span @ block for block in np.split(vecs, cuts, axis=1))
        parts = refined
    assert len(parts) == len(commutant)
    for span in parts:
        check_zero(reduced @ span - span @ (span.T @ reduced @ span))
        for a in commutant:
            scalar = np.trace(span.T @ a @ span) / span.shape[1]
            check_zero(a @ span - scalar * span)
    return [traceless @ span for span in parts]


def supports(f, ideals):
    n = len(f)
    dimensions = []
    casimirs = []
    spaces = {(): np.eye(n)}
    for i, ideal in enumerate(ideals):
        d = isqrt(ideal.shape[1] + 1)
        assert d >= 2 and d*d == ideal.shape[1] + 1
        dimensions.append(d)
        # The identity contributes zero to the Casimir.
        stack = ad(f, ideal).reshape(-1, n)
        c = stack.T @ stack / (2*d*d)
        check_zero(c @ c - c)
        for prev in casimirs:
            check_zero(c @ prev - prev @ c)
        casimirs.append(c)
        refined = {}
        for support, span in spaces.items():
            values, axes = np.linalg.eigh(span.T @ c @ span)
            for bit in (0, 1):
                selected = np.abs(values - bit) < TOL
                if np.any(selected):
                    vectors = span @ axes[:, selected]
                    check_zero(c @ vectors - bit * vectors)
                    refined[support + ((i,) if bit else ())] = vectors
        spaces = refined
    assert sum(span.shape[1] for span in spaces.values()) == n
    for support, span in spaces.items():
        assert span.shape[1] == prod(dimensions[i]**2 - 1 for i in support)
        for i, c in enumerate(casimirs):
            check_zero(c @ span - int(i in support) * span)
        for i in support:
            assert tuple(j for j in support if j != i) in spaces
    for i, ideal in enumerate(ideals):
        single = spaces[i,]
        check_zero(single @ single.T - ideal @ ideal.T)
    maximal = [s for s in spaces if not any(set(s) < set(t) for t in spaces)]
    return dimensions, spaces, maximal


def recover(triples):
    """Input is tau(E_a E_b E_c) for a Hermitian orthonormal basis, E_0=I."""
    n = len(triples)
    check_zero(triples[:, 0, :] - np.eye(n))
    bracket = triples - triples.swapaxes(1, 2)
    check_zero(bracket.real)
    f = bracket.imag
    gram = jacobi_gram(f)
    vals, axes = np.linalg.eigh(gram)
    assert vals.min() > -TOL
    kernel = axes[:, vals < TOL]
    ideals = separate_ideals(f, kernel)
    dims, spaces, maximal = supports(f, ideals)
    return kernel.shape[1], vals[vals >= TOL], dims, spaces, maximal


# Synthetic data and independent scoring below. These routines know the
# presentation of each test case. Only the three-letter table enters recover.

I, X, Y, Z = np.array([[[1, 0], [0, 1]], [[0, 1], [1, 0]],
                       [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)


def table(letters):
    n, d, _ = letters.shape
    pairs = letters[:, None] @ letters[None, :]
    return (letters.reshape(n, -1).conj() @ pairs.reshape(n*n, -1).T / d).reshape(n, n, n)


def scrambled(sites, edges, rng):
    matrices = []
    labels = []
    for word in product(range(4), repeat=sites):
        support = tuple(i for i, p in enumerate(word) if p)
        if not any(set(support) <= set(edge) for edge in edges):
            continue
        op = np.ones((1, 1))
        for p in word:
            op = np.kron(op, (I, X, Y, Z)[p])
        labels.append(support)
        matrices.append(op)
    n = len(labels)
    assert labels[0] == ()
    d = 2**sites
    unitary, _ = np.linalg.qr(rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d)))
    rot = np.eye(n)
    rot[1:, 1:], _ = np.linalg.qr(rng.normal(size=(n-1, n-1)))
    mixed = np.einsum("ab,bij->aij", rot, matrices, optimize=True)
    letters = unitary @ mixed @ unitary.conj().T
    check_zero(letters[0] - np.eye(d))
    check_zero(letters - letters.conj().transpose(0, 2, 1))
    truth = {}
    for s in sorted(set(labels)):
        span = rot[:, [i for i, label in enumerate(labels) if label == s]]
        truth[s] = span @ span.T
    return table(letters), truth


def graph(name, sites, edges, rng):
    triples, truth = scrambled(sites, edges, rng)
    nullity, positive, dims, spaces, maximal = recover(triples)
    assert nullity == 1 + 3*sites and dims == [2]*sites
    assert len(spaces) == len(truth)
    # Check every recovered subspace in the dense input coordinates.
    match = False
    for perm in permutations(range(sites)):
        def relabel(s):
            return tuple(sorted(perm[i] for i in s))

        if sorted(map(relabel, maximal)) != sorted(edges):
            continue
        if all(np.linalg.norm(span @ span.T - truth[relabel(s)]) < TOL
               for s, span in spaces.items()):
            match = True
            break
    assert match
    degrees = sorted(sum(i in e for e in maximal) for i in range(sites))
    assert degrees == sorted(sum(i in e for e in edges) for i in range(sites))
    # For these pair trees each edge has nine directions and each neighboring
    # edge contributes 576 to the squared ordered-pair singular value.
    expected = sorted(576 * sum(e != t and bool(set(e) & set(t)) for t in edges)
                      for e in edges for _ in range(9))
    check_zero(positive - expected)
    counts = Counter(np.rint(positive).astype(int))
    spectral = ", ".join("%d x %d" % (v, counts[v]) for v in sorted(counts))
    print("%s   span %d   kernel %d   simple ideals %d   degrees %s" %
          (name, len(triples), nullity, len(dims), degrees))
    print("  squared singular values above zero  %s   gap %.8f" %
          (spectral, np.sqrt(positive.min())))
    print("  all %d support projectors matched after relabeling" % len(spaces))


def twist():
    left = [np.kron(p, I) for p in (X, Y, Z)]
    right = [np.kron(I, p) for p in (X, Y, Z)]
    unitary = (np.eye(4) + 1j*np.kron(Z, Z)) / np.sqrt(2)
    original = np.array([np.eye(4)] + left + right)
    twisted = np.array([np.eye(4)] + left + [unitary @ p @ unitary.conj().T for p in right])
    # Identity padding covers every shorter word as well.
    check_zero(table(original) - table(twisted))
    fourth = []
    for letters in (original, twisted):
        nullity, positive, dims, _, maximal = recover(table(letters))
        assert nullity == 7 and not len(positive) and dims == [2, 2]
        assert sorted(maximal) == [(0,), (1,)]
        pair = letters[1] @ letters[4]
        fourth.append(np.trace(pair @ pair) / 4)
    check_zero(np.array(fourth) - [1, -1])
    comm = twisted[1] @ twisted[4] - twisted[4] @ twisted[1]
    check_zero(twisted.reshape(7, -1).conj() @ comm.ravel())
    assert abs(np.linalg.norm(comm)/2 - 2) < TOL
    print("Two qubits   all 343 padded triples agree   fourth returns +1 and -1")
    print("  both apparent kernels have dimension 7   hidden bracket residual norm 2")


if __name__ == "__main__":
    print("Synthetic Hermitian menus   fixed identity, dense scramble and common unitary")
    rng = np.random.default_rng(427)
    graph("Path 3", 3, [(0, 1), (1, 2)], rng)
    graph("Path 4", 4, [(0, 1), (1, 2), (2, 3)], rng)
    graph("Star 4", 4, [(0, 1), (0, 2), (0, 3)], rng)
    twist()
    print("Numerical checks passed   tolerance 1e-7   ordered input pairs")
