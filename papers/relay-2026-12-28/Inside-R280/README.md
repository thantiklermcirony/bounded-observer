# R280 · How a missing outcome can rule out an entire class of models

**Daniel John Murray · The Bounded Observer · Research draft · 27 December 2026 UTC**

[Interactive experiment](index.html) · [Main theorem](Cutoff.md) · [Trial design](Protocol.md) · [Memory theorem](Histories.md) · [Verification](Checks.md)

A changing source can make ordinary free particles look correlated. Selecting only the most interesting measurement outcomes can even produce a perfect Bell pair from a single free state. What could a bounded observer measure that would still distinguish the models?

**Keep the two neighboring outcomes.** In the six-mode example the selected events carry 12, 14 or 16 units of energy. The hypothesis caps the energy at 14. That makes the absence of the 16-unit event useful. It limits how much entanglement a mixture of free fermion states can display at 14. A measured tail above the ceiling gives a calculable allowance.

[The exact test](Cutoff.md) decides whether **any mixture of Slater determinants** matches the two side probabilities and the measured middle state. It also constructs a matching mixture whenever one exists. The underlying mathematics draws on established results for two-qubit concurrence and two-fermion correlations.

[Allowing pair creation](Pairing.md) adds two more counts at 10 and 18. The extended test covers arbitrary mixtures of fermionic Gaussian states. Even this wider class fails for the same fixed emitter under the stated hard ceiling. A paired counterexample explains why one must record the extra counts if the ceiling is uncertain.

## What the example predicts

For the specified ten-place emitter, keep the same randomly chosen device and repeat its preparation. With probability one over the device choice, its middle output violates the free-mixture bound. In [10,000 independent device simulations](edge.txt) all 10,000 violated it. Average the states over freshly randomized devices and the violation disappears.

The middle event occurs on average once per 616 unfiltered trials. [Three settings after calibration](Protocol.md) suffice for a simpler rejection test. The supplied counts are synthetic. Real data would need the identified modes, stable preparations, calibrated operations and a statistical bound on missed events.

## A second constraint from memory

A common residual energy does not guarantee that two branches can interfere. Some unused system might still remember which branch occurred. Conversely there may be too little memory for every history to leave a separate record.

[The history calculation](Histories.md) gives an exact criterion for complete loss of interference under sequential isometries. With sixteen positive histories, two otherwise identical capacity schedules give minimum final purities of 0.258 and 0.23995. They differ by one hidden dimension at a single earlier charge and time. The study also gives [one-copy](pairs.py) and [two-copy](swap.py) ways of reading the difference under specified controls.

## Scope

This is a conditional distinction between quantum models. It depends on the source, energy spectrum, cutoff, charge encoding, available measurements and repeated preparation. It does not establish which model is realized in nature. In particular, assigning the six letters to real fermionic modes in a moving field remains open. The physical dynamics producing the light and reacting to it are separate work.

[Twenty-nine selected Lean statements](Record.lean) include the determinant identity, the leakage inequality, a partial-transpose criterion and part of the statistical decision. The rest includes written proofs, exact finite checks and simulations. No independent experimental verification is claimed.
