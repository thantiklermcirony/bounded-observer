# A 200-launch test that can reject both models

**R355 · Prospective design only. No device has been tested or enrolled.**

[Two instruments](Delay.md) · [Formal equality](Bridge.lean) · [Exact binomial checks](trial.py) · [Results](trial.txt)

The distance statistics in this study alone cannot distinguish the centered clock from a less disturbing detector. A second reading of the wave can. The following test isolates that distinction. It needs no large physical surface.

## Before the first counted run

Use two material levels of scaled energy $-1/2,+1/2$ in a band calibrated to $[-1,1]$. The $N=4$ construction suffices. Verify the nine grid points independently, including the two midpoints needed for interference, if claiming to implement the calibrated delay plan. Record the applied durations, pointer preparation, reset procedure and each output phase. The finite theorem requires the centered implementations. Calibration of the outcome probabilities alone cannot certify those phases.

Compare a candidate detector to two specified hypotheses. In both, the short effect at energy $x$ has probability $(1+x)/2$. In the first, the two conditional states are those of the centered delay mixture or the equal random threshold. In the second, each outcome has just the diagonal positive square root of its effect as its operation. There is no additional phase or mixing of energy levels. Establish the input state, control accuracy, time reference, detector losses and return-test error separately. Lock all settings before evaluating the return data.

## Count the returns

Prepare the equal coherent sum of the two levels, pass it through the candidate detector once, retain its binary answer and disregard that answer when testing the wave. Undo any independently calibrated common evolution. Test the projector on the initial coherent sum. Score one if the return test passes and zero otherwise. Keep both detector outcomes. Preserve a missing or invalid read as a separate logged event and count it as zero in the fixed analysis. If the loss budget below cannot be certified, report the result without the error guarantee.

The two ideal return probabilities are $3/4$ and $(2+\sqrt3)/4$. Allow a pre-established **absolute bound of 0.02** on the total probability error under either model, including losses, drift and preparation and readout. This allowance is chosen for the example. It is not derived from grid calibration. Take 200 independent identically distributed launches with no optional stopping. Write $C$ for the number of returns.

| Returns | Compatible at this resolution |
|---:|---|
| 0–128 | Neither |
| 129–169 | Delay or uniform threshold |
| 170–171 | Neither |
| 172–197 | Positive square-root detector |
| 198–200 | Neither |

**Derivation.** In the first case the allowed probability is in $[0.73,0.77]$. Enlarge the other interval slightly to $[0.913,0.954]$. At the lower endpoint discard a low-count tail of probability at most $1/200$. At the upper endpoint do the same with the high-count tail. Monotonicity in the probability follows by using the same uniform random numbers for the Bernoulli draws. Exact rational binomial sums give the table. The probability of excluding a true case is at most one percent under its assumptions, conditional on the error budget. Statistical uncertainty in establishing that budget has its own cost.

If one insisted on a forced binary choice, the cutoff $C\ge171$ for the second model has worst-direction error below 0.00242 for these conservative intervals. The table instead allows the data to disagree with both. The reported verdict must use the rule chosen before observing the data.

A compatible result cannot distinguish the delay implementation from the random threshold at the stated interface. That impossibility is the point of the conditional equality theorem. Neither detector is selected by the Bounded Observer starting law. This test discriminates two specified quantum instruments. It is not an experimental comparison of the full programme against ordinary quantum mechanics.
