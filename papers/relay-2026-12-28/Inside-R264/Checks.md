# Reproduce R264

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R264. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R264/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs seven calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

[Record.lean](Record.lean) and [its report](Record-log.txt) cover 39 selected statements. They include matrix identities for observables commuting with the applied unitary, undoing known unitaries, signed diagonal maximization, algebra of the Bell inequalities, phase loss, gate accounting, conversion of the delivery polynomial to positive odds, strict increase of the normalized comparison given the stated signs, uniqueness of its crossing, speed inversion and algebra of conserved products.

The partial trace arguments, channel descriptions, purification and coherent decoder constructions, phase circuit analysis, typical-state estimate, numerical coefficients, existence of the crossing and physical interpretations are outside the formalization. The compiler checks theorem statements with their explicit premises. The counts include intermediate lemmas.

| Calculation | Purpose | Saved results |
|---|---|---|
| [turn.py](turn.py) | Regenerate the eighth emission, test all 128 subsets, check optimal sign operations and explicit Bell decoders | [turn.txt](turn.txt) |
| [dual.py](dual.py) | Compute both sides of four small-complement brackets, verify explicit decoding isometries | [dual.txt](dual.txt) |
| [delivery.py](delivery.py) | Compute the 128 numerical brackets, timed shifts, subsets, equal-marginal delivery and unique crossing | [delivery.txt](delivery.txt) |
| [bounds.py](bounds.py) | Compare two fixed-marginal formulas and apply scalar and two-holder bounds to rounded inputs | [bounds.txt](bounds.txt) |
| [effort.py](effort.py) | Check the compressed circuit on small systems and evaluate its spectral action in the example | [effort.txt](effort.txt) |
| [typical.py](typical.py) | Check exact tail and gate-count inequalities and independent small states | [typical.txt](typical.txt) |
| [parity.py](parity.py) | Check interacting odd and even examples and full circuit call costs | [parity.txt](parity.txt) |

**Provenance.** The local studies *Names behind the edge* and *The effort* motivated the questions and supplied the reported scalar rows, one preparation specification and the four one-way call counts. Their source files remain separate. All parameters needed here are in this package. The numerical script regenerates the prefix as specified in [Turns](Turns.md), checks the original 0.989 rounded score and calculates new quantities. The other nine states have not been independently replayed here. Cost accounting uses the specified pattern of forward and reverse calls. No measured data enter the package.

**Precision.** Direct checks for positive matrices, feasibility and equality use finite tolerances. Printed intervals from the optimization are floating-point estimates. Almost degenerate roots and changes in numerical libraries may affect the last digits. The delivery plot uses the midpoint of each saved numerical bracket. Its verifier recomputes them, compares 128 input masks, the deadlines and the independent and common delivery curves. The displayed values are rounded and the crossing is a numerical estimate. The algebraic uniqueness statement assumes the six coefficient signs.
