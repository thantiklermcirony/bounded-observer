# Reproduce the branching calculations

[Guide](README.md) · [Interactive page](../00-BRANCH.html) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Previous checks](../Inside-Collisions/Checks.md)

Extract the complete archive. Open 00-BRANCH.html locally. From Inside-Branches run

    python -B verify.py

The verifier checks every archived file except the manifest itself against the SHA-256 list, resolves local document links and reruns the nine scripts below. Previous chapters retain their original files. The preceding Inside-Collisions ZIP has SHA-256 075817074bca916f4590e173072d20f0ccd6667b1e1573ebe626aba0d8a12325. All 2,038 entries were compared byte by byte when assembling this edition. File hashes check integrity against a trusted copy.

## Numerical and exact tests

Use Python 3.12.14 with assertions enabled and NumPy 2.3.5 as in the Windows test environment. Only the coherent matrix test needs NumPy. The simulator fixes a pseudorandom seed. Changes to Python sampling or floating-point libraries can affect a transcript. Compare the actual mathematical assertions and declared tolerances if text differs.

| Script | Output | What is checked |
|---|---|---|
| [rank](rank.py) | [values](rank.txt) | Spans generated from one site by exact modular elimination on named graphs |
| [atlas](atlas.py) | [values](atlas.txt) | Exhaustive small graph classes, exact conditional cubic coefficients, series and congruences |
| [hidden](hidden.py) | [values](hidden.txt) | All small histories, moments, tensor entries, rank and larger rational mixtures |
| [trial](trial.py) | [values](trial.txt) | Exact binomial tails, sample budget and one fixed-seed, below-threshold rehearsal |
| [approximation](approximation.py) | [values](approximation.txt) | Bounds under different schedules and numerical certificates for tree examples |
| [spin](spin.py) | [values](spin.txt) | Spin matrices, independent flags, alternate couplings, loop sectors and time evolution |
| [supply](supply.py) | [values](supply.txt) | Reversibility, wall count, transition weights and six- and seven-bit limits |
| [tree](tree.py) | [values](tree.txt) | Edge deletion, orientation, precision, conditional laws and loop obstructions |
| [higher](higher.py) | [values](higher.txt) | Minimum biased supplies through degree 25, integer obstructions, reversible label pairings and capped walks |

## Formal proof

Use leanprover/lean4:v4.37.0-rc2 with built Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH. See the [earlier setup](../One-Proof/Checks.md) and [license](../One-Proof/LICENSE). For the entire formal dependency chain run

    python -B verify.py --rebuild

This recursively builds the 17 published modules, WholeLaw, ten Internal-Paths modules, twelve Inside-Matter modules, nine Inside-Cycles modules, eleven Inside-Comparison modules, eight Inside-Collisions modules and these ten additions. Use --lean for just the last ten with the prior chain on LEAN_PATH. Use --previous to rerun preceding numerical tests with the [additional dependencies](../Inside-Comparison/Checks.md). Avoid putting unrelated supplementary directories together on LEAN_PATH.

| Lean file | Audit | Statements | Content |
|---|---|---:|---|
| [Fork](Fork.lean) | [log](Fork-log.txt) | 6 | Three-sign mean, gains, recurrence and parity |
| [Mask](Mask.lean) | [log](Mask-log.txt) | 4 | Pair statistics, hidden moments and output contrast |
| [Six](Six.lean) | [log](Six-log.txt) | 3 | Four-node mixture, order-six equality and rational probability interval |
| [Questions](Questions.lean) | [log](Questions-log.txt) | 4 | Cell positivity, tensor inverse and independence at every length |
| [Supply](Supply.lean) | [log](Supply-log.txt) | 5 | Weight identities, common probability, wave ratio and coefficient restriction |
| [Earliest](Earliest.lean) | [log](Earliest-log.txt) | 4 | Strict tangent, spectral budget and equality case |
| [PortPulse](PortPulse.lean) | [log](PortPulse-log.txt) | 6 | Block squares, spectral theorem, trace, minimum time and anticommutation |
| [Arithmetic](Arithmetic.lean) | [log](Arithmetic-log.txt) | 2 | Descent and exclusion of roots with constant term minus two |
| [RootRecord](RootRecord.lean) | [log](RootRecord-log.txt) | 19 | Character positivity, graph support, deletion, tree equivalence, uniqueness and lower bound for surviving routes |
| [BranchLaw](BranchLaw.lean) | [log](BranchLaw-log.txt) | 6 | Range, response, geometry, local threshold, intersection and [joint result](BranchLaw.lean#L123) |

The 59 declarations include intermediate steps. Their logs report only propext, Classical.choice and Quot.sound. The verifier treats warnings as errors, checks for proof placeholders and compares each axiom audit with the supplied text. A fresh temporary build checked Inside-Collisions and the initial nine-module edition against the previously compiled earlier chain. After adding the graph theorem, a further fresh copy recompiled all ten additions against the earlier chain. The final extension of BranchLaw was then checked again in a fresh copy using those nine prerequisite modules. The packaged files are compared against those build inputs. The full recursive rebuild option is provided for independent replication.

The [scope statement](README.md) separates the formal implications from the analytic arguments, implementation assumptions and suggested tests. In particular the Lean files do not formalize the full graph-rank theorem, the stochastic implementation of the schedule, the experimental interface to the block spectrum, the asymptotic approximation bounds or the minimum over every controller. All examples in this chapter are calculations or simulations.
