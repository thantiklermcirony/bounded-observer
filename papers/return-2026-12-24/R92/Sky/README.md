# A common ruler rules out the bare two-power expansion in the compressed data

[R92 overview](../README.md) · [Global bounds](check.py) · [Replay](results.txt) · [Measurements](desi_gaussian_bao_ALL_GCcomb_mean.txt) · [Covariance](desi_gaussian_bao_ALL_GCcomb_cov.txt)

**The failure is in the shape of the expansion history.** For an expanding closed FLRW universe with $H^2$ equal to a constant plus a term proportional to $a^{-2}$, no choice of either coefficient, the absolute acoustic scale or the curvature radius fits the 13 archived DESI DR2 distance summaries within the nominal joint 95% ellipsoid. The same conclusion follows from the six radial distances alone. Even giving the universe its ruler in advance leaves this discrepancy.

| Test | Certified squared residual $Q$ | Nominal joint 95% budget |
| --- | ---: | ---: |
| Six radial entries, two-power law, global minimum | 57.9409580543 to 57.9409580544 | 12.60 |
| All 13 entries with covariance, closed geometry, global minimum | 139.949755251 to 139.949792252 | 22.38 |
| All 13, one closed example with an added pressureless matter term | at most 9.506629 | 22.38 |

The radial test is contained in the full test. The two costs must not be added. The last row establishes a feasible expansion history, with **no** claim that this programme generates the additional matter or the acoustic feature. These bounds apply to the specified expansion law. They do not rule out general closed geometries, other observer models or the programme as a whole.

## 1. Measurements and assumptions

Use standard FLRW redshift $y=1+z=a_0/a$, a common comoving ruler of present length $r_d$, and $F(y)=(H r_d/c)^2$. The bare hypothesis is

$$
F(y)=A+B y^2>0,\qquad 1\le y\le3.33 .
$$

Both signs of $A$ and $B$ are admitted. In normalized closed coordinates set $w=(r_d/a_0)^2>0$. We let $w$ vary independently of the two expansion coefficients, thereby testing a larger family than any submodel tying them together. Define the dimensionless radial, transverse and volume distances

```math
h(y)=F(y)^{-1/2},\quad
J(y)=\int_1^y h(v)\,dv,\quad
m(y)=\frac{\sin(\sqrt w J(y))}{\sqrt w},\quad
v(y)=[z\,m(y)^2 h(y)]^{1/3}.
```

The continuous flat limit $w=0$ is included in the bounds. Neither $H_0$ nor $r_d$ in megaparsecs is supplied. The redshift–scale relation, propagation law for the distances and interpretation of the measured feature as a shared ruler are assumptions.

**Data provenance.** The source is the DESI Collaboration's DR2 baryon acoustic oscillation analysis. The combined tracer selection and effective redshifts are described in [DESI DR2 Results II, Section III and Table 4](https://arxiv.org/html/2503.14738v3#S3) and the associated [Lyman-alpha forest analysis](https://arxiv.org/abs/2503.14739). The two files below are unmodified copies of the programme's earlier archive from the [Cobaya BAO distribution](https://github.com/CobayaSampler/bao_data). All arithmetic uses the archived vector and covariance, including where the distributed errors differ from numbers in the paper's table.

| Distributed file | SHA-256 of archived bytes |
| --- | --- |
| [Mean vector](https://raw.githubusercontent.com/CobayaSampler/bao_data/master/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt) | `9ac154ab583ce759c0f7eef3c978c7c70a6ead2d18774caceadf1a350a640585` |
| [Covariance](https://raw.githubusercontent.com/CobayaSampler/bao_data/master/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt) | `252a143274c8a07c78694c119617d36594f6d7965d00319ca611c6ffb886e509` |

This is a retrospective use of compressed observations. The BAO analysis includes reconstruction, a template, redshift bins and systematic-error modeling. This note does not rerun the survey analysis or establish validity of the compression for a radically different cosmology. The earlier Return-Field sky calculation used these same data with an additional $y^6$ term and an early propagation assumption. Here the two-power restriction itself is tested, without assumptions about the ruler's origin, drag epoch or signal speed.

Let $D$ denote the measurement vector, $\Sigma$ the archived covariance and $d$ the predictions in file order. Use $Q=(d-D)^\top\Sigma^{-1}(d-D)$. The code checks positive definiteness and the block structure. There is one volume measurement at $z=0.295$ and six radial–transverse pairs. Within each pair the covariance is nonzero. The final pair is stored in the opposite order from the other five.

For a pair with residuals $(r_H,r_M)$ and covariance entries $(V_H,V_M,C)$, completing the square gives

$$
\frac{r_H^2}{V_H}+
\frac{(r_M-Cr_H/V_H)^2}{V_M-C^2/V_H}.
$$

Thus dropping the second square and the volume row gives the exact **marginal** radial cost. The six radial rows have zero cross-covariances in this file. Conditioning on artificially perfect transverse agreement would use the wrong radial errors. The 13-row result retains every covariance entry.

### Where the tension comes from

Predictions below are one near-optimal full-data witness, rounded to five decimals. All distances are divided by $r_d$. Its volume prediction at 0.295 is 8.26663 against 7.94168.

| $z$ | Radial observed | Radial witness | Transverse observed | Transverse witness |
| ---: | ---: | ---: | ---: | ---: |
| 0.510 | 21.86295 | 21.41325 | 13.58758 | 13.68506 |
| 0.706 | 19.45535 | 18.76366 | 17.35069 | 17.60343 |
| 0.934 | 17.64149 | 16.42105 | 21.57564 | 21.59093 |
| 1.321 | 14.17602 | 13.56922 | 27.60086 | 27.33268 |
| 1.484 | 12.81700 | 12.64863 | 30.51190 | 29.45495 |
| 2.330 | 8.63155 | 9.36751 | 38.98897 | 38.54882 |

**The highest-redshift pair matters.** Removing that entire pair admits a closed two-power witness with $Q<11.498$ on the 11 remaining entries. That witness predicts radial distance 10.16766 at 2.330, against 8.63155. This is a sensitivity check chosen after seeing the data. Independent measurements linking the galaxy redshifts to the high-redshift forest would directly test this source of tension.

## 2. How large a change in expansion is needed?

Use the six radial entries alone. Each column below is a **separate optimization** with $A,B$ free. The intervals enclose the smallest permitted values at that cost budget.

| Radial budget | Extra nonnegative fraction at an outer node | Cubic coefficient $C$ if adding only $Cy^3$ | Cubic fraction at $z=2.330$ if adding only $Cy^3$ |
| ---: | ---: | ---: | ---: |
| 12.60 | 0.10433074–0.10433076 | 0.00023116197–0.00023116198 | 0.66302934–0.66302936 |
| 16.82 | 0.09060258–0.09060260 | 0.00019877872–0.00019877873 | 0.57428090–0.57428092 |
| 22.46 | 0.07453094–0.07453095 | 0.00016194349–0.00016194351 | 0.47170388–0.47170390 |

**Arbitrary nonnegative term.** Allow $F=A+B y^2+E(y)$ with $E\ge0$ at the sampled redshifts. At budget 12.60 this term must provide over **10.433074%** of $F$ at $z=0.510$ or $2.330$. No upper bound on the extra contribution at the intermediate nodes is required for the lower certificate. The upper witness achieves the quoted budget with the fraction capped at all six nodes. This gives a cost in the expansion equation, without identifying a substance.

**Signed departures or a drifting ruler.** If $|E_i|\le gF_i$ at all six nodes, the rescaled affine part $(A+B y^2)/(1+g)$ leaves a nonnegative remainder at most $2gF_i/(1+g)$. Thus $g>0.055036$ is necessary at 12.60. Alternatively, if an affine physical expansion is kept and only the ruler in the radial interpretation is allowed to vary, write $F_i=(A+B y_i^2)r_i^2$ with $r_i$ a relative ruler factor. Rescaling by the smallest $r_i^2$ leaves fraction at most $1-(\min r_i/\max r_i)^2$. Therefore $\max r_i/\min r_i>1.05663$ is necessary in this interpretation. Neither calculation is evidence that the ruler actually varies.

**Pressureless matter.** Under ordinary separate conservation, pressureless density scales as $a^{-3}$. If its nonnegative cubic term is the only departure, it must provide over **66.302934%** of $F$ at 2.330 for the same radial budget. The coefficient and fraction optima occur at different parameter choices. These are radial necessary conditions for any solution obeying that radial budget. They are not fractional abundances inferred from a general joint cosmological fit.

A closed full-data witness uses

$$
F=0.00073032+0.00007634y^2+0.00031631y^3,\qquad w=10^{-6}.
$$

It gives $Q\le9.506629$ on all 13 entries. To certify the upper bound, all coefficients are positive and $F(1)>0.001$. Thus $F'/F\le3/y$ and $F''/F\le6/y^2$, giving $|h''|<320$ throughout. The composite trapezoid calculation with 4096 subintervals per distance bounds the integral error by $320z^3/(12\cdot4096^2)$. The script propagates these enclosures through the closed-distance formulas and maximizes each convex covariance block over the corners of the resulting rectangle. This example is kinematic. In particular the quadratic coefficient includes any allowed frame contribution and need not be the curvature term alone.

## 3. Proof of the radial optima

Write $x_i=y_i^2,\ b_i=y_i^3$, with $i=1,\ldots,6$ in increasing redshift. Let $d_i$ now denote the observed radial distances, $v_i$ their variances, and $r_i=1/\sqrt{F_i}$ a trial radial prediction. All the reported costs are below 64. A competitor with smaller cost must have $r_i$ in $[l_i,h_i]=[d_i-8\sqrt{v_i},d_i+8\sqrt{v_i}]$, rounded outward. Work in distance space to avoid treating reciprocal-squared distances as Gaussian observations.

For a positive rational trial value $a_i$ set $t_i=(a_i-d_i)a_i^3/v_i$. The following identity gives a lower bound without any local convexity assumption,

$$
\frac{(r-d_i)^2}{v_i}+\frac{t_i}{r^2}
-\frac{(a_i-d_i)^2}{v_i}-\frac{t_i}{a_i^2}
=\frac{(r-a_i)^2}{v_i}
\left[1+(a_i-d_i)\frac{2r+a_i}{r^2}\right].
$$

For each trial the bracket is certified positive over the whole allowed interval by checking $l_i$ when $`a_i<d_i`$. Choose rational multipliers $q_i$ near $t_i$ so that $q\cdot F\le K$ for every model under test. Summing the identity gives

$$
Q_{\rm rad}\ge -K+\sum_i\left[
\frac{(a_i-d_i)^2}{v_i}+\frac{t_i}{a_i^2}
+\min\left(\frac{q_i-t_i}{l_i^2},\frac{q_i-t_i}{h_i^2}\right)\right].
$$

The four choices of multipliers are as follows. In these formulas $1$ denotes the constant vector.

* **Bare law.** Set $q\cdot1=q\cdot x=0$. Then $K=0$.
* **Nonnegative extra term, fraction cap $f$.** Choose weights $c_i$ equal to $1-f$ for positive $q_i$ and 1 for negative $q_i$. For zero $q_i$ any $c_i\in[1-f,1]$ works. Require $q\cdot(1/c)=q\cdot(x/c)=0$ with componentwise division. At positive entries, $F_i\le(A+B x_i)/c_i$. At negative entries $F_i\ge A+B x_i$. Hence $K=0$. The replay checks that only the two endpoints have positive multipliers.
* **Cubic coefficient cap $`C_*`$.** Keep $q\cdot1=q\cdot x=0$ and check $q\cdot b>0$. Then $`K=C_*q\cdot b`$.
* **Cubic share cap $k<1$ at the final node.** This is $C\le\gamma(A+B x_6)$ with $\gamma=k/[(1-k)b_6]$. Impose orthogonality to $1+\gamma b$ and $x+\gamma x_6 b$ and check $q\cdot b>0$. This gives $K=0$.

For example the bare radial witness is $A=-0.000846571227886321,\ B=0.001180044744094497$. In all cases NumPy proposes the affine parameters. For the free extra term, clamp $(A+B x_i)d_i^2$ to $[1-f,1]$ to obtain $c_i$, then use $F_i=(A+B x_i)/c_i$. For the two cubic tests set the coefficient or share at its cap. The resulting witnesses are positive from today through all measurements. The code takes rational square-root enclosures, starts with the proposed tangent multipliers and solves two linear equations exactly for the endpoint multipliers. Global validity follows from the inequalities above. A poor numerical proposal cannot pass unless the inequalities still prove the claimed bound. At the lower end of each reported parameter bracket the lower bound exceeds the budget. At the upper end the explicit witness lies below it.

## 4. Global certificate for all 13 correlated distances

### Reduction to a bounded shape domain

The following proof includes the closed-space sine and the volume measurement. To challenge the reported lower bound, a competitor needs $Q<140$. Every individual residual is then less than 12 marginal errors by the covariance Cauchy–Schwarz inequality. In particular the radial distance at 0.510 must exceed that at 2.330. This forces $B>0$. Set

$$
X=B^{-1/2},\quad u=\sqrt{(A+B)/B},\quad t=X\sqrt w,\quad
\phi_y(u)=\sqrt{y^2-1+u^2},\quad
L_y(u)=\log\frac{y+\phi_y(u)}{1+u}.
$$

The predicted vector is $Xv(u,t)$, with radial, transverse and volume shape entries respectively

$$
R_y=\phi_y^{-1},\qquad
T_y=L_y\mathrm{sinc}(tL_y),\qquad
V_y=(zR_yT_y^2)^{1/3},\qquad
\mathrm{sinc}(x)=\sin(x)/x .
$$

The logarithm follows by integrating $R_y$ from 1 to $y$. Variables $X,u,t$ can range independently in this relaxation. The radial ratio at the two outer nodes has square $(y_6^2-1+u^2)/(y_1^2-1+u^2)$, decreasing in $u^2$. Even the lowest allowed ratio exceeds its value at $u=2$. The final allowed radial upper bound then gives $X<37$. The transverse prediction there is bounded in modulus by $X/t$ when $t>0$. Its allowed lower bound implies $t<6/5$. Thus every relevant solution lies inside

```math
0\le u\le2,\qquad 0\le s=t^2\le36/25,\qquad 0<X\le37.
```

The replay checks those reductions rationally, including the possibility of taking the absolute transverse distance. Since $L_y<2$ throughout this box, $tL_y<2.4$ and no wrapped sine branch can help.

### A single separating linear functional

Let $a$ be the length-13 vector of rational decimals printed in the source of [check.py](check.py). It approximates $\Sigma^{-1}(D-Xv)$ near the numerical optimum. Its validity requires only the checks below. Completing the square gives

$$
Q\ge2a^\top D-a^\top\Sigma a-2X a^\top v(u,t).
$$

The key uniform inequality is $a^\top v<5\cdot10^{-7}$. The certificate uses a quadratic upper envelope in $s$ and interval bisection in $u$. This avoids relying on any numerical optimizer to find every possible branch.

For a transverse entry, set $x=tL_y$. On $[0,2.4]$ the alternating sine series bounds $\mathrm{sinc}(x)$ above by $1-x^2/6+x^4/120$ and below by that polynomial minus $x^6/5040$. Use the upper polynomial for positive weights and the lower one for negative weights. For the volume measurement at $z=0.295$, $L_y<0.8$, so $x<1$. Its weight is negative. Use $\mathrm{sinc}(x)^{2/3}\ge 1-x^2/9$, verified by squaring $1-x^2/6+x^4/126$ and comparing with $(1-x^2/9)^3$. The radial entries are exact functions of $u$.

On each $s$ interval $[0,1/10]$ and $[1/10,36/25]$, denote the right endpoint by $S$. The only cubic terms in $s$ have nonnegative coefficients from the negative transverse weights, so replace $s^3$ by $S s^2$. The resulting upper envelope $G(u,s)$ is quadratic in $s$. At fixed $u$ its maximum on the interval is bounded by checking endpoints and, when applicable, the interior vertex. The code rounds each coefficient upward first, which is safe for $s\ge0$.

### Why the interval check covers the continuum

For either polynomial envelope one has $|\partial_u^2 G|<7500$. Here are sufficient derivative bounds, with primes indicating $u$ derivatives.

* $\phi_y>0.8$, so $|R_y''|<4$. Direct differentiation of the logarithm gives $|L_y'|\le1,\ |L_y''|\le2$ using $0\le\phi_y'\le1$, $\phi_y''\le1/0.8$ and $y+\phi_y>2$.
* $L_y\le2$ gives $|(L_y^j)''|\le j(j+3)2^{j-2}$. Substitution for $j=1,3,5,7$ bounds the second derivative of each transverse envelope by 18.
* At the volume node $`0.13<L_y<0.8`$, with the lower bound following from $L_y\ge z/\phi_y$. Put $V_0=(zR_yL_y^2)^{1/3}<1$. From logarithmic differentiation, $|R_y'/R_y|\le1.25$ and $|R_y''/R_y|\le3.125$ imply $|V_0'|<6$ and $|V_0''|<90$ with the preceding bounds on $L_y$. The factor $1-sL_y^2/9$ is in $[0,1]$ with derivative below 0.32 and second derivative below 0.96 in modulus. The product therefore has second derivative below 95.
* The code checks that the sum of these bounds times the absolute weights is below 7500.

On any interval of $u$ of length $h$, linear interpolation of a twice differentiable function with that curvature bound has error at most $7500h^2/8$. Apply it for each **fixed** $s$ before taking the maximum. Thus the larger endpoint upper bound plus $7500h^2/8$ controls the entire rectangle, even where the maximizing $s$ changes discontinuously. The replay starts from $[0,2]$ and bisects only when necessary. **407 terminal intervals**, maximum depth 17, suffice.

Square and cube roots are enclosed using integer arithmetic. Logarithms have arguments $1\le X_{\log}\le7$ and are evaluated as $2\mathrm{atanh}((X_{\log}-1)/(X_{\log}+1))$. The first 88 odd terms are rounded outward at scale $10^{18}$. The omitted positive tail is at most $2(3/4)^{177}/[177(1-(3/4)^2)]<10^{-18}$. These checks make the lower certificate a calculation over rational numbers.

For the matching upper bound take $(u,t,X)=(0.89701860068,0.118568362,30.91781822444)$. For the 11-entry sensitivity check use $(1.06924209,0.21019646,34.07635201)$. The script encloses both witnesses with the same elementary roots, logarithm and alternating sine series. Maximizing each covariance block over the corners gives certified upper bounds.

## 5. Interpretation and replay

For orientation, under a hypothetical unbiased Gaussian vector with the supplied covariance, the squared distance of the **true** predicted vector has a chi-squared distribution with dimension 6 or 13. The budgets use the full dimension without a parameter-count correction. If any model member were true, the minimized distance would be no larger than the distance at that true member. This is a conservative confidence-region intersection diagnostic under that sampling model.

For six entries and $x=Q/2$ the tail is $e^{-x}(1+x+x^2/2)$, below 5%, 1% and 0.1% at the three radial budgets. For 13 entries the half-integer gamma recurrence and $\mathrm{erfc}(\sqrt x)\le e^{-x}/\sqrt{\pi x}$ give an upper bound

$$
\frac{e^{-x}}{\sqrt{\pi x}}
\left[1+\sum_{j=0}^5\frac{(2x)^{j+1}}{(2j+1)!!}\right].
$$

It is below 5% at $Q=22.38$. Even multiplying every standard error by 2.5 while retaining the correlation matrix would leave the full lower bound above this budget. Other changes to the data model need their own analysis. These comparisons do not assign a survey significance to a retrospectively selected theory. The many displayed digits certify optimization against these two finite files. They do not represent the physical precision of the distance measurements.

Run `python -B check.py` with Python and NumPy. It reads only the two local files, verifies their hashes and covariance structure, produces the optimized radial and full bounds, checks the dust example, and certifies the parameter brackets. [Recorded replay](results.txt). This folder contains analytical proofs and arithmetic checks. It makes no claim of Lean verification.

**What the result changes.** If a proposed explanation of the clock or its cone forces only the two powers above throughout this epoch, a conventional shared-ruler interpretation is already in conflict with the observed distance pattern. Adjusting the absolute ruler cannot fix it. An additional component with a different dependence on expansion, a change of dynamical regime or a different observational mapping needs an independent physical justification. The positive cubic example identifies a concrete direction to test next.
