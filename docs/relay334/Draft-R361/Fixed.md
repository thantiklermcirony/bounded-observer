[R361 review draft](README.md) · [Reading guide](../README.md) · [Archived source](../../../papers/relay-2026-12-29/Draft-R361/Fixed.md) · [Lean index](../../../proofs/relay334.md) · [Rebuild](../build.py)

# A fixed torus can distinguish two identical pairs of defects

[Two regular worlds](Flat.md) · [Exact checks](../../../papers/relay-2026-12-29/Draft-R361/fixed.py) · [Output](../../../papers/relay-2026-12-29/Draft-R361/fixed.txt)

**Result.** Keep the same periodic lattice, vertex count and clock. Flip two disjoint edges in two different arrangements. The entire list of vertex degrees agrees, hence every degree-only assignment of total room agrees. Yet for **every positive function** $r(d)$ the staggered pair has strictly higher plain vacuum energy than the aligned pair. The flow contribution has the same weak ordering. This applies to the bosonic part of the place-size test. It leaves possible cancellation against signed matter open. Both comparisons can use the same spin convention because these two operators are independent of spin. Fixed periods refer to the original marked lattice. Flips can change the intrinsic geometry. The net degree deficit is zero, with nonzero local deficits.

## 1. Construction and proof

Take vertices $(p,y)$ modulo $(2N,2h)$ with $p=y\bmod 2$, neighbours $(\pm2,0),(\pm1,\pm1)$ as displacements, and the elementary triangular faces. Choose $k\ge2$, $N\ge 2k+3$, $h\ge 2k+1$. In $`0<y<h`$ replace the edge $(z-1,k),(z+1,k)$ by $(z,k-1),(z,k+1)$, with $z=1+(k\bmod 2)$. Call this half $a$ and its translate by $(2,0)$ half $b$. Glue each to a reflected lower half under $y\mapsto-y$. Compare $aa$ and $ab$. Both have four degree-five and four degree-seven vertices with all others degree six.

Let $L$ be the unit-edge graph Laplacian and $`R=\mathrm{diag}\,r(d_v)`$. For the plain energy $`E=\tfrac12\mathrm{Tr}\,\sqrt{R^{-1/2}LR^{-1/2}}`$, use

```math
E=\frac1{4\pi}\int_0^\infty s^{-1/2}
\log\frac{\det(L+sR)}{\det(sR)}\,ds .
```

Apply the scalar identity to each eigenvalue. Integration by parts followed by $s=\lambda u^2$ gives $2\pi\sqrt\lambda$ before the prefactor, and a zero mode contributes zero.

For $s>0$ split the positive matrix $L+sR$ on rows $0,h$ and the two open halves. Let $C$ denote the common boundary block, $A_i$ the interior blocks and $B$ the common coupling from an interior to the boundary. Eliminating both interiors leaves

$$
S_{ij}=C-BA_i^{-1}B^\top-BA_j^{-1}B^\top,\qquad
S_{ab}=(S_{aa}+S_{bb})/2 .
$$

The determinant is $\det A_i\det A_j\det S_{ij}$. Translation gives equal determinants for the two interiors and for $S_{aa},S_{bb}$. For positive $P,Q$, the ratio $\det((P+Q)/2)^2/(\det P\det Q)$ is the product of $(1+\lambda)^2/(4\lambda)\ge1$ over eigenvalues of $P^{-1/2}QP^{-1/2}$. Equality requires $P=Q$. Thus the integrand for $ab$ dominates that for $aa$.

**Strictness.** At $k=2$ inspect the diagonal at $(0,0)$ of $BA_i^{-1}B^\top$. It sees two neighbours $(-1,1),(1,1)$. The coefficient of $1/s$ for $a$ minus $b$ is $1/r(7)-1/r(6)$. If this vanishes, the coefficient of $1/s^2$ is $-1/r(6)^2$ because the latter neighbour acquired one edge. Thus strictness holds on an open interval of large $s$.

More generally inspect the boundary vertex $(z-k+1,0)$. Expand the interior inverse for large $s$ as

$$
A_i^{-1}=\sum_{j\ge0}(-1)^j s^{-1-j} R_i^{-1}(L_{ii}R_i^{-1})^j .
$$

Each summand in this diagonal travels from the boundary into the half, makes $j$ interior steps (diagonal stays allowed), and returns. The closest affected point $(z,k-1)$ requires $k-1$ steps, all $(1,1)$, uniquely. Its translated counterpart cannot be reached that fast. There is no wrap at these lengths. The first possible difference at $j=2(k-2)$ is the unique trip out and back, with coefficient $r(6)^{-2(k-2)}(1/r(7)-1/r(6))$. When this vanishes, at $j=2(k-2)+1$ the extra diagonal unit at that point gives $-r(6)^{-2(k-1)}$. Any affected endpoint at depth $k$ needs at least $k$ steps each way. Using the new edge also requires at least $k$ steps to its far endpoint and at least $k$ to return. This proves strictness for arbitrarily separated patches.

Consequently every fixed-radius additive subtraction built from unmarked local graph neighbourhoods also fails on sufficiently large examples. Choose $k$ larger than the radius plus two. The two patches are then farther apart than twice the radius even in the union of original and flipped edges. Each changed neighbourhood sees at most one patch, and each isolated patch has exactly the same translated collection in the two examples.

## 2. The flow cannot undo it

For coherently oriented faces the matrix $D_1D_1^\top$ before weighting is the dual unit Laplacian. Multiply by any fixed $\kappa>0$ and give each face mass $2\sum_{v\in f} r(d_v)/d_v$. Boundary vertices are untouched, so each half determines its own face masses. In reflected coordinates the dual matrix plus $s$ times the mass matrix has diagonal blocks $H_i,H_j$ and cross block $-TT^\top$, where each column of $T$ is $\sqrt\kappa$ times the selector of the incident half-face for a boundary edge. It is the Schur complement of the identity in

```math
\begin{pmatrix}
I&-T^\top&-T^\top\\
-T&H_i+TT^\top&0\\
-T&0&H_j+TT^\top
\end{pmatrix}.
```

Here half-faces meeting the cuts are indexed by their boundary edges, with the remaining faces ordered arbitrarily. This enlarged matrix is positive with unchanged determinant. Eliminate the two interiors instead and apply the same midpoint inequality. Translation preserves both half mass determinants. Hence $E_{\rm flow}(ab)\ge E_{\rm flow}(aa)$ and $16E+12E_{\rm flow}$ increases strictly.

## 3. Separately, invariant total room forces affinity

Suppose $\sum_v f(d_v)$ is unchanged under all legal simplicial edge flips on each such fixed marked torus. Write $\delta_j=f(j+1)-f(j)$. Use coordinates $(x,y)$ mapped to $(2x+y,y)$ above. In the unit square $a=(0,0),b=(1,0),c=(0,1),d=(1,1)$ the flip $bc\to ad$ on the original lattice gives $\delta_5=\delta_6$. If $a$ has degree $j$ while $b,c,d$ retain degree six, the same flip gives $\delta_j=2\delta_5-\delta_6$.

To produce these tests set $u_i=(-i,0),v_i=(-i,-1)$. For $i=1,\ldots,N-3$ flip $u_i v_{i-1}\to av_i$ then $u_i v_i\to au_{i+1}$. Finish with $u_{N-2}v_{N-3}\to av_{N-2}$. Each step extends the fan at $a$ by one vertex. The two faces at the next diagonal are the last fan triangle and the original next strip triangle. Newly connected vertices are distinct from the old neighbours and from each other before wrapping. All prefixes leave the central test legal, covering $6\le j\le 2N+1$.

For smaller degrees restart from the lattice. List the neighbours of $a$ in order as $b,A=(1,-1),B=(0,-1),C=(-1,0),D=(-1,1),c$. Flip successively $aB\to AC$, $aC\to AD$, $aD\to Ac$. These give degrees $5,4,3$. The last also raises $c$ to seven, so the central test there reads $\delta_3+\delta_6=\delta_5+\delta_6$. Thus $f$ is affine on $3,\dots,2N+2$ on this one size, and on all degrees at least three for a universal law. Conversely the torus identity $\sum_v d_v=6V$ suffices. Normalizing $f(6)=1$ leaves $1+x(d/6-1)$, with $0\le x<2$ for positivity at every degree. Total room alone does not select $x=1$.

## 4. Reproduction

Run `python fixed.py` to check every fan step and central flip on three sizes. The script also compares exact integer determinants at $s=\kappa=1$ with $r(d)=1,d,1+(d-6)^2$ for the two arrangements. It clears mass denominators for the dual operator. Only the printed relative differences use floating point. These spot checks supplement the all-$`s`$ argument. No matter sector or empirical data enter them.
