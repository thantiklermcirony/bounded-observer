# The four-dimensional Regge kernel from the volume of a Voronoi cell

**R572 · mathematical argument on paper.** In the flat periodic setting below, if all linearized edge equations vanish, then every first-order deficit angle vanishes separately. The argument pairs a sign condition on each Voronoi cell with an exact cancellation over the torus.

## 1. The claim and its scope

Take a locally finite face-to-face triangulation of Euclidean four-space by positive-volume 4-simplices, periodic under a full-rank lattice of translations with finite quotient. Assume strict Delaunay, so each simplex has a circumsphere with every other vertex strictly outside. Label objects in a lifted star before taking the quotient. This keeps distinct incident copies separate, including copies of the same edge orbit. Sum over orbits with incidence multiplicities.

Use squared lengths $s_{ij}=|p_i-p_j|^2$, periodic real variations $x_{ij}=\delta s_{ij}$, triangular hinges $h$, their areas $A_h$, interior dihedral angles $\theta^\sigma_h$, and deficits $\epsilon_h=2\pi-\sum_{\sigma\supset h}\theta^\sigma_h$. Put

```math
I=\sum_h A_h\epsilon_h,\qquad K=D_s^2 I,\qquad Bx=(\delta\epsilon_h(x))_h.
```

**Theorem.** At this flat embedding, $\ker K=\ker B$. The equality also holds on the limits described in §5, including either resolution at an isolated generic 3–3 wall and the two-simplex resolution at an isolated generic 2–4 wall. Section 6 gives the local change of the Hessian.

By the Euclidean simplex Schläfli identity $`\sum_{h\subset\sigma}A_h\,d\theta_h^\sigma=0`$ and flatness, the row of the Hessian on a lifted edge is

```math
(Kx)_{ij}=\sum_{k:\,ijk\text{ a triangle}}
\frac{\partial A_{ijk}}{\partial s_{ij}}\,\delta\epsilon_{ijk}(x).
\tag{1}
```

This proves one inclusion immediately. To prove the other, allow all variations of the edge lengths. The variations need only give compatible face metrics, as any length variation does at first order. A global deformation of the embedding is **not** assumed.

## 2. A fourth derivative with one term per hinge

Fix a vertex $i$. For its neighboring vertices $j$ write $u_j=p_j-p_i$, let $P$ have rows $u_j^\top$ and set $b_j=|u_j|^2/2$. The Voronoi cell, relative to $p_i$, has inequalities $u_j\cdot y\le b_j$. It is simple. The nearby cell with the same normals and supports $t_j$ has volume polynomial

```math
V(t)=\mathrm{Vol}_4\{y:Py\le t\}.
```

Use the polynomial for this fixed combinatorial type. It is homogeneous of degree four, since vertices are linear in $t$ and a fixed triangulation of the cell computes its volume. Use the **unnormalized** normals $u_j$. Define the full fourth derivative $G=D^4V$ and its action on symmetric matrices by

```math
(GT)_{jk}=\sum_{l,m}\partial_j\partial_k\partial_l\partial_m V\,T_{lm}.
```

All sums here use ordered indices with no factorial. Support translations $t\mapsto t+Pz$ preserve volume, so $(GT)P=0$. For two distinct nonmeeting facets $\partial_j\partial_k V=0$ throughout the chamber, so all entries of $G$ containing that pair vanish.

Assign the symmetric matrix $T=T^i(x)$ by

$$
T_{jj}=x_{ij},\qquad
T_{jk}=\frac{x_{ij}+x_{ik}-x_{jk}}2
\quad (ijk\text{ a triangle}).
$$

Take all unassigned entries zero. These values are precisely the first Gram variations of the vectors $u$ within each simplex. Set $M^i=GT^i$ and $Q_i=\langle T^i,M^i\rangle$ with the ordinary sum of entrywise products. We claim for distinct $j,k$ meeting at a dual face that

$$
M^i_{jk}=S_{ijk},\qquad
S_{ijk}=\frac{\delta\epsilon_{ijk}(x)}{A_{ijk}}.
\tag{2}
$$

Set $S_{ijk}=0$ for absent triangles. In particular the off-diagonal answer is invariant under changing the center from $i$ to $j$ or $k$.

**Proof.** Two facet derivatives give the area of the common polygon $F(t)$ divided by the transverse Jacobian,

```math
\partial_j\partial_k V(t)
=\frac{\mathrm{Area}\, F(t)}{|u_j\wedge u_k|}
=\frac{\mathrm{Area}\, F(t)}{2A_{ijk}}.
```

Indeed moving the first facet a support increment translates it a distance equal to that increment divided by its normal length. Moving the second within the first uses the length of the projected second normal. Their product is the wedge norm.

Let $E$ be the orthogonal complement of the span of $u_j,u_k$. In the intersection plane use the origin in their span solving the two support equalities. Each active side $l$ of $F$ has projected normal and support

$$
a_l=u_l-\alpha_l u_j-\beta_l u_k\in E,\qquad
r_l=t_l-\alpha_l t_j-\beta_l t_k.
$$

Write $r=Rt$. The planar area Hessian $H$ in the supports $r$ satisfies, with $l\sim m$ denoting cyclic neighbors,

$$
H_{lm}=\frac1{|a_l\wedge a_m|}\quad(l\sim m),\qquad
H_{ll}=-\sum_{m\sim l}\frac{a_l\cdot a_m}{|a_l|^2 |a_l\wedge a_m|}.
$$

Other off-diagonal entries are zero. The off-diagonal formula follows by the same two support derivatives in dimension two. Translation invariance gives $\sum_m H_{lm}a_m=0$, yielding the diagonal formula after a dot product with $a_l$.

On each diagonal and adjacent pair, $U=RT^iR^\top$ gives the variation of the projected Gram matrix $(a_l\cdot a_m)$. To see this, realize the length variation inside the simplex $ijklm$, possible by openness of positive-definite Gram matrices. The terms from differentiating the projection coefficients lie along $u_j,u_k$ and are orthogonal to the other projected vector. The surviving terms are exactly $U_{lm}$. The planar Hessian needs no entries beyond these pairs and diagonals.

The angle between $a_l$ and $a_m$ is the interior dihedral angle $`\theta^{ijklm}_{ijk}`$, as the transverse section through the hinge is the sector generated by these two rays. Group in $\langle H,U\rangle$ both off-diagonal terms and the corresponding summands of the two diagonal terms. Each unordered cyclic pair contributes

```math
\frac{2U_{lm}-(a_l\cdot a_m)
 \left(U_{ll}/|a_l|^2+U_{mm}/|a_m|^2\right)}
 {|a_l\wedge a_m|}
 =-2\,\delta\theta^{ijklm}_{ijk}.
```

This last equality differentiates the normalized dot product. Each simplex around the hinge occurs once in the cycle. Thus $\langle H,U\rangle=2\delta\epsilon_{ijk}$. Dividing by $2A_{ijk}$ proves (2). The support derivatives kept the normals fixed throughout. The length variation entered only through the contraction with $T^i$.

## 3. The row identity and exact cancellation

From $M^iP=0$, subtract $u_j\cdot\sum_k M^i_{jk}u_k/2$ from $`(M^i b)_j`$ to obtain

```math
(M^i b)_j
=\frac12\sum_{k\ne j}S_{ijk}\,u_k\cdot(u_k-u_j)
=4(Kx)_{ij}.
\tag{3}
```

Indeed $u_k\cdot(u_k-u_j)=(s_{ik}+s_{jk}-s_{ij})/2$ and Heron's identity gives $\partial_{s_{ij}} A_{ijk}=(s_{ik}+s_{jk}-s_{ij})/(16A_{ijk})$.

The second identity holds for **every** periodic $x$,

$$
\sum_i Q_i=0.
\tag{4}
$$

For each lifted edge $ij$ use the two translation identities at its ends,

$$
M^i_{jj}(p_j-p_i)+\sum_k S_{ijk}(p_k-p_i)=0,
$$

$$
M^j_{ii}(p_i-p_j)+\sum_k S_{ijk}(p_k-p_j)=0.
$$

Subtracting them and using $p_i\ne p_j$ gives $M^i_{jj}+M^j_{ii}+\sum_k S_{ijk}=0$. The off-diagonal contribution of one triangle at center $i$ is $S_{ijk}(x_{ij}+x_{ik}-x_{jk})$. Summing over its three centers gives exactly $S_{ijk}(x_{ij}+x_{jk}+x_{ki})$, since each edge occurs twice with positive and once with negative sign. The diagonal contribution on edge $ij$ is $(M^i_{jj}+M^j_{ii})x_{ij}$. It cancels the corresponding off-diagonal sum by the two-end identity. This proves (4) including periodic identifications.

## 4. Why a null vector cannot hide a nonzero first-order deficit

Use the volume-polynomial algebra $\mathbb R[\partial_1,\ldots,\partial_m]/\mathrm{Ann}(V)$, with $m$ the number of facets. Let $D_T=\sum_{jk}T_{jk}\partial_j\partial_k$ and $L_b=\sum_j b_j\partial_j$. In dimension four, degree two is primitive precisely when $L_bD_T V$ is identically zero. This polynomial is homogeneous linear with gradient $Mb$. The homogeneous quadratic $D_TV$ has Hessian $M$.

[Timorin, Theorem 5.1.1](https://doi.org/10.1070/RM1999v054n02ABEH000134) gives the Hodge–Riemann sign $(-1)^2=+1$ for a simple convex 4-polytope. Positive rescalings of the normals are invertible diagonal changes of support coordinates. Thus

$$
Mb=0 \quad\Longrightarrow\quad
Q=D_T^2V\ge0,\qquad
Q=0\ \Longleftrightarrow\ D_TV\equiv0\ \Longleftrightarrow\ M=0
\quad\text{on this subspace}.
$$

If $Kx=0$, (3) makes every site primitive. Now (4) forces each $Q_i=0$. Hence every $M^i$ vanishes, and (2) gives $Bx=0$. This completes the strict case.

## 5. Passing through a wall without losing a Voronoi facet

Take a limit from one strict chamber with fixed incidences and a full-rank limiting period lattice. Assume the face-to-face triangulation survives with all 4-simplex volumes positive, and each listed edge retains a Voronoi facet of positive three-volume in the limit. We allow a nonsimple Voronoi vertex and zero-area dual polygons. We still use the simplicial triangulation on the chosen side to evaluate $K$ and $B$ at the limit.

First, $G$ extends continuously from this side. For example, triangulate each simple cell along flags using the average of each face's vertices as its interior point. Each vertex is obtained by solving its four incident support equalities. The determinant of their normal matrix has absolute value $24$ times the corresponding simplex volume, bounded away from zero along the final part of the path. Thus the signed determinants computing the chamber volume polynomial have continuous coefficients all the way to the limit. Equations (2)–(4) pass to that limit, since simplex angles and their differentials remain smooth. At the wall $G$ means this specified limit.

At one site define $A w=(bw^\top+wb^\top)/2$ and let $A^\top$ be its adjoint for the entrywise pairing. By symmetry and homogeneity,

$$
A^\top G T=Mb,\qquad C=A^\top G A=2D^2V(b).
$$

Here $D^2V(b)$ extends to the **actual** support Hessian of the limiting cell. For off-diagonal entries use the common face area divided by the wedge norm as in §2. A positive-area common face persists, since its relative interior away from other inequalities persists by solving the two support equalities. Conversely a disappearing face has area tending to zero by compactness and convexity. In a fixed incident pair the wedge norm stays positive by the simplex-volume assumption. Nonincident pairs give zero. Translation identities then determine the diagonals. All facets are genuine and distinct, so [Izmestiev, §2 and Theorem A.10](https://arxiv.org/pdf/0704.0349) applies at the limit too. The support Hessian has corank four with kernel exactly the support translations $Pz$.

In particular $C$ has constant rank, its Moore–Penrose inverse $C^+$ is continuous and $GA$ annihilates $\ker C$ by translation invariance. Define

$$
W=G-GA C^+ A^\top G.
$$

On the strict side, $T'=T-A C^+ A^\top G T$ is primitive since $A^\top G T$ lies in the range of $C$. Also $\langle T,WT\rangle=\langle T',GT'\rangle\ge0$ by §4. Hence $W$ stays positive semidefinite in the limit. If $Kx=0$ there, (3) gives $A^\top G T^i=0$ at each site. Thus $Q_i=\langle T^i,WT^i\rangle$. Equation (4) makes each of these zero. Positive semidefiniteness implies $WT^i=0$ and hence $GT^i=0$. Equation (2) finishes the wall proof.

For an isolated, full-dimensional six-site co-spherical circuit with every five sites affinely independent, the convex hull facets are the tetrahedra left after deleting two vertices with opposite signs in the affine dependence. Indeed the two omitted heights over the tetrahedron's hyperplane have signed weighted sum zero. The tetrahedron is supporting precisely when these heights have the same sign. A pair is therefore a hull edge exactly when the remaining four vertices include both dependence signs. All edges survive for a 3–3 wall. For a 2–4 wall the only pair absent from the hull edges is the minority pair, which occurs only in the four-simplex resolution. In the unchanged exterior and on hull edges the dual facets remain genuine by Delaunay–Voronoi duality. Thus the stated wall proof applies on both sides of a 3–3, and on the two-simplex side of a 2–4. It also covers simultaneous changes satisfying the stated limit hypotheses.

This argument needs control of the support Hessian at the limit, independent of any choice of general Hodge–Riemann theory for nonsimple cells. Compare also [Timorin, Theorem 5.1.2](https://doi.org/10.1070/RM1999v054n02ABEH000134) for transition polytopes. The disappearing-facet case requires the separate calculation below.

## 6. A signed rank-one formula for six sites in four dimensions

Let $p_0,\ldots,p_5$ form an affine circuit with signs split 3+3 or 4+2 and every five affinely independent. Fix cofactor normalization

```math
\lambda_a=\pm(-1)^a\det[(1,p_i^\top)]_{i\ne a},\qquad
\sum_a\lambda_a=0,\qquad \sum_a\lambda_a p_a=0.
```

The initial sign is common to all indices, and $`|\lambda_a|=24\mathrm{Vol}_4(\sigma_a)`$ for the simplex $\sigma_a$ omitting $a$. Set

$$
D=\sum_a\lambda_a |p_a|^2,\qquad v_{ij}=\lambda_i\lambda_j.
$$

The two triangulations consist of simplices $\sigma_a$ omitting positive and negative indices respectively. Call them $+$ and $-$. To see the sign convention, interpolate the lifted heights $|p_i|^2$ affinely on $\sigma_a$. At $p_a$ the omitted height minus its interpolant is $D/\lambda_a$. Thus for $D>0$ the positive omissions form the lower hull, the locally Delaunay choice. The other triangulation forms the upper hull. The signs reverse when $D<0$. The equation $D=0$ gives one sphere through all six sites.

In all 15 squared-edge coordinates, zero-padding missing edges, put

$$
H_\pm=-\sum_{\sigma\in\pm}\sum_{h\subset\sigma}
 dA_h\otimes d\theta^\sigma_h.
$$

We use these angular terms because they assemble to (1) in the flat complex. The exact local difference is

```math
\boxed{\displaystyle H_+-H_-=
-\frac{D}{8\prod_{a=0}^5\lambda_a}\,v v^\top.}
\tag{5}
```

**Proof.** For $h=ijk$ and complementary indices $l,m,n$, let $f_h$ be the sum of interior dihedral angles incident to $h$ on the positive side minus the sum on the negative side. When the six points move in four-space without changing the affine signs, the two triangulations give the same boundary angles. A triangle interior to just one triangulation contributes a constant signed $2\pi$. Thus $df_h$ annihilates all variations of distances induced by varying the positions.

Those variations have rank 14. Fixing the first five points up to infinitesimal Euclidean motion uses rigidity of a nondegenerate simplex. The distances to those five then pin the sixth infinitesimally since their directions span four-space. This gives rank $6\cdot4-10=14$. The nonzero vector $v$ annihilates the same tangent space by $\sum_a\lambda_a=\sum_a\lambda_a p_a=0$. Hence $df_h$ is a multiple of $v^\top$.

Only $\sigma_n$ contributes to $\partial_{s_{lm}} f_h$. In its transverse plane fixing the other lengths leaves the two projected norms fixed and varies their dot product by $-ds_{lm}/2$. Thus

```math
\partial_{s_{lm}}\theta^{\sigma_n}_h
=\frac1{2|a_l\wedge a_m|}
=\frac{A_h}{|\lambda_n|},
\qquad
df_h=\frac{A_h}{\lambda_l\lambda_m\lambda_n}v^\top.
```

The second equality in the angle derivative uses $|\lambda_n|=2A_h|a_l\wedge a_m|$. For each edge $ij$, Heron's identity and $\sum_k\lambda_k s_{ik}=D$ now give

```math
\sum_{k\ne i,j}\lambda_i\lambda_j\lambda_k A_{ijk}\,
\partial_{s_{ij}}A_{ijk}
=\frac{\lambda_i\lambda_j}{16}
 \sum_k\lambda_k(s_{ik}+s_{jk}-s_{ij})
=\frac{v_{ij}D}{8}.
```

The two extra summands at $i,j$ vanish. Substitute into $-\sum_h dA_h\otimes df_h$ to obtain (5).

For $D>0$ the coefficient in (5) is positive for 3+3 and negative for 4+2. At $D=0$ the matrices agree after zero-padding. For four positive omissions the added interior edge $e$ joins the negative pair. The two-simplex matrix has zero row and column there. For a single replacement with its own independent edge coordinate, the invertible change

```math
x'_e=x_e+\sum_{f\ne e}v_f x_f/v_e
```

decouples one negative square on the four-simplex Delaunay side. At the wall that square vanishes. In a larger assembly this decoupling requires the edge to occur only in the replacement and the other terms to be independent of $x_e$. For a 3–3 flip the rank-one sign alone gives no global inertia count. Section 5 controls the kernel at that wall.

The Pachner-move factor and its relation to co-sphericity have precedents in [Dittrich and Steinhaus, §5](https://arxiv.org/abs/1110.6866) and [Dittrich, Kamiński and Steinhaus](https://arxiv.org/abs/1404.5288). Equation (5) supplies the normalization and sign used here. No priority claim is made.

## 7. A quantitative estimate independent of the number of periods

The argument also bounds a small curvature response by a small residual in the edge equations. Use the Euclidean norm for vectors, the entrywise Euclidean norm for matrices, and their induced operator norms. Put $L_i=G_i A_i C_i^+$, $y_i=M^i b_i$, and

```math
\alpha=\max_i\|W_i\|,\qquad
\beta=\max_i\|C_i^+\|,\qquad
\gamma=\max_i\|L_i\|.
```

Here $A_i$ is the support map of §5. The constants depend on the local geometry, and remain unchanged upon repeating the same cells in any finite cover. With the hypotheses of §§1–5,

```math
\boxed{\displaystyle
6\sum_h\left|\frac{\delta\epsilon_h(x)}{A_h}\right|^2
\le 32\left(\sqrt{\alpha\beta}+\gamma\right)^2
\sum_e |(Kx)_e|^2.}
\tag{6}
```

Indeed by (4) and §5,

```math
0\le\sum_i\langle T^i,W_iT^i\rangle
=-\sum_i\langle y_i,C_i^+y_i\rangle
\le\beta\sum_i\|y_i\|^2.
```

As $W_i$ is positive semidefinite, $`\|W_iT^i\|^2\le\alpha\langle T^i,W_iT^i\rangle`$. Apply the triangle inequality in the direct sum over sites to $M^i=W_iT^i+L_i y_i$. This bounds the norm of the list of matrices $M^i$ by $\big(\sqrt{\alpha\beta}+\gamma\big)$ times the norm of the list of vectors $y_i$. Each triangle appears in six ordered off-diagonal entries of that list of matrices by (2), while each edge occurs twice with multiplier four in the list of vectors by (3). Squaring yields (6).

Equations (2)–(4) and (6) also work for a complex variation transforming by a fixed unitary character under lattice translations, with the equations evaluated on the lifted triangulation. Use the Hermitian pairing conjugate-linear in the first slot. In (4) the off-diagonal contribution at $i$ is now $`S_{ijk}(\overline{x}_{ij}+\overline{x}_{ik}-\overline{x}_{jk})`$, and the diagonal contribution from the edge $ij$ at $i$ is $`M^i_{jj}\overline{x}_{ij}`$. These products are periodic and the same cancellation holds. The real symmetric forms extend to Hermitian forms with the same sign bounds. This gives the corresponding kernel equality at each character.

The estimate controls linearized deficits. It gives no mesh-independent bound on the full edge variation modulo gauge. The constants may deteriorate when a genuine facet or simplex degenerates.

## 8. Reproduction and boundaries

Run `python four.py` with NumPy, assertions enabled and [tables572.py](tables572.py) alongside it. The [test script](four.py) and [recorded output](four.txt) give four local circuit comparisons and a periodic 16-site example on the $`A_4^*`$ lattice. For the latter the script computes $G$ using [Lawrence's vertex volume formula](https://doi.org/10.1090/S0025-5718-1991-1079024-2) with two generic directions. Independently, squared-distance matrices give the angular blocks of $K$. The tests compare the full coefficient arrays in (3) and (4), check agreement at the three centers of each triangle and test the projected form $W$ numerically. These are floating-point checks.

The kernel statement concerns an infinitesimal, Euclidean, flat-background model. The proof uses dimension four, Voronoi convexity, strict Delaunay or the specified limits, and periodic cancellation without boundary terms. It supplies neither a derivation of dimension and metric from observer assumptions nor an empirical test of gravity.
