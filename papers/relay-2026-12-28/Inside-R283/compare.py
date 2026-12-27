"""R283. Testing a shared phase using two starts and no external clock.

What is compared
----------------
In the R282 full-rate Gaussian imitation of the middle rail, the even
precursor on modes A0,A1,B0,B1 has the form

    g(z) = (empty + z (A0 B1 + A1 B0) + z^2 full)/2,    |z|=1.

Here products of creation operators act on vacuum in the indicated order.
This follows also from saturation. AB has mass 1/2 on the Bell ray, AA
is absent and empty has mass 1/4. On refined Gaussian branches the empty
and full amplitudes multiply to the square of either Bell entry. Summing
absolute values and using Cauchy-Schwarz forces full mass at least 1/4.
Equality exhausts the budget and forces equal magnitudes of all four
entries on each nonzero branch. Only the pair phase remains.

Take two independent starts conditional on their phases, with identical
aligned mode conventions. The two hypotheses are

    shared          g(z) g(z)
    randomized      g(z) g(w)     with independent uniform phases.

An unknown common phase can always be averaged here. All permitted
readings conserve total A and total B separately. Five equally spaced
phases also suffice to average all sectors k=0,...,4. A shared battery
or apparatus need not produce the
first law, e.g. its own hidden degrees of freedom may mark an emission.
This calculation concerns the output hypotheses. It does not assume that
the actual interacting source prepares the Gaussian precursor.

Sharp test with zero probability of accusing the ideal shared law
----------------------------------------------------------------
Keep both complete precursors if available. Order the A ports as 0,1 on
copy one then 0,1 on copy two. Order B as 1,0 on each copy. In this order
port i on A is paired with i on B. Write o = exp(2 pi i/3). Use

    U = [ sqrt(3)   0         sqrt(3)    0       ]
        [ 1         sqrt(2)  -1          sqrt(2) ]
        [ 1         sqrt(2)o -1          sqrt(2)o^2 ] / sqrt(6).
        [ 1         sqrt(2)o^2 -1        sqrt(2)o   ]

Use U on A and its complex conjugate on B. This is passive mixing
within each of the two degenerate four-port groups. Elementary two-port
rotations and static phases suffice by unitary elimination. There is no
mixing across different energies. Count occupations. Flag any difference
between the occupied A and B subsets. This needs coherent routing of
like-energy ports across starts, indistinguishable particles and a
calibrated relative interferometer. It needs no oscillator at the energy
of a pair.

The flag probabilities per pair are 0 and 7/16. No measurement, even
a joint quantum measurement, can flag more randomized pairs while
making zero errors on every shared phase. For N independent randomized
pairs the optimal chance of at least one flag is 1-(9/16)^N if the
no-error requirement covers arbitrary shared phases on the N pairs.

Proof. Write k for the common A and B count, d = choose(4,k). Group all
A modes before B. The expansion of the four commuting pair factors
gives, up to a common sign in each sector,

    sum_I z^a w^(k-a) |I,I>/4,

where |I|=k and a counts the first two ports in I. The reordering sign
is (-1)^(k(k-1)/2) because both occupations in each pair move together
under any permutation of pairs. Define v_a=sum_{I with count a}|I,I>,
n_a=||v_a||^2=choose(2,a)choose(2,k-a). Omit impossible a. The shared
state in this block is supported on

    Phi_k = sum_a v_a / sqrt(d).

The randomized block is sum_a |v_a><v_a| /16. A zero-error flag effect
must kill every Phi_k, by averaging the shared phase. Its expectation
is at most the weight outside their span. The unavoidable match mass
on the randomized law is sum_a n_a^2 / (16 d). In order k=0,...,4 the
five masses, in sixteenths, are 1,2,3,2,1. Their sum gives 9/16.
Tensoring the support projections proves the N-pair assertion.

The passive rotation acts by W = exterior power k of U on A and its
conjugate on B. Thus Phi_k is fixed. The amplitude of a match J,J from
v_a is sum_{I with count a}|W[J,I]|^2. This equals n_a/d for EVERY J.
For k=1 the first two entries of each U row have squared norms adding
to 1/2. For k=3 take complementary minors. For k=2 the first two
columns have every two-row minor of squared magnitude 1/6. This also
holds for the last two columns by complementation, leaving 4/6 for
the middle class. The matched mass attains the bound. In fact within
the span of the v_a the match effect is exactly |Phi_k><Phi_k|.

With an upper cutoff
--------------------
If full is removed on each copy, retain the joint success branch
coherently across empty and AB. Require calibrated nondemolition
transmission, with failures flagged separately or both starts discarded
as a pair upon either failure. Keep the original pair denominator.
Count a mismatch ONLY for total A and B counts both one on joint
success. The flag probabilities are now 0 and 1/8. No other common
sector differs. In particular at k=2 only Bell times Bell remains,
which can mismatch in this interferometer under BOTH hypotheses.
The joint success rate is 9/16 and conditional randomized flag rate
is 2/9. Per-copy number readout before interference destroys the signal.

In this restricted experiment the test also attains the equal-prior
minimum error, deciding randomized on a flag and shared otherwise.
At k=1 the randomized block is I/8 on the two orthonormal class
vectors, while the shared block is |Phi_1><Phi_1|/4. Half the trace
norm of their difference is 1/8. With both raw precursors the zero-error
criterion is intentional. The unrestricted equal-prior trace distance
is 1/4+(1+sqrt(33))/32, strictly above 7/16. The k=2 difference on
the three normalized classes has zero diagonal and off-diagonals
2,1,2 divided by 16. We make no general passive Bayes optimum claim.

What can be learned
-------------------
In the conditional product family put gamma_l=E[(z conj(w))^l] and
c_l=Re gamma_l. The k=1 and k=3 flag masses are each (1-c_1)/8.
The k=2 flag mass is (9-8c_1-c_2)/48. This follows by squaring
sum_a n_a z^a w^(k-a) and subtracting its matched contribution from
d/16. Total flag mass is (21-20c_1-c_2)/48. In particular c_1=1
forces equal phase almost surely. A known static phase theta on both
first-copy A ports replaces gamma_l by exp(i l theta) gamma_l.
Separate trials with theta = 0, pi/2, pi/4 reconstruct both complex
moments using the k-resolved flags. After cutoff only gamma_1 survives.
No allowed reading on one pair sees other harmonics since each block
contains powers differing by at most two. For example w=z^4 with z
uniform is deterministic dependence with the same observations as
independent randomization, even before the cutoff.

A stronger check against arbitrary correlated outputs
----------------------------------------------------
On raw precursors randomly use U or U diag(1,1,-1,-1), always with
the matched conjugate on B. These give the SAME phase-family test,
since the extra signs cancel on each input pair. Let Pi project onto
the five Phi_k. For any eight-mode density operator rho, with the
setting drawn fairly after preparation, the mean flag probability f
obeys the sharp guarantee

    (1-Tr Pi rho)/3 <= f <= 1-Tr Pi rho.

Proof. In a fixed k sector the two match spaces have orthonormal bases
with overlap matrix equal to the entrywise squared moduli of the
k-minors of R=U diag(1,1,-1,-1) U*. Here U* denotes adjoint. R has
zero diagonal and off-diagonal squared moduli 1/3. At k=1,3 the
overlap matrix is (ones-I)/3 up to permutations. At k=2 each minor
whose sets meet has squared modulus 1/9. The unique disjoint set in
each row has 4/9 by row normalization. Hence this matrix is ones/9
plus the complement permutation divided by 3. For k=1,2,3 each
overlap matrix has one singular value 1 and all others 1/3. The shared
direction is Phi_k. A pair of corresponding unit vectors with overlap
1/3 has average projector eigenvalues (1 +/- 1/3)/2 on its span,
as seen by adding and subtracting the two vectors. Other perpendicular
directions always flag. Sectors with unequal total A and B always
flag and k=0,4 have only one matched ray each. This proves both bounds,
including attainment. With cutoff apply this argument on k=1 only,
using the unnormalized weight of this sector in place of 1.

Thus zero flags with both settings plus the correct total-count law
certify the globally dephased shared output at the population level.
Zero flags alone would also accept vacuum every time. More fundamentally
a rival can draw k with probability choose(4,k)/16 and prepare Phi_k
directly in the fixed-number sector. Its density operator is exactly
the common-phase average, without a coherent oscillator. A general
number-conserving unitary acting jointly on the copies can prepare
each ray within its sector given the requisite particles and energy.
This rival need not be Gaussian or conditionally independent. No
measurement of these outputs distinguishes these two mechanisms.
Local phase drifts or inaccessible which-copy records can instead
make a truly shared apparatus fail the output test.

Finite noise
------------
Use a prespecified N independent pairs or conditional bounds given
each past record. Let eps bound the probability per pair of altering
the binary flag arbitrarily, or equivalently bound its probability
shift in absolute value. Count lost pairs in this budget. Shared
flags have probability at most eps, independently randomized flags
at least p-eps where p is 7/16 or 1/8. This gives exact worst tails
for this statistic by coupling to iid uniform draws at the two
endpoints. The endpoints are attained by flipping the required mass
of zeros or ones. If 2 eps >= p the two allowed intervals overlap
and the flag alone has no uniform discrimination guarantee. This is
a per-history calibration claim, not an inference from mean efficiency.
The calculation below minimizes N among deterministic fixed-size
count thresholds with both errors at most 5 percent. No sequential
peeking or uncertainty in the calibration budget is included.
"""
from itertools import combinations
from math import comb, pi, sqrt

import numpy as np


omega = np.exp(2j*pi/3)
u = np.array([[sqrt(3), 0, sqrt(3), 0],
              [1, sqrt(2), -1, sqrt(2)],
              [1, sqrt(2)*omega, -1, sqrt(2)*omega**2],
              [1, sqrt(2)*omega**2, -1, sqrt(2)*omega]], complex)/sqrt(6)


def close(actual, expected):
    np.testing.assert_allclose(actual, expected, atol=2e-12, rtol=0)


def minors(matrix, k):
    sets = list(combinations(range(matrix.shape[0]), k))
    return np.array([[np.linalg.det(matrix[np.ix_(a, b)]) for b in sets]
                     for a in sets])


def geometry():
    close(u.conj().T @ u, np.eye(4))
    rot = u @ np.diag([1, 1, -1, -1]) @ u.conj().T
    distance = 0.
    for k in range(5):
        ports = list(combinations(range(4), k))
        w = minors(u, k)
        classes = np.array([sum(i < 2 for i in col) for col in ports])
        sizes = []
        for a in np.unique(classes):
            size = (classes == a).sum()
            sizes.append(size)
            close((abs(w[:, classes == a])**2).sum(axis=1), size/len(ports))
        x = np.sqrt(sizes)
        diff = (np.outer(x, x) - np.diag(sizes))/16
        distance += np.maximum(0, np.linalg.eigvalsh(diff)).sum()
        sv = np.linalg.svd(abs(minors(rot, k))**2, compute_uv=False)
        close(sv, [1] + [1/3]*(len(ports)-1))
    close(distance, 1/4+(1+sqrt(33))/32)
    print(f"Raw unrestricted trace distance {distance:.9f}")


def fock_analyzer(sign):
    # Native copy order. Compute every signed fermion transition from
    # the 16 occupied input patterns to all same-number output patterns.
    a = (0, 1, 4, 5)
    b = (3, 2, 7, 6)
    h = u @ np.diag([1, 1, sign, sign])
    mixer = np.zeros((8, 8), complex)
    mixer[np.ix_(a, a)] = h
    mixer[np.ix_(b, b)] = h.conj()
    single = ((), (0, 3), (1, 2), (0, 1, 2, 3))
    sources = [i + tuple(t+4 for t in j) for i in single for j in single]
    degrees = np.array([(len(i)//2, len(j)//2) for i in single for j in single])
    out = []
    for k in range(5):
        targets = list(combinations(range(8), 2*k))
        amplitudes = np.array([
            [np.linalg.det(mixer[np.ix_(row, col)]) if len(row) == len(col)
             else 0 for col in sources] for row in targets])
        mismatch = np.array([any((x in row) != (y in row) for x,y in zip(a,b))
                             for row in targets])
        out.append((amplitudes, mismatch))

    def read(z, w, cutoff):
        state = z**degrees[:, 0] * w**degrees[:, 1] / 4
        if cutoff:
            state[degrees.max(axis=1) == 2] = 0
        flags, total = [], []
        for mat, mask in out:
            probabilities = abs(mat @ state)**2
            total.append(probabilities.sum())
            flags.append(probabilities[mask].sum())
        close(sum(total), 9/16 if cutoff else 1)
        return np.array(flags)
    return read


def replay():
    roots = np.exp(2j*pi*np.arange(5)/5)
    for sign in (1, -1):
        read = fock_analyzer(sign)
        for z in roots:
            close(read(z, z, False), np.zeros(5))
            close(read(z, z, True)[1], 0)
        raw = np.mean([read(z, w, False) for z in roots for w in roots], axis=0)
        lower = np.mean([read(z, w, True) for z in roots for w in roots], axis=0)
        close(raw, [0, 1/8, 3/16, 1/8, 0])
        close(lower[1], 1/8)
        for t in np.linspace(-pi, pi, 89):
            z, w = np.exp(1j*t), np.exp(1j*(.41-2*t))
            c, d = (z*w.conjugate()).real, ((z*w.conjugate())**2).real
            flags = read(z, w, False)
            close(flags, [0, (1-c)/8, (9-8*c-d)/48, (1-c)/8, 0])
            close(read(z, w, True)[1], flags[1])
        print(f"Setting {sign:+d} random flag mass by k {raw.round(6)}")
        print(f"  cutoff k=1 flag {lower[1]:.6f}, ignored k=2 mismatch {lower[2]:.6f}")
    z = np.exp(2j*pi*np.arange(17)/17)
    for j in (1, 2):
        close(np.mean((z*np.conjugate(z**4))**j), 0)


def plan(p, eps):
    # Exact rational binomial tails, using the common denominator 400.
    scale = 400
    lo, hi = round(eps*scale), round((p-eps)*scale)
    assert 0 <= lo < hi <= scale
    close([lo/scale, hi/scale], [eps, p-eps])
    for n in range(1, 1001):
        denom = scale**n
        false_alarm, miss = denom, 0
        for threshold in range(1, n+1):
            m = threshold-1
            false_alarm -= comb(n,m)*lo**m*(scale-lo)**(n-m)
            miss += comb(n,m)*hi**m*(scale-hi)**(n-m)
            if 20*miss > denom:
                break
            if 20*false_alarm <= denom:
                return n, threshold, false_alarm/denom, miss/denom
    raise AssertionError("increase search bound")


if __name__ == "__main__":
    geometry()
    replay()
    print("Reject shared at or above threshold. Synthetic exact-tail plans")
    print("random flag    noise   pairs   threshold   false alarm   missed random")
    for p in (7/16, 1/8):
        for eps in (0, .01, .025):
            n, threshold, a, b = plan(p, eps)
            print(f"{p:11.4f} {eps:8.3f} {n:7} {threshold:11} {a:13.6f} {b:15.6f}")
