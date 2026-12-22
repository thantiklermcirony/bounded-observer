# How to audit the result

[Guide](README.md) · [Paper](Inside-exchange.pdf) · [Typesetting source](Paper.tex) · [Build script](print_paper.py) · [Verifier](verify.py)

## Which parts were formalized?

[Exchange.lean](Exchange.lean) has 15 named statements. [The compiler reports](Exchange-log.txt) use no axioms beyond propext, Classical.choice and Quot.sound.

- **small, threshold, odd, uniqueMove** address the integer gap relations, the energy-31 count and uniqueness of a two-flip payment. **twoSteps** and **threeSteps** check only the elementary energy sums.
- **flatCap, hitCost, partialSwap, protectedHit, transferFloor, scores** check scalar implications and arithmetic used in the readout bounds. Reading projected density matrices as these inputs and constructing the controls are written arguments.
- **timingCost, timingMargin, timingExample** check the final inequalities from the stated operator estimates. The operator estimates, timer construction, speed theorem, graph proof and fixed-path obstruction are written mathematics. No single Lean proof here implies that nature uses these controls.

## Computational scope

| Replay | What it checks |
|---|---|
| [Counts](counts.py) · [results](counts.txt) | Exact integer and rational classifications, projected residues, occupations and routes at both energies |
| [Helper](helper.py) · [results](helper.txt) | Exact short cycles, all 255 nonempty subsets of 0 through 7, and the endpoint exchange |
| [Meter](meter.py) · [results](meter.txt) | Orthogonality in the projected physical rows, the unrestricted permutation at each offset and 384 partial swap cases in the equivalent logical sectors |
| [Static path](static.py) · [results](static.txt) | Full 160-dimensional Hamiltonian, 41 times and the failed returns over the 32 initial basis states |
| [Timer](timer.py) · [results](timer.txt) | Seven rational shifts at each of five lengths, exact moments and recurrence coefficients, three dense Hamiltonians, plus timing errors on entangled inputs |

The first two checks are exact. The final three use NumPy for matrix comparisons with explicit tolerances. The timing simulation checks the general construction on small inputs. It does not build the full 13-site unitary. The 13-link recurrence calculation is exact for the tested shifts. The full continuum of shifts is handled by induction on page 9.

## Environment

Recorded with Python 3.12, NumPy 2.3.5, Lean v4.37.0-rc2 and [Mathlib at 6ab08a03](https://github.com/leanprover-community/mathlib4/tree/6ab08a033f29692d52a38863426c26b85ddbd89e). Make the compiled libraries and dependencies available on LEAN_PATH. The verifier checks the inventory before running and compares text reports. Platform-specific floating-point differences in reported last digits should be investigated separately from failed assertions.

To typeset a fresh copy, use pdfLaTeX with ReportLab and pypdf and run **python -B print_paper.py**. The default output goes outside the checked directory.
