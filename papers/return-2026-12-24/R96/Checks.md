# Reproduce R96

[Map](README.md) · [Verifier](verify.py) · [Checksums](SHA256SUMS.txt) · [R95 checks](../R95/Checks.md)

Open the extracted Inside-R96 directory. Keep assertions enabled and preserve file endings. No network is needed after installing the runtimes and mathlib.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --display --browser /path/to/chromium
python -B verify.py --source --joined --display
python -B verify.py --source --lean
~~~

Portable mode checks the manifest, local links, file coverage, the inherited 55-file R95 tree and the format and allowed axioms of the saved Lean reports. Default mode additionally runs eleven calculation scripts and compares their complete console output. Display mode adds a separate simulator check. The browser flag runs the offline interface suite with an installed Chromium browser.

For a fresh build set LEAN_PATH to the compiled libraries of mathlib and its dependencies. **Source** mode rebuilds [17 original files](Origin/modules.txt) in dependency order from the included versions, ignoring any prebuilt project on the path. Without that flag, the Lean checks expect their compiled InsideKernel.Law on LEAN_PATH. Joined mode assembles the four new source bodies after a single import of InsideKernel.Law, which imports Mathlib transitively. Lean mode compiles them separately in dependency order and tests their import boundaries. The original files produce some diagnostics under the current toolchain. The [build record](Origin/Build-log.txt) gives their hashes and diagnostic line counts. The new modules are built with warnings treated as errors.

## Formal scope

| Source and logs | Statements |
|---|---|
| [Origin](Origin/Origin.lean) · [log](Origin/Lean-log.txt) | Four new statements on cyclicity, matrix units, uniform weighting and the induced comparison, plus a fresh report on [one_law_iff_quantum](Origin/InsideKernel/Law.lean). |
| [Lines](Lines/Lines.lean) · [log](Lines/Lean-log.txt) | Five statements on mass and photon fractions, paired levels and the gap discriminator. |
| [Compare](Compare/Compare.lean) · [log](Compare/Lean-log.txt) | Four statements on fractional differences, cross ratios, the rectangle and the equality with the squared external product ratio. |
| [Rank](Rank/Rank.lean) · [log](Rank/Lean-log.txt) | Seven statements on arbitrary-size interpolation, two-residue inversion, the exponential peak, local bit products, two finite-difference identities and weight normalization. |

All 21 reports allow only propext, Classical.choice and Quot.sound. The full Hamiltonian, physical interpretations, angle and measure inverses, statistical and quantum bounds are written arguments outside these formal results. Compiling all the files together does not turn their physical hypotheses into theorems.

## Calculation outputs

* [Reference](Origin/results.txt), [Exchange](Exchange/results.txt), [Lines](Lines/results.txt), [Comparison](Compare/results.txt).
* [Opposite stations](Opposite/results.txt), [Batch](Batch/results.txt), [Spectrum](Spectrum/results.txt), [Finite bound](Finite/results.txt).
* [Collisions](Collision/results.txt), [Poisson](Poisson/results.txt), [Quantum field](Field/results.txt).
* [Simulator](Demo/index.html) · [independent numerical checks](Demo/results.txt) · [browser and simulated signs](Demo/layout.txt).

The verifier replays the stated examples and preserves the old research by digest. It does not rerun every historical computation. This replay used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0, python-flint 0.9.0, Playwright 1.66.1 and Microsoft Edge. Lean 4.37.0-rc2 uses mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e. Last-place differences may cause a console mismatch on another stack.
