[All studies](../../ORDER.md) · [Original source](../../collection/Measurement/Measurement.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Measuring the cost of adding charge without a scattering law

**Daniel John Murray’s Bounded Observer research programme · 22 December 2026 · Research draft**

[Guide](README.md) · [Analysis plan](Plan.md) · [Data and verification](Checks.md) · [Two-size test](Rings.md)

## 1. What is independent here?

The [last comparison](../Charge/Selection.md) calculated a minimum energy on a lattice and checked whether a postulated state could clear it. The missing measurement was the energy **of the field itself**, obtained without using the postulated collision laws to generate its states.

We now use two simulation methods. One counts the charge carried by closed paths. The other measures how quickly ordinary spin correlations decay. Neither generates states from a scattering amplitude. Their common input is the isotropic two-dimensional $O(4)$ spin model with periodic boundaries and weight

$$
 \exp\left(F\sum_{x,\nu=1,2}s_x\cdot s_{x+\hat\nu}\right),
 \qquad s\in S^3 .
$$

The couplings and nominal inverse masses in lattice units come from [Hasenbusch and Horgan, Table 6](https://arxiv.org/pdf/hep-lat/9511004#page=18). Those numbers set the initial scale. The [two-size comparison](Rings.md) also constructs a ruler directly from the simulated field. The reference and competing spectra were known in advance. This is a numerical cross-check in a specified model. It is neither an experiment on fundamental particles nor a blind contest.

## 2. What a finite observer counts

Take $M$ sites around the ring and $T$ steps in imaginary time, with spacing $a$. Here $T$ counts steps. In mass units the physical inverse temperature is $T/\xi$, where $\xi=1/(ma)$. Let $Z_q$ be the canonical partition sum in the sector of integer internal angular momentum $q$ rotating the first pair of spin components. For a dimensionless chemical potential $h=a\mu$,

$$
 P_h(q)=\frac{e^{Thq}Z_q}{\sum_j e^{Thj}Z_j},\qquad
 \mathcal F_q=-\frac{1}{aT}\log Z_q.
$$

We measure a centered difference, the mean price of the two successive units that take the system from $Q-1$ to $Q+1$.

$$
 \boxed{\displaystyle
 C_Q=\frac{\mathcal F_{Q+1}-\mathcal F_{Q-1}}{2m}
     =\xi h-\frac{\xi}{2T}\log\frac{P_h(Q+1)}{P_h(Q-1)} .}
$$

The tilt makes large charges frequent. It cancels in the formula for the desired difference. Testing several tilts is important because poor sampling could otherwise make the answer track the chosen tilt. The [formal checks](../../collection/Measurement/Canonical.lean) include the underlying identity for a general sector relative to zero and inequalities for integrating over successive tilts. Subtract the identity at the two charges to obtain the displayed equation.

**This statistic differs from total energy divided by charge.** The earlier table at 128 charges concerned an average over all charges accumulated up to that point. It cannot be compared numerically with the cost of the next unit. At finite $T$ we measure a free-energy difference. As the inverse temperature grows the difference approaches the centered minimum-energy difference at fixed volume. If a proposed scattering state is merely excited, this measurement alone does not test its existence. Comparing its energy with the measurement assumes it is the lowest relevant state and that cutoff, thermal and finite-size corrections are under control.

## 3. Positive weights and sampling

Write the spin as two complex numbers $`(\sqrt{u}\,e^{i\alpha},\sqrt{1-u}\,e^{i\beta})`$. Haar measure makes $u$ uniform on $[0,1]$ and each angle independently uniform. Each unoriented lattice edge carries, for each complex component, two Taylor series, one for each direction. Label an oriented occurrence by a color $c=0,1$. A link with $k$ identical occurrences contributes $(F/2)^k/k!$ and endpoint radial powers. A temporal occurrence of color 0 also carries $e^{\pm h}$.

Integrating angles imposes equality of incoming and outgoing counts separately for each color. If the incoming counts are $n_0,n_1$, the radial integral at the site is

```math
 \int_0^1 u^{n_0}(1-u)^{n_1}\,du=\frac{n_0!\,n_1!}{(n_0+n_1+1)!}.
```

All factors are positive. The signed sum of color-0 temporal steps divided by $T$ is an integer winding, the conserved charge. This is a directed version of the [principal chiral model worldline representation](https://arxiv.org/pdf/1709.04691#page=5). We use the spin-action coupling $F$ above.

### Two updates

The [sampler](../../collection/Measurement/worms.py) chooses a starting site and a color uniformly. Between visits to the starting site, allow an open path and continue the radial weight using **incoming counts**. This defines auxiliary positive weights on the open states. For a step from $x$ to $y$ in this color choose one of four directions and either add an occurrence or remove the reverse occurrence, all eight choices equally likely. Write $w=e^{h\delta}$ where $\delta=+1,-1$ on directed temporal steps of color 0 and zero otherwise. With $n=n_0+n_1$ the ratios of new to old weights are

$$
 R_+=\frac{Fw}{2(k_{xy}+1)}\frac{n_c(y)+1}{n(y)+2},
 \qquad R_-=\frac{2w k_{yx}}{F}\frac{n(x)+1}{n_c(x)}.
$$

Removal requires an existing reverse occurrence. Accept with probability $\min(1,R)$. The reverse step has reciprocal weight ratio. For fixed origin and color, reversing a whole first-return path proves detailed balance on closed configurations. A rejected initial proposal is a return and is counted. Recording only accepted paths or sampling after a fixed amount of processor time could bias this measure.

The second update reduces long persistence of one color. Give the occurrences on each edge identities, and pair incoming and outgoing occurrences of the same color uniformly at each site. The number of pairings cancels the two factorials in the site numerator. Assigning identities on each edge changes the inverse individual factorials into the inverse total factorial for that edge, independent of the assignments. Conditional on the unoriented loops the remaining site and edge factors are unchanged by recoloring or reversing any loop. A loop of signed temporal displacement $d$ has four weights $e^{hd},e^{-hd},1,1$. Resample its color and orientation with those weights. This is a conditional probability update, followed by discarding the identities. The main runs use it every 128 closures. Both kernels preserve the intended distribution. These arguments do not establish that a particular run has equilibrated.

### Controls and actual sampling

* The original open-path update alone retained large starting-state differences in pilot runs. This led to the second update. [The saved plan](Plan.md) excludes all pilot counts.
* [Small-system controls](../../collection/Measurement/controls.py) compare a single spatial site with exact transfer eigenvalues and a $2\times2$ torus with an independent angular expansion. On one site the degree-$`l`$ eigenvalue relative to the vacuum is $I_{l+1}(F)/I_1(F)$. Under a plane rotation its charge-$`q`$ multiplicity is $l+1-|q|$ for $|q|\le l$, from adding the two spin-$`l/2`$ magnetic labels. The numerical sum stops at 69. On the square, opposite links between the same sites combine into a doubled coupling. A temporal pair for color 0 has coupling $2F\cosh(h+i\alpha/2)$ under Fourier tilt $\alpha$. After the angle integrals each color has one circulating integer, with Bessel edge weights. We integrate the radii by quadrature and recover winding probabilities by Fourier inversion. Increasing orders changes the first two moments and selected probabilities by less than $10^{-9}$ in the calculation. Both simulation updates were tested with and without recoloring on these small systems. The largest difference in [the combined control rows](../../collection/Measurement/controls.txt) was 2.32 between-stream standard errors after rounding up.
* Each main row uses six separately seeded chains, alternating empty starts with valid charged and neutral loops. The warm-up and retained counts are explicit in [simulate.py](../../collection/Measurement/simulate.py). Four ordered histograms per run are in [streams.txt](../../collection/Measurement/streams.txt). We convert each run's two counts to a log ratio, average the six costs, and divide the between-run sample standard deviation by $\sqrt6$. This accounts for dependence inside runs only to the extent that replicate dispersion reflects it. Frequencies of consecutive closures are highly correlated.
* [Diagnostics](../../collection/Measurement/analyze.txt) show ranges, split halves, starting conditions and minimum counts. Post-run warning rules mark a side count below 500, missing estimates, or a start or split difference above both 0.03 and four replicate standard errors. These are coarse warnings. For example the two starts at $M=377,Q=16$ differ by 0.029, and the halves at $Q=128$ differ by 0.023. They warrant caution about the last digits. The quoted errors exclude finite-sample log bias, incomplete mixing shared between chains, calibration and model error.

## 4. Results and attempts to break the comparison

For each odd neighbor $N=Q\pm1$, [predict.py](../../collection/Measurement/predict.py) solves the [same consecutive-label equations](../Charge/Selection.md) as before with $\ell=M/\xi$. Take half the difference of the two total energies in units of $m$. The same residual enclosure applies for odd particle count with a zero middle rapidity. [Model predictions](../../collection/Measurement/predict.txt) are computed separately from the sampling. These are continuum asymptotic level formulas, not exact thermal free energies.

The initial comparison uses $M=377$, $T=188$, $F=2.60$, $\xi=47.07$.

| Charge | Simulated cost ± replicate error | Reference | Modified | Reference minus simulation |
|---:|---:|---:|---:|---:|
| 16 | 2.925 ± 0.011 | 2.952 | 1.426 | 0.027 |
| 60 | 7.159 ± 0.007 | 7.275 | 1.466 | 0.116 |
| 128 | 12.491 ± 0.007 | 12.878 | 1.470 | 0.387 |

At 128 the reference misses by **3.00% of its own prediction**, well above the reported sampling error. The modified law misses the rise with charge. Even at charge 16, where both levels had passed the earlier lower bound, the costs now give very different answers. This comparison goes beyond a check of mathematical availability by making a specific ground-state prediction.

### Change the tilt

We made additional runs at a chemical potential 0.125 mass units below and above the main value, with three independent seeds on each side. This changes the raw probability ratio by a predicted factor $\exp[2(T/\xi)\times0.25]\approx7.37$ between settings. Without correcting for the tilt the inferred answers could move substantially.

| $Q$ | Lower setting | Original | Higher setting |
|---:|---:|---:|---:|
| 16 | 2.917 ± 0.019 | 2.925 ± 0.011 | 2.928 ± 0.013 |
| 60 | 7.177 ± 0.009 | 7.159 ± 0.007 | 7.180 ± 0.017 |
| 128 | 12.466 ± 0.008 | 12.491 ± 0.007 | 12.490 ± 0.009 |

The recovered answers vary by less than 0.026 within each row. The drop at charge 128 for the lower setting is about 2.3 combined sampling errors. This is another reason to use the observed spread when judging precision. [Additional streams](../../collection/Measurement/offsets.txt) are reported separately.

### Change spacing and time extent

The nominal circumference varies slightly with the available integer lengths. Inverse temperature in mass units is close to four in the first four rows.

| Sites × time | Inverse mass in sites | $Q=16$ | $Q=60$ | $Q=128$ | Reference at 128 |
|---|---:|---:|---:|---:|---:|
| 63 × 32 | 7.89 | 2.765 | 6.084 | 9.343 | 12.909 |
| 112 × 56 | 13.95 | 2.852 | 6.643 | 10.812 | 12.854 |
| 206 × 104 | 25.70 | 2.932 | 7.003 | 11.921 | 12.870 |
| 377 × 188 | 47.07 | 2.925 | 7.159 | 12.491 | 12.878 |
| 112 × 112 | 13.95 | 2.861 | 6.625 | 10.806 | 12.854 |
| 206 × 208 | 25.70 | 2.910 | 7.008 | 11.930 | 12.870 |

In all 18 comparisons the absolute error of the reference is smaller. These rows share the model, fitting choices and calibrations. They are not 18 independent confirmations. Doubling the extent at the two intermediate spacings moves the central estimates by at most 0.023. At the largest charge the change with lattice spacing is far larger. No zero-temperature extrapolation at 377 sites was performed. The $Q=16$ result is not monotone in spacing.

### Could the difference simply be a new length law?

[The earlier derivation](../Charge/Selection.md) allows an extra phase $\lambda\sinh\theta$, which changes the effective length to $\ell+\lambda\mathcal E$ at zero momentum. We solved the modified energy equations separately at the two neighboring charges, then fit the centered difference. This is an exploratory fit to observed central values.

| Sites | $\lambda$ inferred at 128 | Prediction at 60 with that same value | Measured at 60 |
|---:|---:|---:|---:|
| 63 | 0.002666 | 6.547 | 6.084 |
| 112 | 0.001192 | 6.900 | 6.643 |
| 206 | 0.000469 | 7.120 | 7.003 |
| 377 | 0.000176 | 7.217 | 7.159 |

The fitted coefficient changes by a factor of about 15 across these spacings. At 377 sites the fit at 128 leaves a mismatch of 0.058 at 60. The [full table](../../collection/Measurement/ruler.txt) also applies the finest-grid fit to all coarser grids. A single fixed length shift, on its own, fails to account for the pattern. Effects of the regulator are a plausible explanation. Estimating a true continuum coefficient would require controlling those effects first.

## 5. What this test establishes

The finite lattice itself, sampled without using the collision formula for its updates, distinguishes the two **packages of assumptions** about the lowest states. No claim about a discovery of a new elementary interaction follows. A state-by-state transfer theorem, several finer spacings with their own mass measurements, and controlled low-temperature limits are needed to quantify agreement at the continuum level. The [independent upper bound](Upper.md) places the actual minimum within a finite interval but does not replace those calculations.

[Using a second measurement of the field to set the scale](Rings.md) barely changes the finest-grid discrepancy. Refining the grid changes it substantially. All measurements here are made by an external numerical procedure. [The next test](Inside.md) asks how far an internal comparison could substitute for the external reference.
