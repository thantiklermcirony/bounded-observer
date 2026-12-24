# What an extra record predicts on the actual machine

[R99](../README.md) · [Reproduce the numbers](check.py) · [Full output](results.txt) · [R98 forecast](../../R98/Memory/README.md) · [Source counts and attribution](../../R98/Hardware/README.md)

We estimated a qubit model using the **first four delay settings only**, then asked it to predict every circuit at all 35 longer waits. It predicts both recorded bits jointly where there is an intermediate measurement. Across 4,480 circuit settings and 4,587,520 held-out shots, the RMS difference between predicted and observed final-zero frequencies was **1.411 percentage points**. Sampling noise contributes to this number.

The most useful failure was hidden in a rare result. When the intermediate bit was one after an empty preparation and two X pulses followed, the predicted final-zero rate was **14.11 percentage points too high**. Three other misses involve that same preparation and bit. The model is a compressed approximation.

There is another clue even with **no pulses at all after the measurement**. As the waiting time goes up by 40 ns, the observed rate moves up, down, up, down. Pure relaxation cannot explain that pattern under the sampling assumptions below. A change of only 10 ns in a future timing test could separate two candidate mechanisms that agree at every published setting.

## What went into the forecast

The source is [Rudinger et al., QILGST](https://arxiv.org/pdf/2103.03008#page=4) and [their published data](https://doi.org/10.5281/zenodo.5146074), CC BY 4.0. Their team identified the large short-delay error and investigated the decaying Stark shift. We use their [device parameters](https://arxiv.org/pdf/2103.03008#page=9) and the form of [their phase model](https://arxiv.org/pdf/2103.03008#page=12). Our simplified gate model, oscillating readout term, comparison and paired test below are a retrospective reanalysis. We saw the whole data set during model development. This split holds settings out of parameter fitting. It does not reproduce the conditions of a prospectively blinded trial.

All times below are in ns. The 39 waits are $t_j=500+40j$. Training uses $j=0,1,2,3$. The prefixes and suffixes, in order, are empty, X, Y, XX, XXX, YYY. X and Y denote nominal quarter turns. Iz denotes the intermediate measurement. Each circuit setting contains 1,024 shots.

1. **Controls.** Use 39 distinct non-Iz circuits containing at most one drive axis, treating Gi as identity. Fit $1/2+r\cos(m\theta)$ to an $m$-pulse train by minimizing squared residuals divided by predicted binomial variance. This gives visibility $r=0.4683$ and angle $\theta=1.5604$. Keep them fixed and fit a common axial detuning $d=-0.0273$ across all 92 controls. Begin at $+z$, apply rotation vectors $\theta e_k+d e_z$ and read $1/2+r z$. Noncommutation matters for mixed axes. Only data at the four training delays enter these calibrations.
2. **Preparation and the reported bit.** First fit an empirical mixture. Pool intermediate bit frequencies $m_{ib}$ over suffixes for each prefix $i$. Express each probability vector as a convex combination of the empty and XX vectors. After observing bit $b$, update those two weights by Bayes' rule. The intermediate result can be noisy, so the same bit may leave different conditional states. In this calibration step the two endpoints each have a diagonal state per bit.
3. **After Iz.** For a state whose axial component at 500 ns is $z_0$, set $z(t)=1-(1-z_0)\exp[-(t-500)/70200]$. Pulse number $l$, starting at zero, rotates by

```math
\theta e_k+2\alpha_b\,x_l e_z,\qquad x_l=\exp[-(t-500+60l)/242].
```

It also multiplies the Bloch vector by $\exp(-D_b x_l^2)$. This last term models depolarization strongest at high field intensity. The square is an assumption. We also evaluated linear damping in $x_l$ and no damping. We replace the small control detuning with the transient shift in the post-Iz branch. A constant detuning after Iz would be a different model.
4. **Detector.** After $m$ pulses let $a=t-500+60m$. Add the following offset to $1/2+r z_{\rm final}$.
$$
o_b(a)=\exp(-a/484)
     [C_b\cos(\pi a/40)+S_b\sin(\pi a/40)] .
$$
The 484 ns amplitude time uses the square root of a 242 ns intensity decay. The phase and amplitude interpretation is a hypothesis. An acquisition or control artifact could give the same signature. In particular, timing was selected after seeing the alternation.
5. **Fitting order.** Use empty suffixes to estimate the four endpoint axial components and the two cosine amplitudes by conditional binomial likelihood. Then fit the remaining six parameters by the same criterion on nonempty suffixes. Bounds and optimizer initialization are in the code. Each fit is rounded to four decimals. The control fit precedes these steps. The resulting arrays in bit order are $\alpha=(1.1967,0.4183)$, $D=(0.2268,0.0129)$, $C=(-0.0076,-0.0192)$ and $S=(-0.0121,0.0033)$. No scored observation is supplied to the forecast as an input.

### One instrument for all prefixes

Replace the empirical prefix weights with a common physical preparation rule. Use the control rotations to compute the diagonal populations $e_i=((1+z_i)/2,(1-z_i)/2)$ just before Iz. Let $L$ have the two rows $e_{\emptyset},e_{XX}$, let $M$ be the corresponding empirical intermediate-bit probabilities, and let $Z$ be the fitted endpoint components (rows by prefix). Solve

```math
B=L^{-1}M,\qquad R=L^{-1}(M\odot Z),\qquad z^*_{sb}=R_{sb}/B_{sb}.
```

For this fit $B$ is stochastic and every $`|z^*_{sb}|<1`$. On a diagonal basis input $s$ the instrument emits $b$ with probability $B_{sb}$ and prepares the diagonal state of axial component $`z^*_{sb}`$. On a general input the populations $e_i$ mix the two branches. This is a measure-and-prepare channel. Every later calculation acts affinely on those subnormalized states, which is why the code can apply the same inverse to the complete endpoint tables. The training table determines $B$ and $`z^*`$ once.

The detector has an explicit realization. An auxiliary spin with equatorial vector $\exp(-a/484)(\cos(\pi a/40),\sin(\pi a/40),0)$ and a joint effect
$$
E_b=\tfrac12 I + r Z_{\rm Pauli}\otimes I + I\otimes(C_b X+S_b Y)
$$
give the stated offset for a product state. The eigenvalues are in $[0,1]$ because $r+\sqrt{C_b^2+S_b^2}<1/2$. This realization still uses the bit, elapsed time, gate schedule and transient drive as inputs. It does not derive them from one autonomous Hamiltonian.

### How much of this is a linear record?

For the R98 cut comparing Gi and Iz, let each Gi row have coordinates $(1,x_i,y_i,z_i,0,0)$ using its pre-suffix Bloch vector. Give each Iz row $(0,0,0,0,e_{i0},e_{i1})$. The common normalization functional is $(1,0,0,0,1,1)$. Every future test has a four-entry qubit effect for Gi and the two probabilities computed on basis inputs for Iz. This gives **six real linear coordinates including normalization**, across every sampled delay when the chosen delay is part of the test. It even works for joint outcomes if the instrument and its classical output are regarded as part of the test.

At 500 ns the predicted Gi/Iz final-zero table with a normalization column has numerical rank six. The sixth singular value is 0.094664. The upper bound is algebraic. The singular values are floating-point diagnostics. This representation counts predictive coordinates for the selected histories and tests. Counting the degrees of freedom in an autonomous simulator that generates the waiting-time dependence would be a different question. The physical instrument may keep the bit and diagonal state after emitting a result. The two Iz coordinates alone do not represent every postselected trajectory.

## Scores and failures

The first table uses conditional log likelihood of the final result, given the intermediate bit. Its benchmark fits a different constant for each of the 72 prefix, suffix and bit combinations directly in each evaluated window. Positive numbers favour the forecast. Each column has its own benchmark, so the gains need not add.

| Forecast | 660–980 | 1,020–2,020 | 660–2,020 |
|---|---:|---:|---:|
| Static, trained on first four waits | −17,357.58 | −117,416.15 | −129,167.73 |
| R98 twelve anchors | 1,844.03 | −358.62 | 7,091.41 |
| Empirical mixture, refit without oscillation | 1,900.90 | −75.29 | 7,431.61 |
| Empirical mixture, full | 1,937.07 | −77.32 | 7,465.74 |
| **Common instrument** | **1,937.50** | **−76.46** | **7,467.04** |

The oscillating term helps on short waits. It loses slightly at long waits. Omitting relaxation from the empirical mixture worsens the long-delay score to −209.95 nats. Even refitting through 980 ns leaves a deficit of 40.69 nats against the long-delay static benchmark.

The second table uses all four joint outcomes in the 36 Iz circuits and both outcomes for every control. The joint benchmark fits arbitrary static frequencies separately in each circuit on the evaluation block. The RMS column uses only the final-zero marginal and compares with observed frequencies over 660–2,020 ns.

| Common instrument | Joint log gain, nats | Final RMS error |
|---|---:|---:|
| 36 Gi and 36 Iz circuits | 7,306.70 | 1.449 percentage points |
| All 128 circuits | 7,093.61 | 1.411 percentage points |

For the full set at long waits alone the joint gain is **−376.59 nats**. We also tested signed residuals over the complete 35-delay block, one conditional cell at a time. With $n$ shots having the chosen bit in a cell, the nominal simultaneous 99% Hoeffding radius is $\sqrt{\log(144/0.01)/(2n)}$ for the shot-weighted observed minus predicted mean. This assumes independent conditional outcomes and fixed forecasts. Four cells exceed that radius. All four have empty prefix and bit one. The XX suffix has 987 such shots, a residual of −0.14114 and radius 0.06965. This diagnostic omits model-selection uncertainty.

## The timing test

The offset has an exact ambiguity. On this grid $a$ is always a multiple of 20 ns. Adding 50 MHz therefore changes no prediction. In particular the 12.5 and 62.5 MHz candidates agree everywhere in the published circuits. This does not identify either frequency. Even a 10 ns grid still identifies frequencies only up to 100 MHz shifts for this term. A 37.5 MHz term with the sine coefficient negated agrees with 62.5 MHz on that finer grid. With a 670 ns wait and no suffix, that frequency change reverses the offset.

| Prefix and reported bit | Predicted final-zero rate at 12.5 MHz | At 62.5 MHz |
|---|---:|---:|
| Empty, zero | 0.948825 | 0.968434 |
| XX, one | 0.048009 | 0.063835 |

These two predictions coincide for the empirical and common-instrument fits because they use the endpoints. If 10 ns timing offsets are available, interleave 660, 670, 680, 690 and 700 ns in randomized acquisition order and track actual pulse timing. Freeze the two forecasts first. For the empty preparation, 10,000 shots **conditioned on bit zero** would select 12.5 MHz at 9,586 or fewer final zeroes under a midpoint rule. The exact binomial errors are below 0.000003 for either fixed point forecast if its probabilities are correct. This calculation ignores parameter drift, unknown phase and model error. Both models could fail. Varying the reference clock phase and the final detector timing separately would help localize the effect.

[Why monotone relaxation fails, with integer checks and a restricted classical clock bound](Alternation.md)

## Calibration uncertainty

Refitting the same twelve parameters jointly on the same four settings changes the empty-prefix, reported-zero prediction at 670 ns from 0.948825 to **0.941745**. The training score increases and the later conditional gain decreases from 7,465.74 to 7,305.94 nats for the empirical-mixture calibration. The [apparatus description](https://arxiv.org/pdf/2103.03008#page=9) mentions a 13 MHz intermediate frequency. A joint fit at 13 MHz gives 0.939094 and a gain of 7,267.86 nats. This comparison neither identifies the readout electronics as the cause nor estimates a confidence interval. It demonstrates that the small binomial errors alone understate the uncertainty of the physical forecast. Vary phase references independently of the wait.

The [conditional long-delay test](../Rare/README.md) examines the rare branch failures without requiring these fits.

## Reproduction

Run **python -B check.py** with NumPy and SciPy from this folder. The calculation verifies the original SHA-256 digest, all shot totals, the R98 reference scores, probability bounds, the held-out comparisons and the integer tests. Parameter fits and reported scores are numerical. The statistical tests rely on assumptions about independent measurements that the aggregate counts cannot verify.

