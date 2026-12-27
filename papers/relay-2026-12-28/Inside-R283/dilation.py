"""R283. A finite static source for the sector-averaged rival.

Claim and price
---------------
Take a finite instrument F[a,d,i] from one fermion on degenerate rails i
to detector occupations d of m modes. The classical branch is a and
sum_a F_a^* F_a = I. A failure flag can be included in this sum. Partition
the detector into groups of equal bare energy, e.g. A at 1 and B at 3.
Groups may be split further. There is a fixed fermion Hamiltonian with
only one- and two-particle terms, commuting with number and bare energy,
which gives exactly F_a X F_a^* dephased between distinct lists of group
counts, for every input matrix X. This includes the unnormalized blocks
and probabilities after any upper energy cutoff. No Gaussian assumption
on F is needed. The off-block coherences of F need not survive.

Construction and proof
----------------------
Start all detectors empty, with m occupied donor modes in matching groups.
One additional particle occupies tag modes of energy 1. Layer zero is the
input rail itself. At layer k >= 1 use a tag (k,a,d[k:]) for each distinct
remaining suffix with nonzero amplitude, indexing bits from zero. After
all m steps the tag keeps just a. Order all tag modes before the detector
and then donor modes. For bit k use the following transfer T.

    bit 0     1 - n_Dk
    bit 1     Dk^dagger Rj

Here j is the donor in Dk's group with zero-based index equal to the
number of later ones in that group. Thus j depends only on the suffix.
For each group with r emissions its first r donors are consumed in reverse
order. The final donor ket remembers counts, never the choice of ports.
For a string d let sigma(d) be the product of transfer signs. Each hop
has sign (-1) to the number of still occupied donors before j since the
later detectors are still empty. Compensate once at the entrance.

W_0 sums the tag hops i -> (1,a,d[1:]) times T for bit zero's position
with coefficients sigma(d) F[a,d,i]. For 1 <= k < m, W_k sums distinct
tag hops dropping the next bit, times T for that position, with unit
coefficients. A tag hop is c_out^dagger c_in. It commutes with T. Each
product expands into terms of degree at most four and conserves bare
energy and particle number even off the prepared subspace.

After the first step distinct (a,d) are orthogonal by the tag and the
written detector prefix. This remains true at every subsequent layer.
Reversal is exact. At a merged tag the vacancy factor accepts only bit
zero, while the reverse donor transfer accepts only bit one and restores
its prescribed donor. W_0^* recombines the initial superposition by the
instrument identity. Therefore for the initial embedding E_0 and
E_{k+1}=W_k E_k, all E_k are orthogonal isometries and W_k^* E_{k+1}=E_k.
In particular

    E_m x = sum_{a,d} (F_a x)_d |m,a> |d> |remaining donors(counts(d))>.

Tracing donors and reading or discarding a proves the claim. This costs
m donors, one tag particle and potentially exponentially many empty tag
modes and couplings. No reset, spatial locality or optimality is assumed.

Clock and readout
-----------------
Use L=m or append L-m completed layers with identity tag transfers at
fixed a. In units hbar=1, add to the bare energy the single static sum

    H = (pi/2) sum_{k<L} sqrt((k+1)(L-k)) (W_k + W_k^*).

On the embeddings this is (pi/2) sum X_j on L symmetric qubits, by
counting bit flips between normalized equal-weight layers. The bare
energy contributes a common phase. Starting at zero the amplitude at k is

    sqrt(choose(L,k)) cos(pi t/2)^(L-k) (-i sin(pi t/2))^k .

At t=1 completion is certain. There is no switched control or supplied
pair phase. Preparation and a timed harvest are still resources. At any
time one can instead read the tag and accept k>=m. Every such branch
gives the same instrument, at success probability Pr[Bin(L,p)>=m] with
p=sin(pi t/2)^2, independent of the input. Unfinished events must count
as failures. Over a uniformly unknown time in one period, the probability
of k is choose(2k,k) choose(2(L-k),L-k) / 4^L by the sine integral.
Padding makes mean failure O(L^(-1/2)) for fixed m, while the interaction
norm on the legal histories grows as pi L/2 at fixed transfer time.

Alternatively repeatedly ask just whether the last tag layer is occupied.
No-click leaves a clock superposition tensored with the same logical
input in the embedded coordinates. At a fixed probe interval delta with
exp(i pi delta) of order > L, the step U has distinct eigenvalues on
the clock. Every eigenvector has nonzero endpoint amplitude by the
tridiagonal recurrence. Thus Q U for the no-click projector Q has
spectral radius <1. A unit-modulus eigenvector would also be an eigenvector
of U avoiding the endpoint. Success is eventual with finite mean delay.
Probes need timing and records but no knowledge of the exact transfer
instant. Resonant intervals can fail, e.g. delta=2. This is a separate
monitored protocol, not an irreversible sink in the closed Hamiltonian.

Application to the simultaneous source
--------------------------------------
At common marker overlap 1/2 use the three edge branches (p,q,h) from
(1,1,0), (0,1,1), (1,0,1) divided by sqrt(2). Their AB entries are
(p x,q y,q y,h z)/2 for input (x,y,z). For q nonzero put empty and
full equal to q y/2. Otherwise use x/2 and -z/4. Two full-only flags
complete the budget. AA and BB vanish. The identity

    empty * full - AA * BB + det(AB) = 0

holds on every superposition in every branch, as required in R282's
Gaussian instrument construction. The five-particle source at bare
energy 9 reproduces its sector data including the rejected full mass,
even with the same apparatus for all rail superpositions. It does not
reproduce the odd signals of R282's physical source. On the middle input
the unaveraged Gaussian precursor has empty/full coherence 1/4. A closed
number-conserving source from definite total number has zero such reduced
coherence because different emitted numbers leave orthogonal remainders.

In particular the quartic terms matter. A strictly passive Gaussian
implementation with Slater ancillas, passive rotations and single-mode
occupation measurements with feed-forward preserves Slaters on refined
branches. This follows by choosing at most one occupied orbital with
overlap on the measured mode, then projecting that orbital. Refine
unused modes in the same way. The fixed-number two-detector-particle
branches obey AA * BB = det(AB) by the two-column minor identity. Zero
AA probability forces rank at most one in every AB branch, incompatible
with the nonzero pure Bell block on input two, even after a cutoff that
retains both AA and AB. Our construction simulates the selected data
with interactions. It does not implement Gaussian pairing for free.

For two middle inputs the same construction can group donors jointly
across starts or separately. This realizes respectively a common phase
average or independent phase averages, distinguishable without a phase
reference. The joint construction compiles both outputs together. It
does not establish a reusable phase standard for sequential experiments.
"""

from itertools import product
from math import comb, cos, pi, sin, sqrt

import numpy as np


def check(x, y):
    assert np.max(np.abs(np.asarray(x) - y)) < 3e-11


def rival():
    # Binary strings in detector order A0 A1 B0 B1, first bit most significant.
    f = np.zeros((5, 16, 3), complex)
    ab = [10, 9, 6, 5]
    for a, (p, q, h) in enumerate((1 - np.eye(3)[[2, 0, 1]]) / sqrt(2)):
        f[a, ab, [0, 1, 1, 2]] = np.array([p, q, q, h]) / 2
        if q:
            f[a, [0, 15], 1] = q / 2
        else:
            f[a, 0, 0], f[a, 15, 2] = 0.5, -0.25
    f[3, 15, 0], f[4, 15, 2] = 1 / sqrt(2), sqrt(11) / 4
    even = f[:, [0, 12, *ab, 3, 15], :]
    j = np.diag([1, -1, 1, -1, -1, 1, -1, 1])[:, ::-1]
    for a in even:
        check(a.T @ j @ a, 0)
    return f


def compile_links(f, groups):
    m = len(groups)
    check(f.reshape(-1, f.shape[2]).conj().T @ f.reshape(-1, f.shape[2]),
          np.eye(f.shape[2]))
    assert f.shape[1] == 2**m

    def donor(k, suffix):
        if not suffix[0]:
            return None
        r = sum(b for b, g in zip(suffix[1:], groups[k+1:]) if g == groups[k])
        return [j for j in range(m) if groups[j] == groups[k]][r]

    links = [[] for _ in range(m)]
    tails = set()
    for a, matrix in enumerate(f):
        for d, row in zip(product((0, 1), repeat=m), matrix):
            if not np.any(row):
                continue
            order = [donor(k, d[k:]) for k in range(m) if d[k]]
            parity = sum(j - sum(r < j for r in order[:t])
                         for t, j in enumerate(order))
            for i, amp in enumerate(row):
                if amp:
                    links[0].append((i, (a, d[1:]), donor(0, d), (-1)**parity * amp))
            tails.update((a, d[k:]) for k in range(1, m))
    for a, s in sorted(tails):
        k = m - len(s)
        links[k].append(((a, s), (a, s[1:]), donor(k, s), 1.0))
    return links


def apply(links, k, state, adjoint=False):
    # Each key is (tag, occupation word). Values are amplitudes on all inputs.
    m = len(links)
    out = {}
    for u, v, donor, coeff in links[k]:
        if adjoint:
            u, v, coeff = v, u, np.conj(coeff)
        for (tag, occ), row in state.items():
            if tag != u:
                continue
            bits = list(occ)
            weight = coeff
            if donor is None:
                if bits[k]:
                    continue
            else:
                src, dst = m + donor, k
                if adjoint:
                    src, dst = dst, src
                if not bits[src] or bits[dst]:
                    continue
                weight *= (-1)**sum(bits[:src])
                bits[src] = 0
                weight *= (-1)**sum(bits[:dst])
                bits[dst] = 1
            key = (v, tuple(bits))
            out[key] = out.get(key, 0) + weight * row
    return out


def distance(x, y):
    return max((np.max(np.abs(x.get(k, 0) - y.get(k, 0)))
                for k in x.keys() | y.keys()), default=0)


def clock_check(links, frames, time):
    # Direct Taylor evolution of the sparse many-body Hamiltonian.
    m = len(links)
    term = [frames[0]] + [{} for _ in links]
    total = [dict(layer) for layer in term]
    for n in range(1, 55):
        new = [{} for _ in term]
        for k in range(m):
            w = -1j * pi * time * sqrt((k+1)*(m-k)) / (2*n)
            for back in (0, 1):
                layer = new[k+1-back]
                for key, row in apply(links, k, term[k+back], back).items():
                    layer[key] = layer.get(key, 0) + w * row
        term = new
        for layer, inc in zip(total, new):
            for key, row in inc.items():
                layer[key] = layer.get(key, 0) + row
    for k, frame in enumerate(frames):
        a = sqrt(comb(m, k))*cos(pi*time/2)**(m-k)*(-1j*sin(pi*time/2))**k
        check(distance(total[k], {key: a*row for key, row in frame.items()}), 0)


def run(f, groups, energies, dynamic=False):
    links = compile_links(f, groups)
    m, r = len(groups), f.shape[2]
    assert all(g != h or x == y for g, x in zip(groups, energies)
               for h, y in zip(groups, energies))
    frames = [{(i, (0,)*m + (1,)*m): row for i, row in enumerate(np.eye(r))}]
    for k in range(m):
        state = apply(links, k, frames[-1])
        for _, bits in state:
            assert sum(bits) == m
            assert sum(e*b for e, b in zip(energies*2, bits)) == sum(energies)
        a = np.array(list(state.values()))
        check(a.conj().T @ a, np.eye(r))
        check(distance(apply(links, k, state, True), frames[-1]), 0)
        frames.append(state)
    if dynamic:
        for t in (0.37, 1):
            clock_check(links, frames, t)

    # Predict the donor record from final group counts alone.
    expected = {}
    for a, matrix in enumerate(f):
        for d, row in zip(product((0, 1), repeat=m), matrix):
            if np.any(row):
                rem = tuple(int(groups[:j].count(g) >= sum(
                    b for b, h in zip(d, groups) if h == g))
                    for j, g in enumerate(groups))
                expected[((a, ()), d + rem)] = row
    check(distance(frames[-1], expected), 0)
    reduced = {}
    for ((a, _), bits), row in frames[-1].items():
        key = (a, bits[m:])
        if key not in reduced:
            reduced[key] = np.zeros((2**m, r), complex)
        reduced[key][sum(b << (m-1-j) for j, b in enumerate(bits[:m]))] = row
    modes = sum(len({t for t, _ in frame}) for frame in frames)
    return np.array(list(reduced.values())), modes, sum(map(len, links))


def output(f, i, j):
    return f[:, :, i].T @ f[:, :, j].conj()


def main():
    f = rival()
    groups = (1, 1, 3, 3)
    g, tags, hops = run(f, groups, groups, True)
    transform = np.eye(3)[[0, 1, 1, 2]] / 2
    gram = (np.eye(3) + 1) / 2
    basis = [10, 9, 6, 5]
    for i, j in product(range(3), repeat=2):
        target = np.zeros((16, 16))
        target[np.ix_(basis, basis)] = gram[i, j]*np.outer(transform[:, i], transform[:, j])
        target[0, 0] = (i == j and i < 2) / 4
        target[15, 15] = (i == j) - np.trace(target)
        check(output(g, i, j), target)
    check(output(f, 1, 1)[0, 15], 0.25)
    print(f"boundary rival  tags={tags}  donors=4  link terms={hops}  energy=9")
    print("all 9 matrix units and Hamiltonian evolution verified")
    print("middle empty/full coherence  precursor=0.25  reduced=0")

    rng = np.random.default_rng(283)
    q, _ = np.linalg.qr(rng.normal(size=(32, 3)) + 1j*rng.normal(size=(32, 3)))
    test = q.reshape(2, 16, 3)
    g, _, _ = run(test, groups, groups, True)
    counts = np.array([(a+b, c+d) for a, b, c, d in product((0, 1), repeat=4)])
    keep = np.all(counts[:, None] == counts[None, :], axis=2)
    for i, j in product(range(3), repeat=2):
        check(output(g, i, j), keep*output(test, i, j))
    print("complex full-support instrument verified")

    pair = np.kron(f[0, :, 1]*sqrt(2), f[0, :, 1]*sqrt(2))[None, :, None]
    for shared in (False, True):
        regs = groups*2 if shared else groups + (2, 2, 4, 4)
        g, tags, _ = run(pair, regs, groups*2)
        rho = output(g, 0, 0)
        check(np.trace(rho), 1)
        check(rho[15, 240], shared/16)
        check(np.linalg.matrix_rank(g[:, :, 0]), 5 if shared else 9)
        print(f"two starts  shared={shared}  tags={tags}  "
              f"empty-full/full-empty coherence={rho[15, 240].real:.4f}")

    for length in (4, 8, 32, 128, 512):
        fail = sum(comb(2*k, k)*comb(2*(length-k), length-k) for k in range(4))
        print(f"uniform unknown time  L={length:3}  success={1-fail/4**length:.6f}")
    h = np.diag([pi*sqrt((k+1)*(4-k))/2 for k in range(4)], 1)
    vals, vecs = np.linalg.eigh(h + h.T)
    for delta in (0.4, 2):
        u = (vecs * np.exp(-1j*delta*vals)) @ vecs.T
        u[-1] = 0
        radius = max(abs(np.linalg.eigvals(u)))
        assert radius < 0.999 if delta < 1 else abs(radius-1) < 1e-12
        print(f"repeated probes  interval={delta:.1f}  no-click radius={radius:.6f}")


if __name__ == "__main__":
    main()
