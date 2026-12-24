[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R112/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Reproduce R112

[Guide](README.md) · [Verifier](../../../papers/observation-2026-12-24/Inside-R112/verify.py) · [Manifest](../../../papers/observation-2026-12-24/Inside-R112/SHA256SUMS.txt) · [Lean](../../../papers/observation-2026-12-24/Inside-R112/Bridge.lean) · [Dependency report](../../../papers/observation-2026-12-24/Inside-R112/Bridge-log.txt)

Extract the archive, enter Inside-R112 and run with assertions enabled. No network access or earlier edition is needed once dependencies are installed.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser /path/to/chromium
~~~

* Portable mode uses standard Python only and checks the file manifest, local Markdown targets and math delimiters, theorem names and saved dependency reports.
* Default mode also compares all six computational transcripts. The reference environment uses Python 3.12 with NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0. Library changes may affect printed last digits. Inspect the computations if transcripts differ.
* Lean mode recompiles the source with warnings as errors. Use Lean 4.37.0-rc2 with mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH.
* Browser mode uses Playwright and a local Chromium-family executable. It checks both interactive pages at four screen widths, controls and links. It compares browser calculations with a separate adaptive solution using scale factors.

Use --lean and --browser together for the full check. The computational replay includes directed sensitivity calculations and can take several minutes. Keep the package layout intact. The arithmetic primitives for the interval programs are included under Source.

## Proof boundary

[Bridge.lean](../../../papers/observation-2026-12-24/Inside-R112/Bridge.lean) contains 13 declarations with [dependency reports](../../../papers/observation-2026-12-24/Inside-R112/Bridge-log.txt). The file handles the derivative of volume times the expansion rate, reconstruction algebra, the affine null test, two field margins, the one-parameter mean value implication, the two-parameter error and uniqueness inequalities and the constraint adjustment. It assumes the displayed equations or derivative bounds as stated in the signatures. Lean does not verify Python, interval arithmetic, gravity, quantum measurement or the empirical truth of an input.

| Replay | Scope |
|---|---|
| [Equations](../../../papers/observation-2026-12-24/Inside-R112/Equations/check.py) · [output](../../../papers/observation-2026-12-24/Inside-R112/Equations/results.txt) | Matter and gravity identities, principal matrices and estimates |
| [Single](../../../papers/observation-2026-12-24/Inside-R112/Single/check.py) · [output](../../../papers/observation-2026-12-24/Inside-R112/Single/results.txt) | Rational constants for the single-field nonlinear estimate |
| [Receiver](../../../papers/observation-2026-12-24/Inside-R112/Receiver/check.py) · [output](../../../papers/observation-2026-12-24/Inside-R112/Receiver/results.txt) | Finite detector bounds and small controls |
| [Field](../../../papers/observation-2026-12-24/Inside-R112/Meter/cert.py) · [output](../../../papers/observation-2026-12-24/Inside-R112/Meter/cert.txt) | Two directed runs for each endpoint law and the ruler contrast |
| [Inverse](../../../papers/observation-2026-12-24/Inside-R112/Meter/inverse.py) · [output](../../../papers/observation-2026-12-24/Inside-R112/Meter/inverse.txt) | Two meshes enclosing sensitivities over the full parameter rectangle, an exact-match bracket and an example of calibrated inversion |
| [Replay](../../../papers/observation-2026-12-24/Inside-R112/Meter/replay.py) · [output](../../../papers/observation-2026-12-24/Inside-R112/Meter/replay.txt) | Separate adaptive integration, root finding and finite differences |

The original [R111 research package](../Inside-R111/README.md) is included verbatim and hashed. Its earlier examples have their own verifier. The R112 check does not recompile the earlier proofs. The derivations and their application need independent review.
