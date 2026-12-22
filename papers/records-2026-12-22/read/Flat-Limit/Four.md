[All studies](../../ORDER.md) · [Original source](../../collection/Flat-Limit/Four.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When do four readings rule out a flat map?

**Research note · Bounded Observer · 21 December 2026**  
[Guide](README.md) · [Calculation](../../collection/Flat-Limit/four.py) · [Checks](../../collection/Flat-Limit/four.txt) · [Selected Lean statements](../../collection/Flat-Limit/FlatLimit.lean) · [CERN application](Motion.md)

Suppose four labels come with six distances. Give the modeller unlimited Euclidean dimensions, arbitrary coordinates and free scale. What is the smallest percentage by which the modeller must get at least one distance wrong? Three consistent distances always fit a flat triangle. Four labels are the first possible obstruction.

## Exact answer for four distinct labels

Let $D$ be a metric. For real weights with $\sum c_i=0$, $\sum|c_i|=2$, define
$$A(c)=\sum_{i,j:c_ic_j>0}c_ic_jD_{ij}^2,\qquad B(c)=\sum_{i,j:c_ic_j<0}(-c_ic_j)D_{ij}^2.$$
Together the positive weights sum to one and the negative weights to minus one. Hence $B>0$. Put

```math
t^2=\max\{1,\max_c A(c)/B(c)\},\qquad \boxed{\epsilon_*=\frac{t-1}{t+1}}.
```

For **four** points this is the exact minimum of $`\max_{i<j}|D'_{ij}/D_{ij}-1|`$ over Euclidean distances $D'$. For larger tables the expression is still a lower bound. We make no priority claim. This is a small finite version of [Euclidean distortion via semidefinite constraints](https://arxiv.org/abs/math/0509716) and the classical squared-distance criterion.

**Lower bound.** For any Euclidean points $p_i$ and zero-sum weights,

```math
\sum c_i c_j\|p_i-p_j\|^2=-2\|\sum c_i p_i\|^2\le0.
```

An error at most $\epsilon<1$ therefore requires $(1-\epsilon)^2 A\le(1+\epsilon)^2 B$. The maximum exists by compactness. If $t=1$, $-JD^{\circ2}J/2$ is positive semidefinite for the centring projection $J$. Factoring it supplies coordinates. Expanding the squared differences of the resulting vectors reproduces the original entries because the diagonal of $D$ vanishes.

**Matching construction.** Suppose $t>1$ and take a maximizing $c$. No coefficient vanishes. If one vanished the other three points would violate the Euclidean triangle construction. Shrink all within-sign distances by $`1-\epsilon_*`$ and stretch all across-sign distances by $`1+\epsilon_*`$. Let $q(z)$ be the ordered sum with these new squared distances and coefficients $z_i z_j$. For all zero-sum $z$ sufficiently close to $c$ the signs stay fixed. Homogeneity and maximality give $q(z)\le0$ with $q(c)=0$. For any zero-sum $v$ and small enough $h>0$,
$$2h^2q(v)=q(c+hv)+q(c-hv)-2q(c)\le0.$$
Thus the new table satisfies the Euclidean criterion globally. Its centred Gram matrix even has a nontrivial kernel on the zero-sum space, so two dimensions suffice in this nonflat case. This also works for a larger table **if** a maximizing contrast has no zero entries. Zero coefficients are precisely where the extension argument needs more work.

**How the calculation finds the signs.** Restrict the negative half squared-distance form to the three-dimensional zero-sum space. If it has a negative direction, no such direction can have a zero coordinate. There is just one negative eigenvalue and no zero eigenvalue there. Indeed a second nonpositive direction orthogonal for the form could be combined with a strictly negative one to cancel a coordinate while keeping the form negative. The negative cone is a pair of connected opposite cones by diagonalization. Thus any negative eigenvector gives the maximizing sign split up to reversal. Keeping within-sign squared distances fixed, multiply the across-sign ones by $1+h$. For the Gram matrices on this space write $G+hB_0$. The first positive root of its determinant is $h=t^2-1$. Before contact the maximizing contrast is strictly negative.

For any earlier positive root $`h_0<t^2-1`$, the pencil already has a null direction there. The endpoint $G+(t^2-1)B_0$ is positive semidefinite. On the subspace spanned by the two positive eigenvectors of $G$, every strict convex combination with that endpoint is positive definite. A negative direction persists until contact, so an earlier zero is impossible by dimension. Numerically the reciprocal root is the largest positive real eigenvalue of $-G^{-1}B_0$. The code verifies the recovered Gram matrix and the matching witness independently. A numerical decision near zero needs care. The script normalizes by the largest distance, treats eigenvalues above $-10^{-10}$ as nonnegative and reports nonflat counts only above $10^{-7}$ relative error. This does not constitute interval certification of floating-point results.

## A precise frontier for a geometry prover

[AlphaGeometry rule 20](https://github.com/google-deepmind/alphageometry/blob/6777cb586cbb46beed28db12dc72c69770b68337/rules.txt#L20) lets a right triangle's hypotenuse midpoint give equal distances to the endpoints and to the right-angle vertex. That is correct for its Euclidean task. Suppose the intended lengths instead come from the hyperbolic likelihood ruler in [the companion study](../Rescue-Window/Commands/Filters.md).

Write $a,b$ for the hyperbolic cosines of the legs, $c$ for that of the hypotenuse, $m$ for that of the half-hypotenuse and $d$ for that of the median from the right angle. Measure lengths in units of the curvature radius. The right triangle law gives $c=ab$ and $2m^2=1+c$. In the hyperboloid model the midpoint vector is the sum of the endpoint vectors divided by $2m$. Taking its Lorentz product with the right-angle vector gives $2md=a+b$. Hence
$$\boxed{2m(m-d)=(a-1)(b-1)>0}.$$
The median is strictly shorter for every pair of nonzero legs. For two unit legs the median is 0.602081 and the half-hypotenuse is 0.756687. If **all six readings** can move, the sharp unrestricted flat approximation needs just 0.11051% maximum relative error. A discrepancy in a derived midpoint claim can look much bigger than the smallest change in the observations that removes it. The fit is allowed to lose the right angle and exact midpoint. Those restrictions change the experiment.
