"""R284. One interference reading across a cut in a closed charge source.

Each of 2m consecutive starts supplies charge one. The unobserved apparatus
between starts has a charge spectrum of diameter at most D, an integer.
It may have arbitrary degeneracies, correlations, neutral memory, controls
and initial state. Include every energy-bearing drive, record and loss
port in this accounting. Outputs leave permanently. All readings here use
raw outputs before any cutoff. The four fermion modes on each start have
energies 1,1,3,3 in units of one quarter charge. Define the excess

    X = (n_A + 3 n_B)/4 - 1,    -1 <= X <= 1.

In the paired code this is occupied pairs minus one. The full-space
version below also permits odd occupations and unpaired particles.

Pick one output uniformly in the left m and independently one uniformly
in the right m. Compare them by the conjugate passive four-port test of
R283. Flag unequal occupied A and B subsets. The lag ranges from 1 to
2m-1 with weights (m-|lag-m|)/m^2. No particular lag is promised to
show a discrepancy. For arbitrary Fock outputs use the five settings
below. They cost only a static pre-phase on the second output. On local
triplets a single setting suffices. Draw choices
independently after emission, or secretly route just the two selected
outputs to coherent storage without any possible feedback.

Write X_L,X_R for the net excesses in the two adjacent groups. For the
mean flag probability f, with c = cos(pi/(D+2)),

    3 f + E[X_L X_R]/m^2 >= 1 - (1+1/m)c,                         (1)
    f >= [1 - (1+1/m)c - D^2/(4m^2)]_+ / 3.                      (2)

Thus the bound is positive once 4(1-c)m^2 > 4 c m + D^2.
Taking m large gives a floor asymptotic in D to pi^2/(6(D+2)^2).
This is a sufficient certificate. No optimum finite-width constant is
claimed. Only two selected outputs need to be interfered per window.

If the output is stationary, write V_r=E[(X_1+...+X_r)^2]. Then the
moment in (1) is (V_2m-2V_m)/2. Grouping starts in twos and applying
Cauchy-Schwarz gives V_2m <= min(D^2,m^2 V_2), where
V_2=2 E[X_1^2]+2 E[X_1 X_2]. This directly admits measured adjacent
count moments. One does not need stationarity for (1) or (2).
In particular E[X_L X_R] <= E[(X_L+X_R)^2]/4 <= D^2/4 on every
conditional window. The total charge of the selected pair survives
the interferometer. All other sites can be counted as usual. For m>1
an unbiased estimate of E[X_L X_R]/m^2 on the very same trial is the
product of the two mean excesses on the m-1 unselected sites per side.
This follows by summing over the omitted sites. The probe is trace
preserving when its outcomes are ignored. Do not read individual
counts of the selected pair before mixing them.

Proof of the cut inequality
---------------------------
Order each site as A0,A1,B1,B0 so that like indices are partners. S^+
creates either pair and sums their amplitudes, S^- is its adjoint,
S^z=(n_A+n_B-2)/2. The pair spins are one-half on the empty/occupied
two-dimensional sector of each partner pair and zero on unpaired
single occupancies. For sites i,j the flag effect F obeys

    3 F >= I - X_i X_j - (S_i^+ S_j^- + S_i^- S_j^+)/2.          (3)

The verification below includes off-code sectors. Average (3) over
the cross pairs. The transverse term becomes Re E[S_L^+ S_R^-]/m^2
with S_L^+,S_R^- sums over the two groups. The readout conserves total
charge. We may condition on a definite initial apparatus charge e.
Indeed off-diagonal incoming charge blocks cannot contribute to these
expectations after tracing the apparatus. Thus X_L is supported in
[e-D,e] after shifting the apparatus ground to zero. The operator
S_L^+ S_R^- increases X_L by exactly one, regardless of fractional
unpaired charges. Its norm is at most m(m+1). Each side has total spin
at most m, and a spin j ladder amplitude sqrt((j-z)(j+z+1)) is at
most sqrt(m(m+1)) for integer j<=m or half-integer j<=m-1/2.

Purify the output, and let a_x denote the norm of its component at
X_L=x. The absolute transverse expectation divided by m(m+1) is at
most sum_x a_x a_(x+1). In each residue class modulo one there are
at most D+1 consecutive positions. The path matrix with off-diagonal
1/2 on L positions has sine eigenvectors sin(pi k j/(L+1)) with
eigenvalues cos(pi k/(L+1)), k,j=1,...,L. Therefore the sum is at
most c times sum a_x^2 = c. This proves (1), including arbitrary
classical mixtures of incoming charges and each conditional history.

Why (3) holds for the actual passive probe
------------------------------------------
Use the matrix U in optics() below on A and its conjugate on B. First
apply a phase exp(2 pi i h (n_A-n_B)/5) on site j for a fresh uniform
h in 0,...,4. This dephases distinct imbalances d_j=n_A-n_B in
{-2,-1,0,1,2}. It also removes any fermionic sign from intervening
sites because local parity is fixed by imbalance. Only d_i=-d_j can
match, since total A and B counts are preserved. The operator on the
right of (3) preserves each imbalance. On unequal total A,B the flag
is certain. At least one site has spin at most 1/2. The exchange term
there has norm at most one. For spin one times spin one-half the two
possible exchanges have disjoint endpoints and amplitude sqrt(2)/2.
This proves (3) there.

At d_i=d_j=0 we have X=S^z. The local space is one triplet T and
singlets. Inside T times T the match effect is exactly the spin-two
projector. To recall the argument, at total pair count k the T times T
basis consists of normalized sums over subsets I of k of the four
partner ports with a fixed number a on the first site. Put W=wedge^k U.
On a matched output J,J the unnormalized class amplitude is
sum_{I in a}|W[J,I]|^2 = size(a)/choose(4,k). This follows from
the row halves of U having squared length 1/2 and its first two and
last two columns having all two-row minors of squared magnitude 1/6.
The k=3 statement uses complementary minors. Thus only the uniform
sum survives, with certainty. A projector compression of a positive
contraction reduces it. Now I-S_i dot S_j on total spins 2,1,0
equals 0,2,3. On the complement it is one.

For the remaining match bounds, fix k total A and k total B ports.
Let P_a be W times the diagonal projector onto class a times W^*.
The match compression on imbalances d,-d has the nonzero spectrum
of the matched-row Gram sum_{a-b=d} P_a entrywise times conj(P_b).
This is just the product of the two restricted minor matrices on
each row. Signs from reordering a given input column cancel.

For d=0 the Gram is sum_a |P_a|^2 entrywise. At k=1,3 the diagonal
is 1/2 and off-diagonal entries 1/6. At k=2 the outside projectors
are rank one with uniform diagonal 1/6. P_1=I-P_0-P_2 has diagonal
2/3. The Gram has diagonal 1/2 and every entry at least 1/18. Since
it is stochastic, subtracting the all-ones matrix divided by 18
leaves row sums 2/3. Away from the uniform ray every eigenvalue is
at most 2/3. The k=0,4 blocks have only the uniform ray. This gives
the required flag floor 1/3 off the triplet products.

For |d|=2 only k=2 occurs and match has norm at most its trace 1/6.
Both spins vanish. For |d|=1 the two spins are doublets. At k=1,3
the row Gram has diagonal 1/4 and off-diagonal -1/12, hence norm
1/3. At k=2 it has two terms, each bounded by I/6 by replacing
P_1 with I in the positive Schur product. Hence 3F >= 2I. Now
X=S^z-d/4. On parallel spins the right side of (3) is 13/16.
On antiparallel spins its diagonals are 17/16 and 25/16 with
off-diagonal -1/2, so its maximum is 21/16+sqrt(5)/4 < 2.
This finishes (3) without a postselection or triplet assumption.

Finite tests with persistent apparatus memory
----------------------------------------------
Precommit to B disjoint windows of 2m starts and one secret pair in
each window. Draw fresh choices after emission and never re-use a
site. The apparatus may adapt between windows and stay entangled
with earlier records. The null is a closed source of width at most D.
The alternative has zero ideal flags conditional on every history,
for example an externally maintained common phase. Stationary
marginals alone do not imply this alternative.

Record 1 for a mismatch OR a declared loss of the selected probe.
Missing whole windows count as 1 as well. Keep every start. Let eps
bound the conditional probability of any unreported alteration of
this binary readout, including source-routing or calibration errors.
Equivalently use a uniform bound on the shift in this outcome's
probability from the ideal effect. Let ell bound conditional declared
loss under the alternative. No fair sampling is needed. Then the null
conditional probability is at least p-eps for any certified p in (2).
The alternative's is at most eps+ell. The robust binary separation
condition p>2 eps+ell is sharp given only these probability intervals.
Use the measured rate of lost probes only with a justified independent
calibration guarantee, not as a per-history bound inferred after use.
Hidden loss of charge before the output boundary is an extra reservoir
and changes the physical null.

Reject the closed model for a SMALL count of ones. The lower tail
under the null is at most the binomial tail at p-eps, by coupling
each conditional Bernoulli choice with a fresh uniform draw. The
upper tail under the stated alternative is bounded at eps+ell. The
two extremal Bernoulli laws attain these count bounds. The fixed
plans below use integer arithmetic. There is no overlapping-window
independence assumption or optional stopping.

For a moment-based variant let Z=3 flag + the spectator product above
in [-1,4]. Assign a spoiled trial 4. If a conditional undetected
corruption probability eps covers this whole trial then
E[Z | history] >= 1-(1+1/m)c-5 eps. A fixed-B lower deviation t
from that floor has probability at most exp(-2 B t^2/25), by the
bounded-variable exponential inequality applied conditionally and
iterated. Any calibration failure probability must be added to the
stated test risk. The binary test avoids measuring the spectators.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import comb, cos, pi, sqrt

import numpy as np


def optics():
    """Independent check of the full eight-mode operator on both sites."""
    r = np.exp(2j*pi/3)
    u = np.array([[sqrt(3), 0, sqrt(3), 0],
                  [1, sqrt(2), -1, sqrt(2)],
                  [1, sqrt(2)*r, -1, sqrt(2)*r**2],
                  [1, sqrt(2)*r**2, -1, sqrt(2)*r]], complex)/sqrt(6)
    mixer = np.zeros((8, 8), complex)
    mixer[:4, [0, 1, 4, 5]] = u
    mixer[4:, [2, 3, 6, 7]] = u.conj()
    accept = np.zeros((16, 256), complex)
    for k in range(5):
        for row in combinations(range(4), k):
            out = row + tuple(i+4 for i in row)
            for col in combinations(range(8), 2*k):
                accept[sum(1 << i for i in row), sum(1 << i for i in col)] = (
                    np.linalg.det(mixer[np.ix_(out, col)]))
    np.testing.assert_allclose(accept @ accept.conj().T, np.eye(16), atol=1e-13)
    d = np.array([(i & 3).bit_count()-(i >> 2).bit_count() for i in range(16)])
    imbalance = np.repeat(d, 16)
    match = accept.conj().T @ accept
    mean = np.zeros_like(match)
    for h in range(5):
        phase = np.exp(2j*pi*h*imbalance/5)
        mean += phase.conj()[:, None]*match*phase[None, :]/5
    np.testing.assert_allclose(mean, match*(imbalance[:, None] == imbalance), atol=1e-13)
    charge = np.array([((i & 3).bit_count()+3*(i >> 2).bit_count())/4-1
                       for i in range(16)])
    creators = np.zeros((4, 16, 16))
    for port in range(4):
        bit = 1 << port
        for i in range(16):
            if not i & bit:
                creators[port, i+bit, i] = (-1)**(i & (bit-1)).bit_count()
    up = creators[0] @ creators[2] + creators[1] @ creators[3]
    transverse = np.kron(up, up.T)
    eye = np.eye(256)
    flag = eye-mean
    rhs = eye-np.diag(np.kron(charge, charge))-(transverse+transverse.T)/2
    assert np.linalg.eigvalsh(3*flag-rhs)[0] > -1e-12
    # The triplet-product singlet forces the local coefficient three.
    assert np.linalg.eigvalsh(2.999*flag-rhs)[0] < -0.00099
    return np.linalg.eigvalsh(flag)


def floor_probability(D, m):
    """Rational lower bound. cos is decreasing and its degree-four Taylor
    polynomial is an upper bound on [0,pi/2] by the alternating series.
    """
    t = Q(314159, 100000*(D+2))
    upper = 1-t*t/2+t**4/24 if D else Q(0)
    value = (1-Q(m+1, m)*upper-Q(D*D, 4*m*m))/3
    return max(0, value*1000000//1)


def jacobi_check(D, m):
    """Check the collective operator bound on the paired code for m>=D.

    For each starting charge e and whole excess t take maximal left and
    right spins m. A smaller spin gives a principal interval with smaller
    nonnegative neighboring couplings, hence cannot raise the top
    eigenvalue by the absolute-value Rayleigh quotient. This relaxation
    ignores the intermediate charge constraints within each half.
    """
    top = -np.inf
    for e in range(D+1):
        for total in range(e-D, e+1):
            x = np.arange(e-D, e+1)
            y = total-x
            off = np.sqrt((m-x[:-1])*(m+x[:-1]+1.)*(m+y[:-1])*(m-y[:-1]+1.))/2
            mat = np.diag(x*y)+np.diag(off, 1)+np.diag(off, -1)
            top = max(top, np.linalg.eigvalsh(mat)[-1])
    certified = floor_probability(D, m)/1e6
    assert top <= D**2/4+m*(m+1)*cos(pi/(D+2))+1e-10
    assert certified <= (1-top/m**2)/3+1e-12
    return max(0., (1-top/m**2)/3)


def plan(p, error, loss, limit=2500):
    """All probabilities in millionths. Reject at flag count <= k.
    For each k seek the smallest B with null risk at most 1/20.
    The alternative miss risk increases with B for fixed k.
    """
    scale = 1000000
    low, high = error+loss, p-error
    assert 0 <= low < high <= scale
    def lower(n, k, prob):
        return sum(comb(n, j)*prob**j*(scale-prob)**(n-j) for j in range(k+1))
    n = 1
    for k in range(limit):
        n = max(n, k+1)
        while n <= limit and 20*lower(n, k, high) > scale**n:
            n += 1
        if n > limit:
            raise ValueError("search limit too small")
        denom = scale**n
        miss = denom-lower(n, k, low)
        if 20*miss <= denom:
            return n, k, lower(n, k, high)/denom, miss/denom
    raise ValueError("search limit too small")


if __name__ == "__main__":
    spectrum = optics()
    assert np.count_nonzero(spectrum < 1e-10) == 5
    print("Five settings, 256-dimensional flag inequality checked. Kernel dimension 5.")
    for d in range(8):
        for length in range(max(1, d), 20):
            jacobi_check(d, length)
    print("D  m   flag floor   spin check   eps     loss    windows   starts   k    null risk   miss risk")
    for d, length, eps, lost in [(1, 3, 0, 0), (2, 8, 0, 0), (4, 24, 0, 0),
                                 (8, 64, 0, 0), (2, 8, 2500, 5000),
                                 (4, 24, 2500, 5000)]:
        p = floor_probability(d, length)
        spin = jacobi_check(d, length)
        b, k, alpha, beta = plan(p, eps, lost)
        print(f"{d:<2} {length:<3} {p/1e6:10.6f} {spin:12.6f} {eps/1e6:7.4f} "
              f"{lost/1e6:7.4f} {b:8} {2*b*length:8} {k:3} {alpha:11.7f} {beta:11.7f}")
