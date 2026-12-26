# Reproducing R195

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Use Python 3.12 with assertions enabled. The portable check needs only the standard library. The default adds all seven calculations, using NumPy. A browser run also needs the Python Playwright package and a Chromium-family executable. From the extracted directory run

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

For a fresh Lean check, use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From that project run

~~~console
lake env python -B /absolute/path/to/Inside-R195/verify.py --lean
~~~

The environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Browser and Lean flags can be combined. The verifier checks all listed bytes, internal Markdown link targets and saved dependency reports. Lean mode recompiles in a temporary directory with warnings treated as errors. Numerical reports compare at the printed precision. Last-digit differences across numerical libraries should be inspected.

## What is formal

| Source | Statements | Scope |
|---|---:|---|
| [TwoRadii.lean](TwoRadii.lean) · [report](TwoRadii-log.txt) | 7 | Finite product strictness, equality of all squared eigenvalues and opposite signs on the support of the inverse rest matrix |
| [Floor.lean](Floor.lean) · [report](Floor-log.txt) | 8 | Composition, finite costs, equal slopes for bounded excess, lower-bounded energy readings and a single sector fixing their domain |
| [Sparse.lean](Sparse.lean) · [report](Sparse-log.txt) | 4 | Common subadditive limit, independent subsequences, equality of drifts and squared eigenvalues in a tested direction |
| [Scales.lean](Scales.lean) · [report](Scales-log.txt) | 6 | Equality of the frame coefficients and cross terms given the triple kernel condition and the positive gain factorizations |

The statements use the usual Lean foundations only. The count refers to named theorem declarations in these sources. Matrix spectral reductions, physical interpretations, polarization, the seventeen-setting alternative, finite tolerances, device Hamiltonians and all experimental inferences remain analytical. Closed dynamics of the universe have not been proved.

## What is calculated

| Model | Program | Saved output |
|---|---|---|
| [Spectral identification](Spectrum.md) | [spectrum.py](spectrum.py) | [spectrum.txt](spectrum.txt) |
| [Energy floor](Floor.md) | [floor.py](floor.py) | [floor.txt](floor.txt) |
| [Clock gains](Scale.md) | [scale.py](scale.py) | [scale.txt](scale.txt) |
| [Quantum readout](Readout.md) | [readout.py](readout.py) | [readout.txt](readout.txt) |
| [Persistence](Retain.md) | [retain.py](retain.py) | [retain.txt](retain.txt) |
| [Closed exchange](Collision.md) | [collision.py](collision.py) | [collision.txt](collision.txt) |
| [Accelerator comparison](Collider.md) | [collider.py](collider.py) | [collider.txt](collider.txt) |

The [interactive calculation](index.html) uses the two-block example in the spectral paper. The browser check recomputes the score from generalized eigenvalues for 101 settings in each of three modes at four widths. It also selects each preset. The accelerator script uses published summary quantities and specified conventions. The other scripts use synthetic data. No likelihood over theories can be inferred from the number of passing computational checks.
