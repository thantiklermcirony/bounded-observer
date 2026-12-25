# When clock data determine an unknown network

**Daniel John Murray · Bounded Observer · R181 · Finite networks**

[Guide](README.md) · [Clock derivation](Clocks.md) · [Exact replay](network.py) · [Transcript](network.txt)

Two clock contacts on an eight-site ladder suffice to recover the entire weighted network in the example below. The reconstruction receives neither the number of sites nor a picture of the ladder. On another network, observing every vibration from one site still leaves open whether an edge exists.

**What decides the difference?** Clock data identify a space of observable vibrations. To identify *sites*, we need to recognize when a particular vibration points to just one new site. With a common restoring force at every site there is an exact test. With arbitrary local restoring forces a bound on the variation in spring strength works instead. Its universal threshold is sharp.

## 1. Input and scope

Let $K$ be the stiffness on a connected finite simple graph of unknown size $N$, with unit kinetic normalization at every site. Use positive undirected spring strengths $w_{ij}$ on edges and zero elsewhere, with $w_{ii}=0$. The local restoring coefficients $q_i$ are nonnegative, at least one positive. Then
$$
 K_{ii}=q_i+\sum_j w_{ij},\qquad K_{ij}=-w_{ij}\quad (i\ne j).
$$
Indeed $`x^\top Kx=\sum_{i<j}w_{ij}(x_i-x_j)^2+\sum_i q_i x_i^2>0`$ for every nonzero $x$. Label $m\ge1$ distinct contacts and let $E$ have their coordinate vectors as columns. Our input from the [clock derivation](Clocks.md) is the real matrix
$$
 H(z)=E^\top(K+zI)^{-1}E,\qquad z=s^2>0,
$$
in the attractive spring convention. This is a function of the recovered spectral measures. A sample here means one **exact matrix value** of this function. Obtaining it may require the full ideal clock protocol.

Geometry in this paper means which sites are joined and with what weights, up to permutations fixing the labeled contacts. No embedding, length per spring, preferred dimension or ambient grid is supplied. Unit kinetic normalization, a site basis for the interactions and point contacts are substantive physical assumptions.

The recovery of unknown couplings on a known graph by successively exposing sites has precedents in [Burgarth and Maruyama](https://arxiv.org/abs/0903.0612) and [van Waarde, Tesi and Camlibel](https://arxiv.org/abs/1803.05247). For related recovery of unknown graphs from spectral or heat data under geometric conditions see Blåsten, Isozaki, Lassas and Lu on the [boundary problem](https://arxiv.org/abs/2101.10026) and the [interior problem](https://arxiv.org/abs/2107.00494). The specific hypotheses, finite sample tests and obstructions used here are proved below.

## 2. An exact stopping test without a bound on graph size

Write $`\mathcal A_j=\mathrm{span}\{K^a E:0\le a<j\}`$, taking all columns. Let $r$ be the first positive index with $\mathcal A_r=\mathcal A_{r+1}$. This space $\mathcal A$ is invariant under $K$ and contains all later powers. Symmetry makes its orthogonal complement invariant as well. We call $\mathcal A$ the active space and call the contacts cyclic if $\dim\mathcal A=N$. Since each strict step adds a dimension, $r\le N-m+1$.

**Theorem 1.** Any $2r$ distinct positive shifts determine $K$ on $\mathcal A$ with its inner product and marked vectors, up to isometry. They certify agreement of the full response against every finite competitor of arbitrary size matching those samples. The needed depth can be found by adding two samples at a time.

**Proof.** At trial depth $j$ set $D(x)=\prod_{\ell=1}^{2j}(x+z_\ell)$. Partial fractions give, for $0\le k\le 2j$,

```math
 A_k=E^\top K^k D(K)^{-1} E
 ={\bf1}_{k=2j} I_m+
 \sum_{\ell=1}^{2j}\frac{(-z_\ell)^k H(z_\ell)}{D'(-z_\ell)} .
```

The top term uses the known normalization $E^\top E=I_m$. Form block matrices $`M_h=(A_{a+b})_{0\le a,b<h}`$ for $h=j,j+1$. They are Gram matrices of the columns $K^a E$ for the positive inner product $u^\top D(K)^{-1}v$. Their ranks are exactly $\dim\mathcal A_h$. Equal ranks certify invariance for *every* matching realization. Unequal ranks demand another step in this test.

At equality, select independent columns of $M_j$ and retain the corresponding symbols $K^a e_b$ as a basis, including the marked vectors first. Let $M$ be their Gram matrix and let $C$ be obtained on the same indices by replacing $A_{a+b}$ with $A_{a+b+1}$. The matrix of $K$ in this basis is $T=M^{-1}C$, since $M T=C$ and the space is invariant. Its ordinary inner product matrix is $P=M D(T)$, by canceling the factor $D(K)^{-1}$. Thus the same finite construction works for every competitor. This proves the theorem.

**Sharpness for one contact with no size bound.** Prescribe any $2r-1$ positive distinct shifts. Choose $`10<x_0<\cdots<x_{2r}<11`$. The function
$$
 R(z)=\frac{\prod_{\ell=1}^{2r-1}(z-z_\ell)}{\prod_{i=0}^{2r}(z+x_i)}
$$
has residues of sign $(-1)^{i+1}$ at $-x_i$, summing to zero by its $O(z^{-2})$ decay. Its positive and negative parts in partial fractions, each divided by the same total absolute mass of one part, yield two probability measures on the $x_i$ with $r$ and $r+1$ atoms. Their transforms agree at all prescribed shifts and differ elsewhere on the positive axis.

Each measure is realizable at an endpoint of a path with arbitrary local grounds allowed. In its finite $L^2$ space, orthonormalize $1,x,\ldots,x^{d-1}$ for $d$ atoms, choosing alternating leading signs starting with $+1$. Multiplication by $x$ is symmetric and raises degree by one up to the last basis vector. Its matrix is therefore tridiagonal, with strictly negative adjacent entries by the leading coefficients. The constant polynomial is the endpoint. Subtracting $10I$ leaves operator norm below one, so the original diagonal exceeds ten and the magnitude of each adjacent entry is below one. Every row sum is positive. The endpoint is cyclic, with depth $d$. This proves worst-case sharpness for prescribed shifts even among paths.

**Adaptive shifts cannot lower this worst case.** Fix *any* positive probability measure on $r$ distinct atoms $x_i$ in $(10,11)$ with masses $p_i$. Run a deterministic measurement rule on it for at most $2r-1$ shifts. Complete the resulting distinct shifts to $2r-1$ if necessary. Keep them fixed. The map from the $2r$ masses and positions to the total mass and these $2r-1$ responses has invertible derivative. Indeed a vector in the kernel has $\sum_i\delta p_i=0$ and the rational function
$$
 \sum_i\left(\frac{\delta p_i}{z+x_i}-\frac{p_i\delta x_i}{(z+x_i)^2}\right)
$$
vanishes at every shift. Over the common squared denominator its numerator has degree at most $2r-2$ by the zero mass condition. It must vanish identically. Both pole coefficients at every atom then vanish, giving the zero vector. Add an extra atom at a distinct position in the same interval with sufficiently small positive mass. By the inverse function theorem the original masses and positions can be adjusted slightly to cancel its contributions to all $2r$ outputs while preserving strict positivity and separation. The new path has $r+1$ sites. It yields the same replies and hence the same adaptive choices, yet its full response has one more pole.

## 3. What the active space already says about geometry

Let $T$ now denote the recovered operator on the active space with its recovered inner product. Every compatible system of a proposed size $N$ has the form

```math
 K=UTU^*+C,\qquad U^*U=I,\qquad C=C^\top,\qquad CU=0 .
```

Here $U$ carries marked vectors to the corresponding coordinate axes, and $`*`$ is the adjoint for the stated metrics. Require the resulting matrix to satisfy the graph and ground conditions of Section 1. Necessity follows from the two invariant subspaces. Conversely these constraints suffice since no power or resolvent starting at a contact enters the complement. Even with no complement one can have several admissible choices of site axes.

Ordinary moments $E^\top K^k E$ can be calculated in the active space. The distance $d_{ab}$ in **number of edges** between two marked sites is the first $k$ with nonzero $(a,b)$ moment. Shorter walks do not reach the target. At this first length, diagonal steps are impossible and all contributing products have the same sign $(-1)^k$. This also gives the sum of products of strengths along shortest paths.

For a set $V$ of sites already recovered, initially the contacts, define

```math
 u_i=\sum_{a\in V}\langle e_a,K e_i\rangle e_a-K e_i
     =\sum_{j\notin V}w_{ij}e_j,\qquad
 \|u_i\|^2=\sum_{j\notin V}w_{ij}^2,\quad i\in V.
```

All expressions on the left are known on $\mathcal A$. Whenever $i$ has exactly one neighbor outside $V$, its weight is $`\|u_i\|`$ and its vector is $`u_i/\|u_i\|`$. Adjoin that vector and repeat. A contact set is **zero forcing** if this rule, given the topology, can expose every site. Taking any available step is safe. A previously valid step stays valid until its target has been reached. Connectivity certifies completion when all residuals vanish. At completion all matrix entries are inner products and the local grounds are row sums.

## 4. Recognizing a single neighbor without knowing the graph

**Theorem 2.** A zero forcing contact set uniquely determines the whole graph, strengths and grounds among all competitors in either one of the following classes. Neither a topology nor a size nor a forcing order need be given. Competing networks need only belong to the chosen class.

1. All sites share one unknown $q_i=q>0$, with unrestricted positive spring strengths.
2. Grounds may vary, and each nonzero strength belongs to a known interval $[a,b]$ with $`0<a\le b<\sqrt2\,a`$.

**Common ground.** The smallest eigenvalue is $q$ and its eigenspace consists of constants, by the energy identity and connectivity. Its projection on the contacts is nonzero. Thus the pole of $H(z)$ closest to zero is $-q$ and its residue is $\mathbf1_m\mathbf1_m^\top/N$. Equivalently both quantities come from the lowest eigenspace of the recovered active operator. This counts **all sites, even when some modes are invisible**. For each revealed site compute
$$
 h_i=\sum_{a\in V}K_{ai}-q=\sum_{j\notin V}w_{ij}.
$$
Then $`h_i^2=\|u_i\|^2>0`$ holds exactly for one unseen neighbor. The difference of the two squares is twice the sum over all distinct unordered pairs of unseen neighbors of their weight products.

**Bounded strengths.** A single unseen neighbor gives $`0<\|u_i\|\le b`$, while two or more imply $`\|u_i\|\ge\sqrt2\,a`$. Thus the same decision can be made without the row sum. Both tests apply identically to all matching realizations and inductively produce the same vectors and entries. This proves the theorem. A stalled test alone settles neither uniqueness nor cyclicity.

For one step of the bounded-strength test, even an approximate residual norm is sufficient if its absolute error is less than $`\tfrac12\min(a,\sqrt2\,a-b)`$. Thresholds at $a/2$ and $`(b+\sqrt2\,a)/2`$ then separate zero, one and multiple unseen neighbors. This assumes the norm error has already been controlled, a separate issue from errors in the original records.

**The strict threshold is sharp.** Take two marked sites followed by two hidden sites and compare

```math
 K=\begin{pmatrix}\mathrm{diag}(5,6)&-W\\-W^\top&4I_2\end{pmatrix},
 \qquad
 W=\begin{pmatrix}\sqrt2&0\\1&1\end{pmatrix}
 \quad\text{or}\quad
 W=\begin{pmatrix}1&1\\0&\sqrt2\end{pmatrix}.
```

Each graph is a connected path with positive grounds. Both contact sets force, starting from opposite marked sites. The first marked site has degree one in the first graph and two in the second. Yet $WW^\top$ has diagonal 2 and off-diagonal $\sqrt2$ in both. Eliminating the hidden block gives the identical response
$$
 H(z)=\left[\mathrm{diag}(5,6)+zI_2-\frac{WW^\top}{4+z}\right]^{-1}.
$$
Rescaling all entries of $K$ by $a$ places this pair in every interval with $`b\ge\sqrt2\,a`$.

## 5. Unknown trees with every leaf observed

There is a third sufficient condition with arbitrary grounds and arbitrary positive strengths. Suppose the admissible networks are trees with all leaves among the contacts. The single-site case is immediate, with the lone site marked. For larger trees, build vectors of distances to all contacts as follows.

For each marked pair $a,b$, walk the integer positions $0\le t\le d_{ab}$ on their unique path. The projection of a third marked site $c$ onto this path has position $h=(d_{ac}+d_{ab}-d_{bc})/2$ from $a$, by adding the lengths of the three branches meeting there. The distance from position $t$ to $c$ is therefore
$$
 d_{ac}-h+|t-h|.
$$
The formula includes $c=a,b$. Collect the resulting distance vectors and remove duplicates. They include every site because every site lies on some leaf-to-leaf path. The maximum absolute coordinate difference between two vectors equals the distance between their sites. The triangle inequality gives the upper bound, and extending the path through one endpoint to a leaf attains it. Thus distinct sites never merge, and adjacency is exactly maximum difference one. Even sites of degree two survive.

Rooting at an arbitrary vertex now gives a forcing order from the leaves up. Once the children of a vertex are known, a known vertex with an unseen parent can force it. Apply Section 3 on the reconstructed tree. This argument depends on the tree and leaf conditions holding for competing realizations as well.

## 6. Sharp limits with few unseen sites

**Variable grounds can hide arbitrarily many sites.** Connect a single marked center to $h\ge1$ leaves with strengths $w_i>0$ satisfying $\sum_i w_i^2=1$ and $\sum_i w_i<2$. For example take $t=1/(4h)$, $v=(h-1)t^2$, $w_1=(1-v)/(1+v)$ and $w_i=2t/(1+v)$ for $i>1$. Set the center diagonal to 3 and the leaf diagonals to 2. All grounds are positive. Elimination gives
$$
 H(z)=\frac{1}{3+z-1/(2+z)}
$$
for every $h$. Even the response of a path with two sites is compatible with unbounded size.

**Common ground always identifies the size.** One hidden site is always recoverable, by connectivity and Theorem 2. With two hidden sites of identical strengths to every marked site, their difference vector is a hidden eigenmode. Adding a spring between them changes only that mode. Thus a single missing edge can be undetectable even with $N-2$ contacts.

**Common ground and cyclic contacts suffice for two hidden sites.** Cyclicity can be checked here, because the size is known. Any two realizations are related by an orthogonal transformation fixing the marked axes. It also fixes the constant vector by simplicity of the lowest eigenvalue and the fixed positive contact coordinates of the normalized constant. On two hidden axes, fixing their sum leaves only identity or interchange. Equivalently take the normalized constant eigenvector times $\sqrt N$, subtract the marked vectors, and call the result $v$. The two unseen axes are $`(v\pm\sqrt2\,d)/2`$ for either choice of unit vector $d$ orthogonal to the marked axes and $v$.

**Three hidden sites can defeat even cyclicity.** For any $N\ge4$, mark $0,\ldots,N-4$ and set
$$
 K=2I+\tfrac13(NI-J_N)+L_{\rm path},\qquad
 Q=I_{N-3}\oplus(\tfrac23 J_3-I_3),\qquad K'=QKQ^\top ,
$$
where $J_k$ is all ones and the unit path runs in site order. The endpoint alone is cyclic for the path by Section 3. The path has simple spectrum and every eigenvector overlaps that endpoint, since otherwise a nonzero eigenvector could be chosen orthogonal to the endpoint and all its powers. Adding the complete-graph term shifts every nonconstant eigenvalue equally by $N/3$, leaving the constant eigenvalue fixed. Hence cyclicity survives.

The orthogonal $Q$ fixes all contacts and the constant vector. Both grounds are 2 and responses agree exactly. The last marked site's springs to the hidden three change from $(4/3,1/3,1/3)$ to $(0,1,1)$. All earlier marked rows stay fixed. Within the hidden block the path contribution after conjugation has off-diagonals $-11/9,-2/9,-5/9$ in upper triangular order. Adding the complete-graph contribution makes each still more negative. Thus one graph is complete and the other lacks exactly one edge. No mode is invisible in either system. What remains ambiguous is which combinations of observable modes constitute individual sites.

## 7. Reproduction and physical limits

Run **python network.py** with standard Python 3.10 or newer. The [script](network.py) uses rational arithmetic and exact coefficient pairs for $\sqrt2$. The [transcript](network.txt) records the checks.

* The eight-site ladders give successive rank pairs $2/4,4/6,6/8,8/8$. Eight matrix samples suffice. The first example locates $q=3/2$ by searching small rational candidates and certifies minimality by a positive semidefinite test. Its residue is $1/8$. The second uses variable grounds and the bounds $[10,13]$. Both recover every matrix entry from two contacts.
* Three marked leaves determine seven sites including subdivisions. The replay checks their distance vectors and every adjacency. The hidden-twin example has active dimension three and inferred size four.
* The remaining checks cover the one-contact sample obstruction through depth five, the $\sqrt2$ equality case, several star sizes and the cyclic reflection at sizes four, five and eight.

These are exact inverse results within a specified model. Rank equality, analytic continuation and the recognition of zero weights need separate error control with real records. For instance, adding an edge of strength $\epsilon$ changes the stiffness by a matrix of norm $2\epsilon$. The resolvent identity bounds the change of the response by $2\epsilon/z^2$ at every positive shift. Without a lower strength bound, finitely many fixed shifts can make a topological change arbitrarily hard to detect. The examples with exactly identical responses persist even at unlimited precision.
