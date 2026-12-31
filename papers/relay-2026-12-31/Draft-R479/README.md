# R479 · Joint recovery without scheduled delays

**Daniel John Murray · Bounded Observer · Local research draft · 31 December 2026**

[Overview](../Where-we-stand-R479.md) · [Three signs](Three.html) · [Main result](Main.md) · [All 28 studies](../R452-R479.md) · [Replay receipt](../R479-replay.txt)

Start with the [fixed dynamics](../Draft-R477/Main.md) and [R478 clock model](../Draft-R478/Clock.md). The general classification in [Main](Main.md) uses no supplied source sign and no scheduled delays. The separate tests have different promises and launch conventions.

| Question | Argument | Reproduction |
|---|---|---|
| Which signed clock relations fit a given number of readers? | [Bounded reconstruction](Circuits.md) | [Structural and motion checks](circuits.py) · [Results](circuits.txt) |
| What is the least cost of distinguishing two timing laws? | [Alternative proof and fixed settings](Orientation.md) | [Bounds](orient.py) · [Results](orient.txt) |
| Can the same records identify the source? | [Source gap](Main.md) | [Intervals](joint.py) · [Results](joint.txt) · [Counterexamples](exceptions.py) · [Results](exceptions.txt) |
| What can three signs do without a calibration source? | [Seven cases](Seven.md) | [Simulation](experiment.py) · [Results](experiment.txt) |
| How much does it help to know the source and promise a sum? | [Finite test with timing errors](Triple.md) | [Bounds and simulations](triple.py) · [Results](triple.txt) |

## Which results are checked in Lean?

* [Cost](Cost.lean) and [25 axiom reports](Cost-log.txt) cover frequency projections, survival, minimum cost and the tie-break for a shortest witness.
* [Profile](Profile.lean) and [18 reports](Profile-log.txt) cover the two arithmetic skips, uniqueness, alignment and survival at a queried profile.
* [Joint](Joint.lean) and [9 reports](Joint-log.txt) cover the source gap given coefficient bounds, inversion and finite classifier margins.
* [Vote](Vote.lean) and [19 reports](Vote-log.txt) cover the integer decision, finite probability products and risk for the calibrated timing experiment, given moment bounds.

The full model and analytical derivations are written proofs. Integer enclosures check the indicated constants. The full motion comparison and synthetic sampling use floating point. There is no empirical observation in this edition.

## Replay

Extract the entire archive. Run `python -B verify.py` in this folder for the [manifest](SHA256SUMS.txt), local links and saved reports. Add `--numeric` to replay all six calculations, including the 144 million simulated signs. For full verification run `python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL` with [the prepared tree](../Draft-R452/README.md). The [verifier](verify.py) runs installed dependencies. The reference environment uses Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2, one BLAS thread, Lean 4.37.0-rc2 and pinned Mathlib. Keep the R478 directory next to R479. Random and numerical transcripts can vary on other installations.
