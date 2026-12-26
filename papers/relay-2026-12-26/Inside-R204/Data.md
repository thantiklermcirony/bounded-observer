# An experimental detector setting that every pairwise score missed

**Daniel John Murray · The Bounded Observer · R204 · 26 December 2026**

[Guide](README.md) · [Probability columns](Precision.md) · [Calculation](data.py) · [Results](data.txt)

Take four preparations of a superconducting qubit and three binary detector settings from published data. Withhold the first detector setting. In two runs **all six best equal-prior pair discrimination scores stay exactly the same in the recorded frequencies**. Yet when the task is to tell two mixtures apart, the best recorded success rate in the second run falls from **67.01% to 51.54%**.

This is a reanalysis of existing observations. The restriction of the available detector settings and the mixture test are our choices. The original experiment studied decoherence and contextuality. No new hardware experiment was performed.

The [fixed comparison](Plan.md) was then applied to the other eight no-wait files. The same finding holds in **48 out of 48** pairwise comparisons on recorded frequencies. The cost for the mixture task averages **15.78 percentage points** when each menu is optimized separately in each file. See §4 and the [interactive display](index.html).

## 1 · What was compared

We used the no-wait tables in the data release by Aloy, Fadel, Galley, Jones and Müller. See [the published experiment](https://doi.org/10.1038/s41467-026-69030-x), [the apparatus and frequency convention on page 2](https://arxiv.org/pdf/2411.13421#page=2) and [the archived data release](https://doi.org/10.5281/zenodo.17979407).

In the authors' repository at the v1.0 commit use [run 1](https://github.com/Albert-Aloy/NonclassicalityTests/blob/c77c91db0f1814416136d39b4157416a20c1060e/Data/zzzGPTrun1.csv) and [run 2](https://github.com/Albert-Aloy/NonclassicalityTests/blob/c77c91db0f1814416136d39b4157416a20c1060e/Data/zzzGPTrun2.csv). Count indices from zero. Use rows $(79,62,26,17)$ and columns $(0,46,48)$, in that order. The two-run replay stores just these 24 frequencies as exact multiples of $1/1999$, matching the CSV values to floating-point precision. The grid denominator is not a claim about how many shots were retained.

We chose the columns in the first run, then for each sign pattern $(-,-,+),(-,+,-),(+,-,-),(+,+,+)$ took the row maximizing that signed sum across those columns. We inspected the effect of withholding settings and kept the first setting as the test. The same indices were then used in run 2. This is an exploratory analysis with a second-run check. There was no preregistration.

The larger menu permits these three binary settings, outcome relabeling, constant guesses and randomization, one setting per fresh system. The smaller menu omits column 0. They are constructed subsets of the device's capabilities. Any such classical processing gives a column in the convex hull of the selected columns, their complements, zero and one. Linear scores attain their optima at the listed choices.

## 2 · An invisible loss for pairs becomes visible for mixtures

For two rows with equal prior probability, maximize the absolute difference of the two frequencies across available columns. With gap $g$, the best success frequency is $(1+g)/2$. In run 2 the six best gaps, in row-pair order $12,13,14,23,24,34$ within our selection, were

$$
 0.508254,\quad 0.386193,\quad 0.492746,\quad
 0.431216,\quad 0.378189,\quad 0.415708 .
$$

Every maximum is reached using one of the last two settings in both runs. Now randomize equally between the first two preparations to encode one label and between the last two to encode the other. For one probability column $f$ the gap becomes $|f_1+f_2-f_3-f_4|/2$.

| Run | Column 0 | Column 46 | Column 48 | Best success with all three | Best success without column 0 |
|---|---:|---:|---:|---:|---:|
| 1 | 0.344422 | 0.004252 | 0.026013 | 67.22% | 51.30% |
| 2 | 0.340170 | 0.030765 | 0.004002 | 67.01% | 51.54% |

These are linear predictions from the observed frequencies under classical randomization, not counts from an additional mixture trial. The normalized contrast $w=(1,1,-1,-1)/4$ has unit one-norm. Its support-function difference lower-bounds the maximum-coordinate Hausdorff distance between the two column sets by **0.154702** in run 2. The pairwise scores conceal a distinction between groups of preparations.

## 3 · What can be certified

Let $F$ be the four by three frequency submatrix. The smallest change in the measured contrasts is quantified by

```math
 r(F)=\min_{\sum w_i=0,\ \|w\|_1=1}\|F^T w\|_\infty .
```

Any entrywise perturbation bounded by $a$ changes $r$ by at most $a$. A positive value implies four affinely independent response rows. With only two settings the value is necessarily zero by dimension. To evaluate it, put $M=[\mathbf1,F]$. If invertible, $1/r$ is the maximum of $`\|M^{-T}(0,s)^T\|_1`$ over the eight three-component sign vectors $s$. This follows by inverting the contrast map and maximizing a convex norm over the unit cube. The exact arithmetic replay gives $r=0.118669$ and $0.116081$ respectively. In a trusted two-dimensional complex Hilbert space affine independence of four normalized preparations implies that their linear span tests all Hermitian matrices. These data alone give a lower bound on operational dimension, with no upper bound.

**Sampling sensitivity.** The paper describes 2,000 repetitions per setting. The accompanying analysis notebook sets 1,999 shots. The selected frequencies in the first two files lie on a 1,999 grid. Section 4 checks every file. If the second run is independent of the selection and its 12 cells are stable means of at least 1,999 independent binary trials each, the simultaneous 95% bound in [Precision §5](Precision.md) gives $a=0.039297$. Under those conditions the full-menu affine margin exceeds 0.07678 and the support-function gap exceeds 0.07610 after allowing $2a$ for the latter. This is conditional error analysis. It cannot certify exact equality of the underlying pairwise scores. Drift, correlated shots or readout corrections require a separate model.

The experiment supports the practical value of testing mixed labels. It does not establish equality of full observable algebras, spacetime symmetry, or a distinctive prediction of the Bounded Observer programme.


## 4 · The eight further runs

The [written plan](Plan.md) fixed the indices, menus and two scoring rules after examining runs 1 and 2. We then checked the remaining eight files and kept every result. The files were already public. This is a retrospective test, with no claim of blinding, statistical independence of files, or external preregistration.

**Source check.** The [authors' analysis notebook](https://github.com/Albert-Aloy/NonclassicalityTests/blob/c77c91db0f1814416136d39b4157416a20c1060e/NonclassicalityTests.ipynb) loads the frequency CSVs without transposition, takes axis 0 for preparations and axis 1 for effects, and vertically stacks preparations at different waiting times in Step 3. We follow the numerical analysis. The labels in one image plotting cell put preparations on the horizontal axis, which is inconsistent with that indexing. The numerical contrast is a statement about the listed rows and columns. Its laboratory interpretation uses the computational convention.

For reproducibility, [runs.csv](runs.csv) contains the twelve selected entries per file encoded as numerators with a common grid denominator, together with SHA-256 digests of the ten originals. All 10,000 cells of each file reconstruct to absolute error below $10^{-12}$ on grid 1,999, **except run 6**, whose grid is 1,998. We did not round it to 1,999. A numerical grid is insufficient to establish the retained shot count. We used [the ten no-wait files](https://github.com/Albert-Aloy/NonclassicalityTests/tree/c77c91db0f1814416136d39b4157416a20c1060e/Data) and did not merge the separately indexed waiting-time series. [The replay](runs.py) accepts an optional folder of originals for digest, grid, selected-cell and run-1 row checks.

### Per-run optima

| Run | Pair tasks changed out of six | Mixed score, three settings | Mixed score, two settings | Loss in points |
|---:|---:|---:|---:|---:|
| 3 | 0 | 66.92% | 50.95% | 15.97 |
| 4 | 0 | 67.21% | 51.31% | 15.90 |
| 5 | 0 | 65.76% | 51.45% | 14.31 |
| 6 | 0 | 67.63% | 51.43% | 16.20 |
| 7 | 0 | 67.21% | 50.94% | 16.27 |
| 8 | 0 | 66.46% | 51.34% | 15.12 |
| 9 | 0 | 66.97% | 50.83% | 16.15 |
| 10 | 0 | 67.06% | 50.76% | 16.30 |
| **Mean** | **0** | **66.90%** | **51.13%** | **15.78** |

Differences are calculated before rounding. The largest pairwise loss in each file is zero. These are predictions for randomized mixtures calculated from the published component frequencies. The original experiment did not report running this decision game.

### Freeze the detector choices as well

For each menu and task take the winning column and the outcome orientation from run 1, then read its success on later frequencies without maximizing again. The fixed three-setting recipe for the mixture uses column 0 with inverted sign, the two-setting recipe column 48 with positive sign. On runs 3–10 the averages become **66.90% and 51.02%**, a loss of 15.88 points. Both menus use the same six fixed pair rules, averaging 71.60%. Fixed pair equality is automatic given that choice. The nontrivial check is that even reoptimization of all six tasks in each later file never rewards retaining column 0. [All values including the separate run-2 check](runs.txt) are available.

## 5 · What the sampling model would add

These sensitivity analyses were added after tabulation. The preliminary 95% illustration for run 2 above is separate. None of the confidence statements is an unconditional guarantee about this apparatus.

**Allow dependence between cells.** Conditional on the earlier selection, assume each of the 96 later cells is an average of at least 1,998 independent binary observations within that cell with a stable probability. The simultaneous 95% bound by [Precision §5](Precision.md) and a union bound is 0.045446 per entry. Every mixture success prediction changes by at most that amount as its probabilities vary within the bound. Even allowing two such errors, every later file has a gap above 5.21 percentage points under these assumptions. Some winning pairwise margins are too small for this argument to certify their signs.

**Assume independent shots across cells and files too.** Consider an equal-weight pool of the eight runs, allowing different cell probabilities. The observer must choose one rule for the pooled table. For each pair, compare its retained signed rule fixed in run 1 with both orientations of the removed setting. The smallest of these twelve measured margins is 0.011194 in success probability. Separately compare the fixed column-0 mixture rule against both orientations of both kept settings. The smallest of these four margins is 0.158840. A constant guess cannot beat both signs of a retained rule.

To bound a **minimum** of fixed contrasts from below, let $`j_*`$ be an index of the smallest true mean, fixed by the underlying parameters. The observed minimum is at most the observed contrast at $`j_*`$. A one-sided concentration bound at that single fixed index therefore suffices. This is not a simultaneous confidence interval for every contrast. For a signed pair difference of success rates, four cell weights have absolute value $1/2$ before averaging runs. For a mixture difference eight have absolute value $1/4$. The sums of squared weights at the shot level are thus at most $1/(8\cdot1998)$ and $1/(16\cdot1998)$. The exponential moment argument in Precision gives a one-sided subtraction $\sqrt{\log(40)/(2\cdot8\cdot1998)}$ for the pair minimum and $1/\sqrt2$ times that for the mixture minimum. A union bound gives joint 95% lower margins **0.000452 and 0.151244** to displayed precision.

Under this stronger model, the pooled pair optima would all survive removal while the mixture advantage would exceed 15.12 points. The pair certificate is fragile. The lower margin is under one twentieth of a percentage point. Drift, hidden shared noise, data processing or a different shot accounting could invalidate it. The recorded-frequency comparison does not rely on that sampling model.

## 6 · Interpretation

This analysis concerns an observer with a restricted, explicitly defined choice of measurements. A physically available detector direction can appear dispensable if the observer only benchmarks pairs of individual preparations. Testing which **randomized ensembles** can be distinguished catches the loss. This supports the decision to include mixtures in [the mathematical comparison](Laboratory.md). It does not imply that any two actual laboratories have the exact equivalence required there.
