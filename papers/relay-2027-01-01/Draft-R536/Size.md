# How many dimensions does a periodic copy need?

**Bounded Observer R536 · Paper proof**  
[Finite history simulator](Period.md)

A history spanning $n$ dimensions can require **exactly $2n-1$ dimensions** in a periodic world. That many always suffice for the shift histories defined below. The period can be arbitrarily large while the dimension stays fixed.

The proof varies a unitary on the subspace where its action is free. We give it enough freedom to move each eigenvalue independently, then choose all the eigenvalues on a common grid of roots of unity. This argument gives no numerical threshold for the grid size. The quadrature construction in [Period.md](Period.md) gives a way to choose a grid explicitly.

## 1. What must agree

Work over the complex numbers, with inner product linear in the second argument. Let $S$ be the bilateral shift on $\ell^2(\mathbb Z,E)$ for a Hilbert space $E$, with $`(Sx)_k=x_{k-1}`$. Let $X$ be an orthogonal projection. A finite tree records vectors before and after applications of $S,S^{-1},X,I-X$. Branches may keep their unnormalized vectors. A copy uses one linear isometry $J$ on the span of all recorded vectors and reproduces every recorded edge with $U,U^{-1},P,I-P$. Thus it preserves all inner products, including those between different branches, and every recorded linear combination.

Let $H$ be the span of the recorded vectors, or any finite enlargement in the original space. Put $n=\dim H\ge 1$. Reverse each inverse edge so that every shift constraint reads $Sf=g$. Let $F\subset H$ span the resulting sources $f$ and put $d=\dim F$. Then $SF\subset H$. No nonzero $f\in F$ satisfies $Sf=\lambda f$, since a shift eigenvector would have constant coordinate norm along the entire integer line. In particular $`d<n`$, since an isometry of a nonzero finite-dimensional space onto itself has an eigenvector.

**Size theorem.** For every sufficiently large integer $L$, a copy exists in dimension

$$
n+d\le 2n-1,\qquad U^L=I.
$$

The threshold may depend on the data. We can take the operator order to be exactly $L$. A particular vector or observation can return earlier.

It suffices to extend $`S|_F`$ to such a unitary on a space containing $H$, with $J$ the inclusion. For inverse edges apply $U^{-1}$ to the reproduced forward equality. For each recorded projection input $v$, either $Xv$ is recorded or $Xv=v-(I-X)v$ belongs to $H$. Project orthogonally onto the span of these $Xv$ in the enlarged space. This gives $Pv=Xv$ since $v-Xv$ is orthogonal to that entire span. If the mark is required on every vector of an initial span $H_0$, take $H=H_0+XH_0$ and use the range $XH_0$.

## 2. Splitting a repeated eigenvalue

Write $P_M$ for orthogonal projection onto a subspace $M$. For a finite-dimensional unitary $V$ and a Hermitian $K$, consider

$$
V(t)=V\exp(itK).
$$

**Splitting lemma.** Let $\lambda$ be an eigenvalue of $V$ with eigenspace $M$. If the compression $`P_M K|_M`$ has distinct eigenvalues, the eigenvalues of $V(t)$ approaching $\lambda$ are simple for sufficiently small nonzero real $t$. Their eigenlines approach the eigenlines of that compression, up to labeling.

To see this, take any sequence of such $t$ tending to zero. Pass to a subsequence along which entire orthonormal eigenbases and their eigenvalues converge, using compactness. The limit is an orthonormal eigenbasis of $V$, so exactly $\dim M$ of the limiting vectors belong to $M$. For one of them, write $u_t\to u$ and $\lambda_t\to\lambda$. Projecting the eigenvector equation onto $M$ and using $P_M V=\lambda P_M$ gives

$$
\frac{\lambda_t-\lambda}{it\lambda}P_M u_t
=P_M K u_t+O(t).
$$

The scalar quotient converges to $\langle u,Ku\rangle$ by taking the inner product with $u$. Consequently $u$ is an eigenvector of the compression with that eigenvalue. The limiting vectors in $M$ are orthonormal, so their quotients have distinct limits. A sequence of repeated eigenvalues in this cluster would contradict this conclusion. The same subsequence argument gives convergence of the unordered eigenlines, since every limiting basis in $M$ has the same lines. This proves the lemma.

## 3. Choosing a completion with simple spectrum

The rest of the upper bound works for any isometry $T$ from $F$ into $H$ with no nonzero eigenvector in $F$. Take $`T=S|_F`$ for the tree. Extend $T$ to a unitary $V$ on $H$ by matching orthonormal bases of the two complements. Put $B=H\ominus F$. Right multiplication by $\exp(itK)$ for any Hermitian $K$ supported on $B$ leaves $`V|_F=T`$ unchanged.

On every eigenspace $M$ of $V$, the map $`R=P_B|_M`$ is injective. A nonzero vector in its kernel would give an eigenvector in $F$. The possible compressions $`R^*(K|_B)R`$ fill the Hermitian operators on $M$. Indeed, for a left inverse $D$ of $R$ and a desired Hermitian $C$ on $M$, take $`K|_B=D^*CD`$.

Choose one $K$ making all these compressions simple at once. For each $M$ the discriminant of the compressed characteristic polynomial is a polynomial in the real coordinates of $`K|_B`$. Surjectivity shows it is not identically zero. The finite product of these polynomials is nonzero somewhere. The splitting lemma now gives a completion with simple spectrum, which we again denote by $V$.

Let $u_1,\ldots,u_n$ be an orthonormal eigenbasis with eigenvalues $\lambda_j$. The vectors $v_j=P_Bu_j$ are all nonzero and span $B$. Choose a set $I$ of $n-d$ indices giving a basis of $B$. The remaining index set $D_0$ has size $d$.

## 4. One extra dimension for each remaining index

Adjoin orthonormal vectors $e_j$ for $j\in D_0$, orthogonal to $H$. Extend $V$ by $Ve_j=\lambda_j e_j$. The new space has dimension $N=n+d$, and the free subspace is

```math
B'=B\oplus\mathrm{span}\{e_j:j\in D_0\}.
```

Here $`ab^*`$ denotes the operator taking $x$ to $a\langle b,x\rangle$. Perturb on the right as in the lemma with

```math
K'=\sum_{j\in D_0}(e_jv_j^*+v_je_j^*).
```

This is supported on $B'$. On the double eigenspace with basis $(u_j,e_j)$ its compression has zero diagonal and both off-diagonal entries equal to $`\|v_j\|^2>0`$. Hence for a sufficiently small nonzero perturbation the spectrum is simple. The limiting eigenlines are represented by $u_i$ for $i\in I$ and $(u_j\pm e_j)/\sqrt2$ for $j\in D_0$.

For each eigenvector $w$ of unit norm form $b=P_{B'}w$ and the Hermitian matrix $`bb^*`$. The $N$ limiting matrices are **linearly independent over the reals**. In a relation, the $e_j$ diagonal entry gives zero sum of the coefficients for the two signs at $j$. The block between $B$ and $e_j$ gives zero difference since $v_j\ne 0$. All paired coefficients vanish. The remaining matrices $`v_iv_i^*`$ are independent because the $v_i$ form a basis, as one sees by testing on the dual basis.

Independence persists for small perturbations by continuity of the Gram determinant. Fix a resulting unitary $W$ with these properties. If $d=0$, the original simple completion already has them.

## 5. Choosing an exact period

Write $w_a$ for the unit eigenvectors of $W$, $b_a=P_{B'}w_a$, and $`M_a=b_ab_a^*`$ for $1\le a\le N$. Vary $W$ to $W\exp(iK)$ with $K$ Hermitian on $B'$ and zero on $F$. Near zero its eigenangles can be labeled by smooth real functions $\theta_a(K)$, using separate local arcs. Indeed, the characteristic polynomial has simple roots there, so the implicit function theorem gives smooth roots. At zero the derivative in direction $K$ is

$$
D\theta_a(0)[K]=\langle w_a,K w_a\rangle
=\mathrm{tr}(M_a K).
$$

This is the scalar quotient in the splitting lemma for a simple eigenvalue, since the derivative of $\exp(i\theta)$ is $i\exp(i\theta)$.

Restrict $K$ to $\sum_c t_c M_c$ with real $t_c$. The derivative matrix is the invertible Gram matrix $`(\mathrm{tr}(M_a M_c))_{a,c}`$. The real inverse function theorem gives an open box of attainable angle tuples. Choose each angle in its interval from $(2\pi/L)\mathbb Z$, possible for every sufficiently large $L$. The resulting unitary $U$ still agrees with $T$ on $F$ and satisfies $U^L=I$.

To ensure exact order when $N\ge 2$, divide the first two angle intervals by $2\pi$. Choose a nonzero rational pair in their product and write it as $r(a,b)$ with $r>0$ and coprime integers $a,b$ by clearing denominators and removing a common factor. Choose integers $u,v$ with $av-bu=1$. Set

$$
m=\lfloor rL\rfloor,\qquad k_1=am+u,\qquad k_2=bm+v.
$$

Then $(k_1/L,k_2/L)\to r(a,b)$, so we can take the first two angles to be $2\pi k_1/L$ and $2\pi k_2/L$. If $U^h=I$ then $L$ divides both $hk_1$ and $hk_2$, hence also $h(ak_2-bk_1)=h$. For $N=1$ we have $F=0$ and may simply choose $\exp(2\pi i/L)$. This proves the theorem.

## 6. Why $2n-1$ can be necessary

Take a single chain $x,Sx,\ldots,S^dx$ in $\ell^2(\mathbb Z)$, with $d\ge 1$. Let $e_k$ now denote the coordinate vectors. Choose complex $c_1,\ldots,c_d$, set $c_0=1$, and normalize $x$ from $\sum_{k=0}^d c_ke_k$. The shifts are independent by their first nonzero coordinates, so $n=d+1$ and the forward sources span $d$ dimensions. The usual projection onto nonnegative coordinates fixes every vector here and may be included.

The first $d$ moments are

$$
m_j=\langle x,S^j x\rangle
=\frac{\sum_{k=0}^{d-j}\overline{c_{k+j}}c_k}
{\sum_{k=0}^d |c_k|^2},\qquad 1\le j\le d.
$$

At $c_1=\cdots=c_d=0$ the real derivative of the moment map is coordinatewise complex conjugation. It is invertible, so these moment tuples fill an open set in $\mathbb R^{2d}$.

Any periodic copy must reproduce the moments. By decomposing its unit input into orthogonal eigenspaces, the tuple is a convex combination of points

$$
(z,z^2,\ldots,z^d),\qquad z\text{ a root of unity},
$$

with weights the squared norms of the components. In dimension at most $2d$ it uses at most $2d$ points. Each such convex hull has real dimension at most $2d-1$, and there are only countably many choices of the roots, even allowing all periods. Their union has Lebesgue measure zero and cannot cover the open set. Thus some chains require at least $2d+1=2n-1$ dimensions. For $n=1$ the bound is immediate.

This lower bound concerns a common isometric copy of the history. A list of individual branch probabilities can discard the inner products used in the argument. The proof also leaves open the minimum dimension for a particular tree and the smallest possible period at that dimension.
