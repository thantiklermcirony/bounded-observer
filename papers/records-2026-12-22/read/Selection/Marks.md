[All studies](../../ORDER.md) · [Original source](../../collection/Selection/Marks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much information must a population retain about where it formed?

[Guide](README.md) · [Initial density or initial motion](Motion.md) · [Optimization](../../collection/Selection/marks.py) · [Output](../../collection/Selection/marks.txt)

Suppose a region either acquires a persistent label or does not. Its probability of acquiring one can depend on noisy readings of the local density. How accurately must it distinguish regions to generate a given excess of labelled objects? What other correlations must that decision produce?

**Conditional answer.** In a Gaussian observation model there is an exact minimum precision. At the minimum, even a very complex decision process reduces to a threshold on one number. It then predicts a second, nonlinear correlation from the first one and the abundance alone. With more precision, an explicit interval replaces that prediction.

This is a model for a bounded physical selection process. It does not require a conscious decision. Use of a single binary opportunity per initial region, Gaussian statistics and a conserved label are substantive assumptions. Halo occupations, mergers and galaxy selection require separate treatment. See [Szalay's Hermite expansion](https://adsabs.harvard.edu/pdf/1988ApJ...333...21S), [local Lagrangian bias](https://arxiv.org/abs/1208.0229) and [Lazeyras et al.](https://arxiv.org/abs/1512.05283) for related established methods.

## 1. Separate the available information from the decision

Take a smoothed present-extrapolated Gaussian growing contrast $F$ of variance $\sigma^2$ and a local measurement vector $R=kF+\eta$ with centered Gaussian noise of positive definite covariance $\Sigma$, independent of the entire field. Any extra randomness in the decision is independent given the measurements. Write

$$
 J=k^t\Sigma^{-1}k,\qquad
 T=\frac{k^t\Sigma^{-1}R}{\sqrt{J(1+\sigma^2J)}},\qquad
 \rho=\mathrm{Corr}(F,T)=\frac{\sigma\sqrt J}{\sqrt{1+\sigma^2J}} .
$$

For $J>0$, $T$ is a unit normal. Whiten the measurements and rotate the signal into the first coordinate. The other coordinates then contain independent noise only. Every selection rule has the same relevant moments as a probability $a(T)$ between zero and one. If $J=0$ there is no association. Here $J$ measures precision referred to the growing amplitude. It is not a count of computation steps.

Let $L$ be the binary label, $p=\mathbb E L$ its abundance with $`0<p<1`$, and $I=L/p-1$. Use the coefficients

$$
 B_1=\mathbb E[IF]/\sigma^2,\qquad
 B_2=\mathbb E[I(F^2-\sigma^2)]/\sigma^4 .
$$

These are ensemble projections, not a pointwise linear mapping. Conditional Gaussian moments give

$$
 c=\mathbb E[Ta(T)]=p\sigma B_1/\rho,\qquad
 b=\mathbb E[(T^2-1)a(T)]=p\sigma^2 B_2/\rho^2 .
$$

In the common-field limit $B_1$ can play the role of the inherited coefficient $B$ in [Flow](../Lightcone/Flow.md). It need not explain the full observed bias. In particular an independent velocity history can also contribute.

## 2. The sharp precision requirement

Assume $B_1>0$ by reflecting the signal if necessary. Write $\phi,\Phi$ for the standard normal density and distribution, $t=\Phi^{-1}(1-p)$ and $m=\phi(t)$. Pointwise $(T-t)(a(T)-\mathbf1_{T\ge t})\le0$. Taking expectations at fixed abundance gives $c\le m$, with equality only for the threshold up to null sets. All smaller nonnegative $c$ are possible by randomizing between this rule and constant probability $p$. Thus finite precision suffices exactly when $`p\sigma B_1<m`$ and

$$
 \boxed{J\ \ge\ J_{\min}=\frac{(p B_1)^2}{m^2-(p\sigma B_1)^2}.}
$$

At equality integrate the normal density over the upper tail to get $b=t m$. It follows that

$$
 \boxed{B_2/B_1^2=t p/m.}
$$

The dependence on both precision and variance cancels. At abundance one half this curvature is zero by symmetry. Rarer upper-tail selection predicts positive curvature. This relation is forced **only at minimum precision**.

## 3. All possible second coefficients at any allowed precision

Find the interval $[l,u]$ of Gaussian mass $p$ and first unnormalized moment $c$. For fixed mass and lower-tail probability $q\in[0,1-p]$, its endpoints are $\Phi^{-1}(q),\Phi^{-1}(q+p)$. The first moment $\phi(l)-\phi(u)$ increases continuously from $-m$ to $m$ because sliding an interval of fixed probability to the right replaces smaller values with larger values. Infinite endpoints are allowed.

For every admissible rule the product $(T-l)(T-u)(a(T)-\mathbf1_{l\le T\le u})$ is nonnegative. The constant and linear terms vanish on integration by the matching constraints. Thus the interval minimizes $b$. To maximize $b$ complement the minimizing interval of mass $1-p$ and first moment $-c$, with endpoints $l',u'$. The exact range is

$$
 l\phi(l)-u\phi(u)\le b\le u'\phi(u')-l'\phi(l').
$$

Use limits at infinite endpoints. Randomizing between the two rules fills the interval. Multiplying by $\rho^2/(p\sigma^2)$ gives the range for $B_2$. The [calculation](../../collection/Selection/marks.txt) compares this construction with 50 discrete optimization problems. For $p<1/2$ the minimum second moment increases with positive $c$, since its derivative is $l+u>0$ by differentiating the two endpoint constraints. The upper endpoint is nonnegative for $c\ge0$ in this case, by the same symmetry and the positive threshold endpoint. For $p>1/2$ use complementation and reflection. This determines the smallest precision admitting $B_2=0$.

A spatial test follows. For a jointly Gaussian field and noise independent of the full field, write $\xi_{xy}=\mathbb E[F(x)F(y)]$. Conditional moments give exactly

$$
 \mathbb E[I(x)F(y)]=B_1\xi_{xy},\qquad
 \mathbb E[I(x)F(y)F(z)]=B_2\xi_{xy}\xi_{xz}.
$$

The second is a three-point measurement of the imprint. Transport to later positions, nonlinear growth, sampling and independent velocity effects can change the measured result. A binary label cannot obey $I=B_1F$ exactly at nonzero coefficient for an unbounded Gaussian. Orthogonal residuals matter for its auto-power.

## 4. An illustrative test with the earlier calibration

Choose $p=0.10,\ \sigma=0.20$ for illustration and adopt $B_1=0.96429$ from the earlier conditional fit. Then $J_{\min}=0.305595$ and $B_2=0.6790$ at the minimum. At twice this precision the exact range is about $[0.349,1.729]$. Suppressing the quadratic coefficient altogether requires at least **3.208 times** the minimum precision, rounded to the nearest 0.001. At 1% abundance this factor rises to 7.34.

If a device or physical precursor senses only the growing local contrast $D(y)F$ with additive independent noise, its local precision must be $J/D(y)^2$. This is about 20.75 million at $y=10600$ and 0.515 at $y=1.51$ for the example. They are inverse variances in dimensionless density units. They are sample counts only for independent unit-variance readings. The early requirement expresses how small the local signal is in the dust reference. Neither the signal model, abundance nor a choice to spend the minimum precision has been derived from galaxy formation.
