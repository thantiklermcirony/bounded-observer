[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Matter/Jets.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can the same colour size account for two jet measurements?

[Electric reader](Electric.md) · [Earlier collider comparison](../Matter/Evidence.md) · [Offline calculation](../../collection/Inside-Matter/jets.py) · [Numerical checks](../../collection/Inside-Matter/jets.txt)

The [earlier comparison](../Matter/Evidence.md) put discrete candidate groups against OPAL. Here we first leave the number of colours free. We ask whether two measured colour factors even lie near the **same one-parameter curve**. We then repeat the test with ALEPH, an independent detector, retaining each experiment's correlations.

Both summaries are compatible with the three-colour values $p=1/9$ and gap ratio $2/3$. Both also admit $p=1/16$ at the wider profile threshold below. The data used here do not uniquely select three. Neither experiment measured the position reader. The connection is a shared representation of the colour group.

## From the reader to jets

Let $p$ be the singlet weight of the moving conjugate pair in [the electric experiment](Electric.md). It is also the squared contrast of the two equal-charge weights. In the [single-source calculation](../../collection/Inside-Matter/reader.py), the corresponding $p$ is the probability that the bit reads yes **conditional on arrival** under the ideal transport assumptions. The [defect rows](../../collection/Inside-Matter/reader.txt) show why that qualification matters. Write $R$ for the splitting of the equal-charge electric slopes divided by the adjoint-to-singlet gap. With the stipulated preparations and common electric scale,

$$
p=w_0=(w_+-w_-)^2=1/n^2,\qquad
R=\frac{g_+-g_-}{g_a-g_0}=\frac{2\alpha}{n\alpha}=\frac2n .
$$

Take the same defining $SU(n)$ representation or its dual for the quarks. For the colour factor alone $C_A=n$, $C_F=(n^2-1)/(2n)$ and $T_F=1/2$ per flavour. The jet parameters $x=C_A/C_F$ and $y=T_F/C_F$ obey

$$
x=\frac{2}{1-p},\qquad y=\frac{\sqrt p}{1-p},\qquad
\boxed{p=1-\frac{2}{x}=\left(\frac{2y}{x}\right)^2,\quad R=\frac{4y}{x}} .
$$

Thus the measurable constraint is $H=x^2-2x-4y^2=0$ with $`2<x\le 8/3`$ and $y>0$. For an actual group $1/\sqrt p$ must additionally be an integer. The common electric scale and the central charge cost cancel. This comparison needs no identification of collider energies with energies per lattice link.

## Two independent samples, shared theory

Use the simultaneous fits of the four-jet rate and angular distributions with the coupling parameter $\eta$ free. The $x,y$ covariance block retains that freedom. In a Gaussian likelihood, minimizing over unrestricted $\eta$ gives the inverse of this block as the quadratic weight. Fixing $\eta$ at its central value would instead use a conditional covariance.

| Input | $(x,y)$ | Statistical $(\sigma_x,\sigma_y,\rho)$ | Systematic $(\sigma_x,\sigma_y,\rho)$ |
|---|---|---|---|
| [OPAL table 2](https://arxiv.org/pdf/hep-ex/0101044#page=12) and [table 7](https://arxiv.org/pdf/hep-ex/0101044#page=17) | (2.25, 0.37) | (0.08, 0.04, 0.90) | (0.136, 0.060, 0.38) |
| [ALEPH, Heister et al.](https://doi.org/10.1140/epjc/s2002-01114-2), [section 6.5](https://www.research-collection.ethz.ch/server/api/core/bitstreams/86b732eb-e1ad-4514-97f1-1beae85fbbdd/content#page=17) | (2.17, 0.37) | (0.06, 0.02, 0.84) | (0.09, 0.07, −0.33) |

Add statistical and systematic covariances within each fit, with off-diagonal entry $\rho\sigma_x\sigma_y$ in each component. The total correlations are **+0.526** for OPAL and **−0.136** for ALEPH. We retain the five-active-flavour convention and the collaborations' perturbative, detector and hadronization calibrations. Theory and simulation uncertainties can be shared across experiments. No cross-experiment covariance is assumed and no scores are pooled.

| Direct transforms of reported centres | $1-2/x$ | $(2y/x)^2$ | $R$ | $H$ |
|---|---:|---:|---:|---:|
| OPAL | 0.1111 | 0.1082 | 0.658 ± 0.111 | +0.015 ± 0.336 |
| ALEPH | 0.0783 | 0.1163 | 0.682 ± 0.143 | −0.179 ± 0.354 |

The errors use first-order propagation $\sqrt{\nabla f^\top S\nabla f}$ for total covariance $S$. The two estimates of $p$ use overlapping information. We fit in the original variables to preserve that dependence.

## A fit before choosing an integer

For $r=\sqrt p\in[0,1/2]$ let $v(r)=(2,r)/(1-r^2)$ and let $b$ be a reported centre. Use the local quadratic approximation $D^2=(v-b)^\top S^{-1}(v-b)$. The zero endpoint represents a limit. To find the global minimum set $Q=1-r^2$ and $L=Q^2D^2$. Check both endpoints and every interior root of $QL'+4rL=0$. Solve $L=(D^2_{\min}+c)Q^2$ for the band edges at threshold $c$.

| Fit | Best continuous $p$ | $D^2_{\min}$ | $p$ at $\Delta D^2\le 1$ | $p$ at $\Delta D^2\le 3.841459$ | $D^2(3)$ | $D^2(4)$ |
|---|---:|---:|---|---|---:|---:|
| OPAL | 0.1088 | 0.002 | 0.0758–0.1434 | 0.0475–0.1769 | 0.007 | 2.054 |
| ALEPH | 0.0971 | 0.257 | 0.0727–0.1219 | 0.0503–0.1454 | 0.576 | 2.303 |

The last columns give absolute distances squared evaluated at $r=1/3,1/4$. Projecting onto the curve gives $R=2\sqrt p$ of 0.660 for OPAL and 0.623 for ALEPH. The direct transforms above use no projection. The bands use conventional one-parameter Gaussian thresholds. They illustrate sensitivity using rounded summaries, without calibrated coverage for group selection. In both rows only three colours fall in the narrower band. Three and four fall in the wider band. Distant extrapolations in [the output](../../collection/Inside-Matter/jets.txt) carry no claimed significance.

## Which assumptions do the work?

**Relative calibration.** Replace the predicted ordinate by $k y(r)$ with $k>0$, keeping the same reported covariance. This artificial stress test isolates the leverage of the second colour factor. It assigns no probability to $k$. Comparing three against four at the same $k$, the first tie as $k$ rises from one occurs at **1.143 for OPAL and 1.121 for ALEPH**. Above those crossings four fits better in this comparison. The crossings are roots of a quadratic difference of the scores.

If $k$ floats freely, its optimum satisfies $k y(r)=b_y+S_{xy}(x(r)-b_x)/S_{xx}$ whenever the right side is positive. Substitution leaves only $(x(r)-b_x)^2/S_{xx}$. Both centres then fit exactly at $p=1-2/b_x$. The continuous consistency test loses all power for these centres. Changing the number of active species in real jets would require recalculating the templates.

**An actual template change.** [ALEPH section 6.6](https://www.research-collection.ethz.ch/server/api/core/bitstreams/86b732eb-e1ad-4514-97f1-1beae85fbbdd/content#page=18) reports two fits of the angular data alone. The pure QCD centre $(2.27,0.38)$ has total correlation −0.15. Adding a massless gluino to the perturbative calculation gives $(2.26,0.15)$ with correlation −0.19. The analysis retains nominal hadronization corrections. Using the quoted errors, the three-colour distance squared changes from **0.035 to 7.205**, while the best continuous $p$ shifts from **0.116 to 0.053**. These are alternative analyses of the same events. The distances quantify consistency within each analysis and cannot supply a likelihood ratio between the templates.

The common curve is a consequence of ordinary $SU(n)$ representation theory. Any account using that representation inherits it. A separate reader measurement of $p$ and $R$ could test the preparation, transport and electric Hamiltonian together with the representation assignment. The jet comparison by itself cannot establish those dynamics, select the global gauge group or explain why an observer exists.
