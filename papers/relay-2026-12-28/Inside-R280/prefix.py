"""R280. Histories with the right final dimension can need a larger past.

Setup. One pure input of fixed charge Q goes through successive isometries.
At each tick an orthogonal letter of specified charge leaves forever. The
next isometry acts only on the residual system. It may depend on the tick
and residual charge. There is no extra record of earlier letters. Write
the final pure state as sum_h |h> v_h with residual charge Q-e(h) and
||v_h||^2=p_h. The emitted purity equals the residual purity
    sum_E tr[(sum_{h of final charge E} v_h v_h*)^2].
For a fixed classical distribution this also fixes the sum of squared
off-diagonal entries of the emitted density matrix after subtracting
sum_h p_h^2.

Exact prefix criterion. For every cut t and remaining charge E, form
    y_u = sum_v |v> v_(uv)
for all length-t prefixes u of charge Q-E. The subscript v ranges over
suffixes. The dimension of the span of these y_u must be at most the
residual capacity d[t,E]. Equivalently the corresponding principal block
of the prefix density, obtained by tracing out the suffix, has this
rank bound. Necessity holds because the entire future is an isometry
on the residual memory. For sufficiency choose orthonormal bases of
these spans. At each cut a basis vector is a sum over the next letter
of vectors in the appropriate child spans. Expansion gives an isometry
on the occupied subspace. Complete columns on the unused dimensions.
As always full isometries require d[t,E] <= sum_l d[t+1,E-e(l)] over
allowed outgoing letters. These conditions concern one input, not a
simultaneous implementation of unrelated histories for several sources.

Minimal distinctions. With a repeated letter charge, two ticks suffice.
Use only charge-zero letters, a one-dimensional first memory, two final
dimensions, and product probabilities (1/2,1/2) times (3/4,1/4).
The first letter must factor off. Two final rays with weights 3/4,1/4
give minimum purity 5/8, but with a two-dimensional first memory the
first letter can instead remain perfectly recorded for purity 1/2.

With binary charges 0 and 1, no experiment shorter than three ticks can
have such a gap at positive sector capacities, since the two length-one
prefixes have distinct charges. Take Q=3 and all eight probabilities
1/8. Use capacity one through tick two, then two in both middle output
sectors and one at the extremes. The prefixes 01 and 10 are on one
ray, so in each middle sector two of the three histories must point in
the same direction up to phase. The best spectrum per middle sector is
(2,1)/8, achieved by orthogonal final rays for distinct last letters.
The unrestricted optimum is (3/2,3/2)/8 by the trace bound, attained by
three equally weighted planar lines at angles 0,120,240 degrees. Thus
the exact purities are 3/16 and 11/64. Raising only the capacity after
01 and 10 to two permits the unrestricted construction.

A sharper example with no increase in sector capacity. Use Q=4, four
binary letters, two dimensions at EVERY charge at EVERY tick, and the
following strictly positive distribution in binary lexicographic order
    (2,6,66,22,11,33,2,2,11,33,2,2,2,2,2,2)/200.
No full-rank restriction can bind earlier in this constant-two model.
All length-two prefix charge groups have size at most two. Below, sector
labels j count emitted ones and the physical residual charge is 4-j.

Focus on the three prefixes 001,010,100. Their combined mass q=0.88
splits 1/2,1/4,1/4. The probabilities for the next letter to be zero
are 3/4,1/4,1/4 respectively. At their common charge the last step is
a pair of two-by-two maps K_0,K_1 with effects M and I-M. In the
two-dimensional prefix memory, M must have eigenvalues 1/2+s,1/2-r
with s,r >= 1/4 by those conditional probabilities. Write rho for the
normalized residual mixture on the three prefixes. Both output blocks
Y_i = K_i rho K_i* have trace 1/2. Write g_i for their eigenvalue gaps.
Since det(rho)<=1/4 and det(Y_i)=det(rho) det(K_i* K_i),
    g_0^2 + g_1^2 >= 1/2 - det(M) - det(I-M) = 2 s r >= 1/8.
This is a simultaneous constraint on two different final sectors.

The complete sectors j=1,2 each add a positive matrix of trace 0.03
to q Y_i and have trace 0.47. A positive addition of trace b can
reduce the eigenvalue gap by at most b. Since (q sqrt(x)-b)_+^2 is
convex nondecreasing for x>=0, the sum of the two squared final gaps
is at least 2 (0.88/4 - 0.03)^2 = 2 (0.19)^2. The other sectors have
traces 0.01,0.04,0.01 and dimensions in use at most 1,2,1. Purity of
a two-dimensional block is half the sum of its squared trace and
squared gap. The resulting sharp lower bound is 0.258.

For attainment choose the three prefix rays e0,e1,e1 and M diagonal
with entries 3/4,1/4. Take the positive square roots of both effects
for their last maps. Add the remaining weight in each middle sector
on the smaller axis. For prefixes 011,101,110 take last-zero rays e0
and last-one rays sqrt(2/3) e0 + exp(2 pi i j/3) sqrt(1/3) e1 for
j=0,1,2. Their combined prefix rank is two and 1110 completes the
balanced sector j=3. The explicit isometry replay below verifies every
prefix, not just the terminal spectra.

Ignoring prefixes, sector j=1 still has a single weight 0.33 forcing
its larger eigenvalue to be at least that. But j=2 can be balanced
at 0.235 on each axis. Put weights 0.11 and three times 0.01 on e0,
and the two 0.165 weights on rays with opposite e1 components and
squared e0 component 19/66. All other sectors stay the same. This
attains the unrestricted minimum 0.23995. Its sole extra dimension
is at the earlier charge after exactly one of the first three letters
was a one. The exact difference is 361/20000. Both models have identical
final capacities. Every terminal sector of dimension two that
has two or more histories attains rank two in both constructions.
"""

from fractions import Fraction as F
from math import sqrt

import numpy as np


def check(actual, expected):
    np.testing.assert_allclose(actual, expected, atol=2e-12, rtol=2e-12)


def groups(length):
    return {w: [h for h in range(1 << length) if h.bit_count() == w]
            for w in range(length+1)}


def replay(vectors, caps):
    """Construct full charge-preserving isometries and run them forwards.

    Vectors use padded rows within sectors. Different charges are always
    orthogonal. caps[t][w] is the dimension for prefix weight w at cut t.
    """
    ticks = len(caps)-1
    assert len(vectors) == 1 << ticks
    stride = vectors.shape[1]
    bases = {}
    ranks = []
    for t in range(ticks+1):
        rows = vectors.reshape(1 << t, -1)
        rank_t = []
        for w, indices in groups(t).items():
            frame = rows[indices]
            dim = caps[t][w]
            rank = int(np.linalg.matrix_rank(frame, tol=1e-11))
            rank_t.append(rank)
            assert 1 <= rank <= dim
            if t == 0:
                check(np.linalg.norm(frame), 1.)
                bases[t, w] = frame
            elif t == ticks:
                check(np.linalg.norm(frame[:, dim:]), 0.)
                bases[t, w] = np.eye(dim, stride)
            else:
                bases[t, w] = np.linalg.svd(frame, full_matrices=False)[2][:rank]
        ranks.append(rank_t)

    states = [np.eye(caps[0][0], dtype=complex)[0]]
    for t in range(ticks):
        maps = {}
        for w in range(t+1):
            parent = bases[t, w]
            parts = np.split(parent, 2, axis=1)
            blocks = []
            for bit in (0, 1):
                child = bases[t+1, w+bit]
                coords = parts[bit] @ child.conj().T
                check(coords @ child, parts[bit])
                block = np.zeros((caps[t+1][w+bit], len(parent)), complex)
                block[:len(child)] = coords.T
                blocks.append(block)
            occupied = np.vstack(blocks)
            check(occupied.conj().T @ occupied, np.eye(len(parent)))
            dim = caps[t][w]
            assert len(occupied) >= dim
            extra = np.linalg.qr(occupied, mode="complete")[0][:, len(parent):dim]
            step = np.column_stack((occupied, extra))
            check(step.conj().T @ step, np.eye(dim))
            maps[w] = np.split(step, [caps[t+1][w]], axis=0)
        states = [maps[h.bit_count()][bit] @ state
                  for h, state in enumerate(states) for bit in (0, 1)]

    built = np.zeros_like(vectors)
    for h, state in enumerate(states):
        built[h, :len(state)] = state
    check(built, vectors)
    return ranks


def analyze(vectors, probabilities):
    """Compare residual and emitted purities by independent partial traces."""
    ticks = len(vectors).bit_length()-1
    full = np.zeros((len(vectors), 2*(ticks+1)), complex)
    spectra = []
    for w, rows in groups(ticks).items():
        block = vectors[rows]
        full[rows, 2*w:2*w+2] = block
        spectra.append(np.linalg.eigvalsh(block.conj().T @ block)[::-1])
    emitted = full @ full.conj().T
    residual = full.T @ full.conj()
    check(np.diag(emitted), probabilities)
    purity = np.trace(emitted @ emitted).real
    check(purity, np.trace(residual @ residual))
    check(purity, np.sum(np.square(spectra)))
    return purity, np.array(spectra)


def minimal_cases():
    # Degenerate letters. First memory of dimension one forces a product.
    probs = np.outer([.5, .5], [.75, .25])
    tied = np.eye(2)[[0, 1, 0, 1]] * np.sqrt(probs.ravel())[:, None]
    free = np.eye(2)[[0, 0, 1, 1]] * np.sqrt(probs.ravel())[:, None]
    for v, rank, purity in ((tied, 1, 5/8), (free, 2, 1/2)):
        assert np.linalg.matrix_rank(v.reshape(2, -1)) == rank
        check(np.diag(v @ v.T), probs.ravel())
        check(np.linalg.norm(v.T @ v)**2, purity)
    print("Two ticks, equal letter charges      0.625000 versus 0.500000")

    # The second axis in the last sector is unused at both extremes.
    tied = np.eye(2, dtype=complex)[[0, 1, 0, 1, 0, 1, 0, 0]] / sqrt(8)
    free = tied.copy()
    angles = 2*np.pi*np.arange(3)/3
    for w in (1, 2):
        free[groups(3)[w]] = np.column_stack((np.cos(angles), np.sin(angles)))/sqrt(8)
    values = []
    for v, cap, target in ((tied, 1, 3/16), (free, 2, 11/64)):
        ranks = replay(v, [[1], [1, 1], [1, cap, 1], [1, 2, 2, 1]])
        assert ranks[2][1] == cap
        purity, _ = analyze(v, np.ones(8)/8)
        check(purity, target)
        values.append(purity)
    print("Three ticks, distinct charges        %.6f versus %.6f" % tuple(values))


def four_ticks():
    numerators = [2, 6, 66, 22, 11, 33, 2, 2, 11, 33, 2, 2, 2, 2, 2, 2]
    probs = np.array(numerators)/200
    assert min(numerators) > 0 and sum(numerators) == 200
    selected = np.array([1, 2, 4])
    main = probs.reshape(8, 2)[selected]
    check(main.sum(axis=1)/main.sum(), [.5, .25, .25])
    check(main[:, 0]/main.sum(axis=1), [.75, .25, .25])
    low = 2*F(1, 100)**2 + 2*F(2, 100)**2
    q = F(sum(numerators[2*j] + numerators[2*j+1] for j in selected), 200)
    middle = q/2 + F(3, 100)
    gap = q/4 - F(3, 100)
    constrained = low + middle**2 + gap**2
    unrestricted = low + middle**2 + gap**2/2
    assert constrained - unrestricted == F(361, 20000)

    rays = np.eye(2, dtype=complex)[[0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0]]
    for j, h in enumerate((7, 11, 13)):
        rays[h] = [sqrt(2/3), np.exp(2j*np.pi*j/3)/sqrt(3)]
    relaxed = rays.copy()
    relaxed[[5, 9]] = [[sqrt(19/66), sign*sqrt(47/66)] for sign in (1, -1)]
    print("Four ticks, fixed charge capacities and all sixteen histories positive")
    for directions, cap, target in ((rays, 2, constrained), (relaxed, 3, unrestricted)):
        vectors = directions*np.sqrt(probs)[:, None]
        caps = [[2]*(t+1) for t in range(5)]
        caps[3][1] = cap
        ranks = replay(vectors, caps)
        assert ranks[3] == [1, cap, 2, 1]
        assert ranks[4] == [1, 2, 2, 2, 1]
        purity, spectra = analyze(vectors, probs)
        check(purity, float(target))
        check(spectra[1], [.33, .14])
        check(spectra[2], [.33, .14] if cap == 2 else [.235, .235])
        print("  cut-three ranks %s    purity %.6f    squared off-diagonal sum %.6f" %
              (ranks[3], purity, purity - probs @ probs))
    print("  exact purity gap %s" % (constrained - unrestricted))


if __name__ == "__main__":
    minimal_cases()
    four_ticks()
