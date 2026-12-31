# What can a clock inside the experiment certify?

**Daniel John Murray · Bounded Observer R537 · Local research edition · 1 January 2027**

Start with [the closed eight-stage model](Whole.md). One fixed reversible dynamics prepares a shared phase relation, moves a signal, compares it with its reference and copies the answer. It returns to its initial state on retracting the marks. A separate reader keeping the verdict changes the return cost. The model is constructed from chosen physical assumptions. It leaves open why a universe would select them.

## The argument in order

| Question | Result | Check |
|---|---|---|
| Which differences between readings can a physical clock detect? | [Clock](Clock.md) gives the optimal one-sided test, its exact first possible detection count and a lower bound from energy variance. | [Wrong-tick probabilities and 64 energy choices](phases.txt) |
| Does the test still distinguish the R536 sources? | [Joint](Joint.md) gives a sharp 93.2847% ceiling for one source and an attainable 97.3766% score for the other, under the same internal test and energy rules. | [Exact budgets and isometries](joint.txt) |
| Can all the devices coexist? | [Whole](Whole.md) builds the experiment and its stationary description, and derives what an outside copy costs. | [Full 480-dimensional active cycle](device.txt) |
| Can we get the clock back intact? | [Reuse](Reuse.md) gives the exact surviving comparison on connected reference states. | [One Law implication](Reuse.lean) |
| What would it cost to prepare actual perfect products? | [Energy](Energy.md) gives a sharp coherence-width requirement, exact success budgets and finite interactions. | [Battery tests](energy.txt) |
| Which marks can survive restoration of just the source? | [Renew](Renew.md) separates independent and shared successes and the costs of keeping parity or the count. | [Controlled circuits](renew.txt) |
| Can a reader see relative motion without trusting the speed of a clock? | [Metric](Metric.md) derives a two-route comparison and a finite consistency test for arbitrary increasing clock readings. | [Reversible races](metric.txt) |

The last three papers ask distinct questions. In particular, an internal pass is different from preparing a perfect product, returning a source while freezing a mark differs from restoring every register, and a change in relative propagation rates does not fix a common expansion. The same standard of accounting applies to each.

## What the formal checks cover

* [Reuse.lean](Reuse.lean) proves six statements, including propagation of certain acceptance through overlap paths from the One Law with calibrated split identities.
* [Cap.lean](Cap.lean) proves four statements including the exact quadratic upper bound for all nine shifts and every finite collection of amplitudes satisfying the three input budgets. It also checks the numerical decision margin.
* [Clock.lean](Clock.lean) proves eight supporting statements on finite variance, phase and return inequalities.
* [Cycle.lean](Cycle.lean) proves five statements on the eight-stage reversible schedule and the ordered race, including the 50% bound under the displayed derivative hypothesis.

The physical reduction, optimal constructions, determinant-free matrix certificates, capacity and renewal theorems, spectral limits, stationary model and implementation choices remain paper arguments and computations. No empirical validation, priority claim or selection of universal dynamics is asserted.

## Reproduce

Use a trusted copy of this directory with Python 3.11, NumPy 2.3.3 and SciPy 1.16.2. The first command checks the manifest and six numerical transcripts. Floating point output can vary on other platforms.

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

The second command uses a built copy of the [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/one-law-2026-12-17/formal) with Lean 4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e, leanexport, con-leche and con-ron. It rebuilds the four solutions with warnings as errors and checks all 23 [frozen statements](Questions.in) through both tools. A control replaces the 1/50 margin by 1/49 and must be rejected. Only the question export receives placeholder proofs. These statements are drawn from the same source. This checks formal consistency, without independently certifying that the hypotheses describe nature.

[Verifier](verify.py) · [Manifest](SHA256SUMS.txt)
