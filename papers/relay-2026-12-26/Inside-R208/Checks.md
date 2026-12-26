# Reproducing R208

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Use Python 3.12 with assertions enabled. The portable check needs only the standard library. The default adds all eight calculations, using NumPy and SciPy. A browser run also needs the Python Playwright package and a Chromium-family executable. From the extracted directory run

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

For a fresh Lean check, use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From that project run

~~~console
lake env python -B /absolute/path/to/Inside-R208/verify.py --lean
~~~

The environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Browser and Lean flags can be combined. The verifier checks all listed bytes, internal Markdown link targets and saved dependency reports. Lean mode recompiles in a temporary directory with warnings treated as errors. Numerical reports compare at the printed precision. Last-digit differences across numerical libraries should be inspected.

## What is formalized

The six standalone files have 106 theorem declarations. Each dependency report must name exactly its corresponding theorem and use only standard Lean axioms from the allowed list. The portable run inspects stored results. The Lean run recompiles the source and compares its output with the stored results.

| File | Theorems | Checked content | Dependencies |
| --- | ---: | --- | --- |
| [Determination](Determination.lean) | 17 | Uniqueness for the summable coefficient sequence, distinct rates $2^m3^n$, substitution, tail and noise estimates | [Log](Determination-log.txt) |
| [Span](Span.lean) | 11 | Gram data on total families give a unique unitary and intertwine matching bounded actions | [Log](Span-log.txt) |
| [Gate](Gate.lean) | 19 | Positivity and change of basis on a decorated link, commutator, sequential and leakage bounds | [Log](Gate-log.txt) |
| [Rail](Rail.lean) | 29 | Clock dispersion, velocity, change of variables, derivative bounds and phase identities | [Log](Rail-log.txt) |
| [Cycle](Cycle.lean) | 23 | Five-stage real and complex evolution, real uniqueness, normalization, exact transfer, parity and timing error | [Log](Cycle-log.txt) |
| [Threshold](Threshold.lean) | 7 | Lower energy bound in null coordinates, equality and attainment, polarization and the opposite pair | [Log](Threshold-log.txt) |

The analytic continuation, full clock and field limits, interpretation of the laboratory contacts, geometry arguments, empirical comparison and full programme remain outside this formalization. Counting declarations measures what to replay. It gives no estimate of the fraction of physics explained.

## Tests and data

[Eight calculations](Tests.md) describe the inputs and failed controls. The optional browser test checks every embedded observation against [the transcription](Fig2.csv). At each of four widths it exercises the controls, compares 284 readings at varied phases with matrix diagonalization, and compares 321 delays with a Bessel function calculation. The viewer works offline.

[Source instructions](LoopData.md) give a separate check with pdfplumber against the original article file. The article is external. No download, account or source PDF is required by the offline verifier.
