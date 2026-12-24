# Reproducing R86

[Guide](README.md) · [Verifier](verify.py) · [File hashes](SHA256SUMS.txt) · [R85 dependencies](../R85/Checks.md)

Extract to a short path. From the directory containing this document run with Python assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --display
~~~

Portable mode checks the manifest, pinned R85 content, local links and saved Lean axiom lists. Default mode also runs six Python calculations. Full mode additionally compiles both new Lean files with warnings treated as errors and runs Node tests. Earlier studies have their own verification instructions and are not all rerun here.

| Calculation | Primary check | Limits |
|---|---|---|
| [Reference](Reference/results.txt) | Eight-spin calculations and archived outputs | Stationary Hamiltonian derivation is written |
| [Spacing](Spacing/results.txt) | Rational bounds and launch widths | Analytic propagation estimate |
| [Tails](Tails/results.txt) | Resonance and packet tests | Temporal readout and completeness assumptions |
| [Link](Link/results.txt) | Spectral bounds and flag measurements | Conditional access to the signal amplitude |
| [Arc](Arc/results.txt) | Three writer matrices, integral certificate and archive probabilities | [Seven Lean statements](Arc/Lean-log.txt) apply the complex rectangle theorem and derive the trimmed packet bound |
| [Rails](Rails/results.txt) | 64-channel examples and preparation normalization | [Six Lean statements](Rails/Lean-log.txt) include the combined threshold theorem |
| [Display](Demo/checks.txt) | Calculations, fixture events and input validation | No browser layout claim |

The 13 Lean results apply to the indicated mathematical statements. The gamma-function estimates, construction of the incident measures, physical interpretation of the amplitudes and statistical assumptions are separate. The calibrated target margin uses rational arithmetic and written error estimates.

Checked with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0, Node 24.22.1, Lean 4.37.0-rc2 and mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e on LEAN_PATH. Runtimes are external. Reports use exact text comparison. Platform or library version can affect rounding. The manifest detects accidental changes relative to this edition.
