# A check with real measurements on two nuclei in silicon

[Illustrated guide](When-the-Meter-Returns.pdf) · [Prediction from four controls](Pair.md) · [Reproduce the calculation](Observed.py) · [Experiment](https://doi.org/10.1038/s41586-021-04292-7) · [Experimental counts](https://doi.org/10.6084/m9.figshare.14898978.v1) · [Transcript](Observed.txt) · [16 more baseline circuits](ParityRead.md)

**The four controls and both joint readouts exist in a published experiment.** Two phosphorus nuclei in silicon shared an electron. The experimenters used it to apply a controlled phase to the nuclei. Their archive lets us check whether one nucleus giving a strong phase response to the other's label, in both directions, goes together with strong correlations when both start in superposition.

In the first set of circuits the controls gave contrasts **0.9624 and 0.9187**. Treating the measured frequencies as probabilities, the common-channel inequality predicts joint correlations of at least **0.9248 and 0.8374**. Two different circuits in the same archive gave **0.9795 and 0.9458**. With the phase gate omitted those last numbers fell to **−0.0021 and −0.0207**. A second choice of axes also passed the comparison.

This is a retrospective consistency check under a trusted model. The apparatus used a shared electron and local spin control. No gravitational interaction was isolated, no outgoing field record was collected and no independent Bell settings were chosen in these circuits. The experiment did not measure a third party's ability to guess a label. All four gate-on control point estimates fell below the illustrative 0.98 threshold of [Pair](Pair.md). Sampling uncertainty applies to each estimate.

## 1. Which records enter?

Mądzik and colleagues describe the processor in [Nature 601, 348–353 (2022)](https://doi.org/10.1038/s41586-021-04292-7). The [open manuscript](https://arxiv.org/abs/2106.03082) and [full text with supplement](https://opus.lib.uts.edu.au/bitstream/10453/167335/2/Precision%20tomography%20of%20a%20three-qubit%20donor%20quantum%20processor%20in%20silicon.pdf) explain the electron pulse in Figure 1d, the initial state check in Extended Data Figure 7 and the bit convention in Supplementary Figure S2. Up is zero, down is one. Both down receives the conditional phase.

We use the authors' processed counts for two-qubit gate set tomography in Figure 3. The text file has 1,592 circuit rows. We take 24 with the specific preparation and readout pattern below, comprising 11,628 recorded outcomes. There is no fit to the authors' reconstructed process matrices, no readout correction, and no selection by final outcome. The original experiment saved records after a successful initial two-spin preparation check. Our analysis is conditional on that initial check. It cannot audit every attempted initialization.

Call the first and second bits A and B. Let `Gyi` and `Giy` be the respective quarter turns about $y$. A double $x$ quarter turn prepares label one. Let `Gcz` be the controlled phase. Read circuit strings from left to right in time. For the $y$ family these are all six rows with the gate present.

| Preparation and reading | Circuit | Total | Equal final bits | Wrong fixed label |
| --- | --- | ---: | ---: | ---: |
| A in superposition, B at 0, read A contrast | `GyiGczGyi` | 478 | 7 | 6 |
| A in superposition, B at 1, read A contrast | `GyiGixGixGczGyi` | 479 | 11 | 2 |
| A at 0, B in superposition, read B contrast | `GiyGczGiy` | 496 | 14 | 1 |
| A at 1, B in superposition, read B contrast | `GxiGxiGiyGczGiy` | 471 | 25 | 7 |
| Both in superposition, read A contrast | `GyiGiyGczGyi` | 487 | 5 | — |
| Both in superposition, read B contrast | `GyiGiyGczGiy` | 480 | 13 | — |

For the $x$ family replace `Gyi` and `Giy` by `Gxi` and `Gix` respectively. Keep the label flips unchanged. For each comparison without the phase gate, delete `Gcz`. This uses existing rows with different gate sequences and durations. It does not control every possible source of timing error.

**Why opposite bits count positively.** In each family define the local $X'$ axis by the superposition prepared by one quarter turn. The same quarter turn followed by $Z$ readout measures $-X'$ in the ideal circuit. For the usual positive rotations $X'=X$ in the $y$ family and $X'=-Y$ in the $x$ family. Write $Y'$ for the axis completing a right-handed frame with $Z$. The ideal gate factors as

$$
 {\rm CZ}=e^{i\pi/4} e^{-i\pi(Z_A+Z_B)/4}e^{i\pi Z_A Z_B/4}.
$$

Undoing the two local phase factors mathematically maps the physical $-X'$ readout to $Y'$ on the corrected state. Equivalently the expectation of $Y'$ after that correction equals the expectation of $-X'$ before it. Thus the negative product of the two measured signs is precisely the convention of [Pair, section 1](Pair.md) with fixed local axes. The row estimator is

$$
 \widehat t=1-2\frac{N_{00}+N_{11}}{N}.
$$

Average the first two row estimates equally for $d_A$ and the next two equally for $d_B$. The last two rows directly estimate $C_A,C_B$. A fixed label is checked against its intended input bit, but a wrong bit is still counted using its actual output sign. For example the first row gives $1-14/478=0.97071$. The first two rows together give $d_A=0.96239$. Replacing the reported label by the intended one would change the test.

## 2. Controls versus joint observations

For each side, the equal mixture of the two input labels equals the equal mixture of the two $X'$ eigenstates. If these preparations feed a common channel without an extra record identifying the ensemble, linearity gives $2d_i=C_i+C_i'$ where the other joint expectation $C_i'$ is at most one. Define $F_i=\max(-1,2d_i-1)$. Then $C_i\ge F_i$. This step also needs the actual preparations to realize the stated mixtures and a common reading for that direction.

| Turning axis | Gate | $d_A$ | $d_B$ | $F_A$ | $F_B$ | Joint $C_A$ | Joint $C_B$ |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $y$ | present | 0.9624 | 0.9187 | 0.9248 | 0.8374 | 0.9795 | 0.9458 |
| $x$ | present | 0.9553 | 0.9544 | 0.9106 | 0.9089 | 0.9552 | 0.9374 |
| $y$ | omitted | 0.0340 | −0.0001 | −0.9320 | −1.0000 | −0.0021 | −0.0207 |
| $x$ | omitted | 0.0133 | 0.0061 | −0.9733 | −0.9878 | 0.0000 | 0.1169 |

The controls and joint rows are distinct. We chose the comparisons retrospectively by circuit form. They are not a prospective prediction. At zero contrast the lower bound says very little. The omission rows are useful for checking the sign and presence of the effect. They do not show that all circuit errors are absent.

If the joint readouts are trusted local Pauli axes on a common output state, separable qubits obey $C_A+C_B\le1$. The joint point estimates with the phase gate give sums of 1.9253 and 1.8926. This is a conditional two-axis entanglement witness. The same trusted model gives an **inferred** score $S=\sqrt2(C_A+C_B)$ for the four settings of Pair. The apparatus did not measure those four rotated correlators. In particular the following numbers are not observed Bell violations.

## 3. What can be said about a hidden record?

For an external system E before final readout, Pair gives a bound on guessing the final $Z$ bit of a nucleus even given the other $Z$ bit. If $C_i\ge l_i>0$, then

$$
 p_{{\rm guess},i}\le(1+\sqrt{1-l_i^2})/2.
$$

This uses anticommuting trusted qubit observables on the output and no subsequent information from the target readout. Applying it to joint correlations requires no prediction from the controls. Inferring it from the controls alone requires the common channel and trusted preparations as well. A perfect copy of each final label in an external memory would be inconsistent with the large joint correlations under these assumptions. There is no measurement here of which degrees of freedom kept any partial record.

**Counting uncertainty, conditional on binomial sampling.** The next table assumes independent shots at constant probabilities within each circuit, conditional on its retained total. Invert binomial tails for two-sided Clopper–Pearson intervals, allocating $0.05/(2\cdot24)$ to each tail. A union bound gives at least 95% simultaneous coverage for those 24 parities under that model. Propagate lower endpoints through the equal-weight averages and the monotone lower bounds. The table rounds lower limits down and upper limits up.

| Axis with gate | $S$ floor from controls | $S$ from joint rows | Guessing ceilings A, B from controls | Guessing ceilings A, B from joint rows |
| --- | ---: | ---: | ---: | ---: |
| $y$ | 2.1366 | 2.5697 or higher | 79.1%, 85.9% | 68.0%, 73.5% |
| $x$ | 2.2476 | 2.5026 or higher | 80.3%, 80.5% | 72.1%, 74.5% |

For example the joint $y$ rows give lower endpoints 0.93344 and 0.88366. The $y$ controls alone give 0.81425 and 0.69658 for the corresponding joint lower limits. These are compatible within the one-sided prediction. Agreement does not identify the mechanism. Both ordinary quantum control and the abstract channel calculation anticipate it.

**Why these intervals need caution.** The authors report about 61 hours of acquisition, imperfect local gates including entangling errors, and departures from a fixed Markovian fit across the full archive. See the measurement-overhead discussion and supplementary analysis around the likelihood ratio 8793 versus 3513 in the [full text](https://opus.lib.uts.edu.au/bitstream/10453/167335/2/Precision%20tomography%20of%20a%20three-qubit%20donor%20quantum%20processor%20in%20silicon.pdf). This does not quantify drift specifically in the 24 rows. These processed totals lack the shot ordering required to audit it. The intervals address counting variation only. They do not cover axis errors, history dependence, preparation bias, within-device readout crosstalk or retrospective design choices.

As a sensitivity check, if each true control contrast is lower than its statistical lower limit by at most another $\delta$, the inferred score floor can fall by $`4\sqrt2\,\delta`$. An additional 0.0242 per direction can therefore exhaust the $y$ control margin above two. For $x$ the corresponding number is 0.0438. Neither is a measured bias. A fresh test should interleave randomly chosen preparations, retain time-ordered trials, verify the axes and the initial acceptance rule, and measure the rotated settings separately. A direct test of record formation would also couple an adjustable memory, read it, and measure how the correlations change as that memory becomes more informative.

## 4. Data credit and reproduction

Serwan Asaad and Mateusz Madzik, [Figure 3 – Two-qubit GST, version 1](https://doi.org/10.6084/m9.figshare.14898978.v1), from the [authors' collection](https://doi.org/10.6084/m9.figshare.c.5471706). The [versioned DataCite rights record](https://api.datacite.org/dois/10.6084/m9.figshare.14898978.v1) lists [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [Figshare API](https://api.figshare.com/v2/articles/14898978/versions/1) has a blank licence field. We credit the source and describe our changes here. The script includes a reduction to totals, equal-bit counts and label differences for 24 circuits. The parity calculations, uncertainty analysis, guessing limits and interpretation are ours. No original analysis software or archive is redistributed.

Run `python -B Observed.py` offline with Python 3.9 or later. Run `python -B Observed.py --verify-data` to check the same reduction against the [original ZIP](https://ndownloader.figshare.com/files/28690164). It requests only a 15,432-byte range of the 1.19 GB archive, inflates the text member in memory, validates its digest and column order, and requires exact agreement on every selected row. If range access is unavailable, `--results-file PATH` accepts the original unmodified `#041_2Q_GST_set_20-31-34/results.txt`. Its SHA-256 is `ff8147136445ab1918da73396d0a7e5af0b29429a5a4e5010fe592c7b8ce6315`.
