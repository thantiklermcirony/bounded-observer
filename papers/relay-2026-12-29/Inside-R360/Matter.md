# Does matter at rest decrease with the number of neighbours?

**R360 · A pointwise Wilson bound and an all-surface covariance theorem**

[R354, scalar energy](../Inside-R354/Energy.md) · [Rational checks](matter.py) · [Output](matter.txt)

Take the finite equal-edge models below. Write $d_i$ for the number of neighbours, $\mu$ for their mean and $E_i$ for the local energy of the filled states. The question about a mean trend is the sign of $\sum_i(d_i-\mu)E_i$, equivalently the least-squares slope when degrees differ. A regular graph has zero covariance and no identifiable slope.

**Two results.** For unit Wilson hopping and Wilson parameter $r\ge1$, greater degree gives strictly lower signed energy at any two sites. For the model on vertices, edges and triangles with no Wilson term, the covariance is strictly negative on every nonregular closed triangulated sphere with the specified coupling. The latter is an averaged statement. Additional tests below cover many graphs at smaller $r$ without proving universality there.

## 1. Two local moments of a spin

Use the Hermitian two-spin Wilson matrix in units of $W/2$ with $W=0.816$. Its on-site block is $rd_i Z$ with $Z=\mathrm{diag}(1,-1)$. Each oriented edge block has both diagonal entries of modulus $r$ and both off-diagonal entries of modulus one. Reverse blocks are adjoints. For example the forward block in a local frame is

```math
\begin{pmatrix}-r u&\bar e v\\-e u&r v\end{pmatrix},
\qquad |u|=|v|=|e|=1.
```

Allow an extra common term $aZ$ on every site, $a\ge0$, and set $`F_i=\tfrac12\mathrm{tr}_i\sqrt{B^2+c^2 I}`$, where $B$ is the resulting matrix and the trace is over the two coordinates of the site. Here we take $E_i=-(W/2)F_i$, with $a=c=0$ on the surface. This sign and normalization agree with half the negative local trace of the absolute physical matrix. For a third uniform direction of momentum $u_0$ use $a=2r(1-\cos u_0)/W$ and $c=2\sin u_0/W$.

Put $b_i=rd_i+a$. At each spin coordinate the spectral mean of $B$ is $\pm b_i$. The second moment is the squared row norm $b_i^2+(1+r^2)d_i$. Convexity of $\sqrt{x^2+c^2}$ and root mean square give

$$
\sqrt{b_i^2+c^2}\le F_i\le\sqrt{b_i^2+c^2+(1+r^2)d_i}.
$$

The squared lower bound at degree $d+1$ exceeds the squared upper bound at $d$ by $(r^2-1)d+2ar+r^2$. This proves the claim at $r=1,1.4$ and for every $r\ge1$, independent of connection phases or neighbour degrees. An average over common momentum values preserves the order. This argument also gives other sufficient ranges when degrees are bounded.

**Smaller Wilson terms.** On the surface put $V=\sum_i(d_i-\mu)^2$, $T=\sum_{d_i<\mu}(\mu-d_i)$ and $U_r(d)=\sqrt{r^2d^2+(1+r^2)d}-rd$. Then

$$
\sum_i(d_i-\mu)F_i\ge rV-\sum_{d_i<\mu}(\mu-d_i)U_r(d_i).
$$

The right side uses only degrees. The remainder $U_r(d)=(1+r^2)/(\sqrt{r^2+(1+r^2)/d}+r)$ increases with $d>0$. On spheres and tori a degree below the mean is at most five. Thus $V/T>2.0711$ suffices at $r=0.5$, and $V/T>1.38$ at $r=0.7$. The criterion can fail on a sphere with only degrees five and six, where $V/T=1$. The two-moment intervals overlap in those cases. Failure of this bound is not a sign reversal.

**Degree-dependent hopping.** If $r=1$ and the edge weight is $g_{ij}=\sqrt6(d_id_j)^{-1/4}$, put $t_i=\sum_{j\sim i}g_{ij}$ and $z_i=\sum_{j\sim i}g_{ij}^2$. Use $t_iZ$ on site and multiply the edge blocks by $g_{ij}$. At zero third momentum replace the endpoints of the previous bound by $t_i,\sqrt{t_i^2+2z_i}$. The baseline obeys

$$
\sum_i(d_i-\mu)t_i\ge\sqrt6\sum_i(d_i-\mu)\sqrt{d_i}.
$$

Indeed $f(x)=(x-\mu)x^{-1/4}$ increases and $g(x)=x^{-1/4}$ decreases. On each edge $f(d_i)g(d_j)+f(d_j)g(d_i)\ge f(d_i)g(d_i)+f(d_j)g(d_j)$. Sum over edges. To test the full covariance, subtract $\sum_{d_i<\mu}(\mu-d_i)(\sqrt{t_i^2+2z_i}-t_i)$ from the exact baseline. A positive remainder suffices. No universal sign is asserted in this variant.

## 2. Matter on all cells

Use a closed connected orientable simplicial triangulation with $\mu\le6$, in particular any triangulated sphere or torus. The vertex graph has Laplacian $L$ and the face dual is simple and cubic, with Laplacian $`L_*`$. Let $D_0$ map vertex values to oriented edge differences and $D_1$ map edge values to oriented face sums. Consistent orientation gives $D_1D_0=0$, $L=D_0^T D_0$ and $`L_*=D_1D_1^T`$. Use the symmetric matrix

```math
B=\begin{pmatrix}
0&D_0^T&0\\ D_0&0&\sqrt\kappa D_1^T\\0&\sqrt\kappa D_1&0
\end{pmatrix},
\qquad\kappa=7.1.
```

Assign to each vertex minus one quarter of the diagonal of $|B|$ there, plus the same negative share of incident edges divided by two and incident faces divided by three. This is the stated one-hand convention. The model here is strictly two-dimensional with no added mass.

For any graph put $`p_i=(\sqrt L)_{ii}`$ and $t_{ij}=(e_i-e_j)^T(\sqrt L)^+(e_i-e_j)$. Use a star for dual quantities. The two edge subspaces in $B^2$ are orthogonal. On a singular vector decomposition, $\sqrt{D_0 D_0^T}=D_0(\sqrt L)^+D_0^T$, and likewise for the dual. Harmonic zero modes have zero weight. Consequently $E_i=-A_i$ with

```math
A_i=\frac{p_i}{4}+\frac18\sum_{j\sim i}t_{ij}
+\sqrt\kappa\left(\frac1{12}\sum_{f\ni i}p^*_f
+\frac18\sum_{e\ni i}t^*_{e^*}\right).
```

This proves the exact cancellation with the corresponding two light components for this model. We will show $\sum_i(d_i-\mu)A_i>0$ whenever degrees differ.

### Low degrees

From [R354](../Inside-R354/Energy.md), $d/\sqrt{d+1}\le p_i\le\sqrt d$ by the second and fourth spectral moments of $\sqrt L$. For the inverse-square-root edge reading, deleting edges increases $t_{ij}$ as long as the tested edge stays present. Indeed for every $z>0$ the inverse of $L+zI$ increases in positive-semidefinite order. Integrate against $dz/(\pi\sqrt z)$. The edge difference is orthogonal to component constants even after deletion.

At a degree-$`d`$ vertex keep only the wheel of its incident triangles. On the dual keep just the $d$-cycle of incident faces. This gives

```math
\sum_{j\sim i}t_{ij}\le
\sqrt{d+1}+\sum_{l=1}^{d-1}\frac1{\sqrt{3-2\cos(2\pi l/d)}},
\qquad
\sum_{e\ni i}t^*_{e^*}\le 2\cot\frac{\pi}{2d}.
```

The first sum is the trace of the wheel inverse square root times the spoke Laplacian. On the radial contrast the two Laplacians have eigenvalue $d+1$, and on each nonconstant rim wave the spoke Laplacian has eigenvalue one. The second trace is the sum of the cycle frequencies $2\sin(\pi l/d)$. These formulas bound $A_i$ above using $`p^*_f\le\sqrt3`$.

### Higher degrees

The edge spectral law at $(e_i-e_j)/\sqrt2$ has mean $(d_i+d_j+2)/2$ for $L$. Convexity of the inverse square root therefore gives

$$
t_{ij}\ge f(d_i+d_j),\qquad f(x)=2\sqrt{2/(x+2)}.
$$

In particular $`t^*_{e^*}\ge1`$ and $`p^*_f\ge3/2`$. Hence at degree $d$,

$$
A_i\ge B(d)+\frac18\sum_{j\sim i} f(d+d_j),
\qquad B(d)=\frac{\sqrt\kappa}{4}d+\frac{d}{4\sqrt{d+1}} .
$$

Take $k=\lceil\mu\rceil$. For a nonregular graph here $4\le k\le6$. At degree exactly $k$, use the tangent to $f$ at $2k$, dropping positive corrections from neighbours below $k$. This yields

$$
A_i\ge C_k-\beta_k\sum_{j\sim i,\ d_j>k}(d_j-k),\qquad
C_k=B(k)+\frac{k}{4\sqrt{k+1}},\qquad
\beta_k=\frac1{16(k+1)^{3/2}}.
$$

The following strict bounds use only square roots. The [integer checks](matter.py) enclose each root between adjacent rational numbers and verify the indicated inequalities.

| $k$ | Upper bound $U$ for all degrees below $k$ | $C_k$ exceeds | $B(k+1)-U$ exceeds |
|---|---:|---:|---:|
| 4 | 3.116 | 3.559 | 0.725 |
| 5 | 4.127 | 4.351 | 0.436 |
| 6 | 5.117 | 5.130 | 0.164 |

### Why the neighbour correction cannot reverse the mean

Subtract $U$ from every reading without changing the covariance. Every degree below $k$ contributes strictly positively, since it is below the mean. At degree $k$ the baseline is above $U$. The only possible loss comes from higher neighbours. Since $0\le k-\mu<1$, each vertex of degree $d>k$ costs at most $\beta_k d(d-k)$ in the sum over degree-$`k`$ neighbours.

That same high vertex contributes at least $0.15(d-k)^2$ by itself. Indeed $B(k+1)-U>0.15$ and $B$ grows by at least $\sqrt\kappa/4>0.15$ per additional neighbour. This more than covers the possible loss, since $d\le7(d-k)$ and $\beta_k<0.006$. The covariance is strictly positive. For a nonregular graph some degree lies below the mean. Reversing the sign gives the required **strictly negative mean slope for the all-cell matter energy**.

The proof uses the dual cubic graph, the incident cycles and the numerical value of $\kappa$. It covers the full spectrum. It does not assert an ordering of individual sites, a sign after subtracting a counterterm proportional to degree, a projected long-wave sign, or a gravitational field equation.
