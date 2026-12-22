[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Atlas/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce the reconstruction and return tests

[Guide](README.md) · [Interactive experiments](../../collection/00-ATLAS.html) · [Verifier](../../collection/Inside-Atlas/verify.py) · [Manifest](../../collection/Inside-Atlas/SHA256SUMS.txt) · [Earlier checks](../Inside-Local/Checks.md)

Extract the complete archive to a short directory. Keep the folders together. Open 00-ATLAS.html locally. No connection is needed to use the page. From Inside-Atlas run

    python -B verify.py

The verifier checks all archived files except the manifest itself against the SHA-256 list. It resolves new local links, runs five scripts and compares their complete transcripts. Compare the archive hash with a trusted copy before relying on the manifest. Each of the 2,244 files from Bounded-Observer-Inside-Local.zip was compared byte for byte on assembly. Its SHA-256 is a5e343bacca08836db15243518226ceb5a0c451d44e44a1e4e7e8d42d5a9e622.

## Calculations

Use Python 3.12.14 with assertions enabled and NumPy 2.3.5 as tested on Windows. Last printed digits may vary across platforms. The scripts have fixed seeds. The verifier limits the thread count and runs each from a fresh process. Keep the sibling modules together.

| Program | Transcript | Scope |
|---|---|---|
| [calibrate](../../collection/Inside-Atlas/calibrate.py) | [results](../../collection/Inside-Atlas/calibrate.txt) | Scrambled three-site maps, orthogonality, failed sign-only kit, tilted rotation and finite-menu rank |
| [routes](../../collection/Inside-Atlas/routes.py) | [results](../../collection/Inside-Atlas/routes.txt) | Three-site gate probabilities, exact fractions after Clifford rounding, support bounds and simulated binary trials |
| [deadline](../../collection/Inside-Atlas/deadline.py) | [results](../../collection/Inside-Atlas/deadline.txt) | Cyclic shifts, perturbed five-register forecast, all three-bit permutations, dense pulses |
| [blank](../../collection/Inside-Atlas/blank.py) | [results](../../collection/Inside-Atlas/blank.txt) | Entangled input, a selective filter, separating reference and doubled shifts |
| [tolerance](../../collection/Inside-Atlas/tolerance.py) | [results](../../collection/Inside-Atlas/tolerance.txt) | Weak couplings, rare sectors, many-site projections, decision bound and trial counts |

## Machine-checked mathematics

Use leanprover/lean4:v4.37.0-rc2 with built Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH. See the [original setup](../One-Proof/Checks.md) and [license](../../collection/One-Proof/LICENSE).

With all earlier project modules compiled and on LEAN_PATH, run

    python -B verify.py --lean

For a recursive rebuild of the formal project chain from the included sources, run

    python -B verify.py --rebuild

The latter calls the [previous verifier](../../collection/Inside-Local/verify.py) recursively. Use --previous for earlier numerical suites, which require [additional dependencies](../Inside-Comparison/Checks.md). Keep unrelated supplementary directories off LEAN_PATH.

| Module | Axiom audit | Statements | What Lean checks |
|---|---|---:|---|
| [LoopMap](../../collection/Inside-Atlas/LoopMap.lean) | [log](../../collection/Inside-Atlas/LoopMap-log.txt) | 6 | Word equality, conflict, tick tests and moving across the tick |
| [WordBasis](../../collection/Inside-Atlas/WordBasis.lean) | [log](../../collection/Inside-Atlas/WordBasis-log.txt) | 5 | Completeness from dimension and Gram readings |
| [Tags](../../collection/Inside-Atlas/Tags.lean) | [log](../../collection/Inside-Atlas/Tags-log.txt) | 3 | Phase actions and isolation of one basis component |
| [ReadTags](../../collection/Inside-Atlas/ReadTags.lean) | [log](../../collection/Inside-Atlas/ReadTags-log.txt) | 5 | Identifying exactly the sites touched |
| [CrossTest](../../collection/Inside-Atlas/CrossTest.lean) | [log](../../collection/Inside-Atlas/CrossTest-log.txt) | 4 | Calibrated overlap for arbitrary words |
| [Directed](../../collection/Inside-Atlas/Directed.lean) | [log](../../collection/Inside-Atlas/Directed-log.txt) | 5 | One-tick arrows and all-length walks |
| [FreeTick](../../collection/Inside-Atlas/FreeTick.lean) | [log](../../collection/Inside-Atlas/FreeTick-log.txt) | 6 | Uncontrolled lags and the operator recurrence test |
| [Faithful](../../collection/Inside-Atlas/Faithful.lean) | [log](../../collection/Inside-Atlas/Faithful-log.txt) | 11 | Separating inputs, traced operators and the range bound |
| [Entangled](../../collection/Inside-Atlas/Entangled.lean) | [log](../../collection/Inside-Atlas/Entangled-log.txt) | 9 | Order-two unitary sender on a stationary entangled state |
| [RoundTrip](../../collection/Inside-Atlas/RoundTrip.lean) | [log](../../collection/Inside-Atlas/RoundTrip-log.txt) | 4 | Finite order and the reverse deadline |
| [ReturnRoute](../../collection/Inside-Atlas/ReturnRoute.lean) | [log](../../collection/Inside-Atlas/ReturnRoute-log.txt) | 5 | Contact in both directions forces a directed cycle |
| [Actual](../../collection/Inside-Atlas/Actual.lean) | [log](../../collection/Inside-Atlas/Actual-log.txt) | 4 | Contact and changes in a pure ray reading |
| [Play](../../collection/Inside-Atlas/Play.lean) | [log](../../collection/Inside-Atlas/Play-log.txt) | 5 | Explicit permitted sequences and measurable routes |
| [Cells](../../collection/Inside-Atlas/Cells.lean) | [log](../../collection/Inside-Atlas/Cells-log.txt) | 5 | Finest grouping and prediction from raw labels |
| [AtlasLaw](../../collection/Inside-Atlas/AtlasLaw.lean) | [log](../../collection/Inside-Atlas/AtlasLaw-log.txt) | 3 | One-law report and two-law combined theorem |

The fifteen new modules and the preceding eight were compiled in order from a fresh copy, using earlier compiled dependencies. The run treated warnings as errors and checked the axiom reports. Each of the 80 new declarations depends only on a subset of propext, Classical.choice and Quot.sound. The verifier checks counts, rejects explicit gaps or new axiom declarations in the new sources, and checks every log. Assembly compares the 31 new formal source, log and verifier files against hashes recorded in that fresh build. The entire historical chain was not recompiled for this edition.

## Scope of verification

- [AtlasLaw.report](../../collection/Inside-Atlas/AtlasLaw.lean#L11) is a conjunction with explicit implications. It uses the same matrix witnesses throughout. The selected action alphabet, clock and calibration conditions are inputs. Port grouping is proved relative to those primitive labels.
- [Actual.changes](../../collection/Inside-Atlas/Actual.lean) compares expectations on the same nonzero input vector. Normalization and the interpretation of a Hermitian unitary as a binary probe are explained in [Deadline](Deadline.md). The product-state restriction in [Routes](Routes.md) is a separate written argument.
- The analytical tensor decomposition, menu optimality, transition probabilities, angle estimates, finite-precision inequalities and statistical decision theorem have written arguments and model calculations. They have no Lean certification here.
- Reproducing simulated figures does not measure any device. A model that supplies a tick and controls can be tested while the physical reason for selecting them remains open.
