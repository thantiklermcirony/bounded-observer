# What the first four delays predict

[R98](../README.md) · [Hardware and attribution](../Hardware/README.md) · [Unmodified experimental counts](../Hardware/PD192v1_QILGST_Q3_ZeroDrive_200515-final.txt) · [Offline calculation](check.py) · [All forecasts](results.txt)

**At 660 ns the predicted signed contrast was 0.35317. The measured value was 0.35221.** Across all 35 longer delays the root mean squared error was **0.01658**, compared with **0.04361** from making the contrast itself decay exponentially at the published cavity rate. The difference comes from letting a fading frequency shift affect each subsequent rotation.

The same model makes a substantial mistake. Once the intermediate bit is known, it treats the earlier preparation as irrelevant. The measured conditional final frequencies for two earlier preparations differ by more than **50 percentage points**. Remembering the earlier setting improves prediction.

This is a **retrospective** split of public data. The delays are different experimental settings, not chronological forecasts. We had access to the whole table, the original analysis and the [Hardware](../Hardware/README.md) contrasts. Only the 500, 540, 580 and 620 ns rows enter parameter estimates for our predictions. Model selection and diagnostics were exploratory. The original researchers already identified residual cavity photons as a likely source of history dependence. Our contribution here is a small, reproducible prediction test and a failure analysis on the same data. [Rudinger et al., Fig. 3 and Eq. 3](https://arxiv.org/pdf/2103.03008#page=4)

## 1. Freeze a simple rotation

Use the 36 circuits per delay containing the intermediate measurement Iz. Each has one of six prefixes and one of six suffixes in [Hardware](../Hardware/README.md), with 1,024 trials. Split by recorded intermediate bit $b$. Predict final zero conditional on that bit. For conditional log scores, the group sizes are given and no later outcome counts enter the predictions. For the signed contrast below we also predict the bit proportions.

Rudinger et al. report a 242 ns cavity photon lifetime, 60 ns pulses and a dispersive shift $\chi/(2\pi)=-0.270$ MHz. Their detailed model augments characterized gates with a decaying rotation about $z$. They also explored fits at each delay. Here we approximate the control gates by ideal quarter turns, use the independent lifetime, and fit one phase magnitude per intermediate bit shared across delays. [Device parameters](https://arxiv.org/pdf/2103.03008#page=9) · [Supplement, Eqs. 5–10](https://arxiv.org/pdf/2103.03008#page=12)

At delay $t$ in ns the $`j`$th post-measurement pulse, starting at $j=0$, rotates a Bloch vector by the rotation vector

```math
\mathbf v_{b,j}(t)=\frac{\pi}{2}\mathbf e_k+
2\alpha_b\exp\!\left(-\frac{t-500+60j}{242}\right)\mathbf e_z .
```

Use Rodrigues' formula, starting from $+\mathbf e_z$. Write $R_{b,m}(t)$ for the final $z$ component after $m$ pulses. Each suffix here repeats only one axis, $x$ or $y$, so both give the same prediction at a given length. Reversing all shift signs leaves the final $z$ component invariant by conjugation by a half turn about the drive axis. These observations cannot determine the sign of the shift in this model.

Set

$$
\widehat p_{b,m}(t)=\tfrac12+(a_b-\tfrac12)R_{b,m}(t).
$$

Take $a_b$ from the four training delays with empty suffix, pooling final-zero counts over prefixes and rounding to 0.001. Fit $\alpha_b$ by maximizing conditional binomial likelihood on the other training suffixes on a grid of 0 to 2 radians in 0.001 steps. This gives $(a_0,a_1)=(0.941,0.067)$ and $(\alpha_0,\alpha_1)=(1.235,0.405)$ radians. These are effective parameters. The simplified model ignores pulse shape, imperfect transverse gates, readout offsets and changing qubit relaxation over the delay.

## 2. Predict the original witness

Let $P_t(c)$ denote the final-zero probability of circuit $c$, summing over the intermediate bit. For empty prefix and suffix pair empty and $GxGx$, the signed entry of the Hardware rank test is

```math
w(t)=P_t(Iz)+P_t(Iz\,GxGx)-
\frac16\sum_{f\in F}\left[P_t(f)+P_t(f\,GxGx)\right].
```

The last term is the control. Freeze it at its four-delay mean $1.01228841$. At empty prefix, estimate the intermediate zero frequency over the same training delays and all suffixes, giving $0.97359212$. Mix the two predicted bit-specific results with these proportions for $m=0,2$ and subtract the frozen control. The resulting forecast uses **no** measured control or bit frequency from the evaluated delays.

| Delay, ns | Predicted $w$ | Observed $w$ |
|---:|---:|---:|
| 660 | 0.35317 | 0.35221 |
| 740 | 0.19570 | 0.20329 |
| 780 | 0.14160 | 0.19092 |
| 980 | 0.01902 | 0.02311 |
| 1,100 | −0.00057 | 0.01937 |
| 2,020 | −0.01228 | −0.00667 |

| Root mean squared error | Rotation | Training mean | Always zero | Exponential 242 ns | Fitted exponential |
|---|---:|---:|---:|---:|---:|
| 500–620, training | .03025 | .10269 | .61403 | .02090 | .01760 |
| 660–980 | .02533 | .46072 | .18736 | .06671 | .08993 |
| 1,020–2,020 | .01216 | .60985 | .01511 | .03194 | .04107 |
| **660–2,020** | **.01658** | .57521 | .09590 | .04361 | .05773 |

Both exponential baselines use $A\exp[-(t-500)/\tau]$ with training least-squares amplitude and zero asymptote. The free lifetime minimizes training error over integer ns from 20 to 1,000 and selects 270 ns. These are simple baselines. The published physical model itself uses a shift inside rotations. The rotation forecast uses more training information than the scalar exponential fits.

The first four rows are where the cheaper rank test rejected a fixed qubit model. A stronger determinant test subsequently extended that through 700 ns. Excluding both extra rows from evaluation without changing the fit gives .01688 versus .04341 from 740 ns onward. Predicting one entry $w$ does not by itself predict a determinant rejection.

**Shot uncertainty.** For $M=35$ test delays let $f$ be the frozen rotation prediction, $b$ a baseline and $\widehat D$ the mean squared error of $b$ minus that of $f$. Squared observations cancel. In $w$, repeated control circuits combine to give squared coefficient sum $A=2+16/36=22/9$. Under independent bounded shots and a fixed train/test design, simultaneous one-sided 99% lower bounds on the four true error improvements are

$$
\widehat D-\frac{1}{M}\sqrt{\frac{2A\log(4/0.01)}{1024}\sum_t(f_t-b_t)^2}.
$$

This is [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) applied to the linear differences. The bound against the 242 ns exponential is positive by only 0.000069 in squared units. These calculations describe sampling variability for the specified comparisons. They do not adjust for choosing the witness or the design after seeing the experiment.

## 3. Where the intermediate bit loses information

With **no gates after Iz**, the model predicts a single probability $a_b$ per bit, for any prefix. Pool the 35 withheld delays. Among shots reporting $b=1$, observe

| Earlier prefix | Final zeroes | Shots with $b=1$ | Fraction |
|---|---:|---:|---:|
| Empty | 529 | 921 | .5744 |
| $GxGx$ | 2,201 | 34,577 | .0637 |

This example involves a rare outcome in the first row. A noisy measurement can leave the earlier preparation informative about the actual qubit state after conditioning on the reported bit. The contrast by itself does not establish additional physical dimensions or even distinguish misclassification from residual dynamics.

**Could different mixtures of delays explain it?** Compare at each delay separately. All 35 observed differences have the same sign. Their equal-delay mean is $0.51133$ and their minimum is $0.25070$. With independent conditional shots, a simultaneous 99% radius for the mean over a window of $M$ delays is

$$
\frac1M\sqrt{\frac{\log(2\cdot15\cdot2\cdot780/0.01)}2
\sum_t(1/n_{1,t}+1/n_{2,t})}.
$$

The $n$ values are the two observed bit-specific counts. This uses Hoeffding and both tails over all 15 prefix pairs, both bits and all contiguous windows with nonzero counts in the empty-suffix analysis. The radius here is $0.09477$. Thus the **mean within-delay difference exceeds 41 percentage points** under these assumptions. This bound concerns an average, without asserting significance at every delay individually.

For an all-prefix check on empty suffixes, compare the best 12 prefix-and-bit probabilities with the best two bit-only probabilities, each fixed across the test delays. The log likelihood gain is 2,131.95 nats. For independent conditional Bernoulli outcomes, integrating each of the 12 probabilities against a uniform prior costs at most $\sum_j\log(n_j+1)=113.23$ nats relative to its maximum. Indeed the integrated count likelihood is $1/(n_j+1)$ and the maximum is at most one. The ratio of this mixture likelihood to the bit-only maximum has expectation at most one under any bit-only constant model. Its log exceeds 2,018.7. Even allowing a separate common probability per bit **and delay** in the denominator gives a log bound above 1,900.5. Thus simply adjusting the two phases cannot fix the omitted prefix dependence.

**Exploratory repair.** After inspecting this failure, replace $a_b$ by one anchor for each prefix and bit, estimated and rounded from the same four training rows only. Keep both fitted phases unchanged. This uses twelve anchors and two phases. The later data motivated the change, so an independent experiment is needed to confirm its advantage.

## 4. Score every conditional cell

The test block has 36 circuits × 35 delays × 1,024 shots = **1,290,240 shots**. A demanding benchmark gives each prefix, suffix and bit its own arbitrary probability, constant across the window, fitted to the very data being scored. The table gives the prediction log likelihood **minus** that 72-parameter static maximum, in nats. Each window refits the benchmark. Its rows need not add.

| Window, ns | Two anchors | Twelve anchors |
|---|---:|---:|
| 660–980 | +894.76 | +1,844.03 |
| 1,020–2,020 | −3,721.01 | −358.62 |
| 660–2,020 | +2,779.75 | +7,091.41 |
| 740–2,020 | −1,135.63 | +3,009.49 |

The full-window gain is concentrated in mid-bit zero. For bit one alone the full-window scores are −2,112.04 and −36.47. The simpler rotation beats the 72 constants **trained** on the first four delays by 131,947.48 nats, and the same two-anchor model with zero shift by 9,191.41 nats. Neither of those comparisons validates every cell. The static benchmark still wins on the long-delay block. The timing dependence can have several explanations, including ordinary relaxation or changes in control settings.

**What selection can explain within a stated family.** Condition on the observed intermediate counts. Under independent trials and a fixed conditional probability per circuit and bit across delays, any fixed probability forecast has a likelihood ratio to the best static fit with expectation at most one. The denominator is at least the likelihood of the true static probabilities. This holds even when the intermediate counts vary with delay.

For a finite search over all 780 contiguous windows, subsets of 72 cells, twelve anchors on the 0.001 grid, two phases on the grid above, and two decay times in integer ns from 1 to 1,000, the log family size is at most

$$
\log(780)+72\log 2+12\log(1001)+2\log(2001)+2\log(1000)<168.49 .
$$

By Markov's inequality and a union bound the probability of any gain above $168.49+u$ in that family is at most $e^{-u}$ under that static null. This accounts for the two rotation variants, including use of the later data to choose between them. It does not cover arbitrary alternative analyses, hidden correlations between trials, systematic drift or mistakes in the original data. The scores test delay independence. They do not identify the physical cause or establish the Bounded Observer framework.

## Replay

Run **python -B check.py** with Python 3.9+ and the unchanged sibling data file. The [replay](results.txt) includes every witness prediction, both successful and failed comparisons, and a source hash check. Data are from Kenneth Rudinger and collaborators, [Zenodo v1.0.2](https://doi.org/10.5281/zenodo.5146074), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original authors are credited in [Hardware](../Hardware/README.md). This derivative analysis is ours.
