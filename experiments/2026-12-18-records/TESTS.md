# Two predictions to take to fresh data

18 December 2026 · Proposed comparisons, awaiting implementation · [Results so far](README.md)

Neither protocol is a claim of a completed intervention or independent preregistration. Both are deliberately narrower than the general framework. A loss here counts against the named transfer. A successful outcome need not identify its mechanism.

## H1 · Reversing the order reverses the contrast

**Claim.** On a prespecified device and qubit with an independently calibrated positive one-step response, the [plus list](wcheck/design/proposed_lists.csv) gives a higher expected dimension witness than either neutral list. The minus list gives a lower one. Keeping the label counts fixed isolates an order contrast. It does not guarantee that the only remaining cause is one-step carryover.

**Before collecting confirmation data**

1. Archive the physical qubit, backend, calibration window, pulse implementation, delays, reset policy, concurrent activity, randomisation seed, exact circuit-to-label mapping and actual schedule trace. Use a separate pilot to verify that a higher preceding ideal probability raises the probability of a one on a fixed probe. Define the eligibility rule and require a positive lower confidence bound before selecting a device. A hardware change after calibration calls for a new pilot.
2. Within each independent block randomly assign the four lists to four execution slots. Repeat the full verified cycle, including a lead-in to implement the wrap. Keep each target’s preparation, reading and exposure identical. Store timestamps, resets, omitted or failed shots and all outcomes. Exclude only whole blocks under locked technical criteria unrelated to responses. Report exclusions. An unverified order leaves this question unresolved.
3. Lock the block count and precision requirement using independent pilot variation, including a practical tolerance in witness units. Fix the stopping rule before examining outcomes. Use each list’s own pooled target table within each block. Pooling complementary lists together discards the intended contrast.

**Score.** Form the four paired differences in each block, plus minus A, plus minus B, A minus the negative list and B minus the negative list, where A and B are the two neutral lists. For clarity, all four should be positive. Estimate their means with simultaneous 95% intervals. A possible planned implementation uses two-sided 98.75% paired t intervals on independent block differences for each contrast, with the normal approximation justified by the pilot and adequate block count. Freeze a different clustered analysis in advance if blocks share calibration episodes. Report effect sizes and all four intervals, including the neutral-to-neutral difference as a separate diagnostic.

**Decision.** All four lower bounds above zero support the proposed order on the selected target. Any upper bound at or below zero contradicts it at the stated precision. Other results are inconclusive. A separate claim of a useful minimum effect requires a numerical margin fixed from the pilot. An interval entirely below that margin defeats the usefulness claim even if the direction is correct. The synthetic ±426 values in the [design calculation](wcheck/design/README.md) are not a minimum effect.

**Identify the carrier separately.** If order matters, independently switch preceding measurement and reset, match the elapsed time, vary the preceding label and inspect a fixed probe. The [factorial pilot](circuits/proposal/README.md) includes two predecessor positions. Where the backend combines operations, name the combined effect. Longer histories, drift, nearby circuits and state preparation can survive simple balancing. The proposed order test can succeed with a classical detector.

## H2 · A second current window transfers

**Claim.** In a previously unopened compatible current dataset, the saved two-window predictor has lower mean cell-level absolute forecast error than the saved one-window predictor.

- Freeze the [coefficients](biofinal/channels/coefficients.csv) and [transfer convention](biofinal/channels/OUTSIDE.md). Use nonoverlapping half-open bins in milliseconds relative to the specified return. The pair uses 40–45 and 55–60. The single uses 55–60. All weights are applied without refitting, adding an intercept or rescaling after viewing outcomes.
- Before unblinding, name the new archive or acquisition series, current units and polarity, voltage protocols, sampling rule, independent cell or preparation identifiers, exclusions, precision target and fixed sample size. Exclude records used for discovery or for the Clerx, Kemp and UHN comparisons, including duplicates. Document which cells share a preparation.
- For each return forecast the 28 five-millisecond means from 60 to 200 ms. Score in pA. Average absolute error over bins and sweeps, then equally over protocols within a cell and over eligible cells. Show each cell, the largest errors and the frozen ten-window control. Address dependence by resampling independent preparations together. A single independent preparation cannot establish transfer across preparations.
- Define gain as one-window error minus two-window error. A positive mean wins this archive comparison. Zero or a negative mean loses it. Record a 95% interval clustered by preparation using a prespecified method and report whether its lower bound is positive. A nominal win with an interval spanning zero leaves population transfer unresolved.

The [failed earlier pair](biofinal/channels/README.md) at 10–15 and 55–60 ms remains a separate failure. A second reading does not reveal the number of physical gates.
