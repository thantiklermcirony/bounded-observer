# How far can a fresh bit travel?

**Daniel John Murray · Bounded Observer · R365 · 29 December 2026 · Local research edition**

[Read the paper](Distance.pdf) · [Interactive curves](index.html) · [Proposed test](Test.md) · [Earlier challenge](../Draft-R364/Reader.md) · [Replay](verify.py)

Two people can keep time together without sending each other a new message. To distinguish the two situations, let the first person record an answer that was unavailable to the second person and every possible relay. Then ask how it got across.

## Main finding

In a finite quantum system with a writer, a relay and a reader, charge the sum of the integrated operator norms of the two link interactions divided by $\hbar$. Allow arbitrary local dynamics and prior entanglement. No direct contact, free side channel or selection of successful runs is allowed. For a fair bit the two input states on the relay and reader **jointly** must be identical. The table shows exact optima in this model.

| How the two interactions are supplied | Least budget for a perfect answer | Best success at budget $\pi/2$ |
|---|---:|---:|
| Separate timing control | $\pi/2$ | 100% |
| One constant generator | $\pi/\sqrt2$ | 90.1425% |

A constant implementation can carry its own clock. The calculation charges the operator norm on all clock sectors even if the state occupies only some of them. External timing assistance has a different accounting. No laboratory observations are claimed.

## Reading order

1. [The writer](Challenge.md) uses a sharp reading and a complementary intervention on the R364 source. An old plan cannot predict the new answer when the local operation has the stated property. It could still reach the reader through an unaccounted path.
2. [A chain of relays](Relay.md) gives the sharp timed bound for any number of links. Section 5 preserves an earlier, weaker constant bound so the improvement can be checked.
3. [The exact constant proof](ConstantRelay.md) closes that interval. Compare the amplitude recoverable at the writer with the information arriving at the receiver. [Separate rate ceilings](Switch.md) give an example where an optimum can be approached by an ever larger internal clock but cannot be attained by a finite constant generator for the specified durations.
4. [The paper](Distance.pdf) also derives the cost of a perfect bit on a weighted graph and the earliest time power visible under fast local controls. These identify a distance without using coordinates. Both require a specified set of local parts. The [calculation](geometry.py) includes a connected three-site system with no passive signal and a signed comparison on overlapping many-body terms.
5. [The finite reader](Clock.md) stores and scores 32 fresh challenges under one Hamiltonian. [Finer clocks](Resolution.md) prove when readings between ticks force extra dimensions and energy width. The latter compares a different experiment, with no fresh challenge.
6. [The proposed comparison](Test.md) specifies a 128-trial test with independent hardware premises. [The separate gravity counterexample](Boundary.md) shows why minimizing total energy alone does not fix the local optical response.

## Exactly what has been formalized?

| Source | Lean declarations | Scope |
|---|---:|---|
| [Links](Links.lean) · [log](Links-log.txt) | 3 | Algebra of local freshness, propagation of link caps and weighted cut accounting |
| [Send](Send.lean) · [log](Send-log.txt) | 9 | One-cut scalar angle bounds, products and the 32-success guarantee |
| [Path](Path.lean) · [log](Path-log.txt) | 13 | Conditional comparison theorem for the relay, including the singular initial limit under stated regularity and boundary premises |
| [Refine](Refine.lean) · [log](Refine-log.txt) | 6 | Projection compatibility after insertion, periodic words and dyadic divisibility |

The operator speed inequalities, reduction of the physical model to those scalar premises, exact constructions, final optimization, full subdivision theorem and graph-distance inference are written arguments. The proofs build on finite complex quantum mechanics. The [founding law](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) is one route to its finite matrix setting. It does not choose a Hamiltonian or supply the controls.

## Reproduce

Extract the complete review package, then run in this directory with Python 3.11 or later and assertions enabled.

~~~sh
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_BUILT_FORMAL_PROJECT
~~~

The first command checks the [manifest](SHA256SUMS.txt), links and declaration logs, then runs [trial scoring](trial365.py), [reader accounting](reader365.py) and [shell balance](boundary.py). The numeric option adds [subdivision](resolution.py), [signal distance](geometry.py), [relay](relay.py), [constant dynamics](constant_relay.py) and [internal switching](switch.py). Tested with Python 3.11.9 and NumPy 2.3.3. Each script has a matching text output. Small floating differences across platforms can trigger the strict replay comparison.

For fresh compilation use the [pinned project](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal) with Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The four modules import Mathlib directly. The verifier retains the same project and source checks as R364, recompiles to a temporary directory and compares all declarations with warnings treated as errors. To typeset the paper use pdfLaTeX on [the source](Distance.tex) in a separate build directory.

**Limits.** The new work has been checked by code and AI-assisted review. It needs independent mathematical review and physical tests. It does not imply that the universe is a graph, select a spacetime geometry or show that a particular signal in nature used the proposed relay.
