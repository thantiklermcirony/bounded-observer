"""R280. Which pair must interfere?

An independent preparation has a pure state

    sum_i sqrt(p_i) |i> |u_i>

with h positive known probabilities and unit residual vectors in dimension
at most d. Include every inaccessible purification in this dimension.
Histories are orthonormal and may be compared coherently. The observable
is C = max_{i<j} |rho_ij|, where rho is the history density. Thus the
entries are weighted by sqrt(p_i p_j). The vectors can be chosen freely
within the stated model. The bounds below make no assumptions about the
mechanism of emission. An uncounted record can invalidate the rank bound.

One preparation per shot suffices. At one pair and phase, measure in the
two normalized superpositions (|i> +/- exp(i phi)|j>)/sqrt(2), assigning
scores +/-1 and zero outside the pair. The mean is 2 Re(exp(i phi)rho_ij).
The second moment is p_i+p_j. Varying phi by pi/2 gives the other quadrature.
A mean needs repeated shots. Which phases or pairs a laboratory can access
is an additional assumption, especially across unequal charge sectors.

1. Sharp bound for any d+1 histories
-----------------------------------
Use any d+1 labels. The smallest possible C on these labels is the unique
positive root c of

    sum_i c/(p_i+c) = 1.                                        (1)

Indeed if all magnitudes are at most b, the Gram quadratic form at z is
at least sum_i (p_i+b)|z_i|^2 - b(sum_i |z_i|)^2, positive for nonzero
z if b<c by weighted Cauchy-Schwarz. But the Gram matrix is singular.
At equality choose every off-diagonal entry to be -c. This positive
semidefinite matrix has a one-dimensional kernel, so real vectors suffice.
The largest d+1 weights give the strongest such bound by monotonicity.
The remaining histories may be arbitrary if only the chosen pairs are
inspected. For a bound on all pairs, equality also follows whenever every
remaining weight is <= c^2 / p_max, by assigning any unit vectors there.

More generally arbitrary edge caps b_ij >= 0 on d+1 labels are feasible
precisely when the matrix with diagonal p and entries -b_ij is NOT positive
definite. Necessity is the same comparison. For sufficiency scale all
off-diagonals from zero together until the first singularity. The resulting
matrix is positive semidefinite with rank at most d and respects all caps.

2. Fewest exact pair quadratures forcing a measured signal
----------------------------------------------------------
For h>d, the sharp worst-case number is d(d+1) for complex amplitudes and
d(d+1)/2 with real amplitudes in a known phase convention. Measure a clique
of d+1 histories using both quadratures, or one real quadrature respectively.
Equation (1) guarantees an absolute mean at least sqrt(2)c, or 2c for real
vectors. Fewer settings can return all zeros even with adaptive deterministic
choice of phase and pair.

To prove this, follow the all-zero transcript. Give each pair an edge
multiplicity equal to the real rank of the quadratures requested there,
at most k=2 or 1 respectively. Repeatedly remove a vertex of weighted
degree below kd. If a core remained, it would have >=d+1 vertices and
>=kd(d+1)/2 edge units. Hence with fewer settings the graph empties.
Reinsert in reverse order. Each constraint on the new vector is real
linear once the previous vectors are fixed. Fewer than kd constraints in
real dimension kd leave a nonzero vector. Normalize it. This realizes the
zero transcript with the prescribed weights and rank <=d. The guarantee
concerns actually observing a nonzero scalar. It does not cover general
multi-pair effects, random settings or a promise of a particular dynamics.
If a pair is forbidden altogether, testing both quadratures on the allowed
edges forces some signal exactly when the graph has no orthogonal
representation in d dimensions. In particular any d-coloring evades it.

For finite data measure each of the s prescribed quadratures independently.
Set t to half the guaranteed absolute mean. For each phase of pair i,j take

    ceil(2 (p_i+p_j+2t/3) log(2s/alpha) / t^2) shots.               (2)

Report detection if any empirical mean exceeds t in absolute value.
Bernstein's inequality for the centered scores, bounded by 2 with variance
at most p_i+p_j, and a union bound give false detection <=alpha under the
diagonal null and miss probability <=alpha under the rank promise. The
bound is conservative. It assumes known weights, stable repeated copies
and calibrated phases. A detected coherence does not identify its cause.

There is also a shot lower bound even for adaptive randomized choices of
pair and phase. Restrict attention to h=d+1 and the complex model. Suppose
the protocol stops by a finite horizon and errs with probability at most
alpha < 1/2 on the diagonal null and each alternative. For the expected
numbers n_ij of shots UNDER THE NULL, set

    A = (1-2 alpha) log((1-alpha)/alpha),
    J(s,b) = s log[2/(1+sqrt(1-4 b^2/s^2))],   s_ij = p_i+p_j.

Then sum_ij n_ij J(s_ij,c) >= A with unordered pairs, and separately
n_ij J(s_ij,sqrt(p_i p_j)) >= A for each pair. For the first assertion
use the attaining matrix in (1). For the second make the chosen two
residual vectors parallel and all others orthogonal to them and to each
other. Each construction has rank d. Randomly rephase the history basis
once with independent uniform phases. The same alternative is used on
every shot. For a fixed alternative the relative entropy from null to
alternative on one queried pair is

    -(s/2) log(1-4 b^2 cos^2(theta)/s^2),

where b is its magnitude and theta the relative phase at that setting.
This follows by substituting the two signed probabilities (s +/- 2 b
cos(theta))/2 and unchanged zero mass. Averaging over phases gives J.
Indeed 1+r cos(theta) = |1+u exp(i theta)|^2/(1+u^2), r=2u/(1+u^2),
0<=u<=1. The log of the numerator averages to zero by its power series,
with the endpoint by integrable logarithmic singularity. Under the null
the chosen settings are independent of these latent phases. Apply the
chain rule for relative entropy to each fixed alternative, then average.
The final binary verdict alone costs at least A by data processing.
For uniform weights, J(2/h,c) ~ 1/(2 h (h-1)^2), forcing order h^3 shots
at fixed confidence. No optimality of the sufficient shot bound is claimed.

3. Sharp test for FOUR complex histories in dimension TWO
----------------------------------------------------------
Write u_i u_i* = (I+n_i.sigma)/2 in Pauli coordinates. Every real unit
three-vector occurs, and |<u_i,u_j>|^2 = (1+n_i.n_j)/2. For arbitrary
nonnegative caps b_ij form the real symmetric matrix

    T_ii = 1,    T_ij = 2 b_ij^2/(p_i p_j) - 1.                   (3)

The caps are feasible simultaneously iff T is copositive, meaning
x^T T x >= 0 for every entrywise nonnegative x. In particular the first
feasible common cap is the sharp forced C. Necessity follows by replacing
the off-diagonals of a Bloch Gram matrix by the weakly larger caps in (3).
For sufficiency use the classical order-four copositive cone theorem
(P. H. Diananda, 1962, https://doi.org/10.1017/S0305004100036185).
It writes T = G+N, G positive semidefinite, N entrywise nonnegative.
Move the diagonal of N to G. If G still has rank four, decrease one
symmetric off-diagonal pair until the first singularity. This occurs
before or at -1. The resulting unit-diagonal Gram matrix has rank <=3
and respects the caps, hence gives the required pure qubit directions.

Here is a proof of the cone fact to make the argument self-contained.
The sum cone is closed because along a converging sequence the positive
parts have bounded diagonals and thus bounded entries. Its trace-pairing
dual consists of positive semidefinite entrywise nonnegative matrices.
Intersect the dual with trace one. At an extreme point discard zero
rows and write it as the Gram matrix of r-dimensional spanning vectors.
If the graph of positive entries is disconnected the diagonal blocks
give a convex decomposition. Otherwise there are at most three zero
off-diagonal pairs among at most four nonzero vectors. For r>=3 a real
symmetric perturbation of the inner product has at least six parameters.
Preserving those zeros and trace leaves a nonzero perturbation. Both
small signs remain positive and preserve nonnegativity, contradicting
extremality. At r=2 pairwise nonnegative inner products put all vectors
in one quadrant. To see this, measure angles in [-pi/2,pi/2] about the
first vector. The extreme angles differ by at most pi/2. The two
coordinate rows therefore decompose the Gram matrix into nonnegative
rank-one terms. At r=1 all signs agree. Thus the dual is generated by
xx^T with x>=0. Finite-dimensional cone separation proves the claim.

Copositivity is tested here by exact rational arithmetic. Minimize over
the probability simplex. On the support S of a minimizer solve T_S x =
v 1 and sum x=1. Singular bordered systems may be skipped. A null vector
(y,w) satisfies sum y=0, T_S y=w 1, hence w=x^T T_S y=0. Moving along y
to the boundary preserves the minimum, contradicting minimal support.
There are just 15 supports for four labels. The code bisects the common
cap between rational endpoints, producing an infeasible lower endpoint
and a feasible upper endpoint. Larger lists can use their four heaviest
labels as a subset bound. No assertion of sufficiency is made above four.

4. Real versus complex
-----------------------
Real residual lines in dimension two have angles modulo pi. Their required
separations are a_ij=acos(min(1,b_ij/sqrt(p_i p_j))). In a fixed order
impose a_ij <= theta_j-theta_i <= pi-a_ij for i before j. This is a
system of difference inequalities. It is feasible iff no directed cycle
has negative length, by summing inequalities and conversely assigning
shortest-path distances from a new source. Try the cyclic orders. This is
an exact characterization with a small floating-point implementation below.
For equal weights the shortest circular gap is at most pi/h, attained by
equal spacing, so C=cos(pi/h)/h.

For equal complex weights in d=2 the minimum at h=4 is 1/(4 sqrt(3)),
attained by a regular Bloch tetrahedron. At h=5 and 6 it is 1/(h sqrt(2)).
Indeed five Bloch vectors in R^3 have an affine dependence. Splitting
positive and negative coefficients gives two convex combinations with
the same value, whose squared norm prevents strictly negative cross dots.
Choose five or six of the signed coordinate axes to attain equality.
The simplex and orthoplex packing ideas are classical. See Conway,
Hardin and Sloane, https://arxiv.org/abs/math/0208004 for context.
No priority or experimental confirmation is claimed.
"""

from fractions import Fraction as Q
from itertools import combinations, permutations
from math import acos, ceil, cos, log, log1p, pi, sqrt


def root(p):
    """Exact test, rational bracket for the d+1 subset."""
    return bracket(lambda c: sum(c/(u+c) for u in p) >= 1)


def bracket(feasible, steps=38):
    lo, hi = Q(0), Q(1)
    assert not feasible(lo) and feasible(hi)
    for _ in range(steps):
        mid = (lo+hi)/2
        if feasible(mid):
            hi = mid
        else:
            lo = mid
    return lo, hi


def solve(rows):
    """Gauss-Jordan for a small augmented rational system."""
    for i in range(len(rows)):
        pivot = next((j for j in range(i, len(rows)) if rows[j][i]), None)
        if pivot is None:
            return None
        rows[i], rows[pivot] = rows[pivot], rows[i]
        rows[i] = [x/rows[i][i] for x in rows[i]]
        for j, line in enumerate(rows):
            if i != j and line[i]:
                rows[j] = [x-line[i]*y for x, y in zip(line, rows[i])]
    return [row[-1] for row in rows]


def copositive(p, cap):
    """Return false on the first strictly negative stationary value."""
    n = len(p)
    assert 1 <= n <= 4
    T = [[Q(1) if i == j else 2*cap(i, j)**2/(p[i]*p[j])-1
          for j in range(n)] for i in range(n)]
    for k in range(1, n+1):
        for S in combinations(range(n), k):
            rows = [[T[i][j] for j in S] + [Q(-1), Q(0)] for i in S]
            rows.append([Q(1)]*k + [Q(0), Q(1)])
            sol = solve(rows)
            if sol and min(sol[:-1]) > 0 and sol[-1] < 0:
                return False
    return True


def qubit(p):
    return bracket(lambda c: copositive(p, lambda i, j: c))


def real_possible(p, b):
    n = len(p)
    for tail in permutations(range(1, n)):
        if n > 2 and tail[0] > tail[-1]:
            continue
        order = (0,) + tail
        D = [[0.]*n for _ in range(n)]
        for i, j in combinations(order, 2):
            a = acos(min(1., b/sqrt(p[i]*p[j])))
            D[i][j], D[j][i] = pi-a, -a
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    D[i][j] = min(D[i][j], D[i][k]+D[k][j])
        if all(D[i][i] >= -1e-13 for i in range(n)):
            return True
    return False


def shots(p, c, real=False, alpha=.01):
    k = 1 if real else 2
    t = float(c)/sqrt(k)
    s = k*len(p)*(len(p)-1)//2
    return k*sum(ceil(2*(float(a+b)+2*t/3)*log(2*s/alpha)/t**2)
                 for a, b in combinations(p, 2))


def necessary(p, upper, alpha=.01):
    """Numerical lower bounds on expected null shots when h=d+1."""
    A = (1-2*alpha)*log((1-alpha)/alpha)
    pairs = list(combinations(p, 2))
    def J(s):
        r = min(1., 2*float(upper/s))
        return -float(s)*log1p(-r*r/(2*(1+sqrt(1-r*r))))
    uniform_magnitude = A/max(J(a+b) for a, b in pairs)
    individual = sum(A/(float(a+b)*log(float((a+b)/max(a, b)))) for a, b in pairs)
    return max(uniform_magnitude, individual)


def run():
    print("d=2.  Raw off-diagonal magnitude, then sufficient shots at alpha=.01")
    print("weights             top three    four complex     four real    shots 3     shots 4")
    for w in [(1, 1, 1, 1), (4, 3, 2, 1), (5, 2, 2, 1), (7, 6, 5, 4), (20, 17, 13, 1)]:
        p = [Q(v, sum(w)) for v in w]
        c3, u3 = root(p[:3])
        assert qubit(p[:3]) == (c3, u3)
        c4, u4 = qubit(p)
        assert c4 >= c3 and u4-c4 == Q(1, 2**38)
        cr, ur = bracket(lambda b: real_possible(p, float(b)))
        assert ur >= c4
        if w[0] == w[-1]:
            assert c4**2 < Q(1, 48) < u4**2
            assert abs(float(cr)-cos(pi/4)/4) < 1.e-10
        if p[3]*p[0] <= c3**2:
            assert c4 == c3
        print(f"{str(w):18s} {float(c3):11.8f}  {float(c4):14.8f}  {float(cr):12.8f}"
              f"  {shots(p[:3], c3):9}  {shots(p, c4):10}")
    # Nonuniform caps from a Bloch square, then tighten one edge.
    p = [Q(1, 4)]*4
    def square(i, j):
        return Q(0) if abs(i-j) == 2 else Q(177, 1000)
    assert copositive(p, square)
    assert not copositive(p, lambda i, j: Q(17, 100) if {i,j} == {0,1} else square(i,j))
    # Equal-weight real formula and exact scalar-setting counts.
    for n in range(3, 7):
        c = cos(pi/n)/n
        assert real_possible([1/n]*n, c+1e-9)
        assert not real_possible([1/n]*n, c-1e-9)
    print("Minimum exact scalar settings forcing a signal for d=2")
    print("Complex 6, known real 3. Exact rational cap tests and numerical angle checks passed.")
    print("h=d+1 equal weights. Expected null shots needed at alpha=.01, numerical lower bounds")
    for h in (3, 4, 8, 16, 32):
        p = [Q(1, h)]*h
        c = Q(1, h*(h-1))
        assert sum(c/(v+c) for v in p) == 1
        need = necessary(p, c)
        assert need <= shots(p, c)
        print(f"h={h:2d}  lower {need:.3f}")


if __name__ == "__main__":
    run()
