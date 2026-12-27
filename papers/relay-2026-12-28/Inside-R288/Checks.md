# Reproduce R288

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R288. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal) with dependencies present for the Lean replay. Keep the sibling one-law formal project in its original relative position in the repository. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R288/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs ten calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.




## Evidence map

| Source | Saved output | What it checks |
|---|---|---|
| [boundary.py](boundary.py) | [Port comparisons](boundary.txt) | 280 hard rotations, 280 changing hidden interactions and twelve tuned checks |
| [calibration.py](calibration.py) | [Trial costs](calibration.txt) | Design table and exact rational calibration and blind-test bounds for the four-contact case |
| [fresh.py](fresh.py) | [Input ceilings](fresh.txt) | 2,520 comparisons against the finite partition recursion and decision deadlines |
| [echo.py](echo.py) | [Echo](echo.txt) | Reflection matrices, relative phases, discarded-carrier update, threshold for the qubit circuit |
| [probe.py](probe.py) | [Store spectra](probe.txt) | Numerical span lengths through width twelve, cross terms on two uses, inaccessible overlaps |
| [compress.py](compress.py) | [Streaming reader](compress.txt) | Charge-sector isometries, final states and distance in 30 cases |
| [split.py](split.py) | [Final input](split.txt) | Splitting the pair Gram, synthesizing the isometry and checking full cross columns. A failed sufficient criterion is retained. |
| [tester.py](tester.py) | [Controllers](tester.txt) | 36 direct coherent evolutions versus normalized Choi contraction, 72 prefix cuts |
| [length.py](length.py) | [Dimensions](length.txt) | Algebraic intersection proof and finite-field rank upper bounds through width twelve |
| [constants.py](constants.py) | [Finite bounds](constants.txt) | Integer enclosures for the longer test through width six and independent small comparisons |
| [chart.py](chart.py) | [Interactive display](index.html) | Recomputed samples and browser controls at four display widths |
| [Record.lean](Record.lean) | [Lean dependencies](Record-log.txt) | 35 selected statements, warnings treated as errors |

Lean covers selected matrix identities for transporting a phase, orthogonality of wrong answers and the corrected branch, scalar bounds on the echo angle at all widths from four, the angular threshold, fresh-input overlap arithmetic, final-split margins and cancellation, and selected inequality steps. Each statement has its own hypotheses. No added axioms or proof placeholders. The full decision theorems, causal process argument, statistical assumptions, intersection reduction, equivalence of physical measurement implementations and all-hypothesis lower bounds have paper arguments. This is not an end-to-end Lean verification.

## Reading the evidence

The [binary calibration theorem](Boundary.md) concerns a worst case over promise classes. The [315-contact result](Decision.md) concerns two known ideal operations. The [process theorem](Intervention.md) tests a specified target against arbitrary stationary causal alternatives on the same interface. The large constants in [constants.txt](constants.txt) are for the longer local projector. They cannot be used as constants for the shortened test without its separate gap. None of the experimental decision thresholds have been tested on hardware.
