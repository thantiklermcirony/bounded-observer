# Reproduce R98

[Research map](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [R97](../R97/Checks.md)

Extract the ZIP into a short path, open Inside-R98 and run Python with assertions enabled. The verifier uses no network. Examples follow.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --display --browser /path/to/chromium
python -B verify.py --source --joined
python -B verify.py --source --lean
~~~

Portable mode checks file hashes and coverage, local links, the inherited 182-file R97 tree against its fixed manifest digest, and all 19 new axiom reports. The default adds eleven offline calculation suites. Display mode adds two independent checks of chart values. The browser option tests both interfaces in a local Chromium browser.

For a rebuild put compiled mathlib and its dependencies on LEAN_PATH. Source mode rebuilds all [17 original modules](../R96/Origin/modules.txt) using the [pinned source builder](../R96/Origin/rebuild.py). It removes prebuilt InsideKernel paths while doing so. Without source mode, the new files require the corresponding compiled InsideKernel.Law already on LEAN_PATH. The release checks rebuilt the original sources in an isolated directory once and reused that directory for both new builds. The inherited modules emit diagnostics under this toolchain. Their source hashes and diagnostic line counts are in the [prior log](../R96/Origin/Build-log.txt). The four current modules promote warnings to errors.

Joined mode concatenates the four bodies after importing InsideKernel.Law, which brings in Mathlib. Separate mode builds all four as individual modules and verifies the imports. Both compare every saved axiom report. The allowed set is propext, Classical.choice and Quot.sound.

| Source and output | Statements | Checked content |
|---|---:|---|
| [Foundation](Foundation/Foundation.lean) · [reports](Foundation/Lean-log.txt) | 5 | Order comparison from the original law, adjoints and outcome numerator |
| [Certificate](Certificate/Certificate.lean) · [reports](Certificate/Lean-log.txt) | 5 | Trace-zero factorization, singularity, numerical margin, nonsingularity throughout the box and exclusion |
| [Bridge](Bridge/Bridge.lean) · [reports](Bridge/Lean-log.txt) | 3 | Dimension, preparation/measurement tables and the combined incompatibility theorem |
| [Scale](Scale/Scale.lean) · [reports](Scale/Lean-log.txt) | 6 | Linear recovery, metric scale formula, contrast and three-tag identities |

The proof starting with the original law ends at a deterministic incompatibility **conditional on a numerical premise**. Python connects that premise to the measured counts. Neither the provenance of those counts nor the statistical coverage is proved by Lean. The quantum orientation argument, locality, route reconstruction, statistical bounds, forecasts and physical interpretation have written proofs or numerical checks as indicated in their respective papers.

## Calculation outputs

* [Foundation program](Foundation/check.py) · [replay](Foundation/results.txt)
* [Hardware program](Hardware/check.py) · [replay](Hardware/results.txt)
* [Certificate program](Certificate/check.py) · [replay](Certificate/results.txt)
* [Residual program](Residual/check.py) · [replay](Residual/results.txt)
* [Memory program](Memory/check.py) · [replay](Memory/results.txt)
* [Scale program](Scale/check.py) · [replay](Scale/results.txt)
* [Orientation program](Orientation/check.py) · [replay](Orientation/results.txt)
* [Blind program](Blind/check.py) · [replay](Blind/results.txt)
* [Shift program](Shift/check.py) · [replay](Shift/results.txt)
* [Locality program](Locality/check.py) · [replay](Locality/results.txt)
* [Routes program](Routes/check.py) · [replay](Routes/results.txt)
* [Observed program](Observed/check.py) · [replay](Observed/results.txt)
* [Demo program](Demo/check.py) · [replay](Demo/results.txt)

[Measured data layout](Observed/layout.txt) · [Simulation layout](Demo/layout.txt) · [Source data attribution and verification](Hardware/README.md)

The checks use Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, python-flint 0.9.0, Playwright 1.66.1 and Microsoft Edge. Lean 4.37.0-rc2 uses mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e. The default replay compares whole console outputs. Review any last-place differences on another stack. Historical editions are pinned by hash. The current suites do not rerun every historical result.
