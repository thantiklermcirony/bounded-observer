"""R292. Which endpoint means are forced without any order of the labels?

Premises
--------
Retain the two labeled calibration tables p_ij and q_jk, with the same
middle labels in both. No identification of first with last, ordering or
distance is required. As in Flow, these are block squared Frobenius norms
divided by Nd, for two composable unitaries U,V on N blocks of rank d.
Each row and column sums to 1/N. Write r_ik for the corresponding table
of VU without intermediate measurement. Take population supports.

For middle label j let I_j be its incoming neighbors and K_j its outgoing
ones. Draw the bipartite endpoint graph E = union_j I_j times K_j. Mark
every rectangle contained in a SINGLE I_j times K_j. The markings matter.
Merely drawing every rectangle present in the final graph can lose laws.

Exact classification
--------------------
An endpoint score h on E has a mean determined by p,q for every common
finite width realizing these tables if and only if on each marked rectangle

    h_ik + h_i'k' - h_ik' - h_i'k = 0.                             (1)

This includes irrational calibration probabilities. The converse allows
enlargement of the hidden width. It need not hold at a particular small
width. We classify exact linear identities, not all endpoint inequalities.

Sufficiency. Take a base row a and column b separately in each marked
patch. Put f_ij=h_ib and g_jk=h_ak-h_ab. Equation (1) says exactly that
h_ik=f_ij+g_jk on every allowed triple. Thus the blockwise multiplier
h[VU] equals V f[U]+g[V] U. Pair with VU by normalized trace to obtain

    sum h r = sum f p + sum g q.                                   (2)

Nonedges carry no endpoint amplitude. The argument uses no classical
probability assignment to paths. After support calibration the two
scalar readings on the right suffice for this particular law.

Minimality. For rational positive-on-support p,q, the rational triple
table T_ijk=N p_ij q_jk is strictly positive on every allowed triple.
Add a small rational signed rectangle at just one j, adding at opposite
corners and subtracting at the others. Both calibration tables stay
fixed. Each such triple table is physically realized by two permutations
at a sufficiently large common width. Allocate Nd T_ijk distinct
basis tracks to that triple, with d tracks at each visible vertex of
each layer, then match tracks along the two steps. Hence every marked
rectangle direction is an actual endpoint difference up to scale.

Extension to arbitrary physically realized tables
------------------------------------------------
First consider one calibration with support S and let R_S span the
signed rectangles entirely inside S, now on this single bipartite graph.
If an integer score a is orthogonal to R_S, then

    Nd sum a_ij p_ij is an integer.                                 (3)

Indeed multiply U_ji by exp(i theta a_ij). The new matrix is unitary
for every theta. For two different input blocks, the phase difference
is constant over common output neighbors by the rectangle condition.
Thus their orthogonality survives and every column norm is unchanged.
The logarithmic determinant derivative is the constant
i sum a_ij ||U_ji||_F^2 by differentiating the determinant. Periodicity
at 2 pi proves (3). The same argument applies to q.

The orthogonal complement of R_S has an integer basis over the reals
by rational elimination. By (3) the affine space p+R_S is defined by
rational equations. Hence choose a rational p0 arbitrarily close to p
in this space, strictly positive on S. Its row and column sums are
unchanged. Express p-p0 in a fixed independent rectangle basis. All
coefficients tend to zero with the approximation error. Construct q0
in exactly the same manner.

Use two equally sized sectors. In the first sector use p0,q0 and the
two rational triple constructions already proved. In the second sector
realize 2p-p0 and 2q-q0. Here are the details for the first map.
Start with a permutation having counts ND p0_ij for a large sector
width D. For each coefficient b in 2(p-p0), orient the rectangle so
that b is positive and use ceil(ND b) disjoint pairs of tracks on
the two losing corners. Rotate each pair of output slots by a real
two-by-two rotation with squared sine ND b/ceil(ND b), skipping zero
coefficients. This subtracts the required probabilities on the losing
corners and adds them on the other two. Slots are available since we
can first take p0 close enough that all demanded fractions per edge
are strictly below its mass, then take D large enough to absorb all
rounding. Choose D a common multiple of every needed rational
denominator. The two maps of this second sector are independent in
their construction and identical in the two experiments. Their direct
sums with the first sectors therefore reproduce p,q exactly, retaining
half of the chosen endpoint difference. This proves necessity of (1).

What the observations select
----------------------------
Row plus column potentials h_ik=a_i+b_k have fixed means from the
uniform margins alone. Remove these by taking the representative with
zero row and column sums on E. If E has c connected components the
remaining dimension is

    |E| - 2N + c - rank(marked rectangle vectors).                  (4)

Indeed row plus column potentials have rank 2N-c, and satisfy every
rectangle equation. Equivalently the surviving scores measure graph
circulations after the marked rectangles are filled in. With dimension
one the support alone singles out an integer score up to sign after
dividing out the common divisor. A reflection-symmetric calibration
cannot choose the sign. A chosen ordered success pair can orient it.
In larger dimension the data give a space of laws. In dimension zero
there is no additional endpoint mean of this type. A score threshold
gives a probability ceiling by ordinary averaging, with no cyclic order.

Family of examples. For illustration only, take three copies of an
undirected graph, allowing the closed neighborhood at both stages.
These supports are feasible by mixing the identity and edge swaps
on uniformly many hidden tracks. Subtract column potentials to make
h_ii=0. On each patch (1) then reads h_ik=h_ij+h_jk. Edge values are
antisymmetric. They extend precisely when every triangle and every
four-cycle has zero circulation. The triangle compares a direct edge
with two steps, and the four-cycle compares two routes of length two.
These exhaust the comparisons. The remaining freedom to change
potentials is the ordinary vertex gradient. Thus a tree and a square
give zero, two pentagons meeting at one vertex give two, and a single
cycle of length at least five gives one. On that last support the
primitive zero-sum score is the signed step of length 0, 1 or 2.
It is recovered below even from independently permuted layers. No
score orientation follows from a symmetric ring alone.

Limits and tails
----------------
Complete support erases all such laws. In fact take U a Fourier matrix
and V its inverse followed by any permutation. Both tables are uniform,
yet the endpoint permutation is arbitrary. Exact support claims are
not established by finite samples. For fixed candidate patches, extend
f,g,h by zero outside their respective supports. Let b,c be the square
roots of the excluded probabilities for U,V, and F,G,H their respective
score sup norms for f,g,h. Then

    |sum h r - sum f p - sum g q|
        <= (H+G)b + (H+F)c + M b c,

where M is the smaller of the largest row and largest column Euclidean
norms of h. Expand the same five tail terms as in Flow. In the mixed
term transfer the h multiplier to W=VU. On each output block, Cauchy
bounds the squared norm of sum_i h_ik W_ki v_i by the squared column
norm times sum_i ||W_ki v_i||^2. Summing over k uses W's unitarity.
The adjoint gives the row bound. This replaces any reliance on a cyclic
decomposition. Discovery and confirmation need separate data or an
explicit simultaneous error budget when patches are selected from data.
"""

from fractions import Fraction
from functools import reduce
from math import gcd, lcm, sqrt

import numpy as np


def integer_kernel(rows, size):
    """Exact rational elimination and primitive integer representatives."""
    pivots = {}
    for raw in rows:
        row = {k: Fraction(v) for k, v in raw.items() if v}
        while row:
            i = min(row)
            scale = row[i]
            if i not in pivots:
                pivots[i] = {k: v/scale for k, v in row.items()}
                break
            for k, v in pivots[i].items():
                row[k] = row.get(k, 0)-scale*v
                if not row[k]:
                    del row[k]
    for free in sorted(set(range(size))-pivots.keys()):
        v = [Fraction(0)]*size
        v[free] = Fraction(1)
        for i in sorted(pivots, reverse=True):
            v[i] = -sum((x*v[k] for k, x in pivots[i].items() if k != i), Fraction(0))
        multiple = lcm(*(x.denominator for x in v))
        a = [int(x*multiple) for x in v]
        factor = reduce(gcd, a)
        yield [x//factor for x in a]


def scores(A, B):
    """Input only the two labeled support arrays, start by finish."""
    N = len(A)
    assert A.shape == B.shape == (N, N)
    patches = [(np.flatnonzero(A[:, j]), np.flatnonzero(B[j])) for j in range(N)]
    assert all(len(I) and len(K) for I, K in patches)
    edges = sorted({(i, k) for I, K in patches for i in I for k in K})
    idx = {edge: n for n, edge in enumerate(edges)}
    rows = []
    for I, K in patches:
        a, b = I[0], K[0]
        for i in I[1:]:
            for k in K[1:]:
                rows.append({idx[i, k]: 1, idx[a, b]: 1, idx[i, b]: -1, idx[a, k]: -1})
    for v in range(N):
        rows.append({idx[i, k]: 1 for i, k in edges if i == v})
        rows.append({idx[i, k]: 1 for i, k in edges if k == v})
    for vector in integer_kernel(rows, len(edges)):
        h = np.zeros((N, N), dtype=int)
        for (i, k), val in zip(edges, vector):
            h[i, k] = val
        assert not h.sum(axis=0).any() and not h.sum(axis=1).any()
        f, g = np.zeros_like(h), np.zeros_like(h)
        for j, (I, K) in enumerate(patches):
            f[I, j] = h[I, K[0]]
            g[j, K] = h[I[0], K]-h[I[0], K[0]]
            assert np.array_equal(h[np.ix_(I, K)], f[I, j, None]+g[j, K])
        yield h, f, g


def closed(N, edges):
    A = np.eye(N, dtype=bool)
    for i, j in edges:
        A[i, j] = A[j, i] = True
    return A


def cycle(vertices):
    return list(zip(vertices, vertices[1:]+vertices[:1]))


def table(U, N):
    d = len(U)//N
    return np.sum(abs(U.reshape(N, d, N, d))**2, axis=(1, 3)).T/(N*d)


def two_sectors(N, swap):
    """Two rational channels and a common irrational rotation sector."""
    d = 18
    U, V = np.zeros((2, N*d, N*d))
    for i in range(N):
        for s in (0, 9):
            for x in (-1, 0, 1):
                for y in (-1, 0, 1):
                    a = s+3*(x+1)+y+1
                    U[d*((i+x) % N)+a, d*i+a] = 1
                    V[d*((i+y) % N)+a, d*i+a] = 1
    if swap:
        # Middle label zero. Swap the two destinations for triples
        # (0,0,0) and (1,0,1), keeping both calibration tables fixed.
        V[:, [4, 2]] = V[:, [2, 4]]
    theta = sqrt(2)/4  # squared sine
    rot = np.array([[sqrt(1-theta), -sqrt(theta)], [sqrt(theta), sqrt(1-theta)]])
    slots = [13, d+13]
    for M in (U, V):
        M[slots] = rot @ M[slots]
        assert np.max(abs(M.T @ M-np.eye(N*d))) < 1e-13
    return U, V


def replay():
    examples = [
        ("tree", closed(5, [(0, 1), (0, 2), (2, 3), (2, 4)]), 0),
        ("square", closed(4, cycle([0, 1, 2, 3])), 0),
        ("pentagon", closed(5, cycle([0, 1, 2, 3, 4])), 1),
        ("two loops", closed(9, cycle([0, 1, 2, 3, 4])+cycle([0, 5, 6, 7, 8])), 2),
        ("complete", np.ones((5, 5), dtype=bool), 0),
    ]
    for name, A, expected in examples:
        dimension = len(list(scores(A, A)))
        assert dimension == expected
        print(f"{name:10s}  independent scores {dimension}")

    N = 5
    rng = np.random.default_rng(292)
    a, b, c = (rng.permutation(N) for _ in range(3))
    data = []
    for swap in (False, True):
        U, V = two_sectors(N, swap)
        p = table(U, N)[np.ix_(a, b)]
        q = table(V, N)[np.ix_(b, c)]
        r = table(V @ U, N)[np.ix_(a, c)]
        assert not np.allclose(r, N*p @ q)
        data.append((p, q, r))
    p, q, r0 = data[0]
    p1, q1, r1 = data[1]
    assert np.array_equal(p, p1) and np.array_equal(q, q1)
    assert np.count_nonzero(abs(r0-r1) > 1e-12) == 4
    (h, f, g), = scores(p > 0, q > 0)
    target = (c[None, :]-a[:, None]+2) % N-2
    assert np.array_equal(h, target) or np.array_equal(h, -target)
    mean = np.sum(f*p)+np.sum(g*q)
    for r in (r0, r1):
        assert abs(np.sum(h*r)-mean) < 1e-14
    print("Scrambled layers, recovered score up to sign", h.tolist())
    print("Same irrational calibrations, forced mean %.12f, endpoint TV %.12f"
          % (abs(mean), .5*np.sum(abs(r0-r1))))
    # The same multiplier estimate works with nonzero calibration tails.
    U, V = two_sectors(N, False)
    for M in (U, V):
        u = rng.normal(size=len(M))
        u /= np.linalg.norm(u)
        M[:] = M - 2*np.outer(u, u @ M)
    P = table(U, N)[np.ix_(a, b)]
    Q = table(V, N)[np.ix_(b, c)]
    R = table(V @ U, N)[np.ix_(a, c)]
    e, t = sqrt(P[p == 0].sum()), sqrt(Q[q == 0].sum())
    M = min(np.max(np.linalg.norm(h, axis=i)) for i in (0, 1))
    bound = (abs(h).max()+abs(g).max())*e + (abs(h).max()+abs(f).max())*t + M*e*t
    defect = abs(np.sum(h*R)-np.sum(f*P)-np.sum(g*Q))
    assert 1e-10 < defect < bound
    print("Noisy score defect %.8f <= %.8f" % (defect, bound))

    F = np.exp(2j*np.pi*np.outer(np.arange(N), np.arange(N))/N)/sqrt(N)
    for step in (0, 1):
        V = np.roll(F.conj().T, step, axis=0)
        assert np.allclose(table(F, N), 1/N**2) and np.allclose(table(V, N), 1/N**2)
        assert np.allclose(table(V @ F, N), np.roll(np.eye(N), step, axis=0).T/N)
    print("Complete-support counterexample, identity or shift with identical calibrations")


if __name__ == "__main__":
    replay()
