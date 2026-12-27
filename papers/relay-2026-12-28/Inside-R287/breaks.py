"""R287. Sharp length of a dark local test for a specified sine source.

Claim
-----
For S>=1 let the target be the stationary sine ladder on 0,...,S. We
assume only a stationary output stream admitting arbitrary lengths. Test
the support of its desired marginal on L consecutive cells. This is one
binary measurement within charge sectors. At zero population error it
determines ALL finite output density matrices for

    L = S+1 if S!=2,                 L = 4 if S=2.

These lengths are minimal among local tests that never flag the target.
This restriction matters. A rate measured to high precision or an
experiment with a deliberately nonzero target flag rate carries other
information. The positive statement assumes no model for the actual
store, its dimension, its phases, its unobserved outputs or even that
it conserves charge. The conclusion concerns the output law. At S=0
the target is a product of equal holding superpositions and a one-cell
support test suffices.

Injective matrix product states and the intersection method are
established tools. See Schuch, Cirac and Perez-Garcia, theorem 3.3,
https://arxiv.org/abs/1001.3807 and Garre-Rubio, Turzillo and Molnar,
https://arxiv.org/abs/2501.17109 . We give the short-overlap calculation
for this ladder, including the exceptional size and a matching obstruction.

What is measured
----------------
Use d=S+1, eta=2+2 cos(pi/(S+2)), and the unit sine vector
v_i=sqrt(2/(S+2)) sin(pi(i+1)/(S+2)). On letters h,k,u,dn use
matrices I,I,A,B where A sends i to i+1 and kills the top,
B=A^T. Let M_w be the product with the earliest letter rightmost.
Define Gamma_n with rows w and columns (i,j) by

    Gamma_n[w,(i,j)] = eta^(-n/2) M_w[i,j].

The target is sigma_n = Gamma_n diag(v_i v_j) Gamma_n^*. This follows
by telescoping the sine transition amplitudes from j to i, starting
with probability v_j^2. Its support V_n is exactly the column span.
Each column has a definite emitted charge, so the orthogonal projector
onto V_n needs no phase reference across charges. Include the whole
off-code space among the failures if additional modes are available.
Test the failure projector I-P_(V_L). For stationary output a zero
expectation puts every consecutive L-block in V_L. The claim uses
population probabilities, not an inference from finitely many zeros.

Why the middle S letters almost suffice
---------------------------------------
For a displacement e>=0 the matrix M_w sits on diagonal (j+e,j),
0<=j<=m=S-e. The entries are the indicators of an interval of possible
starting positions. In a word of length S each endpoint can be trimmed
by at most floor(m/2). Every separate trim up to that depth is possible
by first going down and then up, or by going up past e and returning,
padding with holds. Subtraction isolates all entries from either end
except the central one or two. The untrimmed indicator supplies their
sum. At length S+1 the middle is fully resolved. Reflect for negative e.
Thus length S+1 products span every matrix, and longer lengths inherit
this by padding. At length S the trace annihilator, i.e. the space K
of matrices X obeying Tr(M_w X)=0, has basis

    E_(r,c) - E_(r+1,c+1),     r+c=S-1.

Here E denotes a matrix unit with indices 0,...,S. Transposition
preserves this list. This describes exactly the two unresolved middle
entries when m is odd.

The shortening step
-------------------
For l>=L we prove

    (V_l tensor cell) intersect (cell tensor V_l) = V_(l+1).

For this paragraph only multiply letters left to right. The product
is the transpose of the earlier product conjugated by the level
reflection i -> S-i. This fixed change of matrix coordinates leaves
V_l and K unchanged. On a string with first letter i, middle product
M of length l-1 and
last letter j, the two memberships express the amplitude as

    Tr(M U_j R_i) = Tr(M L_j U_i),

where U_h=U_k=I, U_u=A, U_dn=B. For example, the suffix product
is M U_j and gives the left expression. The prefix gives the right
expression by cyclic trace. The h,k
coefficients agree on each end since each end lies in a tested
block. Hence take just one identity letter. Put R=R_h and Z=L_h-R.
Write R_i=L_h U_i+X_i and L_j=U_j R+Y_j for the two shifts. Using
the pairs involving h shows that Z, X_i, Y_j all belong to the
middle trace annihilator. At l>=S+2 it is zero, giving the result
immediately. In particular S+2 cells always suffice.

At l=S+1 the remaining equations read

    U_j Z U_i + U_j X_i - Y_j U_i in K.

Every matrix in K has entries of just one row-plus-column parity.
The last two terms are on the opposite parity, so
U_j X_i=Y_j U_i and U_j Z U_i belongs to K. Now A Z B shifts both
indices up by one. Its support lacks the lower antidiagonal S-1 of
K, forcing it to be zero. All lower entries of Z survive this shift,
so Z=0.

The equation A X_u=Y_u A forces

    X_u=x (E_(S-1,0)-E_(S,1)),       Y_u=-X_u.

Indeed the S+2 antidiagonal from the left and the S-2 antidiagonal
from the right must vanish separately. Only the indicated pair of
entries can survive, and equality on the remaining diagonal gives
the sign. Reflection gives X_dn=y (E_(0,S-1)-E_(1,S)), Y_dn=-X_dn.
In B X_u=Y_dn A this implies

    x (E_(S-2,0)-E_(S-1,1)) = -y (E_(0,S-2)-E_(1,S-1)),

with out-of-range units omitted. For S=1 or S>=3 the two expressions
are linearly independent before scaling. Thus X_i=Y_j=0. The amplitude
is Tr(U_i M U_j R), exactly the required form. The reverse inclusion
follows by fixing either endpoint. For S=2 use l>=4 as above.

Iteration places every longer block in V_n. This uses positivity,
since a marginal supported in a subspace puts the full density in
that subspace tensored with the remaining cells. Ordinary stationarity
is enough. No dephasing of the stream is needed.

Why boundaries disappear
--------------------------
Let G_b=Gamma_b^* Gamma_b and G=diag(v_i v_j). Each entry of G_b,
after a rearrangement of its four indices, is an entry of

    [(2 I + A tensor A + B tensor B)/eta]^b.

The operator splits into paths of length d-|delta| indexed by the
difference delta of the two level indices. The unique eigenvector
at eigenvalue one is sum_i v_i |i,i>. All other eigenvalues are
nonnegative and bounded by r=(2+2cos(pi/(S+1)))/eta<1. This gives

    (1-e_b) G <= G_b <= (1+e_b) G,
    e_b = d^2 r^b / min_i v_i^2,

by bounding individual entries. For a sharper computable value use
||G^(-1/2) G_b G^(-1/2)-I||. In particular e_b tends to zero.

For any vector Gamma_(2b+n) C, contracting the two outer b-blocks
against themselves inserts G_b on the outer endpoint pairs. Explicitly
the three-block vector is (Gamma_b tensor Gamma_n tensor Gamma_b)
applied to sum C_ij |p,j>|q,p>|i,q>, summing all i,j,p,q. Replacing
both outer Grams by G leaves the middle state proportional to sigma_n.
For e_b<1 the actual unnormalized middle probabilities of any effect
and its complement are between (1-e_b)^2 and (1+e_b)^2 times the
respective replacement values. This also holds for mixtures. After
normalizing, the probability deviation is at most e_b, maximizing
t b1/(t b1+(1-t)b0)-t over t with b1=(1+e_b)^2, b0=(1-e_b)^2.
Letting b grow proves equality of all finite marginals by stationarity.

For a physical sine ladder itself the stationary density on a single
copy must also be charge diagonal. The store channel is similar to the
same tensor transfer above by conjugating densities with diag(sqrt(v)).
Its unique stationary density is diag(v_i^2). In an orthogonal direct
sum of reducing ladders the compressed diagonal blocks obey this rule.
Coherences between distinct reducing blocks disappear in the store
trace. For a Kraus-level proof using a graded faithful support one can
first dephase the stationary store to obtain that support. It contains
the original support by positivity, so the same reducing blocks also
apply to the original stationary state.

Exact length obstruction
-------------------------
Use the deterministic cycle of S up steps then S down steps, with a
uniformly random starting point. Its store has 2S orthogonal states at
charges 0,1,...,S,S-1,...,1. The cyclic transition emits the step
letter and is a conserving isometry. Every S-window has at most one
turn. If it is u^a dn^b with a,b positive and a+b=S, take the target
column with starting level b and ending level a and subtract the one
starting at b+1 and ending at a+1. The lower wall never binds on
either column, since at most b downward steps are possible. The sole
word reaching upward excursion a is u^a dn^b. Thus the individual
basis vector is in V_S. Reflect for the opposite turn. Constant runs
are already singleton columns. Every shorter window passes all dark
tests too, by marginalization. The output has no holds, so it differs
from the target. At S=2 the pure product of equal holding superpositions
also lies locally in V_3. In fact contract the length-three word with
diag(1,-1,1). Every nontrivial return has just one up and one down
and its two allowed starts cancel. Only the all-hold words remain.
This width-zero source shows why the fourth cell is needed for S=2.

Finite error and arbitrarily long forecasts
-------------------------------------------
Write delta for the local failure probability. For each l>=L let
g_l=1 minus the largest singular value below one of the overlap
between orthonormal bases for V_l tensor cell and cell tensor V_l.
Their two failure projectors sum to at least g_l times the projector
outside V_(l+1). This follows on each pair of principal vectors by
adding and subtracting them. Consequently the failure at n+2b>=L
is at most delta times product_(l=L,...,n+2b-1) (2/g_l). Projecting
and normalizing changes the state in trace distance by at most the
square root of this bound, by purifying and projecting the purification.
Add e_b to bound the trace distance on n forecast cells. This bound
is conservative and only meant for finite lengths. It requires no
bound on hidden memory. The code computes the overlaps at modest sizes.

No error modulus tending to zero works uniformly in forecast length.
Multiply only the u matrix of the target by exp(i theta). Stationarity,
isometry, and ALL classical word probabilities are unchanged. Its
length L support failure is at most L^2 theta^2, by comparing the
phase unitary with identity on the target support. On disjoint
three-cell groups choose fairly between comparing u dn u with u h h
and the reflected comparison. The equal-minus ray is normalized.
On every starting memory the flag probability is exactly

    p = (1-2/eta) sin^2(theta/2) / eta^2.

Indeed the difference matrices are the respective shift times
(exp(i theta)-1)/eta up to a unit phase. Divide squared norms by two
and average over the two orientations. The shift effects sum to
(1-2/eta) I. Therefore the chance of at least one flag in m groups
is 1-(1-p)^m even conditioned on previous outcomes. The unperturbed
source has zero flags. This is an unconditional block-law forecast.

Even one-step conditional forecasts require care. Give a stationary
orthogonal direct sum weight epsilon on the all-hold product, and the
rest on the target. Its error on every target-dark test is at most
epsilon. Conditional on m consecutive holding letters (either kind),
the probability of a shift next is the target value 1-2/eta multiplied
by (1-epsilon)(2/eta)^m / [epsilon+(1-epsilon)(2/eta)^m].
It tends to zero however small epsilon is. Every conditioning history
here has strictly positive target probability.
"""
from math import cos, pi, sin, sqrt, ceil, log, log1p

import numpy as np


def shifts(S):
    a = np.diag(np.ones(S), -1)
    eta = 2+2*cos(pi/(S+2))
    h = sqrt(2/(S+2))*np.sin(pi*np.arange(1,S+2)/(S+2))
    return (sqrt(2)*np.eye(S+1), a, a.T), eta, h


def gram(S, n):
    # Tracing physical words compresses h and k into the equal hold.
    (i,a,b), eta, h = shifts(S)
    d = S+1
    T = (2*np.eye(d*d)+np.kron(a,a)+np.kron(b,b))/eta
    return np.linalg.matrix_power(T,n).reshape(d,d,d,d).transpose(0,2,1,3).reshape(d*d,d*d)


def intersection(S, l):
    ops, eta, _ = shifts(S)
    d = S+1
    G = gram(S,l)
    eig,U = np.linalg.eigh(G)
    assert min(eig)>0.
    inv = (U / np.sqrt(eig)) @ U.T
    G0 = gram(S,l-1)
    first = [inv @ np.kron(np.eye(d),a.T) for a in ops]
    last = [np.kron(a.T,np.eye(d)) @ inv for a in ops]
    # Orders of the 3-by-3 blocks matter. Assemble as (last,first)
    # so that each external free letter labels a basis vector.
    overlap = np.block([[x @ G0 @ y for x in first] for y in last])/eta
    sv = np.linalg.svd(overlap,compute_uv=False)
    dim = d*d+int(S==2 and l==3)
    np.testing.assert_allclose(sv[:dim], 1., atol=1.e-8, rtol=0)
    assert sv[dim] < 1-1.e-6
    return dim,1-sv[dim]


def verify_obstruction(S):
    d = S+1
    for a in range(1,S):
        b = S-a
        v = np.zeros(d*d)
        v[a*d+b],v[(a+1)*d+b+1] = 1,-1
        # Own coefficient is one on u^a dn^b. Its full squared norm
        # being one proves that the other coefficients vanish.
        eta = shifts(S)[1]
        assert abs((v @ gram(S,S) @ v)*eta**S-1) < 1.e-7
    if S==2:
        v = np.diag([1,-1,1]).reshape(-1)
        assert abs((v @ gram(S,3) @ v)*shifts(S)[1]**3-8) < 1.e-10


def phase(S,theta):
    (hold,a,b), eta, h = shifts(S)
    def kraus(x):
        return np.sqrt(h[:,None]/h)*x/sqrt(eta)
    A,B,H = np.exp(1j*theta)*kraus(a),kraus(b),kraus(hold/sqrt(2))
    p = (1-2/eta)*sin(theta/2)**2/eta**2
    F = np.zeros_like(A)
    for up, dn in ((A,B),(B,A)):
        f = up @ dn @ up-H @ H @ up
        F += f.conj().T @ f / 4
    np.testing.assert_allclose(F,p*np.eye(S+1),atol=1.e-13,rtol=0)
    return p


if __name__ == "__main__":
    print(" S   rank at S  rank at S+1   intersection at S+1   gap at S+1   gap at S+2")
    for s in range(1,9):
        d = s+1
        rank,full = [np.linalg.matrix_rank(gram(s,n),tol=1.e-11) for n in (s,s+1)]
        assert (rank,full)==(d*d-s,d*d)
        verify_obstruction(s)
        a,g = intersection(s,s+1)
        _,h = intersection(s,s+2)
        print(f"{s:2} {rank:11} {full:12} {a:21} {g:12.7f} {h:12.7f}")
    print("S=3, small local failure upper bound versus three-cell groups for 95% detection")
    for angle in [.1,.03,.01,.003]:
        p = phase(3,angle)
        copies = ceil(log(.05)/log1p(-p))
        print(f"angle {angle:.3f}   local <= {16*angle**2:.7f}   groups {copies}")
