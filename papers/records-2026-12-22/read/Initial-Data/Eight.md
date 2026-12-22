[All studies](../../ORDER.md) · [Original source](../../collection/Initial-Data/Eight.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Eight directions suffice to test linearity in curvature

[Guide](README.md) · [Matter test](Reach.md) · [Exact calculation](../../collection/Initial-Data/eight.py) · [Log](../../collection/Initial-Data/eight.txt) · [Classical argument](Context.md)

Before imposing frame covariance on the response, how many initial time directions force its second derivatives in curvature to vanish?

**Answer in four dimensions.** Eight suitably chosen directions suffice. For every seven directions a nonzero quadratic response passes their linear tests. The lower bound concerns the algebraic problem before frame covariance is imposed. It gives no minimum number of experiments to observe gravity.

## 1. What each direction tests

At fixed Minkowski metric let $X$ be the 20-dimensional real space of algebraic curvatures. Consider a symmetric contravariant response $F:U\to S^2 V$ on an open $U\subset X$, with $\dim V=4$. A timelike covector $n$ defines six changes of the electric curvature block, spanned by

```math
 D(n,q)=(n\wedge q)\otimes(n\wedge q),\qquad q\in V^* .
```

In an adapted frame these change the $R_{0i0j}$ entries by spatial dyads. Each respects the algebraic Bianchi identity. At $R$ test
$$
 n_a (DF_R[D(n,q)])^{ab}=0\qquad\text{for every } q,b. \tag{1}
$$
All fourteen independent spatial and mixed components stay fixed in that frame. [Four streams](Reach.md) or [four waves](Waves.md) motivate (1) from rates on solutions.

If (1) holds on an open patch for the same directions in the chosen coordinates, differentiate for $C^2$ response in *every* curvature direction $Z$. The symmetric bilinear map $H=D^2F_R$ obeys
$$
 n_a H(D(n,q),Z)^{ab}=0 . \tag{2}
$$
Isolated values would not imply (2). [The main proof](Dynamics.md) also gives an alternative using curves of solutions. On an open patch for $C^1$ response, locally smooth by convolution inside the domain. The constant coefficient equations (1) persist. If all smoothings are affine, their limits are affine on smaller balls, as seen by recovering coefficients at 21 affinely independent points. Local formulas agree where they overlap.

## 2. Sharp upper bound by exact elimination

Use the first eight covectors below. Normalization has no effect and signs can be reversed. All are strictly timelike. The last two rows serve a separate first-derivative check.

    6   -3    4   -3
    6    2    5    0
    6    4   -2    2
    6    0    5    3
    6    2   -4   -2
    6   -4    0    3
    6   -4    0   -4
    6    3   -2   -4

    6    2    3    4
    6   -1   -3   -4

Use bivector order $01,02,03,12,13,23$. Keep the upper triangle of the symmetric curvature matrix except $R_{01,23}$, determined by $R_{01,23}-R_{02,13}+R_{03,12}=0$. Take six $q=e_i+e_j$, $1\le i\le j\le3$. Since $n_0\ne0$, their dyads after wedging span the required six dimensions. For the ten outputs use $a\le b$.

The [exact elimination](../../collection/Initial-Data/eight.py) uses the following certificate.

1. Encode a linear map $L$ in 200 coordinates, output first. For each normal, each $q$ and each free output index $b$, insert the row computing $n_a L(D(n,q))^{ab}$. For eight normals this matrix $A$ has 192 rows. Its rank modulo 1009 is 164. Hence there are 36 free coordinates for one such map over that field.
2. View $H$ temporarily as twenty linear maps, one for each input coordinate of $Z$. Each belongs to the preceding kernel. Use its computed basis to represent all 20 maps with 720 coefficients.
3. Enforce $H(e_i,e_j)=H(e_j,e_i)$ for $`i<j`$ and all ten outputs. This gives 1,900 rows. Elimination returns zero nullity. The full integral system consisting of (2) and symmetry therefore has zero kernel modulo 1009. Some maximal minor is nonzero modulo 1009, so that minor is nonzero over the reals. This inference uses the full system with integer entries. It needs no assumption about whether a modular null vector lifts to a real one.

Thus $H=0$. Scaling every spatial entry of the normals by the same positive factor at most one preserves the result. This is an invertible linear change on covectors acting also on inputs and outputs of (2). The equation uses only contraction and exterior products. This rank argument does not change the physical spacetime metric. It shows that a cluster of arbitrarily close timelike directions can work in exact arithmetic.

## 3. Why seven directions are insufficient

For any four covectors, the union of their electric subspaces spans at most 18 dimensions. For four independent covectors use them as a basis. Each subspace has dimension six and each pair shares the square of its common bivector. These six duplicated coordinates give at most $4\cdot6-6=18$. For dependent tuples the upper bound follows by continuity of minors, or by using all $q$ in a fixed spanning selection. Thus a nonzero linear functional $\ell$ on curvature annihilates those four subspaces.

For the remaining three normals choose a nonzero vector $z$ annihilated by all three. Then
$$
                     F(R)=\ell(R)^2 z\otimes z
$$
passes (1) in all seven directions at every curvature. Its Hessian is nonzero. One may add this response with a small coefficient to the Einstein response and retain the six-dimensional spatial rank near zero for those directions. The added term uses extra fixed tensors. It shows exactly why the algebraic eight-direction bound is sharp **before** requiring Lorentz covariance. It supplies no competing covariant dynamics.

## 4. Independent proof with nine directions

Set $D_{ij}=D(n_i,n_j)$ for pairs among the first nine rows. The [calculation](../../collection/Initial-Data/eight.txt) verifies by nonzero minors that every four rows are independent and that the 21 squares from every seven rows span all 20 dimensions. For disjoint pairs $ij,kl$, (2) and symmetry in the inputs show
$$
 H(D_{ij},D_{kl})\quad\text{is annihilated by }n_i,n_j,n_k,n_l .
$$
The result is zero because the four span the covectors. For each fixed pair the other seven directions therefore give zero against every second argument. Span again in the first slot to conclude $H=0$. The [Lean proof](../../collection/Initial-Data/Constraint.lean) checks the two-span implication separately from the finite rank certificates.

There is a proof without computation when an open set of normals is available. For fixed independent $n_i,n_j$, complementary pairs are dense among pairs of normals. By continuity of the bilinear map at a fixed point, the same conclusion holds against all their squares. These squares span curvature. Indeed an annihilating dual algebraic curvature tensor has zero sectional numerator on an open set and thus on all pairs by polynomiality. Polarizing $C(x,y,x,y)=0$ first in $x$ and then in $y$ gives $C(x,y,z,w)=-C(x,w,z,y)$. Combined with pair antisymmetry this makes it alternating in the last three indices, so the cyclic Bianchi identity forces $3C=0$. One can represent any such dual functional by an algebraic tensor using the natural pairing, or use any auxiliary basis to identify the dual for this span calculation.

## 5. A first-derivative cross-check

The ten normals give rank at least 190 on first derivatives by the same elimination. At most 190 is possible, since for any symmetric two-tensor $B_{cd}$ the linear map
$$
 L(R)^{ab}=\varepsilon^{acij}\varepsilon^{bdkl}R_{ijkl}B_{cd}
$$
passes (1) for every normal. Here $\varepsilon$ denotes the alternating volume tensor. The ten maps are independent as $B$ varies. On a simple square the formula restricts $B$ to the two-plane annihilated by the two generating covectors and applies a nonsingular area form in that plane on both indices. If this always vanishes, the restriction of $B$ to every two-plane vanishes. The rank for ten is therefore exactly 190. For nine or fewer the maximum rank for nine is at most $216-36=180$. For generic nine normals the 36 pairwise duplications are independent because a relation between them would give at each fixed $n_i$ a dependence among the eight tensors $D_{ij}\otimes n_j$. The latter are independent generically, as can be checked by fixing $n_i$ as first basis element and projecting $n_j$ to the remaining three coordinates. Eight generic cubic powers in three variables are independent since their span has dimension ten by polarization. The bound extends to degenerate configurations by continuity of minors. This calculation does not replace the second-derivative test.

## 6. Why a mathematical direction count does not set a laboratory tolerance

Use the displayed coordinates and ordinary coefficient norms for this error diagnostic. Normalize each row of $A$ to length one. Write $\sigma$ for its smallest positive singular value and $\tau$ for the smallest singular value of the symmetry test on 20 copies of its kernel in orthonormal bases. For the eight rows the first rank is exactly 164. The upper bound follows from the 28 independent duplications as above. The second test is injective by §2.

For a symmetric array $H$ suppose the norm of the stacked first-test residuals on its 20 slices is at most $e$. Project its slices orthogonally onto the kernel of $A$. This changes the stacked array by at most $e/\sigma$. The operator taking pairwise antisymmetric differences has norm $\sqrt2$, so the projected array has norm at most $\sqrt2 e/(\sigma\tau)$. Thus

```math
                  \|H\|\le (1+\sqrt2/\tau)e/\sigma .
```

[Conditioning estimates](../../collection/Initial-Data/precision.txt) from [precision.py](../../collection/Initial-Data/precision.py) give a multiplier near 40,700 for the listed directions and 4.6 billion with speeds divided by eight. These are conservative bounds in the chosen coordinate norms and floating-point estimates of the factors. They apply to errors in derivative tests. A raw measurement of a single curvature or pressure is several inference steps away.

