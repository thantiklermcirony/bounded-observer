# Five levels, one carrier and one yes-or-no measurement

[Theory](Return.md) · [Try the settings](index.html) · [Exact bounds](roots.txt) · [Decision counts](trial.txt)

**Proposed experiment. No laboratory data.** The apparatus is a coherent simulator of a finite quantum model. The test could reject its state preparation or dynamical model. It could not establish a unique explanation of nature.

## Prepare and measure

Use two five-level stores carrying occupations 0 through 4. Provide a fresh two-bit carrier in 01 per round. Prepare the two stores in

$$
 |\Omega_4\rangle=\frac{1}{2\sqrt3}
 (|0,4\rangle+\sqrt3|1,3\rangle+2|2,2\rangle+
   \sqrt3|3,1\rangle+|4,0\rangle).
$$

Apply the identical sector reflection in [Return](Return.md) first to store A with the carrier, then to B with the same carrier. Measure whether the output is exactly 01. Both the one-unit total and the orientation matter. Do not reset either store within a trial. A passing trial has only blanks in 50 rounds. Stop a failed trial at the first deviation or preserve all outputs. Start a new trial with fresh preparation. Count loss or a missing outcome as failure in a started trial.

[echo.py](echo.py) supplies every matrix entry, with flat index four times the level plus the binary letter as an integer. At width four $4\lambda_4=2+\sqrt3$. The ideal interaction is a reflection on each occupied sector and conserves total charge. A simulation of this matrix is different from hardware calibration. The preparation must be independent of the carrier supply and the measurement electronics. A single gate setting at both locations and a reversible phase convention must be checked.

## Predictions with no fit parameters after calibration

| Preparation or change | One round passes | 50 rounds all pass |
|---|---:|---:|
| Matched pure pair | 1 | 1 |
| Same two charge records, all relative phases deleted | 0.418814 | 0.250000 |
| Reverse the sign of the central amplitude only | 0.241041 | 0.111111 |
| Same blank emission, minus sign on incoming 11 in both gates | 0.335052 | below 0.000001 |
| Competing reflection after a charge-preserving rotation | 0.851288 | 0.579854 |

The last reflection conjugates the gate by a real rotation with cosine 0.8 and sine 0.6 in the plane of $(2,01)$ and $(1,11)$. It changes the emission column. The preceding sign control leaves every emission column for a blank input fixed. This is why measurements of emission alone do not calibrate the test. Values rounded from [echo.txt](echo.txt) and [trial.txt](trial.txt).

For the calibrated reflection, within total charge four, seven rounds are necessary and sufficient for every state **orthogonal** to the target to pass with probability at most 5%. With a different total, 50 rounds are necessary and sufficient. For a general input the bound applies to its weight outside the target. The classical mixture above has target overlap 1/4, so its ideal pass probability never reaches 5%.

## Exact finite certificates

At correct total the second eigenvalue is $3/(2+\sqrt3)$. Compare $(2+\sqrt3)^{2n}$ to $20\cdot3^{2n}$ for $n=6,7$. For wrong total $q$ it suffices by reflection to take $q=0,1,2,3$. Put $B=A_q^n$ and $`W=6\,\mathrm{diag}(h_i/h_{q-i})`$. From the diagonal similarity in [Return](Return.md) the strict 5% test is positive definiteness of
$$
 (2+\sqrt3)^{2n} W-20 B^T W B .
$$
[roots.py](roots.py) evaluates leading minors as integer pairs representing $a+b\sqrt3$. All are positive at 50. At 49 the determinant for $q=3$ is negative. Pass probability is nonincreasing with time because every step is a contraction. Thus the threshold is exact, including the failure one round earlier. The corresponding time is a property of this fixed return measurement. An independent direct measurement of the total would be a different experiment.

## A statistical decision stated before data collection

Let the null be any separable preparation of the two stores at the start of each trial, conditional on all earlier outcomes. The squared overlap with the target is at most its largest squared Schmidt coefficient, $1/3$, by Cauchy on product vectors and convexity. This needs no promise about total charge. The all-blank effect has eigenvalue one on the target and is bounded by $1/20$ on its orthogonal complement. Therefore a separable state passes with probability at most $11/30$.

Assume an independently established bound of $1/20$ on the change in **whole-trial** pass probability uniformly over inputs and prior records. That budget must cover preparation under the target alternative, the carrier supply, gate drift, readout and all exclusions. It is not a per-contact budget. Without it the stated decision thresholds are inapplicable. One conservative way to budget a sequence is to sum tested worst-case event-distance bounds for the component channels including ancillas, by telescoping. Average gate fidelity alone does not supply such a bound.

Under this assumption the conditional null pass probability is at most $5/12$ and the conditional target pass probability is at least $19/20$. Use exactly 22 trials. **At least 17 passing trials** rejects the calibrated separable null. Sixteen or fewer rejects the stated calibrated target alternative. The two hypotheses do not exhaust all preparations. Neither decision establishes which component caused a mismatch.

* Under the null, the upper binomial tail from 17 at $5/12$ is at most 0.000754.
* Under the target, the lower tail through 16 at $19/20$ is at most 0.000582.

[trial.py](trial.py) evaluates the tails as fractions. Conditional bounds suffice by coupling each outcome to a fresh uniform random variable at its conditional probability. No independence is inferred from the apparatus. The tail bounds do not cover failure of the separate calibration assertion. This is a proposed decision rule, not a registered or executed trial.

## Controls and a preparation option

Randomize the control settings separately and retain every run with its actual label. Check the four charge-preserving cases above before interpreting the outcome as an entanglement witness. A large deviation on the same-emitter control is particularly informative about phases in the receiving operation.

A conditional preparation is also possible. Begin at the product $|2,2\rangle$ and keep only seven consecutive blanks. The model predicts success about 0.333387 and conditional fidelity 0.999839. Disclose every preparation attempt. Start an entirely new witness window after that herald. The filter itself can create entanglement. Its success would not certify that the original product state was entangled. A control-independent preparation is preferable if the aim is to test the gate.
