# Reproduce R269

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R269. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R269/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs ten calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Replay | What is checked | Output |
|---|---|---|
| [tomography.py](tomography.py) | Gaussian integer paths, rational response, two left inverses, site flag and extra setting | [Log](tomography.txt) |
| [witness.py](witness.py) | Regeneration of both integer tables in Lean from that response | [Log](witness.txt) |
| [cross.py](cross.py) | Separate spatial propagation, 500 states and sampling error | [Log](cross.txt) |
| [equal.py](equal.py) | Laurent polynomial cancellations and site witnesses | [Log](equal.txt) |
| [screen.py](screen.py) | Orthogonal inputs and the embedded interactive table | [Log](screen.txt) |
| [integer.py](integer.py) | Two finite settings for the smaller dephased population problem | [Log](integer.txt) |
| [scan.py](scan.py) | Limiting quadrature, duration inversion and indistinguishable directions | [Log](scan.txt) |
| [resolution.py](resolution.py) | Synthetic noise, information bound and invisible pairs | [Log](resolution.txt) |
| [triangle.py](triangle.py) | Clock-space orientation test and two-slice counterexample | [Log](triangle.txt) |
| [drift.py](drift.py) | Drift margin and equal-ceiling tail example | [Log](drift.txt) |

The optional browser replay exercises every listed phase pair and all three measurement choices at four widths. It checks outputs against the regenerated table and tests for horizontal overflow. No network connection is required by the display.

## Formal scope

[Record.lean](Record.lean) contains [15 selected statements](Record-log.txt). The first seven certify the scaled response and decoder, injectivity over real inputs, and the linear dimension lower bound for ternary settings. The remaining eight establish coordinate inversion, the weight formula, the gap identity and algebraic parts of the conic and orientation calculations.

The first arrays contain the integer-scaled response and its least-squares left inverse. Reconstruct the unscaled equations as described in [Tomography](Tomography.md). The Lean proof checks all 225 entries of their product, including the vanishing off-diagonal entries. The archive checks that the tables came from exact propagation. Derivation of the matrix from the experimental assumptions, the hidden-state proof, analytic limits, resource bounds and statistical tests include work outside Lean. In particular the seven-setting site repair has an exact rational rank check in Python.

## Dependencies

The finite result can be read independently. For the limiting results this archive includes [Meet](Meet.md), [Archive](Archive.md), [Contact](Contact.md), [Counts](Counts.md) and [Parity](Parity.md) from the R268 package. Only their navigation and dependency notes have been adapted. To reproduce earlier calculations use Bounded-Observer-R268.zip, SHA-256 e6f83976dd913b2e11e4bffde18d4c0adff0460208596df7635b5e0ede4513f7. Earlier results are excluded from the R269 counts. The R269 replay requires NumPy and the above optional Lean and browser environments. SciPy is unnecessary for these ten scripts.
