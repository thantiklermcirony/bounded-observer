# Where must the entanglement be?

**Daniel John Murray · Bounded Observer · R343 · A proposed four-launch experiment**

[Same curve, opposite assignments](Depth.md) · [Formal implication](Locate.lean) · [Trial calculation](locate.py) · [Results](locate.txt)

A scan alone can require entanglement without telling us whether it crosses the two banks in the source or in the readout. The vacuum reading in [the two examples](Depth.md) distinguishes those devices. The following test applies to **every** implementation obeying that model at the minimum size, including designs we have never constructed.

## A question with an operational answer

Require 60 signal and 60 reference spins, the specified one-pass encoding, a common-rotation invariant fixed effect, an independent reader and the same three-bar fit. Write $O,F$ for the all-zero and all-one strings across both banks. In $A$ the signal is full and the reference empty. In $B$ their roles reverse. Measure four probabilities under additional trusted access.

| Launch | Action | Success probability |
|---|---|---|
| 1 | Prepare normally. Test for the vacuum before the reader. | $\rho_{OO}$ |
| 2 | Prepare afresh. Test for the completely filled state. | $\rho_{FF}$ |
| 3 | Substitute the known string $A$ at the reader input. Record yes. | $E_{AA}$ |
| 4 | Substitute the known string $B$ at the reader input. Record yes. | $E_{BB}$ |

Let $P$ be the product of these four probabilities. Under independent launches this is the probability that all four succeed. The count tests and substituted states need no phase direction. They require calibrated number measurements, preparation of extreme strings and the same reader on substitutions. None follows automatically from access to a scan.

| True product | What is forced by the model |
|---|---|
| $P\le0.001264$ | The input is nonseparable across the banks. |
| $`0.001264<P<0.004279`$ | Both input and yes effect are nonseparable across the banks. |
| $P\ge0.004279$ | The yes effect is nonseparable across the banks. |

Each conclusion is a failure of positivity after partial transposition (PPT). An unflagged operator might also be entangled. The implication depends on the bounds below. We do not claim realizability of every tabulated value. No measurements of these four quantities were reported here.

## Proof

Write $d_X=\rho_{XX}E_{XX}$, $u=\sqrt{d_A d_B}$, $v=\sqrt{d_O d_F}$, $c=|c_{60}|$, and $m=c_0$. Section 3 of [the depth proof](Depth.md) gives $u\ge c$ and $2(u+v)\le m$ from positivity alone. Set

$$
Q=\rho_{AA}\rho_{BB}E_{OO}E_{FF},\qquad PQ=(uv)^2.
$$

If the input has positive partial transpose, its off-diagonal entry between $A,B$ is bounded in modulus by $\sqrt{\rho_{OO}\rho_{FF}}$. Positivity of the yes effect bounds its corresponding entry by $\sqrt{E_{AA}E_{BB}}$. Multiplying and squaring gives $P\ge c^2$. Interchanging operators gives $Q\ge c^2$ if the yes effect has positive partial transpose.

From the [interval certificate](depth.txt), $c\ge t=0.06541990$ and $m/2\le b=0.20191930/2$. Since $u\ge t>b/2$, we have

$$
uv\le u(b-u)\le t(b-t).
$$

The last difference is $(u-t)(u+t-b)\ge0$. Hence a PPT input implies $P\ge t^2>0.004279$. A PPT effect implies $Q\ge t^2$, and consequently $P\le(b-t)^2<0.001264$. [Locate.lean](Locate.lean) formalizes the scalar implications under the reduced hypotheses. The step identifying these matrix entries and the empirical bounds are separate.

The same reasoning works in any dimension with equal banks of $N$ spins at order $N$, replacing the numerical limits by a lower bound $t$ on the top magnitude and an upper bound $2b$ on the mean with $`b/2<t\le b`$. This uses the unique extreme strings and the invariant single-pass model. No Euclidean distances between the spins enter the argument.

## An error budget for a future test

A conservative binary decision can test **one side** on each run of a frozen protocol. It does not certify both from a threshold crossing. Before the test verify the scan assumptions independently and fix all validation, reset and failure rules. Run 12,000 independent, identically distributed groups of four fresh launches, counting successes of the full group. That requires 48,000 launches, in addition to any work establishing the scan and calibrations.

Suppose the group success probability differs from $P$ by at most 0.0002 in absolute units, including all calibration and independence errors within a group. This is a proposed systematic budget with no experimental confirmation. The following bounds assume independence between groups. A device with memory across groups requires another analysis.

* At least 30 successful groups challenges a PPT yes effect. Under that hypothesis the rate is at most 0.001464. The one-sided probability of this event is below 0.004268.
* Fewer than 30 challenges a PPT input. Under that hypothesis the rate is at least 0.004079. The corresponding one-sided probability is below 0.001428.

The [checker](locate.py) evaluates the binomial tails with exact integers at the adverse endpoints. Monotonicity follows by coupling all Bernoulli outcomes to the same independent uniforms. These are conditional error bounds under separate hypotheses. A claim about both operators would need a sufficiently precise interval for $P$ lying wholly inside the middle region. If neither hypothesis holds, either binary outcome is possible. Publish the count, calibration evidence and all departures from the design.

**The remaining physical question** is whether the observer can actually prepare and recognize these extreme strings, keep a reader unchanged under substitution, and restore independent launches using the interactions available in its own world. The test identifies a sufficient set of operations. Their availability and minimality are open.
