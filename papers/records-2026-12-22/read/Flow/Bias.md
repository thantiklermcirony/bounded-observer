[All studies](../../ORDER.md) · [Original source](../../collection/Flow/Bias.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much freedom in the galaxy model do the fixed skies need?

[Guide](README.md) · [Prepared coefficients](../../collection/Flow/parameters.txt) · [Signed transfers](Survey.md) · [Calculation](../../collection/Flow/bias.py) · [Full results](../../collection/Flow/bias.txt)

**A quadratic bias alone does not suffice.** For the four preparations of interest the northern squared distances are 38.37 for split, 26.49 for fixed, 26.32 for mixed and 39.71 for the early control. The selected tolerance is 36. The two misses persist even if the quadratic is only required to be nonnegative at the eight measured nodes.

**One common prescription does suffice.** Give each galaxy an independent Gaussian displacement along the line of sight with comoving standard deviation $`2\,h^{-1}\mathrm{Mpc}`$. Use just two galaxy bias parameters per model, fitted to the north and transferred unaltered to the south. All four pass in both caps. This changes how a galaxy's position is inferred from redshift. It leaves the initial pattern and velocity powers unchanged.

The prescription and displacement width are shared across models. The bias coefficients are shared across the sky for each model. Requiring identical numerical biases across different matter predictions is a stronger condition that fails here. These are exploratory fits to previously examined data.

## 1. Hold every initial coefficient fixed

Read [the archived preparations](../../collection/Flow/parameters.py) at the eight BOSS frequencies and combine the [signed columns](../../collection/Flow/survey.txt) before squaring. Use the same external normalization and slope as in [Survey](Survey.md). The comparison labelled early comes from the direct start at $Y=10^6$ in the [evolution table](../../collection/Departure/motion.txt). Every other row starts at $10600$. No fit here changes a preparation or any cosmological parameter.

Keep the [pre-reconstruction BOSS DR12 recovery](../Selection/Multipoles.md), the [Beutler and McDonald](https://arxiv.org/abs/2106.06324) covariance and response, and the [earlier comparison](../Departure/Test.md) of 24 numbers per cap at effective redshift 0.61. Use $x=(k/0.10)^2$ with $k$ in $`h\,\mathrm{Mpc}^{-1}`$. Compare a constant tracer bias, a line $b=b_0(1-x)+b_1x$ and a quadratic $b=b_0(1-x)^2+2b_1x(1-x)+b_2x^2$. The fitted coefficients are positive throughout the tests, ensuring positive bias over the entire band. Each fit uses the north only. The south receives the same coefficients, even in the constant case.

Each entry below is north / south squared covariance distance. All cases use the nominal shot subtraction. The first three columns are fully coherent with no added displacement.

| Preparation | Constant | Linear in $x$ | Quadratic in $x$ | Linear in $x$ with displacement 2 |
|---|---:|---:|---:|---:|
| rest | 804.79 / 253.33 | 19.17 / 26.91 | 19.17 / 26.92 | 20.98 / 27.95 |
| power | 334.47 / 99.11 | 38.01 / 31.89 | 26.00 / 26.07 | 34.66 / 31.24 |
| relative | 56.23 / 29.93 | 49.50 / 33.83 | 43.89 / 30.19 | 42.41 / 31.95 |
| bulk | 208.30 / 61.96 | 31.97 / 29.36 | 26.62 / 26.22 | 28.50 / 28.66 |
| **split** | 61.48 / 27.47 | 40.25 / 30.72 | 38.37 / 29.10 | **34.03 / 29.14** |
| **fixed** | 126.17 / 39.63 | 27.52 / 27.26 | 26.49 / 26.28 | **24.45 / 26.69** |
| **mixed** | 203.49 / 60.37 | 31.90 / 29.48 | 26.32 / 26.27 | **29.14 / 29.00** |
| **early** | 45.80 / 26.48 | 39.78 / 30.00 | 39.71 / 29.78 | **33.27 / 28.33** |

With displacement 2, the fitted linear endpoints are (1.960, 2.204) for split, (2.065, 2.625) for fixed, (1.977, 2.725) for mixed and (2.007, 2.143) for early. The maximum of those eight scores stays below 35.31 under the stepwise reconstruction and below 35.11 with the earlier anisotropic distance stretch. These are sensitivity checks, with the northern fit repeated for each response.

## 2. Three separate physical allowances

Let $M,F,D$ be the predicted matter, matter–velocity and velocity powers. For direction cosine $\mu$ use the clustering part

$$
 P_s(k,\mu)=e^{-(k\mu\sigma)^2}
 \big[b^2 M+2\rho\mu^2 bF+\mu^4 D\big].
$$

* **Line-of-sight spread.** The Fourier amplitude of a Gaussian position offset contributes $\exp[-(k\mu\sigma)^2/2]$. Independent offsets on a pair give the displayed power factor, consistent with the [Gaussian dispersion convention of Ballinger, Peacock and Heavens](https://arxiv.org/pdf/astro-ph/9605017#page=4). At $\sigma=2$ the largest suppression in this band is $1-\exp[-(0.095\times2)^2]$, about 3.55%. The actual galaxy displacement distribution is not measured in this exercise.
* **Stochastic tracer component.** Keep $b^2M$ fixed at given $b$. Take the tracer to be $b$ times a sum of $\rho$ times the matter mode and $\sqrt{1-\rho^2}$ times an independent mode with the same power. Only the cross term is reduced. With $\rho=0.96$ the independent fraction of tracer power is 7.84%.
* **Residual shot.** Add a constant monopole equal to a fraction $\eta$ of each cap's nominal shot subtraction through the full supplied response. This is the [earlier residual convention](../Departure/Test.md). The common fraction uses the two cap-specific nominal values. Here we search positive residuals only.

Change one allowance at a time. The following entries retain the quadratic in $x$ and the same north-to-south procedure.

| Preparation | $\sigma=1.5$ | $\rho=0.96$ | $\eta=0.16$ |
|---|---:|---:|---:|
| split | 34.72 / 28.17 | 33.83 / 27.90 | 34.47 / 28.50 |
| fixed | 24.62 / 25.91 | 24.38 / 25.84 | 24.26 / 26.24 |
| mixed | 24.62 / 25.95 | 24.29 / 25.86 | 24.13 / 26.24 |
| early | 35.90 / 28.79 | 35.02 / 28.53 | 35.65 / 29.11 |

**How small can the allowance be?** Each interval brackets the first amount that permits a north fit and a successful transfer to the south under the nominal response. The lower endpoint excludes every nonnegative node bias in the indicated polynomial family. The upper endpoint has an explicit northern fit passing both caps. Fixed and mixed need zero in either family.

| Preparation and degree in $x$ | Width $\sigma$ in $h^{-1}\mathrm{Mpc}$ | Correlation loss $1-\rho$ | Shot fraction $\eta$ |
|---|---:|---:|---:|
| split, linear | 1.62550–1.62561 | .03679–.03681 | .15928–.15931 |
| split, quadratic | 1.19730–1.19741 | .02020–.02022 | .09596–.09599 |
| early, linear | 1.49186–1.49197 | .03173–.03175 | .14716–.14718 |
| early, quadratic | 1.47801–1.47812 | .03119–.03122 | .14579–.14582 |

The small brackets describe the numerical optimization under fixed assumptions. They have no interpretation as statistical error bars. For example, with linear bias the common 4% loss works under the nominal recovery but misses 36 under both response variations. A 6% loss passes all three. With the displacement raised to 3.5 and a linear bias even **all eight** preparations pass in both caps under each response. This flexibility weakens the case for distinguishing early histories with these summaries alone.

The Gaussian model uses 40-point angular integration. The measurement response retained here maps only input multipoles 0, 2 and 4. For the tested nominal linear fits at widths 2 and 3.5 the largest sampled absolute sixth-to-zeroth multipole ratios are 0.000244 and 0.000547. This check leaves possible window, selection and nonlinear modeling errors. The independent offset, independent tracer mode and constant residual models are alternatives, without evidence here that any one is realized.

## 3. Why one numerical bias cannot fit the competing preparations

Use only mixed and early in the north. Permit a common arbitrary vector $a_i=b_i^2$ and different unconstrained cross-powers at each node. Even drop positivity. For each preparation the whitened multipoles are linear in the shared $a$ and its own cross-powers once its velocity power is fixed. Stack both residual vectors and project away the corresponding design columns by least squares. This gives a lower bound on the **sum** of their scores. The data are used twice to test simultaneous feasibility, without treating the two residuals as independent samples.

| Shared displacement width | No residual shot | Common shot fraction in $[-0.20,0.20]$ |
|---|---:|---:|
| 0 | 148.64 | 128.45 |
| 2 | 147.64 | 127.62 |
| 3.5 | 145.72 | 126.05 |

Both models passing would require a sum at most 72. Even the relaxed fit fails. Holding observed galaxy clustering fixed while changing the matter prediction requires changing the inferred galaxy-to-matter relation.

## 4. Verifying the minima without relying on optimizer convergence

At fixed allowance write the whitened residual as $r(t)=U b^2+Vb+z$ with $b=Pt$ the vector of biases and squares componentwise. The columns of $P$ are the polynomial basis above. Set $L=U^+V$, $R=(V-UL)P$ and let $J_r$ be the residual Jacobian at a trial $t$. For any alternative $t+h$ with $b'=P(t+h)\ge0$,

$$
 r(t+h)-r(t)=U[\mathrm{diag}(b'+b)+L]Ph+Rh.
$$

The two terms are orthogonal. The smallest singular value of the bracket is at least the positive part of the least eigenvalue of $\mathrm{diag}(b)+(L+L^T)/2$, by Cauchy–Schwarz and $b'\ge0$. Multiply this by the smallest singular value of $U$ to get $q$. Expansion of the squared norm yields

$$
 Q(t+h)\ge Q(t)+2r^TJ_r h+h^T Hh,\quad
 H=R^TR+q^2P^TP+2P^T\mathrm{diag}(U^Tr)P.
$$

The calculation checks $H$ positive definite and completes the square to obtain a global lower bound $\ell$ and center $t_c$. In the no-allowance rows the lower bound and feasible northern score agree within $10^{-6}$. The proof accommodates any polynomial nonnegative on the nodes, regardless of the signs of its basis coefficients.

**Excluding smaller allowances.** The global bound gives $`Q(t')\ge\ell+\lambda\|t'-t_c\|^2`$ with $\lambda$ the smallest eigenvalue of $H$. For a change $\epsilon$ in correlation loss or shot, the residual changes by at most $`\epsilon(v+a\|t'-t_c\|)`$ using the value and operator norm of its affine derivative. Minimizing over the radius shows that

$$
 \ell(1-a^2\epsilon^2/\lambda)>(6+v\epsilon)^2
$$

excludes success at every smaller change. The code covers the interval from zero with successive verified steps.

For Gaussian damping step in $s=\sigma^2$. Bounding the angular derivative by $(k\mu)^2$ and taking absolute matrix entries gives a residual change at most $`\epsilon(A\|b^2\|+B)`$, using $`\|b\|\le\|b^2\|+\sqrt8/4`$. At the current step put $T=I-VV^+$ and $K=\sigma_{\min}(TU)$. Then $`K\|b^2\|\le\|r\|+\|Tz\|`$. A candidate passing after the change would satisfy

```math
 \sqrt{\ell}\le\|r\|\le 6+\epsilon\left(B+A(\|r\|+\|Tz\|)/K\right).
```

The replay chooses a step for which these inequalities conflict. The bounds are double-precision checks for the discrete angular and survey calculation.

Run `python bias.py` with NumPy, SciPy and Numba in this directory. It reads the archived coefficients and transfers, uses one thread, and prints the [full table](../../collection/Flow/bias.txt). No new sky or initial-state fit is performed.
