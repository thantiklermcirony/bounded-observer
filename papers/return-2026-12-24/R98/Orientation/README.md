# Does a different physical interpretation still fit?

[Map](../README.md) · [Scale theorem](../Scale/README.md) · [Exact linear checks](check.py) · [Replay](results.txt)

**Identification theorem.** Suppose the two-system experiment in Scale has a physical realization satisfying its assumptions, full stack rank, $B\ne0$ and the local bracket test below. Among all such realizations the states, effects, local actions and joint channel are determined up to a simultaneous unitary or antiunitary change of basis. Scalar phases of unitary representatives have no operational meaning. The result includes $d=2$. It does not select the absolute physical Hamiltonian between the probed operations.

The finite test involves one more linear system. No single gate matrix needs to be known. The identical-slot assumption and known assignment of product operations are essential to this argument.

## 1 · Measure the algebra of a single record

On the measured traceless space $V$ solve for an alternating bilinear map $L:V\times V\to V$ satisfying
$$
R_g L(X,Y)=L(R_gX,R_gY)
$$
for every local control. Require the solution space to be one-dimensional. The physical bracket $i[X,Y]$ is such a solution because each control is unitary conjugation. The condition is unchanged by a change of linear coordinates.

Take two realizations. Mapping corresponding preparation bases to each other defines an invertible real linear map $\Phi$ on Hermitian matrices. It preserves trace and the common fixed state, intertwines all the local controls and transforms the effects by duality. The scale theorem makes this an isometry for the actual trace inner product. Intertwining and equality of the two-system matrices also give
$$
W'=(\Phi\otimes\Phi)W(\Phi\otimes\Phi)^{-1}
$$
as maps on matrices. The bracket pulled back from the second model is a nonzero multiple of the first. In particular $\Phi$ preserves commutation in both directions.

For a nonzero traceless Hermitian $X$ with eigenvalue multiplicities $n_j$, its commutant inside $V$ has real dimension $\sum_j n_j^2-1$ by block diagonalization. This is maximal exactly at multiplicities $1,d-1$, since moving weight to the larger part increases the sum of squares. Therefore, on the sphere of radius $\sqrt{1-1/d}$ in the Hilbert–Schmidt norm induced by $\mathrm{tr}(X^2)$, the maximizers are precisely $\pm(P-I/d)$ for rank-one projectors $P$.

For $d>2$ these are two disjoint compact connected components. Orthogonality and commuting preservation either preserve both or exchange the two. For $d=2$ they coincide, and every point on this sphere already corresponds to a pure state. After a possible common sign change on $V$, the map therefore induces a bijection on pure projectors preserving $\mathrm{tr}(PQ)$. By [Wigner's theorem](https://doi.org/10.1063/1.1704188) and linear spanning, it is conjugation by a unitary or an antiunitary on all Hermitian matrices. In dimension two this finishes the proof. In higher dimension there is still a possible extra minus sign on $V$.

## 2 · A nontrivial interaction rules out the extra reflection

Remove the unitary or antiunitary basis change, applied simultaneously to both slots. In the antiunitary case this means entrywise conjugation of the joint matrix in product bases followed by local unitaries. This carries channels given by unitary conjugation to channels of the same kind.

Suppose $\Phi$ now acts by $-1$ on $V$. Let $L_0$ denote the two local traceless components of the joint space and $C$ the correlation component as in Scale. On their sum, $\Phi\otimes\Phi$ has signs $(-,+)$. Negating both signs does not change conjugation of the joint channel on the traceless space. Put $S=+1$ on $L_0$ and $-1$ on $C$. Thus $W$ and $SWS$ would both preserve the joint bracket.

Let $D_X(Y)=i[X,Y]$. For $X$ local, $D_X$ preserves both parts, so it commutes with $S$. As $W$ and $SWS$ preserve brackets,
$$
S D_{WX} S = (SWS) D_X (SWS)^{-1}= D_{SWX}.
$$
By orthogonality, $B\ne0$ implies some local $X$ has a nonzero correlation part $Z$ in $WX$. Otherwise $W$ would map the local part onto itself and leave its orthogonal complement invariant. Subtract the local part of the last equation. We get $S D_Z S=-D_Z$. In particular the projection of $D_Z(C)$ onto $C$ vanishes.

But the space of correlation vectors with this property is invariant under **all** local unitary changes of mathematical basis. It is either zero or the whole correlation space. One elementary proof is to span the endomorphisms on one traceless factor by conjugations. Averaging conjugations over diagonal signs projects onto the traceless diagonal. Composing with half the difference between identity and a swap of two basis labels gives the rank-one projection onto the diagonal difference of the two labels. Composing on both sides with arbitrary conjugations gives outer products of the orbit of this difference. That orbit spans every traceless Hermitian matrix, by spectral decomposition and decomposition of trace-zero diagonals into differences. Hence products span all endomorphisms on $C$. This mathematical argument does not ask the observer to perform all these operations.

For $d\ge3$ take $A=\mathrm{diag}(1,-1,0,\ldots)$ and $J$ with ones only in positions $(1,2),(2,1)$. The bracket of $A\otimes A$ with $A\otimes J$ is $A^2\otimes i[A,J]$. Its correlation projection is nonzero since $A^2$ is nonscalar. The invariant space must be zero, contradicting $Z\ne0$. Thus the reflection is impossible.

## 3 · Checks and caveats

For a qubit the reflection is implemented by conjugating entries and applying the Pauli $Y$ unitary. It is already included in the allowed antiunitary freedom. There is no corresponding qubit exception to the identifiability conclusion as stated.

The [script](check.py) uses a cyclic permutation, a phase gate and a rational plane rotation. With an integer Hermitian basis it computes the exact dimension of the commutant of the local action and of the bracket solution space. Both are one in dimensions two and three. For the bracket system the dimensions of the unknown spaces are 9 and 224. The test uses the generators supplied to the simulation. In an exact measured table, the same nullities follow by similarity. Near a rank drop, finite precision needs separate error estimates.

The program also checks the two-slot reflection on 12 random unitary interactions per dimension and an explicit commutator. These are controls for the written proof. Full rank, independent preparation, stability, the dimension bound and physical realizability remain assumptions. Unknown shared memory, unsampled additional states, hidden pre-processing and different dynamics with the same sampled operations can produce other explanations. The inference applies to the operational system at the specified experimental cut.
