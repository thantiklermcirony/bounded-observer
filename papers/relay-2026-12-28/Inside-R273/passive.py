"""R273. A single passive endpoint tap per tick, plus passive probe readout.

Propagate every input Fock column, with the bin occupations prepared explicitly.
Mode order is R1,A1,...,RT,AT,system, with increasing creation order and bit
zero for R1. The row with d occupied and e vacant in every bin is D. The
readout mixes d_s and e_t and counts the two patterns with all spectators
unchanged. Bin indices in the code start at zero, before the first free step.
"""

import os
if __name__ == "__main__":
    for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"):
        os.environ[name] = "1"

from itertools import combinations, product
from math import sqrt
import numpy as np


def adj(matrix):
    return matrix.conj().T


def check(x, y, tol=2e-11):
    assert np.max(np.abs(x-y)) < tol


def lift(W):
    """System Fock matrix from occupied-output by occupied-input minors."""
    n = len(W)
    occ = [[j for j in range(n) if i >> j & 1] for i in range(1 << n)]
    U = np.zeros((1 << n, 1 << n), dtype=np.result_type(W, float))
    for i, x in enumerate(occ):
        for j, y in enumerate(occ):
            if len(x) == len(y):
                U[i, j] = np.linalg.det(W[np.ix_(x, y)]) if x else 1.
    check(adj(U) @ U, np.eye(len(U)))
    return U


def annihilator(n, j):
    op = np.zeros((1 << n, 1 << n))
    bit = 1 << j
    for x in range(len(op)):
        if x & bit:
            op[x ^ bit, x] = (-1)**((x & (bit-1)).bit_count())
    return op


def mixer(columns, i, j, c, s):
    """Apply [[c,s],[-s,c]] on ordered modes i,j in the full occupation basis."""
    # Vacuum and double occupancy stay fixed. Moving between nonadjacent
    # modes crosses the occupied spectators strictly between the two bits.
    a, b = 1 << i, 1 << j
    ids = np.arange(len(columns))
    first = ids[(ids & (a | b)) == a]
    other = first ^ (a | b)
    between = max(a, b)-2*min(a, b)
    signs = np.array([(-1)**int(k).bit_count() for k in first & between])
    left, right = columns[first], columns[other]
    columns[first] = c*left+s*signs[:, None]*right
    columns[other] = c*right-s*signs[:, None]*left


def launch(U, c, T):
    d, bins = len(U), 1 << (2*T)
    all_inputs = np.zeros((bins*d, d))
    for choices in product(range(2), repeat=T):
        mask = sum(1 << (2*j+k) for j, k in enumerate(choices))
        all_inputs[mask::bins] = np.eye(d)/sqrt(2**T)
    for tick in range(T):
        # Exactly one endpoint coupling. No system control during the free step.
        mixer(all_inputs, 2*tick+1, 2*T, c, sqrt(1-c*c))
        all_inputs = (U @ all_inputs.reshape(d, -1)).reshape(bins*d, d)
    # Change from R,A to d,e by a passive rotation on each stored pair.
    for j in range(T):
        mixer(all_inputs, 2*j, 2*j+1, sqrt(.5), sqrt(.5))
    check(adj(all_inputs) @ all_inputs, np.eye(d))
    counts = np.array([k.bit_count() for k in range(len(all_inputs))])
    for j in range(d):
        check(all_inputs[counts != T+j.bit_count(), j], 0.)
    return all_inputs


def transmitted(columns, G):
    """Effect for transmission, with every probe result included."""
    d = len(G)
    return adj(columns) @ (G @ columns.reshape(d, -1)).reshape(columns.shape)


def detect(columns, T, s, t, test_G, base_effect):
    # Read the physical number difference after an actual 50/50 mixer.
    # Tracking only the changed occupation string would miss a Fermi sign.
    bins = 1 << (2*T)
    D = sum(1 << (2*j) for j in range(T))
    change = D ^ (1 << (2*s)) ^ (1 << (2*t+1))
    read = columns.copy()
    mixer(read, 2*s, 2*t+1, sqrt(.5), sqrt(.5))
    check(transmitted(read, test_G), base_effect)
    plus, minus = read[D::bins], read[change::bins]
    # Independently apply d_s then e_t^dagger to D in the stored mode order.
    remove, create = 1 << (2*s), 1 << (2*t+1)
    swaps = (D & (remove-1)).bit_count()+((D ^ remove) & (create-1)).bit_count()
    sign = (-1)**swaps
    u = sign*columns[change::bins]
    check(sqrt(2.)*plus, columns[D::bins]+u)
    check(-sign*sqrt(2.)*minus, columns[D::bins]-u)
    return plus, minus


def outer(psi):
    return np.outer(psi, psi.conj())


def preparations(n, rng):
    d = 1 << n
    eye = np.eye(d)
    numbers = np.array([j.bit_count() for j in range(d)])

    def random_positive(rank, conserve):
        m = rng.normal(size=(d, rank))+1j*rng.normal(size=(d, rank))
        p = m @ adj(m)
        if conserve:
            p *= numbers[:, None] == numbers
        return p

    def filt(conserve):
        p = random_positive(3, conserve)
        return p/np.linalg.eigvalsh(p)[-1]

    # The phase-entangled single-particle input and the block-diagonal
    # choices preserve number. Unrestricted matrices further test the identity.
    tests = [(outer(eye[0]), eye), (outer(eye[-1]), filt(True)),
             (outer((eye[1]+1j*eye[2])/sqrt(2.)), filt(True))]
    for rank, conserve in ((2, True), (1, False), (d, False)):
        p = random_positive(rank, conserve)
        tests.append((p/p.trace().real, filt(conserve)))
    return tests


def mass(B, rho, G):
    return np.trace(G @ B @ rho @ adj(B)).real


def trial(n, T, c, rng):
    # One fixed real one-body matrix W for this flight. Normalize the QR signs.
    W, R = np.linalg.qr(rng.normal(size=(n, n)))
    W = W*np.sign(np.diag(R))
    W[:, -1] *= np.sign(np.linalg.det(W))
    U = lift(W)
    end = np.linalg.matrix_power(U, T)
    endpoint = [annihilator(n, j) for j in range(n)]
    a = [sum(x*op for x, op in zip(np.linalg.matrix_power(W, j)[0], endpoint))
         for j in range(T)]
    alpha = (1+c)/2
    eta = 2*(1-alpha)/alpha
    columns = launch(U, c, T)
    D = sum(1 << (2*j) for j in range(T))
    ref = columns[D::(1 << (2*T))]
    check(ref, alpha**T*end)
    tests = preparations(n, rng)
    test_G = tests[-1][1]
    base_effect = transmitted(columns, test_G)
    pairs = {}
    for s, t in product(range(T), repeat=2):
        if s == t:
            continue
        plus, minus = detect(columns, T, s, t, test_G, base_effect)
        # Test the signed branch operator on every system input column.
        branch = (sqrt(2.)*plus-ref)/alpha**T
        predicted = -a[t] @ adj(a[s]) if s < t else adj(a[s]) @ a[t]
        check(branch, eta*end @ predicted)
        pairs[s, t] = plus, minus

    count = 0
    for idx, (rho, G) in enumerate(tests):
        F = adj(end) @ G @ end
        w = np.trace(F @ rho).real
        success = np.trace(transmitted(columns, G) @ rho).real
        assert w > 0 and 0 < success <= 1+1e-12
        pD = mass(ref, rho, G)
        check(pD, alpha**(2*T)*w)
        # Conditional probabilities among survivors, including all other
        # probe results in the denominator. The same filter G is used throughout.
        p_ref = pD/success
        M = {key: (mass(plus, rho, G)-mass(minus, rho, G))/success
             for key, (plus, minus) in pairs.items()}
        for s, t in combinations(range(T), 2):
            actual = (M[t, s]-M[s, t])/(2*eta*p_ref)
            op = a[t] @ adj(a[s])+adj(a[t]) @ a[s]
            target = np.trace(F @ op @ rho).real/w
            check(actual, target)
            if idx == 0:
                check(actual, np.linalg.matrix_power(W, t-s)[0, 0])
            if n == 4 and T == 5 and idx == 2 and (s, t) == (0, 4):
                print("Entangled one-particle input, complex number-preserving filter")
                print(f"  total survival {success:.8f}   raw D weight {pD:.8f}")
                print(f"  conditional D {p_ref:.8f}   M15 {M[s,t]:.8f}   M51 {M[t,s]:.8f}")
                print(f"  inferred trace {actual:.8f}   direct trace {target:.8f}")
            count += 1
    # A one-particle-only filter can accept some vacuum launches while the
    # unchanged probe reference is impossible. The ratio is then undefined.
    G = np.diag([float(j.bit_count() == 1) for j in range(len(U))])
    vacuum = tests[0][0]
    check(mass(ref, vacuum, G), 0.)
    assert transmitted(columns, G)[0, 0] > 0
    return len(pairs), count


def main():
    rng = np.random.default_rng(273)
    pairs = scores = 0
    for n, T in product((2, 3, 4), (3, 4, 5)):
        c = (.35, .6, .8)[(n+T) % 3]
        p, s = trial(n, T, c, rng)
        pairs += p
        scores += s
    print("Nine flights, n=2..4 and T=3..5, one passive endpoint tap per tick")
    print(f"PASS  {pairs} ordered operator identities and {scores} filtered ratios")
    print("PASS  number conservation, common survival and zero-reference controls")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
