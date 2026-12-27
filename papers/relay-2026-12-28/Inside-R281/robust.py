"""R281. A pair witness with unknown axes, and two different prices of a violation.

This is a conditional mathematical test and a synthetic replay. It applies to
ordinary qubit measurements on the two occupied doublets. No physical mode
identification or experimental calibration is supplied here.

1. What is trusted
------------------
As in R280 Pairing, normalize on the common accepted sample. On the four
remaining fermionic modes A0,A1,B0,B1 let a,b,c,d be the masses of AA, BB,
empty and full. Write r=1-a-b-c-d for the AB mass. The free class G is the
convex hull of pure even fermionic Gaussian states of these four modes.
Both side pairs (a,b) and (c,d) must be kept. Settling Gaussianity of this
sample does not settle what produced it. Unmeasured records may purify any
state. A coherent projection onto the AB sector before the experiment can
change the rival class. Occupation selection must be trusted.

Choose j=1,2,3 uniformly and independently AFTER preparation. In AB measure
two local two-outcome projective qubit observables A_j,B_j with outcomes
+/-1. Unknown coherent rotations on either side and unknown offsets of
individual axes are allowed. Each local triple of Bloch unit vectors has
absolute pairwise dot products <= k, with a certified 0<=k<1. Include any
chosen sign flips in B_j. The axes need no shared coordinate system. In a
calibrated qubit a projective + preparation on one axis followed by a second
axis has plus probability (1+dot)/2. Certifying axes by this route requires
the eigenstate preparations and the qubit model themselves to be trusted.
The conclusions do not cover extra quantum wires in the local measurements,
unaccounted setting-dependent loss, arbitrary logical leakage, or a setting
communicated to the source before it fixes its state and both triples.

Take the population statistic

    S = sum_j E[1_AB times product of signs | j].

Let beta=1+2k, V=(S-beta*r)/(3-beta), Q=sqrt(a*b)+sqrt(c*d).
No division by the rare-event probability r is needed. Define

    Lambda = max(0,V-2Q),
    Z(x,y) = V - x*a - b/x - y*c - d/y,           x,y>0,
    M(x,y) = max(x,1/x,y,1/y),
    Delta = sup_{x,y>0} max(0,Z(x,y))/(1+M(x,y)).

Among all states and triples compatible with the counts, k and S>=0,
Lambda is exactly the LEAST weight of an arbitrary part in a decomposition
into G plus that part. Delta is exactly the LEAST trace distance to G,
using half the trace norm. The optimizers of these two data problems can
be taken to be the same state. Both lower bounds hold for signed S as
well. Here and below the weight bound is an inference from limited data.
A pure state outside G can have actual arbitrary weight one while lying
very close to G. Do not substitute its actual weight for Lambda.

2. Removing the unknown frames
------------------------------
The product score operator T=sum_j A_j tensor B_j has coefficient matrix
F=A B^T where A,B have the respective Bloch vectors as columns. Their
Gram matrices have top eigenvalue <=1+2k by the row sum bound. Thus
||F||<=beta. Proper rotations on both sides diagonalize F up to signs
and are implemented by local unitaries. In that basis the four Bell
vectors diagonalize T. Any two Bell eigenvalues sum to plus or minus
twice one signed singular value since their three sign patterns agree
in one slot and disagree in two. Therefore the top eigenvalue t<=3 and
the second eigenvalue is <=2 beta-t.

Take a top Bell projector P in those local coordinates. For
g=max(0,t-beta)/(3-beta) in [0,1] one has on AB

    (T-beta I)/(3-beta) <= g(2P-I).

This operator step controls arbitrary mixtures and correlations with
unread registers. It only uses a trusted upper bound on the within-arm
axis overlaps. It is sharp. Choose A with Gram diagonal one and all
off-diagonals k, arranging its principal axis along Z. Reflect each
column across the XZ plane to obtain B. Then T has coefficients
(1-k,-(1-k),1+2k). Its leading Bell vectors Phi+ and Phi- have
eigenvalues 3 and 2 beta-3. Their two-dimensional span thus realizes
the linear envelope, including at k=0 with a degenerate second eigenvalue.

3. Lower bounds and explicit completion
---------------------------------------
The four-mode fact used in R280 follows by writing the amplitudes of a
pure even state as w,u,m_00,m_01,m_10,m_11,v,z in the sector order
empty, AA, AB, BB, full. The Gaussian equation is w z = u v - det m.
At nonzero w this is the expansion of the pair-creation exponential
with its skew coefficients equal to the two-particle amplitudes divided
by w. A pure even Gaussian with zero vacuum overlap has a filled orbital
from a purely creating annihilator, hence det m = u v. Conversely, at
w=0 this equation says the two-particle wedge is simple. Fill its two
orbitals, adding a vacuum-plus-pair state on the remaining two. A pure
full sector is already a determinant. See S. Bravyi on Gaussian modes,
https://arxiv.org/abs/quant-ph/0404180 and M. Oszmaniec et al. on four
modes, https://arxiv.org/abs/1406.1577. No priority claim is made.

For any pure AB amplitude m with singular values h1,h2, its expectation
of 2P-I is at most (h1+h2)^2-h1^2-h2^2 = 2|det m| by Schmidt alignment.
Hence the observable H = g(2P-I) on AB and zero on side sectors has
expectation <=2Q on G, by the triangle and Cauchy-Schwarz inequalities.
The same holds for subnormalized components. On an arbitrary component
it is at most the component's mass. Its measured lower bound is V. Since
the Gaussian part cannot use more side mass than is observed, Lambda
follows. Equivalently sup Z=V-2Q by the arithmetic-geometric mean bound.

Subtract from H the side-sector penalties x,1/x,y,1/y in order a,b,c,d.
The resulting observable has spectrum in [-M,1] and expectation <=0 on G.
Its expectation on the tested state is at least Z. The variational
formula for trace distance gives Delta. The widening of the physical
observable range for a large penalty is essential. The statistical score
range is different again.

For sharpness when 0<=S<=beta*r, put independent determinants on the
sides and a product mixture on AB. With the constructed axes use a mix
of 00 and 01 to obtain the chosen S. For S>beta*r put

    U=(r+V)/2,  W=(r-V)/2,  R=U Phi+ + W Phi-,

where Phi signs now denote projectors. Use an incoherent sum with the
reported four side weights. These axes and this R give S exactly.
Whenever U>=W and U-W<=2Q this diagonal state belongs to G. Indeed write
R=(U-W)Phi+ + W(|00><00|+|11><11|). For the first term use a single
Gaussian amplitude m=sqrt((U-W)/2) I, taking fraction (U-W)/(2Q) of
each side weight, with u v positive and w z negative when nonzero.
Independent number phases on A and B dephase distinct sectors while
preserving Gaussian mixtures. Supply the unused sides and product terms
by occupation determinants. At U=W no sides are needed. Thus removing
Lambda from the Phi+ mass as an arbitrary component suffices.

4. Exact distance and the sharp conversion using Lambda alone
--------------------------------------------------------------
Assume V>2Q. Write each side pair as (l_i,s_i) with l_i>=s_i. Increase
the smaller masses to s'_i=max(s_i,t l_i) and remove the required mass
D=sum_i(s'_i-s_i) from U. Raise t from zero towards one until

    V = D + 2 sum_i sqrt(l_i s'_i).

If a solution occurs it has t>0. The modified diagonal state is Gaussian
by the completion above and has trace distance D. For a matching dual
test place penalty sqrt(s'_i/l_i) on the larger mass and the reciprocal
on the smaller, with both penalties one on an empty pair. Then M=1/sqrt(t)
and Z=(1+M)D. If no solution occurs by t=1, equalize both pairs and
redirect the additional mass removed from U to W until U'-W'=2 sum_i l_i.
Now D=(V-sum_i(l_i+s_i))/2, certified by x=y=1. All transfers are
possible since the final difference is nonnegative. The same two
constructions give Delta=0 whenever Lambda=0 by taking no transfer.

There is a sharp envelope even if only Lambda is quoted. With M>=1,
minimizing a pair penalty within [1/M,M] costs at most 2 sqrt(l_i s_i)
+ l_i/M. This follows by clipping the unconstrained minimizer, with
the excess after clipping equal to (sqrt(l_i/M)-sqrt(M s_i))^2.
Since sum l_i <= 1-r <= 1-Lambda,

    Delta >= max_{M>=1} [Lambda-(1-Lambda)/M]/(1+M)
           = (1-sqrt(1-Lambda))^2     for Lambda<=3/4,
             Lambda-1/2               otherwise.

At Lambda=0 use a supremum. These limits are attained by mass Lambda
on Phi+ and all remaining mass in AA. For example a 2 percent minimum
weight can coexist with distance only 0.0001010127. The sharp envelope
concerns the population data. No finite counts establish a missing
sector exactly.

5. Hidden records and a fixed-size validation experiment
--------------------------------------------------------
If the same state and triple are used throughout, the witness bounds
apply directly after tracing every unread system. With classical drift
or context-dependent orientations chosen before the fresh setting,
use a direct sum with the classical context retained. Each component
may have its own H. The free set then consists of arbitrary flag
distributions with a Gaussian mixture conditional on each flag. The
same two lower bounds hold for that flagged ensemble by the same proof.
In particular drift of a classically flagged Gaussian source cannot
violate the bounds. With fixed axes, H is common and the bounds hold
for the average state itself. With correlated drift they need not.
Example. Alternate Phi+ and Phi- with equal probabilities, changing
the sign convention of two axes on the second subensemble. S=3 and
r=1, yet the unflagged average is an occupation mixture. If no bound
on k is supplied a product preparation with three repeated Z settings
can reach S=3 as well.

For each predeclared x,y use the actual score (3 times sign product
minus beta)/(3-beta) on AB and the negative sector penalties otherwise.
Its expectation is Z and its range has length

    Rng = 1 + max(M,(3+beta)/(3-beta)).

For n accepted opportunities, all counted, let a fraction <=eta of
the ideal records be arbitrarily replaced by other in-range records.
Misses require an independent count of opportunities and a bound on
their number. Merely discarding unregistered shots is not permitted.
For a bank of m tests, subtract

    Rng * [eta + sqrt(log(m/alpha)/(2n))]

from each empirical score. Conditional Hoeffding and a union bound
give simultaneous lower limits on the average predictable scores with
confidence >=1-alpha. The centered exponential bound follows from the
tilted variance <=Rng^2/4 in each conditional law and iteration. No
independence of source preparations is required. If the promised k or
eta were estimated, add their failure probabilities. Maximize positive
parts for the weight certificate and divide each by its own 1+M before
maximizing for distance. This uses a fixed horizon. It does not certify
the source before acceptance or give an optional stopping guarantee.
"""

from itertools import product
from math import log, sqrt

import numpy as np


def penalties(x, y):
    return np.array([x, 1/x, y, 1/y])


def envelope(weight):
    return (weight/(1+sqrt(1-weight)))**2 if weight <= .75 else weight-.5


def transfer(p, V):
    """Return a Gaussian neighbor and the dual side penalties."""
    p = np.asarray(p, float)
    pairs = p.reshape(2, 2)
    lo, hi = pairs.min(axis=1), pairs.max(axis=1)
    r = 1-p.sum()
    assert -1.e-12 <= V <= r+1.e-12
    U, W = (r+V)/2, (r-V)/2
    if V <= 2*np.sqrt(lo*hi).sum():
        return np.r_[p, U, W], None

    def cost(t):
        adjusted = np.maximum(lo, t*hi)
        return (adjusted-lo).sum()+2*np.sqrt(adjusted*hi).sum()

    if V >= cost(1.):
        dist = (V-p.sum())/2
        return np.r_[np.repeat(hi, 2), U-dist, W+dist-(hi-lo).sum()], np.ones(4)
    left, right = 0., 1.
    for _ in range(74):
        mid = (left+right)/2
        if cost(mid) < V:
            left = mid
        else:
            right = mid
    new = np.maximum(lo, right*hi)
    dist = (new-lo).sum()
    result = np.maximum(pairs, new[:, None]).ravel()
    penalty = np.ones(4)
    for i in range(2):
        if hi[i] > 0:
            j = 2*i + np.argmax(pairs[i])
            penalty[j] = sqrt(new[i]/hi[i])
            penalty[j ^ 1] = 1/penalty[j]
    return np.r_[result, U-dist, W], penalty


def axes(k):
    """Actual triads attaining the envelope, in the displayed Schmidt basis."""
    angles = 2*np.pi*np.arange(3)/3
    z = sqrt((1+2*k)/3)
    A = np.vstack([sqrt(1-z*z)*np.cos(angles), sqrt(1-z*z)*np.sin(angles),
                   np.full(3, z)])
    return A, np.diag([1., -1., 1.])@A


def correlator(A, B):
    pauli = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    return sum(np.kron(np.tensordot(a, pauli, 1), np.tensordot(b, pauli, 1))
               for a, b in zip(A.T, B.T))


def gaussian_mix(p, U, W):
    """Explicit ensemble. Each member has amplitudes w,u,m[4],v,z."""
    p = np.maximum(p, 0.)
    mass = max(0., U-W)
    budget = 2*(sqrt(p[0]*p[1])+sqrt(p[2]*p[3]))
    assert mass <= budget+1.e-11 and min(U, W, U-W) >= -1.e-11
    f = min(1., mass/budget) if budget else 0.
    a, b, c, d = np.sqrt(p*f)
    m = sqrt(mass/2)
    v = np.array([c, a, m, 0., 0., m, b, -d])
    assert abs(v[0]*v[7] - v[1]*v[6] + np.linalg.det(v[2:6].reshape(2, 2))) < 1.e-11
    # Uniform phase average over three choices on each doublet.
    charges = np.array([[0, 2, 1, 1, 1, 1, 0, 2], [0, 0, 1, 1, 1, 1, 2, 2]])
    A = np.zeros((8, 8), complex)
    for h in product(range(3), repeat=2):
        col = np.exp(2j*np.pi*(np.array(h)@charges)/3)*v
        A += np.outer(col, col.conj())/9
    a, b, c, d = p*(1-f)
    return A+np.diag([c, a, W, 0., 0., W, b, d])


def replay_geometry(rng):
    for _ in range(300):
        A, B = rng.normal(size=(2, 3, 3))
        for C in (A, B):
            C /= np.linalg.norm(C, axis=0)
        k = max(np.max(abs(C.T@C-np.eye(3))) for C in (A, B))
        T = correlator(A, B)
        eig, vecs = np.linalg.eigh(T)
        assert eig[-2]+eig[-1] <= 2+4*k+1.e-12
        m = vecs[:, -1].reshape(2, 2)
        assert abs(abs(np.linalg.det(m))-.5) < 1.e-10
        g = max(0., (eig[-1]-1-2*k)/(2-2*k))
        witness = g*(2*np.outer(m.ravel(), m.ravel().conj())-np.eye(4))
        assert np.linalg.eigvalsh((2-2*k)*witness-T+(1+2*k)*np.eye(4))[0] > -1.e-11


def replay_distance(rng):
    plus = np.array([1., 0., 0., 1.])/sqrt(2)
    minus = np.array([1., 0., 0., -1.])/sqrt(2)
    P, Q = np.outer(plus, plus), np.outer(minus, minus)
    for i in range(400):
        if i < 101:
            V = i/100
            p = np.array([1-V, 0., 0., 0.])
        else:
            p = rng.dirichlet([.5, .2, .5, .2, 3])[:4]
            rng.shuffle(p)
            V = (1-p.sum())*rng.random()
        a, b, c, d = p
        r = 1-p.sum()
        U, W = (r+V)/2, (r-V)/2
        k = rng.uniform(0, .9)
        T = correlator(*axes(k))
        score = np.trace(T@(U*P+W*Q)).real
        assert abs(score-((1+2*k)*r+(2-2*k)*V)) < 1.e-12
        true = np.diag([c, a, 0., 0., 0., 0., b, d])
        true[2:6, 2:6] = U*P+W*Q
        weight = max(0., V-2*(sqrt(a*b)+sqrt(c*d)))
        approx = gaussian_mix(p, U-weight, W)
        approx[2:6, 2:6] += weight*P
        assert np.linalg.norm(true-approx) < 1.e-10
        neighbor, dual = transfer(p, V)
        assert min(neighbor) > -1.e-11 and abs(neighbor.sum()-1) < 1.e-11
        free = gaussian_mix(neighbor[:4], *neighbor[4:])
        distance = np.sum(abs(np.linalg.eigvalsh(true-free)))/2
        certified = (V-dual@p)/(1+max(dual)) if dual is not None else 0.
        assert abs(distance-certified) < 1.e-10
        assert distance+1.e-11 >= envelope(weight)
        if i < 101:
            assert abs(distance-envelope(V)) < 1.e-10


def confidence(counts, k, eta, alpha, bank):
    """Counts in order AA, BB, empty, full, AB aligned, AB opposed."""
    n = sum(counts)
    p = np.array(counts, float)/n
    beta = 1+2*k
    V = (3*(p[4]-p[5])-beta*(p[4]+p[5]))/(3-beta)
    correction = eta+sqrt(log(len(bank)/alpha)/(2*n))
    wt, dist = 0., 0.
    for x, y in bank:
        penalty = penalties(x, y)
        R = 1+max(max(penalty), (3+beta)/(3-beta))
        lower = V-penalty@p[:4]-R*correction
        wt = max(wt, lower)
        dist = max(dist, lower/(1+max(penalty)))
    return wt, dist


def run():
    rng = np.random.default_rng(281)
    replay_geometry(rng)
    replay_distance(rng)
    print("300 frame checks, 400 Gaussian completions and matching distance witnesses")
    print("Sharp minimum distances for the indicated observed minimum weights")
    for v in (.02, .2, .5, .75, 1.):
        print(f"{v:.2f}  {envelope(v):.9f}")
    settings = list(product((.125, .25, .5, 1., 2., 4., 8.), repeat=2))
    counts = (18000, 200, 3000, 100, 72500, 6200)
    print("Synthetic fixed counts", counts, "alpha .05, 49 fixed penalties")
    print("k      eta     weight     distance")
    for k, eta in [(0., 0.), (.10, .003), (.30, .01), (.60, .02), (.70, .02)]:
        wt, dist = confidence(counts, k, eta, .05, settings)
        print(f"{k:.2f}   {eta:.3f}   {wt:.6f}   {dist:.6f}")
    assert confidence(counts, .10, .003, .05, settings)[0] > .3
    assert confidence(counts, .60, .02, .05, settings)[1] > .01
    assert confidence(counts, .70, .02, .05, settings) == (0., 0.)


if __name__ == "__main__":
    run()
