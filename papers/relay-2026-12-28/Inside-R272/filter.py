"""R272. A many-body return contrast with final filtering.

Open number-conserving fermion paths. Site one is the leftmost tensor factor.
Use the full maximally mixed state or the normalized ground-space projector.
Only NumPy and the Python standard library are required.
"""

import os
if __name__ == "__main__":
    for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"):
        os.environ[name] = "1"

import numpy as np


I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
Z = np.diag([1, -1])
TOL = 3e-12


def local(n, j, *ops):
    a = np.eye(1 << j)
    for op in ops:
        a = np.kron(a, op)
    return np.kron(a, np.eye(1 << (n-j-len(ops))))


def path(bonds):
    """Nearest-neighbour hopping is (XX + YY)/2 in Jordan-Wigner order."""
    n = len(bonds)+1
    small = np.diag(bonds, 1) + np.diag(bonds, -1)
    large = sum(jump*(local(n, j, X, X)+local(n, j, Y, Y))/2
                for j, jump in enumerate(bonds))
    one = [1 << j for j in reversed(range(n))]
    assert np.max(abs(large[np.ix_(one, one)]-small)) < TOL
    return np.linalg.eigh(small), np.linalg.eigh(large)


def propagator(eig, t):
    e, v = eig
    return (v*np.exp(-1j*t*e)) @ v.conj().T


def random_unitary(gen, dim):
    z = gen.normal(size=(dim, dim)) + 1j*gen.normal(size=(dim, dim))
    q, r = np.linalg.qr(z)
    a = r.diagonal()
    return q*(a/abs(a))


def probability(k, rho):
    p = np.trace((k @ rho) @ k.conj().T)
    assert abs(p.imag) < TOL and -TOL <= p.real <= 1+TOL
    return p.real


def contrast(p, q):
    assert p+q > TOL
    return (p-q)/(p+q)


def efficiency(v, dim):
    return np.sum(abs(v)**2)/dim


def audit(bonds, gen):
    n = len(bonds)+1
    dim = 1 << n
    small, large = path(bonds)
    eye = np.eye(dim)
    mixed = eye/dim
    levels, vectors = large
    basis = vectors[:, levels < levels[0]+1e-10]
    ground_rank = basis.shape[1]
    assert ground_rank == 1+n % 2
    ground = (basis @ basis.conj().T)/ground_rank
    first = local(n, 0, X)
    # A parity-even projector on sites 2 and 3 only.
    bond = (eye+local(n, 1, X, X))/2
    assert np.max(abs(bond @ bond-bond)) < TOL
    # The symmetric one-particle bond state also preserves particle number.
    pair = (eye-local(n, 1, Z, Z)+local(n, 1, X, X)+local(n, 1, Y, Y))/4
    number = sum((eye-local(n, j, Z))/2 for j in range(n))
    assert np.max(abs(pair @ pair-pair)) < TOL
    assert np.max(abs(pair @ number-number @ pair)) < TOL
    rest = random_unitary(gen, dim//2)
    half = np.kron(I, rest[::2])
    other_half = np.kron(I, rest[1::2])
    rows = random_unitary(gen, dim)[::3]
    weighted = np.linspace(0.2, 0.9, len(rows))[:, None]*rows
    tag = local(n, 1, Z)
    filters = (eye, bond, pair, half, weighted)
    count = 0
    sample = None
    for t in (0., 0.2, 0.7, 1.37, 2.4, 4.2):
        f = propagator(small, t)[0, 0].real
        step = propagator(large, t)
        late, early = first @ step, step @ first
        plus, minus = (late+early)/2, (late-early)/2
        for sign, k in ((1, plus), (-1, minus)):
            scale = (1+sign*f)/2
            assert np.max(abs(k @ k.conj().T-scale*eye)) < TOL
            assert np.max(abs(k.conj().T @ k-scale*eye)) < TOL
        for v in filters:
            p = probability(v @ plus, mixed)
            q = probability(v @ minus, mixed)
            assert abs(p+q-efficiency(v, dim)) < TOL
            assert abs(contrast(p, q)-f) < TOL
            count += 1
        # Opposite output ports may have different maps with equal throughput.
        p = probability(half @ plus, mixed)
        q = probability(other_half @ minus, mixed)
        assert abs(contrast(p, q)-f) < TOL
        # Keeping all of plus and only half of minus biases their proportions.
        p = probability(plus, mixed)
        biased = contrast(p, q)
        assert abs(biased-(1+3*f)/(3+f)) < TOL
        # A different intervention. Tag one order *before* recombination by
        # a unitary on site 2. Equal throughput of the two orders is insufficient.
        p = probability((late+tag @ early)/2, mixed)
        q = probability((late-tag @ early)/2, mixed)
        assert abs(p+q-1) < TOL and abs(contrast(p, q)) < TOL
        # A common filter on the rest can bias a nonuniform input.
        assert abs(contrast(probability(plus, ground), probability(minus, ground))-f) < TOL
        p = probability(bond @ plus, ground)
        q = probability(bond @ minus, ground)
        ground_filtered = contrast(p, q)
        if t == 1.37:
            pair_p = probability(pair @ plus, ground)
            pair_q = probability(pair @ minus, ground)
            assert abs(contrast(pair_p, pair_q)-ground_filtered) < TOL
            assert abs((pair_p+pair_q)-(p+q)) > 1e-4
            sample = (n, ground_rank, f, ground_filtered, p+q, biased)
    assert sample is not None
    return count, sample


def main():
    gen = np.random.default_rng(272)
    total = 0
    print("At t=1.37. The ground filter projects X2 X3 onto +1.")
    print("Port bias keeps all of plus and half of minus on the mixed input.")
    print("hopping  N  ground rank     f       filtered ground  survival   port bias")
    for label in ("unit", "varied"):
        for n in (4, 5, 6):
            hops = [1.]*(n-1) if label == "unit" else [0.8, -1.2, 0.7, 1.1, 0.9][:n-1]
            count, sample = audit(hops, gen)
            total += count
            size, rank, f, shifted, survival, biased = sample
            print(f"{label:7s} {size:2d} {rank:8d}     {f:10.7f}    {shifted:10.7f}"
                  f"   {survival:10.7f} {biased:10.7f}")
            assert abs(biased-f) > 0.01
            if label == "unit" and n == 4:
                assert rank == 1 and abs(shifted-f) > 0.01
    print(total, "mixed-input common-filter checks passed within 3e-12.")
    print("At t=1.37, projecting sites 2 and 3 onto the symmetric one-particle")
    print("state also gives the displayed ground contrasts with different survival.")
    print("Different equal-throughput port filters preserve the mixed contrast.")
    print("A Z2 tag on one order before recombination gives zero mixed contrast.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
