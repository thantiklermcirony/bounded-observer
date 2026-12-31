# From stable information to a common spectrum

**Daniel John Murray · Bounded Observer R543 · 1 January 2027 · Local research edition**

The programme asks what two incomplete records can warrant about the physical world. This edition works in reverse from a finite storage requirement. One result derives stationarity from tests of the records. Another derives a common local spectrum from the number and arrangement of hidden messages. A third shows precisely how an interaction can fool that inference and how a different preparation can expose it.

## The combined implication

Consider three specified registers of the same finite dimension $d\ge2$, with a repeatable autonomous unitary evolution on their joint space. The words “same” and “specified” matter. None of the tests establishes an observer-independent division of the universe into systems.

Assume the following **operational conditions** on ideal preparations and measurements. All records tested at different waits or by different measurements must refer to the same preparation ensembles. Tests on only a selected successful subset need separate conditioning analysis.

1. **Storage and hiding.** There are $k$ sets of $d$ message labels each. A single fixed measurement reads the set and label perfectly through a wait distribution with interval support. Within each set the preparations have identical two-register reductions for all messages. Check hiding using complete pair data, not just one chosen read.
2. **Capacity.** For each set, common positive tests pass perfectly on the same ensemble. Their ordered product $K$ has $\mathrm{tr}(K^\dagger K)\le d$. A root reader predicting a complete basis reading at each of the other two readers on separate trials suffices. The ordered tests may be different for each set.
3. **Isolation test.** For the same free generator the two-copy local swap test of [Swap](Swap.md) has zero average failure over a waiting distribution with interval support. Inputs have the specified independent local second moments and the two repetitions evolve independently. Alternatively independently establish additive dynamics. The [seven-cell test](Cross.md) gives a different sufficient intervention under its boundary assumptions.
4. **Local resolution.** Each register has a pure local preparation whose orbit of state vectors spans its dimension. Once the generator is known to be additive, this is equivalent to a simple local spectrum. Indeed the orbit spans precisely the nonzero energy projections of that vector, by independence of distinct exponentials. Existence can be checked by exhibiting $d$ linearly independent outputs of a single preparation under the local free evolution. Time labels need not be known to certify independence.

**Conclusion.** One must have $3k\le2d$. At $3k=2d$ the registers have **three levels each and the same spectrum up to three independent energy origins**. The two message sets occupy the two cyclic orders of three distinct levels. Within each set the phases are ternary Fourier phases up to rephasing and relabelling. The actual level gaps remain free.

**Derivation.** Apply [the trace inequality](Record.md) separately to the message sets, grouping the correct set and digit read as the label effect. Its exact case gives pure states, identical within each label across the sampled waits. Continuity promotes that to stationarity. The swap calculation removes all terms supported on more than one register. The orbit condition makes each local spectrum simple. The purification argument of [Dynamics](Dynamics.md) then recovers one full matching of local bases per set. Its extreme-energy counting inequality gives $3k\le2d$. At equality each unused partner on either register must occupy the same extreme value. Simplicity permits only one, forcing $d-k=1$. The two disjoint matchings fix the common spectrum. Conversely every simple spectrum on three levels realizes equality using the six permutation words and their two Fourier triples. Basis correlations supply the two predictive checks in each set. The independent free model passes the swap test and admits full local orbits.

The equality criterion maximizes the occupied fraction $k/d$ of ordered energy pairs **among complete hidden sets in this class**. It is an additional design objective. The proof does not say that nature must maximize it. A single set can have unequal levels. Without the isolation assumption genuine interacting models counterfeit the entire stationary family. Without the capacity checks motion can be hidden even when every message is read correctly. The counterexamples are part of the result.

## How to read this edition

| Question | Argument | Calculation |
|---|---|---|
| Can we derive a fixed pure record without assuming one? | [1. Trace and tree tests](Record.md) | [Matrices](tree.py) |
| How much does storing hidden information force? | [2. Spectral inverse problem](Dynamics.md) | [Enumeration and rotated fields](dynamics.py) |
| What if a correct answer conceals motion? | [3. Six or twelve dimensions](Wait.md) | [Support and orbit checks](wait.py) |
| Can a coupling make unlike readers agree? | [4. Seven-cell intervention](Cross.md) | [Direct contractions](cross.py) |
| How do we test for arbitrary interaction orders? | [5. Two independent outputs](Swap.md) | [Swap and timing controls](swap.py) |
| When is a conclusive comparison possible? | [6. Allowing refusal](Certainty.md) | [Exact flows and subsets](certainty.py) |
| How reliable is one particular report? | [7. Confidence after disclosure](Confidence.md) | [Filters and accuracy](confidence.py) |
| How many prior triples settle a sequence of questions? | [8. Reference cost](Savings.md) | [Integer assignments](savings.py) |
| Can the process keep what the next reader needs? | [9. One autonomous device](Machine.md) | [Routing and clock](machine.py) |

The last four papers explore access to messages under separate local conservation rules. Their earlier references, prepared targets, fixed basis conventions and admissible operations are additional physical resources. In particular the global storage test does not grant an isolated reader the means of implementing that joint test.

## What has been checked

[Archive.lean](Archive.lean) contains [43 declarations](Questions.in) with an [axiom log](Archive-log.txt). The main formal inequality record_from_squares works on real coordinate arrays with a normalized trace budget. Other declarations give the larger-budget inequality, the dispersion estimate, finite steps of the spectral and counting proofs, the seven-point incidence condition, orthogonal variance sums and the coefficient bounds for the swap test. The positive-matrix construction of the arrays, the physics of the operations, the full orbit classification, asymptotic arguments and the joint implication above are written proofs. They have not been formalized end to end.

Two comparison tools check the extracted targets and reject changing the minimum incidence size from seven to eight. The target list came from the implementation, so that comparison tests type agreement and proof validity within the toolchain. It cannot validate the physical hypotheses. The computations mix exact integer or rational checks with numerical linear algebra. This is AI-assisted mathematical research. No experimental confirmation or independent peer review is claimed.

## Reproduce

Use Python 3.11 and NumPy 2.3.3 in a trusted extracted copy with assertions enabled. All nine computation scripts run offline.

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

The second command uses the built [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/one-law-2026-12-17/formal), Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e, leanexport, con-leche and con-ron. Placeholder proofs occur only during target export and the negative control, never in the submitted solution.

[Verifier](verify.py) · [Kernel comparison](compare.py) · [Manifest](SHA256SUMS.txt)
