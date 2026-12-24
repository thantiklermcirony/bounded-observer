# Reproduce R93

[Map](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Earlier checks](../R92/Checks.md)

Extract into a short path. From the extracted Inside-R93 directory, with assertions enabled, use a command below.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --display
python -B verify.py --lean --display --browser /path/to/chromium
~~~

The portable option checks all file hashes, the pinned 1,591-file R92 tree, local links and the format and scope of the saved Lean logs. The default also replays eleven numerical and symbolic scripts. The Lean flag recompiles six new files in a temporary directory with warnings fatal, checking 27 named declarations against the saved reports. Only propext, Classical.choice and Quot.sound are accepted as dependencies. Fresh compilation concerns the new files. Earlier editions are pinned by hash and retain their own checkers. The display flag runs offline mathematical checks. A Chromium executable adds browser tests with Playwright.

| Formal source and report | Scope |
|---|---|
| [Pressure](Pressure/Pressure.lean) · [5](Pressure/Lean-log.txt) | What gap differences determine, affine ambiguity, chain errors, focusing identity and derivative of additive parcel energy. |
| [Dilution](Dilution/Dilution.lean) · [6](Dilution/Lean-log.txt) | Reciprocal stiffness and curvature, sign, three-density bound, contradiction on an open dilute interval and zero static cost from two midpoint comparisons. |
| [Escape](Escape/Escape.lean) · [6](Escape/Lean-log.txt) | Allowed energies from mass shell and daughter energy, mirror, maximal pair mass and separate branch inequalities. |
| [Pair](Pair/Pair.lean) · [5](Pair/Lean-log.txt) | Minimum of the specified sector, gaps, two probe identities and branch separation given mean bounds. Imports Escape. |
| [Tagged](Tagged/Tagged.lean) · [2](Tagged/Lean-log.txt) | The combined finite weighted event theorem imports Pair and connects its masses to actual kinematic hypotheses. The two samples can have different sizes. The sum of gain times normalized event weight must match. |
| [Inverse](Inverse/Inverse.lean) · [3](Inverse/Lean-log.txt) | From two distinct mirror pairs, recover the apparent mass and squared mass ratio. Uniform rescaling preserves the ratio. |

Tagged computes half the gain-weighted sum of **both** photon energies. This equals the expectation of selecting one of each pair uniformly. A particular draw need not satisfy the inequalities. The statistical extension, action principle, characteristic expansions, concavity from curvature, group identification, quantization, matrix elements as physical observables, phase-space measure and astronomical interpretation require the written arguments and hypotheses. The proof does not establish that the proposed particles exist.

## Replay reports

* [Pressure](Pressure/results.txt), [Growth](Growth/results.txt), [Neighbour](Neighbour/results.txt), [Dilution](Dilution/results.txt), [Higher](Higher/results.txt), [Advection](Advection/results.txt) test the mechanical identities, exact expansion coefficients, perturbation examples, counterexamples and flow evolution.
* [Pair](Pair/results.txt), [Shape](Shape/results.txt), [Edges](Edges/results.txt) and [Escape](Escape/results.txt) test integration on the cover, spectral inversion, recoil, deformations and synthetic observations.
* [Test](Test/results.txt) checks four pinned survey files, growth via independent methods, covariance and conditional comparisons. [Data provenance and analysis assumptions](Test/README.md).
* [Display](Demo/results.txt) and [browser](Demo/layout.txt) test the offline [interactive spectra](Demo/index.html) at five display sizes and compare JavaScript results with separate integration. [Reverse graph](Demo/backwards.html) and [its replay](Demo/back.txt) check 240 inversions and 480 crossing pairs in four browser sizes.

Use Python 3.12.14, NumPy 2.3.5, SymPy 1.14.0, and for browser tests Playwright and a Chromium-based browser. Tested with Edge. Lean 4.37.0-rc2 and mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e on LEAN_PATH are external prerequisites for fresh compilation. Use the mathlib project environment or place its library and dependencies on LEAN_PATH. Exact console comparisons may flag rounding differences with other versions. Keep data and text line endings intact.

No browser connection is needed once dependencies are present. The SHA-256 inventory detects changed contents relative to the supplied manifest. Independent review remains necessary.
