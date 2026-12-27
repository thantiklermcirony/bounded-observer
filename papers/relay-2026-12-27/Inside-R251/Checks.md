# Reproduce R251

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R251. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R251/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs five calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| File | What it tests |
|---|---|
| [Record.lean](Record.lean) · [Log](Record-log.txt) | 23 scalar, finite-sum and matrix statements. |
| [twins.py](twins.py) · [Results](twins.txt) | Fourier hopping, common ground projector, 1,152 site-twist comparisons, odd-order scaling and a degenerate zero line. |
| [dressed.py](dressed.py) · [Results](dressed.txt) | Independent occupation-space construction with fermion signs, local density phases and diagonalisation for sizes 6, 8 and 10. |
| [kicks.py](kicks.py) · [Results](kicks.txt) | Several hopping ranges, 18 interacting ground or Gibbs cases, sharply attained kick inequality, failed extensions and a nonpassive state passing the two kicks. |
| [static.py](static.py) · [Results](static.txt) | Sixteen ground-energy finite-difference tests in the fixed-particle sector compared with the exact formula. |
| [absorb.py](absorb.py) · [Results](absorb.txt) | 36 interacting two-particle cases, 140,112 sorted spectral prefixes, filtered responses, inverse moments, charge normalisation and kick curvatures. |

The prefix count is a numerical consistency check. Adjacent prefixes through exactly tied energies may split a degenerate multiplet. Physical frequency cuts include each tied multiplet together. The spectral checks use floating-point linear algebra, with a threshold for identifying numerical zero. The analytical construction distinguishes exact degeneracy from arbitrary small positive energies.

## Formal boundaries

Lean checks finite weighted cancellations, tail costs and the residual weight bound, integer exclusion, normality implying a vanishing trace difference, kick inequalities, the paired-cost sum, charge polarisation, the variance identity, exact equality and a tail penalty for the speed test, and several two-line identities. The verifier compares each saved dependency report to the corresponding declaration.

The pairing of transitions with quantum traces, the locality estimate, finite-time filter estimate, physical representation of charges, trigonometric spectrum, ground projectors and dressing are paper arguments. The program does not derive the physical assumptions from the earlier exchange law. The compiler import of the earlier formal environment is for compatibility. Numerical replay is separate from Lean.

## Suggested independent checks

* Test the two orientations with different signs of the flux. Track whether an initial and final energy are exactly equal.
* Try to invalidate the arbitrary-twist invariance with an allowed local **charge** twist. Keep the distinction between mean energy and the full work distribution.
* Try to prove the inverse-moment bound from a weaker physical condition that rules out the slow example. An assumed finite inverse moment cannot itself be counted as a deduction.
* For a proposed particle interpretation, state what fixes the number, charges and normalisation of all omitted low-energy modes. Check whether the hypothesised field limit holds uniformly in transverse size.

The archive contains the research files. Python, Lean, Mathlib and the optional browser are external dependencies.
