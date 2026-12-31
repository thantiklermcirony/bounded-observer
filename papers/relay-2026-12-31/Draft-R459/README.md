# What can one observer learn about its neighbours?

**Daniel John Murray · Bounded Observer · R459 · 30 December 2026 · Local draft for review**

[R458](../Draft-R458/Route.md) showed how different networks can deliver the very same final state. Here an observer acts repeatedly on one part of a system. Which features of its hidden neighbours can it infer? No distance, surrounding space or propagation speed is supplied. The observer does receive calibrated laboratory resources and a quantum model.

**Start with [the temperature experiment](Heat.md).** Two, three and four hidden spins can all answer every question available to one specified probe in the same way. Change the preparation once and the three-spin example separates. Change it again and the four-spin example separates too. Nothing about the couplings changed.

![How the hidden systems separate](Heat.svg)

## Reading order

| Question | Result and limit |
|---|---|
| [What is observable?](Probe.md) | In a finite system with a faithful launch, exact coherent records recover a labelled operator algebra, state and hidden commutator. These suffice to predict every allowed intervention on the visible part. This requires ideal short-time coefficients. |
| [How many neighbours?](Boundary.md) | For pair interactions on qubits, the powers of a spin operator count sites even when they respond in lockstep. Commuting contacts allow a precisely described ambiguity. |
| [What does the ambiguity cost?](Price.md) | A larger active system imitating a uniform binary grid of $N$ readings needs at least $(2/N)\log(4/3)$ nats of launch correlation. The bound is attainable and has an exact extension to a probability band. |
| [Can a finite observer reject an explanation?](Test.md) | A four-visit readout gives a finite decision for a known grid with a separately justified correlation ceiling. An explicit larger model evades it outside that ceiling. |
| [What can changing temperature reveal?](Heat.md) | A bound on the number of exact matches follows from a classical sign-change rule. Under a commuting Gibbs preparation with no spectator, successive settings recover every active field magnitude. There is also a one-temperature bound using local energy widths. |
| [How precise must the experiment be?](Accuracy.md) | Three finite decisions with specified calibration budgets. A separate strong coupling makes any fixed finite design arbitrarily uninformative without an energy bound. |
| [How does this relate to earlier work?](Context.md) | Process tensors, moments, spin algebras and earlier network identification. The temperature section separately credits the exponential-sum rule. |

The common lesson is that physical conclusions depend on which operations can really be performed. Different hidden structures can carry exactly the same record. Equilibrium is an additional preparation law here. A complete account would still have to explain how the observer can create, calibrate and pay for these preparations and its clock within the same world.

## Reproduce the calculations

| Check | Code | Transcript |
|---|---|---|
| Bell record, hidden reset, singular state | [gram.py](gram.py) | [Output](gram.txt) |
| Hidden commutator and reconstruction | [drift.py](drift.py) | [Output](drift.txt) |
| Locked spin blocks and near degeneracy | [ideals.py](ideals.py) | [Output](ideals.txt) |
| Commuting sign sets | [axes.py](axes.py) | [Output](axes.txt) |
| Binary grids and sharp correlation examples | [grid.py](grid.py) | [Output](grid.txt) |
| Phase readout and a correlation budget | [test.py](test.py) | [Output](test.txt) |
| Exact polynomial and pair Hamiltonians | [heat.py](heat.py) | [Output](heat.txt) |
| Exact inversion, error budgets and local widths | [robust.py](robust.py) | [Output](robust.txt) |

### Formal scope

[Price.lean](Price.lean) and its [axiom report](Price-log.txt) cover 20 selected statements. These include the finite four-bin inequality given the product-ratio hypothesis, three-term and counting steps, a polynomial identity, the two equal moments, a strict third-moment discrepancy and the finite comparison for the purity test. The quantum reduction, general temperature bound, local energy estimate, complete classification, attainability and statistical analysis are written arguments for review. All calculations are synthetic. No hardware data are included.

### Replay

Keep the eight study directories and sibling files together. Use Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. The optional Lean and Mathlib environment is specified in [R452](../Draft-R452/README.md).

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

The [verifier](verify.py) checks the [manifest](SHA256SUMS.txt), links and Lean declaration reports. The options run all eight scripts and recompile the proof file. Numerical transcripts use printed precision and may vary with library versions. Rerun earlier studies from their respective directories.
