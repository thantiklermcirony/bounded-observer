# R470 · Which directions can an observer recover from returns?

**Daniel John Murray · The Bounded Observer · 31 December 2026 · Local research draft for review**

[Plain language](../Where-we-stand-R470.md) · [Main theorem](Records.md) · [Try the experiment](Visits.html) · [Background and limits](Context.md)

The main result counts active directions in a reciprocal quantum device from a finite set of return identities. A second argument selects the same two-state family by maximizing the least return in a particular winding class. A full reversible circuit then realizes two robust, locally isotropic crossings. These are conditional mathematical results. Why a physical world would select these assumptions is still open.

[![Comparing two return experiments](Visits.svg)](Visits.html)

Open the interactive comparison in a browser after extracting the review set. It runs offline and collects no data.

## Read by question

| Question | Where to start | What could fail? |
|---|---|---|
| Can a return count directions? | [Classification from finite comparisons](Records.md) | Separate sectors can have the same count. [Error bounds](Errors.md) specify a sufficient test for a shared response. |
| Can the same averages conceal different rules? | [Two devices](Paired.md) | Their first returns agree everywhere. Their second returns and order tests differ. |
| Can the directions be selected another way? | [Optimization over positive rails](Selection.md) | Equal worst chances permit another signed branch. [Stability and contrast](Stability.md) quantify the distinction. |
| Can the complete device support motion? | [Full two-cone construction](Cones.md) and [matching the selector](Match.md) | A hidden degeneracy needs correction. [Balance](Balance.md) explains why the full table still has zero total winding. |
| How small can a nontrivial example be? | [One column on three labels](Three.md) and [a complete pair on four](Four.md) | Assumptions on inputs and wiring change the answer. |
| Can a finite room test it? | [Finite room and clock](Room.md) and [eight-state spectral test](Witness.md) | A smaller room can give identical observations after a reflection. The tests require a support bound and calibrated controls. |

The earlier [R469 experiment](../Draft-R469/Device.md) requires a known upper bound on a moment of unfolded travel. Here finite wiring replaces that requirement. The loss of unrestricted inference without a justified resource assumption remains.

## Verification

Keep the directories together. Use Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Use the prepared Lean environment in [R452](../Draft-R452/README.md). The verifier compares the recorded output of each calculation exactly with one numerical thread.

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

[File manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Build record](../R470-replay.txt)

| Formal checks | Scope | Reports |
|---|---|---|
| [Records.lean](Records.lean) · 18 | Noncommutative projection and sign identities, commuting supports, counted dimensions and scalar error bounds | [Axioms](Records-log.txt) |
| [Selection.lean](Selection.lean) · 18 | Rail balance, extremal weights, quadratic constraints, tilt and stability | [Axioms](Selection-log.txt) |
| [Room.lean](Room.lean) · 26 | Matching, propagation, spectral margins, column bound, four-label estimate and return tests | [Axioms](Room-log.txt) |

These 62 Lean statements are components of the arguments. The complete classification including spectral decompositions, operator positivity, Fourier topology, the full circuit and statistics remain written proofs. The numerical replays illustrate and check those calculations.

| Calculation | Output |
|---|---|
| [Dimensions 2 to 9 and the two repeated-visit machines](compare.py) | [Log](compare.txt) |
| [Exact probability risks and operator margins](bounds.py) | [Log](bounds.txt) |
| [Corner scan, perturbations and optima](selection.py) | [Log](selection.txt) |
| [Three- and four-label finite tables](tables.py) | [Log](tables.txt) |
| [Signed volume quadratures with Fourier derivatives](winding.py) | [Log](winding.txt) |
| [Twenty-one-setting Bloch reconstruction](tags.py) | [Log](tags.txt) |
| [Small rooms, aliases and a restored clock](rooms.py) | [Log](rooms.txt) |
| [Finite comparison risks](counts.py) | [Log](counts.txt) |
| [Matched eight-state dynamics and derivatives](matched.py) | [Log](matched.txt) |
| [Full eigenspaces and oriented surface phases](flux.py) | [Log](flux.txt) |
| [Larger spectral margin and random-length risk](witness.py) | [Log](witness.txt) |

A signed numerical volume does not prove an integer invariant. The analytic arguments and limitations are given alongside it. These are model calculations without laboratory observations or independent human peer review.
