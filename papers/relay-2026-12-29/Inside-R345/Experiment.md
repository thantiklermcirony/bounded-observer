# A record hidden in two published plots

**Daniel John Murray · Bounded Observer · R345 · Retrospective test, 28 December 2026**

[Explore the readings](index.html) · [Guide](README.md) · [Digitized numbers](marks.csv) · [Reproduce](Checks.md) · [Lean implications](Witness.lean)

Jeronimo G. C. Martinez, Christie S. Chiu, Basil M. Smitham and Andrew A. Houck studied photon motion on a four-site superconducting circuit. Their [paper](https://doi.org/10.1126/sciadv.adj7195) reports how interference and interactions affect motion. We ask a different question of the [public preprint figures](https://arxiv.org/pdf/2303.02170v2#page=4). Can adding a particle at one site change the outcome at another **while the first site retains the bit we put there**?

The answer suggested by the plotted means is yes. A particularly clean comparison occurs near **44.18 ns** in the device with $\pi$ flux. This point was selected after inspecting the traces. It is a candidate for a prospective test.

## 1. Reading an input and its record

Label the left and right sites $L,R$. The other sites are above and below. Always put a particle on the left. The bit to be recorded is whether another particle starts on the right. A successful read leaves both sites reporting the input bit. Treat the plotted first-excitation outcomes as the two binary events. This is an operational convention, especially if higher levels or losses are possible.

| Initial bit | What was prepared | What the plots supply | What is needed |
|---|---|---|---|
| 0 | Left only | Figure 2 gives separate first-excitation populations $l,r$ at left and right. | Both outcomes zero. The probability is at least $1-l-r$ if the marginals describe one common joint experiment. |
| 1 | Left and right | Figure 4 gives the joint left-and-right occupation $y$. | Both outcomes one, with probability $y$. |

The first statement uses the union bound. The reported single-site readings were collected separately. A common pre-readout distribution and compatible readout procedures are substantive requirements. The [methods](https://arxiv.org/pdf/2303.02170v2#page=8) describe different detuning and measurement procedures for single-site and pair readings. Nothing in this reanalysis verifies their equivalence.

## 2. A null hypothesis with no fitted speeds or distances

Suppose both experiments at the same elapsed time use one single-particle unitary $U$, and two occupied sites propagate by its antisymmetric exterior square. This includes the occupation predictions of a real, zero-field XY chain or odd ring with the stipulated preparation, by [the graph argument](Graph.md). It also covers any common passive fermion evolution with the identified input and output modes. Let the restriction to rows and columns $L,R$ be

```math
\begin{pmatrix}a&c\\b&d\end{pmatrix}.
```

Then $l=|a|^2$, $r=|b|^2$, $y=|ad-bc|^2$. The Gram identity gives

$$
|ad-bc|^2+|\overline a c+\overline b d|^2
=(|a|^2+|b|^2)(|c|^2+|d|^2)\le l+r.
$$

Thus **$W=y-l-r\le0$**. In the lossless one-particle sector the success probabilities under the two inputs sum to at most one. Neither a change of basis consistent across sectors nor extra unoccupied passive modes can repair a positive value. A model with different effective propagation in the two sectors is outside this hypothesis. An interacting spin loop is a familiar mechanism for precisely such a difference.

## 3. Numbers and controls

At zero-based sample 19 of the $\pi$ device the marker coordinates give $l\simeq0.04942$, $r\simeq0.02932$ and $y\simeq0.95155$. The implied floor for the first input is **0.92126**. The second reading is **0.95155**. Their signed comparison is **$W\simeq0.87282$**. Under the premises just stated a common passive fit would require an absolute discrepancy exceeding 0.29 in at least one of the three quantities. Indeed errors bounded by $\epsilon$ imply an observed $W\le3\epsilon$. [Nine Lean statements](Witness-log.txt) verify the determinant and numerical implications, using conservative rounding of the plotted centers. They do not certify the apparatus or the digitization.

| Device | Time, ns | $1-l-r$ | $y$ | $W$ |
|---|---:|---:|---:|---:|
| $\pi$ flux | 41.85 | 0.86268 | 0.95732 | +0.82000 |
| $\pi$ flux | 44.18 | 0.92126 | 0.95155 | +0.87282 |
| $\pi$ flux | 46.50 | 0.90531 | 0.74548 | +0.65079 |
| Zero flux | 44.18 | 0.06799 | 0.17935 | −0.75266 |

The zero-flux comparison involves another device. In the complete common window 61 of 141 $\pi$ points and 15 of 141 zero-flux points have positive $W$. The largest zero-flux value is 0.43400 at a different time. Neither device is a path. A positive value alone does not diagnose flux, the cause of the discrepancy or the physical graph. The [full table](experiment.txt) includes neighbors, maxima and all indices where the indicated two-input floor reaches 0.8.

### Evidence boundaries

These are estimates from **corrected plotted means** in a preprint, with the precision of a graph. The authors report 3,000 measurements per point and pointwise intervals. We did not obtain shot records, infer their covariance or treat those intervals as simultaneous coverage. The scan over times and the choice of statistic were retrospective. The large model discrepancy is an arithmetic sensitivity calculation. It is not a confidence level. For example at the initial $\pi$ point the two separate means sum to slightly more than one. This cautions against reading them as exact exclusive probabilities. No clipping or renormalization was used for $W$.

The raw event table could differ because of calibration, sector-dependent pulses, detuning, drift, leakage out of the two-level space, or the true interaction. Agreement with an ordinary interacting description is compatible with the result. We have not established that a physical observer was built, that an outcome remains readable later, that the device implements the [exact square](Square.md), or that the Bounded Observer framework is uniquely favored.

## 4. A prospective check

For a replication, fix both input states, the same evolution and readout on both, a single physical delay near 44.18 ns for the same calibrated device or an independently chosen delay on a new device, and the quantities to be reported **before** taking data. Randomly interleave the inputs. Read both sites together and retain losses, higher states and every outcome. Count success only for the desired joint two-level pattern. Publish conditional joint tables and the independent calibration checks. A path device with the same preparation and readout assumptions supplies a separate null control. Test persistence at additional prespecified delays separately.

For example use 1,000 independent launches per input with a verified absolute systematic error of at most 0.03 per joint success rate. Require both sample rates to reach 0.80. In the null model at least one true rate is at most 0.50. Even at an observed-law mean of 0.53, its one-sided chance to reach 0.80 is at most $\exp(-2\cdot1000\cdot0.27^2)=\exp(-145.8)$ by the bounded Bernoulli tail inequality. Requiring both to pass suffices for that bound without choosing a favorable input afterwards. This is an illustrative design, separate from the published data. Independence and calibration must be demonstrated, and no trial should be dropped because of the outcome.

## 5. Data provenance

The source is [arXiv 2303.02170v2](https://arxiv.org/abs/2303.02170v2), Figures 2a,b and 4a,b, pages 4 and 5. The authors also deposited [figure data at Dryad](https://doi.org/10.5061/dryad.0cfxpnw80). Download required authentication. The CSV here is our own extraction of numeric marker centers from the preprint, without the authors' CSV or images. An independent comparison against the deposit remains outstanding.

[extract.py](extract.py) selects vector circles from the experimental panels by their paths and colors. The center lies 0.5 drawing unit above the marker origin. Population ticks 0 and 1 give the vertical scale. The lower physical time axes give 0 and 300 ns. The first 141 centers in each series lie inside the common panel window. The two figures' independently calibrated positions agree to within 0.002 ns there. We use physical time because the top axes in the two zero-flux panels differ slightly in swap units. This checks alignment on the page, not relative timing in the apparatus. Extra decimal places in [marks.csv](marks.csv) serve reproducibility only. [experiment.py](experiment.py) uses exact decimal operations on those entries.
