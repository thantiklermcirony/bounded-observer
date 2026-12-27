"""R285. The exact cost of a streaming Dicke support measurement.

Setup
-----
One raw contact at a time, N>=1. Each contact contains two paired
occupation bits as in R284. The target accept effect P_N sums the
projectors on the normalized equal sums D_(2N,k) of paired strings
with k occupied bits, k=0,...,2N. It vanishes outside the paired
space. Require this probability on EVERY pure input, including
coherence across contacts. By polarization this fixes the effect.
We ask for a binary measurement. No requirement to return the input
in its projected state is imposed.

At a cut after r contacts count the carried quantum memory, excluding
the next raw contact and fresh independent workspace. Count all
quantum side information that can later be used, including deferred
records, delays, and a retained reference or pre-shared auxiliary
system. Earlier releases cannot be consulted again. Classical
transcripts and classical control can be unlimited. A neutral clock
that merely schedules the operations is free. A clock that can store
unknown quantum data is part of the coherent memory. In the charge
bound even unlimited free neutral degeneracy cannot pay for missing
charge levels. Costs are worst-case over records and cuts.

Sharp result
------------
After r<N contacts the required dimension is 2r+1. With conserving
control the required charge width is 2r, measured in units of one
occupied pair. Thus the peak costs between contacts are

    dimension 2N-1,    charge width 2N-2.

The two minima are attained together. For N=1 there is no nontrivial
cut. In R283 energy units multiply the width by four. A freely
encoded neutral register without conservation would need at least
ceil(log2(2N-1)) qubits. The charge statement concerns the spectrum
available across a cut, not how many bits label the current energy.
It assumes charge-conserving operations including the readout, a
reference initially independent of the input, and no fresh phase
resources. Fresh charge eigenstates and independent charge-invariant
mixtures are allowed. All systems that maintain phase relations
across a cut count together. Discards can take away charge but cannot
come back. These are reader costs, distinct from the source budget.

Why classical side information cannot replace the register
----------------------------------------------------------
Fix r<N, m=2r, n=2(N-r). Let A and B be the physical prefix and
suffix. Let L be the span of the m+1 prefix Dicke vectors |a>.
At the cut represent the entire processing of A by Kraus maps
K_(y,i) from A to the memory for classical transcript y. Here i
refines all forgotten systems, including an initially mixed state.
The untouched B passes through by identity. The remaining adaptive
test has an effect 0<=F_y<=I on memory and B together. Termination
before the cut can be represented by a constant effect. Write
R_i=K_(y,i) tensor I_B for a fixed y.

On the range of P_N rejection is impossible, and on its kernel
acceptance is impossible. Each contribution to either error is
nonnegative. Consequently for each refinement

    F_y R_i = R_i P_N.

With continuous transcripts take Kraus densities against a common
dominating measure and use a finite basis of the range and kernel.
The equalities then hold simultaneously almost everywhere. Taking
adjoints and multiplying gives

    [ K_(y,i)^* K_(y,j) tensor I_B, P_N ] = 0

for all i,j in the same transcript. Only the diagonal i=j is needed
for the size bound.

Two suffix matrix elements already fix this commutant on L. In
prefix and suffix Dicke coordinates the full Dicke vector of
charge k has entries

    sqrt(choose(m,a) choose(n,b) / choose(m+n,k)),    a+b=k.

Thus the suffix vacuum-vacuum slice of P_N is zero off L and on L
is diagonal with entries choose(m,a)/choose(m+n,a). These entries
are positive and strictly decreasing, since the successive ratio
is (m-a)/(m+n-a). Any commuting prefix operator preserves L and is
diagonal there. The vacuum-one slice has entries from a to a+1

    sqrt(n choose(m,a) choose(m,a+1)) / choose(m+n,a+1).

All links are nonzero. Thus the diagonal is constant on L. In
particular every nonzero restriction K_(y,i)|L is a scaled isometry
on ALL of L. At least one must exist by trace preservation. Every
transcript occurring on L has input-independent probability there
and needs dimension at least m+1. In fact the cross equations give
the same scalar condition for K_i^* K_j. Diagonalizing their scalar
Gram matrix gives a refinement into scaled isometries with mutually
orthogonal ranges for that transcript. The logical state remains
reversibly encoded. The proof uses neither conservation nor a
Schmidt rank bound across a balanced cut. The last cut is decisive.

Why charge range is required even with an initial reference
----------------------------------------------------------
The complete reader effect on input and its initial reference
commutes with total charge, since later independent ancillas are
invariant and the controls and final reading conserve. Rotating
the initial reference alone therefore conjugates the induced input
effect by an input charge rotation. P_N is invariant. Averaging over
phase shows that the dephased initial reference still gives exactly
P_N. Equivalently pinch by total reference charge. This step does
not dephase the logical input. It preserves all degeneracies and
relative phases inside a charge eigenspace.

There is no hidden enlargement of the carried charge spectrum in
this reduction. For an invariant input mixture uniform on L, a
rotated reference simply rotates the conditional memory by its own
charge and leaves the classical transcript probabilities unchanged.
Dephasing therefore leaves the occupied charge sectors unchanged.
This also covers a width defined by occupied sectors on the ensemble.

Refine the dephased initial state into pure definite-charge states,
the added ancillas likewise, and the discarded systems in charge
bases. This is a mathematical refinement and no extra outcomes
need be read. For each fixed refinement all incoming and discarded
charges other than the prefix have fixed net offset t. Consequently
K_(y,i)|a> is confined to carried charge t+a. By the isometry result
any active refinement has nonzero images at every a=0,...,m. One
such branch alone requires m+1 consecutive charge levels and width
m. Degeneracy, offsets chosen using past records, and unused levels
cannot help. This proof would not count an external phase standard
or an entangled half excluded by fiat from the resource model.

Simultaneous attainment
-----------------------
Use one state |a> at each charge 0,...,2N-2 and start at zero.
After r successful contacts the memory encodes D_(m,a) as |a>.
With one more raw contact, the following vectors are orthonormal,
each within a definite total charge k,

    u_k = sum_(a,x) sqrt(choose(m,a)/choose(m+2,k)) |a>|x>,
                       a+weight(x)=k.

Here x ranges over the four paired strings on the contact, and
outside-code components have coefficient zero. The binomial
convolution normalizes them. Before the last contact map u_k to
|k>|vacuum> by a unitary in each total sector, completing arbitrarily
on its orthogonal complement. Test the outgoing contact for vacuum
and reject permanently on any other result. In each such sector
the vacuum with the nondegenerate memory is one-dimensional, so the
success operator is precisely sum_k |k><u_k|. All these maps are
even on the paired code and may preserve fermionic parity as well.
On the last contact just measure the projector onto the u_k span
jointly. No further charged register must survive that operation.

Induction on r gives the successful compression
sum_a |a><D_(2r,a)|, starting with the empty string. Pulling back
the final joint effect thus gives P_N, including on unpaired or
entangled inputs. The final row index in the numerical calculation
below only factors a local effect. It is not a stored wire. A
requirement to return a coherent encoding of all final charge
sectors, or to realize a nondestructive instrument, is a different
task. No optimality for approximate or source-restricted tests follows.
"""

from math import comb, sqrt

import numpy as np


def close(x, y):
    np.testing.assert_allclose(x, y, atol=2e-13, rtol=2e-13)


def dicke_split(m, n):
    """Full symmetric bras in the two symmetric registers."""
    split = np.zeros((m+n+1, m+1, n+1))
    for a, b in np.ndindex(m+1, n+1):
        split[a+b, a, b] = sqrt(comb(m, a)*comb(n, b)/comb(m+n, a+b))
    rows = split.reshape(m+n+1, -1)
    close(rows@rows.T, np.eye(m+n+1))
    return split


def commutant(m, n):
    split = dicke_split(m, n)
    vac = split[:, :, 0]
    diagonal, link = vac.T@vac, vac.T@split[:, :, 1]
    expected = [comb(m, a)/comb(m+n, a) for a in range(m+1)]
    close(diagonal, np.diag(expected))
    assert np.all(np.diff(expected) < 0)
    edge = [sqrt(n*comb(m, a)*comb(m, a+1))/comb(m+n, a+1)
            for a in range(m)]
    close(link, np.diag(edge, -1))
    eye = np.eye(m+1)
    equations = np.vstack([np.kron(eye, a)-np.kron(a.T, eye)
                           for a in (diagonal, link)])
    # Numerical rank is used only at small cuts. No small singular
    # value threshold enters the analytic argument.
    s = np.linalg.svd(equations, compute_uv=False)
    assert s[-1] < 1e-12 and s[-2] > 1e-9
    return len(s)-1


def step(m, dimension, labels):
    """Successful compression rows, or a factor of the final effect."""
    rows = np.zeros((m+3, (m+1)*dimension))
    for a in range(m+1):
        for label, bits in enumerate(labels):
            if bits is None:
                continue
            k = a+bits
            rows[k, dimension*a+label] = sqrt(comb(m, a)/comb(m+2, k))
    close(rows@rows.T, np.eye(m+3))
    return rows


def independent(N, labels):
    """Direct normalized sums on all strings, including invalid ones."""
    d = len(labels)
    result = np.zeros((2*N+1, d**N))
    for j in range(d**N):
        z, k = j, 0
        for _ in range(N):
            z, i = divmod(z, d)
            if labels[i] is None:
                break
            k += labels[i]
        else:
            result[k, j] = 1/sqrt(comb(2*N, k))
    return result


def replay(N, labels):
    d = len(labels)
    prefix = np.ones((1, 1))
    peak = 0
    for r in range(N):
        m = 2*r
        peak = max(peak, len(prefix))
        assert prefix.shape == (m+1, d**r)
        local = step(m, d, labels)
        # Equivalent to local @ kron(prefix, I) without the large matrix.
        prefix = np.einsum('kai,ab->kbi', local.reshape(m+3, m+1, d),
                           prefix).reshape(m+3, -1)
    target = independent(N, labels)
    close(prefix, target)
    assert peak == 2*N-1
    return np.max(np.abs(prefix-target))


def main():
    paired = [0, 1, 1, 2]
    # Physical labels are occupation masks in A0,A1,B0,B1 order.
    raw = [None]*16
    raw[0], raw[9], raw[6], raw[15] = paired
    print('Exact effects, compressed rows against independent Dicke bras')
    print('Contacts    memory    width   paired columns   raw columns')
    errors = []
    cuts = 0
    for N in range(1, 7):
        errors.append(replay(N, paired))
        if N <= 3:
            errors.append(replay(N, raw))
        for r in range(1, N):
            rank = commutant(2*r, 2*(N-r))
            assert rank == (2*r+1)**2-1
            cuts += 1
        raw_count = str(16**N) if N <= 3 else 'omitted'
        print(f'{N:8d} {2*N-1:9d} {2*N-2:8d} {4**N:16d} {raw_count:>13s}')
    assert max(errors) < 1e-14
    print(f'All compression entry errors below 1e-14, scalar commutant at {cuts} cuts')
    N = 66
    m = 2*N-2
    assert commutant_last_cut_exact(m)
    print(f'R284 example, {N} contacts, {m+1} coherent levels, width {m} pairs')


def commutant_last_cut_exact(m):
    """Exact integer checks of the two slices at n=2 without a large SVD."""
    return all(comb(m, a)*comb(m+2, a+1) > comb(m, a+1)*comb(m+2, a)
               and 2*comb(m, a)*comb(m, a+1) > 0 for a in range(m))


if __name__ == '__main__':
    main()
