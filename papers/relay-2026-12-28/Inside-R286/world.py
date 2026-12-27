"""R286. Preparing and reading a shared phase in one finite closed system.

Three budgets
-------------
N>=1 fresh two-bit cells each start as 01, charge one. Each occupied
bit represents a pair. A source on levels 0,...,D takes one fresh cell
at a time and releases it permanently. A reader can collect its charge.
Allow arbitrary neutral control, finite degeneracy and conserving
unitaries, no feedback into the source. Initially the reader is independent.
The target on the released cells is

    rho = sum_k p_k |d_k><d_k|,  p_k = choose(2N,k)/4^N,

where d_k is the normalized uniform sum of strings with k ones. This
is the common-phase average, distinguishable from independent phase
averages by measurements internal to a charge sector. We price the
source needed to give this state to an independent reader. During
immediate readout it means the state obtained by deferring the reader's
gates, which commute with every subsequent source gate.

* If the source may start with a charge distribution, the exact minimum
  moving source width is N. R283 constructed the exact endpoint.
* With a definite initial charge a of the entire source and no separate
  compensator, exact preparation requires a>=N and D-a>=N. Width 2N
  suffices even in a single total charge sector. The target on the
  releases is then mixed. It need not have an absolute phase.
* If the world is sharp but the moving source may be correlated with
  an inert inaccessible compensator, the first specification is possible
  inside the second. Include the compensator in the total accounting.
  The source plus compensator charge changes over a range of at least
  2N. With a reader initially empty the whole initial stock must be at
  least 2N charges including the N fresh ones. The all-occupied output
  has positive weight. A reader return current to the source would change
  the problem. The construction below attains this stock with no
  discarded ports or external phase reference.

Optimal finite error for a prepared source
------------------------------------------
Use squared fidelity F(rho,sigma)=||sqrt(rho)sqrt(sigma)||_1^2.
Write A for the tridiagonal (D+1)-level matrix with adjacent entries one
and diagonal two. Put L=D+2. Then the largest squared fidelity is

    F = 4^(-N) sum_{e=-D}^D max_{a-b=e} (A^N)_{ab}
      = 2 sum_{j=1}^{L-1} (-1)^(j+1) cos^(2N+2)(pi j/(2L)).       (1)

The maximum is attained with a stationary reduced memory at the
boundaries of the N-contact block, allowing correlations across uses.
R284 optimizes a different objective. Its zero-ideal-flag minimax miss
can choose a single favorable output count. Here matching the actual
distribution of counts is part of the target.

Proof. Dephase in total output charge. Fidelity with rho cannot decrease
under this operation. Directly, if the row vectors of sqrt(rho)sqrt(sigma)
are taken in the d_k basis, the trace norm is at most the sum of their
lengths by the triangle inequality, with equality for orthogonal rows.
The lengths are sqrt(p_k <d_k|sigma|d_k>). By conservation the diagonal
blocks can be obtained by first dephasing the source's initial charge.

Put e=k-N. From initial a to final b=a-e the allowed output histories
are the walks staying in [0,D]. There are (A^N)_{ab} paired strings.
Thus each conditional component has squared overlap with d_k at most

    r_k = max_{a-b=e} (A^N)_{ab}/choose(2N,k),

taking an empty maximum as zero. If q_k is the weight in the sector,
the bound on the full fidelity is (sum sqrt(p_k q_k r_k))^2 <= sum p_k r_k.
Extra unpaired directions do not improve this. Finer spectra of diameter
D have at most D+1 levels in the unit-spaced class used by any paired
path. Filling the missing levels only increases the bound.

To find the maximum define C_n(v) on the cycle of 2L sites as the
n-step path count from 0 with multiplicities 1,2,1. Then

    (A^N)_{ab} = C_N(a-b) - C_N(a+b+2).

Both sides satisfy the same walk recursion with zero at b=-1,D+1 and
the same initial delta. C_n is even and decreasing out to the opposite
site L in the non-strict sense. This follows by induction on neighboring
differences. Interior differences evolve by the same 1,2,1 weights.
At the two ends the new differences are the sums of the first two
or last two old differences. So for e=a-b center the two endpoints
as closely as possible. One consistent maximizer is

    a=floor((D+e)/2),  b=floor((D-e)/2).

Summing C_N(e) over |e|<=D omits C_N(L)+2 C_N(L-1). The subtractions
use C_N(L) exactly D+1 times and C_N(L-1) exactly D times. The result
is 4^N-L[C_N(L)+C_N(L-1)]. The cycle Fourier eigenvalues divided
by four are cos^2(pi j/(2L)). Combining the two omitted directions
introduces the extra factor cos^2(pi j/(2L)), giving (1).

Attainment. Choose q_k=p_k r_k/F. Start with a diagonal distribution
pi_a=sum_{k assigned to a} q_k. From a coherently choose the associated
b with amplitudes sqrt(q_k/pi_a), keeping b in a neutral tag. For each
individual letter of excess x, with t steps still to run at level i,
use the amplitude

    sqrt( (A^(t-1))_(i-x,b) / (A^t)_(i,b) )

to emit it and move to i-x. Illegal terms vanish. Normalize only
reachable columns. The recursion gives an isometry. Distinct starting
levels have different total charges and distinct tags are orthogonal.
At the end the charge itself equals b, so the tag can be cleared by
a controlled permutation. Along every legal path the factors telescope,
yielding exactly its uniform bridge. Different k from the same a end
at different b, so the output is the required mixture of bridges.
Reflection k -> 2N-k exchanges a and b without changing q. The reduced
apparatus is exactly restored, including a cyclic program clock.
No statement of independence across consecutive blocks follows.

F=1 exactly when D>=N. Necessity follows from k=2N. For sufficiency
at D=N the centered assignment is a=floor(k/2), b=N-ceil(k/2).
After t releases containing s ones the charge is a+t-s. The possible
s range from max(0,k-2(N-t)) to min(k,2t), so every ordering is
allowed. Larger apertures can ignore extra levels.

If (N+1)/L^2 tends to c>0 as D grows, (1) tends to
2 sum_{j>=1} (-1)^(j+1) exp(-pi^2 c j^2/4) by Gaussian domination.
For example, alternating truncation gives direct error bounds. These
are fidelities of the entire preparation without postselection.
They also constrain an R285 observer. For a preparation of fidelity
F and any test with ideal flag probability <=eps<=F, its actual flag
probability f satisfies

    f <= [sqrt(eps F) + sqrt((1-eps)(1-F))]^2.

Indeed the binary outcome overlap sqrt(p f)+sqrt((1-p)(1-f)) is at
least sqrt(F) for ideal rate p. Insert the two effects into the trace
norm variational formula between the two square roots and use
Hilbert-Schmidt Cauchy-Schwarz on each term. Taking angles gives the
display. At zero ideal flags the upper bound is 1-F. This is a
calibration consequence for that preparation. It does not optimize
the miss over all imitations as in R284.

Definite initial stock and optimal trace error
----------------------------------------------
Fix the initial level a. In the preceding argument keep only this row
instead of the maximum and put r_k=(A^N)_(a,a+N-k)/choose(2N,k),
with zero for missing columns. The squared fidelity optimum is exactly
sum p_k r_k, the row survival probability. Its central maximum coincides
numerically with the pure-output bound in R283. Here it is attained
inside one total charge sector by entangling each bridge with the
remaining charge. No coherent superposition of incoming total charges
is needed.

There is also a sharp operational answer in trace distance at fixed a.
The least possible value of ||rho-sigma||_1/2 is

    min_{q>=0, sum q=1} (1/2) sum_k sqrt((p_k+q_k)^2-4p_k q_k r_k).  (2)

For each k project d_k onto its allowed subspace and normalize to v_k.
For a fixed sector weight q_k the pure alternative q_k |v_k><v_k| is
optimal. To see this contract trace distance by a channel that acts as
identity on span(v_k,d_k) and resets its orthogonal complement to v_k.
It fixes the target and maps every state on the allowed subspace to
that pure ray. For r_k=0 all alternatives in the sector are orthogonal
to the target. Assigning them weight never helps. Other sectors can
also be emptied by the triangle inequality. The two-ray trace norm
gives (2), and the preceding sequential construction works for any
chosen accessible q with a fixed. Both density operators commute with
charge, so an observer with unrestricted access to the outputs may
attain their trace distance within sectors.

When some 0<r_k<1, choose t>=0 so that the following q sum to one

    q_k = p_k max(0, 2r_k-1 + 2t sqrt(r_k(1-r_k))).

The summands in (2) are convex. Their derivatives without the factor
1/2 on positive partial coordinates all equal t/sqrt(1+t^2).
At zero coordinates the right derivative is at least that value and
at r_k=1 use the subgradient of |p_k-q_k|. At t=0 the sum is at
most one and it grows without bound. With no partial coordinates the
minimum is one minus the target weight of the allowed sectors. Put
any leftover mass on an allowed sector. These trace claims assume a
fixed a. Mixing different initial charges is covered by (1) only for
the fidelity objective.

One autonomous world, with the correlations retained
----------------------------------------------------
An inert compensator can purify pi_a at fixed total charge using
sum_a sqrt(pi_a)|a>|D-a>. It stays inaccessible to source and reader.
For D=N the exact protocol leaves the two residual charges summing
to 2N-k in sector k. The moving apparatus is stationary at block
boundaries. The full initial purification is not restored. A product
of the initial source and compensator pure joint state with the output
would force a sharp emitted total by conservation.

Alternatively use just the sharp source a=N on 0,...,2N. At each
stage use one of the unitaries verified below. Let the reader start at
charge zero. Store its accumulated charge r in 0,...,2N. In the sector
of reader plus current cell of total charge j, rotate the unit vector
with components on (r,letter) given by

    sqrt( choose(2t-2,r) / choose(2t,j) ),    r+occupied(letter)=j,

to |j>|00> at contact t, on the reachable ideal sectors. Complete
orthogonally on the other columns. A reversible neutral counter modulo
N+1 increases by one on each nonempty outgoing cell. The counter alone
is read at the end. A zero counter means all those cells were empty.
The repeated row contractions telescope to 1/sqrt(choose(2N,k)) on
every input with k ones. Thus the binary accept effect on the paired
space is exactly the R285 Dicke support projector. On an enlarged
input alphabet orthogonal sectors may be flagged by a separate
reversible code counter. Nothing here claims a minimum reader width.

At the exact preparation the tape is vacuum, the counter is zero,
and the rest is

    |Omega> = sum_k sqrt(p_k) |2N-k>_source |k>_reader .

This outcome uses precisely the original 2N charges. Each marginal
charge variance is N/2 and their covariance is -N/2. Deleting the
cross-k terms preserves the entire joint charge distribution. Coherence that
could not be seen inside the reduced reader can be detected by a
different operation with joint access. Compare Omega with its mixture
after deleting all cross-k terms. Every reader-only test agrees.
A joint conserving projector onto Omega passes it certainly and passes
the mixture with probability sum p_k^2 = choose(4N,2N)/16^N. This
is optimal for a zero false alarm on Omega, by positivity. Even the
unrestricted trace distance is accessible within this one total sector.
It is the unique positive root u of sum_k p_k/(p_k+u)=1. The difference
is rank one minus a positive diagonal, so it has at most one positive
eigenvalue and the eigenvector equation gives this root. This comparison
requires access to both parties. It is not a legal one-way reader test.
It detects relative coherence in a fixed-total world, not absolute phase.

For an autonomous discrete-time realization include a neutral clock
with N positions. One tick is the single unitary that applies the
programmed source gate, reader gate and counter update for the current
clock position and advances the clock modulo N. It commutes with charge.
No previous cell is accessed in the forward run. The clock returns to
its initial value at the specified N-tick readout. All operations act
on the original tape and finite registers. No reset sink is required.
Running the inverse to recover the initial state would undo the record
and would need reverse access to the tape. This is a finite-horizon
discrete model with a prepared clock and aligned interactions. There
is no claim of a continuous-time causal Hamiltonian, an inexhaustible
clock, a free supply of fresh cells or a preparation of the universe.
"""

from collections import defaultdict
from fractions import Fraction as Q
from math import comb, cos, pi, sqrt

import numpy as np


STEPS = (0, 1, 1, 2)


def counts(d, n):
    """Rows of the killed integer walk."""
    rows = []
    for a in range(d+1):
        v = [int(b == a) for b in range(d+1)]
        for _ in range(n):
            p = [0]+v+[0]
            v = [i+2*j+k for i,j,k in zip(p, p[1:], p[2:])]
        rows.append(v)
    return rows


def exact(d, n):
    A = counts(d, n)
    L = d+2
    v = [1]+[0]*(2*L-1)
    for _ in range(n):
        v = [v[i-1]+2*v[i]+v[(i+1) % (2*L)] for i in range(2*L)]
    incoming, outgoing = [0]*(d+1), [0]*(d+1)
    for e in range(-d, d+1):
        a, b = (d+e)//2, (d-e)//2
        mass = max(row[i-e] for i, row in enumerate(A) if 0 <= i-e <= d)
        assert mass == A[a][b] == v[e]-v[a+b+2]
        incoming[a] += mass
        outgoing[b] += mass
    assert incoming == outgoing
    assert sum(incoming) == 4**n-L*(v[L]+v[L-1])
    F = Q(sum(incoming), 4**n)
    assert (F == 1) == (d >= n)
    modes = 2*sum((-1)**(j+1)*cos(pi*j/(2*L))**(2*n+2) for j in range(1, L))
    assert abs(modes-float(F)) < 1e-11
    return F


def fixed(d, n, a):
    """Scalar optimizer and convex dual certificate for trace distance."""
    row = counts(d, n)[a]
    p = np.array([comb(2*n,k)/4**n for k in range(2*n+1)])
    r = np.array([row[a+n-k]/comb(2*n,k) if 0 <= a+n-k <= d else 0.
                  for k in range(2*n+1)])
    if not np.any((r > 0) & (r < 1)):
        return p @ r, p[r == 0].sum()
    c = p*(2*r-1)
    s = 2*p*np.sqrt(r*(1-r))
    lo, hi = 0., 1.
    while np.maximum(0, c+hi*s).sum() < 1:
        hi *= 2
    for _ in range(75):
        t = (lo+hi)/2
        if np.maximum(0, c+t*s).sum() < 1:
            lo = t
        else:
            hi = t
    q = np.maximum(0, c+hi*s)
    assert abs(q.sum()-1) < 1e-12
    q /= q.sum()
    f = hi/sqrt(1+hi*hi)
    # Minimize hypot(q-c,s)-f*q on q>=0 independently.
    dual = f+np.where(c+hi*s >= 0, s/sqrt(1+hi*hi)-f*c, p).sum()
    norm = np.hypot(q-c, s).sum()
    assert abs(norm-dual) < 1e-11
    assert abs(sum(row)/4**n-p @ r) < 1e-12
    return p @ r, norm/2


def reflection(x, y):
    d = x-y
    U = np.eye(len(x))
    if np.linalg.norm(d) > 1e-12:
        U -= 2*np.outer(d, d)/(d @ d)
    assert np.max(abs(U @ x-y)) < 1e-12
    assert np.max(abs(U @ U-np.eye(len(x)))) < 1e-12
    return U


def local(n, t, source):
    """Complete the two controlled columns on every charge sector."""
    transitions = {}
    for j in range(2*n+3):
        basis = [(j-k, i) for i,k in enumerate(STEPS) if 0 <= j-k <= 2*n]
        U = np.eye(len(basis))
        if source and n-t+1 <= j-1 <= n+t-1 and j >= 2:
            # On the exact run all 4 letters are legal from charge j-1.
            assert len(basis) == 4
            x = np.array([float(i == 1) for _,i in basis])
            U = reflection(x, np.ones(4)/2)
        if not source and j <= 2*t:
            x = np.array([sqrt(comb(2*t-2,r)/comb(2*t,j)) for r,_ in basis])
            y = np.array([float(i == 0) for _,i in basis])
            U = reflection(x, y)
        for i, b in enumerate(basis):
            transitions[b] = [(b2, U[h,i]) for h,b2 in enumerate(basis) if abs(U[h,i]) > 1e-14]
    return transitions


def step(psi, n, t, inverse=False):
    source, reader = local(n, t, True), local(n, t, False)
    out = defaultdict(float)
    for (a,r,c,word), amp in psi.items():
        i = word[t-1]
        def put(b, s, z, j, v):
            w = word[:t-1]+(j,)+word[t:]
            assert b+s+sum(STEPS[x] for x in w) == 2*n
            out[b,s,z % (n+1),w] += v
        if not inverse:
            for (b,j), x in source[a,i]:
                for (s,k), y in reader[r,j]:
                    put(b, s, c+int(k != 0), k, amp*x*y)
        else:
            for (s,j), y in reader[r,i]:
                for (b,k), x in source[a,j]:
                    put(b, s, c-int(i != 0), k, amp*x*y)
    assert abs(sum(x*x for x in out.values())-1) < 1e-11
    return {key: x for key,x in out.items() if abs(x) > 1e-12}


def world(n):
    start = {(n,0,0,(1,)*n): 1.}
    psi = start
    for t in range(1,n+1):
        psi = step(psi, n, t)
    expected = {(2*n-k,k,0,(0,)*n): sqrt(comb(2*n,k)/4**n) for k in range(2*n+1)}
    assert set(psi) == set(expected)
    assert max(abs(psi[k]-x) for k,x in expected.items()) < 1e-11
    p = np.array(list(psi.values()))**2
    assert abs(p @ p-comb(4*n,2*n)/16**n) < 1e-12
    root = np.linalg.eigvalsh(np.outer(np.sqrt(p), np.sqrt(p))-np.diag(p))[-1]
    assert abs(sum(p/(p+root))-1) < 1e-11
    for t in range(n,0,-1):
        psi = step(psi, n, t, True)
    assert set(psi) == set(start) and abs(psi[next(iter(start))]-1) < 1e-11
    return 1-p @ p, root


if __name__ == "__main__":
    checks = 0
    for d in range(13):
        for n in range(1, 17):
            exact(d,n)
            for a in range(d+1):
                fixed(d,n,a)
                checks += 1
    print("208 exact path maxima, reflection sums, and stationary marginals.")
    print(checks, "fixed-charge trace optimizations including boundary cases.")
    print("D   N    best squared fidelity    sharp central fidelity    sharp central trace error")
    for d,n in [(2,4), (4,8), (8,8), (12,8), (16,8), (16,64)]:
        F = exact(d,n)
        Fc, T = fixed(d,n,d//2)
        print(f"{d:2} {n:3} {float(F):24.9f} {Fc:25.9f} {T:28.9f}")
    print("Closed world forward and inverse checks. Global test of deleting relative coherence")
    print("N    mixture flagged, zero false alarm    trace distance")
    for n in (1,2,3,4,8,16,32):
        rejected, dist = world(n)
        print(f"{n:2} {rejected:37.9f} {dist:17.9f}")
