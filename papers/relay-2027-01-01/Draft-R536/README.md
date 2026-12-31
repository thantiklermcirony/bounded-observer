# What can a finite observer establish about time?

**Daniel John Murray · Bounded Observer R536 · Local research draft · 1 January 2027**

A physical record can settle what happened within an experiment and leave the fate of the record itself undecided. This edition asks how far that distinction reaches. Begin with [the three-age source test](Source.md) for the relevance to observers, [the two-delay test](Window.md) for a concrete experiment or [the recurrence argument](Period.md) for the link to the One Law.

| Question | Result and scope | Replay |
|---|---|---|
| Can a single source supply all the witnesses? | [Source](Source.md) gives a spectral budget for physical preparation and a sharp 10% rejection example missed by every pair test. | [Independent optimization](origin.txt) |
| Can many observers overcome ambiguity? | [Sharing](Sharing.md) gives a necessary and sufficient rate of decay of root fidelity for some finite number of independent preparations to permit finite total before/after error. | [Mixed states, large-copy limit, threshold](many.txt) |
| What changes if records must never reverse? | [Spectra](Spectra.md) computes the exact optimum with order on every state. [Optimal](Optimal.md) derives the unrestricted minimum and sharp comparison by a Toeplitz determinant. [Examples](Examples.md) integrates two densities explicitly. | [Bounds](spectra.txt), [two quadratures and finite minima](optimum.txt) |
| Which finite data fit a permanent cut? | [Window](Window.md) gives an exact matrix criterion, a sharp channel count and a robust exclusion even with increasing marginals. | [Reconstruction](windows.txt) |
| Can a finite cycle imitate the cut? | [Period](Period.md) bridges the finite law to selected readings and constructs an exact cycle for every finite intervention tree of the specified type. [Size](Size.md) gives a sharp worst-case dimension bound. | [All words through depth six](trees.txt) |
| Can two apparent time directions coexist? | [Arrow](Arrow.md) distinguishes selecting an instant from selecting a whole history in a reversible recording model. | [Exact counts](arrow.txt) |
| Does measured expansion exclude recurrence? | [Relay](Relay.md) constructs finite radar histories with compensating returns and gives an inverse test. It supplies clocks and link timing. | [Relay checks](relay.txt) |
| Does a temperature difference pay for a reader? | [Thermal](Thermal.md) solves an ideal controlled-load problem. Cloud tests show a dependence on permitted contacts. | [Tables](thermal.txt), [main data](thermal.csv), [sensitivity data](thermal_other.csv) |

## Scope

The order, prepared states, permitted operations, count of errors and accessible resources vary explicitly across the models. Comparing them identifies the assumptions responsible for a conclusion. The programme still needs physical dynamics that sustain these capacities together. No experimental confirmation or claim of priority is made.

## Formal status

[Return](Return.lean) has nine statements including the link from the One Law to late available readings, constancy under monotone selection, and the distinction between a single whole and a web passing every finite restriction. [Pieces](Pieces.lean) has six statements on real inner product telescoping, flat orbits, stitching, norm preservation, list induction and error margins. [Copies](Copies.lean) has four scalar and counting statements for the independent-record obstruction. [Source](Source.lean) checks five scalar consequences of the three-age preparation budget. The analytic, complex operator, determinant, dimension, channel and full corroboration theorems are paper proofs. The physical examples are conditional models. Formal checking covers only the 24 named statements under the imported definitions and hypotheses.

## Reproduce

From a trusted copy of this directory run

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

The numerical replay uses Python 3.11, NumPy 2.3.3 and SciPy 1.16.2. It compares nine transcripts, including the thermal calculation from both supplied CSV files. Rebuilding the underlying trajectories is optional and documented in [Thermal](Thermal.md). Floating point replays can differ by platform. The full command also uses a built copy of the [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/one-law-2026-12-17/formal) with Lean 4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e, and the con-leche and con-ron executables. It rebuilds the solutions with warnings as errors, compares them against [the frozen statements](Questions.in) through each checker, and checks rejection of a changed 4/40 margin in place of 3/40 in Pieces.reversalGap. Empty proof positions are filled only in the question export. The specification was extracted from the same sources. This checks the tooling and exact targets, without independently validating the choice of definitions.

[Verifier](verify.py) · [Manifest](SHA256SUMS.txt)
