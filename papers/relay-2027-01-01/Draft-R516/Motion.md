# Can observers agree while their instruments move?

**R516 · Written derivations · [Guide](README.md) · [Calculations](motion.txt) · [Formal scope](Kernels.md)**

Suppose two observers have each reconstructed the local comparison in [Six](Six.md). The red button at one instrument need have no connection to the red button at another. A transmitted record supplies a test of how to translate. Consistent translation and a universal clock are quite different demands.

## 1. The check on a transmitted record

Use a finite graph of experimental events. Take a common conditional environment for the whole experiment with independent replicas given that environment. Use the same distribution when the setting changes. At each vertex the exact six-source hypotheses hold. A link from $a$ to $b$ is a physical linear positive weight-preserving map $M$ in the current environment. It acts on the emitted record alone and descends to the comparison spaces. This excludes uncontrolled side channels or a device that can consult the history of an earlier replica. Assume the transported copies and target probes can be prepared in the same circumstances.

Let $T_a,T_b$ be the context-dependent identifications derived in Six. Propose a positive trace-preserving qubit map $L$. For each of four affinely independent input markers $P_i$ compare the arrival $Y=MT_aP_i$ against a basis of local records $T_bP_j$. Also compare two separately prepared arrivals from the same input. Expand $LP_i=\sum_j c_j P_j$. The measured number

```math
\mathbb E G_b(Y,Y)-2\sum_j c_j\mathbb E G_b(Y,T_bP_j)+
\sum_{jk}c_j c_k H_{jk}
=\mathbb E\|Y-T_b LP_i\|^2
```

is nonnegative. Zero forces equality almost surely. Four such equalities imply $MT_a=T_b L$ by linearity. This works for mixed arrivals. Omitting the self-comparison would permit a component orthogonal to the tested span. Exact agreement propagates along every tested path and through local comparison trees. With finite adaptive branching, establish it on each possible transcript before summing. A new gate that can read a distinction discarded in the quotient needs a new test.

## 2. A general test without a six-source design

More broadly let $x_i$ be normalized local records varying with a common context. Assume a faithful comparison form and a nonsingular pooled Gram matrix $H$. For a returned branch or a transported record $q$ put $c_i=\mathbb E G(q,x_i)$ and $d=\mathbb E G(q,q)$. Measurements including a branch are weighted by its occurrence, with a zero contribution when it fails. Two independently generated returns in the same environment are needed for $d$. The estimated coefficients $a=H^{-1}c$ give

```math
d-c^\top H^{-1}c=\mathbb E\left\|q-\sum_i a_i x_i\right\|^2.
```

For a comparator this uses up to four independent inputs. If the residual is zero on both branches of every ordered basis pair, the coefficients hold individually almost surely. The linear map from a nominal basis to these records preserves weight, then products by bilinearity, then the comparison form since it is weight of the signed product. Thus its Gram matrix is $H$ in each context and it is injective. This argument makes no claim that all records in the apparatus lie in the chosen span. Small residuals need a continuity argument such as [Stability](Stability.md) for the corresponding model.

## 3. Can the motion come from one generator?

Now suppose the identified maps on the qubit ball are reversible with positive inverse. An affine ball automorphism preserves the unique center and then the norm, so the Bloch maps $R_e$ are orthogonal. Allow local coordinates in $O(3)$. This includes changes of handedness. An isolated record comparison cannot resolve complex conjugation.

On each connected component choose a root and a spanning tree of the underlying unoriented graph. Let $P_v$ be the orthogonal product from root to vertex $v$ along the tree, using inverses when traversing backwards. This is a coordinate operation. For each edge $e:a\to b$ form
$$
H_e=P_b^{-1}R_e P_a.
$$
Tree edges become identity. The others represent closed trips expressed at the root. Root changes conjugate the loop group. The numerical gap below depends on the chosen loop list, while the exact existence test is independent of the tree.

**Criterion.** There are local orthogonal coordinates in which all links are rotations of one fixed qubit Hamiltonian, with a free angle on every edge, if and only if every $H_e$ has determinant $+1$ and
$$
\lambda_{\min}\left(\sum_e(I-H_e)^\top(I-H_e)\right)=0.
$$
Indeed a zero direction is fixed by every loop, by the sum of squared displacements. Choose it as the third coordinate. Every proper orthogonal map fixing it rotates the remaining plane. Conversely rotations of one generator fix the same axis, as do their products. If the hypothesis is true in some coordinates, conjugating to the root preserves it. Related work on noisy frame comparison includes [Bandeira, Singer and Spielman](https://arxiv.org/abs/1204.3873).

A tree alone always passes. Even commuting loops can fail. Half turns about the first and second axes commute and each has a fixed direction, but the sum above is diagonal with entries $4,4,8$. If estimated orthogonal loops have operator errors at most $\epsilon_e$ to a proposed family with a common axis, the measured gap is at most $\sum_e\epsilon_e^2$ by testing the ideal fixed vector. Edge errors add along a product by telescoping orthogonal factors. A gap larger than this budget excludes the common axis. An upper bound below the budget cannot establish one.

If instead every edge duration must be the difference of **one scalar time per vertex**, all loop products must be identity. With arbitrary local frames this is also sufficient, since the tree convention then makes all links identity. Neither passing test determines a time scale, selects a unique Hamiltonian or explains why a clock exists. Prescribed nonzero durations, translations between distinct clocks and composite systems require further conditions.

## 4. A quantitative test if the records are already known to be qubits

This separate bound assumes true qubit inputs, exact local comparison and only positive trace-preserving links on isolated records. At each vertex put nominal Bloch columns in $X$ and their actual counterparts in $Y$, including the six fresh preparations and a separate group for the arrivals of all six from each incoming edge. Record

```math
D=\mathbb E\|X^\top X-Y^\top Y\|_F^2.
```

For each entry, compare independently twice in one environment. If signs are $s,s'$ and the target dot product is $b$, the conditional expectation of $(2s-1-b)(2s'-1-b)$ equals the squared dot error. Redrawing environments separately would square the pooled mean error instead. Sample estimates of this nonnegative expectation can be negative.

Let $`e=\min_{O\in O(3)}\|X-OY\|_F`$ and $\sigma$ be the smallest row singular value of $X$. Then

```math
\mathbb E e^2\le\min\left\{\sqrt{6D},\frac{(1+\sqrt2)D}{2\sigma^2}\right\}
```

with the second term omitted at rank loss. For related methods see [Arias-Castro, Javanmard and Pelletier](https://arxiv.org/abs/1810.09569). Here is a direct proof.

Align $Y$ by singular value decomposition so $XY^\top$ is positive semidefinite. With $A=(X+Y)/2$ and $B=(X-Y)/2$, one has $AA^\top\ge BB^\top$ and $AB^\top$ symmetric. The squared Gram discrepancy is

```math
8\left(\mathrm{tr}(AA^\top BB^\top)+\|AB^\top\|_F^2\right)\ge8\|B\|_F^4/3=e^4/6.
```

For the other bound rotate both coordinate systems together to diagonalize $XY^\top$. Denote diagonal entries of $XX^\top,YY^\top,XY^\top$ by $p_i,q_i,c_i$. Dropping off-diagonal squares gives a lower bound $\sum_i(p_i^2+q_i^2-2c_i^2)$. Put $k=\sqrt2-1$. For each row subtract $2kp_i(p_i+q_i-2c_i)$. The remainder is concave in $0\le c_i\le\sqrt{p_iq_i}$. At zero it is $(q_i-kp_i)^2$. At the other endpoint it is
$$
(\sqrt{p_i}-\sqrt{q_i})^2((\sqrt{p_i}+\sqrt{q_i})^2-2kp_i)\ge0.
$$
Since $p_i\ge\sigma^2$, sum and take expectations for the result.

## 5. From alignment to a finite network experiment

For the six markers let $W$ have columns $(1,u_i)$ and let $\kappa$ be the largest, over the unit ball, of the minimum Euclidean norm of coefficients expressing $(1,r)$ in those columns. Solving the least-norm problem gives the squared norm $(1,r)^\top(WW^\top)^{-1}(1,r)$. The [exact leading minors](motion.txt) show
$$
(WW^\top)^{-1}\prec\mathrm{diag}(91/400,177/200,177/200,177/200),\qquad
\kappa^2<89/80,\qquad \sigma^2>11999/10000.
$$
The last inequality already holds on the six fresh columns. Adding arrivals can only improve that bound.

In one context write $S,I$ for the global Frobenius norms of the aligned errors on fresh and incoming columns respectively. A positive trace-preserving affine qubit map contracts Bloch differences since it maps the ball into itself. On one link the error matrix of the two maps evaluated on **nominal** markers thus has Frobenius norm at most $S+I$. Extend affinely to any state with coefficient cost $\kappa$. Trace distance is half the Bloch separation.

For a finite adaptive experiment using at most $L$ fresh listed preparations and $M$ transmissions along any transcript, compare one operation at a time. Each preparation costs at most $S/2$ and each transmission at most $\kappa(S+I)/2$. Subsequent measurement contracts distinguishability. This uses independent inputs, no entangled spectators and only the comparison instrument and classical decisions as readouts. The comparison branches are covariant under the whole orthogonal group by their Jordan formula. One can equivalently condition on a classical transcript, bound the remaining difference by the sum of the individual input trace distances, then average. Using Cauchy–Schwarz and $S^2+I^2=\sum_v e_v^2$ gives

```math
\mathbb E\,\mathrm{TV}\le\frac12\sqrt{(L+\kappa M)^2+(\kappa M)^2}\sqrt{\sum_v\mathbb E e_v^2}.
```

Reflections preserve these tests on isolated records. They need not be physical channels on half an entangled pair. Required assumptions include context stability across calibration and use. Extending this network estimate to unknown ambient dimension and approximately valid comparison laws is open.
