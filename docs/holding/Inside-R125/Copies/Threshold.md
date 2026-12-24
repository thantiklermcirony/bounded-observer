[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R125/Copies/Threshold.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How many independent-looking readers can conceal a guaranteed majority?

**Daniel John Murray · Bounded Observer R125 · Research draft · 25 December 2026**

[Sixteen-reader experiment](README.md) · [Exact small cases](../../../../papers/records-2026-12-25/Inside-R125/Copies/edge.py) · [Numerical matrix checks](../../../../papers/records-2026-12-25/Inside-R125/Copies/matrix.py) · [Resource theorem](Cost.md)

## 1. Statement

Let $n$ binary records be individually correct with fixed probability $p\in(1/2,1)$, conditioned on a known sign. Require each subset of at most $t$ records to have the product law. No independence is assumed for larger groups. Let $L(n,t)$ be the largest integer number of correct records one can guarantee on **every** supported word among laws passing these tests. Write $q=1-p$, $\sigma=\sqrt{pq}$ and $d=p-q$.

**Theorem.** If $1\le t\le n$ and $t/n\to\alpha$ as $n\to\infty$, then

```math
 \boxed{\lim \frac{L(n,t)}n=
 \begin{cases}
  (\sqrt{p(1-\alpha/2)}-\sqrt{q\alpha/2})^2,&0\le\alpha\le2q,\\
  d(1-\alpha),&2q\le\alpha\le1 .
 \end{cases}} \tag{1}
```

The two values coincide at $d^2$ at the join. The limiting largest fraction that may be checked while allowing a guaranteed strict majority is

```math
 \alpha_*=
 \begin{cases}
 1-2\sqrt{pq},&d^2\le1/2,\\
 1-1/(2d),&d^2\ge1/2 .
 \end{cases} \tag{2}
```

For strictly smaller fractions such a law exists for all sufficiently large $n$. For strictly larger fractions every law must allow a failure or a tie. At equality the finite problem matters. At 75% individual accuracy the boundary is about 13.3975% of the readers. At 90% it is 37.5%. These are **possibility limits**. They do not give the probability that any actual group has these correlations.

The argument combines a discrete moment problem, polynomial averaging in a complex disk and a finite tridiagonal matrix. The domain is an integer count. There is no assumption of a physical metric or of observers' errors being generated in Euclidean space.

## 2. The exact finite problem

Let $X\sim{\rm Binomial}(n,p)$ and $H$ be the actual number correct. By [the reduction to counts](README.md), it suffices to match expectations of polynomials of degree at most $t$. Define
$$
 m(n,t)=\min_{g}\frac{\mathbb E[Xg(X)]}{\mathbb E[g(X)]}
$$
over nonzero real polynomials of degree at most $t-1$ nonnegative on $0,\ldots,n$. Then
$$
 L(n,t)=\lfloor m(n,t)\rfloor . \tag{3}
$$
Necessity follows by testing $(X-L)g(X)$. Using $`g(x)=(n-x)_{t-1}`$, the falling factorial, gives $`m\le p(n-t+1)<n-t+1`$. Thus any proposed integer $0\le L\le m$ leaves at least $t+1$ grid sites.

Sufficiency follows by finite-dimensional convex separation. The vector of desired moments belongs to the convex hull of $(1,x,\ldots,x^t)$ on $L,\ldots,n$ exactly if every polynomial of degree at most $t$ nonnegative on that smaller grid has nonnegative binomial expectation. It is enough to consider extreme rays. Indeed normalizing by the sum on that grid gives a compact polytope, since grid values at $t+1$ points determine the coefficients. A vertex must have at least $t$ distinct grid zeros. Otherwise a perturbation vanishing at the zeros and with zero normalization is possible in both directions.

Such a nonzero polynomial has exactly $t$ simple roots on the grid. If nonnegative also on $0,\ldots,L-1$, it already passes. Otherwise it must have its smallest root at $L$, and all values strictly to the left are negative. Dividing by $x-L$ produces a polynomial nonnegative at every integer from 0 to $n$ except possibly at $L$. At $L$ its value is positive by the simple crossing from negative values. This is one of the tests defining $m$. This proves (3).

The same vertex description applies to $g$ on the full grid. For $t=2k+1$ its extreme rays have positive leading coefficient with adjacent pairs of roots, or negative leading coefficient with roots at both endpoints and all other roots in adjacent pairs. A change of sign over a gap containing an unoccupied integer would violate nonnegativity. Positive-leading vertices have the form $f(x)f(x-1)$ up to positive scale with $\deg f=k$. For a lower bound on $m$ it is enough to consider the first type **when it minimizes**. Here is a direct way to dispense with the other type. If $`g=x(n-x)\,\tilde g`$ has the two endpoints, replace $x(n-x)$ by $(n-x)(n-1-x)$. On $1,\ldots,n-1$ the ratio $(n-1-x)/x$ is nonnegative decreasing, so weighting by it cannot raise the mean. New weight at zero can only decrease the mean. The result is a paired product of degree $2k$, possibly with repeated roots, and has nonzero expectation since $g$ had a root at zero and the paired interior factors do not. Thus testing paired products with repetitions suffices.

## 3. The linear branch and a finite lower bound

For any allowed $g$ in (3), the generating polynomial
$$
 P(z)=\frac{\mathbb E[g(X)z^X]}{\mathbb E[g(X)]}
$$
has nonnegative coefficients, $P(1)=1$, and a zero of order at least $n-t+1$ at $-q/p$. Indeed expanding $g$ in falling factorials gives terms proportional to $(pz)^j(q+pz)^{n-j}$ for $0\le j\le t-1$.

Let $r=q/p$ and $b(z)=(z+r)/(1+rz)$. On the unit circle $|b|=1$ and $|P|\le1$. The quotient $P/b^{n-t+1}$ has a removable singularity and is bounded by one on the closed unit disk by the maximum modulus principle. Along the positive real radius $P(x)\le b(x)^{n-t+1}$ with equality at one. Taking the left derivative there yields
$$
 \frac{\mathbb E[Xg(X)]}{\mathbb E[g(X)]}=P'(1)
 \ge(n-t+1)\frac{1-r}{1+r}=d(n-t+1). \tag{4}
$$
This applies even when the nonnegative integer polynomial takes negative values between grid points. It supplies the lower bound in the second branch.

### A finite real proof and a stronger inequality

The complex argument has a counterpart entirely in finite real sums. Set $m=n-t+1$. Write $P(z)=(z+r)^m Q(z)$ and $T(z)=(1+rz)^m Q(z)$, padding coefficients through $n$ with zeros. Their sums at one are both 1. Differentiation gives $P'(1)-T'(1)=md$. The identity $P(z)P(z^{-1})=T(z)T(z^{-1})$ holds as Laurent polynomials. If their respective coefficients are $p_i,t_i$, with the latter possibly negative, it follows that
$$
 \sum_{i,j}|i-j|t_it_j=\sum_{i,j}|i-j|p_ip_j .
$$
Expand $i+j=|i-j|+2\min(i,j)$, multiply by $t_i t_j$, and sum. Writing the minimum as the number of common thresholds below both indices gives
$$
 P'(1)=md+\frac12\sum_{i,j}|i-j|p_ip_j+
 \sum_{h=1}^n\left(\sum_{i=h}^n t_i\right)^2 .
$$
This proves (4) with two nonnegative remainder terms. It is strict here because zero spread would require a single supported monomial, which cannot vanish at the nonzero argument $-q/p$. In particular the first correction is half the mean absolute difference of two independent draws from the tilted count law. [Lean](../../../../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean) checks finite-sum steps, with the polynomial reduction supplied here. [Dependencies](../../../../papers/records-2026-12-25/Inside-R125/Copies/Disk-log.txt)

## 4. The curved branch

We give the details because replacing two consecutive integer roots by one double root without controlling the shift could change the conclusion.

### 4.1 The binomial basis

Write $a=\sqrt{q/p}$ and $b=\sqrt{p/q}$. Give polynomials the inner product of expectation under $X$. Define $e_j(x)$ by the coefficients of

```math
 (1+az)^x(1-bz)^{n-x}=\sum_{j=0}^n \sqrt{\binom nj}\,e_j(x)z^j
```

for integer $0\le x\le n$. Extend coefficients as polynomials in $x$ using the power series at zero. Multiplying two such generating functions and averaging gives $(1+zw)^n$, so these polynomials are orthonormal. Equivalently $e_j$ is the normalized sum of all size-$`j`$ products of distinct centered, standardized Bernoulli variables. Multiplying by $X/n$ gives the Jacobi matrix $J$ with
$$
 J_{jj}=p-dj/n,\qquad J_{j,j+1}=\sigma\sqrt{(j+1)(n-j)}/n .
$$
For example the terms where the extra index lies inside a product use $Z_i^2=1-dZ_i/\sigma$ for $Z_i=(X_i-p)/\sigma$. The others increase its degree by one.

Compress $J$ to $0,\ldots,k$. For $k/n\to u\le q$ its smallest eigenvalue tends to
$$
 \ell(u)=p-du-2\sigma\sqrt{u(1-u)}.
$$
The diagonal minus the two neighboring off-diagonals is at least $\ell(u)-o(1)$ uniformly, since $\ell$ decreases on $[0,q]$ and adjacent coefficients differ by $o(1)$. This bounds the Rayleigh quotient from below by applying $2|xy|\le x^2+y^2$ to each link. An alternating vector on the last $\lfloor\sqrt n\rfloor$ indices gives the reverse bound for $u>0$. The constant vector in degree zero suffices when $u=0$. This proves the upper bound on $m/n$ at $t=2k+1$ by choosing $g=f^2$ with the minimizing coefficient vector.

### 4.2 Controlling the integer shift

Suppose $`k/n\to u<q`$. Fix $c<\ell(u)$ and put $D=J-cI$ on degrees through $k$. It is uniformly positive definite for large $n$. Use the weighted lowering shift $R e_j=r_j e_{j-1}$ with $r_0=0$, $r_j=\sqrt{j/(n-j+1)}$. On this polynomial space translation $Tf(x)=f(x-1)$ has matrix
$$
 T=(I-bR)(I+aR)^{-1}. \tag{5}
$$
Indeed substituting $x-1$ in the generating series multiplies it by $(1-bz)/(1+az)$. The square-root normalization yields the successive products of $r_j$. This formula includes the polynomial value at $x-1=-1$.

**Norm estimate.** In the norm from $D$, $`\|R\|_D\le r_k+o(1)`$. For an explicit proof set $r=r_k$, $d_j=D_{jj}$ and $c_j=D_{j,j+1}$, with missing off-diagonals zero. For the matrix $r^2 D-R^\top D R$ the diagonal entry is $r^2d_j-r_j^2d_{j-1}$. Its right off-diagonal is $r^2c_j-r_jr_{j+1}c_{j-1}$. At zero terms with a missing predecessor vanish. The entries of $D$ are bounded and vary by $o(1)$ between consecutive existing entries. The same is true of the $r_j$. Thus in row $j$ the diagonal is $(r^2-r_j^2)d_j+o(1)$ and the two off-diagonals are $(r^2-r_j^2)c_{j-1}+o(1)$ and $(r^2-r_j^2)c_j+o(1)$, with missing entries omitted. All errors are uniform. Since $d_j-c_{j-1}-c_j$ is positive for large $n$, the quadratic form is bounded below by $-o(1)$ times the ordinary squared norm. Uniform positivity of $D$ proves the estimate.

Write $f=(I+aR)y$, so $Tf=(I-bR)y$. By Cauchy–Schwarz in the $D$ norm,

```math
 \langle f,DTf\rangle
 \ge \|y\|_D^2\left[1-(b-a)\rho-\rho^2\right]
 =\|y\|_D^2(1-b\rho)(1+a\rho),
 \qquad \rho=\|R\|_D .
```

Here the unmarked inner product on coefficient vectors is ordinary Euclidean. Since $r_k\to\sqrt{u/(1-u)}<1/b$, the bracket is positive for large $n$. The left side is exactly $\mathbb E[(X/n-c)f(X)f(X-1)]$. Every required paired-product test therefore passes. By section 2, $\liminf m/n\ge c$ for odd orders. Let $c$ approach $\ell(u)$. Monotonicity in $t$ sandwiches even orders between neighboring odd orders. At $u=q$ the lower bound follows directly from (4), and the upper bound follows from the squared-polynomial tests. This proves the curved branch.

## 5. Why the curve must change

For a law passing $t$ tests, condition on $\lambda$ specified records being wrong, $`0\le\lambda<t`$. This event has probability $q^\lambda>0$. The remaining $N=n-\lambda$ records pass all tests through $t-\lambda$. No correct answers were removed. Thus
$$
 L(n,t)\le L(n-\lambda,t-\lambda).
$$
For $2q<\alpha<1$, choose $\lambda/n\to(\alpha-2q)/d$. Then $N/n\to(1-\alpha)/d$ and the residual test fraction tends to $2q$. Its upper edge for the **guaranteed minimum** is $d^2 N+o(n)$, giving $\limsup L/n\le d(1-\alpha)$. For $\alpha=1$ the elementary bound $L\le n-t$ suffices. With (4) this proves (1). Solving the two branches at $L/n=1/2$ yields (2).

## 6. Interpretation and prior work

A confidence guarantee can depend on correlations beyond the range accessible to a bounded observer. The theorem is deliberately about a worst supported record. Under full independence the probability of a mistaken majority can already be tiny, yet it remains positive. Exact zeros are sensitive to noise. The [large worked example](Cost.md) quantifies the difference between these statements.

This problem belongs to a substantial existing literature. [Benjamini, Gurel-Gurevich and Peled](https://arxiv.org/abs/1201.3261) study Boolean functions including majority under limited independence. [Peled, Yadin and Yehudayoff](https://arxiv.org/abs/0801.0059) study extremal all-ones probability and perturbed polynomial roots. See [Infusino et al.](https://arxiv.org/abs/1504.02989) on discrete moment realization and the recent [Hexagon manuscript](https://hexagonmath.org/2612.04923v1) on the all-ones extremum and its change of regime. That last preprint identifies itself as primarily AI generated. The derivation here works directly with the largest guaranteed lower count. We have not established priority.

The [exact replay](../../../../papers/records-2026-12-25/Inside-R125/Copies/edge.txt) compares finite witnesses, moment ratios and dual rays. The [matrix replay](../../../../papers/records-2026-12-25/Inside-R125/Copies/matrix.txt) checks (5), finite inequalities, and asymptotic examples. Equations (1)–(5) are a written proof. [Vote.lean](../../../../papers/records-2026-12-25/Inside-R125/Copies/Vote.lean) covers the finite sixteen-reader inequalities and extremizers, not this complete limit theorem.
