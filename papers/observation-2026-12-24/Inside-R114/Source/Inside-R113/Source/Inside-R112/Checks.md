# Reproduce R112

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Lean](Bridge.lean) · [Dependency report](Bridge-log.txt)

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

[Bridge.lean](Bridge.lean) contains 13 declarations with [dependency reports](Bridge-log.txt). The file handles the derivative of volume times the expansion rate, reconstruction algebra, the affine null test, two field margins, the one-parameter mean value implication, the two-parameter error and uniqueness inequalities and the constraint adjustment. It assumes the displayed equations or derivative bounds as stated in the signatures. Lean does not verify Python, interval arithmetic, gravity, quantum measurement or the empirical truth of an input.

| Replay | Scope |
|---|---|
| [Equations](Equations/check.py) · [output](Equations/results.txt) | Matter and gravity identities, principal matrices and estimates |
| [Single](Single/check.py) · [output](Single/results.txt) | Rational constants for the single-field nonlinear estimate |
| [Receiver](Receiver/check.py) · [output](Receiver/results.txt) | Finite detector bounds and small controls |
| [Field](Meter/cert.py) · [output](Meter/cert.txt) | Two directed runs for each endpoint law and the ruler contrast |
| [Inverse](Meter/inverse.py) · [output](Meter/inverse.txt) | Two meshes enclosing sensitivities over the full parameter rectangle, an exact-match bracket and an example of calibrated inversion |
| [Replay](Meter/replay.py) · [output](Meter/replay.txt) | Separate adaptive integration, root finding and finite differences |

The original [R111 research package](Source/Inside-R111/README.md) is included verbatim and hashed. Its earlier examples have their own verifier. The R112 check does not recompile the earlier proofs. The derivations and their application need independent review.
