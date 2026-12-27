# Reproduce R289

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R289. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal) with dependencies present for the Lean replay. Keep the sibling one-law formal project in its original relative position in the repository. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R289/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs seven calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Calculation | Results | Question |
|---|---|---|
| [mixture.py](mixture.py) | [Table](mixture.txt) | Can the same mean conceal different directions? |
| [birth.py](birth.py) | [Preparation](birth.txt) | Are the bit, retry and signed-word constructions exact in the simulated planes? |
| [parity.py](parity.py) | [Memory](parity.txt) | Do invasive prefix tests bound the decision error, including the subgroup failure? |
| [floor.py](floor.py) | [Integer norms](floor.txt) | Can a smaller conjugate angle rule out exact decisions? |
| [restrict.py](restrict.py) | [Contrast](restrict.txt) | What does interrupted access add in a stabilizer laboratory? |
| [dispersion.py](dispersion.py) | [Moment witnesses](dispersion.txt) | How badly can the modes disagree? |
| [router.py](router.py) | [Routing](router.txt) | How much memory does a reusable phase require? |
| [chart.py](chart.py) | [Interactive calculation](index.html) | Do all displayed quantities agree with the underlying formulas? |

[Record.lean](Record.lean) imports the original InsideKernel.Law. The first nine statements cover projection identities, the two-traveller calculation, angle and continuation criterion. The next nine check sign and flag identities, counts and phase arithmetic. The last four prove the trigonometric inequality and finite error budget. The causal argument, Hilbert-space estimates, arithmetic obstruction, preparation algorithms and optimality claims are paper proofs. Numeric examples exercise them without certifying an experiment.
