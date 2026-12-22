[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Branches/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce the branching calculations

[Guide](README.md) · [Interactive page](../../collection/00-BRANCH.html) · [Verifier](../../collection/Inside-Branches/verify.py) · [Manifest](../../collection/Inside-Branches/SHA256SUMS.txt) · [Previous checks](../Inside-Collisions/Checks.md)

Extract the complete archive. Open 00-BRANCH.html locally. From Inside-Branches run

    python -B verify.py

The verifier checks every archived file except the manifest itself against the SHA-256 list, resolves local document links and reruns the nine scripts below. Previous chapters retain their original files. The preceding Inside-Collisions ZIP has SHA-256 075817074bca916f4590e173072d20f0ccd6667b1e1573ebe626aba0d8a12325. All 2,038 entries were compared byte by byte when assembling this edition. File hashes check integrity against a trusted copy.

## Numerical and exact tests

Use Python 3.12.14 with assertions enabled and NumPy 2.3.5 as in the Windows test environment. Only the coherent matrix test needs NumPy. The simulator fixes a pseudorandom seed. Changes to Python sampling or floating-point libraries can affect a transcript. Compare the actual mathematical assertions and declared tolerances if text differs.

| Script | Output | What is checked |
|---|---|---|
| [rank](../../collection/Inside-Branches/rank.py) | [values](../../collection/Inside-Branches/rank.txt) | Spans generated from one site by exact modular elimination on named graphs |
| [atlas](../../collection/Inside-Branches/atlas.py) | [values](../../collection/Inside-Branches/atlas.txt) | Exhaustive small graph classes, exact conditional cubic coefficients, series and congruences |
| [hidden](../../collection/Inside-Branches/hidden.py) | [values](../../collection/Inside-Branches/hidden.txt) | All small histories, moments, tensor entries, rank and larger rational mixtures |
| [trial](../../collection/Inside-Branches/trial.py) | [values](../../collection/Inside-Branches/trial.txt) | Exact binomial tails, sample budget and one fixed-seed, below-threshold rehearsal |
| [approximation](../../collection/Inside-Branches/approximation.py) | [values](../../collection/Inside-Branches/approximation.txt) | Bounds under different schedules and numerical certificates for tree examples |
| [spin](../../collection/Inside-Branches/spin.py) | [values](../../collection/Inside-Branches/spin.txt) | Spin matrices, independent flags, alternate couplings, loop sectors and time evolution |
| [supply](../../collection/Inside-Branches/supply.py) | [values](../../collection/Inside-Branches/supply.txt) | Reversibility, wall count, transition weights and six- and seven-bit limits |
| [tree](../../collection/Inside-Branches/tree.py) | [values](../../collection/Inside-Branches/tree.txt) | Edge deletion, orientation, precision, conditional laws and loop obstructions |
| [higher](../../collection/Inside-Branches/higher.py) | [values](../../collection/Inside-Branches/higher.txt) | Minimum biased supplies through degree 25, integer obstructions, reversible label pairings and capped walks |

## Formal proof

Use leanprover/lean4:v4.37.0-rc2 with built Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH. See the [earlier setup](../One-Proof/Checks.md) and [license](../../collection/One-Proof/LICENSE). For the entire formal dependency chain run

    python -B verify.py --rebuild

This recursively builds the 17 published modules, WholeLaw, ten Internal-Paths modules, twelve Inside-Matter modules, nine Inside-Cycles modules, eleven Inside-Comparison modules, eight Inside-Collisions modules and these ten additions. Use --lean for just the last ten with the prior chain on LEAN_PATH. Use --previous to rerun preceding numerical tests with the [additional dependencies](../Inside-Comparison/Checks.md). Avoid putting unrelated supplementary directories together on LEAN_PATH.

| Lean file | Audit | Statements | Content |
|---|---|---:|---|
| [Fork](../../collection/Inside-Branches/Fork.lean) | [log](../../collection/Inside-Branches/Fork-log.txt) | 6 | Three-sign mean, gains, recurrence and parity |
| [Mask](../../collection/Inside-Branches/Mask.lean) | [log](../../collection/Inside-Branches/Mask-log.txt) | 4 | Pair statistics, hidden moments and output contrast |
| [Six](../../collection/Inside-Branches/Six.lean) | [log](../../collection/Inside-Branches/Six-log.txt) | 3 | Four-node mixture, order-six equality and rational probability interval |
| [Questions](../../collection/Inside-Branches/Questions.lean) | [log](../../collection/Inside-Branches/Questions-log.txt) | 4 | Cell positivity, tensor inverse and independence at every length |
| [Supply](../../collection/Inside-Branches/Supply.lean) | [log](../../collection/Inside-Branches/Supply-log.txt) | 5 | Weight identities, common probability, wave ratio and coefficient restriction |
| [Earliest](../../collection/Inside-Branches/Earliest.lean) | [log](../../collection/Inside-Branches/Earliest-log.txt) | 4 | Strict tangent, spectral budget and equality case |
| [PortPulse](../../collection/Inside-Branches/PortPulse.lean) | [log](../../collection/Inside-Branches/PortPulse-log.txt) | 6 | Block squares, spectral theorem, trace, minimum time and anticommutation |
| [Arithmetic](../../collection/Inside-Branches/Arithmetic.lean) | [log](../../collection/Inside-Branches/Arithmetic-log.txt) | 2 | Descent and exclusion of roots with constant term minus two |
| [RootRecord](../../collection/Inside-Branches/RootRecord.lean) | [log](../../collection/Inside-Branches/RootRecord-log.txt) | 19 | Character positivity, graph support, deletion, tree equivalence, uniqueness and lower bound for surviving routes |
| [BranchLaw](../../collection/Inside-Branches/BranchLaw.lean) | [log](../../collection/Inside-Branches/BranchLaw-log.txt) | 6 | Range, response, geometry, local threshold, intersection and [joint result](../../collection/Inside-Branches/BranchLaw.lean#L123) |

The 59 declarations include intermediate steps. Their logs report only propext, Classical.choice and Quot.sound. The verifier treats warnings as errors, checks for proof placeholders and compares each axiom audit with the supplied text. A fresh temporary build checked Inside-Collisions and the initial nine-module edition against the previously compiled earlier chain. After adding the graph theorem, a further fresh copy recompiled all ten additions against the earlier chain. The final extension of BranchLaw was then checked again in a fresh copy using those nine prerequisite modules. The packaged files are compared against those build inputs. The full recursive rebuild option is provided for independent replication.

The [scope statement](README.md) separates the formal implications from the analytic arguments, implementation assumptions and suggested tests. In particular the Lean files do not formalize the full graph-rank theorem, the stochastic implementation of the schedule, the experimental interface to the block spectrum, the asymptotic approximation bounds or the minimum over every controller. All examples in this chapter are calculations or simulations.
