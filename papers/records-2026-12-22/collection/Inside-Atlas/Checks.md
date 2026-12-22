# Reproduce the reconstruction and return tests

[Guide](README.md) · [Interactive experiments](../00-ATLAS.html) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Earlier checks](../Inside-Local/Checks.md)

Extract the complete archive to a short directory. Keep the folders together. Open 00-ATLAS.html locally. No connection is needed to use the page. From Inside-Atlas run

    python -B verify.py

The verifier checks all archived files except the manifest itself against the SHA-256 list. It resolves new local links, runs five scripts and compares their complete transcripts. Compare the archive hash with a trusted copy before relying on the manifest. Each of the 2,244 files from Bounded-Observer-Inside-Local.zip was compared byte for byte on assembly. Its SHA-256 is a5e343bacca08836db15243518226ceb5a0c451d44e44a1e4e7e8d42d5a9e622.

## Calculations

Use Python 3.12.14 with assertions enabled and NumPy 2.3.5 as tested on Windows. Last printed digits may vary across platforms. The scripts have fixed seeds. The verifier limits the thread count and runs each from a fresh process. Keep the sibling modules together.

| Program | Transcript | Scope |
|---|---|---|
| [calibrate](calibrate.py) | [results](calibrate.txt) | Scrambled three-site maps, orthogonality, failed sign-only kit, tilted rotation and finite-menu rank |
| [routes](routes.py) | [results](routes.txt) | Three-site gate probabilities, exact fractions after Clifford rounding, support bounds and simulated binary trials |
| [deadline](deadline.py) | [results](deadline.txt) | Cyclic shifts, perturbed five-register forecast, all three-bit permutations, dense pulses |
| [blank](blank.py) | [results](blank.txt) | Entangled input, a selective filter, separating reference and doubled shifts |
| [tolerance](tolerance.py) | [results](tolerance.txt) | Weak couplings, rare sectors, many-site projections, decision bound and trial counts |

## Machine-checked mathematics

Use leanprover/lean4:v4.37.0-rc2 with built Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH. See the [original setup](../One-Proof/Checks.md) and [license](../One-Proof/LICENSE).

With all earlier project modules compiled and on LEAN_PATH, run

    python -B verify.py --lean

For a recursive rebuild of the formal project chain from the included sources, run

    python -B verify.py --rebuild

The latter calls the [previous verifier](../Inside-Local/verify.py) recursively. Use --previous for earlier numerical suites, which require [additional dependencies](../Inside-Comparison/Checks.md). Keep unrelated supplementary directories off LEAN_PATH.

| Module | Axiom audit | Statements | What Lean checks |
|---|---|---:|---|
| [LoopMap](LoopMap.lean) | [log](LoopMap-log.txt) | 6 | Word equality, conflict, tick tests and moving across the tick |
| [WordBasis](WordBasis.lean) | [log](WordBasis-log.txt) | 5 | Completeness from dimension and Gram readings |
| [Tags](Tags.lean) | [log](Tags-log.txt) | 3 | Phase actions and isolation of one basis component |
| [ReadTags](ReadTags.lean) | [log](ReadTags-log.txt) | 5 | Identifying exactly the sites touched |
| [CrossTest](CrossTest.lean) | [log](CrossTest-log.txt) | 4 | Calibrated overlap for arbitrary words |
| [Directed](Directed.lean) | [log](Directed-log.txt) | 5 | One-tick arrows and all-length walks |
| [FreeTick](FreeTick.lean) | [log](FreeTick-log.txt) | 6 | Uncontrolled lags and the operator recurrence test |
| [Faithful](Faithful.lean) | [log](Faithful-log.txt) | 11 | Separating inputs, traced operators and the range bound |
| [Entangled](Entangled.lean) | [log](Entangled-log.txt) | 9 | Order-two unitary sender on a stationary entangled state |
| [RoundTrip](RoundTrip.lean) | [log](RoundTrip-log.txt) | 4 | Finite order and the reverse deadline |
| [ReturnRoute](ReturnRoute.lean) | [log](ReturnRoute-log.txt) | 5 | Contact in both directions forces a directed cycle |
| [Actual](Actual.lean) | [log](Actual-log.txt) | 4 | Contact and changes in a pure ray reading |
| [Play](Play.lean) | [log](Play-log.txt) | 5 | Explicit permitted sequences and measurable routes |
| [Cells](Cells.lean) | [log](Cells-log.txt) | 5 | Finest grouping and prediction from raw labels |
| [AtlasLaw](AtlasLaw.lean) | [log](AtlasLaw-log.txt) | 3 | One-law report and two-law combined theorem |

The fifteen new modules and the preceding eight were compiled in order from a fresh copy, using earlier compiled dependencies. The run treated warnings as errors and checked the axiom reports. Each of the 80 new declarations depends only on a subset of propext, Classical.choice and Quot.sound. The verifier checks counts, rejects explicit gaps or new axiom declarations in the new sources, and checks every log. Assembly compares the 31 new formal source, log and verifier files against hashes recorded in that fresh build. The entire historical chain was not recompiled for this edition.

## Scope of verification

- [AtlasLaw.report](AtlasLaw.lean#L11) is a conjunction with explicit implications. It uses the same matrix witnesses throughout. The selected action alphabet, clock and calibration conditions are inputs. Port grouping is proved relative to those primitive labels.
- [Actual.changes](Actual.lean) compares expectations on the same nonzero input vector. Normalization and the interpretation of a Hermitian unitary as a binary probe are explained in [Deadline](Deadline.md). The product-state restriction in [Routes](Routes.md) is a separate written argument.
- The analytical tensor decomposition, menu optimality, transition probabilities, angle estimates, finite-precision inequalities and statistical decision theorem have written arguments and model calculations. They have no Lean certification here.
- Reproducing simulated figures does not measure any device. A model that supplies a tick and controls can be tested while the physical reason for selecting them remains open.
