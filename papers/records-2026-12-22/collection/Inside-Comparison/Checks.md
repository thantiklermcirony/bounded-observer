# Verification and scope

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Previous ledger](../Inside-Cycles/Checks.md)

Extract the complete archive. Open 00-COMPARE.html at its root. The experiment runs offline. This edition retains all 1,903 files from Inside-Cycles, whose original ZIP has SHA-256 7f0c6b4c86124594ceb9719083e61deb2b6f42045b95ca6e8419e63cdbcc809b. The new manifest lists all files except itself relative to the root. It detects changes relative to a trusted copy of the manifest.

## Reproducing the calculations

From Inside-Comparison run

    python -B verify.py

The verifier checks cumulative hashes, local document links and seven transcripts. Tested on Windows with assertions enabled, Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. Platform differences can change final floating-point digits. Inspect the mathematical checks and tolerances in the individual scripts if this occurs. These tests use no network resources.

| Calculation | Transcript | What is tested |
|---|---|---|
| [carrier](carrier.py) | [output](carrier.txt) | Exchange matrices, preparations, matched arms and transport |
| [retention](retention.py) | [output](retention.txt) | Persistence estimates and finite return |
| [control](control.py) | [output](control.txt) | Loss, detuning, sensitivity and count controls |
| [potential](potential.py) | [output](potential.txt) | Exact history and count identities, limiting densities, adaptive readout, concealed swap and binomial design |
| [witness](witness.py) | [output](witness.txt) | Correlated states and certification formulas |
| [gap](gap.py) | [output](gap.txt) | Operator similarity, full spectra in both sectors and alternative rates |
| [fragment](fragment.py) | [output](fragment.txt) | Partial access, parity and rate prediction |

## Reproducing Lean

Use leanprover/lean4:v4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and dependencies built and on LEAN_PATH. See the [pinned setup](../One-Proof/Checks.md) and [notice](../One-Proof/LICENSE). From Inside-Comparison run

    python -B verify.py --rebuild

This recursively builds the 17 public modules, WholeLaw, ten Internal-Paths modules, twelve Inside-Matter modules, nine Inside-Cycles modules and the eleven additions below from the included sources in a fresh temporary output directory. Use --lean for the additions if the earlier modules are already built on LEAN_PATH. Use --previous to run older numerical tests recursively, with [further dependencies](../Inside-Cycles/Checks.md).

| Lean source | Axiom audit | Statements | Coverage |
|---|---|---:|---|
| [Arms](Arms.lean) | [log](Arms-log.txt) | 5 | Blank, invariant relation and arm ratio |
| [Peaks](Peaks.lean) | [log](Peaks-log.txt) | 5 | Unnormalized count weights, central inequality and first adjacent even dip |
| [Evidence](Evidence.lean) | [log](Evidence-log.txt) | 6 | Mass, bias, overlap and bounded composition |
| [Physical](Physical.lean) | [log](Physical-log.txt) | 6 | Hermitian source operator and reduction on specified placements |
| [Factor](Factor.lean) | [log](Factor-log.txt) | 4 | Exponential factorization for the combined source and apparatus |
| [Fringe](Fringe.lean) | [log](Fringe-log.txt) | 3 | Difference-port weight and relation to onset |
| [Certify](Certify.lean) | [log](Certify-log.txt) | 4 | Rigidity of a finite weighted family under the moment hypotheses |
| [Repair](Repair.lean) | [log](Repair-log.txt) | 6 | Local projector, intertwining, wall and adjacent formulas |
| [Flow](Flow.lean) | [log](Flow-log.txt) | 9 | Existence and uniqueness of calibrated path weights, count multiplier and radius identity |
| [Active](Active.lean) | [log](Active-log.txt) | 6 | Segment reversal, finite variation product and fixed-cut numerator check |
| [Convergence](Convergence.lean) | [log](Convergence-log.txt) | 5 | [Combined statement](Convergence.lean#L92) and its components |

The 59 declarations include intermediate lemmas. Each audit lists only propext, Classical.choice and Quot.sound. The per-file verifier requires warnings to be errors and compares the audit of each named theorem. The local validation rebuilds Inside-Cycles and these additions in a clean output directory using the already built upstream chain. The full recursive option is provided to reproduce that earlier chain.

## Outside the Lean claim

The analytic manuscripts supply the experimental interpretation, ordering multiplicities, full modality and odd thresholds, continuous limit, adaptive decision strategy, circuit realizations, timing and resource bounds, finite sample design, general correlated-block certification, full chain spectrum and fragment laws. The Lean proofs cover the entries listed above. Exact finite arithmetic and simulations test examples and counterexamples. All new trials are calculations. Earlier reanalysis of [published spin measurements](../Inside-Cycles/Lab.md) concerns a different setup.
