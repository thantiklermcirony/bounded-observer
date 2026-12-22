[All studies](../../ORDER.md) · [Original source](../../collection/Measurement/Rings.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Measuring the ruler in the same field

[Guide](README.md) · [Historical comparison](Scale.md) · [Method for charge](Measurement.md) · [Reproduction](Checks.md)

**Question.** A charge counter and a ruler agree only after some choice of units. What if the ruler is wrong? We estimated the decay length of correlations in the same spin model, using a different representation, different seeds and no chemical potential. We also compared two sizes in a ratio that removes the common length unit.

## What the ratio means

Use $M$ sites around a spatial circle and define $`U(M)=M\,a\,m(M)`$, where $m(M)$ is the lowest gap seen by the spin at this circumference. At each coupling, compare $M$ with $2M$ using independent simulations. Both use $T=4M$ imaginary-time steps, with $M$ denoting the **smaller** width.

$$
 R=8\frac{U(M)}{U(2M)}=4\frac{m(M)}{m(2M)}.
$$

The historical issue concerns **$U$**, not $R$. At nominal $m_\infty L=4$, [Hasenbusch and Horgan, Table 8](https://arxiv.org/pdf/hep-lat/9511004#page=19) give 4.132(10) while [Balog and Hegedűs, Table 4](https://arxiv.org/pdf/hep-th/0309009#page=26) give 4.0611160. Inserting the *same* continuum denominator at twice the size gives 4.13119 and 4.06032 as benchmarks for $R$. The first is a constructed comparison. The older paper did not report that ratio. [Recomputation and scale sensitivity](Scale.md)

| Coupling | Widths | First runs | Longer repeats | Combined $R$ | Continuum calculation at nominal sizes |
|---:|---:|---:|---:|---:|---:|
| 2.0 | 32, 64 | 4.0570 ± 0.0065 | — | 4.0570 ± 0.0065 | 4.0567 |
| 2.2 | 56, 112 | 4.0611 ± 0.0058 | 4.0563 ± 0.0052 | 4.0579 ± 0.0040 | 4.0594 |
| 2.4 | 103, 206 | 4.0423 ± 0.0068 | 4.0648 ± 0.0080 | 4.0573 ± 0.0058 | 4.0598 |
| 2.6 | 188, 376 | 4.0578 ± 0.0143 | 4.0658 ± 0.0128 | 4.0631 ± 0.0098 | 4.0607 |

Every combined ratio is closer to the continuum calculation. That favors the smaller benchmark in this test. It does not identify the source of the disagreement. For example, $U(32)=4.1166$ and $U(64)=8.1176$ are both shifted relative to the exactly nominal sizes. The ratio can hide common shifts. Selecting the nominal sizes and separations still uses the [published correlation lengths, Table 6](https://arxiv.org/pdf/hep-lat/9511004#page=18).

## How to get the decay length

We used [Wolff's single-cluster method](https://doi.org/10.1103/PhysRevLett.62.361) with a [cluster estimator](https://inspirehep.net/literature/277770). The spin at each site is a unit vector on $S^3$. Choose a uniformly random unit normal $n$ and project each spin to $p_x=n\cdot s_x$. Grow a cluster from a uniformly chosen site. Join equal-sign neighbors with probability $1-\exp(-2F p_xp_y)$, and exclude opposite signs. Reflect the cluster in the plane perpendicular to $n$.

To see why this measures a correlation, fix the absolute projections and transverse components. The signs now have ferromagnetic Ising weights with coupling $F|p_xp_y|$. Expanding each bond as a constant plus a term requiring equal signs makes the signs independent between connected components. Averaging over them keeps the product of the absolute projections only for connected pairs. Multiply by four to undo the projection average. The chance of choosing a cluster $C$ is $|C|/(MT)$, so the corresponding translation-averaged, spatially summed correlator at lag $d$ has estimator

$$
 \frac{4}{|C|}\sum_t A_C(t) A_C(t+d),\qquad
 A_C(t)=\sum_{x\in C\ \mathrm{at}\ t}|p_x|.
$$

Use periodic time. With a single leading state and its image, solve

$$
 \frac{C(d)}{C(d')}=
 \frac{\cosh[(T/2-d)U/M]}{\cosh[(T/2-d')U/M]}.
$$

Here $M$ in the fit is the actual width of each run. The default lags are the nearest integers to $\xi$ and $2.5\xi$. The early and late checks use $(0.5,2)$ and $(1.5,3)$ times $\xi$. This is an effective mass. Higher states and thermal terms can bias it. The window choice was exploratory after an initial exponential check on some runs.

## How stable are the readings?

Each size has eight independently seeded streams, alternating aligned and random starts, with twelve retained blocks after warm-up. The 48 follow-ups have new seeds, twice the warm-up and 24 blocks. At each width we combine the original and follow-up means in proportion to retained block counts, then take the ratio. Quoted standard errors use variation between streams and first-order independent error propagation. No common bias is included.

* At width 64 all eight late-window estimates are above their default values. The mean difference in $U$ is 0.00989 ± 0.00177.
* The first set at width 112 moves by 0.055 between halves. At width 376 the initial hot and cold groups differ by 0.060. The combined 56/112 ratio still moves from 4.0688 to 4.0470 between halves. These checks limit the precision we can claim.
* The three finest combined early-window ratios are 4.0593, 4.0568 and 4.0609. The late results are 4.0556, 4.0519 and 4.0649. We have no rigorous error for the continuum limit.

[First runs and windows](../../collection/Measurement/size.txt) · [Longer repeats and combinations](../../collection/Measurement/recheck.txt) · [Spin updates](../../collection/Measurement/clusters.py)

## Return to the charge counter

Replace the published $\xi$ by the measured finite-box proxy $2M/U(2M)$. Recompute both the cost in mass units and the candidate levels at the corresponding new circumference. The spin and charge widths sometimes differ by one lattice site. They share the coupling. The measured ruler is at zero tilt, with a longer time extent, and is not a measurement in the charged state itself.

| Charge ring sites | Published $\xi$ | Finite-box proxy | Charge 128 cost | Reference with new ruler | Modified with new ruler |
|---:|---:|---:|---:|---:|---:|
| 63 | 7.89 | 7.884 | 9.336 | 12.901 | 1.470 |
| 112 | 13.95 | 13.993 | 10.845 | 12.885 | 1.470 |
| 206 | 25.70 | 25.543 | 11.848 | 12.810 | 1.470 |
| 377 | 47.07 | 47.116 | 12.504 | 12.888 | 1.470 |

These are central-value checks. At 377 sites the reference discrepancy moves from 0.387 to 0.384. Replacing the calibration has little effect. Refining the lattice has a large effect. The independent ruler makes that distinction visible.
