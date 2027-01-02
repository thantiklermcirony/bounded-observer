# Which collisions dominate? An independent audit and a conditional proof

[Independent check](checkphase.py) · [Recorded output](checkphase.txt)

**Scope.** The local phase note's script reports 15 continuum determinant slopes, three compact endpoint comparisons, one flat-valley ray and three evaluations of its assumed exponent at $q=8$. It never integrates a neighborhood or tests a massive operator. Its 22 passes do not prove an equilibrium phase diagram. The following argument supplies a separate measure calculation for a precisely specified substitute weight. It remains a written proof for review.

## 1. Model and conclusion

Fix $q\ge2$, four unitary links with product Haar measure, and the gauge-fixed R560 ring action S. Equivalently for the estimates, S can be any positive cost comparable above and below by positive constants to the sum of squared pair commutators. For the R560 action the terms involving the identity link supply the lower bound. Commutator expansion of the other relative products, with unitary factors of norm one, gives the upper bound.

On the complex traceless matrices define

```math
 F_\mu=(\mathrm{Ad}_{V_\mu}-\mathrm{Ad}_{V_\mu^\dagger})/(2i),
 \quad D=I_2\otimes F_1+i\sum_{j=1}^3\sigma_j\otimes F_{j+1}
```

with Pauli matrices. In logarithm charts $V_\mu=e^{iH_\mu}$, $`F_\mu=\sin(\mathrm{ad}_{H_\mu})`$ where $`\mathrm{ad}_H X=[H,X]`$. Set

```math
 Z=\int e^{-\beta S}\det(D^\dagger D+m^2 I)^{N/2}\,dV,\qquad
 m=\beta^{-\alpha},\quad N=1,2,\ldots,\quad\alpha\ge0 .
```

Use $\alpha=\infty$ for $m=0$. This chooses a positive singular-value regulator. At zero mass the weight is exactly $|\det D|^N$. The argument also works for the linear commutator model on bounded regular logarithm patches containing the witnesses below. The genuine R560 stack has a different operator, additional modes and a bulk weight depending on height. No equivalence or uniform proportionality of its determinant to this one has been shown.

For a partition with k parts and $S_2=\sum n_i^2$, put $b=\min(\alpha,1/4)$ and $c=\min(\alpha,1)$. Define
$$
 E=\tfrac32(q^2-S_2)+(S_2-k)+2N[(S_2-k)b+(k-1)c].
$$
Then at fixed parameters $Z\asymp\beta^{-\min E}$, with **one additional factor $\log\beta$ for odd $q\ge3$, $N=2$, $\alpha\ge1$ and for $q=2$, $\alpha=0$**. Here $\asymp$ denotes two-sided constant bounds, without claiming a leading constant. The second exception is the pure-gauge logarithmic valley under a bounded positive weight. These results concern a local hierarchy of clusters, not an observed spacetime, a lasting non-Abelian interaction or a new symmetry of generic fluctuating links.

## 2. Control all intermediate scales

Put $t=\beta^{-1/2}$ and $s=\sqrt t$. Work on finitely many logarithm charts with bounded density, as in R560. Chord-to-angle comparison on their spectral arcs gives $`\|[H_\mu,H_\nu]\|\le C u t`$ when the pair commutators of the links have norm at most $u t$. Treat $u=1$ and then dyadic shells $u=2,4,\ldots$ with tail penalty $e^{-c_0 u^2}$. Constants in the estimates below may grow polynomially with u. All norms in fixed size are equivalent. Common scalar parts have bounded volume.

In any current block of size n take the maximum norm r of the four traceless parts. Stop at $r\le s$, or at a singleton. Otherwise choose the largest matrix and split its ordered eigenvalues at a largest gap. For a binary split into sizes $n_1,n_2$ put $h=n^2-n_1^2-n_2^2$, $z=1$. The same formulas work for a separated multiple split with $`z=\#\text{children}-1`$. Use dyadic r. The gap is at least a constant times r. In an eigenbasis of this one matrix the other three off-block pieces are at most $C(u)t/r$, by the commutator entries. The compressed child commutators therefore cost at most $C(u)t+C(u)^2t^2/r^2\le C'(u)t$. Depth is bounded by q, so the polynomial allowance suffices. Use Frobenius norms so child radii do not increase.

The volume per split is bounded by

```math
 C(u)\ r^h\,r^{4z}(t/r)^{3h}=C(u)t^{3h}r^{4z-2h}.
```

Indeed the angle variables of the selected matrix have compact volume with Jacobian the product of squared cross-block eigenvalue differences, bounded by $C r^h$. This follows by differentiating the off-block conjugation directions, which on each complex entry multiply by the corresponding eigenvalue difference. Retain full Hermitian blocks inside each child. The other three matrices rotate isometrically. The four relative center coordinates contribute $r^{4z}$. A leaf of size n costs $O(s^{4(n^2-1)})$. This disintegration never charges an internal gauge orbit twice.

### A determinant upper bound without inverting a possibly singular off-block

Decompose the color space orthogonally into interchild entries O and relative centers C at each node, and traceless leaf entries B. Assign scales
$$
 w_O=r,\quad w_C=t^2/r^3,\quad w_B=s .
$$
For the root take radii bounded above by a fixed constant. For any unit vector in O or B with local scale a equal to r or s, the norm after $`\mathrm{ad}_{H_\mu}`$ is at most $C(u)a$. The internal scalar cancels and every ancestor off-block has size at most $C(u)t/r_{\rm anc}\le C(u)s$. For a center at radius r the bound is $C(u)t/r$ and its image lies only in that node's O and ancestor O spaces.

Consequently each entry between spaces i and j of the linear commutator is bounded by $C(u)\sqrt{w_iw_j}$. For two ordinary spaces use the smaller of their norm bounds. A center only couples to an O with radius $R\ge r$, where $t/r\le\sqrt{(t^2/r^3)R}$. For the sine correction use $\sin L-L=L f(L)L$ with bounded f on this compact spectral interval. The single-application bounds are all $O(C(u)\sqrt{w_i})$, so the same estimate holds for the correction. This step also handles the compact derivative's extra zeros when distinct phases differ by multiples of $\pi$.

Enlarge each scale to $v_i=\max(m,w_i)$. In the doubled matrix

```math
 \begin{pmatrix}mI&D\\-D^\dagger&mI\end{pmatrix}
```

divide each row and each column by the square root of its scale. All remaining entries are bounded polynomially in u. The determinant of the doubled matrix is $\det(m^2I+D^\dagger D)$. Including spin multiplicity, the original weight is at most $C(u)\prod_i v_i^{2N\dim i}$, with dimensions counting color alone.

### Optimization over the whole tree

Write $r=\beta^{-\gamma}$, capping radii above 1 at 1 up to fixed constants. The ordered node coordinates obey $0\le\gamma_{\rm parent}\le\gamma_{\rm child}\le1/4$. Each node contributes the exponent
$$
 \tfrac32h+(4z-2h)\gamma+
 2N[h\min(\alpha,\gamma)+z\min(\alpha,1-3\gamma)] .
$$
A leaf contributes $(n^2-1)(1+2Nb)$. The sum is concave. Every ordered scale vector is a convex combination of step vectors with all coordinates 0 or $1/4$, by thresholding the vector at a uniformly chosen level. Hence the minimum occurs on a step vector. Nodes at 0 split macroscopic clusters and all smaller descendants at $1/4$ telescope into their internal dimensions because $h+z+\sum(n_j^2-1)=n^2-1$. This gives precisely E above.

For clarity about logarithms, triangulate by ordering all nodes consistently with ancestry, then subdivide at the finitely many kinks of the displayed minima. On each resulting fixed polytope the exponent is affine. Its excess bounds a positive constant times distance to its minimizing face, by writing points as convex combinations of vertices and separating the vertices of strictly larger cost. A dyadic mesh of step $O(1/\log\beta)$ contributes at most $O((1+\log\beta)^f)$ times the optimum power for a minimizing face of dimension f. Indeed a tube of j mesh widths has at most that many points times a polynomial in $1+j$, and the penalty decays geometrically in j. The polynomial factors in u sum against the shell penalty.

## 3. Minima and their degeneracies

Remove the constant $3q^2/2-2Nc$ from E. Minimize $A S_2+B k$ with $A=2Nb-1/2$ and $B=2N(c-b)-1$.

* Below $1/4$, $B=-1$. When A is negative, the cheapest fixed-k shape has one large part and $k-1$ singletons. Its cost is concave in k, so compare only one cluster with all singletons. Nonnegative A favors singletons immediately. The endpoint crossing is $`\alpha_*=(q-2)/(4Nq)`$.
* Above or at $1/4$, $A=(N-1)/2$. Replacing n singles by one part changes the cost by $(n-1)(An-B)$. At $\alpha<3/4$ singletons win. At $3/4$ all partitions tie for $N=1$, and singles and pairs in any combination tie for $N\ge2$.
* Above $3/4$, $N=1$ selects one cluster. For $N\ge2$, $`2A<B\le4A`$. Splitting n into 2 and $n-2$ saves $4A(n-2)-B$ for $n\ge4$. A triple costs $4A-B$ more than a pair and a singleton. Pairing two singletons saves $B-2A$. Thus even q selects all pairs. Odd q selects pairs and one singleton, with the alternative of one triple and the remaining pairs only at $N=2,c=1$. Two triples cost $6A-B>0$ more than three pairs.

A fixed tree's threshold vertices strictly refine their partition at every step, hence increase k. The only possible minimizing intervals require tied powers with different k. At the lower crossing for $q>2$ every intermediate coordinate strictly increases the exponent above its endpoint interpolation by the kink in $\min(\alpha,\gamma)$. At the upper crossing the analogous strict kink is in $\min(\alpha,1-3\gamma)$. There is no logarithm at either of those crossings. At $q=2,\alpha=0$ the single split is flat. At the odd-q triple tie only two consecutive k values minimize and there is at most one free scale. This proves the stated upper bounds.


## 4. Matching lower bounds and the generic rank witness

Use the separated block coordinates of section 2, now for an arbitrary k-way split at a fixed scale. Take $H_1$ block diagonal with strictly increasing scalar centers in a small arc, all differences below $\pi/2$. Give the remaining three matrices zero centers for the witness. In each nontrivial leaf use internal matrices $H_1^{\rm tr}=0$ and $(H_2^{\rm tr},H_3^{\rm tr},H_4^{\rm tr})=s(J_1,J_2,J_3)$ where J is the irreducible spin representation of that block size. Here tr denotes the traceless part. Between consecutive blocks join one basis vector i to one j, giving $H_2,H_3$ the respective off-block entries
$$
 t(E_{ij}+E_{ji}),\qquad t(-iE_{ij}+iE_{ji}).
$$
All other off-block entries vanish at the witness. Include fixed small open boxes in every scaled coordinate, including the other center coordinates and all internal entries. Exact vanishing at the witness imposes no restriction on those volumes. Work inside a regular Haar chart with Jacobian bounded below. The selected matrix's interblock gaps remain bounded below. The commutators are $O(t)$ throughout, so the Boltzmann weight is bounded below by a positive constant.

First use the $w_i$ of section 2 without mass. Divide D on both sides by the square roots of these scales. The leaf blocks tend to $`i\sum\sigma_j\otimes\mathrm{ad}_{J_j}`$ on the traceless part. This is invertible. Indeed for $`K=\sum\sigma_j\otimes\mathrm{ad}_{J_j}`$ the Pauli and spin commutations give $`K^2=\sum\mathrm{ad}_{J_j}^2-K`$. Its kernel therefore commutes with the three generators and is scalar on each irreducible block, excluded here. Leaf coupling to the other normalized blocks vanishes. The off-block part tends to the signed diagonal operator with entries $\sin(\theta_i-\theta_j)$ in the root basis, tensored with spin identity. For the linear version omit the sine.

The direct center block vanishes in this normalized limit at the witness. For $\mu=1$ this is exact. For the three small matrices the sine correction between two centers has size $O(t^2 s)$ by factoring out a commutator at both ends and using $`\|\mathrm{ad}_{H_\mu}\|=O(s)`$. In the linear center-to-root coupling the two oriented spin maps on one edge are
$$
 i\sigma_1+\sigma_2=2iE_{21},\qquad
 i\sigma_1-\sigma_2=2iE_{12}
$$
times the difference of center entries up to sign. The reverse block is minus the adjoint since only spatial Pauli terms couple. Thus eliminating the off-block gives, up to an overall sign, $\sigma_3$ times the weighted chain Laplacian whose quadratic form on center values x is
$$
 \sum_{a=1}^{k-1}\frac{4|x_{a+1}-x_a|^2}{\sin(\theta_{a+1}-\theta_a)} .
$$
Its only null direction is the constant, removed by $\sum n_a x_a=0$. The normalized determinant has a nonzero limit. For k equal to one the leaf argument suffices. With fixed center perturbations a compact sine correction to the center block need not vanish. The scaled entries nevertheless stay uniformly close to their witness values on sufficiently small boxes. For example write $\sin L-L=L f(L)L$ and use the center images divided by t, which vary smoothly in the scaled off-block entries. The same estimates as section 2 bound variation in the remaining blocks. Equivalently use Taylor expansion in s, where negative powers after normalization vanish identically by the uniform bounds.

**Restoring m.** In decreasing order the singular values of D are comparable to the list of $w_i$ with spin and dimension repetitions. To see this directly, order the normalized matrix by O, then B, then C. Its successive pivots and their inverses are uniformly bounded by the preceding argument. Block elimination in the original matrix multiplies each off-pivot triangular coefficient by $\sqrt{w_{\rm later}/w_{\rm earlier}}\le1$. The lower and upper factors and their inverses are therefore uniformly bounded. Singular values change by bounded factors under these multiplications, by the min-max principle. This gives the matching product of $\max(m,w_i)$ powers. The phase volumes in section 2 are lower bounds as well on the scaled boxes. Hence every partition has a patch of the stated power.

## 5. Why the odd triple tie really carries a logarithm

For odd q at $N=2,\alpha\ge1$ take a triple plus the remaining pairs as outer clusters. Inside the triple place a pair and one singleton at distance r in $H_1$, with
$$
       \beta^{-1/6}\le r\le\beta^{-1/12}.
$$
Use disjoint geometric bins with small fixed relative widths. There are order $\log\beta$ bins. At this middle split take the two off-block entries of the preceding witness at size $t/r$ and the relative centers at size r. Use the leaf construction at s. For $q=3$ omit the outer split. The commutators are still $O(t)$, since $r(t/r)=t$ and $(t/r)^2\le t$. The middle Jacobian is comparable to $r^h$. The bins can be distinguished by the triple eigenvalue spread in the first matrix. No nested angular gauge direction is counted twice.

For completeness, the normalized determinant stays bounded away from zero uniformly on these boxes. At the witness its limiting matrix splits into the outer O and C system, the middle O and C system with linear commutator at unit scaled separation, and the leaf blocks. Both systems have the invertible chain complement just computed. Here are details for the decoupling, writing $O_0,C_0$ for the outer spaces and $O_1,C_1$ for the middle ones. An outer O against any descendant has unscaled linear coupling $O(t)$, and against $C_1$ the normalized coupling is $O(r^{3/2})$. Against $O_1$ and B it is $O(t/\sqrt r)$ and $O(t/\sqrt s)$ respectively. The $O_1$ coupling to B is $O((s/r)^{3/2})$ after scaling. A center has no linear coupling to any descendant. For the sine correction use the two-sided commutator factorization of section 2. The single commutator norms divided by the square roots of the scales are bounded in the outer spaces and are $O(\sqrt r),O(\sqrt r),O(\sqrt s)$ in $O_1,C_1,B$ respectively. Thus all sine corrections involving descendants vanish after normalization. The outer block at the witness has the same limit as before because the internal disturbances vanish, with the small spatial matrices still $O(s)$. Uniformity on small boxes follows from the same product bounds and continuity of f on the bounded matrix domain. At these masses $m\le t^2$ the unregulated determinant already suffices for the lower bound.

The node cost at the new split is affine and identical at both endpoints, hence independent of r. Summing the bins proves the logarithmic lower bound. For $q=2,\alpha=0$ simply take the same variable split of size two with two singleton leaves. The determinant is bounded below by one at this regulator and the pure gauge volume per bin is constant times $\beta^{-3}$. Conversely for a massless two-color internal block the weight removes the logarithm. In unbounded rescaled flat-valley coordinates at radius R the O and C scales are R and $R^{-3}$, so the determinant is bounded by a polynomial in the commutator cutoff times $R^{-2}$ per Weyl species. The gauge volume per dyadic bin is bounded and the sum of $R^{-2N}$ converges for $N>0$. The numerical ray alone could not establish that uniform estimate.

In the odd triple tie the two extreme pictures both miss the leading logarithm. Fixed macroscopic separation and a triple confined to a fixed multiple of s each omit a growing band of intermediate splits.

## 6. Audit boundaries

* For $q=2$ the distinct link phases 0 and $\pi$ on the first link, with the other links identity, give a zero compact sine operator even on the off-block. Distinct clusters alone do not imply invertibility. The proof above needs only one regular lower patch. It makes no inverse assumption for the upper bound.
* The d-dimensional claim cannot follow by spin counting. In two dimensions a linear one-component Weyl operator $`\mathrm{ad}_{H_1+iH_2}`$ kills the traceless part of its own argument. If that vanishes the whole operator is zero. This determinant vanishes identically. A generic rank argument is dimension specific.
* The fixed-q finite-stack statement of R560 uses a strictly positive determinant even at scalar links. No choice of one exponent for a guessed residual mass proves this singular-value regulator captures the entire stack. A genuine transfer-operator comparison uniform at each of the cluster scales is the missing step.
* At generic finite fluctuations an irreducible internal pair need not have a non-Abelian stabilizer. The limiting multiplicity of eigenvalues alone does not establish propagating gauge pages, accessible records or a physical dimension.

The independent check compares 388 exact rational parameter cases and evaluates 112 finite compact spectra at two values of $\beta$ with the regulator included. It also computes nested splits for $q=3,5,7$. At $q=5$ with the triple split at $\beta^{-1/8}$, the third type of color scale has exponent $1-3/8=5/8$ and the fitted full determinant exponent is 7.2155 against 7.25. These are finite slope checks. The logarithm follows from the volume argument.

The relevant convergence precedents include the [bosonic integral](https://arxiv.org/abs/hep-th/0101071) and [supersymmetric convergence result](https://arxiv.org/abs/hep-th/0103159) of Austing and Wheater. In particular, convergence of the four-dimensional supersymmetric reduced integral already has a proof. No priority claim is made for the fixed-size estimates here.
