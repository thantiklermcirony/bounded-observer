[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R113/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Reproduce R113

[Guide](README.md) · [Verifier](../../../papers/observation-2026-12-24/Inside-R113/verify.py) · [Manifest](../../../papers/observation-2026-12-24/Inside-R113/SHA256SUMS.txt) · [Lean](../../../papers/observation-2026-12-24/Inside-R113/Bridge.lean) · [Dependency report](../../../papers/observation-2026-12-24/Inside-R113/Bridge-log.txt)

Extract the archive, enter Inside-R113 and run with assertions enabled. No network access or earlier edition is needed once dependencies are installed.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser /path/to/chromium
~~~

* Portable mode uses standard Python only and checks the file manifest, local Markdown targets and math delimiters, theorem names and saved dependency reports.
* Default mode also compares all eight computational transcripts. The reference environment uses Python 3.12 with NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0. Library changes may affect printed last digits. Inspect the computations if transcripts differ.
* Lean mode recompiles the source with warnings as errors. Use Lean 4.37.0-rc2 with mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH.
* Browser mode uses Playwright and a local Chromium-family executable. It checks the interactive at four widths, comparing the browser against 39 calibration entries at each width and testing both example fits.

Use --lean and --browser together for the complete replay. The interval sensitivity and table calculations may take several minutes. The main saved checksum covers the complete tree except for the checksum list itself. The original [R112 package](../Inside-R112/README.md) is included for the equations and interval code. The earlier examples have their own verifier and are not all rerun by R113.

## Scope of verification

| Evidence | What it checks |
|---|---|
| [Material](../../../papers/observation-2026-12-24/Inside-R113/Material/check.py) · [output](../../../papers/observation-2026-12-24/Inside-R113/Material/results.txt) | Pressure, constraint and sound-speed identities and bounds |
| [Resources](../../../papers/observation-2026-12-24/Inside-R113/Material/resources.py) · [output](../../../papers/observation-2026-12-24/Inside-R113/Material/resources.txt) | Level-curve spans, Fourier lower bound, split and local counts |
| [Quantum reader](../../../papers/observation-2026-12-24/Inside-R113/Read/check.py) · [output](../../../papers/observation-2026-12-24/Inside-R113/Read/results.txt) | Clock tails, packet construction and finite arithmetic |
| [Transfer](../../../papers/observation-2026-12-24/Inside-R113/Read/transfer.py) · [output](../../../papers/observation-2026-12-24/Inside-R113/Read/transfer.txt) | Small examples of density-dependent unitary label writing |
| [Trigger](../../../papers/observation-2026-12-24/Inside-R113/Trigger/check.py) · [output](../../../papers/observation-2026-12-24/Inside-R113/Trigger/results.txt) | Directed Taylor integration, derivative boxes, interpolation data and the unloaded bracket |
| [Replay](../../../papers/observation-2026-12-24/Inside-R113/Replay/check.py) · [output](../../../papers/observation-2026-12-24/Inside-R113/Replay/results.txt) | Independent floating-point integration with events, quadrature and perturbed launches |
| [Decoder](../../../papers/observation-2026-12-24/Inside-R113/Decode/solve.py) · [output](../../../papers/observation-2026-12-24/Inside-R113/Decode/solve.txt) | Matrix and interpolation error bounds, finite updates and 468 error-corner controls |
| [Probe](../../../papers/observation-2026-12-24/Inside-R113/Decode/probe.py) · [output](../../../papers/observation-2026-12-24/Inside-R113/Decode/probe.txt) | Half-active bracket, 40-qubit packet, off-grid forward checks and recovered parameters |

The [Lean file](../../../papers/observation-2026-12-24/Inside-R113/Bridge.lean) proves 14 conditional statements. They cover the rate split, the continuous intersection argument, a third-label separation, geometric error recursion, fixed-point uniqueness and interpolation constants. The norm contraction and one-step accuracy bounds are inputs to the abstract decoder theorem. The field derivation, physical preparation, probability estimates, interval implementation and their correspondence to nature are outside the Lean proof. The [saved reports](../../../papers/observation-2026-12-24/Inside-R113/Bridge-log.txt) are checked against the source and the usual axiom list.
