# Three changes of motion with a certified tolerance

**Daniel John Murray · The Bounded Observer · R204 · 26 December 2026**

[Guide](README.md) · [Integer certificate](gap.py) · [Output](gap.txt) · [Lean inequalities](Gap.lean) · [Two exact maps](Lift.md)

An exact matrix rank or an irrational angle is hard to certify in measured data. Here is a second route. It requires **three genuine comparison symmetries**, but their displacement matrices need only fall in three open neighborhoods. In particular, the matrices do not have to satisfy any preselected quadratic law. The result tolerates uncertainty in the displacement matrices. It does not convert approximate equality of detector scores into exact symmetry.

## 1 · What is required

Suppose a closed convex cone $P$ of stable directions in four real translation dimensions has interior and contains no line. Three invertible maps of positive determinant preserve $P$ onto itself. Choose any common coordinate system. Use the ordinary matrix operator norm in those **reporting coordinates** to specify errors. The norm can change under a different calibration. No norm is assigned to physical intervals by this choice.

Divide each matrix of positive determinant by the positive fourth root of its determinant to obtain $G_i$. In these coordinates write $K_i=E_{0i}+E_{i0}$, $i=1,2,3$, in matrix units. Require

```math
 \|G_i-\exp(K_i/5)\|_{\mathrm{op}}\le 3/200 .
```

The reference matrices are convenient templates for fitting data. Each changes only the 0 and $i$ coordinates, with diagonal entries $\cosh(1/5)$ and off-diagonal entries $\sinh(1/5)$ in that block. They need not be symmetries. A sufficient experimental certificate would include the fitting residual **plus** the error on each normalized map in a common basis. Three unrelated fits in different bases are insufficient.

**Conclusion.** The normalized maps generate a group whose closure is the connected Lorentz group for a unique quadratic form up to scale. The cone $P$ is exactly one future cone of that form. Under the separate physical implementation assumptions of [Lift §§3–7](Lift.md), this gives locality in the recovered geometry and a coherent action on the quantum Hilbert space. The tolerances below are conservative.

## 2 · A small commutator forces continuous directions

Let $H$ be the closure of the generated subgroup of $\mathrm{SL}(4,\mathbb R)$. It preserves $P$. Write $t=1/5$, $r=1/4$. Each $G_i$ satisfies $`\|G_i-I\|\le e^t-1+3/200<r`$. On that ball the series for the logarithm has Lipschitz constant at most $1/(1-r)$, by telescoping each power. Consequently

```math
 L_i=t^{-1}\log G_i=K_i+E_i',\qquad \|E_i'\|\le\delta=1/10 .
```

For matrices give the underlying vector space the Frobenius norm. Put $D_i X=[K_i,X]$ and denote commutator action generally by $\mathrm{ad}$. Each $D_i$ is self-adjoint. The first exact calculation in §4 gives

```math
 \sum_i\|D_i X\|_F^2\ge2\|X\|_F^2
 \quad\text{when }\mathrm{tr}\,X=0.
```

Any matrix commuting with all $G_i$ commutes with their logarithms. Subtract its scalar part, obtaining $X$. Then $`\sum_i\|D_i X\|_F^2\le12\delta^2\|X\|_F^2`$. Thus the joint centralizer contains only scalars.

Start with $h=G_1$, which is nonscalar by the log bound on its off-diagonal entry. Choose $G_i$ not commuting with $h$ and replace $h$ by $G_i h G_i^{-1}h^{-1}$. If $`e=\|h-I\|\le r`$, the new distance from the identity is positive and at most

$$
 \frac{2re}{(1-r)(1-e)}\le\frac89 e .
$$

This follows by factoring the difference from identity through $G_i h-hG_i$ and using the inverse norm bounds. The new matrix is still nonscalar since the only real scalars in $\mathrm{SL}(4)$ are $\pm I$. Repeat indefinitely. The identity is not isolated. By the closed subgroup theorem the Lie algebra $\mathfrak h$ has positive dimension $d$. For context on small generators in Lie groups see [Breuillard and Gelander](https://arxiv.org/abs/math/0206236). Here the possible ambient group is itself being tested.

## 3 · Why there have to be at least six directions

The real subspace $\mathfrak h$ of traceless matrices is invariant under $\mathrm{Ad}(G_i)$ and hence under $\mathrm{ad}(L_i)$. For the latter assertion $\mathrm{Ad}(G_i)=\exp(\mathrm{ad}(\log G_i))$, with $`\|\mathrm{ad}(\log G_i)\|\le-2\log(1-r)<\log 2`$. The absolutely convergent logarithm power series in $\mathrm{Ad}(G_i)-I$ gives the generator back, so invariance passes to it. This does not assert that $\log G_i$ itself belongs to $\mathfrak h$.

Let $\Pi$ be the orthogonal projector onto $\mathfrak h$ in the sixteen-dimensional space of matrices, and write $`\|\cdot\|_F`$ also for the Hilbert–Schmidt norm on its endomorphisms. From invariance,

```math
 \|(I-\Pi)D_i\Pi\|_F\le 2\delta\sqrt d,\qquad
 \sum_i\|[D_i,\Pi]\|_F^2\le24\delta^2d .
```

The second inequality counts two equal off-diagonal blocks by self-adjointness. The second calculation in §4 bounds the left side below by twice the squared distance of $\Pi$ from the symmetric commutant of the $D_i$.

That commutant is spanned by three orthogonal projections $P_0,P_6,P_9$ of ranks $1,6,9$. They project onto scalars, the minus eigenspace of $X\mapsto J X^T J$ for $J=\mathrm{diag}(1,-1,-1,-1)$, and the remaining traceless plus eigenspace. In particular $\Pi P_0=0$. With $a=\mathrm{tr}(\Pi P_6)$ and $b=\mathrm{tr}(\Pi P_9)$ we have $a,b\ge0$, $a+b=d$. The squared distance is

$$
 d-a^2/6-b^2/9\ \ge\ d-d^2/6 .
$$

For $1\le d\le5$ the two bounds require $d/3\le24\delta^2d=0.24d$, impossible. Thus $d\ge6$. The compact stabilizer argument of [Lift §2](Lift.md) now forces $d=6$, full rotational invariance in an appropriate section, and the Lorentz form. In particular an invariant cone with even a very small crease cannot satisfy all the hypotheses. This is an exact conclusion conditional on the existence of true symmetries within the stated tolerance.

## 4 · Exact spectral certificates

For row-wise vectorization use $\mathrm{ad}(X)=X\otimes I-I\otimes X^T$. Form the symmetric positive matrices

$$
 M=\sum_i D_i^2,\qquad N=\sum_i\mathrm{ad}(D_i)^2 .
$$

[The integer replay](gap.py) multiplies matrices with arbitrary precision. For each matrix $A$ it checks $A p(A)=0$ where $p(x)=\prod_{j\in S}(j-x)$.

| Matrix | Size | Set $S$ | Kernel dimension | Symmetric part of kernel |
|---|---:|---|---:|---:|
| $M$ | 16 | 2, 6, 8 | 1 | 1 |
| $N$ | 256 | 2, 4, 6, 8, 10, 12, 14, 18, 22, 24 | 4 | 3 |

The spectral theorem gives the lower bound two off the kernel. The kernel projection is $p(A)/p(0)$. Its trace gives the full dimension. Both matrices commute with the respective transpose permutation $S_T$, so inserting $(I+S_T)/2$ in the trace gives the symmetric dimension. The identity is in the first kernel. The three projections above are checked to commute with each $D_i$, have the listed ranks and be mutually orthogonal. They therefore exhaust the symmetric second kernel. Omitting the word symmetric here would be an error. There is one further skew direction. [Lean](Gap.lean) checks the scalar inequalities used after these identities. The matrix certificates are verified separately in Python.

## 5 · How close is the recovered form?

Let $Q$ be the recovered invariant symmetric matrix and put $Y=JQ$. Since $G_i$ preserve $Q$, so do their logarithms infinitesimally. Indeed $G_i^{-1}=Q^{-1}G_i^T Q$ and the convergent logarithm gives $L_i^T Q+Q L_i=0$. As $K_iJ=-JK_i$, this implies

$$
 [K_i,Y]=J((E_i')^T Q+Q E_i').
$$

Write $c=\mathrm{tr}(Y)/4$. Applying the first gap to $Y-cI$ gives

```math
 \frac{\|Q-cJ\|_F^2}{\|Q\|_F^2}\le6\delta^2\le 3/50 .
```

Thus $c$ is nonzero. In particular the recovered form need not be exactly the template metric in the reporting coordinates. A calibration with tighter operator bounds can substitute its own $\delta$. The numerical claim here concerns matrix uncertainty conditional on exact symmetry. [The detector problem](Precision.md) concerns uncertainty about symmetry itself.
