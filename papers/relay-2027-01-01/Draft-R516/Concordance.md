# What survives when readout levels and row order are erased?

**Post hoc analysis of IBM Kingston.** [Script](concordance.py) · [Results](concordance.txt) · [Source archive](https://doi.org/10.5281/zenodo.24350658)

Retain which readings occurred in the same stored row. Discard the order of the rows and replace each real and imaginary coordinate by its rank within the job. A single rule then identifies **110 of 120** assigned preparation bits in one campaign and **109 of 120** in the other. The rule uses the instrument's recorded axes and no calibration jobs. Its inputs come from circuit A, where those bits were deliberately prepared and measured.

The extension was chosen after inspecting results on these records, including the disjoint-pair comparison. All probabilities below describe fixed statistics under named null models. They make no allowance for the search that led here. The two campaigns used the same device, channels and day. Treat the findings as exploratory. The earlier sparse binary result and the source authors' cross-job conclusions stand.

## The comparison

For each job let $R_{ai}, I_{ai}$ be the real and imaginary parts of complex reading $i$ in row $a$. There are 1,024 rows and three channels, 48, 49 and 50. Compute Kendall's tau-a with a zero contribution for each tied pair,

```math
T_{ij}=\binom{1024}{2}^{-1}\sum_{a<b}
\mathrm{sgn}(R_{ai}-R_{bi})\mathrm{sgn}(I_{aj}-I_{bj}).
```

Predict one for target $j$ if its column score $S_j=\sum_{i\ne j}T_{ij}$ is positive and zero if negative. Count a tied score as half a hit. The competing row score is $\sum_{i\ne j}T_{ji}$. A local comparator uses only $T_{jj}$.

| Hits | Standard | Energy matched |
|---|---:|---:|
| Raw column, all pairs | **110/120** | **109/120** |
| By physical channel | 37, 34, 39 | 35, 35, 39 |
| Column on mixed preparations | 76/84 | 72/78 |
| All three predictions right | 30/40 jobs | 29/40 jobs |
| Raw row, all pairs | 62/120 | 61/120 |
| Raw local, all pairs | 95/120 | 98/120 |
| Raw column, disjoint pairs | 93/120 | 95.5/120 |
| Column, own B axis, disjoint pairs | 92.5/120 | 94.5/120 |
| Column, own B axis, all pairs | 111/120 | 109/120 |
| Column, other campaign's B axis, all pairs | 110/120 | 109/120 |

The six off-diagonal means of $(2b_j-1)T_{ij}$ range from 0.0020 to 0.0426 and from 0.0060 to 0.0393. Small signed associations summed across many rows can give reliable job-level decisions. One channel pairing scored only 19/40 in the first campaign. An individual channel's own two coordinates can already be informative.

**Why all pairs?** Randomly match the rows into disjoint pairs with all matchings equally likely. Each unordered pair appears with probability $1/(n-1)$. The expected average of the $n/2$ contributions given the records is precisely $T_{ij}$. This removes matching variance for the score. Conditional squared error against any fixed target falls by that variance. Accuracy after thresholding has no such guarantee. The 523,776 contributions share rows and cannot be counted as independent trials.

**What is invariant?** All the scores survive a common permutation of rows in a job and any strictly increasing transformation applied separately to each scalar coordinate within that job. These transformations can depend on preparation. Fixed offsets, positive rescaling and nonlinear changes of scale disappear. Relative ordering across jointly recorded coordinates remains. Rotating the complex axes or rearranging channels independently can change the scores. A model that changes only the separate increasing scales of a label-independent joint record cannot account for systematic label dependence of these scores.

## A conditional information statement

Use a finite empirical experiment. Within one campaign pick a job uniformly, pick a channel $K$ independently and uniformly, and let $B$ be its label. Resolve rank ties uniformly within each coordinate, then apply a fresh common uniform row permutation. Write $D$ for the six resulting rank lists. Each list alone is a uniform permutation independent of the labels, by construction. Their joint alignment is preserved.

The observed column predictions survive **every** such tie resolution. For an ordered pair the numerator can change by at most the number of tied real pairs plus the number of tied imaginary pairs. Subtracting the sum of those bounds from the absolute column numerator leaves minimum margins of 124 and 2,088. Hence $\widehat B$ is a function of $(D,K)$ with the reported error even in this randomized presentation.

Each channel is balanced. Given the prediction and its binary error flag one can recover the label. With $e_k$ the channel error fraction and $h_2$ binary entropy, conditioning and the data processing inequality give

$$
I(B;D\mid K)\ \ge\ I(B;\widehat B\mid K)
\ \ge\ 1-\tfrac13\sum_k h_2(e_k).
$$

| Empirical information, bits | Standard | Energy matched |
|---|---:|---:|
| Lower bound from per-channel errors | 0.6124 | 0.5814 |
| Direct information in the prediction given channel | 0.6437 | 0.5909 |
| Lower bound for the whole triple | 1.7633 | 1.6276 |

The last bound is $H(\mathbf B)-\sum_k h_2(e_k)$ by subadditivity of error entropy. It uses the observed distribution of triples. No independence between channels is needed. By the chain rule the information lower bound for the joint ranks also holds for the additional lists given any single list in this presentation. This says nothing about the sufficiency of individual *complex* channels, each of which contains two lists. The bounds apply to the specified archive distribution. They are neither capacity estimates nor lower confidence limits for a future device.

## How much of the result could come from a common preparation count?

The source scripts generate each channel by a separate shuffle of 20 ones and 20 zeros. The replay regenerates both tables from the recorded seeds. The first reference distribution treats all three balanced subsets as independent and uniform, conditional on the predictions. A second fixes every job's number of ones as well. The latter permits responses driven by how many channels were prepared as one. It asks whether the identity of those channels still matters. A third also conditions on channel totals within each successive block of ten job indices.

For signed predictions $d_{aj}$ and job labels $b_{aj}$ use $\sum_{a,j} d_{aj}(2b_{aj}-1)$, omitting constant homogeneous jobs when weights are fixed. Count the two-sided tail at least as far from the conditional mean as observed. Dynamic programming adds one job at a time, tracking the score and counts in the first two columns when row weights determine the third. Each assignment contributes once.

| Conditional two-sided tail | Standard | Energy matched |
|---|---:|---:|
| Column, balanced labels | $4.45\times10^{-22}$ | $1.32\times10^{-20}$ |
| Row, balanced labels | 0.856 | 1 |
| Column, fixed weight and channel totals | 43 / 663,835,030,335 | 14 / 79,326,566,595 |
| Column, fixed weight and ten-job blocks | 3 / 346,367,340 | 3 / 92,390,760 |
| Row, fixed weight and channel totals | 0.000238 | 0.0000132 |

The row rival is **negatively** associated once weight is fixed. If one coordinate follows its own bit, mixed preparations can make the sum over other bits point the other way. The rival cannot be dismissed as pure noise. In a separate diagnostic supplied with the weight, choosing the largest column score for the single one or smallest for the single zero located the minority channel in 26/28 and 24/26 jobs.

The transcript also fixes the frequencies of all eight label patterns, conditions each target separately on the two other labels, and checks the prior disjoint scores, channel alternatives, unthresholded contrasts and calibration transfers. In particular, the fixed-weight contrast of disjoint column predictions against a one-pair shift gave 0.000373 and **0.216**. The shift comparison does not recur in both. Initial checks used tie-normalized Kendall tau-b. The replay uses integer tau-a throughout and recovers the same raw column totals. Exploratory split and conditioning choices provide sensitivity checks only. Deterministic pseudorandom shuffles alone do not guarantee any conditional exchangeability assumption.

## An independent row permutation control

Condition on labels and on the unordered complex readings of each channel in each job. Consider a null in which the three whole channels are independently and uniformly permuted across rows, independently between jobs. This preserves each channel's complete real-imaginary relationship, including any dependence of that relationship on preparation.

Break imaginary ties uniformly for this argument. Given the two donor channels, the target's imaginary ranks are uniform. Reversing their order negates the column score. With a fair coin for score ties each target therefore succeeds with probability one half. Count only successes guaranteed under every tie resolution in the observed statistic. These are bounded by the randomized successes in every realization. All reported raw column successes qualify.

Each target's randomized success count $Y_j$ has law $Z\sim\mathrm{Binomial}(40,1/2)$. Counts across targets can be dependent. For $`3t<h`$, convexity of the positive part gives

```math
\Pr\left(\sum_j Y_j\ge h\right)
\le \frac{\mathbb E[(\sum_j Y_j/3-t)_+]}{h/3-t}
\le \frac{\mathbb E[(Z-t)_+]}{h/3-t}.
```

At $t=36$ this gives one-sided upper bounds **$1.58\times10^{-8}$** and **$3.16\times10^{-8}$**. These are analytic bounds. Common drift, serial dependence or a shared electronics signal could violate independent row permutation symmetry.

## Interpretation and replay

A simple classical mechanism suffices in principle. For independent rows let a centered common fluctuation $U$ enter $R_i$ with positive coefficient $\alpha_i$ and $I_j$ with coefficient $(2b_j-1)\beta_j$ for $\beta_j>0$, with independent centered Gaussian noise in each coordinate and Gaussian $U$. Arbitrary constant levels can be added. Conditional on the difference of two $U$ values, the two expected difference signs have equal orientation for bit one and opposite orientations for bit zero. Their expected product has exactly the column rule's sign. This example establishes possibility, without identifying the device mechanism.

A useful next test would freeze the raw rule before new, interleaved preparations on other days and devices. Vary physical channels and readout groups, log row alignment and timing, and compare simultaneous with separated acquisition. A signal that follows shared electronics would be informative about the meter. This experiment concerns ordinary within-circuit preparation readout. It does not demonstrate persistence across reset, a quantum origin for the dependence, or a universal physical law.

Use the original Máté Róbert *Quantum Space Memory* Zenodo ZIP with Python 3.11 and NumPy 2.3.3. The script validates the archive hash, distinct A job identifiers, assignment generation, selected direct pair counts and common row permutation invariance. It reads B calibration records only for the separate axis comparisons. It prints the transcript without writing data.

    python -B concordance.py PATH_TO_RELEASE_ZIP

