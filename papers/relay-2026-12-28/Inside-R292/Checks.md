# Reproduce R292

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R292. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal) with dependencies present for the Lean replay. Keep the sibling one-law formal project in its original relative position in the repository. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R292/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs nine calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

[Record.lean](Record.lean) and the [compiler log](Record-log.txt) cover 45 statements. The noncommutative signed operation and its finite balanced schedule are formal identities. Other formal steps include the scalar simulation, product bounds, inversion, ambiguity, numerical seventh reading, risk identities, dual summation inequalities, patch identities, leakage arithmetic and matching bound after reduction. The full device realization, decision comparisons, unitary averaging, determinant and rotation arguments, rational constructions and concentration arguments remain paper proofs. The project does not claim machine verification of these entire papers.

| Evidence | Source | Saved result |
|---|---|---|
| Sharp reading law, simulations and exact majority thresholds | [recover.py](recover.py) | [recover.txt](recover.txt) |
| Averaging, entangled pairs and seven-reading ambiguity | [gentle.py](gentle.py) | [gentle.txt](gentle.txt) |
| Finite optimization, dual witnesses and two strengths | [menu.py](menu.py) | [menu.txt](menu.txt) |
| Exact 300-run thresholds and retained grouped-reading failure | [audit.py](audit.py) | [audit.txt](audit.txt) |
| Scrambled supports, graph equations and noise checks | [order.py](order.py) | [order.txt](order.txt) |
| Matching curve and exact threshold search | [compare.py](compare.py) | [compare.txt](compare.txt) |
| Two stages, wrapping counterexample and initial conservative rule | [flow.py](flow.py) | [flow.txt](flow.txt) |
| Linear leakage proof and improved rational trial certificate | [tails.py](tails.py) | [tails.txt](tails.txt) |
| Realizable tables, coherent example and positive matrix certificates | [optimal.py](optimal.py) | [optimal.txt](optimal.txt) |

The scripts for order, leakage and optimality contain detailed proofs in their opening comments. The checks include rational arithmetic, numerical examples and floating point diagnostics. [chart.py](chart.py) recomputes the embedded [experiment](index.html) data. The optional browser pass also checks interactive outputs against that calculation.

The [private-sign test](Trial.md), [two-level path comparison](Match.md) and [two-stage calibration test](Bounds.md) are distinct proposals with different premises. The earlier [three-batch rule](Flow.md) is retained separately. No tests were run on hardware. There are no empirical claims in this archive.
