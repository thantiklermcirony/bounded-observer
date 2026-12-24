[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R125/Copies/Expansion.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# The first cost beyond the entropy rate

[Exact preparation budgets](Cost.md) · [Binomial basis and integer shift](Threshold.md) · [Numerics](../../../../papers/records-2026-12-25/Inside-R125/Copies/matrix.py)

The [large bank calculation](Cost.md) shows that for a fixed individual accuracy $`1/2<p<1`$ and test order $1\le t=o(n)$ the best exact preparation cost per reader approaches $1-h_2(p)$. The way it approaches that limit is sensitive to the number of jointly checked readers. The result below uses all word probabilities, including arbitrarily unlikely ones.

Put $k=\lfloor(t-1)/2\rfloor$. Let $\lambda$ be the largest eigenvalue of multiplication by $Z=X-np$ compressed in the binomial inner product to polynomials of degree at most $k$. Here $X\sim{\rm Binomial}(n,p)$. The matrix is $nJ-npI$ in the notation of the [count theorem](Threshold.md). Its diagonal is $-(2p-1)j$ and its off-diagonal entries are $\sqrt{p(1-p)(j+1)(n-j)}$. Then the exact fractional resource of the [preparation task](Cost.md) satisfies
$$
 \boxed{W(n,t)=n[1-h_2(p)]+\lambda\log_2\frac{p}{1-p}+
 \tfrac12\log_2 n+O_p(k+1).} \tag{1}
$$
The implied constants can depend on $p$. This is a written asymptotic argument. It adds no uniform claim as $p$ approaches either endpoint. Even if one requires a guaranteed strict majority, the same estimate holds in this regime.

## 1. A narrow interval supporting all the moments

Put $m=k+1$. Multiplication by $Z$ from degrees at most $k$ to degrees at most $k+1$ has norm $O_p(\sqrt{nm})$ by the tridiagonal formula and a row and column sum bound. In particular $0\le\lambda=O_p(\sqrt{nm})$. The shift $Tf(x)=f(x-1)$ satisfies $`\|T-I\|=O_p(\sqrt{k/n})`$ by the formula $T=(I-bR)(I+aR)^{-1}$ and the norm of $R$ in the ordinary orthonormal coefficient basis. Fix any unit-norm polynomial $f$ of degree at most $k$ and set $g=fTf$ pointwise. Then
$$
 \mathbb E g=1+O_p(\sqrt{k/n}),\qquad
 -O_p(\sqrt{nm})\le\frac{\mathbb E Zg}{\mathbb E g}
 \le\lambda+O_p(m),\qquad
 \frac{|\mathbb E Z^2g|}{\mathbb E g}=O_p(nm).
$$
For the upper first moment use $\mathbb E Zf^2\le\lambda$ and Cauchy–Schwarz on the shift error. For the second use $\langle Zf,ZTf\rangle$. These estimates are uniform over $f$.

Let $L=\lceil n/2\rceil+1$, $U=\lceil np+\lambda+C_p m\rceil$ with sufficiently large fixed $C_p$. Since $m=o(n)$ and $p$ is fixed, for large $n$ the interval lies in the grid with more than $t+1$ sites. We show a law supported there can pass all the tests. Use the finite moment cone argument from the count theorem. For odd $t=2k+1$ the extreme nonnegative polynomials are $(x-L)g$ and $(U-x)g$, up to positive multiples, with $g$ a product of adjacent root pairs. The first-moment estimates make both expectations nonnegative.

For even $t=2k+2$ a paired product of degree $2k+2$ is automatically nonnegative on every integer. The only remaining extreme rays are $(x-L)(U-x)g$ with $\deg g=2k$. Put $A=np-L$, $D=U-np$ and $\mu=\mathbb E[Zg]/\mathbb E g$. After division by $\mathbb E g$, the expectation in question is
$$
 A(D-\mu)+D\mu-\mathbb E[Z^2g]/\mathbb E g .
$$
Here $A\ge c_p n$ for some $c_p>0$. The last two terms in absolute value are $O_p(nm)$ with constants independent of the chosen fixed $C_p$ for sufficiently large $n$, since $C_p m=o(\sqrt{nm})$. The first term dominates by choosing $C_p$ large. This proves existence for both parities.

Distribute each count uniformly on its shell. Every word has mass at most $1/\binom nU$ because the supported shells all lie above half. Taylor expansion of Stirling's formula gives
$$
 \log_2\binom nU
 = n h_2(p)-\lambda\log_2[p/(1-p)]-\tfrac12\log_2 n+O_p(m).
$$
This proves the upper half of (1).

## 2. A polynomial that forces the cost

Let $f$ now be a unit top eigenvector polynomial for $\lambda$. Use
$$
 F(x)=(x-np-\lambda+1)f(x)^2.
$$
Its degree is at most $t$ and its binomial expectation is 1. Every feasible word probability cap $z$ therefore satisfies
$$
 1\le z\sum_{x=0}^n\binom nx\max(0,F(x)).
$$
The sum begins at $j=\lfloor np+\lambda\rfloor$ or later. For $x=j+l$ the positive linear factor is at most $l+1$ and the ratio of successive binomial coefficients is bounded above by some fixed $\rho_p<1$ for large $n$.

We record the polynomial bound to avoid losing an extra factor of $\log n$ in the error term. Use the coefficient generating function from the count theorem on the complex circle of radius $r=\sqrt{m/n}$. Since $r\to0$, the logarithm of its modulus is at most
$$
 C_p(|x-np|r+nr^2).
$$
Indeed expand the two logarithms at zero, keeping their linear terms and bounding the remaining series by a constant times $nr^2$. The linear coefficient is $(x-np)/\sqrt{p(1-p)}$. By Cauchy's coefficient estimate each normalized $e_i(x)$ for $0\le i\le k$ is bounded by the exponential of this expression. The extra factor $r^{-i}/\sqrt{\binom ni}$ is at most one by $\binom ni\ge(n/i)^i$ for $i>0$. Applying Cauchy–Schwarz to the coefficient vector gives

```math
 |f(j+l)|^2\le \exp(C'_p m+C'_p r l)
```

after increasing the constant since $|j-np|=O_p(\sqrt{nm})$. Now $`\rho_p\exp(C'_p r)`$ is eventually bounded strictly below one. The entire sum is at most $\binom nj\exp(O_p(m))$ by the convergent weighted geometric series. Using Stirling at $j$ gives the matching lower bound in (1).

## 3. What it predicts

For one or two readers checked at a time, $k=0$ and $\lambda=0$. For three or four, $\lambda$ is the larger eigenvalue of the two-by-two matrix with diagonal $0,-(2p-1)$ and coupling $\sqrt{np(1-p)}$. The first extra cost of order $\sqrt n$ therefore appears at the **third** reader. For $k\to\infty$ with $k=o(n)$,
$$
 \lambda\sim2\sqrt{p(1-p)nk}.
$$
An upper bound follows from the largest row sum in absolute value. A unit vector constant on the last $\lfloor\sqrt k\rfloor$ coordinates and zero elsewhere gives the matching lower bound since their couplings approach $\sqrt{p(1-p)nk}$ in relative terms and the diagonal is $O(k)$. The extra cost grows like $\log_2[p/(1-p)]\sqrt{2p(1-p)nt}$ for growing sublinear $t$. This is a statement about the specified exact preparation problem. It does not estimate the heat dissipated by a physical controller.
