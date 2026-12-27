# Reproduce R245

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R245. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R245/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs four calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

The [paper](Detector.pdf) and [critical review](Review.md) give the arguments and references. To typeset [Detector.tex](Detector.tex), copy it into a separate empty folder and run pdfLaTeX there. Generated timestamps and tool versions can change the PDF bytes. The replay checks the stored PDF hash and does not need TeX.

| Files | What is tested |
|---|---|
| [moments.py](moments.py) · [log](moments.txt) | The two-node radial rule, 20 angular monomials at four orders, one additional reading, a 13-dimensional matrix realization and a violating rectangle. The moment comparison is symbolic. The matrix evaluation is numerical. |
| [grid.py](grid.py) · [log](grid.txt) | Integer support and rectangle counts for the 7 by 7 grid, 27 sites and 81 sites. Exact matrix ranks for the coordinate tables. Floating point checks of the last two quantum realizations. |
| [limit.py](limit.py) · [log](limit.txt) | Finite Fourier inversion on 65,536 points, 81 direct evaluations, four link directions, two smooth tests at five resolutions for each speed and the mixed rectangle. The convergence proof is analytical. |
| [leak.py](leak.py) · [log](leak.txt) | Ten saturating constructions with exact phase residues and rank from scaled idempotence, numerical quantum checks, 1,440 complex examples of the trace bound, and an exact rational error test. |
| [Record.lean](Record.lean) · [compiler log](Record-log.txt) | Nineteen formal statements. The verifier checks names and dependencies, recompiles in Lean mode and compares output. |
| [Earlier replay](R225-replay.txt) | Separate replay of the [pinned R225 edition](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/relay-2026-12-26/Inside-R225). Use that edition's own verifier to reproduce this log. |

## Scope of the formal results

* **Grid** — `exact_support`, `all_pairs`, `all_rectangles`, `principal_fails`, `no_real_period`, `dot_monotone`, `four_axes`, `additive_representatives`. These check the coded integer response and sign reasoning, a representative failure, a spanning calculation and vanishing of additive real readings on torsion. Identification with the Fourier coefficients uses character orthogonality on paper.
* **Readings** — `next_reading`, `moments`, `separation`, `cap_budget`. These check the radial recursion and separation, plus the finite sum inequality given the individual error and total budget assumptions.
* **Limit** — `mixed_test`, `no_phase_alias`. These check the last product and uniqueness of a lift inside a half-turn in each direction.
* **Finite search** — `finite_window`, `finite_break` check the one-way recurrence and sign contradiction for the two given patterns. `rank_leak`, `ray_leak` and `error_test` check the two-sided bound for a low-rank complex table, its derivation for finite exponential sequences and the conservative error rule.

The general finite-measure theorem, cubature argument, shell growth, continuum limit, longer search bound and translation from a quantum dimension to a mode count are proofs on paper. The pinned exchange library supplies the formal environment. No theorem here derives continuum spacetime from that library. The four interactive panels reproduce constructed cases and a hypothetical measurement. No human or laboratory observations enter the checks.
