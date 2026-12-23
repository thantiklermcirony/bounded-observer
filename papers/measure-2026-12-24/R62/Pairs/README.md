# Counting in pairs recovers the curvature of the controls

**R62 · A spectral inverse for a surface with an unmarked receiver**  
[Guide](../README.md) · [Three measured directions](../Median/README.md) · [Four](../Rival/README.md) · [Checks](Checks.md) · [Lean implications](Pairs.lean)

**Question.** A measured geometry combines two controls with a receiver that has its own internal directions. The receiver may rotate by an unknown rule as the controls change. If nobody labels the axes, can we still recover the signed curvature of the controls?

**Answer.** Yes in the following class. The readout needs the spectrum of one measured curvature operator and the intrinsic curvature spectrum of the receiver alone. It requires no common eigenbasis, direction labels, calibrated twisting rate or division by a vanishing determinant. It works for curved receiver spaces when their intrinsic spectrum is supplied. For one receiver direction even that extra calibration is empty.

The key is that removing the single plane spanned by the two controls would leave the unknown part of the spectrum in equal pairs. We need not find that plane. Counting how many readings fall below each threshold recovers the pairs.

## 1. Assumptions and notation

Assume the measured positive metric admits a Riemannian submersion to a surface. This is a map onto the two controls for which the shortest lift of every infinitesimal control displacement has its given length. The directions that do not change the controls are vertical. There are $k\ge1$ of them. The two perpendicular directions are horizontal. Assume the fibers of equal control are **totally geodesic**. In this metric a freely moving state started along a fiber then remains in it, at least locally.

Take the symmetric curvature operator $\mathcal B$ on two-vectors with sign chosen so unit spheres have sectional curvature $+1$. Thus
$$
 \langle\mathcal B(X\wedge U),Y\wedge V\rangle
   =\langle R(X,U)V,Y\rangle .
$$
At one point let $\lambda_1\le\cdots\le\lambda_N$ be its eigenvalues with multiplicity, $s=k(k-1)/2$ and $N=1+2k+s$. Supply the $s$ eigenvalues $\nu_j$ of the intrinsic curvature operator of the vertical fiber **at that point**. Only their unordered list is required. A flat receiver gives $s$ zeros. These are assumptions about the matter metric. Physical spacetime itself need not be flat.

## 2. The reconstruction

For any eigenvalue list $L$ let $n_L(t)$ count its entries at most $t$. Compute the integer step function
$$
 F(t)=\left\lfloor\frac{n_\lambda(t)-n_\nu(t)}2\right\rfloor .
$$
It must be the counting function of a list of $k$ numbers $\mu_1,\ldots,\mu_k$. Each jump inserts as many copies of its location as the jump size. The curvature $\kappa$ of the control surface is
$$
 \boxed{\quad \kappa=\sum_i\lambda_i-\sum_j\nu_j+\sum_{i=1}^k\mu_i .\quad} \tag{1}
$$
In particular a decreasing $F$ rules out the exact assumptions. Another necessary test is $\sum_i\mu_i\ge0$. Neither test suffices to construct a submersion.

### Proof of the pairing

Let $e_1,e_2$ be orthonormal horizontal lifts at the point, $a=\tfrac12[e_1,e_2]^{\rm vert}$ and $m=|a|^2$. The horizontal and mixed sectional identities for totally geodesic fibers are
$$
 \langle\mathcal B(e_1\wedge e_2),e_1\wedge e_2\rangle=\kappa-3m,\qquad
 \langle\mathcal B(X\wedge U),X\wedge U\rangle=|X|^2\langle a,U\rangle^2 ,
$$
where $X$ is horizontal and $U$ vertical. These use [O’Neill’s submersion equations](https://doi.org/10.1307/mmj/1028999604). For the second identity, the horizontal part of $\nabla_{e_i}U$ is obtained by pairing $-U$ with the vertical parts of $\nabla_{e_i}e_j$. Those parts are skew in $i,j$ and the $(1,2)$ entry is $a$. The squared length of the resulting horizontal vector is exactly the second expression. Vertical four-tensor entries are the intrinsic fiber entries by the Gauss equation. Components with three vertical directions and one horizontal vanish, since covariant differentiation along a totally geodesic fiber preserves its tangent fields.

Compress $\mathcal B$ to the orthogonal complement of the one horizontal bivector. The remaining block is the orthogonal sum of the vertical curvature operator and a mixed block $D$. In the order $e_1\wedge U_i$ followed by $e_2\wedge U_i$, polarization of the mixed sectional formula gives

```math
 D=\begin{pmatrix}aa^T&S\\-S&aa^T\end{pmatrix},
 \qquad S^T=-S .
```

Indeed using $X=e_1+e_2$ makes the cross quadratic form vanish for every $U$. This forces the cross block to be skew. The matrix $D$ commutes with $(v,w)\mapsto(-w,v)$, an orthogonal map squaring to minus the identity. Every real eigenspace is therefore even-dimensional. Counting one from each pair gives a list $\mu$ with sum $`\tfrac12\mathrm{tr}\,D=m`$.

### Proof of the count

At threshold $t$ a symmetric matrix has exactly $n(t)$ as the largest dimension of a subspace on which its quadratic form minus $t$ times the identity is nonpositive. Intersect such a subspace with a hyperplane and at most one dimension is lost. Any subspace of the compression also lies in the full space. Thus for the compression count $n_c$,
$$
 n_c(t)\le n_\lambda(t)\le n_c(t)+1,\qquad
 n_c(t)=n_\nu(t)+2n_\mu(t) .
$$
This proves the floor rule **including ties**, even when a supplied $\nu_j$ coincides with a repeated eigenvalue. The trace of the full matrix is $\kappa-3m+2m+\sum\nu_j$. Rearranging proves (1). In particular no inference about the orientation of the hidden plane is needed.

## 3. What an observer with three or four readings can use

These counts refer to the dimension of the measured state space. The number of raw tidal readings can be much larger.

* **Three directions.** With $k=1$ the fiber spectrum is empty. $m=\lambda_2$ and $`\kappa=\mathrm{tr}\,\mathcal B+\lambda_2`$. In three dimensions complementary planes exchange curvature operator eigenvalues with half the scalar curvature minus the Ricci eigenvalues. This is exactly the [sum of the two extreme Ricci eigenvalues](../Median/README.md).
* **Four directions, flat two-dimensional fibers.** Here $s=1$. The mixed matrix is the real form of the Hermitian matrix $aa^T-i S$. Its determinant as a complex two-by-two matrix is $-S_{12}^2\le0$, so its two eigenvalues straddle zero. Compression thus gives $\mu_1,\mu_1,0,\mu_2,\mu_2$. Interlacing pins down $\mu_1=\lambda_2$ and $\mu_2=\lambda_5$. Hence

```math
 \boxed{\kappa=\mathrm{tr}\,\mathcal B+\lambda_2+\lambda_5 .} \tag{2}
```

This covers the [linear plane connection](../Rival/README.md) and also flat totally geodesic fibers without an assumed origin. In that linear example $\mu_1\mu_2=-f^2/4$, so $|f|^2=-4\lambda_2\lambda_5$. There is no division by a small determinant. The formulas agree with the determinant inverse where both apply.

If a four-dimensional apparatus carries a genuine tangent vector with the connection and normalization of [R61](../../R61/UHL.md), the independent necessary check becomes

```math
 \big(\mathrm{tr}\,\mathcal B+\lambda_2+\lambda_5\big)^2+
 4\lambda_2\lambda_5=0.
```

A plane connection for which this fails cannot be that tangent model. Equality alone does not prove the entire model. For example the sign of the rotation is missing.

### Equal vertical curvatures

If all $\nu_j=c$ then for $1\le j\le k$ with **ascending** order,
$$
 \mu_j=c+\min(\lambda_{2j}-c,0)+\max(\lambda_{s+2j}-c,0).
$$
Indeed a pair strictly below $c$ occupies positions $2j-1,2j$ of the compression. Interlacing gives $\lambda_{2j}=\mu_j$, with $\lambda_{s+2j}\le c$. A pair above $c$ has the analogous positions shifted by $s$. For equality both selected entries are $c$. This is also a test of the proposed calibration. A strict gap $`\lambda_{2j}<c<\lambda_{s+2j}`$ is incompatible.

## 4. A case where the vertical curvature also follows

Assume at the point of measurement that all vertical sections have the same *unknown* curvature $c$. If $k\ge4$, the full exact spectrum determines $c$ as well.

To prove this, take the complex eigenspace $E$ of $aa^T-iS$ for a nonzero real eigenvalue $u$. On $E\cap\overline E$, adding the two eigenvector equations gives $aa^T v=u v$. Hence $\dim_{\mathbb C}(E\cap\overline E)\le1$. It follows that $2\dim_{\mathbb C}E\le k+1$. The real mixed block therefore has multiplicity at most $2\lfloor(k+1)/2\rfloor$ at any nonzero value.

* If $k\ge5$ the full multiplicity of $c$ is at least $s-1$. Every other **nonzero** value has multiplicity at most $`2\lfloor(k+1)/2\rfloor+1<s-1`$, since a hyperplane compression changes a given multiplicity by at most one. Thus $c$ is the unique nonzero value meeting the threshold if any does, and is zero otherwise.
* If $k=4$, then $s=6$ and the entire compression is paired. Its eigenvalues are obtained by doubling the even-position full eigenvalues. Its only possible nonzero value of multiplicity at least six is $c$, by the bound four for the mixed multiplicity. Again the absence of such a value means $c=0$.

This is a statement about an exactly known metric of dimension at least six. One four-dimensional spacetime patch cannot have a full-rank map onto more than four independent fields. Additional experimental access to the larger metric would be needed. The [order-statistic refinement](Checks.md) avoids testing multiplicities and bounds the error of the common vertical curvature by twice the operator error.

## 5. Stability and what fails

For (2), an operator norm error at most $\delta$ moves every ordered eigenvalue by at most $\delta$ by the variational principle. The error of $\kappa$ is at most $8\delta$, including near $f=0$. This is an error in the **state-space curvature operator**, not the initial tidal datum.

For arbitrary calibrated vertical spectra compare any two admissible results using

```math
 d(L,L')=\sum_i|L_i-L'_i|=\int_{\mathbb R}|n_L(t)-n_{L'}(t)|dt
```

for sorted lists of equal length. For the second equality count intervals between matched entries. At any fixed threshold their crossing directions cannot oppose one another because the lists are sorted. The floor of half an integer changes by at most the absolute change of that integer. The reconstruction therefore gives
$$
 d(\mu,\mu')\le d(\lambda,\lambda')+d(\nu,\nu'),\qquad
 |\kappa-\kappa'|\le2[d(\lambda,\lambda')+d(\nu,\nu')].
$$
This bounds differences of compatible fits. A noisy list failing the exact count test may first need to be enclosed in a measurement interval.

Both geometric restrictions matter. A [screw projection of flat space](../Rival/README.md) can yield many different base curvatures even with intrinsically flat fibers if they are not totally geodesic. Conversely projecting a product of two surfaces onto either one gives totally geodesic fibers but can reverse the sign of the inferred curvature if the vertical spectrum is unknown. The count recovers a property conditional on the model. It does not force the universe to be a surface or to use this matter law.

[Algebra](Pairs.lean) checks count inversion, the two-direction formulas and stability arithmetic. [Independent computational checks](Checks.md) exercise the symmetric matrices. The general geometric theorem uses the written proof above. Its purpose here is to identify what is measurable. No claim of priority is made.
