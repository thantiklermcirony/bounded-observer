# Verification and reading limits

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Offline verifier](verify.py)

From the extracted Inside-R221 directory use Python 3.12 with assertions enabled. The first command uses only the standard library. The others run the calculations. Browser mode additionally requires Python Playwright and a Chromium-family executable.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Numerical replay here used mpmath 1.3.0, NumPy 2.3.5 and SciPy 1.17.0. The output comparison is at printed precision. Inspect any platform differences, including final digits. The portable check matches the manifest, local Markdown targets and saved dependency logs. Only the following mode recompiles Lean. Use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From its project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R221/verify.py --lean
~~~

Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e was used for the replay. The browser and Lean flags can be combined. Compilation uses temporary outputs, with warnings as errors. Each theorem has a dependency report. The verifier admits only the standard dependencies propext, Classical.choice and Quot.sound.

## Scope of formal verification

The [Lean source](Record.lean) and [dependency log](Record-log.txt) cover 11 statements. They include transfer of two commuting kernel projectors given the stated annihilation and fixing relations, the iterated dressing identity for an involution, a real Gram determinant, a factorial determinant at size three, the sum of the leakage exponents, the successive power and coefficient arithmetic, colour-dependent coefficients and two error inequalities.

The full Hamiltonian construction, measurement probabilities, exterior-power and probability arguments, asymptotic bounds, tree, clock and thermal proofs are analytical. A successful Lean replay certifies only the named statements. No component is an independent physical replication.

## Reproduction map

| Code and recorded output | Coverage |
|---|---|
| [spectrum.py](spectrum.py) · [log](spectrum.txt) | Two exact rational inversions, 13 comparisons of direct alternating-subspace projections with the word law, high-precision contact probabilities and their powers |
| [colour.py](colour.py) · [log](colour.txt) | Two-colour occupation kernels, two-boson local certificate, a false positive of one eighth, and small-time symmetry failures |
| [clock.py](clock.py) · [log](clock.txt) | Clock spectrum, endpoint weights, coupled source and flag propagation in the active sector, late returns and an integrated error check |
| [local.py](local.py) · [log](local.txt) | Fermion empty probability, disturbance at different clock sizes, small two-lane tree with all gates present at once |
| [relational.py](relational.py) · [log](relational.txt) | Finite binomial clocks, drift ambiguity, clock energy levels and dephasing |
| [hold.py](hold.py) · [log](hold.txt) | Finite local copy spectra, interval estimates, both input sectors, recurrence |
| [thermal.py](thermal.py) · [log](thermal.txt) | Detailed balance, exact generator propagation up to numerical precision and uninterrupted survival for the capped construction |

The [interactive experiment](index.html) evaluates the finite probability in [Words](Words.md) using powers of a small stochastic matrix. Its examples use $n$ accessible and $n$ hidden orbitals with unit hoppings, zero diagonal and a single contact. Cutting the last hidden link leaves a disconnected site. At large budgets the displayed particle numbers are rounded. The browser verifier recomputes spectra for connected and cut chains and checks all 15 connected budgets against a separate high-precision evaluation, plus four screen widths and the buttons.

Each numerical check has finite scope. In particular the 721-position example uses two particles and cannot test the asymptotic high-confidence theorem. The thermal computation does not verify optimality. The exact word law describes the instantaneous experiment. The late stored bit must be calculated with a coupled reader.
