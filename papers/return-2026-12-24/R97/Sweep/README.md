# What can one family of clock tests force?

[Map](../README.md) · [Original clock](../../R96/Exchange/README.md) · [Finite aliases](../Alias/README.md) · [Frequency gaps](../Gap/README.md) · [Algebra in Lean](Sweep.lean) · [Log](Lean-log.txt) · [Code](check.py) · [Replay](results.txt)

**Conditional inverse theorem.** Fix any four distinct positive strengths. Use one unmonitored two-level mediator and sample once at a state-independent nonnegative waiting time $T$ with $0<\mathbb E T^2<\infty$. Use the same waiting law at every coupling. At zero detuning, if the click cross ratio agrees with the strength cross ratio for **every sufficiently small positive coupling**, then the law of $T$ is a mixture of an immediate stop and one exponential. Conversely these laws work at all couplings if the delayed component is nonzero.

No density, fourth moment or analyticity of the waiting law is assumed. We vary only the common coupling. The relative positions of the four preparations stay fixed. A finite list of experiments cannot meet the continuum premise. Other monitoring, a different recorded variable or an environment can change the conclusion. In particular the [record already inside the mediator](../Label/README.md) supplies a different way of realizing the same ratio.

## 1 · The observable equation

Put $Z=T^2$, $s=4g^2/\hbar^2$, $\delta=|\Delta|/\hbar$ and $\phi(\omega)=\mathbb E\cos(\omega T)$. Twice the occupied probability at strength $x$ is $f_\delta(sx)$, with

$$
f_\delta(y)=\frac{y}{\delta^2+y}[1-\phi(\sqrt{\delta^2+y})].
$$

A common nonconstant affine detector response cancels even if it changes between runs of the whole quadruple. Take fixed $`0<x_0<x_1<x_2<x_3`$ and write $f_i=f_\delta(sx_i)$. The comparison requires

$$
\frac{(f_3-f_1)(f_2-f_0)}{(f_3-f_2)(f_1-f_0)}
=\frac{(x_3-x_1)(x_2-x_0)}{(x_3-x_2)(x_1-x_0)} .
$$

For the R96 strengths in increasing order the right side is $9/4$ or $81/4$. We require a defined ratio.

All divided differences below are in the variable $y$ on the scaled nodes $sx_i$. Write $a,b,c$ for the three positive successive spacings, $A,B,C$ for successive first differences, $D=(B-A)/(a+b)$, $E=(C-B)/(b+c)$, and $J=(E-D)/(a+b+c)$. The comparison says $AC=(B-aD)(B+cE)$. The [exact factorization](Sweep.lean) is

$$
AC-(B-aD)(B+cE)=b(a+b+c)(BJ-DE).
$$

Thus $J=DE/B$ whenever $B\ne0$. Cross-ratio distortion is classically related to the [Schwarzian derivative](https://arxiv.org/abs/0710.2629). Here all four nodes approach the endpoint together, and smoothness at that endpoint is part of the problem.

## 2 · The first missing moment

Take $\delta=0$ for the remainder of the proof, so $f(y)=\mathbb E(1-\cos\sqrt{yZ})$. Since $(1-\cos r)/r^2\le1/2$, dominated convergence gives $B(s)\to \mathbb E Z/2>0$. We need to **derive** $\mathbb E Z^2<\infty$ before using a fourth-order expansion.

Fix $\alpha=2/3$. Define

```math
K(s)=\mathbb E[Z\min\{(sZ)^\alpha,(sZ)^{-\alpha}\}],
```

with zero contribution at $Z=0$. Constants below may depend on the nodes and the law but never on $s$. For each second divided difference, removal of the term $yZ/2$ at small $sZ$ and the bound by two on the original integrand at large $sZ$ give

```math
|D(s)|+|E(s)|\le C s^{-2}\mathbb E\min\{(sZ)^2,1\}
\le C s^{-1} K(s).
```

The recursion implies $|J(s)|\le C s^{-2}K(s)^2$ at small scales. At scales bounded away from zero $|J(s)|\le C s^{-3}$ by boundedness of $f$. We can thus use $C(1+s^{-2}K(s)^2)$ globally.

Introduce an independent auxiliary integration variable $U$ with density $e^{-u}$ on the positive axis. This is a tool for the proof. It makes no assumption about the actual timer. Integrating $1-\cos(u\sqrt{yZ})$ gives $yZ/(1+yZ)$. Its third divided difference is positive, with

$$
G(s):=\mathbb E_U[U^6 J(sU^2)]
=\mathbb E\frac{Z^3}{\prod_{i=0}^3(1+s x_i Z)} .
$$

This is an identity of finite linear combinations of bounded function values at fixed $s>0$. The $U^6$ converts the three scaled denominators. Since $K(su^2)\le\max(u^{2\alpha},u^{-2\alpha})K(s)$ and $2-4\alpha>-1$, the bound integrates to

$$
s^2G(s)\le C(s^2+K(s)^2).
$$

We give the tail argument explicitly. Put $`a_i=\mathbb E[Z\,1_{\{2^i\le Z<2^{i+1}\}}]`$ for integer $i$ and $b_j=\sum_i2^{-\alpha|i-j|}a_i$. Then $\sum a_i<\infty$, $b_j\to0$ as $j\to+\infty$, and $K(2^{-j})\le 2^\alpha b_j$. At $s=2^{-j}$ the part of $s^2G(s)$ from the $`j`$th shell is at least $a_j/(1+2x_3)^4$. Hence

$$
a_j\le C(2^{-2j}+b_j^2).
$$

Choose $\beta=3/5$ and then $j_0>0$ large so $C b_i\le\epsilon$ for $i\ge j_0$, with $\epsilon\sum_{h\in\mathbb Z}2^{-(\alpha-\beta)|h|}<1/2$. The definition of $b_j$ gives, for $j\ge j_0$,

$$
b_j\le C'2^{-\alpha j}+\epsilon\sum_{i\ge j_0}2^{-\alpha|i-j|}b_i .
$$
The first term bounds both the early shells and the convolution of $2^{-2i}$ on the late ones. Multiply by $2^{\beta\min(j,n)}$ and take the supremum over $j\ge j_0$. This supremum is finite for each finite $n$. The ratio of two weights is bounded by $2^{\beta|i-j|}$, so the last term contributes at most half the supremum. We obtain a bound independent of $n$. Sending $n$ to infinity gives $b_j=O(2^{-\beta j})$ and then $a_j=O(2^{-2\beta j})$. Since $2\beta>1$, $\sum_{j\ge0}2^{j+1}a_j<\infty$. This proves the missing fourth moment of $T$.

## 3 · All remaining moments

Suppose $\mathbb E Z^m<\infty$ for an integer $m\ge2$. Taylor expansion with dominated remainder gives
$$
f(y)=\sum_{j=1}^m(-1)^{j+1}\frac{\mathbb E Z^j}{(2j)!}y^j+o(y^m).
$$
Indeed the pointwise remainder divided by $(yZ)^m$ is bounded and tends to zero. Thus $B$ expands through order $m-1$ and $D,E$ through $m-2$. Since the constant term of $B$ is positive, $J=DE/B$ expands through order $k=m-2$ with remainder $o(s^k)$. This also holds for $G$ after integration against $U^6$. The normalized remainder for $J$ is bounded globally using its large-scale bound and the polynomial subtracted. The dominating $U^{6+2k}$ has finite mean.

For four independent unit exponentials $U_i$, independent of $Z$, put $W=\sum_i x_i U_i$. Then $G(s)=\mathbb E[Z^3 e^{-sZW}]$. For $k=0$, boundedness as $s\downarrow0$ gives $\mathbb E Z^3<\infty$ by monotone convergence. For $k\ge1$ the coefficients through order $k-1$ exist by the induction hypothesis and equal the corresponding Taylor coefficients under the expectation by domination. After removing them, multiply by $(-1)^k/s^k$. The result stays bounded by the expansion above. Its integrand is

```math
Z^3(ZW)^k\int_0^1 \frac{(1-t)^{k-1}}{(k-1)!}e^{-tsZW}\,dt .
```

Monotone convergence gives $\mathbb E Z^{k+3}<\infty$ since $0<\mathbb E W^k<\infty$. This advances the induction by one.

## 4 · The only possible coefficients

Compare $f$ with

```math
f_*(y)=\frac{P y}{1+Q y},\qquad P=\mathbb E Z/2,\qquad Q=\frac{\mathbb E Z^2}{12\mathbb E Z}>0 .
```

They agree to order two. The fractional-linear function obeys the recursion identically. Suppose the first difference is $c y^m+o(y^m)$ for $m\ge3$ and $c\ne0$. The difference of their third divided differences is

$$
c s^{m-3}\sum_{i_0+\cdots+i_3=m-3}\prod_{j=0}^3 x_j^{i_j}+o(s^{m-3}).
$$

The sum is strictly positive. The identity follows by taking the third divided difference of $1/(1-ty)$, namely $t^3/\prod_j(1-tsx_j)$, and comparing powers of $t$. Yet the difference in $DE/B$ is $O(s^{m-2})$ since both second differences are bounded and differ by $O(s^{m-2})$. This contradicts the recursion.

Hence $`\mathbb E T^{2m}=(2m)!\,P Q^{m-1}`$ for $m\ge1$. For $`0<r<1/\sqrt Q`$, Tonelli's theorem applied to $\cosh(rT)$ gives a finite exponential moment. The cosine transform is analytic on the strip $`|\mathrm{Im}\,\omega|<1/\sqrt Q`$. Its series at zero and analytic continuation give
$$
\phi(\omega)=1-\frac{P\omega^2}{1+Q\omega^2}.
$$
Averaging from zero to $R$ and taking $R\to\infty$ gives $\Pr(T=0)=1-P/Q$ by bounded convergence of the sinc kernel. The remaining mass $P/Q$ has the transform of an exponential of mean $\sqrt Q$. [Uniqueness of the characteristic function](https://abel.math.harvard.edu/~knill/books/KnillProbability.pdf#page=115) applied to the even reflection determines the law on $[0,\infty)$. Conversely such a mixture gives $f_\delta(y)=P y/[1+Q(\delta^2+y)]$ for any detuning, which passes.

**Scope of verification.** Lean checks the divided-difference defect, recursion, rational kernel and single-shell comparison. The analysis and identifiability argument are written mathematics. The replay tests identities and examples. It cannot sample every waiting law or verify the continuum hypothesis.
