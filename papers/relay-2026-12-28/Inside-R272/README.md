# R272 · One endpoint, no interior labels

**Daniel John Murray · The Bounded Observer · 27 December 2026 UTC · Ongoing research**

[Interactive results](index.html) · [Main theorem](Joint.md) · [Pulse protocol](Port.md) · [Recovering the chain](Path.md) · [Failures](Stability.md) · [Reproduce](Checks.md)

Can the observer find the places behind a boundary without already naming them? A static compressed snapshot with an unknown encoding leaves the question undecided. Give the observer a coherent timing experiment at one accessible end of a finite free path and the situation changes.

**The result.** Two time series taken with forward pulses have a joint spectrum. Each physical endpoint frequency appears in this spectrum with a strictly positive real coefficient, even with an unknown initial state and an unknown common final filter. A size bound, a bandwidth bound and exact repeated measurements then fix the number of sites and the strength of each link in the minimal path. The filter must retain the blank reference and leave the control readable.

## What works and what fails

1. [The one-pulse shortcut](filter.txt) works on fully mixed input. A ground-state example changes a positive return to a negative contrast.
2. [The two-pulse method](Port.md) works in exact data for arbitrary repeated states. [Combining both orientations](Joint.md) removes the need to extrapolate a missing time sequence. These results assume a specified free Hamiltonian and a working coherent port.
3. [An 18-site simulation](chain.txt) used the link pattern of another local study with 4 exterior sites and 14 hidden sites. The new test received a bound of 20. At one spacing it recovered all 17 lengths within 0.000012 from six-decimal cross terms. A second spacing failed at the same precision.
4. [With simulated counts](fit.txt), the joint estimator met the size and length target on 100 of 100 trials of one design. It succeeded on 313 of 400 newly drawn paths with the longer window. The remaining failures include incorrect accepted sizes. See [sample budgets and all conditions](Stability.md).
5. [A separate 95% confidence bound](Certificate.md) can certify a minimum number of sites. Exact size needs more assumptions. In a longer example, minimum separation and minimum weight restrictions on all candidates made both bounds equal 18. [See all runs](cert.txt).
6. [A port-preserving change of basis](Path.md) can replace a path with a dense network giving identical port data. No experiment here distinguishes those physical realizations. The rule converting coupling to length is supplied. A genuinely one-way boundary may provide no such experiment.

[Sixteen Lean statements](Record.lean) cover the algebraic cancellations, finite recurrence continuation, selected coefficient and moment steps. The full inverse result remains a paper proof with numerical tests. [Prior work](Path.md) includes endpoint tomography and classical inverse spectral theory. No observational claim about a black hole follows.
