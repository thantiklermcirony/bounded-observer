# The sign count on a periodic simplicial grid

**R572 · Conditional lattice theorem · Written argument with an exact polynomial certificate**  
[Exact calculation](grid.py) · [Transcript](grid.txt)

A periodic grid with $N$ corners has exactly $N-1$ positive directions for the Hessian below, after removing the flat variations. This holds in three and four dimensions for the specified grid, and throughout a neighborhood of its homogeneous shape. The neighborhood can be chosen independently of the periods. The sign count comes from one positive direction per nonconstant Fourier mode. In four dimensions the same calculation gives the entire frequency dependence of the absolute determinant.

## 1. The model and the count

Let $d=3$ or $4$. Take generators given by the rows of an invertible matrix $A$ with

$$
 AA^\top=s^2(I-\mathbf1\mathbf1^\top/(d+1)),\qquad s>0.
$$

At each lattice point take every permutation of the $d$ steps. Its successive partial sums, including zero, form one simplex. This is the Kuhn triangulation in generator coordinates. Use a periodic quotient by any sublattice of index $N$, keeping edge types and periodic images distinct. This convention matters on small quotients. Each cell has $m=2^d-1$ edge variables, one squared length per nonempty binary row $t$. The action on this flat Euclidean background is the sum over codimension-two faces of face measure times deficit angle. Reversing its overall sign swaps the positive and negative counts. Fourier analysis of the length Hessian on simplicial grids has an established history, including the discussion of the hypercubic specialization in [Dittrich, §5](https://arxiv.org/pdf/2105.10808). The generator Gram matrix matters here.

| Dimension | Positive | Negative | Null before removal |
| --- | ---: | ---: | ---: |
| 3 | $N-1$ | $3(N-1)+1$ | $3(N-1)+6$ |
| 4 | $N-1$ | $10(N-1)+5$ | $4(N-1)+10$ |

The null counts include the spatially constant cell strains. Holding those fixed removes that freedom. There are no extra zero modes on this grid.

## 2. Building the exact symbol

Let $V=|\det A|/d!$ and $T=6V/s^6$. Write the Fourier Hessian as $K=TQ$. To build $Q$ set $s=1$ since the physical Hessian in squared lengths scales as $s^{d-6}$. Label the simplex vertices $0,\dots,d$ in chain order. The squared length at separation $r$ is $r(d+1-r)/(d+1)$. The Gram matrix $g$ of barycentric gradients is the cycle Laplacian. Indeed, omitting vertex zero, the cumulative Gram has entries $\min(i,j)-ij/(d+1)$. Its inverse is the tridiagonal matrix with diagonal 2 and adjacent entries $-1$. Restore vertex zero by the vanishing sum of the gradients.

Here is the local formula used in the certificate. For an edge $f=(a,b)$ let $\partial_f$ differentiate in its squared length. Denote by $A_{ij}$ the measure of the face omitting $i,j$. Inverse Gram differentiation gives

$$
 \partial_f g_{ij}=(g_{ia}g_{jb}+g_{ib}g_{ja})/2.
$$

The interior dihedral angle satisfies $\cos\theta_{ij}=-g_{ij}/\sqrt{g_{ii}g_{jj}}$. The two-height volume formula gives $A_{ij}=d(d-1)V\sqrt{g_{ii}g_{jj}-g_{ij}^2}$. Therefore

$$
 A_{ij}\partial_f\theta_{ij}=d(d-1)V
 \left[\partial_f g_{ij}
 -\tfrac12g_{ij}\left(\partial_f g_{ii}/g_{ii}
                    +\partial_f g_{jj}/g_{jj}\right)\right].
$$

Summing this over $`i<j`$ gives zero by the row sums of $g$ and its derivative. Thus the first variation of the action contains only variations of face measures multiplied by deficits. All deficits vanish at the background. The local contribution to $Q_{ef}$ is the symmetrization of

```math
 -\frac1{6V}\sum_{i<j}
 (\partial_e\log A_{ij})\, A_{ij}\partial_f\theta_{ij}.
```

The logarithmic derivative uses the length of a segment in dimension three and Heron's squared triangle area in dimension four. These expressions are rational. For local edge $e$ denote its starting vertex in generator coordinates by $o_e$ and its type by $t_e$. At phases $z_j=e^{ik_j}$ add this entry times $z^{o_f-o_e}$ in slot $(t_e,t_f)$ over all permutations.

## 3. One determinant settles all nonconstant modes

Put $D_t=(z^t-1)t$, a row of an $m$ by $d$ matrix $D$. The displacement matrix is $B=2DA$. Moving corners within flat space gives $QD=0$. At the zero frequency every vector $t\mapsto tSt^\top$ for symmetric $S$ lies in the kernel by varying the cell. The certificate checks both identities directly. For nonzero frequency, $D$ has rank $d$. Choose singleton rows for each $z_j\ne1$, then for each remaining index pair it with one chosen index. The same construction works for the linearized rows $(t u)t$ in any nonzero wave direction $u$.

Let $J$ denote the singleton rows. The exact Laurent identity is

$$
 \det Q_{J^c,J^c}=C_d(z)\prod_{j=1}^d |1-z_j|^2,\qquad C_3=-1,\qquad C_4=6P.
$$

For $d=4$ append $z_5=(z_1z_2z_3z_4)^{-1}$ and write

```math
 \sum_{j=1}^5 z_j=5-a+ix,\qquad
 \sum_{j<l}z_jz_l=10-b+iy.
```

The small expression for the determinant is

```math
\begin{aligned}
 P={}&2400(9a+2b)^2+600a^2(6a+b)\\
 &-a(2544x^2+896xy+16y^2)\\
 &-b(552x^2+208xy+8y^2).
\end{aligned}
```

**Exact check.** The [script](grid.py) expands the determinant by appending one row at a time to all column subsets, with the sign from the new inversions. Each matrix-entry exponent has coordinates between $-1$ and $1$. At most $r=m-d$ entries are multiplied, so encoding the exponent vectors as balanced digits in base $2r+1$ never aliases two attainable vectors. The right side is constructed separately, using $(z+z^{-1})/2$ for the real part and $(z-z^{-1})/2$ for $i$ times the imaginary part of each phase monomial. All coefficients match, including the vanishing terms. The four-dimensional determinant has 3,237 nonzero coefficients, of which the quotient alone has 781. This is a finite computer-assisted identity with integer and rational arithmetic.

**Strict positivity.** The two sums have magnitude at most 5 and 10. Hence $a,b\ge0$, $x^2\le10a$ and $y^2\le20b$. With $2xy\le x^2+y^2$ the two subtractions together cost at most $29920a^2+15840ab+2240b^2$. Thus

$$
 P\ge164480a^2+70560ab+7360b^2>0
$$

except where $a=0$, which requires all five phases equal to one.

**The apparent zeros of the chosen minor.** For any set $I$ of $d$ rows,

$$
 \det Q_{I^c,I^c}=C_d(z)|\det D_I|^2 .
$$

To prove this, first suppose the singleton determinant is nonzero. Let $U$ have orthonormal columns spanning the complement of the image of $D$. Then $Q=U(U^\dagger Q U)U^\dagger$. Complementary minors of the unitary matrix with column blocks $U,D(D^\dagger D)^{-1/2}$ give
$|\det U_{I^c}|^2=|\det D_I|^2/\det(D^\dagger D)$.
Taking ratios proves the formula. Continuity extends it to every phase. For each nonconstant mode some $D_I$ is invertible, so the physical block has rank $r$ and its inertia is constant on the connected punctured torus.

## 4. One frequency fixes the signs

At $z_1=\cdots=z_d=-1$, remove the singleton rows and columns. The retained coordinate subspace is a complement to the kernel. For $d=3$ the resulting eigenvalues are $2,-4,-4,-2$. For $d=4$, ordering types by weight then increasing binary mask, the exact symmetric elimination pivots are

$$
 -8,-15/2,-20/3,-12/5,96/5,-24,-8,-15/2,-20/3,-5,-36.
$$

At zero omit the singleton and pair coordinates. These determine any cell strain, so the remaining subspace is a complement. The pivot is $-2$ for $d=3$, and the pivots are $-8,-15/2,-36/5,-7,-12/7$ for $d=4$. These rational computations are in the certificate. Real inertia on the periodic quotient equals the sum over its $N$ characters since conjugate pairs give twice the complex count on one mode. This proves the table.

## 5. The determinant weight and its long-wave limit

For nonconstant modes define the real log-magnitude used for a constrained fluctuation with the displacement volume removed,

```math
 F(k)=\tfrac12\log\left|\det
 \begin{pmatrix} K&B\\ B^\dagger&0\end{pmatrix}\right|
 -\log\det(B^\dagger B).
```

The complementary-minor proof gives $\det(U^\dagger Q U)=C_d\det(D^\dagger D)$. In the orthonormal frame of section 3 the augmented determinant has magnitude $|\det(U^\dagger K U)|\det(B^\dagger B)$. Hence the entire mode dependence is explicit,

$$
 F(k)=\tfrac12\log\frac{T^r |C_d(z)|}{4^d\det(A)^2}.
$$

In three dimensions this is constant. In four take $\theta_i=k_i$ for the first four indices and $\theta_5=-\sum_i k_i$ near zero. Set $R=\sum_{i=1}^5 \theta_i^2$. Then $a=R/2+O(R^2)$, $b=3R/2+O(R^2)$ and $x,y=O(R^{3/2})$, giving

$$
 C_4=900^2 R^2 + O(R^3).
$$

The quadratic form $R$ equals $s^2 k^\top(AA^\top)^{-1}k$. Thus the inverse square root has the low-frequency power of two scalar massless factors in this metric. This says nothing by itself about the spins of propagating fields. The Hessian has both signs. A real Gaussian integral over all directions would diverge. The absolute determinant defines a weight once chosen, and deriving it from an integral would require a separate contour prescription.

## 6. Stability under small homogeneous changes in four dimensions

Keep the combinatorics and vary the generator matrix near the reference. At zero frequency ten independent strains remain in the kernel. The five negative pivots persist. Near zero use the unitarily equivalent symbol in which phases refer to edge centers instead of starts. Inversion of the lattice sends each simplex to a translated simplex of reversed order. Every separation between two edge centers therefore appears with its negative and the same real coefficient. This centered symbol is even in $k$, so it equals its zero-frequency value plus $O(|k|^2)$, smoothly and uniformly over nearby generator matrices.

Write $k=\rho u$ with $|u|=1$. Each order-11 principal minor has a smooth factor $\rho^{12}$, since terms with more than five zero-frequency columns vanish by rank. More explicitly, multilinearity leaves at least six columns divisible by $\rho^2$. Changing the edge phases does not affect principal minors. At the reference the sum of these minors divided by $\rho^{12}$ has a strictly positive limit at every $u$. Indeed $C_4/\rho^4$ tends to a positive value by section 5, and the sum of squared gauge minors divided by $\rho^8$ tends to a positive value by the directional rank argument. The positive normalization $T^{11}$ does not affect the sign. Compactness of the direction sphere makes this lower bound uniform for small $\rho$ and nearby shapes. Away from zero, the sum of minors remains positive by compactness of the remaining torus. The displacement kernel persists. Thus no additional null can occur, and continuity gives the same inertia throughout a sufficiently small connected shape neighborhood for every period.

This uniform argument uses translation symmetry, inversion, and the explicit flat geometry. It does not cover arbitrary independent corner motions, changes of triangulation or a time interpretation. The proof is written and computer assisted. No formalization of the determinant calculation is claimed.
