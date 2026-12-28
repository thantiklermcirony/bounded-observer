# Can clocks that compare neighbours recover the longest waves?

**R353 · A conditional response theorem and two finite failures**

[Which clock outcome?](Clocks.md) · [Incidence dynamics](../Inside-R351/Read.md) · [Synthetic checks](modes.py) · [Output](modes.txt)

Suppose a local energy excess favours a change in the number of links nearby. The response could fade at larger scales because long waves in the link count barely fluctuate. Would it help to let nearby clocks disagree a little while distant clocks can disagree a great deal?

**Yes in one precise model, with two conditions.** Energy fluctuations must be strong enough relative to the small eigenvalues of the web. They must also track the quantity we hope will change. In a Gaussian model the two tests give an exact response formula. A discrete counterexample with the very same unweighted second moments reverses its conclusion. For a changing web we give a direct test avoiding that approximation.

This is a calculation about the selected clock return in [Clocks](Clocks.md). The choice of clock law, its control by the web and the selection of that return are additional physical assumptions. The numbers below are synthetic. No result here establishes gravitational dynamics.

## 1. A local cost with a large long-wave variance

Use a connected finite undirected web on $n\ge2$ sites, with positive edge weights $w_a$. Let $B$ have one row per edge, its signed incidence vector multiplied by $\sqrt{w_a}$. Write $L=B^\top B$, $\Pi=I-\mathbf1\mathbf1^\top/n$. The pseudoinverse $L^+$ inverts $L$ on the zero-sum subspace and kills the constant vector. The smallest positive eigenvalue is $\lambda_1$. This definition of a long wave uses the web alone.

Following the [clock convention](Clocks.md), let $t$ be the **difference of two independent draws** of the clock. Each actual draw therefore has half the covariance quoted below. Compare two centered Gaussian laws for $t$.

* Independent site offsets with the mean removed have covariance $C_{\rm site}=\sigma^2\Pi$.
* Assigning a quadratic cost to disagreements across edges gives the density on $\mathbf1^\perp$

```math
Z_G^{-1}\exp\!\left(-\frac{\sum_{a=uv}w_a(t_u-t_v)^2}{2\tau^2}\right),
\qquad
Z_G=\frac{(2\pi\tau^2)^{(n-1)/2}}{\sqrt{\det{}'L}}.
```

Here $\det{}'L$ multiplies the positive eigenvalues. Diagonalizing $L$ gives $C_{\rm edge}=\tau^2 L^+$. This is a finite zero-average Gaussian free field. See [Abächerli and Černý](https://arxiv.org/abs/1909.01972) for zero-average fields on regular graphs.

For centered rest energy $e$ and extra energy $s$, the return likelihood is the characteristic function of $t$ at $e+s$,

$$
W_C(e+s)=\exp\big(-(e+s)^\top C(e+s)/2\big).
$$

Thus the edge choice multiplies the cost of an energy mode by $1/\lambda$ at fixed $\tau^2$. Local disagreement remains controlled because

```math
\sum_{a=uv} w_a\,\mathbb E(t_u-t_v)^2
=\tau^2\mathrm{tr}(LL^+)=\tau^2(n-1).
```

Each summand is at most $\tau^2$ since $BL^+B^\top$ is an orthogonal projection. For the site law the sum is $2\sigma^2\sum_a w_a$. Compare the two at equal average edge cost by setting $\sigma^2=\tau^2(n-1)/(2\sum_a w_a)$. This controls the aggregate local budget. It allows large absolute offsets. On a unit cycle the variance at a site is $\tau^2(n^2-1)/(12n)$. Indeed the inverse quadratic form for a unit source and sink $r$ steps apart is $r(n-r)/n$, obtained by splitting the unit current between the two arcs inversely to their lengths. Summing over the sink and using the zero row sums gives the diagonal formula.

**Which measure over webs?** We normalize the clock separately on every web, so $W_C(0)=1$. Using the unnormalized integral over $t$ instead would multiply the weight by $Z_G$. Even at fixed size and edge count that changes the ensemble. It can be a large change. The normalized construction requires preparing and undoing a web-dependent clock or an equivalent operation. A local quadratic cost does not supply that mechanism. Distinct recorded clock addresses can also change the answer, as [Clocks](Clocks.md) explains.

## 2. The exact Gaussian criterion

First fix the web used to label modes. Model a centered geometric quantity $m$ and centered rest energy $e$ as jointly Gaussian fluctuations **before** any clock weighting. A positive $m$ can represent a link deficit. Assume their covariance blocks are diagonal in a common real orthonormal eigenbasis of $L$, including a choice inside any degenerate space. Equivalently for this calculation the pairs $(m_j,e_j)$ are independent across modes. A web whose geometry itself changes needs the separate test in Section 4.

Omit the index in a nonconstant mode. Write

$$
M=\mathrm{Var}(m)>0,\quad V=\mathrm{Var}(e)>0,\quad
D=\mathrm{Cov}(m,e),\quad
\kappa=-D/M,\quad \rho^2=D^2/(MV).
$$

If $D<0$ one extra unit of deficit predicts $\kappa$ less rest energy by linear regression. Perfect compensation of a small added energy $s$ would give response $1/\kappa$. Define the dimensionless fraction $`F=\kappa\,\partial_s\langle m\rangle_s`$, where the brackets use the normalized selected ensemble. If $D=0$ the response vanishes in this model and there is no finite compensation scale.

**Theorem.** With $q=\tau^2/\lambda$ for edge clocks or $q=\sigma^2$ for site clocks and $x=qV$,

$$
\langle m\rangle_s=-\frac{qD}{1+qV}s,\qquad
F=\rho^2\frac{x}{1+x}.
$$

To prove it, multiply the marginal density of $e$ by $\exp(-q(e+s)^2/2)$. Completing the square gives mean $-qVs/(1+qV)$, variance $V/(1+qV)$ and mean likelihood $(1+qV)^{-1/2}\exp(-qs^2/(2(1+qV)))$. The conditional mean of $m$ given $e$ stays $De/V$. Multiplication gives the result, including the perfectly correlated limit. For a whole independent collection of modes the mean likelihood is the product of these factors. Even a strong response in the selected ensemble may have a costly return probability.

There are two obstructions. For any desired fraction $`0<f<1`$, a finite gain suffices exactly when

$$
\rho^2>f,\qquad x\ge\frac{f}{\rho^2-f}.
$$

For example a 90% response requires $x\ge9$ at perfect correlation. At squared correlation 0.90 it cannot be reached with any finite $x$. A strong fit across all sites does not bound the correlation in the longest mode.

If $V(\lambda)\sim A\lambda^\alpha$ with $A>0$, fixed $\tau>0$ and $\rho^2\to r$, the edge fraction tends to

```math
\begin{cases}
r,&\alpha<1,\\
r\,\tau^2 A/(1+\tau^2 A),&\alpha=1,\\
0,&\alpha>1.
\end{cases}
```

The site fraction tends to zero for every $\alpha>0$ at bounded $\sigma$. When $e=-\kappa m$ exactly, substitute $V=\kappa^2 M$ and $\rho^2=1$. A common dimensional rate across modes would additionally require a common nonzero limiting $\kappa$. In general even the exponent of $M$ need not be the exponent of $V$.

## 3. Two ways the inference can fail

**A broad band can hide any of the three answers.** The available preliminary summaries of clock-weighted webs pool squared deficit and its fitted energy slope across fixed eigenvalue bands. They indicate suppression in a broad low band. They do not track progressively smaller eigenvalues and their *unweighted* joint moments over a sequence of increasing sizes. A fixed band can keep most of its mass away from zero as the web grows. A mode already reweighted by a clock can also have a different variance. The summaries cannot select the exponent required in Section 2.

For an exact illustration, take a weighted triangle. Give edge 12 weight $1/16-\ell/6$ and the other edges weight $\ell/3$, with $0<\ell<1/8$. The two nonconstant eigenvalues are $\ell,1/8$ on vectors proportional to $(1,1,-2),(1,-1,0)$. Set $m=-e$ and let the two Gaussian variances be $\ell^\alpha,1-\ell^\alpha$. A band containing both has the same sums $(\sum M,\sum V,\sum D)=(1,1,-1)$ at every $\ell$ and every positive $\alpha$. At $\ell=1/4096,\tau^2=1$, the lowest-mode fractions for $\alpha=1/2,1,2$ are respectively **64/65, 1/2 and 1/4097**. Even adding total energy power to such a summary leaves the ambiguity.

**The same unweighted variance in every mode can hide the opposite result.** Keep $e=-m$ but give $m$ the three values $0,\pm\sqrt{2V}$ with probabilities $1/2,1/4,1/4$. The variance and correlation match the Gaussian model exactly. After weighting at $s=0$ the two nonzero states together have probability $1/(1+\exp x)$. Differentiating the normalized mean at zero gives

```math
F=q\mathrm{Var}_{\rm selected}(m)=\frac{2x}{1+\exp x}.
```

This tends to zero as $x$ grows. A web that almost always stays in its zero-deficit state has little left to shift. The following synthetic check uses the first positive eigenvalue $4\sin^2(\pi/n)$ of unit cycles, $V=\sqrt{\lambda_1}$, $\tau^2=1$ and site clocks with equal mean edge cost.

| Sites | Gaussian, site clocks | Gaussian, edge clocks | Three states, edge clocks |
|---:|---:|---:|---:|
| 16 | 0.15462 | 0.71933 | 0.36682 |
| 64 | 0.04608 | 0.91063 | 0.000765 |
| 256 | 0.01208 | 0.97604 | below $2\times10^{-16}$ |
| 1,024 | 0.00306 | 0.99390 | below $6\times10^{-69}$ |

The cycle supplies a mode basis for these synthetic fluctuations. Its actual vertex degrees are all equal. The next check uses actual degree deficits.

## 4. A direct test when the web itself changes

Allow any finite prior over connected webs of the same size. On each web compute its own $L$, centered energy $e$, centered geometric observable $m$ and spectral projection $P_B$ onto a chosen nonconstant band. Include whole eigenspaces. Choose the root $o$ uniformly before weighting. Add a local source $s=\eta\Pi\delta_o$ and hold the definitions of these observables fixed on each web. The selected joint distribution on webs and roots multiplies the prior by $W_C(e+s)$ and then normalizes once. At zero source the root is still uniform. Denote this selected zero-source average by $\mathbb E_0$.

**Exact slope.** For any fixed readout $A(G,o)$, differentiation gives

```math
\left.\partial_\eta\langle A\rangle_\eta\right|_0
=-\mathrm{Cov}_0\big(A,(Ce)_o\big).
```

For $`A=(P_Bm)_o`$ the two root means are zero. Summing over roots gives the following response per retained mode whenever the denominator is positive,

```math
R_B=\frac{n}{\mathbb E_0\mathrm{tr}\,P_B}
\left.\partial_\eta\langle (P_Bm)_o\rangle_\eta\right|_0
=-\frac{\mathbb E_0[m^\top P_B C e]}{\mathbb E_0\mathrm{tr}\,P_B}.
```

For edge clocks the numerator including its sign becomes $-\tau^2\mathbb E_0\sum_{j\in B}m_j e_j/\lambda_j$. For site clocks it becomes $-\sigma^2\mathbb E_0\sum_{j\in B}m_j e_j$ under their **own** zero-source measure. The normalization makes a reference increment $\eta\Pi\delta_o/\kappa$ on a fixed web give $R_B=1/\kappa$. This test needs neither Gaussian web fluctuations nor aligned eigenvectors across webs.

For an extended source $\eta u_{G,o}$ replace $`(Ce)_o`$ by $u_{G,o}^\top Ce$. For a shell observable use the same covariance with the actual shell readout. A spectral slope alone proves no distance law or equality of different source profiles. Averages over graph balls need not commute with $L$.

**Four sites suffice for a failure.** Give equal prior weight to a four-cycle and a triangle with one pendant edge, all weights one. Take $m_i=2-d_i$ for degree $d_i$ and $e=-m$. On the cycle $e=0$. On the second graph the unit source and sink are the hub and leaf, so $e^\top L^+e=1$. The two values of $\det{}' L$ are 16 and 12. For normalized edge clocks and all three nonconstant modes,

$$
R_{\rm all}=\frac{\tau^2}{3(1+\exp(\tau^2/2))}.
$$

As the clocks become freer the response ultimately vanishes despite exact proportionality of energy and deficit. The replay verifies this formula against direct small positive and negative perturbations summed over all roots.

## 5. A falsifiable size comparison

Here is a proposed finite decision, with 90% chosen as a stress test. There is no preferred numerical tolerance in the framework.

1. **Fix the ensemble and cost first.** Use four increasing sizes from the same web family. Keep admissibility rules and source normalization unchanged. Fix $\tau^2$ at the first size, compare to the site law at equal edge cost, and keep the per-web normalization convention. Verify that $\lambda_1$ actually decreases with size. Failure to reach smaller eigenvalues leaves the long-wave claim untested.
2. **Keep raw mode information.** Use the first full positive eigenspace and the band $[\lambda_1,2\lambda_1]$ separately. Retain eigenvalues, dimensions, projected energy and deficit powers and their signed cross-products for each web. Measure the prior with both clock weights off. With degeneracies, sum within each eigenspace. A claimed Gaussian forecast needs simultaneous diagonalization and estimates at the relevant modes. In a band, compute the predictions mode by mode before averaging. A ratio of broad-band sums cannot replace that step.
3. **Predict before the two largest sizes.** Fix a positive reference $`\kappa_*`$ using the smaller sizes independently of their selected responses. State the hypothesis that $`\kappa_*R_B`$ lies in $[0.9,1.1]$ on both larger sizes and both bands. For the Gaussian explanation also check the mode criterion of Section 2 using the bare fluctuations and the measured $\kappa_j$. A squared correlation at or below 0.9 rules out the 90% Gaussian fraction *in that mode* at finite clock width. It need not invalidate a different non-Gaussian law.
4. **Try to break the prediction.** Draw independent zero-source samples for each clock law, calculate the exact covariance slope and compare it to paired positive and negative sources at two decreasing strengths. Report uncertainty over independent runs, mixing and any concentration of importance weights. Roots on one web are dependent. Counting them as independent webs overstates precision. Use simultaneous uncertainty intervals for the four target comparisons. A single interval wholly outside the target rejects that finite prediction. Overlap alone leaves it undecided. Check actual shell readouts and narrow versus spread sources separately.

If reusing site-clock samples for the edge ensemble, the extra zero-source log weight for normalized clocks is $(\sigma^2 e^\top e-\tau^2 e^\top L^+e)/2$. This requires the individual web and an inverse-Laplacian solve on the centered subspace. Reweighting cannot recover configurations absent from the sample. A local change of links generally changes the inverse throughout the web.

## 6. Finite clocks and scope

The Gaussian integral above uses continuously valued offsets on a finite graph. An explicit finite approximation helps expose the cost. Write $z_j=\tau(e_j+s_j)/\sqrt{\lambda_j}$ in an orthonormal mode basis. For even $K$, supply $K/2$ independent fair signs **per mode per draw**, with individual delay magnitude $\tau/\sqrt{K\lambda_j}$ along mode $j$. The difference of two draws has the desired covariance. Its characteristic function and error satisfy

$$
W_K=\prod_j \cos(z_j/\sqrt K)^K,\qquad
|W_K-W_C|\le \frac{\sum_j z_j^4}{6K}.
$$

Taylor remainders give $|\cos y-(1-y^2/2)|\le y^4/24$ and $|\exp(-y^2/2)-(1-y^2/2)|\le y^4/8$. Telescope the products, whose factors have magnitude at most one. This error bound is for specified energies. It need not stay small as the lowest eigenvalue falls. Preparation in the eigenbasis can itself require global knowledge. Keeping unmerged sign histories as equal-weight addresses lets a perfectly copied history give a web-independent baseline at fixed $n,K$.

[The deterministic replay](modes.py) checks the graph identities by rational elimination, the Gaussian threshold by rational comparisons, the two counterexamples and the finite-clock bound. It uses floating point for exponentials, cycle examples and finite differences. The result identifies a mechanism worth testing and a way it can fail. It leaves the physical origin of the clock measure, the observed branch and the distribution of webs open.
