# Reproduce R270

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R270. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R270/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs six calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Replay | What is checked | Output |
|---|---|---|
| [rays.py](rays.py) | 3,000 synthetic fits, frame changes, fourth prediction, mixed inversion, errors and a cycle | [Log](rays.txt) |
| [flights.py](flights.py) | Walk amplitudes, removal at both gaps, total mass, conditional scans, predictions | [Log](flights.txt) |
| [sparse.py](sparse.py) | Separate update and projection algorithm at small sizes, companion signs | [Log](sparse.txt) |
| [rates.py](rates.py) | Exact rate examples, wrong calibration, sign and degeneracies | [Log](rates.txt) |
| [gains.py](gains.py) | Relative gain ambiguities and bounded errors | [Log](gains.txt) |
| [estimates.py](estimates.py) | Conditional sampling examples including 6,000 synthetic repetitions and 5,000 random cases | [Log](estimates.txt) |
| [Record.lean](Record.lean) | 21 selected statements with no extra axioms beyond the named standard dependencies | [Log](Record-log.txt) |

The large simulation is the slowest calculation. All signs, values, layout checks and seven interactive examples use the stored six-decimal readings where applicable. The verifier compares those examples to the logs and a separate interval formula. The two finite propagators use the same packet specification and compute its polarization separately. The rate, gain and mixture examples draw from the very models under test.

The formal subset covers the norm obstruction in a real normed space, an error margin, Gram and duration identities, the fourth test, two gain steps, two placement identities, strict monotonicity of a scalar kernel, a periodicity argument and controls. It does not certify the spectral proof, statistical coverage, computer programs or physical interpretation.

Six background Markdown files come from the local R269 edition, with navigation adapted. Prior ZIP SHA-256 was 89d893edd1059e332d26a4143594caded0b01410d6da2f41f14ae60f3d5df2f6. These are dependencies of the paper, excluded from the new formal counts. The full historical software is outside this package. There is no assertion of external peer review.
