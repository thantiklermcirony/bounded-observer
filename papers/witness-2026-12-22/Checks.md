# How to check the interaction test

[Paper](README.md) · [Theorem](WitnessLaw.lean#L56) · [Source guide](../../proofs/witness.md) · [Previous stage](../records-2026-12-22/read/Inside-Relay/Checks.md) · [Manifest](SHA256SUMS.txt)

Use the working directory papers/witness-2026-12-22 in a full checkout. Use a short path on Windows. Run Python with assertions enabled.

    python -B verify.py --portable
    python -B verify.py
    python -B verify.py --lean

The first command checks the files, compares the printed theorem lists with the saved reports and verifies their stated axiom lists. The second also regenerates [the numerical transcript](results.txt) with [compare.py](compare.py). Python 3.12.14 and NumPy 2.3.5 were used. The 720 comparisons are 120 seeded pairs at six times. For each size from 2 to 10 bits, the parity check traces away every nonempty proper subset and tests the two controlled readouts. These are mathematical model checks.

The third command recompiles all seven Lean files into a fresh temporary directory. Use leanprover/lean4:v4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e, its dependencies and the compiled R13 modules and their prerequisites on LEAN_PATH. Use --rebuild in place of --lean for the recursive option starting with the earlier source chain. See [R13 setup](../records-2026-12-22/read/Inside-Relay/Checks.md).

The local follow-up replay checked the seven files with the R13 prerequisites already compiled. It matched all 32 reports with warnings treated as errors. Each reports only propext, Classical.choice and Quot.sound. The hosted site check compares hashes and reports. The separate core Lean workflow covers its own libraries.

| Proof source | What to look for | Local report |
|---|---|---|
| [WeightTest](WeightTest.lean) | Overlap weights, entropy difference, equality | [7](WeightTest-log.txt) |
| [EchoMean](EchoMean.lean) | Expectations and moments from return ratios | [4](EchoMean-log.txt) |
| [PhaseBudget](PhaseBudget.lean) | Error of one pair of phases | [4](PhaseBudget-log.txt) |
| [ClockRisk](ClockRisk.lean) | Exact evolution and weighted error | [5](ClockRisk-log.txt) |
| [SquareRead](SquareRead.lean) | Second moment and overlap test | [3](SquareRead-log.txt) |
| [NoiseFloor](NoiseFloor.lean) | Dimension-dependent stability bound | [6](NoiseFloor-log.txt) |
| [WitnessLaw](WitnessLaw.lean) | Both tests attached to the R13 result | [3](WitnessLaw-log.txt) |

The parity example, reconstructing entropy from exact power sums and the discussion of experimental access are outside these formal results. No physical trial has been carried out here.
