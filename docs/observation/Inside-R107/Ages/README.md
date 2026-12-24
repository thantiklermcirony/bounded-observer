[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R107/Ages/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Both bare histories fail a late-time shape test

[R107](../README.md) · [Input rows](../../../../papers/observation-2026-12-24/Inside-R107/Ages/ages.csv) · [Exact arithmetic](../../../../papers/observation-2026-12-24/Inside-R107/Ages/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R107/Ages/results.txt)

The [three-reading comparison](../Reader/README.md) tells two stipulated histories apart. It is equally important to ask whether either one describes observed expansion. We use a deliberately restricted check on all eight rows of [Moresco et al., 2012, Table 4](https://arxiv.org/pdf/1201.3609#page=22). Both bare models miss the late-time shape badly. In this comparison a conventional flat dust-plus-constant model fits substantially better.

## 1. A scale-free shape restriction

Suppose $`V^2=\alpha(\tau-\tau_*)^2+\beta`$ for proper time $\tau$, with $\alpha>0,\beta\ge0$. This covers the expanding stiff-only square ($\beta=0$) and the turning stiff-only form ($\beta>0$). Under the usual redshift and proper clock identifications, let $y=1+z$, $V=V_0 y^{-3}$ and $H=\dot V/(3V)$. Then
$$
H^2=\frac{\alpha}{9V_0^2}y^6\left(1-\frac{\beta}{V_0^2}y^6\right).
$$
Consequently $H^2/y^6$ must be affine with nonpositive slope in $y^6$. This covers all turnover scales that permit expansion at the sampled redshifts. Varying the dimensional normalization is already allowed. For comparison the spatially flat dust plus positive constant model has $H^2$ affine with nonnegative slope and intercept in $y^3$ by conservation of pressureless matter and the ordinary Friedmann equation. All fits use nonnegative $H$ on the observed branch.

## 2. What the numbers measure

Use the two **alternative** stellar population calibrations of the same data, BC03 and MaStro, separately. The [file](../../../../papers/observation-2026-12-24/Inside-R107/Ages/ages.csv) transcribes redshift, central values and reported total errors in km/s/Mpc. For each table let $t$ be the smallest factor such that a model can fit **every** row within $t$ times that row's printed total error. This is a deterministic feasibility problem. It uses no assumption of independent Gaussian errors.

| Expansion family | BC03 minimum factor | MaStro minimum factor |
|---|---:|---:|
| Pure stiff, expanding | 6.380259–6.380260 | 7.470335–7.470336 |
| Allow any turning scale, same matter | 5.173164–5.173165 | 5.172927–5.172928 |
| Dust plus positive constant | 1.212234–1.212235 | 1.136489–1.136490 |

**What forces the discrepancy?** In BC03, to fit rows 1 and 5 a straight line in the transformed variables must fall steeply. To fit rows 5 and 8 it cannot keep falling that fast. In MaStro the corresponding pivot is row 6. This is a shape problem even after releasing both the scale and the slope. The two conventional comparison fits also miss the narrowest one-error boxes.

For a proposed $t$, square $[\max(0,H_i-t e_i),H_i+t e_i]$ and divide by the required power of $y_i$. The resulting intervals $[l_i,u_i]$ must admit $l_i\le a+b x_i\le u_i$. A common intercept exists for fixed slope exactly when the shifted intervals intersect, or equivalently

```math
\frac{l_j-u_i}{x_j-x_i}\le b\le \frac{u_j-l_i}{x_j-x_i}\qquad(i<j).
```

Intersect all slope bounds and the sign constraints. In the dust calculation append the nonnegative intercept condition at $x=0$. In the turning calculation a decreasing fit through a strictly positive lower endpoint already gives positive intercept. The check bisects with rational arithmetic, tests the printed left endpoint for exclusion, and supplies a feasible parameter pair at the right. The active row numbers in the dust transcript include the prepended intercept row.

## 3. Limits

These are estimates of expansion from galaxy populations. They are not measurements of our hypothetical electric apparatus or direct samples of the remote metric. Stellar modelling, ageing and systematics matter. See the later [Moresco et al. covariance discussion](https://arxiv.org/pdf/2003.07362#page=4). The table compares error **multipliers**, not statistical significances. The calibration columns must not be pooled as independent evidence. This is a retrospective check on one published sample, without a claim of model selection over all data.

A universe dominated today by just the assumed stiff source is untenable as an accurate fit to these rows at the quoted errors. The check does not test an early turn in a richer model. To extend the programme, the extra matter or changed clock laws must be specified and checked on the same data. The success of a detector in distinguishing two equations cannot supply empirical evidence for either equation.

## 4. Does a wider class of Einstein sources survive?

Yes. The [finite-record theorem](../Reader/Envelope.md) uses proper-time field means. Here we have expansion rates directly, so its energy-condition premise takes a simpler form. On a flat expanding Einstein branch with $\rho+P\ge0$, $\dot H\le0$ and $\dot z=-(1+z)H<0$. Thus $H(z)$ is nondecreasing. The least error multiplier permitting a nondecreasing sequence for these rows is exactly

```math
t_*=\max_{i<j}\frac{(H_i-H_j)_+}{e_i+e_j}.
```

Necessity follows from each pair of intervals. Sufficiency follows by taking the running maximum of their lower endpoints, which stays positive here and cannot exceed a later upper endpoint by the pair test. The [check](../../../../papers/observation-2026-12-24/Inside-R107/Ages/results.txt) includes the rational witnesses.

* BC03 needs **4/7**, set by rows 4 and 5.
* MaStro needs **11/13**, set by rows 4 and 6.

Both are strictly below one. With the remaining slack, perturb and smooth into a strictly positive increasing $H(z)$ through the boxes. Solving $d\tau/dz=-1/[(1+z)H]$ gives $\dot H<0$ for strictly positive slopes. The scalar reconstruction in Envelope then gives a smooth compatible Einstein source on the observed interval. This more flexible class is a feasibility comparison, with many more degrees of freedom. It is not evidence favouring a fitted scalar over a predictive cosmology. The result localizes the conflict to the restricted laws and source assumptions.
