# Test the prediction before choosing a mechanism

**R76 · Proposed protocol · All current results are calculations**

[Guide](README.md) · [Interactive model](Demo/index.html) · [UHL comparison](Bridge/README.md) · [Paired witness](Pair/README.md)

## Prepare and lock the controls

Use the same base rate, selection rule, field preparation and initial clock for trials with zero, one and two probes. Specify an active terminal transition with a unique incoming edge. Fix the apparatus and timing distribution before examining the answer. The preparations, calibration and timing in this edition are assumptions. No physical realization has been validated.

1. Run each probe separately on the [first idle exchange](Meter/README.md). Compare the response against a clock with both probes disconnected. Check gains and relative signs. A gain that changes between idle and active operation prevents a measurement of the absolute phase coefficient.
2. On the active exchange record single-probe readiness and the fraction $f$ of completed single-probe reports with a flip. Check the two probes individually for equal response. Record the x component too if a stable sign reference is available.
3. Predict the two-probe contrast $(1-5f)/(1+3f)$ before opening the paired counts. At $f=0.20$ this predicts equality of the x and z products. This is a comparison at fixed strength. Selecting a special sample after viewing all the readings would change the test.
4. In paired runs choose the same axis on both probes at random with a trusted basis-independent completion event. Include unprobed runs randomly interleaved on the same time schedule. Keep every launch in the record. Assign zero to a missing pair. Report both missing and invalid records. If an invalid read cannot be given a justified value, use its full possible interval and include it in the uncertainty.
5. Repeat with the signs reversed together, then independently randomized and ignored. Repeat at different strengths and times. Check for gain drift and axis-dependent loss. Randomization of probe couplings here leaves the clock's underlying reference alone.

## What would count against the model?

In the matched paired experiment let $R$ be the readiness probability, $P_0$ the unprobed value, and $X,Y,Z$ the respective unconditional mean products. Under the proposed common-sign law,
$$
X+Z=P_0,\qquad Y=R-P_0,\qquad
(R-Z)(1-f)=4(R-X)f .
$$
The third equality uses the single-probe conditional flip probability. It avoids a division by a noisy difference. Ensure $2R-X-Z$ is appreciably positive before interpreting it. A discrepancy beyond simultaneous uncertainty rejects the corresponding joint assumptions. These include matched preparations, timing, gain and readout. A common change of the strength within a trial group can spoil the last equality while retaining the first two.

Independent sign randomization predicts $X=Y=0$ with $R,Z$ unchanged. A shared sign reversal leaves all three unchanged. In the nominal direct design the [timing calculation](Meter/results.txt) independently restricts $R$ and $P_0$. Pure reversible spin tags cannot depress $R$. A bare linear coupling can reproduce the contrast but changes the timing curve. A [joint parity interaction](Pair/README.md) can imitate the entire direct generator. A [linear relay](Relay/README.md) gives the same phase relation and approaches its clock response with two extra states. Look for occupation of those states or for the [separation dependence](Contact/README.md) of a reflecting contact. These controls address distinct hypotheses.

## One way to plan sample sizes

These examples use independent identically distributed launches, ideal calibration and preselected tests. They do not include hardware systematics. If multiple settings are searched, allocate a total error budget across them. All the following numbers are design calculations.

For a paired launch let $B=1$ if complete and zero otherwise. Draw x, y or z uniformly, with sign $s=+1,-1,+1$ respectively. Write $a,b=\pm1$ for the two results when present. The score $B(3sab-1)$ lies in $[-4,2]$ and averages to $X-Y+Z-R$. A separable input to the final local read has mean at most zero. The direct design at the stated time predicts a mean above 0.1663. With 20,000 launches a predeclared threshold 0.083 has either one-sided error below 0.000474 under those alternatives.

For a matched balance check choose paired or unprobed launches with equal chance. In the paired arm score $2B(3sab+1)$. In the other arm score $-4B$. This variable lies in $[-4,8]$ and has mean $X-Y+Z+R-2P_0$. Under the ideal law its mean is zero. With 100,000 launches an absolute average at least 0.08 has probability below 0.00028. These are different scores and different checks.

For completeness, a score in a range of width $d$ has log moment generating function with second derivative equal to its variance under exponential reweighting. That variance is at most $d^2/4$ by comparison to the midpoint. Subtract the mean and integrate twice. The log bound is $t^2d^2/8$. Independence, the exponential Markov bound and optimizing $t$ give $\exp(-2n\epsilon^2/d^2)$ for a one-sided deviation $\epsilon$. The [script](Pair/check.py) checks the two numerical thresholds.

For the odds comparison use simultaneous intervals on $R,X,Z$ and on the unconditional single-probe flip-and-ready probability and single-probe readiness. Form an interval for $f$ only when the latter is bounded away from zero. Propagate the intervals through the undivided residual above. A residual excluding zero rejects the joint law at the selected coverage, provided calibration and selection errors have also been enclosed.

None of these tests can by itself identify a gravitational source. Even an ideal result would leave the question of which apparatus interaction occurs naturally.
